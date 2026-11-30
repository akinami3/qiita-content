---
title: 【Pybulletサンプル解説】物体間の制約の生成と更新【constraint.py】
tags:
  - Python
  - Robot
  - ロボット
  - Robotics
  - PyBullet
private: false
updated_at: '2024-06-25T23:15:20+09:00'
id: feeaecf80fb117f91f96
organization_url_name: null
slide: false
ignorePublish: false
posting_campaign_uuid: 16baee61b1d8bd4aac5a
agreed_posting_campaign_term: true
---
お疲れ様です。秋並です。

Pybullet公式gitリポジトリのサンプルコードを解説するシリーズです（一覧は[こちら](https://qiita.com/akinami/items/7b433b60aeb5115ba4d7)）。

<br>

今回は、constraint.pyを解説します。（コードのリンクは[こちら](https://github.com/bulletphysics/bullet3/blob/master/examples/pybullet/examples/constraint.py)）

本コードを実行すると、箱状のオブジェクトが時間とともに制約が変更されていくことで、位置や角度が変化していく様子を確認できます。

![constraint.gif](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/2030125/4cd008d1-1302-a046-8821-42a46877222b.gif)


# 使用している機能
本コードは、以下の機能を使用して「制約の作成、更新」を実現できます
- 制約の作成
- 制約の更新

## 制約の作成
`createConstraint`関数を使用することで、指定したボディ（オブジェクト）間に制約を設けることができます。

```python
constraintId = pybullet.createConstraint(
    parentBodyId, 
    parentLinkIdx, 
    childBodyId, 
    childLinkIdx, 
    jointType, 
    jointAxis, 
    parentFramePosition, 
    childFramePosition)
```
- `parentBodyId`：制約する親ボディのID
- `parentLinkIdx`：親ボディのリンクのインデックス（ベースリンクの場合、`-1`を指定）
- `childBodyId`：制約する子ボディのID（ワールドに対して制約する場合、`-1`を指定）
- `childLinkIdx`：子ボディのリンクのインデックス（ベースリンクの場合、`-1`を指定）
- `jointType`：ジョイントの種類
- `jointAxis`：ジョイントの軸（[x, y, z]、`jointType`が固定軸の場合、[0, 0, 0]でもよい）
- `parentFramePosition`：親フレームの位置（[x, y, z]）
- `childFramePosition`：子フレームの位置（[x, y, z]）

<br>

サンプルコートでは、以下のように「箱状のオブジェクト」をワールド座標の[0, 0, 1]の位置に対して固定ジョイントで制約をかけています。

```python
cid = p.createConstraint(
    cubeId, 
    -1, 
    -1, 
    -1, 
    p.JOINT_FIXED, 
    [0, 0, 0], 
    [0, 0, 0], 
    [0, 0, 1])
```

## 制約の更新
`changeConstraint`関数を使用することで、すでに作成された制約を更新することができます。

```python
pybullet.changeConstraint(
    constraintId,
    pivot,
    jointChildFrameOrientation,
    maxFroce
)
```
- `constraintId`：制約のID
- `pivot`：（更新後の）子ボディのピボット位置（[x, y, z]）
- `jointChildFrameOrientaion`：（更新後の）子ボディのフレーム（[qx, qy, qz, qw]）

サンプルコードでは、箱状のオブジェクトの「位置（[a, 0, 1]）」と「向き（オイラー角[a, 0, 1]をクォータニオンに変換したもの）」が時間とともに変化していきます。
    
# コメントをつけたサンプルコード
サンプルコードにコメントをつけたものが以下になります（もともとあった不要と思われるコメント等については削除しています）

```python
import pybullet as p
import time
import math
import pybullet_data

# GUIモードでpybulletを接続
p.connect(p.GUI)

# Pybulletに関するデータのパスを取得
p.setAdditionalSearchPath(pybullet_data.getDataPath())

# 床を生成
p.loadURDF("plane.urdf")

# 箱状のオブジェクトを生成
cubeId = p.loadURDF("cube_small.urdf", 0, 0, 1)

# 重力を設定
p.setGravity(0, 0, -10)

# リアルタイムシミュレーションを有効化
p.setRealTimeSimulation(1)

# キューブを[0, 0, 1]の位置に固定
cid = p.createConstraint(cubeId, -1, -1, -1, p.JOINT_FIXED, [0, 0, 0], [0, 0, 0], [0, 0, 1])

print(cid)
print(p.getConstraintUniqueId(0))

# 立方体の回転角度を-πに設定
a = -math.pi

while 1:
  # 回転角度を+0.01する
  a = a + 0.01
  
  if (a > math.pi):
    a = -math.pi
  
  time.sleep(.01)
  
  p.setGravity(0, 0, -10)
  
  # 箱の位置を「角度a」に応じて更新
  pivot = [a, 0, 1]

  # オイラー角からクォータニオンを計算
  orn = p.getQuaternionFromEuler([a, 0, 0])

  # 立方体の新しい位置と回転を設定
  p.changeConstraint(cid, pivot, jointChildFrameOrientation=orn, maxForce=50)

# 制約を解除（↑が無限ループなので、実際はたどり着かない）
p.removeConstraint(cid)
```
