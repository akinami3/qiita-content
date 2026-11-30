---
title: '【smabo 製作ガイド 5/18】😊 smaboの顔'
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
この記事は「smabo 製作ガイド」（全 18 回）の第 5 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

スマホ画面に表示される smabo の顔をカスタマイズし、表情の変更やコントローラーでの視線操作を行います。

## ロードマップ

本ページは、以下ロードマップ「smaboの顔」のガイドページです。

また、本ページは「smabo-app」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_face-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（smaboの顔 をハイライト）" width="400">

## 概要

本ページでは「smaboの顔機能」について解説します。

具体的には、以下の内容を実施します。

- smabo-webから、smaboの表情を変更
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_change.gif)

- smabo-webから、smaboの目をコントロール
![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_manual.gif)

![smabo システム構成図（smaboの顔 をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_face-sys-1.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | smabo-appをインストールしたスマートフォン |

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

その後、smabo-webの「Face」タブを開いてください。

### smaboの顔のカスタマイズ

smaboの顔は、「Face Settings」から設定を変更できます。

![smabo-appの「Face Settings」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_face_settings_button.png)

設定では「目の大きさ」「目の種類」「背景色の変更」などができます。

![smabo-appの顔の設定画面（目の種類・背景色など）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_face_settings.png)

### smaboの表情の変更

smabo-webの「Face」タブの「Expression」で表情の名前（smabo-appのFace settingsで付けた名前）を入力して「Set」をクリックするか、表情名のボタンをクリックすると、smaboの目の種類が変化します。名前の大文字・小文字は区別しません。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_change.gif)

### smaboの目をコントローラーで動かす

smaboの目はデフォルトでは、ランダムに動きますが、モードを「Follow」に変更すると、外部からの通信により自由に動かすことができます。

![smabo-appの顔のモードを「Follow」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_eye_follow_mode.png)

例えば、smabo-webの「Face」タブの「Gaze control」でコントローラを操作すると、それに合わせて目が動くことが確認できます。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_manual.gif)

## 次回

次回は、以下ロードマップの

- [ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_face-rmap-2.png" alt="smabo 製作ガイドのロードマップ図（次回：ベースパーツの作成 をハイライト）" width="400">

---

前の回: [📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)  
次の回: [📲 スマホのセンサー](https://smabo-smartphone-robot.github.io/guides/smabo_sensors/)
