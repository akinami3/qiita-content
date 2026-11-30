"""Make the Qiita articles (public/smabo-*.md) from the Zenn book smabo-robot-guide.

    python3 tools/from_zenn.py <zenn-content dir> [--qiita-user NAME]

Qiita has no books, so each chapter becomes one article, with a note at the top and links at the
bottom to the previous / next article and to the first article (the table of contents).

- Images: copied from <zenn-content>/images/smabo/ into images/ and shown from this repository on
  GitHub (raw.githubusercontent.com), because Qiita CLI cannot upload images.
- Links between chapters: to the Qiita article once it has an id (needs --qiita-user), otherwise to
  the same guide on the smabo site. Run this again after the first publish to switch them to Qiita.
- Front matter: id, updated_at, private, ignorePublish and the rest are kept from the existing file,
  so running this again only updates the title, tags and body. New articles start with
  ignorePublish: true, so pushing does not publish them until you set it to false.
"""
import argparse
import os
import re
import shutil

ap = argparse.ArgumentParser()
ap.add_argument("zenn")
ap.add_argument("--qiita-user", help="your Qiita user name, for links to articles that have an id")
ap.add_argument("--image-base", default="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/")
a = ap.parse_args()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = os.path.join(a.zenn, "books", "smabo-robot-guide")
SITE = "https://smabo-smartphone-robot.github.io"
SERIES = "smabo 製作ガイド"
TAGS = ["ロボット", "ESP32", "ROS2", "Python", "3Dプリンタ"]
# front matter keys in the order Qiita CLI writes them
KEYS = ["title", "tags", "private", "updated_at", "id", "organization_url_name", "slide",
        "ignorePublish", "posting_campaign_uuid", "agreed_posting_campaign_term"]

config = open(os.path.join(BOOK, "config.yaml")).read()
chapters = re.findall(r"^  - ([\w-]+)$", config.split("chapters:", 1)[1], re.M)
summary = re.search(r"^summary: \|\n((?:  .*\n|\n)+)", config, re.M).group(1)
summary = "\n".join(l[2:] for l in summary.splitlines()).strip().replace("本book", "この連載")
N = len(chapters)
os.makedirs(os.path.join(ROOT, "public"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)


def article_path(ch):
    return os.path.join(ROOT, "public", "smabo-" + ch.removeprefix("smabo-") + ".md")


def front(path):
    """the existing front matter as raw lines per key (kept as written)"""
    if not os.path.exists(path):
        return {}
    fm = re.match(r"---\n(.*?)\n---\n", open(path).read(), re.S).group(1)
    out, key = {}, None
    for line in fm.split("\n"):
        m = re.match(r"(\w+):(.*)$", line)
        if m:
            key = m.group(1)
            out[key] = [line]
        elif key:
            out[key].append(line)
    return out


def item_id(ch):
    v = front(article_path(ch)).get("id", ["id: null"])[0].split(":", 1)[1].strip()
    return None if v in ("null", "''", "") else v


def url(ch):
    """where a link to chapter ch goes: its Qiita article, or the same guide on the site"""
    i = item_id(ch)
    if i and a.qiita_user:
        return f"https://qiita.com/{a.qiita_user}/items/{i}"
    if ch == "introduction":
        return SITE + "/"
    page = {"smabo-face": "smabo_face", "smabo-sensors": "smabo_sensors"}.get(ch, ch)
    return f"{SITE}/guides/{page}/"


def chapter_title(ch):
    return re.search(r'^title: "(.*)"$', open(os.path.join(BOOK, ch + ".md")).read(), re.M).group(1)


def image(m):
    alt, name, width = m.group(1), m.group(2), m.group(3)
    src = os.path.join(a.zenn, "images", "smabo", name)
    shutil.copyfile(src, os.path.join(ROOT, "images", name))
    if width:
        return f'<img src="{a.image_base}{name}" alt="{alt}" width="{width}">'
    return f"![{alt}]({a.image_base}{name})"


def convert(i, ch):
    text = open(os.path.join(BOOK, ch + ".md")).read()
    body = re.match(r"---\n.*?\n---\n(.*)", text, re.S).group(1).strip()
    body = re.sub(r"!\[([^\]]*)\]\(/images/smabo/([^)\s]+)(?: =(\d+)x)?\)", image, body)
    body = re.sub(r"\]\(\./([\w-]+)\)", lambda m: f"]({url(m.group(1))})", body)
    body = re.sub(r"^:::message alert\s*$", ":::note alert", body, flags=re.M)
    body = re.sub(r"^:::message\s*$", ":::note info", body, flags=re.M)
    if ch == "introduction":
        body = body.replace("この本", "この連載")
        toc = "\n".join(f"{k + 1}. [{chapter_title(c)}]({url(c)})" for k, c in enumerate(chapters))
        body = f"{summary}\n\n{body}\n\n## 連載の目次\n\n{toc}"
    if re.search(r"/images/smabo/|\]\(\./|^:::message", body, re.M):
        raise SystemExit(f"{ch}: Zenn syntax left")

    toc_link = "目次はこの記事の最後にあります。" if i == 0 else f"[目次]({url('introduction')})"
    head = f":::note info\nこの記事は「{SERIES}」（全 {N} 回）の第 {i + 1} 回です。{toc_link}\n:::"
    nav = []
    if i > 0:
        nav.append(f"前の回: [{chapter_title(chapters[i - 1])}]({url(chapters[i - 1])})")
    if i < N - 1:
        nav.append(f"次の回: [{chapter_title(chapters[i + 1])}]({url(chapters[i + 1])})")
    foot = "---\n\n" + "  \n".join(nav) if nav else ""

    title = f"【{SERIES} {i + 1}/{N}】{chapter_title(ch)}"
    old = front(article_path(ch))
    fm = {"title": [f"title: '{title}'"], "tags": ["tags:"] + [f"  - {t}" for t in TAGS]}
    defaults = {"private": "false", "updated_at": "''", "id": "null", "organization_url_name": "null",
                "slide": "false", "ignorePublish": "true", "posting_campaign_uuid": "null",
                "agreed_posting_campaign_term": "false"}
    for k in KEYS[2:]:
        fm[k] = old.get(k, [f"{k}: {defaults[k]}"])
    lines = [l for k in KEYS for l in fm[k]]
    open(article_path(ch), "w").write("---\n" + "\n".join(lines) + "\n---\n" + head + "\n\n" + body + "\n\n" + foot + "\n")


for i, ch in enumerate(chapters):
    convert(i, ch)
print("articles:", N)
