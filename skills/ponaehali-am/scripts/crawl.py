# /// script
# requires-python = ">=3.11"
# dependencies = ["playwright==1.61.0", "markdownify==1.2.0", "beautifulsoup4>=4.12"]
# ///
"""Download every page of https://ponaehali.am as Markdown into references/ and verify the result.

    uv run crawl.py            full refresh (about a minute), then verification
    uv run crawl.py --check    no page downloads: compare local files with the live sitemap

A page file is replaced only after its new version passed the word-loss check, so a failed
run never damages the existing copy. Exit code 1 means the verification found a problem.
"""
import asyncio
import json
import re
import sys
import warnings
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup, NavigableString, XMLParsedAsHTMLWarning
from markdownify import MarkdownConverter
from playwright.async_api import async_playwright

warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)  # the sitemap is plain enough

SITE = "https://ponaehali.am"
REF = Path(__file__).resolve().parent.parent / "references"
PAGES = REF / "pages"
SKIP = {f"{SITE}/search": "search form, no content of its own"}
BR = "\ue000"  # private-use marker: becomes <br> inside table cells after conversion

# Page furniture around the article text; everything else must survive the conversion.
CHROME = (
    "nav, .theme-doc-toc-mobile, .theme-doc-toc-desktop, .hash-link, .pagination-nav, "
    ".svr-back, .svr-fill, .svr-filters, button, svg, script, style, colgroup"
)


class Converter(MarkdownConverter):
    class Options(MarkdownConverter.DefaultOptions):
        heading_style = "atx"
        bullets = "-"
        escape_asterisks = False
        escape_underscores = False
        keep_inline_images_in = ["td", "th", "h1", "h2", "h3", "h4", "h5", "li", "a"]


def clean_text(s):
    return s.replace("\u200b", "").replace("\ufeff", "").replace("\xa0", " ")


def words(s):
    return Counter(re.findall(r"\w+", clean_text(s)))


def outside_code(md):
    """Markdown without fenced code: code may legitimately contain Markdown syntax."""
    return re.sub(r"^```.*?^```", "", md, flags=re.M | re.S)


def md_words(md):
    code = " ".join(re.findall(r"^```.*?^```", md, flags=re.M | re.S))
    md = outside_code(md)
    md = re.sub(r"\]\((?:[^()\s]|\([^()]*\))*(?: \"[^\"]*\")?\)", "] ", md)  # drop link targets
    md = re.sub(r" \{#[^}]+\}$", "", md, flags=re.M)
    return words(md.replace("<br>", " ") + " " + code)


def slug_of(url):
    return urlsplit(url).path.strip("/") or "home"


def yaml_str(s):
    return json.dumps(clean_text(s or "").strip(), ensure_ascii=False)


def absolute(base, href):
    """Absolute URL, safe inside a Markdown link, with a readable (decoded) anchor."""
    link, hash_, anchor = urljoin(base, href).partition("#")
    if link.startswith(SITE):
        anchor = unquote(anchor)
    return (link + hash_ + anchor).replace("(", "%28").replace(")", "%29").replace(" ", "%20")


def prepare(root, soup, url):
    """Rewrite Docusaurus-specific markup into plain HTML that Markdown can express."""
    for a in root.select("a[href]"):
        a["href"] = absolute(url, a["href"])
        a.attrs.pop("title", None)
    for img in root.select("img"):
        # A picture embedded as base64 has no address of its own: point to the page instead.
        img["src"] = url if img["src"].startswith("data:") else absolute(url, img["src"])
        img.attrs.pop("title", None)
    for h in root.select("h1[id], h2[id], h3[id], h4[id], h5[id]"):
        h.append(f" {{#{h['id']}}}")
    for pre in root.select("pre"):
        lines = [ln.get_text().rstrip("\n") for ln in pre.select(".token-line")]
        if lines:
            pre.clear()
            pre.append("\n".join(lines))
    for ad in root.select(".theme-admonition"):
        head = ad.select_one("[class*=admonitionHeading]")
        label = head.get_text(" ", strip=True) if head else ""
        if head:
            head.decompose()
        ad.name = "blockquote"
        if label:
            p = soup.new_tag("p")
            b = soup.new_tag("strong")
            b.string = f"[{label}]"
            p.append(b)
            ad.insert(0, p)
    for s in root.select("details > summary"):
        if s.find(re.compile("^h[1-6]$")):
            s.unwrap()
        else:
            b = soup.new_tag("strong")
            b.extend(list(s.contents))
            s.clear()
            s.append(b)
            s.name = "p"
    # GFM cells are one line: flatten lists and paragraphs inside them.
    for cell in root.select("td, th"):
        for li in cell.select("li"):
            li.insert(0, "• ")
            li.append(BR)
            li.unwrap()
        for block in cell.select("p"):
            block.append(BR)
            block.unwrap()
        for br in cell.select("br"):
            br.replace_with(BR)
        for box in cell.select("ul, ol, div"):
            box.unwrap()


