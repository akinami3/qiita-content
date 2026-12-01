---
title: 'スマホロボットをROS 2と連携する【smabo 製作ガイド 第15回】'
tags:
  - ROS2
  - ROS
  - Python
  - Docker
  - ロボット
private: false
updated_at: '2026-12-02T08:31:04+09:00'
id: 70f6b75363e15a8701bb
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
本ページは「[smabo-brain](https://qiita.com/akinami/items/db33cf44c8cc83650508)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-brain-ros」のセットアップ手順について解説します。

smabo-brain-rosはsmaboの中で

- smaboのセンサ値や制御値をROS 2通信として扱う

役割を担います。

ROS 2通信を使うことで、以降のガイドで登場する「ナビゲーション」や「動作計画」で使用するライブラリ（Nav2やMoveIt2など）を利用することができます。

smabo-brain, smabo-brain-rosを比較すると下図のようになります。

![smabo-brain と smabo-brain-ros の比較図（どちらも計算部分は同じ。smabo-brain は WebSocket・WebRTC で直接通信し、smabo-brain-ros は ROS 2 トピックに変換してから、ROS 2 ノードや Nav2・MoveIt2 とやり取りする）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-sys-2.png)

![smabo システム構成図（smabo-brain-ros は smabo-brain の位置で動き、内部で WebSocket・WebRTC を ROS 2 通信に変換する）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-sys-1.png)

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

:::note info
**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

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
<br>

各種プログラムの起動、通信が確認できればOKです。

# 次回

次回は「【第16回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_real.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】🧠 smabo-brain：[スマホロボットの頭脳を作る](https://qiita.com/akinami/items/db33cf44c8cc83650508)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第4回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第5回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- 【第7回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第8回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- 【第9回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第14回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- **【第15回】🤖 brain-ros：スマホロボットをROS 2と連携する（この記事）**
- 【第16回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第17回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/brainros-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（🤖 brain-ros を強調）" width="400">
