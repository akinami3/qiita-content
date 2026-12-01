---
title: 'スマホロボットに音声認識と発話をさせる【smabo 製作ガイド 第6回】'
tags:
  - 音声認識
  - Flutter
  - スマートフォン
  - ロボット
  - 個人開発
private: false
updated_at: '2026-12-02T08:31:18+09:00'
id: 8571bc36d3df62abb17b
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
本ページは「[smabo-app](https://qiita.com/akinami/items/1854c73e65807b740343)」のガイドを実施している前提で話を進めます。
:::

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

その後、smabo-webの「Face」タブを開いてください。

### 音声認識

smaboに対して「smabo」と話しかけると、smaboの目が虹色に光ります（wake upワードはsmabo-appの設定画面から変更できます）。

目が虹色の状態で何か言葉を話すと、音声認識が開始されます（認識する言語は、smabo-appの設定画面から変更できます）。

![smabo-appが音声を聞き取っている画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_voice_listening.png)
<br>

目の色が戻った後に、smabo-webの「Face」タブの「Recognized speech」を確認すると、先ほど話した言葉が表示されます。

![smabo-webに表示されたsmabo-appの音声認識結果](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_recognized_speech.png)

### 音声発話

smabo-webの「Face」タブの「Speech / Say」で、任意の文章を入力し、「Say」ボタンをクリックすると入力された音声がスマホから発話されます（発話する言語は、smabo-appの設定画面から変更できます）。

![smabo-webで指定した文字列をsmaboが発話する画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_speech_say.jpg)
<br>

なお、「Bubble ON」「Speak ON」ボタンにて発話のON/OFF、吹き出しの有無を設定可能です。

![smabo-appの発話ON/OFFと吹き出し表示の設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/app_speech_toggle.png)

# 次回

次回は「【第7回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/img_proc_smabo_web.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】🧠 smabo-brain：[スマホロボットの頭脳を作る](https://qiita.com/akinami/items/db33cf44c8cc83650508)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第4回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第5回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- **【第6回】🎤 音声処理：スマホロボットに音声認識と発話をさせる（この記事）**
- 【第7回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- 【第8回】🧩 ベースパーツの作成：[スマホロボットの土台を3Dプリントする](https://qiita.com/akinami/items/04c97d100fc39d940d81)
- 【第9回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://qiita.com/akinami/items/668459691cc4cafd1b10)
- 【第14回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://qiita.com/akinami/items/47708de06c6ee99c257a)
- 【第15回】🤖 brain-ros：[スマホロボットをROS 2と連携する](https://qiita.com/akinami/items/70f6b75363e15a8701bb)
- 【第16回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第17回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/audioproc-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（🎤 音声処理 を強調）" width="400">
