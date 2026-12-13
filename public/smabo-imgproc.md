---
title: 'スマホロボットにスマホのカメラで物体を認識させる【smabo 製作ガイド 第6回】'
tags:
  - 画像認識
  - Flutter
  - スマートフォン
  - ロボット
  - 個人開発
private: false
updated_at: '2026-12-12T19:41:23+09:00'
id: e29e584ded120b2b9934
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
本ページは「[smabo-web](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)」のガイドを実施している前提で話を進めます。
:::

本ページでは「画像処理機能」について解説します。

具体的には、以下の内容を実施します。
- カメラから取得した画像をもとに、対象物体を識別
  - 識別結果をsmabo-webで可視化
  - 識別結果をもとにsmaboの目を制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/img_proc_smabo_web.gif)
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

## 必要パーツ

今回、必要なパーツはありません。

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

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
<br>

その後、smabo-webの「画像処理（Vision）」タブを開いてください。

### smabo-appの設定

smabo-appの画面下にある「カメラ（Camera）」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_camera_button.png)
<br>

今回はスマホ内部で画像処理した結果を送信するため、smabo-webの「設定（Config）」タブの「スマホ (smabo-app)」→「カメラ」で
- 画像処理の結果 (/vision/\*)

をONにしてください（初期設定ではONになっています）。

![smabo-webの設定タブの「スマホ (smabo-app)」→「カメラ」→「送信するデータ」](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_settings_vision_results_v2.png)

:::note info
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

### 画像認識

smabo-webの「画像処理（Vision）」タブにて画像認識に関する設定が可能で、「検出（Detection）」の「有効（Enabled）」を有効化することで、画像認識機能を有効化できます。

![smabo-webのVisionタブで画像認識を有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_detection.png)
<br>

画像認識はいくつかの種類が用意してあり、「モード（Mode）」を変更することで、以下の物体を認識可能です。
- ARマーカー
- 指定した色の物体
- 顔認識
- QRコード

![画像認識モードの選択（ARマーカー・色・顔・QRコード）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_mode.png)
<br>

なお、Min sizeを設定することで
- 画像内で認識対象とする物体の最小サイズ（このサイズ以上の物体は認識対象とする）

を設定可能です（プレビューを有効化すると、右下に最小サイズの枠が表示されます）。

![画像認識の最小サイズ設定とプレビューの枠](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_min_size.png)
 
### 物体認識をもとに制御

「動作（Behaviors）」にて、認識結果をもとにした制御も可能です。

具体的には、
- 認識した中で、「一番大きい物体」の座標や画像サイズをもとに制御

します。

![認識した物体の座標をもとに制御するBehaviors設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_behaviors.png)
<br>

制御の種類としては、以下になります。
- 目の制御
  - 認識した物体を追従するようにsmaboの目が動作
- サーボの制御
  - 認識した物体に追従するようにサーボが動作
  - 左右方向、上下方向それぞれにサーボを設定可能
  - 詳細は「[首振り](https://qiita.com/akinami/items/4ead7552bfb257bbf110)」にて解説
- 二輪駆動ロボットの制御
  - 認識した物体を追従するようにロボットを制御
  - 物体のサイズが、target sizeに設定されたサイズを維持するように、ロボットが前進、後退
  - 詳細は、「[移動ロボット](https://qiita.com/akinami/items/9d3b250e8335293094e1)」にて解説

例えば、「目の制御」の場合、
- smabo-appの顔のモードを「追従（Follow）」に

![smabo-appの顔のモードを「追従（Follow）」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_eye_follow_mode.png)
<br>

設定します。

この状態で、認識対象の物体をカメラの前に持ってくると、smaboの目が追従することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

# 次回

次回は「【第7回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_base_v2.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第4回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第5回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- **【第6回】👁️ 画像処理：スマホロボットにスマホのカメラで物体を認識させる（この記事）**
- 【第7回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- 【第8回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第9回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第10回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第11回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第12回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第13回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第14回】🤖 smabo-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第15回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第16回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/imgproc-rmap-0_v4.png" alt="smabo 製作ガイドのロードマップ図（👁️ 画像処理 を強調）" width="400">
