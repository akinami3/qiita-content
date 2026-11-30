---
title: '【smabo 製作ガイド 16/18】🤖 brain-ros（セットアップ・概要）'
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
:::note info
この記事は「smabo 製作ガイド」（全 18 回）の第 16 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

必要な構成：smabo-app + smabo-esp32 + smabo-brain-ros

## ロードマップ

本ページは、以下ロードマップ「smabo-brain-ros」のガイドページです。

また、本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（brain-ros をハイライト）" width="400">

## 概要

本ページでは「smabo-brain-ros」のセットアップ手順について解説します。

smabo-brain-rosはsmaboの中で

- smaboのセンサ値や制御値をROS2通信として扱う

役割を担います。

ROS2通信を使うことで、以降のガイドで登場する「ナビゲーション」や「動作計画」で使用するライブラリ（Nav2やMoveIt2など）を利用することができます。

![smabo システム構成図（smabo-brain-ros は smabo-brain の位置で動き、内部で WebSocket・WebRTC を ROS 2 通信に変換する）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-sys-1.png)

smabo-brain, smabo-brain-rosを比較すると下図のようになります。

![smabo-brain と smabo-brain-ros の比較図（どちらも計算部分は同じ。smabo-brain は WebSocket・WebRTC で直接通信し、smabo-brain-ros は ROS 2 トピックに変換してから、ROS2 ノードや Nav2・MoveIt2 とやり取りする）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-sys-2.png)

## 必要パーツ

必要なパーツはありません。

## パーツの印刷

今回、新たに追加されるパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## 環境の構築

smabo-brain-rosの環境構築手順を以下に示します。

### Dockerのインストール

smabo-brain-rosはDockerで動かすため、PC/SBCにDockerをインストールしてください。

- Windows
  - WSLに[Docker Engine (ubuntu)](https://docs.docker.com/engine/install/ubuntu/) をインストールします。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)
- Mac
  - [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/) をインストールします。
- Linux（Ubuntu・ラズパイなど）
  - [Docker Engine](https://docs.docker.com/engine/install/)をインストールします。
    - 使用するLinuxディストリビューションに応じて、インストール手順が異なります。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)

### smabo-brain-rosのクローン

以下コマンドでsmabo-brain-rosリポジトリをクローンします。

smabo-brain-rosは、実行時にsmabo-brainのプログラムを読み込むため、「smabo-brainと同じディレクトリ（以下の例は、ホームディレクトリ）」にクローンしてください。

```bash
# ホームディレクトリへ移動
cd ~
```

```bash
# smabo-brain-rosリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-brain-ros
```

以下のように、2つのリポジトリが同じディレクトリに存在することを確認してください。

```
~/
├── smabo-brain
└── smabo-brain-ros
```

### Docker Imageのビルド

以下コマンドで、Docker Imageをビルドします。  
※ 初回はビルドに時間がかかります（数十分程度）。

```bash
cd ~/smabo-brain-ros
```

```bash
docker compose build
```

エラーが出ずに完了すればOKです。

:::note info
**プログラムを更新したとき**

smabo-brain-rosを更新したときは、もう一度`docker compose build`を実行してください。
:::

## 動作手順

以下手順で、動作の確認を行います。

### 起動手順

**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**

#### smabo-brain-rosの起動

最初に、PC/SBCからsmabo-brain-rosを起動します。

```bash
cd ~/smabo-brain-ros
```

```bash
docker compose up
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

#### smabo-brain-ros <-> smabo-webの接続

smabo-webは、Navigationタブの「Start SLAM」「Start Navigation」や、Motion Planタブの「Start Motion Plan」を押したときに、smabo-brain-rosへ自動で接続します。接続後、インジケーターが緑色になればOKです。

![smabo-webのNavigationタブで、smabo-brain-rosに接続した後の緑色のインジケーター](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_ros_connected.png)

各種プログラムの起動、通信が確認できればOKです。

## 次回

次回は、以下ロードマップの

- [ナビゲーション](https://smabo-smartphone-robot.github.io/guides/nav/)
- [動作計画](https://smabo-smartphone-robot.github.io/guides/plan/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-rmap-3.png" alt="smabo 製作ガイドのロードマップ図（ナビゲーション・動作計画 をハイライト）" width="400">

---

前の回: [⚙️ エンコーダ付移動ロボット](https://smabo-smartphone-robot.github.io/guides/encmobile/)  
次の回: [🗺️ ナビゲーション](https://smabo-smartphone-robot.github.io/guides/nav/)
