---
title: 'スマホロボットの自己位置をオドメトリで推定する（DG01D-E）【smabo 製作ガイド 第13回】'
tags:
  - ESP32
  - micropython
  - モーター
  - ロボット
  - 電子工作
private: false
updated_at: '2026-12-02T08:35:19+09:00'
id: 47708de06c6ee99c257a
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
本ページは「[移動ロボット](https://qiita.com/akinami/items/9d3b250e8335293094e1)」のガイドを実施している前提で話を進めます。
:::

本ページでは「エンコーダ付移動ロボット」機能の実装について解説します。

具体的には、以下の内容を実施します。

- エンコーダ付きDCモータによる移動量推定
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_drive_real.gif)

## 必要パーツ

「[移動ロボット](https://qiita.com/akinami/items/9d3b250e8335293094e1)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| エンコーダ付きホビーメタルギアドモーター（DG01D-E） | [link](https://www.switch-science.com/products/6374) | 「移動ロボット」のTTモータの代わりに使います（2個） |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/mobile_robot/DG01D-E/DG1D-E_bottom.stl
    ![3Dプリントしたエンコーダ付移動ロボット用パーツDG1D-E_bottom](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_print_DG1D-E_bottom.png)

- smabo-hardware/stl/mobile_robot/DG01D-E/DG01D-E_stopper1_L.stl
    ![3Dプリントした左モーター固定パーツDG01D-E_stopper1_L](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_print_DG01D-E_stopper1_L.png)

- smabo-hardware/stl/mobile_robot/DG01D-E/DG01D-E_stopper1_R.stl
    ![3Dプリントした右モーター固定パーツDG01D-E_stopper1_R](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_print_DG01D-E_stopper1_R.png)

- smabo-hardware/stl/mobile_robot/DG01D-E/DG01D-E_stopper2_LR.stl
    ![3Dプリントしたモーター固定パーツDG01D-E_stopper2_LR](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_print_DG01D-E_stopper2_LR.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![エンコーダ付移動ロボット 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_smabo_DG01D-E.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、DG01D-E、及びどこでもキャスターSの取り付け手順は分からないため、以下に記載します。

最初に、下図のように「dc_motor_caster.stl」にどこでもキャスターSを貼り付けます。
![どこでもキャスターSを貼り付ける前のdc_motor_caster](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/dc_motor_caster_before.jpg)
![どこでもキャスターSを貼り付けたdc_motor_caster](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/dc_motor_caster_after.jpg)
<br>

次に、「DG1D-E_bottom.stl」に対して「DG01D-E_stopper1_L.stl」「DG01D-E_stopper1_R.stl」「DG01D-E_stopper2_LR.stl」を使って、DG01D-Eを固定します。

![DG01D-E_stopper1_L・stopper1_R・stopper2_LRでDG01D-Eを固定したDG1D-E_bottom](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_dg01de_fixed.jpg)

:::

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

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

![エンコーダ付きモーターDG01D-EとESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_encmobile.png)

:::note info
**配線の際のポイント**

DG01D-Eのケーブルは、上から
- G（GND）
- H1（エンコーダ）
- H2（エンコーダ）
- V（エンコーダの電源）
- M+（モーター）
- M-（モーター）

の順番になっています。

ただし、付属のケーブルは「色の順番が個体によって異なる」ことがあるようなので
- **ケーブルの色は信用せず**、下図の向きから見たときの順番を確認してください

※ 逆順に接続すると、DG01D-Eが破損する可能性があります。

![ケーブルを挿したDG01D-E。ケーブルの色の順番を確認する向き](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_dg01de_cable.jpg)

:::

## 完成形

今回作成したロボットの完成形は下図のようになります。

![エンコーダ付移動ロボットの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_complete.jpg)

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
<br>

その後、smabo-webの「設定（Config）」タブを開いてください。

### エンコーダ走行の有効化

smabo-webの「設定（Config）」タブにて

- 「dc_drive」を有効化し、
- 「dc_drive」の中の「encoder」を有効化

します。

![smabo-webのConfigでdc_driveとその中のencoderを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_config_encoder_enable.png)

### 動作確認

「走行（Drive）」タブにて、コントローラでsmaboを動作させた時に、
- 「位置（Position）」の値や「走行の軌跡（Trail Map）」での軌道が実際のsmaboの位置に合わせて変化

していればOKです。

![smabo-webのDriveタブのPositionとTrail Map](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_drive_odom.png)

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile_drive_real.gif)

# 次回

次回は「【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)」について解説します。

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
- **【第13回】⚙️ エンコーダ付：スマホロボットの自己位置をオドメトリで推定する（DG01D-E）（この記事）**
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/encmobile-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（⚙️ エンコーダ付 を強調）" width="400">
