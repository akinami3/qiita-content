---
title: '【smabo 製作ガイド 7/18】🎤 音声処理'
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
この記事は「smabo 製作ガイド」（全 18 回）の第 7 回です。[目次](https://smabo-smartphone-robot.github.io/)
:::

ウェイクワードで起動して話しかけると smabo-brain が音声認識し、smabo-web から任意の文章を発話させます。

## ロードマップ

本ページは、以下ロードマップ「音声処理」のガイドページです。

また、本ページは「smabo-app」のガイドを実施している前提で話を進めます。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/audioproc-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（音声処理 をハイライト）" width="400">

## 概要

本ページでは「音声処理機能」について解説します。

具体的には、以下の内容を実施します。
- スマホで取得した音声を、音声認識
  - 認識結果をsmabo-webに表示
![smabo-webに表示されたsmabo-appの音声認識結果](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_recognized_speech.png)

- smabo-webで指定した文字列を発話
![smabo-webで指定した文字列をsmaboが発話する画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_speech_say.jpg)

![smabo システム構成図（音声処理 をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/audioproc-sys-1.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | smabo-appをインストール済みのスマホ |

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

### 音声認識

smaboに対して「smabo」と話しかけると、smaboの目が虹色に光ります（wake upワードはsmabo-appの設定画面から変更できます）。

目が虹色の状態で何か言葉を話すと、音声認識が開始されます（認識する言語は、smabo-appの設定画面から変更できます）。

![smabo-appが音声を聞き取っている画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_voice_listening.png)

目の色が戻った後に、smabo-webの「Face」タブの「Recognized speech」を確認すると、先ほど話した言葉が表示されます。

![smabo-webに表示されたsmabo-appの音声認識結果](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_recognized_speech.png)

### 音声発話

smabo-webの「Face」タブの「Speech / Say」で、任意の文章を入力し、「Say」ボタンをクリックすると入力された音声がスマホから発話されます（発話する言語は、smabo-appの設定画面から変更できます）。

![smabo-webで指定した文字列をsmaboが発話する画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_speech_say.jpg)

なお、「Bubble ON」「Speak ON」ボタンにて発話のON/OFF、吹き出しの有無を設定可能です。

![smabo-appの発話ON/OFFと吹き出し表示の設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_speech_toggle.png)

## 次回

次回は、以下ロードマップの

- [ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)

について解説します。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/audioproc-rmap-2.png" alt="smabo 製作ガイドのロードマップ図（次回：ベースパーツの作成 をハイライト）" width="400">

---

前の回: [📲 スマホのセンサー](https://smabo-smartphone-robot.github.io/guides/smabo_sensors/)  
次の回: [👁️ 画像処理](https://smabo-smartphone-robot.github.io/guides/imgproc/)
