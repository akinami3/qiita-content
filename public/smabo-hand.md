---
title: 'スマホロボットのハンドをサーボモータで動かす（SG90）【smabo 製作ガイド 第9回】'
tags:
  - ESP32
  - micropython
  - サーボモータ
  - PCA9685
  - 電子工作
private: false
updated_at: '2026-12-02T08:35:19+09:00'
id: 3b30f1a2910a72b1841e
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

本ページでは「ハンド機能」について解説します。

具体的には、以下の内容を実施します。
- ハンドのコントローラー制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand_manual.gif)

- ハンドのランダム制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand_random.gif)

## 必要パーツ

「[smabo-esp32](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| SG90 × 2 | [link](https://akizukidenshi.com/catalog/g/gM-08761/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/hand/sg90/sg90_plate_1.stl × 2
    左右で同じパーツを使用するため、2つ印刷します
    ![3Dプリントしたハンド用パーツsg90_plate_1](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_print_sg90_plate_1.png)

- smabo-hardware/stl/hand/sg90/sg90_plate_2.stl × 2
    左右で同じパーツを使用するため、2つ印刷します
    ![3Dプリントしたハンド用パーツsg90_plate_2](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_print_sg90_plate_2.png)

- smabo-hardware/stl/hand/sg90/sg90_base.stl × 2
    左右で同じパーツを使用するため、2つ印刷します
    ![3Dプリントしたハンド用パーツsg90_base](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_print_sg90_base.png)

- smabo-hardware/stl/hand/sg90/arm_hand.stl × 2
    左右で同じパーツを使用するため、2つ印刷します
    ![3Dプリントしたハンド用パーツarm_hand](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_print_arm_hand.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![ハンド 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_hand_v2.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、SG90の取り付け手順は分からないため、以下に記載します。

なお、各ハンドの可動範囲は下動画のようになるため、参考にしながら組み立ててください。
![ハンド 可動範囲](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_hand_joint_range.gif)
<br>

最初に、下図のように「sg90_plate_1」と「sg90_plate_2」でsg90を固定し、ボディに取り付けます。
![sg90_plateでSG90サーボを固定する手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_create_1.jpg)
![SG90サーボを固定したハンドパーツをボディに取り付ける手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_create_2.jpg)
<br>

そして、sg90_baseを上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、SG90に付属のネジでホーンとサーボを固定してもOKです）。
![sg90_baseを上からスライドさせてサーボホーンにはめる](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_create_3.jpg)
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

### PCA9685

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| PCA9685のV+ | ブレッドボードの+極の**右側** | サーボの電源（6V） |
| PCA9685のVCC | ブレッドボードの+極の**左側** | ロジックの電源（3.3V）。SDA・SCLの信号もこの電圧になる |
| PCA9685のSDA | config.jsonの`i2c/sda`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 18<br>- config.esp32s3-devkitc1.json：GPIO 11 |
| PCA9685のSCL | config.jsonの`i2c/scl`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 5<br>- config.esp32s3-devkitc1.json：GPIO 10 |
| PCA9685のGND | ブレッドボードの-極 | - |

### SG90

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| SG90（左手）のコネクタ | PCA9685のchannel 0 | - |
| SG90（右手）のコネクタ | PCA9685のchannel 1 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、左腕のサーボをchannel=0, 右腕のサーボをchannel=1に接続してください。

![ハンド用サーボ2個とPCA9685・ESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_hand_v2.png)

:::note info
**配線の際のポイント**

SG90のケーブルは、smabo背面右下の隙間から通す形でPCA9685に接続してください。
:::

## 完成形

今回作成したロボットの完成形は下図のようになります。

![ハンドを取り付けたsmaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand.jpg)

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

### サーボ設定

smabo-webの「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、各サーボの設定を変更可能です。

最初に、「ハンドの左右のサーボモータは反対方向についている」ため、回転方向を合わせるために、
- 「right_hand」のみ「inverse」を有効

にします。

![smabo-webのConfigでright_handのinverseを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_servo_inverse.png)
<br>

次に、
- 「left_hand」「right_hand」を有効化

します。

![smabo-webのConfigでleft_handとright_handを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_servo_enable.png)

### コントローラー制御

コントローラー制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、left_hand, right_handの

- 「mode」を「manual」

に設定してください。

![ハンドのサーボのmodeをmanualに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_mode_manual.png)
<br>

「サーボ（Servo）」タブで各サーボの角度を変更すると、それに合わせて左右の腕が動作します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand_manual.gif)

### ランダム制御

ランダム制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、left_hand, right_handの

- 「mode」を「random」
- 「group」を「hands」

に設定してください。

![ハンドのサーボのmodeをrandom、groupをhandsに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_mode_random.png)

:::note info
**random_group**

同じrandom_groupに設定されたサーボモーターは、同じタイミングでランダムに動作します。

逆に、左右のハンドを異なるタイミングでランダムに動かしたい場合は、left_hand, right_handそれぞれが別のrandom_groupに属するように設定してください。

なお、新規のrandom_groupは「+ ランダムのグループを追加（+ Add Random group）」をクリックすると、追加できます。

![smabo-webの「Add Random group」でランダム動作グループを追加](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_add_random_group.png)
:::

しばらく待つと、ランダムなタイミングで左右のハンドが動作することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand_random.gif)

# 次回

次回は「【第10回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_manual.gif)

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
- **【第9回】🤏 ハンド：スマホロボットのハンドをサーボモータで動かす（SG90）（この記事）**
- 【第10回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（🤏 ハンド を強調）" width="400">
