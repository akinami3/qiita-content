---
title: 'スマホロボットにサーボモータで首振りさせる（MG996R）【smabo 製作ガイド 第10回】'
tags:
  - ESP32
  - micropython
  - サーボモータ
  - 画像認識
  - 電子工作
private: false
updated_at: '2026-12-23T07:29:04+09:00'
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
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-manual.gif)

- 首振りのランダム制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-random.gif)

- 画像認識による首振り制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-img-proc.gif)

## 必要パーツ

「[smabo-mcu](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| MG996R × 2 | [link](https://akizukidenshi.com/catalog/g/g112534/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/neck/mg996r/pan_stand_left.stl
    ![3Dプリントした首振り用パーツpan_stand_left](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-pan-stand-left.png)

- smabo-hardware/stl/neck/mg996r/pan_stand_right.stl
    ![3Dプリントした首振り用パーツpan_stand_right](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-pan-stand-right.png)

- smabo-hardware/stl/neck/mg996r/pan_plate_top.stl
    ![3Dプリントした首振り用パーツpan_plate_top](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-pan-plate-top.png)

- smabo-hardware/stl/neck/mg996r/tilt_post.stl
    ![3Dプリントした首振り用パーツtilt_post](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-tilt-post.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_bottom.stl
    ![3Dプリントした首振り用パーツtilt_holder_bottom](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-tilt-holder-bottom.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_top.stl
    ![3Dプリントした首振り用パーツtilt_holder_top](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-tilt-holder-top.png)

- smabo-hardware/stl/neck/mg996r/tilt_horn_lid.stl
    ![3Dプリントした首振り用パーツtilt_horn_lid](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-tilt-horn-lid.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_side.stl
    ![3Dプリントした首振り用パーツtilt_holder_side](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-print-tilt-holder-side.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![首振り 組み立て動画](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_neck_v3.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、MG996Rの取り付け手順は分からないため、以下に記載します。

なお、首振りの可動範囲は下動画のようになるため、参考にしながら組み立ててください。
左右（head_pan）は-90°から+90°まで、上下（head_tilt）は-10°から+10°まで動きます。
![首振り 可動範囲](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_neck_joint_range_v3.gif)
<br>

最初に、下図のように「pan_stand_left」と「pan_stand_right」でMG996Rを固定します。
![pan_stand_leftとpan_stand_rightでMG996Rを固定した状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-create-1.png)
<br>

そして、pan_plate_topを上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、MG996Rに付属のネジでホーンとサーボを固定してもOKです）。

![pan_plate_topを被せてサーボホーンをはめた状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-create-2.png)
<br>

次に、tilt_postにサーボホーン、tilt_holder_bottomにサーボを取り付け、tilt_holder_top、tilt_horn_lidで固定します。

![tilt_post・tilt_holder_bottom・tilt_holder_top・tilt_horn_lidでチルト用のMG996Rを組み立てた状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-create-3.png)
<br>

組み上がった各パーツはそのままだとbaseに入らないため、一度baseの一部を外してから取り付けてください。

![baseの一部を外して首振りのパーツを取り付ける様子](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-create-4.png)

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
| MG996R（首のパン）のコネクタ | PCA9685のchannel 2 | - |
| MG996R（首のチルト）のコネクタ | PCA9685のchannel 3 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、首のパンのサーボをchannel=2、チルトのサーボをchannel=3に接続してください。

![首振り用サーボとPCA9685・ESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_neck_v3.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![首振り機構を取り付けたsmaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck.png)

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

![smabo-appの設定画面の「smabo-webを開く」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app-open-web.png)

:::note info
smabo-appは、バックグラウンド動作に対応していませんが、「smabo-webを開く」ボタン経由で開いた場合は、smabo-app上でsmabo-webを開くことになるため、通信状態は維持されます。
:::

#### smabo-app <-> smabo-webの接続確認

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web-app-connected.png)

#### smabo-app <-> smabo-mcuの接続確認

smabo-appの画面上部の「smabo-mcu」の枠で、「WebSocket」のランプが緑になればOKです。

![smabo-appの画面上部の「smabo-mcu」の枠で、WebSocketのランプが緑になった状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app-mcu-connected.png)

#### smabo-web <-> smabo-mcuの接続確認

「設定」タブの「マイコン (smabo-mcu)」→「マイコンの接続確認」で、「REST (web↔smabo-mcu)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからマイコンへのREST疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/mcu-web-rest-ping.png)
<br>

その後、smabo-webの「設定」タブを開いてください。

### サーボ設定

smabo-webの「設定」タブの「モード/サーボ」にて、各サーボの設定を変更可能です。

ここでは、
- 「head_pan」と「head_tilt」を有効化

します。

![smabo-webの設定でhead_panを有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-config-head-pan-enable.jpg)

### コントローラー制御

コントローラー制御の手順を説明します。

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「手動」

に設定し、「保存」をクリックしてください。

![head_panのモードを手動に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-config-mode-manual.jpg)
<br>

「サーボ」タブで各サーボの角度を変更すると、それに合わせてsmaboが左右（head_pan）と上下（head_tilt）に動作します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-manual.gif)

### ランダム制御

ランダム制御の手順を説明します。

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「ランダム」
- 「グループ」を「neck」

に設定し、「保存」をクリックしてください。

![head_panのモードをランダム、グループをneckに設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-config-mode-random.jpg)

:::note info
**random_group**

同じrandom_groupに設定されたサーボモーターは、同じタイミングでランダムに動作します。

なお、新規のrandom_groupは「+ ランダムのグループを追加」をクリックすると、追加できます。

![smabo-webの「+ ランダムのグループを追加」でランダム動作グループを追加](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hand-add-random-group.png)
:::

しばらく待つと、ランダムなタイミングでsmaboが左右と上下に動作することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-random.gif)

### 画像処理による制御

画像処理による制御の手順を説明します。

#### smabo-appの設定

smabo-appの画面下にある「カメラ」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app-camera-button.png)
<br>

今回はスマホの中で画像処理して、その結果を渡すので、smabo-webの「設定」タブの「スマホ (smabo-app)」→「カメラ」で
- 画像処理の結果 (/vision/\*)

をONにしてください（初期設定ではONになっています）。

![smabo-webの設定タブの「スマホ (smabo-app)」→「カメラ」→「送信するデータ」](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app-settings-vision-results.png)

:::note info
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

#### smabo-webの設定

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「手動」

に設定し、「保存」をクリックしてください。

![head_panのモードを手動に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-config-mode-manual.jpg)
<br>

「画像処理」タブの「検出」にて、
- 「有効」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-vision-detection.jpg)
<br>

次に、「動作」の
- 「Servo follow」を有効化し、
- 「パンの関節（左右）」を「head_pan」
- 「パンの向き」を「逆にする」
- 「チルトの関節（上下）」を「head_tilt」（初期設定ではhead_tiltになっています）
- 「チルトの向き」を「逆にする」

に設定します。

![動作でServo followを有効にし、パンとチルトの向きを逆にする設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-vision-servo-follow.png)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するようにsmaboが首振りすることが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-neck-img-proc.gif)

# 次回

次回は「【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/tt-motor-manual-control.gif)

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

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/neck-rmap-0_v6.png" alt="smabo 製作ガイドのロードマップ図（🔄 首振り を強調）" width="400">
