---
title: 'スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）【smabo 製作ガイド 第15回】'
tags:
  - ROS2
  - navigation2
  - SLAM
  - Lidar
  - ロボット
private: false
updated_at: '2026-12-02T08:35:19+09:00'
id: e3217110fd9b39f00512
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
本ページは「[エンコーダ付移動ロボット](https://qiita.com/akinami/items/47708de06c6ee99c257a)」「[smabo-ros](https://qiita.com/akinami/items/70f6b75363e15a8701bb)」のガイドを実施している前提で話を進めます。
:::

本ページでは「ナビゲーション」機能の実装について解説します。

具体的には、以下の内容を実施します。

- SLAMの実施
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_real.gif)
- ナビゲーションの実施
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_goal_real.gif)

## 必要パーツ

「[エンコーダ付移動ロボット](https://qiita.com/akinami/items/47708de06c6ee99c257a)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| LiDAR（LDROBOT LD19） | - | - |
| ブレッドボード-JST-ZHRケーブル(4ピン×1.5mmピッチ シングルコネクタ) | [link](https://www.marutsu.co.jp/GoodsDetail.jsp?salesGoodsCode=2238003) | LD19をESP32に接続するために使用（LD19の付属品としてついてくる場合は不要） | 

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/lidar/ld19/ld19_base.stl
    ![3DプリントしたLD19の土台パーツld19_base](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_print_ld19_base.png)

- smabo-hardware/stl/lidar/ld19/ld19_stopper1.stl
    ![3DプリントしたLD19固定パーツld19_stopper1](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_print_ld19_stopper1.png)

- smabo-hardware/stl/lidar/ld19/ld19_stopper2.stl
    ![3DプリントしたLD19固定パーツld19_stopper2](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_print_ld19_stopper2.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![ナビゲーション 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_smabo_DG01D-E_ld19.gif)

## 配線

:::note alert
**ブレッドボードの+極について**

SAD101購入時についていた、**+極のジャンプワイヤーは必ず外してください**。
ついたままだと、**ESP32, アクチュエータが破損する**可能性があります。
![ブレッドボード中央のジャンプワイヤーを外す](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_remove_jumper.png)
:::

下記表の内容に従って、配線します。

※ 下記表において、「接続先1」と「接続先2」は、両者が回路的に直接繋がっていることを指します。

### 乾電池

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| 乾電池バッテリーボックスの+極 | ブレッドボードの+極の**右側** | 以降、右側を6V電圧として扱うため注意 |
| 乾電池バッテリーボックスの-極 | ブレッドボードの-極 | - |

### ESP32

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| ESP32の3.3V | ブレッドボードの+極の**左側** | 以降、左側を3.3V電圧として扱うため注意 |
| ESP32のGND | ブレッドボードの-極 | - |

### TB6612FNG

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| TB6612FNGのPWMA | config.jsonの`dc/pins/pwma`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 32<br>- config.esp32s3-devkitc1.json：GPIO 4 |
| TB6612FNGのAIN2 | config.jsonの`dc/pins/ain2`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 33<br>- config.esp32s3-devkitc1.json：GPIO 5 |
| TB6612FNGのAIN1 | config.jsonの`dc/pins/ain1`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 25<br>- config.esp32s3-devkitc1.json：GPIO 6 |
| TB6612FNGのSTBY | config.jsonの`dc/pins/stby`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 26<br>- config.esp32s3-devkitc1.json：GPIO 7 |
| TB6612FNGのBIN1 | config.jsonの`dc/pins/bin1`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 27<br>- config.esp32s3-devkitc1.json：GPIO 15 |
| TB6612FNGのBIN2 | config.jsonの`dc/pins/bin2`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 14<br>- config.esp32s3-devkitc1.json：GPIO 16 |
| TB6612FNGのPWMB | config.jsonの`dc/pins/pwmb`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 12<br>- config.esp32s3-devkitc1.json：GPIO 17 |
| TB6612FNGのVM | ブレッドボードの+極の**右側** | モーターの電源（6V） |
| TB6612FNGのVCC | ブレッドボードの+極の**左側** | ロジックの電源（3.3V） |
| TB6612FNGのGND | ブレッドボードの-極 | TB6612FNGには3つGNDピンがありますが、全てブレッドボードの-極に挿してください |

### DG01D-E

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| DG01D-E（左車輪）のG | ブレッドボードの-極 | - |
| DG01D-E（左車輪）のH1 | config.jsonの`encoder/left/b`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 21<br>- config.esp32s3-devkitc1.json：GPIO 42 |
| DG01D-E（左車輪）のH2 | config.jsonの`encoder/left/a`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 19<br>- config.esp32s3-devkitc1.json：GPIO 41 |
| DG01D-E（左車輪）のV | ブレッドボードの+極の**左側** | エンコーダの電源（3.3V）。H1・H2の信号もこの電圧になる |
| DG01D-E（左車輪）のM+ | TB6612FNGのA02 | - |
| DG01D-E（左車輪）のM- | TB6612FNGのA01 | - |
| DG01D-E（右車輪）のG | ブレッドボードの-極 | - |
| DG01D-E（右車輪）のH1 | config.jsonの`encoder/right/a`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 22<br>- config.esp32s3-devkitc1.json：GPIO 2 |
| DG01D-E（右車輪）のH2 | config.jsonの`encoder/right/b`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 23<br>- config.esp32s3-devkitc1.json：GPIO 1 |
| DG01D-E（右車輪）のV | ブレッドボードの+極の**左側** | エンコーダの電源（3.3V）。H1・H2の信号もこの電圧になる |
| DG01D-E（右車輪）のM+ | TB6612FNGのB02 | - |
| DG01D-E（右車輪）のM- | TB6612FNGのB01 | - |

### LD19

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| LD19のTx | config.jsonの`lidar/rx`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 4<br>- config.esp32s3-devkitc1.json：GPIO 18 |
| LD19のPWM | ブレッドボードの-極 | 回転速度の制御入力。外部から速度制御しないため、GNDにつないで内蔵の速度制御（10Hz）で回す |
| LD19のP5V | ESP32の5V | LiDARの電源（5V）。**3.3Vでは動かないため、+極の左側ではなくESP32の5Vピンに直接つなぐ** |
| LD19のGND | ブレッドボードの-極 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

![LiDAR LD19・エンコーダ付きモーターDG01D-EとESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_nav.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![LiDAR LD19を載せたナビゲーションロボットの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_complete.jpg)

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

#### smabo-web <-> esp32の接続

「設定（Config）」タブの「REST (web↔ESP32)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのREST疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_web_rest_ping_v2.png)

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

次に、smabo-webの「設定（Config）」タブにて

- 「dc_drive」と、その中の「encoder」
- 「lidar」

を有効化します。

### 地図作成

SLAMの手順を説明します。

smabo-webの「ナビゲーション（Navigation）」タブの「SLAM」にて、「SLAM を開始（Start SLAM）」をクリックします。

![smabo-webのNavigation/SLAMタブ。「Start SLAM」ボタンを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_start.png)
<br>

「走行（Drive）」タブにて、コントローラーでsmaboを操作して、地図を作成します。
  - 左右に「走行（Drive）」タブと「ナビゲーション（Navigation）」タブを並べると、smaboを操作しながら、地図の作成状況を確認できます。

![左側に「Drive」タブ、右側に「Navigation」タブを並べ、Viewに作成途中の地図が表示されている画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_drive_split.png)
<br>

地図が完成したら、任意の地図名を入力して「保存（Save）」をクリックします。

![smabo-webのNavigation/SLAMタブ。地図名の入力欄と「Save」ボタンを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_save.png)

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_slam_real.gif)

### ナビゲーション

smabo-webの「ナビゲーション（Navigation）」タブの「ナビゲーション（Navigation）」にて、先ほど作成したマップを選択し、「ナビゲーションを開始（Start Navigation）」をクリックします。

![smabo-webのNavigation/Navigationタブ。マップ名の選択欄と「Start Navigation」ボタンを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_nav_start.png)
<br>

「表示（View）」の「Nav2 のゴール（Nav2 Goal）」ボタンをクリックします。

![smabo-webのNavigationタブ。Viewの「Nav2 Goal」ボタンを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_goal_button.png)
<br>

地図上の任意の位置を指定すると、そこに向かってsmaboが走行を開始します。
  - 矢印の位置：ゴール位置
  - 矢印の向き：ゴールした後にsmaboのむく方向

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_goal_web.gif)

:::note info
地図上のsmaboの自己位置がずれた場合は「位置の推定（Pose Estimate）」にて、自己位置を補正できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_pose_estimate_web.gif)
:::

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav_goal_real.gif)

# 次回

次回は「【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_real.gif)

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
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- **【第15回】🗺️ ナビゲーション：スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）（この記事）**
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/nav-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（🗺️ ナビゲーション を強調）" width="400">
