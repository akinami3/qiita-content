---
title: 【smabo 製作ガイド 1/18】smabo とは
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
:::note info
この記事は「smabo 製作ガイド」（全 18 回）の第 1 回です。目次はこの記事の最後にあります。
:::

# smaboとは

smabo（スマボ）は、手のひらサイズのスマホロボットです。

::: note info
smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot) で公開しています。
:::

![手のひらサイズのスマホロボット smabo（スマボ）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hero_jp.webp)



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

最初は「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」から始めましょう！


1. [smabo とは](https://smabo-smartphone-robot.github.io/)
2. [🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
3. [🖥️ smabo-web](https://smabo-smartphone-robot.github.io/guides/smabo-web/)
4. [📱 smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
5. [😊 smaboの顔](https://smabo-smartphone-robot.github.io/guides/smabo_face/)
6. [📲 スマホのセンサー](https://smabo-smartphone-robot.github.io/guides/smabo_sensors/)
7. [🎤 音声処理](https://smabo-smartphone-robot.github.io/guides/audioproc/)
8. [👁️ 画像処理](https://smabo-smartphone-robot.github.io/guides/imgproc/)
9. [🧩 ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)
10. [🔌 smabo-esp32](https://smabo-smartphone-robot.github.io/guides/smabo-esp32/)
11. [🤏 ハンド](https://smabo-smartphone-robot.github.io/guides/hand/)
12. [🔄 首振り](https://smabo-smartphone-robot.github.io/guides/neck/)
13. [🚗 移動ロボット](https://smabo-smartphone-robot.github.io/guides/mobile/)
14. [🦾 ロボットアーム](https://smabo-smartphone-robot.github.io/guides/arm/)
15. [⚙️ エンコーダ付移動ロボット](https://smabo-smartphone-robot.github.io/guides/encmobile/)
16. [🤖 brain-ros（セットアップ・概要）](https://smabo-smartphone-robot.github.io/guides/brainros/)
17. [🗺️ ナビゲーション](https://smabo-smartphone-robot.github.io/guides/nav/)
18. [📐 動作計画](https://smabo-smartphone-robot.github.io/guides/plan/)

---

次の回: [🧠 smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
