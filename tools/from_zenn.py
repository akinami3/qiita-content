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
# each article's title (before 【smabo 製作ガイド 第N回】) and tags (at most 5, all existing Qiita tags),
# written so that people who do not know smabo can tell what the article does
ARTICLES = {
    "introduction": ("スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット",
                     ["ロボット", "3Dプリンタ", "電子工作", "ESP32", "個人開発"]),
    "smabo-web": ("スマホロボットをブラウザから操作・可視化する",
                  ["ロボット", "websocket", "IoT", "電子工作", "個人開発"]),
    "smabo-app": ("スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）",
                  ["Flutter", "Android", "スマートフォン", "ロボット", "個人開発"]),
    "smabo-face": ("スマホロボットの顔を制御する",
                   ["Flutter", "スマートフォン", "ロボット", "電子工作", "個人開発"]),
    "smabo-sensors": ("スマホロボットのセンサ情報を可視化する",
                      ["Flutter", "スマートフォン", "IoT", "ロボット", "個人開発"]),
    "audioproc": ("スマホロボットに音声認識と発話をさせる",
                  ["音声認識", "Flutter", "スマートフォン", "ロボット", "個人開発"]),
    "imgproc": ("スマホロボットにスマホのカメラで物体を認識させる",
                ["画像認識", "Flutter", "スマートフォン", "ロボット", "個人開発"]),
    "base": ("スマホロボットの土台を3Dプリントする",
             ["3Dプリンタ", "Fusion360", "3DCAD", "ロボット", "電子工作"]),
    "smabo-mcu": ("スマホロボットをESP32で制御する",
                    ["ESP32", "micropython", "電子工作", "IoT", "ロボット"]),
    "hand": ("スマホロボットのハンドをサーボモータで動かす（SG90）",
             ["ESP32", "micropython", "サーボモータ", "PCA9685", "電子工作"]),
    "neck": ("スマホロボットにサーボモータで首振りさせる（MG996R）",
             ["ESP32", "micropython", "サーボモータ", "画像認識", "電子工作"]),
    "mobile": ("スマホロボットに移動ロボットの機能を追加する（ttモータ）",
               ["ESP32", "micropython", "画像認識", "ロボット", "電子工作"]),
    "arm": ("スマホロボットにロボットアームの機能を追加する（SG90）",
            ["ロボットアーム", "ESP32", "micropython", "サーボモータ", "電子工作"]),
    "encmobile": ("スマホロボットの自己位置をオドメトリで推定する（DG01D-E）",
                  ["ESP32", "micropython", "モーター", "ロボット", "電子工作"]),
    "smabo-ros": ("スマホロボットをROS 2と連携する",
                 ["ROS2", "ROS", "Python", "Docker", "ロボット"]),
    "nav": ("スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）",
            ["ROS2", "navigation2", "SLAM", "Lidar", "ロボット"]),
    "plan": ("スマホロボットでロボットアームの動作計画をする（MoveIt2）",
             ["ROS2", "Moveit2", "ロボットアーム", "ROS", "ロボット"]),
}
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
        return SITE + "/ja/"
    page = {"smabo-face": "smabo_face", "smabo-sensors": "smabo_sensors"}.get(ch, ch)
    return f"{SITE}/ja/guides/{page}/"    # the Japanese guides are under /ja/ (English is the default)


# the name of each chapter on the roadmap figure (the site's public/js/roadmap.js: icon and label).
# The table of contents and 次回 show it before the article title, so readers can find the article on the figure.
ROADMAP = {
    "introduction": "smabo とは",
    "smabo-app": "📱 smabo-app", "smabo-web": "🖥️ smabo-web",
    "smabo-face": "😊 smaboの顔", "smabo-sensors": "📲 スマホセンサ", "audioproc": "🎤 音声処理",
    "imgproc": "👁️ 画像処理", "base": "🧩 ベースパーツの作成", "smabo-mcu": "🔌 smabo-mcu",
    "hand": "🤏 ハンド", "neck": "🔄 首振り", "mobile": "🚗 移動ロボット", "arm": "🦾 ロボットアーム",
    "encmobile": "⚙️ エンコーダ付", "smabo-ros": "🤖 smabo-ros", "nav": "🗺️ ナビゲーション", "plan": "📐 動作計画",
}


