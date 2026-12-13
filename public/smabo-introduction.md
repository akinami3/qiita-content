---
title: 'スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット【smabo 製作ガイド 第0回】'
tags:
  - ロボット
  - 3Dプリンタ
  - 電子工作
  - ESP32
  - 個人開発
private: false
updated_at: '2026-12-12T19:41:23+09:00'
id: b44221262da27618e3b2
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: null
agreed_posting_campaign_term: false
---
# smaboとは

smabo（スマボ）は、手のひらサイズのスマホロボットです。

::: note info
smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot) で公開しています。
:::

![手のひらサイズのスマホロボット smabo（スマボ）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hero_jp.webp)
<br>

smaboには、以下の特徴があります。

## あなたのスマホがロボットに

スマホをsmaboのパーツとして使用<br>（smaboの顔、スマホセンサの活用、画像処理・音声処理）

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

## 工具不要で組み立て

各パーツをブロックのように組み立て可能<br>（センサやアクチュエータも工具無しで固定可能）

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_assemble.gif)

## 変形

様々な形態に変形可能<br>（移動ロボット、ロボットアームなど）

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/feature_extensions.gif)

## 機能拡張

外部PC/SBCと連携して、更なる機能の拡張も<br>（ROS連携、ナビゲーション、動作計画など）

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/ros_nav_plan_16x9.gif)

## ロードマップ

この連載は、以下のロードマップの順番に、smabo の作り方を解説します。
上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/roadmap-all_v4.png" alt="smabo 製作ガイドのロードマップ図" width="400">

# 次回

次回は「【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)」について解説します。

# 目次

- **【第0回】smabo とは：スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット（この記事）**
- 【第1回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://qiita.com/akinami/items/1854c73e65807b740343)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】😊 smaboの顔：[スマホロボットの顔を制御する](https://qiita.com/akinami/items/1b7312fa3683c67cc3af)
- 【第4回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第5回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://qiita.com/akinami/items/8571bc36d3df62abb17b)
- 【第6回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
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
