---
title: "【smabo 製作ガイド 第17回】\U0001F4D0 動作計画"
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: '2026-12-01T06:58:45+09:00'
id: 39ab27aa6cb5ad450dc8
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
本ページは「[ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)」「[brain-ros](https://smabo-smartphone-robot.github.io/guides/brainros/)」のガイドを実施している前提で話を進めます。
:::

本ページでは「動作計画」機能の実装について解説します。

具体的には、以下の内容を実施します。

- 動作計画の実施
  ![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_real.gif)

## 必要パーツ

新たに必要なパーツはありません。

## パーツの印刷

今回、新たに追加されるパーツはありません。

## 組み立て手順

今回、新たな組み立てはありません。  
「[ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)」で組み立てたものをそのまま使います。

## 配線

今回、新たな配線はありません。  
「[ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)」の配線のまま使います。

## 完成形

今回作成したロボットの完成形は下図のようになります。

※ 新たに配線はしていないため、「[ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)」の時と同じになります。

![ロボットアームを取り付けたsmaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/arm_complete.webp)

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

#### smabo-brain <-> smabo-webの接続

smabo-webアクセス時に、右下に「Brain connected」と表示されればOKです。

![smabo-web右下の「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_brain_connected.png)

#### smabo-brain-ros <-> smabo-webの接続

smabo-webは、Navigationタブの「Start SLAM」「Start Navigation」や、Motion Planタブの「Start Motion Plan」を押したときに、smabo-brain-rosへ自動で接続します。接続後、インジケーターが緑色になればOKです。

![smabo-webのNavigationタブで、smabo-brain-rosに接続した後の緑色のインジケーター](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_ros_connected.png)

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
<br>

次に、smabo-webの「Motion Plan」タブを開いてください。

### サーボ設定

smabo-webの「Config」タブの「Modes/servos」にて、

- 「arm_joint_1」「arm_joint_2」「arm_joint_3」「arm_joint_4」を有効化
- 「mode」を「manual」

に設定してください。

![smabo-webのConfigタブ。「arm_joint_1」〜「arm_joint_4」の有効化と「mode」の「manual」を赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_servo_settings.png)

### 動作計画モードの起動

最初に「Start Motion Plan」をクリックして、動作計画モードを開始します。

![smabo-webのMotion Planタブ。「Start Motion Plan」ボタンを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_start.png)

### 目標姿勢の指定

ロボットアームを動かしたい姿勢に設定します。

最初に、「Planning group」で動かすグループを選択します。

ここでは、「arm」を選択してください。

![smabo-webのMotion Planタブ。「Planning group」の「arm」を赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_group_arm.png)
<br>

次に、ロボットアームの姿勢を設定します。

arm_joint_1〜3を任意の角度に設定してください。

![smabo-webのMotion Planタブ。arm_joint_1〜3の目標角度のスライダーを赤枠で囲んだ画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_goal_joints.png)

### 計画と実行

動作計画のプランと実行を行います。

最初に、「Plan」をクリックすると、ロボットアームが現在姿勢から目標姿勢までに至る動作が計画されます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_web.gif)
<br>

そして、「Execute」をクリックすると、実際のsmaboのアームがPlanで計画した内容に従って、動作することを確認できます。

※ 下動画では、「Plan & Execute」ボタンにより、計画と動作を同時に実施しています。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/plan_real.gif)

# 目次

- 【第0回】[smabo とは](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】[🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
- 【第2回】[🖥️ smabo-web](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】[📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
- 【第4回】[😊 smaboの顔](https://smabo-smartphone-robot.github.io/guides/smabo_face/)
- 【第5回】[📲 スマホのセンサー](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】[🎤 音声処理](https://smabo-smartphone-robot.github.io/guides/audioproc/)
- 【第7回】[👁️ 画像処理](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第8回】[🧩 ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)
- 【第9回】[🔌 smabo-esp32](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】[🤏 ハンド](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】[🔄 首振り](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】[🚗 移動ロボット](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】[🦾 ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)
- 【第14回】[⚙️ エンコーダ付移動ロボット](https://smabo-smartphone-robot.github.io/guides/encmobile/)
- 【第15回】[🤖 brain-ros（セットアップ・概要）](https://smabo-smartphone-robot.github.io/guides/brainros/)
- 【第16回】[🗺️ ナビゲーション](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- **【第17回】📐 動作計画（この記事）**
