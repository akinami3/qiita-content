---
title: 'スマホロボットにスマホのカメラで物体を認識させる【smabo 製作ガイド 第7回】'
tags:
  - 画像認識
  - Python
  - スマートフォン
  - ロボット
  - 個人開発
private: false
updated_at: '2026-12-01T07:38:11+09:00'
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
本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」と「[smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)」のガイドを実施している前提で話を進めます。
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
**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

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

#### smabo-appの接続

smabo-appを起動し、しばらくして「Brain connected」と表示されればOKです。

![smabo-appの「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_brain_connected.png)
<br>

その後、smabo-webの「Vision」タブを開いてください。

### 画像認識

smabo-webの「Vision」タブにて画像認識に関する設定が可能で、「Detection」の「Enabled」を有効化することで、画像認識機能を有効化できます。

![smabo-webのVisionタブで画像認識を有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_detection.png)
<br>

画像認識はいくつかの種類が用意してあり、「Mode」を変更することで、以下の物体を認識可能です。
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

「Behaviors」にて、認識結果をもとにした制御も可能です。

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
- smabo-appの顔のモードを「Follow」に

![smabo-appの顔のモードを「Follow」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_eye_follow_mode.png)
<br>

設定します。

この状態で、認識対象の物体をカメラの前に持ってくると、smaboの目が追従することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

# 次回

次回は「【第8回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://smabo-smartphone-robot.github.io/guides/base/)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_base_v2.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】🧠 smabo-brain：[スマホロボットの頭脳を作る](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
- 【第4回】😊 smaboの顔：[スマホロボットの顔を制御する](https://smabo-smartphone-robot.github.io/guides/smabo_face/)
- 【第5回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://smabo-smartphone-robot.github.io/guides/audioproc/)
- **【第7回】👁️ 画像処理：スマホロボットにスマホのカメラで物体を認識させる（この記事）**
- 【第8回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://smabo-smartphone-robot.github.io/guides/base/)
- 【第9回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://smabo-smartphone-robot.github.io/guides/arm/)
- 【第14回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://smabo-smartphone-robot.github.io/guides/encmobile/)
- 【第15回】🤖 brain-ros：[スマホロボットをROS 2と連携する](https://smabo-smartphone-robot.github.io/guides/brainros/)
- 【第16回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第17回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/imgproc-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（👁️ 画像処理 を強調）" width="400">
