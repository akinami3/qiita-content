---
title: 'スマホロボットをROS 2と連携する【smabo 製作ガイド 第14回】'
tags:
  - ROS2
  - ROS
  - Python
  - Docker
  - ロボット
private: false
updated_at: '2026-12-02T08:35:19+09:00'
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
本ページは「[smabo-esp32](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-ros」のセットアップ手順について解説します。

smabo-rosはsmaboの中で

- smaboのセンサ値や制御値をROS 2通信として扱う

役割を担います。

ROS 2通信を使うことで、以降のガイドで登場する「ナビゲーション」や「動作計画」で使用するライブラリ（Nav2やMoveIt2など）を利用することができます。

なお、smabo-rosはPCにてセットアップします。

smabo-rosの中は、下図のようになっています。

![smabo-ros の内部（smabo_ros_bridge が WebSocket・WebRTC を ROS 2 トピックに変換し、ROS 2 ノードや Nav2・MoveIt2 が使う。smabo-web とは rosbridge でやり取りする）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-ros-sys-2_v2.png)

![smabo システム構成図（smabo-ros は smabo-app のサーバーにつなぎ、smabo-web の Navigation・Motion Plan タブとは直接やり取りする）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-ros-sys-1_v2.png)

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

smabo-rosの環境構築手順を以下に示します。

### Dockerのインストール

smabo-rosはDockerで動かすため、PCにDockerをインストールしてください。

- Windows
  - WSLに[Docker Engine (ubuntu)](https://docs.docker.com/engine/install/ubuntu/) をインストールします。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)
- Mac
  - [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/) をインストールします。
- Linux（Ubuntu など）
  - [Docker Engine](https://docs.docker.com/engine/install/)をインストールします。
    - 使用するLinuxディストリビューションに応じて、インストール手順が異なります。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)

### smabo-rosのクローン

以下コマンドでsmabo-rosリポジトリをクローンします。

```bash
# ホームディレクトリへ移動
cd ~
```

```bash
# smabo-rosリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-ros
```

### Docker Imageのビルド

以下コマンドで、Docker Imageをビルドします。  
※ 初回はビルドに時間がかかります（数十分程度）。

```bash
cd ~/smabo-ros
```

```bash
docker compose build
```

エラーが出ずに完了すればOKです。

:::note info
**プログラムを更新したとき**

smabo-rosを更新したときは、もう一度`docker compose build`を実行してください。
:::

## 動作手順

以下手順で、動作の確認を行います。

### 起動手順

:::note info
**スマホ、PC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

#### smabo-appの起動

最初に、スマホでsmabo-appを起動します。

smabo-appは、smaboの各コンポーネントがつなぐサーバーも兼ねています。smabo-appを起動すると、サーバーも一緒に起動します。

#### smabo-webを開く

smabo-webは、smabo-appが配っています。PCのブラウザから、以下のアドレスにアクセスしてください。

```
http://smabo-app.local:9090/
```

:::note info
**開けなかった場合**

smabo-appの設定画面の「接続」に、smabo-webのアドレス（スマホのIPアドレスを使ったもの）が表示されます。`smabo-app.local`で開けない場合は、こちらのアドレスを使ってください。
:::

#### smabo-app <-> smabo-webの接続

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_app_connected.png)

#### smabo-app <-> esp32の接続

smabo-appの画面上部に「ESP32 接続中」と表示されればOKです。

smabo-webからも確認できます。smabo-webの「設定（Config）」タブにて、「WS (smabo-app↔ESP32)」の右側にある「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのWebSocket疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_web_ws_ping_v2.png)

:::note info
**接続できなかった場合**

上記手順で通信の疎通が失敗した場合は、`config.json`のWiFiの設定を確認してください。もし、間違っている箇所があった場合、修正した後esp32に再書き込みしてください。
:::

#### smabo-rosの起動

PCからsmabo-rosを起動します。`hub_url`には、smabo-appのサーバーのアドレスを指定します。

```bash
cd ~/smabo-ros
```

```bash
docker compose run --rm smabo-ros ros2 launch smabo_bringup bringup.launch.py hub_url:=ws://smabo-app.local:9090/
```

起動後、smabo-appの画面上部に「外部のプログラム接続中」と表示されればOKです。

#### smabo-ros <-> smabo-webの接続

smabo-webの「ナビゲーション（Navigation）」タブ・「動作計画（Motion Plan）」タブは、smabo-rosに直接つなぎます。

1. タブ内の「ROS のホスト」に、smabo-rosを動かしているPCのアドレス（例：`192.168.1.10:9090`）を入力します。
2. 「ナビゲーション（Navigation）」タブの「SLAM を開始（Start SLAM）」「ナビゲーションを開始（Start Navigation）」や、「動作計画（Motion Plan）」タブの「Motion Plan を開始（Start Motion Plan）」を押すと、smabo-rosへ自動で接続します。

接続後、インジケーターが緑色になればOKです。

![smabo-webのNavigationタブで、smabo-rosに接続した後の緑色のインジケーター](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_ros_connected_v2.png)
<br>

各種プログラムの起動、通信が確認できればOKです。

# 次回

次回は「【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_real.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第4回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第5回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- 【第6回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第7回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- 【第8回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第9回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第10回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- **【第14回】🤖 smabo-ros：スマホロボットをROS 2と連携する（この記事）**
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-ros-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（🤖 smabo-ros を強調）" width="400">
