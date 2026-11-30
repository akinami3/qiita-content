---
title: '【smabo 製作ガイド 第0回】smabo とは'
tags:
  - ロボット
  - ESP32
  - ROS2
  - Python
  - 3Dプリンタ
private: false
updated_at: '2026-12-01T06:10:56+09:00'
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

## 工具不要で組み立て

各パーツをブロックのように組み立て可能

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/smabo_assemble.gif)

## スマホが顔、センサーに

あなたのスマホがsmaboに早変わり

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/eye_control_img_proc.gif)

## 機能拡張

移動ロボットやロボットアーム、様々な機能を追加可能

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/feature_extensions.gif)

## 高度な制御

ナビゲーションやモーションプランなどの高度な制御も（ROS対応）

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/ros_nav_plan.gif)

## ロードマップ

この連載は、以下のロードマップの順番に、smabo の作り方を解説します。
上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/roadmap-all.png" alt="smabo 製作ガイドのロードマップ図" width="400">

# 次回

次回は「[【第1回】🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」について解説します。

# 目次

- **【第0回】smabo とは（この記事）**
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
- 【第17回】[📐 動作計画](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)
