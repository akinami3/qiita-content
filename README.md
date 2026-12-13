# qiita-content

Qiita の記事を [Qiita CLI](https://github.com/increments/qiita-cli) で管理するリポジトリです。main にプッシュすると、GitHub Actions（`.github/workflows/publish.yml`）が Qiita に投稿・更新します。

## smabo 製作ガイド（`public/smabo-*.md`）

Zenn の本「smabo-robot-guide」（非公開のリポジトリ zenn-content）から、`tools/from_zenn.py` で作っています。Qiita には本がないので、1 章を 1 記事にしています。記事は第 0 回（smabo とは）から第 16 回までです。第 1 回からの記事は「概要」から始まります。どの記事も、最後に前回・次回へのリンクと連載の目次を付けています。

```bash
python3 tools/from_zenn.py ../zenn-content                       # 記事を作る・作り直す
python3 tools/from_zenn.py ../zenn-content --qiita-user akinami   # 投稿後: 記事どうしのリンクを Qiita に向ける
```

- 記事の .md は手で直さず、Zenn の本を直してから作り直します。
- 記事のタイトル（「【smabo 製作ガイド 第N回】」の前の部分）とタグは、`tools/from_zenn.py` の `ARTICLES` に書いています。smabo を知らない人にも中身がわかるように、何ができるかと使う技術を書いています。
- 目次と「次回」は「【第N回】<ロードマップの名前>：<記事のタイトル>」の形です。ロードマップの名前は `tools/from_zenn.py` の `ROADMAP` に書いています（サイトの `public/js/roadmap.js` の絵文字と名前）。第 0 回のロードマップ図で探せるようにするためです。目次の下には、その記事を強調したロードマップ図（サイトの各ガイドの先頭の図、`<ページ>-rmap-0_v4.png`）を置いています（第 0 回は本文に全体の図があるので置きません）。
- 第 0 回（smabo とは）の本文だけは、Zenn の本ではなく `tools/introduction.md` から作ります。Qiita 向けに書き直したものなので、直すときはこのファイルを直します。
- 画像は `images/` に置き、GitHub（raw.githubusercontent.com）から表示します。Qiita CLI は画像をアップロードできないためです。このリポジトリは公開にしておく必要があります。
- 章どうしのリンクは、Qiita の記事に id がまだないときは smabo のサイトの同じガイドへ向けます。投稿して id が付いたら、`--qiita-user` を付けて作り直すと Qiita の記事へのリンクになります。
- 作り直しても、front matter の `id`・`updated_at`・`private`・`ignorePublish` などはそのまま残します。
- 新しく作った記事は `ignorePublish: true` で、プッシュしても投稿されません。投稿するときに `false` にします。

## 初めて使うとき

1. Qiita で「read_qiita」「write_qiita」のアクセストークンを作り、`npx qiita login` でログインする（`npx qiita preview` でプレビューできるようになる）
2. GitHub のリポジトリの Settings → Secrets and variables → Actions に、そのトークンを `QIITA_TOKEN` として登録する
3. 投稿する記事の `ignorePublish` を `false` にしてプッシュする
