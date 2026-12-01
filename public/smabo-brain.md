---
title: 'スマホロボットの頭脳を作る【smabo 製作ガイド 第1回】'
tags:
  - Python
  - RaspberryPi
  - ロボット
  - websocket
  - 個人開発
private: false
updated_at: '2026-12-02T08:31:09+09:00'
id: db33cf44c8cc83650508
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

本ページでは「smabo-brain」のセットアップ手順について解説します。

smabo-brainはsmaboの中で

- 各コンポーネントを中継するハブ
- 画像処理やAIなどの高度な処理の実行

の役割を担います。

![smabo システム構成図（smabo-brain をハイライト）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-brain-sys-1.png)

## セットアップ先（PC or SBC）

smabo-brainのセットアップ先には、以下の2パターンがあります。
- 外部PC
  - 「smaboとは別に用意されたPC」にsmabo-brainをセットアップ
- SBC(Single Board Computer)
  - smaboにSBCを取り付け、そのSBCにsmabo-brainをセットアップ

smabo-brain自体のセットアップ手順は同じですが、SBCの場合は
- SBC取り付け用パーツの印刷
- SBCのsmaboへの取り付け

が追加で必要になります（なお、SBCに必要なパーツの印刷手順は[ベースパーツの作成](https://qiita.com/akinami/items/04c97d100fc39d940d81)にて解説します）

そのため、最初は「外部PCへのセットアップ」をおすすめします。

:::note info
**対応SBCについて**

現状、「取り付けパーツ」が用意されているSBCは以下になります。
- ラズパイ（4 or 5）

上記以外のSBCを取り付けたい場合は「取り付けパーツの3Dモデル」をCADなどで自作する必要があります。
:::

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| 【任意】Raspberry Pi4 or 5 | - | SBCを使用する場合のみ |

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## smabo-brainのセットアップ

ここからは、smabo-brainのセットアップ手順について解説します。

なお、ここからは「ターミナル」を使ったコマンド入力が発生します。

:::note info
**ターミナル**

ターミナルとは、キーボードによる入力だけでパソコンを操作する画面（CUI）のことを言います。

一般に、システム開発ではターミナルを使って、コマンドなどを実行することが多いです。
:::

### VSCodeのインストール

最初に、ターミナルを使用する環境を構築します。

今回は、Visual Studio Code（VSCode）を使用します（VSCodeはコードエディタの一つです）。

以下サイトから、ご自身のPCのOSにあったインストーラをダウンロードしてください。

https://code.visualstudio.com

ダウンロードが完了したら、VSCodeをインストール、起動します。

### ターミナルの使い方（Linux, macの場合）

画面下部の「TERMINAL」というタブがターミナルになります。

![VS Code下部のTERMINALタブ](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/vscode_terminal.png)
<br>

以降、コマンドの記載がある際は、こちらのタブにて、コマンドを入力してください。

### ターミナルの使い方（Windows）

Windows PCを使用する場合は、WSLをインストールしてください。

WSL（Windows Subsystem for Linux）は、
- WindowsでLinuxの環境を使用できるシステム

です。

ロボット開発ではLinuxを使用できた方が後々便利なことが多いので、以降はWSL上で作業を進めます。

#### WSLのインストール

WSLのインストール手順については、以下の記事を参考にしてください。

[WSL2 のインストールとアンインストール](https://qiita.com/zakoken/items/61141df6aeae9e3f8e36)

#### mirroredモードの有効化

WSL2のデフォルト設定では、外部環境との通信ができません。

以降で、スマホやESP32といった外部機器との通信が必要になるため、以下の記事を参考にmirroredモードに設定してください。

[wsl2 mirroredネットワーク、WindowsとLinuxの良いとこどり！](https://qiita.com/shansukey/items/008669cdf392315a656f)

#### 拡張機能のインストール

WSLのインストールが完了したら、VSCodeにて以下の拡張機能をインストールしてください。
- WSL

![VS Codeの拡張機能「WSL」をインストール](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/install_wsl.jpg)

#### WSLの中に入る

拡張機能のインストールが完了したら、

1. 「><」マークをクリック
2. 「Connect to WSL」をクリックしてください。

![VS Codeの「Connect to WSL」を選択してWSLに接続](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/connect_wsl.jpg)
<br>

画面左下に「WSL：Ubuntu」と表示されていればOKです。ここで、画面下部の「TERMINAL」というタブがターミナルになります。

![WSLに接続したVS CodeのTERMINALタブ](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/wsl_terminal.png)
<br>

以降、コマンドの記載がある際は、こちらにコマンドを入力してください。

### smabo-brainのクローン

以下コマンドでsmabo-brainリポジトリをクローンします。

```bash
# ホームディレクトリへ移動
cd ~
```

```bash
# smabo-brainリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-brain
```

### パッケージのインストール

各種プログラムの実行に必要なパッケージをインストールします。

```bash
cd ~/smabo-brain
```

```bash
pip3 install -r requirements.txt
```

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

エラーが発生せずに、起動が完了すればOKです。

# 次回

次回は「【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)」について解説します。

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- **【第1回】🧠 smabo-brain：スマホロボットの頭脳を作る（この記事）**
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第4回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第5回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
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

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo-brain-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（🧠 smabo-brain を強調）" width="400">
