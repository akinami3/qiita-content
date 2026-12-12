---
title: 'スマホロボットに移動ロボットの機能を追加する（ttモータ）【smabo 製作ガイド 第11回】'
tags:
  - ESP32
  - micropython
  - 画像認識
  - ロボット
  - 電子工作
private: false
updated_at: '2026-12-02T08:35:19+09:00'
id: 9d3b250e8335293094e1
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

本ページでは「移動ロボット」機能の実装について解説します。

具体的には、以下の内容を実施します。

- 移動ロボットのコントローラー制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_manual_control.gif)

- 移動ロボットの画像処理による制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_img_proc.gif)

## 必要パーツ

「[smabo-esp32](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| トイDCモータ用タイヤ | [link](https://www.amazon.co.jp/dp/B0GGBJ28H4) | 互換品でも可。 |
| TTモータ | [link](https://www.amazon.co.jp/dp/B0F87YT715) | コネクタピン付きの方が、ブレッドボードに差しやすくて、抜けにくいのでお勧めです。<br><br> 互換品は多数ありますが、[一般的なTTモーターの寸法](https://docs.sunfounder.com/projects/3in1-kit/ja/latest/components/component_tt_motor.html)と大きく異なる場合は、上手く取り付けることができないので注意してください。 |
| どこでもキャスターS | [link](https://www.amazon.co.jp/dp/B0091GH8YU) | - |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/mobile_robot/dc_motor_caster.stl
    ![3Dプリントした移動ロボット用パーツdc_motor_caster](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_print_dc_motor_caster.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_bottom.stl
    ![3Dプリントした移動ロボット用パーツtt_motor_bottom](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_print_tt_motor_bottom.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_stopper1.stl × 2
  - 左右にモータをつけるので2つ印刷します。
    ![3Dプリントしたttモーター固定パーツtt_motor_stopper1](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_print_tt_motor_stopper1.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_stopper2_LR.stl
  - 左右のモーター用のパーツがつながっているので、1つ印刷します。
    ![3Dプリントしたttモーター固定パーツtt_motor_stopper2_LR](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_print_tt_motor_stopper2_LR.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![移動ロボット 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_smabo_tt_motor_v2.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、ttモーター、及びどこでもキャスターSの取り付け手順は分からないため、以下に記載します。

最初に、下図のように「dc_motor_caster.stl」にどこでもキャスターSを貼り付けます。
![どこでもキャスターSを貼り付ける前のdc_motor_caster](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/dc_motor_caster_before.jpg)
![どこでもキャスターSを貼り付けたdc_motor_caster](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/dc_motor_caster_after.jpg)
<br>

次に、「tt_motor_bottom.stl」に対して「tt_motor_stopper1.stl」「tt_motor_stopper2_LR.stl」を使ってttモーターを固定します。
![tt_motor_stopperでttモーターを固定した状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_assemble.jpg)
:::

## 配線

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

### TTモーター

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| TTモーター（左車輪）の端子1 | TB6612FNGのA01 | - |
| TTモーター（左車輪）の端子2 | TB6612FNGのA02 | 前後が逆に回るときは、端子1と端子2を入れ替える |
| TTモーター（右車輪）の端子1 | TB6612FNGのB02 | - |
| TTモーター（右車輪）の端子2 | TB6612FNGのB01 | 前後が逆に回るときは、端子1と端子2を入れ替える |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります（ブレッドボードだけだと穴が足りないため、TB6612FNGは、ミニブレッドボードにて配線しています）。

![ttモーターとモータードライバTB6612FNG・ESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_tt_motor_v2.png)

:::note info
**TB6612FNG配線の際のポイント1**

TB6612FNGは、裏側に各ピンの役割が記載してあるため、配線前によく確認しておきましょう。

※ 当然ですが、ブレッドボードに挿すと裏面から見たピン位置と左右逆になるため注意しましょう。
![TB6612FNGモータードライバ裏面のピン配置](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_tb6612fng_backside.png)
[参考画像：デュアル・モータードライバTB6612FNG(連続最大1.2A)（スイッチサイエンス）](https://www.switch-science.com/products/385)
:::

:::note info
**TB6612FNG配線の際のポイント**

TB6612FNGのPWMA〜PWMBピンについてですが、「ESP32側で対応するピン位置を連続になるように設定」しておけば、下図のように
- ジャンプワイヤーを一本ずつ剥かず、7本分まとめて扱うことができる

ため配線がすっきりします。

![ミニブレッドボード上のTB6612FNGの配線](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/TB6612FNG__wiring.jpg)
:::

## 完成形

今回作成したロボットの完成形は下図のようになります。

![ttモーターで走る移動ロボット版smaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_tt_motor.jpg)

## 動作手順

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

### dcモータの有効化

smabo-webの「設定（Config）」タブにて

- 「モード（Modes）/dc_drive」を有効化

します。

![smabo-webのConfigでModes/dc_driveを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_config_dc_drive_enable.png)

### コントローラー制御

コントローラー制御の手順を説明します。

「走行（Drive）」タブのコントローラで移動ロボットのsmaboを制御できます。

![smabo-webのDriveタブのコントローラ](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_web_drive_tab.png)

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_manual_control.gif)

### 画像処理による制御

画像処理による制御の手順を説明します。

#### smabo-appの設定

smabo-appの画面下にある「カメラ（Camera）」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_camera_button.png)
<br>

今回はスマホの中で画像処理して、その結果を渡すので、smabo-appの「設定（Settings）」画面の「カメラ（Camera）」で
- 画像処理の結果 (/vision/\*)

をONにしてください。

![smabo-appの設定画面の「カメラ」→「外部に送信するデータ」](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_settings_vision_results.png)

:::note info
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

#### smabo-webの設定

「画像処理（Vision）」タブの「検出（Detection）」にて、
- 「有効（Enabled）」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_vision_detection.jpg)
<br>

次に、「動作（Behaviors）」の
- 「Drive follow」を有効化します。

![BehaviorsのDrive followを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_vision_drive_follow_enable.png)
<br>

なお、Drive followモードでは、カメラから見た認識物体のサイズが「目標の大きさ（Target size）」を維持するように、移動ロボットが前後方向に動きます（具体的なサイズは、preview画面の青枠にて確認可能）。

![previewの青枠で目標サイズを確認](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile_vision_target_size_preview.png)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するように移動ロボットのsmaboが動作します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_img_proc.gif)

# 次回

次回は「【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_arm_manual.gif)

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
- **【第11回】🚗 移動ロボット：スマホロボットに移動ロボットの機能を追加する（ttモータ）（この記事）**
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mobile-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（🚗 移動ロボット を強調）" width="400">