def to_md(root):
    md = clean_text(Converter().convert_soup(root))
    md = re.sub(rf"\s*{BR}\s*", "<br>", md)
    md = re.sub(r"(?:<br>)+ *\|", " |", md)
    md = re.sub(r"[ \t]+$", "", md, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


def split_survey(root, soup):
    """Turn answer bars into tables, and move individual reports into their own document."""
    for block in root.select(".svr-summary-block"):
        q = block.select_one(".svr-summary-q")
        q.name = "h2"
        q["id"] = block.get("id", "")
        table = soup.new_tag("table")
        for cells in [("Answer", "Count")] + [
            (r.select_one(".svr-summary-label").get_text(), r.select_one(".svr-summary-count").get_text())
            for r in block.select(".svr-summary-row")
        ]:
            tr = soup.new_tag("tr")
            for c in cells:
                cell = soup.new_tag("th" if cells == ("Answer", "Count") else "td")
                cell.string = c.strip()
                tr.append(cell)
            table.append(tr)
        for r in block.select(".svr-summary-row"):
            r.decompose()
        block.append(table)
    cards = root.select(".svr-card")
    out = []
    for card in cards:
        lines = [f"## {card.select_one('time').get_text(strip=True)}"]
        for cell in card.select(".svr-cell"):
            a = cell.select_one(".svr-a")
            chips = a.select("span") if "svr-chips" in a.get("class", []) else []
            text = "; ".join(c.get_text(" ", strip=True) for c in chips) or a.get_text(" ", strip=True)
            question = cell.select_one(".svr-q").get_text(" ", strip=True)
            lines.append(f"- **{question}** {' '.join(text.split())}")
        out.append("\n".join(lines))
        card.decompose()
    return clean_text("\n\n".join(out)) + "\n", len(cards)


def convert(html, url, meta):
    """Return ({relative file: text}, problems, facts) for one rendered page."""
    soup = BeautifulSoup(html, "html.parser")
    crumbs = [c.get_text(" ", strip=True) for c in soup.select(".breadcrumbs__item")]
    root = soup.select_one(".theme-doc-markdown") or soup.select_one("article")
    if root is None:
        return {}, ["no article element"], {}
    for el in root.select(CHROME):
        el.decompose()
    for c in root.find_all(string=lambda s: type(s) is not NavigableString):
        c.extract()  # HTML comments left by React

    # The collapsed card header repeats two answers of the same card: count them once.
    source = BeautifulSoup(str(root), "html.parser")
    for kv in source.select(".svr-card summary .svr-kv"):
        kv.decompose()
    expected = words(source.get_text(" "))
    # A tag boundary inside a word ("<b>a</b>b") adds a false split: accept either reading.
    expected_joined = words(source.get_text(""))
    n_img = len(root.select("img"))

    title = root.select_one("h1").get_text(" ", strip=True)
    export = root.select_one(".svr-head, .surveysSyncNote")
    export = re.search(r"(\d\d)\.(\d\d)\.(\d{4})", export.get_text(" ")) if export else None
    slug = slug_of(url)
    responses, n_cards = split_survey(root, soup) if root.select_one(".svr-card") else ("", 0)
    prepare(root, soup, url)
    body = to_md(root)

    front = {
        "title": yaml_str(title),
        "url": url,
        "section": yaml_str(crumbs[1] if len(crumbs) > 2 else ""),
        "description": yaml_str(meta["description"]),
        "site_updated": meta["lastmod"] or "unknown",
        "downloaded_at": meta["downloaded_at"],
    }
    if meta["unlisted"]:
        front["in_sitemap"] = "false"
    if "/archive/" in url:
        front["archived"] = "true"
    if export:
        front["survey_data_as_of"] = "-".join(reversed(export.groups()))
    if n_cards:
        front["survey_reports"] = n_cards

    def doc(extra, text):
        return "---\n" + "".join(f"{k}: {v}\n" for k, v in {**front, **extra}.items()) + "---\n\n" + text

    files = {f"{slug}.md": doc({"responses_file": f"{slug.split('/')[-1]}.responses.md"} if n_cards else {}, body)}
    if n_cards:
        head = f"# {title}: individual reports\n\nSource: {url}#svr-table\n\n"
        files[f"{slug}.responses.md"] = doc({}, head + responses)

    problems = []
    got = md_words(body + responses)
    lost = {w: n for w, n in (expected - got).items() if (expected_joined - got).get(w)}
    if lost:
        problems.append(f"words lost: {dict(list(lost.items())[:12])}")
    if (n := len(re.findall(r"!\[", outside_code(body)))) != n_img:
        problems.append(f"images: {n_img} on the page, {n} in Markdown")
    if "email-protection" in body or re.search(r"\[email.protected\]", body):
        problems.append("masked e-mail left in the text")
    facts = dict(
        title=title, section=crumbs[1] if len(crumbs) > 2 else "", words=sum(expected.values()),
        images=n_img, reports=n_cards,
    )
    return files, problems, facts


async def read_sitemap(ctx):
    r = await ctx.request.get(f"{SITE}/sitemap.xml")
    if not r.ok:
        sys.exit(f"sitemap: HTTP {r.status}")
    soup = BeautifulSoup(await r.text(), "html.parser")
    entries = {}
    for u in soup.select("url"):
        lm = u.find("lastmod")
        entries[u.loc.get_text(strip=True)] = lm.get_text(strip=True) if lm else None
    if not entries:
        sys.exit("sitemap is empty")
    return entries


async def fetch(ctx, url):
    page = await ctx.new_page()
    try:
        for attempt in (1, 2, 3):
            try:
                r = await page.goto(url, wait_until="load", timeout=60_000)
                if r.status != 200:
                    raise RuntimeError(f"HTTP {r.status}")
                # Cloudflare masks e-mails in the server HTML; its script restores them in the browser.
                await page.wait_for_function(
                    "document.querySelector('main h1') && !document.querySelector('main .__cf_email__')",
                    timeout=15_000,
                )
                await page.wait_for_timeout(300)
                return await page.evaluate(
                    """() => ({
                        html: document.querySelector('main').outerHTML,
                        description: document.querySelector('meta[name=description]')?.content || '',
                        links: [...document.querySelectorAll('a[href]')].map(a => a.href),
                    })"""
                )
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(2 * attempt)
    finally:
        await page.close()


def front_of(path):
    head = path.read_text().split("---\n", 2)[1]
    return dict(line.split(": ", 1) for line in head.splitlines())


def write_index():
    """references/index.md: every page by site section, one line each."""
    groups = {}
    for f in sorted(PAGES.rglob("*.md")):
        if f.name.endswith(".responses.md"):
            continue
        m = front_of(f)
        rel = f.relative_to(REF).as_posix()
        section = "Archive (superseded rules)" if "archived" in m else "Surveys" if "/surveys" in rel else json.loads(m["section"]) or "No section"
        groups.setdefault(section, []).append(
            f"- [{json.loads(m['title'])}]({rel}) (updated {m['site_updated']}): {json.loads(m['description'])}"
        )
    text = "# Index of ponaehali.am pages\n\nGenerated by scripts/crawl.py. File name = page slug.\n"
    for name, lines in sorted(groups.items()):
        text += f"\n## {name}\n\n" + "\n".join(lines) + "\n"
    (REF / "index.md").write_text(text)


def verify(sitemap):
    """Compare local files with the live sitemap; return the list of problems."""
    want = {slug_of(u): lm for u, lm in sitemap.items() if u not in SKIP}
    have = {
        f.relative_to(PAGES).with_suffix("").as_posix(): front_of(f)
        for f in PAGES.rglob("*.md")
        if not f.name.endswith(".responses.md")
    }
    unlisted = {s for s, m in have.items() if m.get("in_sitemap") == "false"}
    missing, orphan = sorted(want.keys() - have.keys()), sorted(have.keys() - want.keys() - unlisted)
    stale = sorted(s for s in want.keys() & have.keys() if (want[s] or "unknown") != have[s]["site_updated"])
    print(f"sitemap: {len(sitemap)} URLs, skipped on purpose: {len(sitemap) - len(want)}, local pages: {len(have)}, "
          f"of them found by links and absent from the sitemap: {len(unlisted)}")
    for u, why in SKIP.items():
        print(f"  skipped {u}: {why}")
    if not any(s.startswith("surveys/") for s in have):
        # The published repository leaves the reports out: the site's licence does not cover them.
        missing = [s for s in missing if not s.startswith("surveys/")]
        print("  community reports are not downloaded: a full run without --check fetches them")
    problems = [f"missing: {s}" for s in missing]
    problems += [f"no longer in the sitemap (remove the file by hand if it is gone from the site): {s}" for s in orphan]
    problems += [f"changed on the site since the download: {s}" for s in stale]
    return problems


async def main():
    check_only = "--check" in sys.argv[1:]
    problems = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(locale="ru-RU", timezone_id="Asia/Yerevan")
        await ctx.route(
            "**/*",
            lambda r: r.abort() if r.request.resource_type in ("image", "font", "media") else r.continue_(),
        )
        sitemap = await read_sitemap(ctx)
        if not check_only:
            sem, linked, facts = asyncio.Semaphore(6), {}, {}

            async def one(url, lastmod):
                async with sem:
                    try:
                        got = await fetch(ctx, url)
                    except Exception as e:
                        problems.append(f"{url}: not downloaded: {str(e)[:200]}")
                        return
                now = datetime.now().astimezone().isoformat(timespec="seconds")
                files, bad, facts[url] = convert(
                    got["html"], url, dict(description=got["description"], lastmod=lastmod, downloaded_at=now,
                                          unlisted=url not in sitemap)
                )
                for link in got["links"]:
                    parts = urlsplit(link)
                    if parts.netloc == urlsplit(SITE).netloc:
                        linked.setdefault(SITE + (unquote(parts.path).rstrip("/") or "/"), url)
                if bad:
                    problems.extend(f"{url}: {b}" for b in bad)
                    return
                for rel, text in files.items():
                    path = PAGES / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text)

            seen = set(SKIP)
            queue = dict(sitemap)
            while queue := {u: lm for u, lm in queue.items() if u not in seen}:
                seen |= queue.keys()
                await asyncio.gather(*(one(u, lm) for u, lm in queue.items()))
                # Then the pages the site links to but does not list; /go/ is closed by robots.txt.
                queue = {u: None for u in linked if not re.match(rf"{SITE}/(go|assets|cdn-cgi|img|files)(/|$)", u)}
            for u in sorted(facts.keys() - sitemap.keys()):
                print(f"  absent from the sitemap, linked from {linked[u]}: {u}")
            write_index()
            print(
                f"downloaded: {len(facts)} pages, {sum(f.get('words', 0) for f in facts.values())} words, "
                f"{sum(f.get('images', 0) for f in facts.values())} images (links only), "
                f"{sum(f.get('reports', 0) for f in facts.values())} survey reports"
            )
        await browser.close()
    problems += verify(sitemap)
    ok = "OK: the local copy matches the sitemap" + ("" if check_only else ", no text was lost in conversion")
    print("\n".join(["PROBLEMS:"] + problems) if problems else ok)
    sys.exit(bool(problems))


if __name__ == "__main__":
    asyncio.run(main())
