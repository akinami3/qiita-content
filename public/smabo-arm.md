---
title: '【smabo 製作ガイド 14/18】🦾 ロボットアーム'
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
この記事は「smabo 製作ガイド」（全 18 回）の第 14 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

必要な構成：smabo-app + smabo-esp32

## ロードマップ

本ページは、以下ロードマップ「ロボットアーム」のガイドページです。

また、本ページは「[smabo-esp32](https://smabo-smartphone-robot.github.io/guides/smabo-esp32/)」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（ロボットアーム をハイライト）" width="400">

## 概要

本ページでは「ロボットアーム機能」について解説します。

具体的には、以下の内容を実施します。
- ロボットアームのコントローラー制御
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_arm_manual.gif)

## 必要パーツ

「[smabo-esp32](https://smabo-smartphone-robot.github.io/guides/smabo-esp32/)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| SG90 × 4 | [link](https://akizukidenshi.com/catalog/g/gM-08761/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/arm/sg90/sg90_1_L.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_1_l.png)

- smabo-hardware/stl/arm/sg90/sg90_1_R.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_1_r.png)

- smabo-hardware/stl/arm/sg90/sg90_2.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_2.png)

- smabo-hardware/stl/arm/sg90/sg90_3_concave.stl
  ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_3_concave.png)

- smabo-hardware/stl/arm/sg90/sg90_3_convex.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_3_convex.png)

- smabo-hardware/stl/arm/sg90/sg90_4_concave.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_4_concave.png)

- smabo-hardware/stl/arm/sg90/sg90_4_convex.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_4_convex.png)

- smabo-hardware/stl/arm/sg90/sg90_5_concave.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_5_concave.png)

- smabo-hardware/stl/arm/sg90/sg90_5_convex.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_5_convex.png)

- smabo-hardware/stl/arm/sg90/sg90_5_hand.stl
    ![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_print_sg90_5_hand.png)

- smabo-hardware/stl/base/pca9685_stopper_l.stl
  - 背面でpca9685を固定していた時と同じパーツを使用します。
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_pca9685_stopper_l.png)

- smabo-hardware/stl/base/pca9685_stopper_r_top.stl × 2
  - 背面でpca9685を固定していた時と同じパーツを使用します。
  - 左右で同じパーツを使用するため、2つ印刷します
    ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_print_pca9685_stopper_r_top.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![ロボットアーム 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_smabo_arm_v2.gif)

:::note info
**組み立ての際のポイント**

組み立て動画では、SG90、pca9685の取り付け手順は分からないため、以下に記載します。

なお、各関節の可動範囲は下動画のようになるため、参考にしながら組み立ててください。
![ロボットアーム 可動範囲](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_arm_joint_range.gif)

下図のように「sg90_1_L」と「sg90_1_R」でsg90を固定し、ボディに取り付けます。
（凹んでいる部分に、ケーブルが通るように取り付けてください）

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_1.webp)
![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_1_body.webp)

smaboの背面に設置されていたpca9685のサーボモータドライバを、「pca9685_stopper_l.stl」「pca9685_stopper_r_top.stl × 2」でsmaboの上部に付け替えます（ケーブルの長さが足りないため）。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_pca9685_top.webp)

「sg90_2」を上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、SG90に付属のネジでホーンとサーボを固定してもOKです）。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_2.webp)

アームの本体部分を組み立てます。
「sg90_3_concave」と「sg90_3_convex」、「sg90_4_concave」と「sg90_4_convex」、「sg90_5_concave」と「sg90_5_convex」をそれぞれ組み合わせて、アームの本体部分を作ります。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_3.webp)
![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_4.webp)
![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_sg90_5.webp)

ハンドを取り付けます。
「sg90_5_hand」を取り付けます。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_assemble_hand.webp)

最後に、ボディにアームを取り付けます。
![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_complete.webp)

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
| SG90（アームの関節1）のコネクタ | PCA9685のchannel 3 | - |
| SG90（アームの関節2）のコネクタ | PCA9685のchannel 4 | - |
| SG90（アームの関節3）のコネクタ | PCA9685のchannel 5 | - |
| SG90（アームの関節4）のコネクタ | PCA9685のchannel 6 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、アームの根本の関節からchannel=3, channel=4, channel=5, channel=6に接続してください。

![アーム用サーボ4個とPCA9685・ESP32の配線図](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/fritzing_arm_v2.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_complete.webp)

## 動作手順

### 起動手順

**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**

#### smabo-brainの起動

最初に、PC/SBCからsmabo-brainを起動します。

```bash
cd ~/smabo-brain
```

```bash
python3 -m brain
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

#### smabo-brain <-> smabo-webの接続

smabo-webアクセス時に、右下に「Brain connected」と表示されればOKです。

![smabo-web右下の「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_brain_connected.png)

#### smabo-brain <-> esp32の接続

smabo-webの「Config」タブにて、「WS (brain <-> ESP32)」の右側にある「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのWebSocket疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_web_ws_ping.png)

:::note info
**接続できなかった場合**

上記手順で通信の疎通が失敗した場合は、`config.json`のWiFiの設定を確認してください。もし、間違っている箇所があった場合、修正した後esp32に再書き込みしてください。
:::

#### smabo-web <-> esp32の接続

「Config」タブの「REST (web <-> ESP32)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのREST疎通確認（OK表示）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/esp32_web_rest_ping.png)

### サーボ設定

smabo-webの「Config」タブの「Modes/servos」にて、各サーボの設定を変更可能です。

- 「arm_joint_1」「arm_joint_2」「arm_joint_3」「arm_joint_4」を有効化

します。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_servo_enable.webp)

### コントローラー制御

コントローラー制御の手順を説明します。

「Config」タブの「Modes/servos」にて、arm_joint_1～4の

- 「mode」を「manual」

に設定してください。

![alt text](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_servo_mode_manual.webp)

「Servo」タブで各サーボの角度を変更すると、それに合わせてアームが動作します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_arm_manual.gif)

## 次回

次回は、以下ロードマップの

- [動作計画](https://smabo-smartphone-robot.github.io/guides/plan/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm-rmap-3.png" alt="smabo 製作ガイドのロードマップ図（次回：動作計画 をハイライト）" width="400">

---

前の回: [🚗 移動ロボット](https://smabo-smartphone-robot.github.io/guides/mobile/)  
次の回: [⚙️ エンコーダ付移動ロボット](https://smabo-smartphone-robot.github.io/guides/encmobile/)
