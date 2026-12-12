---
title: 'スマホロボットをESP32で制御する【smabo 製作ガイド 第8回】'
tags:
  - ESP32
  - micropython
  - 電子工作
  - IoT
  - ロボット
private: false
updated_at: '2026-12-02T08:35:19+09:00'
id: 8009a5fc8e4c87c0923c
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
本ページは「[ベースパーツの作成](https://qiita.com/akinami/items/04c97d100fc39d940d81)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-esp32」のセットアップ手順について解説します。

smabo-esp32は
- esp32に繋いだセンサやアクチュエータの制御

の役割を担います。

![smabo システム構成図（smabo-esp32 をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-esp32-sys-1_v2.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| ESP32-DevKitC | [link](https://www.amazon.co.jp/dp/B0GTY64KDC) | 互換品でも可 |
| ブレッドボード（SAD101）<br> | [link](https://www.amazon.co.jp/dp/B00DSKCS68) | 一般的なブレッドボードは5穴ですが、こちらは6穴になっています。<br>6穴でないとESP32のサイズ的に横幅が足りないので注意してください |
| ジャンプワイヤー | [link](https://www.amazon.co.jp/dp/B06Y48V9DL) | - |
| 電池ボックス（単3×4本、電池スナップ対応） | [link](https://www.amazon.co.jp/dp/B011IJQ4DI) | 電池スナップ対応の方が、取り回しが良いのでお勧めです。 |
| 電池スナップ（電池ボックス用） | [link](https://www.monotaro.com/p/6866/1105/) | コネクタピン付きの方が、ブレッドボードに差しやすくて、抜けにくいのでお勧めです。 |
| 充電式単三電池 × 4 | [link](https://www.amazon.co.jp/dp/B00CWNMV4G) | 充電式の方がおすすめです。 |
| 電池充電器 | [link](https://www.amazon.co.jp/dp/B07FQJJ58Z) | - |
| サーボモータドライバ PCA9685 | [link](https://www.amazon.co.jp/dp/B01D1D0CX2) | 互換品でも可<br><br>「ハンド」「首振り」「ロボットアーム」のページの内容を実装する際に必要です。<br>これらの内容を実施しない場合は不要 |
| ミニブレッドボード | [link](https://www.amazon.co.jp/dp/B01KRAS4NC) | 裏面が粘着テープになっているもの |
| TB6612FNG搭載 デュアルモータードライバ | [link](https://www.amazon.co.jp/dp/B09C5MSYCC) | 互換品でも可（ただし、ピンヘッダ付きでないものは自分ではんだ付けする必要があります）<br><br>「移動ロボット」「エンコーダ付き移動ロボット」のページの内容を実装する際に必要です。<br>これらの内容を実施しない場合は不要 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/base/bread_board_stopper_bottom_l.stl
    ![3Dプリントしたブレッドボード固定パーツbread_board_stopper_bottom_l](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_bread_board_stopper_bottom_l.png)

- smabo-hardware/stl/base/bread_board_stopper_bottom_r.stl
    ![3Dプリントしたブレッドボード固定パーツbread_board_stopper_bottom_r](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_bread_board_stopper_bottom_r.png)

- smabo-hardware/stl/base/bread_board_stopper.stl
    ![3Dプリントしたブレッドボード固定パーツbread_board_stopper](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_bread_board_stopper.png)

- smabo-hardware/stl/base/mini_bread_board_stand.stl
    ![3Dプリントしたミニブレッドボード用スタンド](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_mini_bread_board_stand.png)

- smabo-hardware/stl/base/pca9685_stopper_l.stl
    ![3Dプリントしたサーボドライバ固定パーツpca9685_stopper_l](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_pca9685_stopper_l.png)

- smabo-hardware/stl/base/pca9685_stopper_r_bottom.stl
    ![3Dプリントしたサーボドライバ固定パーツpca9685_stopper_r_bottom](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_pca9685_stopper_r_bottom.png)

- smabo-hardware/stl/base/pca9685_stopper_r_top.stl
    ![3Dプリントしたサーボドライバ固定パーツpca9685_stopper_r_top](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_pca9685_stopper_r_top.png)

- 【オプション】smabo-hardware/stl/base/in_base_plate_wire_hole.stl
    ![3Dプリントした仕切りパーツin_base_plate_wire_hole](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_in_base_plate_wire_hole.png)
    - 本パーツは、「smabo内の仕切り」として使用できます。
    ![smabo内の仕切りとして取り付けたin_base_plate](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_in_base_plate_partition.jpg)

## ブレッドボードについて

SAD101は購入時の状態では、＋極の真ん中にジャンプワイヤーが挿さっています。

smaboでは、
- +極の「**右側**」を6V電源（乾電池×4）用
- +極の「**左側**」を3.3V電源（ESP32からの出力）用

として使用します。

※ 左側を3.3Vにするのは、ESP32の信号ピン（3.3V系）に、3.3Vより高い電圧の信号が入らないようにするためです。

![ブレッドボードの電源レーン（左側が3.3V、右側が6V）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_power_rails_v2.png)
<br>

そのため、真ん中のジャンプワイヤーは外してください。

![ブレッドボード中央のジャンプワイヤーを外す](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_remove_jumper.png)

:::note info
**ブレッドボードの中身について**

ブレッドボードの裏面を見てみると、金属の棒が固定してあることがわかります。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_back.png" alt="" width="300">
<br>

そのため、「同じ棒と繋がっている穴」に、複数のジャンプワイヤーを刺した場合、それらは回路的に繋がることになります。

![ブレッドボード上で回路が繋がる穴の並び](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_connection.png)
<br>

特に、SAD101の場合
- +極のみ真ん中で途切れていて左右に分かれている

ため、ジャンプワイヤーは、「+極を1直線に繋ぐために付いていた」ということになります。

※ 今回は、先述の通り左右で違う電源を使用するため、外しています
:::

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![smabo-esp32 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_base_bread_board_v2.gif)

:::note info
**組み立ての際のポイント**

各パーツを使って、ブレッドボード、PCA9685、ミニブレッドボードを取り付けてください。

なお、特に以下の点には注意してください。
- ESP32はブレッドボードの左端に差し込んでください
- ミニブレッドボードは、背面の粘着テープを使って貼り付けてください
- バッテリーボックスはsmaboの中に配置し、ジャンプワイヤーのみを外側に出して、ブレッドボードに挿す形で配線してください
  - 配線位置については、「配線」の章にて説明します

![ESP32・ブレッドボード・サーボドライバの組み立て位置](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_assembly_points.jpg)
:::

## 配線

:::note alert
**ブレッドボードの+極について**

SAD101購入時についていた、**+極のジャンプワイヤーは必ず外してください**。
ついたままだと、**ESP32, アクチュエータが破損する**可能性があります。
![ブレッドボード中央のジャンプワイヤーを外す](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_breadboard_remove_jumper.png)
:::

今回は、アクチュエータなどは動かさないため、以降の準備として「乾電池バッテリーの配線」のみを行います。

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

先述したように、+極は右側と左側で扱う電圧が異なるため
- 今後の配線で、**+極の片方に6V, 3.3V電源を混在させると、ESP32やアクチュエータが破損する原因になる**

ため、配線の際は十分に注意してください。

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

![ESP32-DevKitCと電池ボックスの配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_esp32_battery_box_v2.png)

<!-- ## 完成形

今回作成したロボットの完成形は下図のようになります。

＜ここに完成形の画像を入れる＞ -->

## smabo-esp32のセットアップ

### Thonny（書き込みソフト）のインストール

以下サイトから、PCのOSにあったThonnyのインストーラーのDL、インストールを行います。

https://thonny.org/

インストールが完了したら、Thonnyを起動してください。

#### ソースコードの書き込み

ESP32とパソコンをUSBケーブルで接続した状態で、右下のボタンをクリックし「MicroPython(ESP32)」を選択します。

![ThonnyでインタプリタにMicroPython(ESP32)を選択](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_thonny_select_interpreter.jpg)
<br>

その後、「smabo-esp32」内のpythonファイルを全て選択した状態で右クリックし、「/にアップロード」を選択すると、esp32に書き込まれます。

![Thonnyでソースコードをesp32にアップロード](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_thonny_upload_source.jpg)

#### 設定ファイルの書き込み

次に、設定ファイルを書き込みます。

configsディレクトリからお手持ちのesp32の種類にあったjsonファイルを選択し、「config.json」という名前でコピーを作成します。

![設定ファイルをコピーしてconfig.jsonを作成](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_config_copy.jpg)
<br>

以下項目を、環境に応じて記載してください。
- `wifi/ssid`：接続ネットワークのSSID
- `wifi/password`：接続ネットワークのpassword

:::note info
**接続先WiFiの周波数について**

WiFiの周波数には2.4GHzと、5GHzの2種類がありますが、
- esp32は、2.4GHzにしか対応していない

ため注意してください。

一般に、
- Buffalo-G-ooooのようにSSIDに「G」がついている場合は、2.4GHz
- Buffalo-A-ooooのようにSSIDに「A」がついている場合は、5GHz

となるため、ここで指定するSSIDは「G」がついている方にしてください。
:::

![config.jsonにWi-FiのSSID・パスワード・IPアドレスを設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_config_wifi_ip.jpg)
<br>

設定の記入が完了したら、ソースコードの時と同様に、config.jsonをesp32へ書き込みます。

![Thonnyでconfig.jsonをesp32へ書き込み](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_config_upload.jpg)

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

各種プログラムの起動、通信が確認できればOKです。

# 次回

次回は「【第9回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_hand_manual.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第4回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第5回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- 【第6回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第7回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- **【第8回】🔌 smabo-esp32：スマホロボットをESP32で制御する（この記事）**
- 【第9回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第10回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-esp32-rmap-0_v2.png" alt="smabo 製作ガイドのロードマップ図（🔌 smabo-esp32 を強調）" width="400">
