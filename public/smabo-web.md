---
title: "【smabo 製作ガイド 第2回】\U0001F5A5️ smabo-web"
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: '2026-12-01T06:58:45+09:00'
id: a3b9c826f9ed6b93a205
organization_url_name: null
slide: false
ignorePublish: false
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
本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-web」のセットアップ手順について解説します。

smabo-webはsmaboの中で

- smaboの設定の変更、手動操作、センサの可視化などの補助的ツール

の役割を担います。

![smabo システム構成図（smabo-web をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-web-sys-1.png)

## 必要パーツ

今回、必要なパーツはありません。

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## smabo-webのセットアップ

### smabo-webのクローン

以下コマンドでsmabo-webリポジトリをクローンします。

```bash
# ホームディレクトリへ移動
cd ~ 
```

```bash
# smabo-webリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-web
```

### パッケージのインストール

各種プログラムの実行に必要なパッケージをインストールします。

```bash
cd ~/smabo-web
```

```bash
npm install
```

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
<br>

各種プログラムの起動、通信が確認できればOKです。

# 次回

次回は「[【第3回】📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)」について解説します。

# 目次

- 【第0回】[smabo とは](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】[🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
- **【第2回】🖥️ smabo-web（この記事）**
- 【第3回】[📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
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