def entry(k, c, link=True):
    """「【第N回】<roadmap name>：[<article title>](url)」"""
    name = ARTICLES[c][0]
    return f"【第{k}回】{ROADMAP[c]}：" + (f"[{name}]({url(c)})" if link else name)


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
    """the list of all articles, as 「【第N回】<roadmap name>：title」, with this one (i) in bold and unlinked.
    A bullet list, because Qiita numbers an ordered list from 1 even when it starts at 0."""
    return "\n".join(f"- **{entry(k, c, link=False)}（この記事）**" if k == i else f"- {entry(k, c)}"
                     for k, c in enumerate(chapters))


def animation(ch):
    """the chapter's first animation (gif), in its 概要 if there is one there, for the 次回 section"""
    text = open(os.path.join(BOOK, ch + ".md")).read()
    text = re.split(r"^## 次回\n", text, flags=re.M)[0]  # not the next chapter's GIF in the book's 次回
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
        # the book's chapters already have the series layout (zenn-content tools/convert.py restructure()):
        # 概要 first, the chapters to do first in a message, 次回 last
        text = open(os.path.join(BOOK, ch + ".md")).read()
        body = re.match(r"---\n.*?\n---\n(.*)", text, re.S).group(1).strip()
        if not body.startswith("## 概要\n"):
            raise SystemExit(f"{ch}: the chapter does not start with 概要")
    # the book's 次回 is replaced by the one below (with 【第N回】)
    n = re.search(r"^## 次回\n", body, re.M)
    if n:
        if re.search(r"^## ", body[n.end():], re.M):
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
        foot = f"# 次回\n\n次回は「{entry(i + 1, nxt)}」について解説します。"
        gif = animation(nxt)
        if gif:
            foot += "\n\n" + re.sub(r"!\[([^\]]*)\]\(/images/smabo/([^)\s]+)(?: =(\d+)x)?\)", image, f"![](/images/smabo/{gif})")
        foot += "\n\n"
    foot += "# 目次\n\n" + toc(i)
    if ch != "introduction":   # 第0回 already shows the whole roadmap in its body
        # the roadmap with this article highlighted: the site's page-top roadmap (<site page>-rmap-0.png)
        # the book's diagrams carry a revision suffix (zenn-content tools/convert.py RMAP_REV for the roadmaps)
        rmap = next((f for p in (ch, ch.replace('smabo-', 'smabo_', 1)) for r in ("_v6", "_v5", "_v4", "_v3", "_v2", "")
                     for f in (f"{p}-rmap-0{r}.png",)
                     if os.path.exists(os.path.join(a.zenn, "images", "smabo", f))), None)
        if not rmap:
            raise SystemExit(f"{ch}: no roadmap image <page>-rmap-0.png")
        foot += "\n\n" + re.sub(r"!\[([^\]]*)\]\(/images/smabo/([^)\s]+)(?: =(\d+)x)?\)", image,
                                f"![smabo 製作ガイドのロードマップ図（{ROADMAP[ch]} を強調）](/images/smabo/{rmap} =400x)")

    name, tags = ARTICLES[ch]
    title = f"{name}【{SERIES} 第{i}回】"
    old = front(article_path(ch))
    fm = {"title": [f"title: '{title}'"], "tags": ["tags:"] + [f"  - {t}" for t in tags]}
    defaults = {"private": "false", "updated_at": "''", "id": "null", "organization_url_name": "null",
                "slide": "false", "ignorePublish": "true", "posting_campaign_uuid": "null",
                "agreed_posting_campaign_term": "false"}
    for k in KEYS[2:]:
        fm[k] = old.get(k, [f"{k}: {defaults[k]}"])
    lines = [l for k in KEYS for l in fm[k]]
    body = body.strip()
    open(article_path(ch), "w").write("---\n" + "\n".join(lines) + "\n---\n" + body + "\n\n" + foot + "\n")


if set(ARTICLES) != set(chapters) or set(ROADMAP) != set(chapters):
    raise SystemExit(f"ARTICLES and the book's chapters differ: {set(ARTICLES) ^ set(chapters)}")
for i, ch in enumerate(chapters):
    convert(i, ch)
print("articles:", N)
