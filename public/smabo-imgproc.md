---
title: "【smabo 製作ガイド 8/18】\U0001F441️ 画像処理"
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: '2026-12-01T06:11:26+09:00'
id: e29e584ded120b2b9934
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: null
agreed_posting_campaign_term: false
---
:::note info
この記事は「smabo 製作ガイド」（全 18 回）の第 8 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

スマホのカメラ映像を smabo-brain で画像認識（ARマーカー・色・顔・QR）し、認識結果をもとに smabo の目やサーボ、走行を制御します。

## ロードマップ

本ページは、以下ロードマップ「画像処理」のガイドページです。

また、本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」と「[smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/imgproc-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（画像処理 をハイライト）" width="400">

## 概要

本ページでは「画像処理機能」について解説します。

具体的には、以下の内容を実施します。
- カメラから取得した画像をもとに、対象物体を識別
  - 識別結果をsmabo-webで可視化
  - 識別結果をもとにsmaboの目を制御
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/img_proc_smabo_web.gif)
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

![smabo システム構成図（画像処理 をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/imgproc-sys-1.png)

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

#### smabo-appの接続

smabo-appを起動し、しばらくして「Brain connected」と表示されればOKです。

![smabo-appの「Brain connected」表示](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_brain_connected.png)

その後、smabo-webの「Vision」タブを開いてください。

### 画像認識

smabo-webの「Vision」タブにて画像認識に関する設定が可能で、「Detection」の「Enabled」を有効化することで、画像認識機能を有効化できます。

![smabo-webのVisionタブで画像認識を有効化](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_detection.png)

画像認識はいくつかの種類が用意してあり、「Mode」を変更することで、以下の物体を認識可能です。
- ARマーカー
- 指定した色の物体
- 顔認識
- QRコード

![画像認識モードの選択（ARマーカー・色・顔・QRコード）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/web_vision_mode.png)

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

制御の種類としては、以下になります。
- 目の制御
  - 認識した物体を追従するようにsmaboの目が動作
- サーボの制御
  - 認識した物体に追従するようにサーボが動作
  - 左右方向、上下方向それぞれにサーボを設定可能
  - 詳細は「[首振り](https://smabo-smartphone-robot.github.io/guides/neck/)」にて解説
- 二輪駆動ロボットの制御
  - 認識した物体を追従するようにロボットを制御
  - 物体のサイズが、target sizeに設定されたサイズを維持するように、ロボットが前進、後退
  - 詳細は、「[移動ロボット](https://smabo-smartphone-robot.github.io/guides/mobile/)」にて解説

例えば、「目の制御」の場合、
- smabo-appの顔のモードを「Follow」に

![smabo-appの顔のモードを「Follow」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_eye_follow_mode.png)

設定します。

この状態で、認識対象の物体をカメラの前に持ってくると、smaboの目が追従することが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

## 次回

次回は、以下ロードマップの

- [ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/imgproc-rmap-2.png" alt="smabo 製作ガイドのロードマップ図（次回：ベースパーツの作成 をハイライト）" width="400">

---

前の回: [🎤 音声処理](https://smabo-smartphone-robot.github.io/guides/audioproc/)  
次の回: [🧩 ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)
