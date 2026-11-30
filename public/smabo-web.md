---
title: "【smabo 製作ガイド 3/18】\U0001F5A5️ smabo-web"
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: '2026-12-01T06:11:05+09:00'
id: a3b9c826f9ed6b93a205
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: null
agreed_posting_campaign_term: false
---
:::note info
この記事は「smabo 製作ガイド」（全 18 回）の第 3 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

設定変更・手動制御・センサ可視化を行うブラウザツール「smabo-web」をセットアップします。

## ロードマップ

本ページは、以下ロードマップ「smabo-web」のガイドページです。

また、本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-web-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（smabo-web をハイライト）" width="400">

## 概要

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

**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**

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

各種プログラムの起動、通信が確認できればOKです。

## 次回

次回は、以下ロードマップの

- [smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-web-rmap-2.png" alt="smabo 製作ガイドのロードマップ図（次回：smabo-app をハイライト）" width="400">

---

前の回: [🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)  
次の回: [📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
