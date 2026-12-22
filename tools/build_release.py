#!/usr/bin/env python3
"""Build the release files from the last commit: python3 tools/build_release.py [output folder]

ponaehali-am.skill              skill folder at the root of the archive (Claude)
ponaehali-am-gemini-grok.zip    SKILL.md at the root of the archive, no script (Gemini, Grok)
ponaehali-am-chat-files.zip     three merged files and an instruction for chats without skills
                                (three because ChatGPT Free takes 3 uploads a day)

Only committed files are read: the community reports lie next to them on disk and are never published.
"""

import io
import re
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = "skills/ponaehali-am/"
SITE = "https://ponaehali.am/"

# Topic anchors of home.md, by prefix. Everything else goes to the first file.
TOPICS = {
    "1-residence-documents-moving": (),
    "2-banks-transfers-investments": ("banki-", "mezhdunarodnye-perevody", "investitsii"),
    "3-sole-proprietor-taxes": ("rabota-v-kachestve-ip", "nalogooblozhenie"),
}
GUIDES = {
    "1-residence-documents-moving": ("residence", "passports-moving-surveys", "surveys"),
    "2-banks-transfers-investments": ("banks", "transfers-and-misc"),
    "3-sole-proprietor-taxes": ("sole-proprietor", "taxes"),
}
FILE_HEAD = """# ponaehali.am knowledge base, part {name}

Articles by the ponaehali.am community, CC BY-NC-SA 4.0, converted to Markdown and merged into one file.
The "Reading notes" parts are not from the site. Unofficial: https://github.com/ilianovi3/ponaehali-am
The "Source:" line under a heading is the link to that exact section.
"""


def committed_files() -> dict[str, bytes]:
    tar = subprocess.run(
        ["git", "-C", str(ROOT), "archive", "--format=tar", "HEAD", SKILL], check=True, capture_output=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(tar)) as archive:
        files = {m.name.removeprefix(SKILL): archive.extractfile(m).read() for m in archive if m.isfile()}
    reports = [name for name in files if name.startswith("references/pages/surveys/") or ".responses" in name]
    assert not reports, f"community reports must not be published: {reports[:3]}"
    return files


def write_zip(path: Path, files: dict[str, bytes]) -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            archive.writestr(name, data)
    print(f"{path.name}: {len(files)} files, {path.stat().st_size / 1e6:.1f} MB")


def with_sources(text: str, url: str, dates: str) -> str:
    """Put the full link under every heading: a search in a merged file returns fragments without the page header."""
    out, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        heading = None if fenced else re.match(r"(#+ .*?)(?:\s*\{#([^}]+)\})?\s*$", line)
        if heading:
            link = f"{url}#{heading[2]}" if heading[2] else url
            out += [heading[1], "", f"Source: {link} | {dates}"]
        else:
            out.append(line)
    return "\n".join(out).strip()


def merged_page(text: str) -> str:
    header, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    meta = dict(re.findall(r'^(\w+): "?(.*?)"?$', header, re.M))
    dates = f"site updated {meta['site_updated']} | downloaded {meta['downloaded_at'][:10]}"
    if meta.get("archived") == "true":
        dates += " | ARCHIVED, superseded rules"
    return with_sources(body, meta["url"], dates)


def merged_guide(text: str, slugs: set[str]) -> str:
    """Replace `alias#anchor` and `slug#anchor` with full links: the alias list may not be in the same fragment."""
    links = {slug: slug for slug in slugs}
    links |= {alias: slug for alias, slug in re.findall(r"([\w-]+)\s*=\s*([a-z0-9/-]+)", text) if slug in slugs}
    text = re.sub(
        r"(?<![\w/.-])([\w/-]+)#(?=[\w-])", lambda m: f"{SITE}{links[m[1]]}#" if m[1] in links else m[0], text
    )
    return re.sub(r"^# ", "# Reading notes: ", text, count=1, flags=re.M).strip()


def chat_files(files: dict[str, bytes]) -> dict[str, bytes]:
    pages = {
        name.removeprefix("references/pages/").removesuffix(".md"): data.decode()
        for name, data in files.items()
        if name.startswith("references/pages/")
    }
    topic_of, topic = {}, ""
    for line in pages["home"].splitlines():
        if heading := re.match(r"## .*\{#([^}]+)\}", line):
            topic = heading[1]
        for slug in re.findall(re.escape(SITE) + r"([a-z0-9/-]+)", line):
            topic_of.setdefault(slug, topic)

    default = next(iter(TOPICS))
    parts: dict[str, list[str]] = {name: [] for name in TOPICS}
    for name, guides in GUIDES.items():
        parts[name] += [merged_guide(files[f"references/guide/{g}.md"].decode(), set(pages)) for g in guides]
    for slug, text in sorted(pages.items()):
        prefix = topic_of.get(slug, "")
        name = next((n for n, starts in TOPICS.items() if starts and prefix.startswith(starts)), default)
        parts[name].append(merged_page(text))

    merged = {
        f"ponaehali-am-{name}.md": "\n\n---\n\n".join([FILE_HEAD.format(name=name), *texts]) + "\n"
        for name, texts in parts.items()
    }
    everything = "\n".join(merged.values())
    for slug, text in pages.items():
        url = re.search(r"^url: (.*)$", text, re.M)[1]
        assert f"Source: {url} |" in everything, f"page lost: {slug}"
    guides_used = {g for names in GUIDES.values() for g in names}
    guides_there = {Path(n).stem for n in files if n.startswith("references/guide/")}
    assert guides_used == guides_there, f"guide files not merged: {guides_there ^ guides_used}"

    out = {name: text.encode() for name, text in merged.items()}
    out["instructions.txt"] = (ROOT / "tools/chat-instructions.txt").read_bytes()
    return out


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "local/release")
    out.mkdir(parents=True, exist_ok=True)
    files = committed_files()
    write_zip(out / "ponaehali-am.skill", {f"ponaehali-am/{name}": data for name, data in files.items()})
    no_script = {name: data for name, data in files.items() if not name.startswith("scripts/")}
    write_zip(out / "ponaehali-am-gemini-grok.zip", no_script)
    write_zip(out / "ponaehali-am-chat-files.zip", chat_files(files))


if __name__ == "__main__":
    main()
