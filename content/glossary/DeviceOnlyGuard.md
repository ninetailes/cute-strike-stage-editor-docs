---
title: DeviceOnlyGuard（装置の弾だけ通る守り）
verified_step: 244
updated: 2026-12-19
publish: true
aliases:
  - DeviceOnlyGuard
  - 装置専用ガード
  - 装置の弾だけ通る
tags:
  - glossary
  - enemy
  - ability
---

# DeviceOnlyGuard（装置の弾だけ通る守り）

[用語集に戻る](README.md) / ホーム

敵アビリティのひとつ。直殴りや友情コンボのダメージを `1` に抑え、**装置・床・壁から出る弾やビーム**（キャノンユニット、回転式レーザーベース、チェイスビーム、キャノンベース、レーザージェネレーターなど。分身を除く）だけが通る守り。

## 設計時の注意点

- 直殴りで倒して射線を開かせたい「盾役」の敵に `DeviceOnlyGuard` を重ねると、直殴りが通らなくなるため注意が必要。
- レーザーやキャノンだけで処理させたい雑魚・ボスに付けるのが基本。

## 関連資料

- [敵の能力・弱点・反撃（条件を満たすまで通らない守り）](../specs/enemy-abilities.md#条件を満たすまで通らない守り)
- [装置](../specs/devices.md)
- [ステージ・クエスト制作ガイド（落とし穴）](../stage-edit-guide.md#12-3-蘇生ガード攻撃ターンでやりがちな落とし穴)
