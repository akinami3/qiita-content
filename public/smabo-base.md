---
title: 'スマホロボットの土台を3Dプリントする【smabo 製作ガイド 第8回】'
tags:
  - 3Dプリンタ
  - Fusion360
  - 3DCAD
  - ロボット
  - 電子工作
private: false
updated_at: ''
id: null
organization_url_name: null
slide: false
ignorePublish: true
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
本ページは「[smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)」のガイドを実施している前提で話を進めます。
:::

本ページでは「ベースパーツの作成」手順について解説します。

具体的には、以下の内容を実施します。

- 自分のスマホのサイズに合わせた3Dモデルの修正
![Fusionでスマホ長手方向の内側面をExtrudeしてサイズを合わせる](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_inner_extrude.jpg)

- ベースパーツの3Dプリンタによる印刷
![3Dプリンタで印刷したsmaboのベースパーツ](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_base.jpg)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | お手持ちのスマートフォン |

## smabo-hardwareリポジトリのダウンロード

最初に、
- smaboで使用する「3Dパーツのstl, stepファイル」

が管理された、以下のsmabo-hardwareリポジトリをPCにダウンロードします。

https://github.com/smabo-smartphone-robot/smabo-hardware

> smabo-hardwareリポジトリは、全てのパーツが格納されており、今後も使用するので、管理しやすい場所にDLしてください。

## スマホ固定用パーツの修正

smaboでは、スマートフォンを固定することができますが、スマホのサイズは人それぞれ異なるため、ここでは

- スマホ固定用パーツのサイズの修正手順

について解説します。

### スマホのサイズ計測

最初に、お手持ちのスマホの
- 長手方向
- 短手方向
- 厚み（カメラが出っ張っている場合は、一番分厚い箇所）

を「mm単位」で計測してください（カバーをつけている場合は、カバー込みのサイズ）。

:::note info
**ノギス**

計測の際は、「公式サイトのカタログスペックを確認する」「定規で測る」などの方法がありますが、
- ノギスを使用する

という方法もおすすめです。

ノギスは、定規よりも高精度にサイズを計測できる道具です。
ロボットの作成ではよく使用するので、興味がある方は購入を検討ください。
:::

### パーツの寸法修正

次に、各パーツをお手持ちのスマホに合わせて寸法を修正する手順を説明します。

:::note info
**CADソフト**

使用するCADソフトはなんでも良いですが、ここではfusion360を使用する場合の手順を補足欄に記載します。
:::

#### 左右固定用パーツ

「smabo-hardware/step/smart_phone/smartphone_long_width_75_height_11.step」をインポートし、「パーツの先端〜内側面」までの長さが
- 「スマホの長手方向/2」+ 1mm

になるように調整します。

:::note info
**fusion360の場合の具体的な手順**

左側タブの「Upload」をクリックします。
![Fusionの左側タブの「Upload」ボタン](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_fusion_upload.jpg)
<br>

「Select Files」をクリックします。
![Fusionのアップロード画面の「Select Files」](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_fusion_select_files.jpg)
<br>

「smartphone_long_width_75_height_11.step」を選択します。
![smartphone_long_width_75_height_11.stepを選択する画面](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_fusion_select_long_step.jpg)
<br>

インポートが完了したら、smartphone_long_width_75_height_11を開きます。

外側面を選択した状態で「Extrude」をクリックします。
![Fusionでスマホ長手方向の外側面を選択してExtrude](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_outer_extrude.jpg)
<br>

長さを「スマホの長手方向/2」 + 3 + 1 に設定します。
![外側面のExtrude長さを「スマホの長手方向/2 + 3 + 1」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_outer_length.jpg)
<br>

同様に内側面を選択した状態で「Extrude」をクリックします。
![Fusionでスマホ長手方向の内側面をExtrudeしてサイズを合わせる](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_inner_extrude.jpg)
<br>

長さを「スマホの長手方向/2」 +  1 に設定します。
![内側面のExtrude長さを「スマホの長手方向/2 + 1」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_inner_length.jpg)
:::

また、「固定部の上側面〜下側面」までの長さは
- 「スマホの厚み」+ 1mm

になるように調整します。

:::note info
**fusion360の場合の具体的な手順**

