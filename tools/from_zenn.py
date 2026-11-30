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


def toc(i):
    """the list of all articles, as 「【第N回】title」, with this one (i) in bold and unlinked.
    A bullet list, because Qiita numbers an ordered list from 1 even when it starts at 0."""
    items = []
    for k, c in enumerate(chapters):
        t = chapter_title(c)
        items.append(f"- **【第{k}回】{t}（この記事）**" if k == i else f"- 【第{k}回】[{t}]({url(c)})")
    return "\n".join(items)


def animation(ch):
    """the chapter's first animation (gif), in its 概要 if there is one there, for the 次回 section"""
    text = open(os.path.join(BOOK, ch + ".md")).read()
    o = re.search(r"^## 概要\n.*?(?=^## )", text, re.M | re.S)
    gifs = re.findall(r"/images/smabo/([\w.-]+\.gif)", o.group(0) if o else "") or \
        re.findall(r"/images/smabo/([\w.-]+\.gif)", text)
    return gifs[0] if gifs else None


LOGO = "![手のひらサイズのスマホロボット smabo（スマボ）](/images/smabo/hero_jp.webp)"


def convert(i, ch):
    if ch == "introduction":
        # the first article is written for Qiita (tools/introduction.md), not taken from the book
        body = open(os.path.join(ROOT, "tools", "introduction.md")).read().strip()
    else:
        text = open(os.path.join(BOOK, ch + ".md")).read()
        body = re.match(r"---\n.*?\n---\n(.*)", text, re.S).group(1).strip()
        body = re.sub(r"^必要な構成：.*\n+", "", body)
        # the roadmap section: the chapters to do first go in a note
        m = re.search(r"^## ロードマップ\n\n本ページは、以下ロードマップ「[^」\n]*」のガイドページです。\n\n"
                     r"(?:また、(本ページは[^\n]*)\n\n)?(!\[[^\n]*\]\(/images/smabo/[^\n]*\))\n+", body, re.M)
        if not m:
            raise SystemExit(f"{ch}: roadmap section not found")
        before = ""
        if m.group(1):
            # link the chapter names the book left unlinked (「smabo-app」 -> 「[smabo-app](./smabo-app)」)
            names = {chapter_title(c).split(" ", 1)[-1]: c for c in chapters}
            note = re.sub(r"「([^」\[]+)」", lambda n: f"「[{n.group(1)}](./{names[n.group(1)]})」"
                          if n.group(1) in names else n.group(0), m.group(1))
            before = f"\n\n:::note info\n{note}\n:::"
        rest = body[m.end():]  # the lead sentence before the roadmap is dropped
        # the 概要 section goes first
        o = re.search(r"^## 概要\n.*?(?=^## )", rest, re.M | re.S)
        if not o:
            raise SystemExit(f"{ch}: 概要 section not found")
        top = o.group(0).strip()
        # the system diagram in 概要: dropped where 概要 shows the feature in an animation, otherwise
        # (the articles on a component itself, such as smabo-brain) moved to the bottom of 概要
        sysfig = re.search(r"\n*(!\[smabo システム構成図[^\]]*\]\([^)]*\))", top)
        if sysfig:
            top = top[:sysfig.start()] + top[sysfig.end():]
            if ".gif" not in top:
                top = top.rstrip() + "\n\n" + sysfig.group(1)
        # the roadmap figure is dropped
        # the note on the chapters to do first goes right under the 概要 heading
        if before:
            top = top.replace("## 概要\n\n", f"## 概要\n\n{before.strip()}\n\n", 1)
        body = top + "\n\n" + (rest[:o.start()] + rest[o.end():]).strip()
        # the 次回 section (the roadmap with the next chapters) is dropped: the article ends with the
        # links to the previous / next article and the table of contents
        n = re.search(r"^## 次回\n", body, re.M)
        if not n or re.search(r"^## ", body[n.end():], re.M):
            raise SystemExit(f"{ch}: 次回 is not the last section")
        body = body[:n.start()].strip()
    if ch != "introduction":
        # the articles 1- start with the smabo logo (the hero image of the site; 第 0 回 has it in its text)
        body = LOGO + "\n\n" + body
        # and the guides 1- with what the series is, linking to 第 0 回
        body = (f"本記事は、スマホロボット「smabo」の制作ガイドです\n\n:::note info\n"
                f"初回記事：[【第0回】{chapter_title('introduction')}]({url('introduction')})\n:::\n\n" + body)
    body = re.sub(r"!\[([^\]]*)\]\(/images/smabo/([^)\s]+)(?: =(\d+)x)?\)", image, body)
    body = re.sub(r"\]\(\./([\w-]+)\)", lambda m: f"]({url(m.group(1))})", body)
    body = re.sub(r"^(\*\*スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。\*\*)$",
                  r":::note info\n\1\n:::", body, flags=re.M)
    body = re.sub(r"^:::message alert\s*$", ":::note alert", body, flags=re.M)
    body = re.sub(r"^:::message\s*$", ":::note info", body, flags=re.M)
    # a blank line under an image followed by text, since Qiita leaves little space there
    body = re.sub(r"^((?:!\[[^\n]*\]\([^\n]*\)|<img [^\n]*>))\n\n(?=[^\s#!<:|`-])", r"\1\n<br>\n\n", body, flags=re.M)
    if re.search(r"/images/smabo/|\]\(\./|^:::message", body, re.M):
        raise SystemExit(f"{ch}: Zenn syntax left")

    # the end: the next article (with its first animation) and the table of contents
    foot = ""
    if i < N - 1:
        nxt = chapters[i + 1]
        foot = f"# 次回\n\n次回は「[【第{i + 1}回】{chapter_title(nxt)}]({url(nxt)})」について解説します。"
        gif = animation(nxt)
        if gif:
            foot += "\n\n" + re.sub(r"!\[([^\]]*)\]\(/images/smabo/([^)\s]+)(?: =(\d+)x)?\)", image, f"![](/images/smabo/{gif})")
        foot += "\n\n"
    foot += "# 目次\n\n" + toc(i)

    title = f"【{SERIES} 第{i}回】{chapter_title(ch)}"
    old = front(article_path(ch))
    fm = {"title": [f"title: '{title}'"], "tags": ["tags:"] + [f"  - {t}" for t in TAGS]}
    defaults = {"private": "false", "updated_at": "''", "id": "null", "organization_url_name": "null",
                "slide": "false", "ignorePublish": "true", "posting_campaign_uuid": "null",
                "agreed_posting_campaign_term": "false"}
    for k in KEYS[2:]:
        fm[k] = old.get(k, [f"{k}: {defaults[k]}"])
    lines = [l for k in KEYS for l in fm[k]]
    body = body.strip()
    open(article_path(ch), "w").write("---\n" + "\n".join(lines) + "\n---\n" + body + "\n\n" + foot + "\n")


for i, ch in enumerate(chapters):
    convert(i, ch)
print("articles:", N)
