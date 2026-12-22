# ponaehali-am

Скилл для Claude, ChatGPT, Gemini и Grok, который отвечает на вопросы о жизни в Армении по статьям [ponaehali.am](https://ponaehali.am): ВНЖ, соцномер, регистрация, банки, переводы, ИП, налоги, загранпаспорта. После утверждений он ставит ссылки на статьи, а в конце пишет, когда их обновили на сайте и когда скачали.

*A skill for Claude, ChatGPT, Gemini and Grok that answers questions about immigrating to Armenia from the articles of ponaehali.am, with links and dates. Unofficial.*

> **Я не имею отношения к сайту ponaehali.am.** Не я писал эти статьи, и авторы сайта этот скилл не делали, не проверяли и не поддерживают. Вопросы по скиллу задавайте [здесь, в issues](https://github.com/ilianovi3/ponaehali-am/issues), а не им.

## Установка

### Claude Code

```bash
claude plugin marketplace add ilianovi3/ponaehali-am
claude plugin install ponaehali-am@ponaehali-am
```

Откройте новую сессию и спрашивайте.

### Приложение Claude и claude.ai

1. Скачайте `ponaehali-am.skill` из [последнего релиза](https://github.com/ilianovi3/ponaehali-am/releases/latest).
2. Включите выполнение кода: **Settings → Capabilities**.
3. Откройте [claude.ai/plugins](https://claude.ai/plugins), нажмите **Add → Upload plugin** и выберите файл. Если вместо этого раздела у вас **Customize → Skills**, нажмите **+ → Create skill → Upload a skill**.

Файл `.skill` представляет собой обычный ZIP-архив. Если Claude его не принимает, поменяйте расширение на `.zip`.

### ChatGPT

Скиллы в ChatGPT на сайте можно загружать только на тарифах Business, Enterprise, Edu и Healthcare: **Plugins → Skills → Add → Upload from your computer**. Берите `ponaehali-am.skill` из [последнего релиза](https://github.com/ilianovi3/ponaehali-am/releases/latest), при необходимости с расширением `.zip`.

На остальных тарифах, включая бесплатный, создайте проект с файлами базы:

1. Скачайте `ponaehali-am-chat-files.zip` из [последнего релиза](https://github.com/ilianovi3/ponaehali-am/releases/latest) и распакуйте.
2. Создайте в ChatGPT проект и добавьте в него три файла `.md`. На бесплатном тарифе это весь дневной лимит загрузок.
3. Откройте **Project settings** и вставьте в поле **Instructions** текст из `instructions.txt`.

Те же три файла и инструкция подойдут любому чату, который отвечает по загруженным файлам.

### Gemini

1. Скачайте `ponaehali-am-gemini-grok.zip` из [последнего релиза](https://github.com/ilianovi3/ponaehali-am/releases/latest).
2. На компьютере откройте [gemini.google.com](https://gemini.google.com), затем **Customize → Skills → Create → Upload**.
3. Выберите архив и нажмите **Create**.

Скиллы в Gemini доступны с 18 лет в личных аккаунтах Google. В мобильном приложении загрузить архив нельзя.

### Grok

Откройте [grok.com/skills](https://grok.com/skills) и импортируйте `ponaehali-am-gemini-grok.zip`. Подробной инструкции у xAI нет, поэтому названия кнопок могут отличаться.

### Codex, Gemini CLI, Grok Build и другие агенты в терминале

```bash
# Codex
codex plugin marketplace add ilianovi3/ponaehali-am
codex plugin add ponaehali-am@ponaehali-am

# Gemini CLI
gemini skills install https://github.com/ilianovi3/ponaehali-am.git --path skills/ponaehali-am

# Grok Build, Antigravity CLI и другие через GitHub CLI, около минуты
gh skill install ilianovi3/ponaehali-am ponaehali-am --agent grok
gh skill install ilianovi3/ponaehali-am ponaehali-am --agent antigravity-cli
```

Codex по умолчанию видит только название скилла, поэтому вызывайте его явно: `$ponaehali-am сколько стоит открыть ИП?`

### Примеры вопросов

- Сколько стоит открыть ИП в Ереване?
- Можно ли податься на ВНЖ с внутренним паспортом?
- Какие банки чаще отказывают в счёте?

## Что внутри

Всё лежит в `skills/ponaehali-am/`:

- `SKILL.md`: правила, по которым скилл ищет и отвечает.
- `references/pages/`: 151 страница сайта в Markdown. В начале каждой указаны адрес, дата обновления на сайте и дата скачивания.
- `references/guide/`: заметки к базе. Где статьи расходятся друг с другом, что устарело и что показывают опросы сообщества.
- `scripts/crawl.py`: скачивает сайт заново и проверяет, что ничего не потерялось.

Файлы для релиза собирает `python3 tools/build_release.py` из последнего коммита.

## Обновление базы

Свежую копию можно скачать самому. Нужны Claude Code или терминал и [uv](https://docs.astral.sh/uv/). Из папки скилла:

```bash
uvx playwright@1.61.0 install chromium-headless-shell   # один раз
uv run scripts/crawl.py --check                         # что изменилось на сайте
uv run scripts/crawl.py                                 # скачать всё заново, около минуты
```

## Чего здесь нет

- Отчётов участников сообщества. Лицензия сайта на них не распространяется, поэтому в репозитории только обзор с подсчётами. Скрипт скачает сами отчёты на ваш компьютер, если они нужны вам лично. Публиковать их не стоит.
- Скриншотов. Вместо них стоят ссылки на сайт.

## Авторы и лицензия

Статьи написало [сообщество ponaehali.am](https://ponaehali.am). Они опубликованы под лицензией [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): копировать можно в некоммерческих целях и со ссылкой на оригинал. Здесь статьи автоматически переведены в Markdown, адрес оригинала указан в начале каждого файла.

Остальное в репозитории (заметки, скилл, скрипт) распространяется на тех же условиях, полный текст в файле [LICENSE](LICENSE).

Если вы один из авторов сайта и хотите что-то убрать или поправить, [напишите в issues](https://github.com/ilianovi3/ponaehali-am/issues).

Статьи описывают опыт людей и быстро устаревают. Прежде чем платить пошлину или подавать документы, проверьте всё в ведомстве или у специалиста.