上面を選択し、「Extrude」をクリックします。
![Fusionで上面を選択してExtrude](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_top_extrude.jpg)
<br>

長さを「スマホの厚さ」+ 1 + 3 に設定します。
![上面のExtrude長さを「スマホの厚さ + 1 + 3」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_top_length.jpg)
<br>

下面を選択し、「Extrude」をクリックします。
![Fusionで下面を選択してExtrude](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_bottom_extrude.jpg)
<br>

長さを「スマホの厚さ」+ 1 に設定します。
![下面のExtrude長さを「スマホの厚さ + 1」に設定](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_long_bottom_length.jpg)
:::

#### 上下固定用パーツ

「smabo-hardware/step/smart_phone/smartphone_short_width_37_height_11.step」をインポートし、「パーツの先端〜内側面」までの長さが
- 「スマホの短手方向/2」+ 1mm

になるように調整します。

:::note info
**fusion360の場合の具体的な手順**

「左右固定用パーツ」の時と同様の手順で、「スマホの短手方向」を基準にサイズを調整します。
:::

また、「固定部の上側面〜下側面」までの長さは
- 「スマホの厚み」+ 1mm

になるように調整します。

:::note info
**fusion360の場合の具体的な手順**

「左右固定用パーツ」の時と同様の手順でサイズを調整します。
:::

### パーツのエクスポート

パーツのサイズ調整が完了したら、stlファイルとしてエクスポートします。

:::note info
**fusion360の場合の具体的な手順**

左上から「File」->「Export」を選択します。
![Fusionの「File」→「Export」メニュー](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_fusion_export_menu.jpg)
<br>

それぞれ、以下のように設定し「Export」を選択し、ファイルをエクスポートします。
- Name：任意の名称
- Type：stl
- Location：任意の場所

![FusionのExport設定（Typeをstlに指定）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_fusion_export_settings.jpg)
:::

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::note info
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

### 共通

- smabo-hardware/stl/base/base.stl
    ![3Dプリンタで印刷したsmaboのベースパーツ](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_base.jpg)

- smabo-hardware/stl/base/cover_back_bread_board.stl
    ![3Dプリントしたcover_back_bread_board（背面カバー）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_cover_back_bread_board.jpg)

- smabo-hardware/stl/smart_phone/cover_smartphone_base.stl
    ![3Dプリントしたcover_smartphone_base](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_cover_smartphone_base.jpg)

- smabo-hardware/stl/smart_phone/smartphone_long_width_75_height_11.stl（元サイズからお持ちのスマホ用に調整したもの） × 2
  - 左右で同じパーツを使用するため2つ印刷します
    ![3Dプリントしたsmartphone_long（スマホ固定パーツ・長辺用）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_smartphone_long.jpg)

- smabo-hardware/stl/smart_phone/smartphone_short_width_37_height_11.stl（元サイズからお持ちのスマホ用に調整したもの）× 2
  - 上下で同じパーツを使用するため2つ印刷します
    ![3Dプリントしたsmartphone_short（スマホ固定パーツ・短辺用）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_print_smartphone_short.jpg)

### smabo-brainをSBCにセットアップした場合

#### SBC=ラズパイ（4 or 5）の場合

- smabo-hardware/stl/raspi/raspi_stand.stl
    ![3Dプリントしたラズパイ用スタンド（raspi_stand）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/raspi_print_stand.jpg)

- smabo-hardware/stl/raspi/raspi_stopper1.stl
    ![3Dプリントしたラズパイ固定用パーツ（raspi_stopper1）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/raspi_print_stopper1.jpg)

- smabo-hardware/stl/raspi/raspi_stopper2.stl
    ![3Dプリントしたラズパイ固定用パーツ（raspi_stopper2）](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/raspi_print_stopper2.jpg)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

### 共通

![ベースパーツ 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_base_v2.gif)

:::note info
**組み立ての際のポイント**

上下のパーツに関しては、頻繁に取り外しをする想定ならば
- 下のパーツだけ取り付けて、スマホはスライドしてつけ外しする

ような形にしてもOKです。
（この場合、もちろん上下逆さまにひっくり返すとスマホが落ちるので注意してください）。
:::

