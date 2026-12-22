---
title: 'スマホロボットにサーボモータで首振りさせる（MG996R）【smabo 製作ガイド 第10回】'
tags:
  - ESP32
  - micropython
  - サーボモータ
  - 画像認識
  - 電子工作
private: false
updated_at: '2026-12-13T19:23:11+09:00'
id: 4ead7552bfb257bbf110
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
本ページは「[smabo-mcu](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のガイドを実施している前提で話を進めます。
:::

本ページでは「首振り機能」について解説します。

具体的には、以下の内容を実施します。

- 首振りのコントローラー制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_manual.gif)

- 首振りのランダム制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_random.gif)

- 画像認識による首振り制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_img_proc.gif)

## 必要パーツ

「[smabo-mcu](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| MG996R | [link](https://akizukidenshi.com/catalog/g/g112534/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/pan/mg996r/pan_adapter.stl
    ![3Dプリントした首振り用パーツpan_adapter](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_print_pan_adapter.png)

- smabo-hardware/stl/pan/mg996r/pan_plate_top.stl
    ![3Dプリントした首振り用パーツpan_plate_top](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_print_pan_plate_top.png)

- smabo-hardware/stl/pan/mg996r/pan_stand_left.stl
    ![3Dプリントした首振り用パーツpan_stand_left](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_print_pan_stand_left.png)

- smabo-hardware/stl/pan/mg996r/pan_stand_right.stl
    ![3Dプリントした首振り用パーツpan_stand_right](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_print_pan_stand_right.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![首振り 組み立て動画](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_neck_v2.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、MG996Rの取り付け手順は分からないため、以下に記載します。

なお、首振りの可動範囲は下動画のようになるため、参考にしながら組み立ててください。
![首振り 可動範囲](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_neck_joint_range.gif)
<br>

最初に、下図のように「pan_stand_left」と「pan_stand_right」でMG996Rを固定します。
![pan_stand_leftとpan_stand_rightで首振り用サーボを固定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_create_1.jpg)
<br>

そして、pan_plate_topを上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、MG996Rに付属のネジでホーンとサーボを固定してもOKです）。
![pan_plate_topを上からスライドさせてサーボホーンにはめる](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_create_2.jpg)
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

### MG996R

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| MG996R（首）のコネクタ | PCA9685のchannel 2 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、首のサーボをchannel=2に接続してください。

![首振り用サーボとPCA9685・ESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_neck_v2.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![首振り機構を取り付けたsmaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck.jpg)

## 動作手順

### 起動手順

:::note info
**スマホ、PC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

#### smabo-appの起動

スマホでsmabo-appを起動します。

#### smabo-webを開く

PCなどのブラウザから、以下のアドレスにアクセスしてください。

```
http://smabo-app.local:9090/
```

### smabo-appから直接開く

smabo-webは、smabo-appの「smabo-webを開く」ボタンからも開くことが可能です。

![smabo-appの設定画面の「smabo-webを開く」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_open_web.png)

:::note info
smabo-appは、バックグラウンド動作に対応していませんが、「smabo-webを開く」ボタン経由で開いた場合は、smabo-app上でsmabo-webを開くことになるため、通信状態は維持されます。
:::

#### smabo-app <-> smabo-webの接続確認

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_app_connected.png)

#### smabo-app <-> smabo-mcuの接続確認

smabo-appの画面上部の「smabo-mcu」の枠で、「WebSocket」のランプが緑になればOKです。

![smabo-appの画面上部の「smabo-mcu」の枠で、WebSocketのランプが緑になった状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_mcu_connected.png)

#### smabo-web <-> smabo-mcuの接続確認

「設定（Config）」タブの「マイコン (smabo-mcu)」→「マイコンの接続確認」で、「REST (web↔smabo-mcu)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからマイコンへのREST疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mcu_web_rest_ping_v2.png)
<br>

その後、smabo-webの「設定（Config）」タブを開いてください。

### サーボ設定

smabo-webの「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、各サーボの設定を変更可能です。

ここでは、
- 「head_pan」を有効化

します。

![smabo-webのConfigでhead_panを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_config_head_pan_enable.jpg)

### コントローラー制御

コントローラー制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「manual」

に設定し、「保存（Save）」をクリックしてください。

![head_panのmodeをmanualに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_config_mode_manual.jpg)
<br>

「サーボ（Servo）」タブで各サーボの角度を変更すると、それに合わせてsmaboが左右に動作します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_manual.gif)

### ランダム制御

ランダム制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「random」
- 「group」を「neck」

に設定し、「保存（Save）」をクリックしてください。

![head_panのmodeをrandom、groupをneckに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_config_mode_random.jpg)

:::note info
**random_group**

同じrandom_groupに設定されたサーボモーターは、同じタイミングでランダムに動作します。

なお、新規のrandom_groupは「+ ランダムのグループを追加（+ Add Random group）」をクリックすると、追加できます。

![smabo-webの「Add Random group」でランダム動作グループを追加](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand_add_random_group.png)
:::

しばらく待つと、ランダムなタイミングでsmaboが左右に動作することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_random.gif)

### 画像処理による制御

画像処理による制御の手順を説明します。

#### smabo-appの設定

smabo-appの画面下にある「カメラ（Camera）」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_camera_button.png)
<br>

今回はスマホの中で画像処理して、その結果を渡すので、smabo-webの「設定（Config）」タブの「スマホ (smabo-app)」→「カメラ」で
- 画像処理の結果 (/vision/\*)

をONにしてください（初期設定ではONになっています）。

![smabo-webの設定タブの「スマホ (smabo-app)」→「カメラ」→「送信するデータ」](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_settings_vision_results_v2.png)

:::note info
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

#### smabo-webの設定

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「manual」

に設定し、「保存（Save）」をクリックしてください。

![head_panのmodeをmanualに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_config_mode_manual.jpg)
<br>

「画像処理（Vision）」タブの「検出（Detection）」にて、
- 「有効（Enabled）」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_vision_detection.jpg)
<br>

次に、「動作（Behaviors）」の
- 「Servo follow」を有効化し、
- 「パンの関節（Pan joint）」を「head_pan」
- 「パンの向き（Pan direction）」を「逆 (−1)（reversed (−1)）」

に設定します。

![BehaviorsでサーボをFollowさせPan Directionをreversedに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck_vision_servo_follow.jpg)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するようにsmaboが首振りすることが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_neck_img_proc.gif)

# 次回

次回は「【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt_motor_manual_control.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第4回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第5回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- 【第6回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第7回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- 【第8回】🔌 smabo-mcu：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第9回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- **【第10回】🔄 首振り：スマホロボットにサーボモータで首振りさせる（MG996R）（この記事）**
- 【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-rmap-0_v5.png" alt="smabo 製作ガイドのロードマップ図（🔄 首振り を強調）" width="400">
