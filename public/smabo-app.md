---
title: '【smabo 製作ガイド 第3回】📱 smabo-app'
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: ''
id: null
organization_url_name: null
slide: false
ignorePublish: true
posting_campaign_uuid: null
agreed_posting_campaign_term: false
---
本記事は、スマホロボット「smabo」の制作ガイドです

:::note info
初回記事：[【第0回】smabo とは](https://qiita.com/akinami/items/b44221262da27618e3b2)
:::

![手のひらサイズのスマホロボット smabo（スマボ）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hero_jp.webp)

## 概要

:::note info
本ページは「[smabo-web](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-app」のセットアップ手順について解説します。

smabo-appはsmaboの中で

- smaboの顔
- smaboのセンサー（スマホのセンサーを使用）

の役割を担います。

![smabo システム構成図（smabo-app をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-app-sys-1.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | お手持ちのスマートフォン |

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## smabo-appのセットアップ

### smabo-appのインストール

スマホにsmabo-appをインストールします。

なお、ここではandroidの手順のみを記載します。

> iOSの場合、flutterのインストールなどが必要になり、少し手順が多くなるため、詳しくは[smabo-appのリポジトリ](https://github.com/smabo-smartphone-robot/smabo-app)のREADMEを確認してください。
>
> また、iOSの場合、アプリのインストールに、macOSのPCが必要です。

スマホから[smabo-appのReleaseページ](https://github.com/smabo-smartphone-robot/smabo-app/releases)にアクセスします。

いくつかあるバージョンの中で、一番最新バージョンのapkファイルをダウンロードしてください。

ダウンロードしたapkファイルを実行するとsmabo-appがインストールされます。

## 動作手順

### 起動手順

:::note info
**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

#### smabo-brainの起動

最初に、PC/SBCからsmabo-brainを起動します。

```bash
cd ~/smabo-brain
```

```bash
python3 -m brain
```

#### smabo-webの起動

次に、PCからsmabo-webを起動します。

```bash
cd ~/smabo-web
```
```bash
npm run dev
```

この状態で、ブラウザから`http://localhost:5173`にアクセスしてください。

#### smabo-brain <-> smabo-webの接続

smabo-webアクセス時に、右下に「Brain connected」と表示されればOKです。

![smabo-web右下の「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_brain_connected.png)

#### smabo-appの接続

smabo-appを起動し、しばらくして「Brain connected」と表示されればOKです。

![smabo-appの「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_brain_connected.png)
<br>

各種プログラムの起動、通信が確認できればOKです。

# 次回

次回は「[【第4回】😊 smaboの顔](https://smabo-smartphone-robot.github.io/guides/smabo_face/)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_change.gif)

# 目次

- 【第0回】[smabo とは](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】[🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
- 【第2回】[🖥️ smabo-web](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- **【第3回】📱 smabo-app（この記事）**
- 【第4回】[😊 smaboの顔](https://smabo-smartphone-robot.github.io/guides/smabo_face/)
- 【第5回】[📲 スマホのセンサー](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】[🎤 音声処理](https://smabo-smartphone-robot.github.io/guides/audioproc/)
- 【第7回】[👁️ 画像処理](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第8回】[🧩 ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)
- 【第9回】[🔌 smabo-esp32](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】[🤏 ハンド](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】[🔄 首振り](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】[🚗 移動ロボット](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】[🦾 ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)
- 【第14回】[⚙️ エンコーダ付移動ロボット](https://smabo-smartphone-robot.github.io/guides/encmobile/)
- 【第15回】[🤖 brain-ros（セットアップ・概要）](https://smabo-smartphone-robot.github.io/guides/brainros/)
- 【第16回】[🗺️ ナビゲーション](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第17回】[📐 動作計画](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)
