---
title: '【smabo 製作ガイド 1/18】smabo とは'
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
この記事は「smabo 製作ガイド」（全 18 回）の第 1 回です。目次はこの記事の最後にあります。
:::

この連載は、手のひらサイズのスマホロボット「smabo」の作り方について解説しています。

smaboには、以下のような特徴があります。
- 🧩 各パーツをブロックのように、完全工具不要でつけ外し可能
- 📱 お手持ちのスマホをロボットのセンサとして使用可能

工具不要で組み立て可能なので、初学者の方にもピッタリなロボットです！✨

smabo（スマボ）は、手のひらサイズのスマホロボット（スマートフォンロボット）です。手持ちのスマホが顔とセンサーになり、工具なしでブロックのように組み立てられます。3Dプリント・組み立て・配線・制御の製作ガイドを公開しています。

![手のひらサイズのスマホロボット smabo（スマボ）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/hero_jp.webp)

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

## この連載の進め方

この連載は、以下のロードマップの順番に、smabo の作り方を解説します。
上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/roadmap-all.png" alt="smabo 製作ガイドのロードマップ図" width="400">

最初は「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」から始めます。

## リポジトリ

smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot) で公開しています。

| リポジトリ | 内容 |
|---|---|
| [smabo-brain](https://github.com/smabo-smartphone-robot/smabo-brain) | 中継・処理サーバ |
| [smabo-web](https://github.com/smabo-smartphone-robot/smabo-web) | 操作・可視化 web アプリ |
| [smabo-app](https://github.com/smabo-smartphone-robot/smabo-app) | スマホアプリ（顔・センサー・音声） |
| [smabo-esp32](https://github.com/smabo-smartphone-robot/smabo-esp32) | ESP32 ファームウェア |
| [smabo-hardware](https://github.com/smabo-smartphone-robot/smabo-hardware) | 3Dモデルと組み立て手順 |
| [smabo-brain-ros](https://github.com/smabo-smartphone-robot/smabo-brain-ros) | ROS 2 版（ナビゲーション・動作計画） |
| [smabo-sim](https://github.com/smabo-smartphone-robot/smabo-sim) | シミュレータ |
| [smabo-protocol](https://github.com/smabo-smartphone-robot/smabo-protocol) | プロトコル定義（各リポジトリの写しを生成） |
| [smabo-smartphone-robot.github.io](https://github.com/smabo-smartphone-robot/smabo-smartphone-robot.github.io) | 公式サイト（製作ガイド・設計書） |

## 連載の目次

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
