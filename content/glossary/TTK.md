---
title: TTK（撃破目安手数）
verified_step: 244
updated: 2026-12-19
publish: true
aliases:
  - TTK
  - Time To Kill
  - 撃破目安手数
  - HP / TTK
tags:
  - glossary
  - balance
  - stage-edit
---

# TTK（Time To Kill / 撃破目安手数）

[用語集に戻る](README.md) / ホーム

ステージ内の敵を倒し切るまでに **およそ何手（何ターン）かかるかの目安** を表す指標。

## エディタでの確認方法

- `STAGE EDIT` 下部の **`HP / TTK`** ボタンで左下に「ステージ HP / 撃破目安」カードを表示できる。
- `ENEMY EDIT` では 3D プレビュー左下に敵単体の見積もりカードが常時表示される。
- 基準パーティーの攻撃力（既定 `30,000`）・標準友情威力（既定 `200,000`）をもとに、等倍ヒット数・友情コンボ削り割合・推定 TTK（手数）を自動計算する。

## 見るときの注意点

- 初期配置の敵 HP を単純合計した静的な一次基準のため、以下のステージでは実戦の手数とズレる：
  - [KO CLEAR](KO_CLEAR.md)（ボスだけ倒せば突破できる面）
  - 蘇生や増援（`OUT AT START: OFF`）がある面
  - [HP LINK](HP_LINK.md)（HP 共有）を使う面
- 最終的な手応えは必ず `試遊` で確認する。

## 関連資料

- [ステージ・クエスト制作ガイド（HP / TTK の見方）](../stage-edit-guide.md#10-hp--ttk撃破目安手数の見方)