### smabo-brainをSBCにセットアップした場合

#### SBC=ラズパイ（4 or 5）の場合

![ラズパイ 組み立て手順](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_smabo_raspi_v2.gif)

:::note info
**組み立ての際のポイント**

下図のように、ラズパイを各パーツでraspi_standに固定してください。
![ラズパイをraspi_standに固定した状態](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/assemble_raspi_stand.jpg)
:::

### スマホの取り付け

スマホがちゃんと取り付けられるか確認しましょう。

## 配線

今回、配線はありません。

## 完成形

今回作成したロボットの完成形は下図のようになります。
![ベースパーツを組み立てたsmaboの完成形](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base_complete.jpg)

## 動作手順

今回、動作手順はありません。

# 次回

次回は「【第9回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)」について解説します。

![](https://raw.githubusercontent.com/akinami3/qiita-content/main/images/asm_base_bread_board_v2.gif)

# 目次

- 【第0回】smabo とは：[スマホロボット「smabo」を作った ― 工具なしで組み立てられる手のひらサイズのロボット](https://qiita.com/akinami/items/b44221262da27618e3b2)
- 【第1回】🧠 smabo-brain：[スマホロボットの頭脳を作る](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)
- 【第2回】🖥️ smabo-web：[スマホロボットをブラウザから操作・可視化する](https://qiita.com/akinami/items/a3b9c826f9ed6b93a205)
- 【第3回】📱 smabo-app：[スマホロボットの顔とセンサーをスマホアプリで作る（Flutter）](https://smabo-smartphone-robot.github.io/guides/smabo-app/)
- 【第4回】😊 smaboの顔：[スマホロボットの顔を制御する](https://smabo-smartphone-robot.github.io/guides/smabo_face/)
- 【第5回】📲 スマホセンサ：[スマホロボットのセンサ情報を可視化する](https://qiita.com/akinami/items/3333dd5b62a94e1ae08f)
- 【第6回】🎤 音声処理：[スマホロボットに音声認識と発話をさせる](https://smabo-smartphone-robot.github.io/guides/audioproc/)
- 【第7回】👁️ 画像処理：[スマホロボットにスマホのカメラで物体を認識させる](https://qiita.com/akinami/items/e29e584ded120b2b9934)
- **【第8回】🧩 ベースパーツの作成：スマホロボットの土台を3Dプリントする（この記事）**
- 【第9回】🔌 smabo-esp32：[スマホロボットをESP32で制御する](https://qiita.com/akinami/items/8009a5fc8e4c87c0923c)
- 【第10回】🤏 ハンド：[スマホロボットのハンドをサーボモータで動かす（SG90）](https://qiita.com/akinami/items/3b30f1a2910a72b1841e)
- 【第11回】🔄 首振り：[スマホロボットにサーボモータで首振りさせる（MG996R）](https://qiita.com/akinami/items/4ead7552bfb257bbf110)
- 【第12回】🚗 移動ロボット：[スマホロボットに移動ロボットの機能を追加する（ttモータ）](https://qiita.com/akinami/items/9d3b250e8335293094e1)
- 【第13回】🦾 ロボットアーム：[スマホロボットにロボットアームの機能を追加する（SG90）](https://smabo-smartphone-robot.github.io/guides/arm/)
- 【第14回】⚙️ エンコーダ付：[スマホロボットの自己位置をオドメトリで推定する（DG01D-E）](https://smabo-smartphone-robot.github.io/guides/encmobile/)
- 【第15回】🤖 brain-ros：[スマホロボットをROS 2と連携する](https://smabo-smartphone-robot.github.io/guides/brainros/)
- 【第16回】🗺️ ナビゲーション：[スマホロボットでSLAMとナビゲーションをする（LD19, Nav2）](https://qiita.com/akinami/items/e3217110fd9b39f00512)
- 【第17回】📐 動作計画：[スマホロボットでロボットアームの動作計画をする（MoveIt2）](https://qiita.com/akinami/items/39ab27aa6cb5ad450dc8)

<img src="https://raw.githubusercontent.com/akinami3/qiita-content/main/images/base-rmap-0.png" alt="smabo 製作ガイドのロードマップ図（🧩 ベースパーツの作成 を強調）" width="400">
