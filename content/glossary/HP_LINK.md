---
title: HP LINK（HP 共有）
verified_step: 244
updated: 2026-12-19
publish: true
aliases:
  - HP LINK
  - HPリンク
  - HP共有
tags:
  - glossary
  - stage
  - rules
---

# HP LINK（HP 共有）

[用語集に戻る](README.md) / ホーム

ステージルール（`F6 その他` → `ルール`）のひとつ。**同じ印（`MARK A〜D`）が付いた 2 体以上の敵どうしが HP を合計して共有し、HP が 0 になると同時に倒れる**。

## 設計時の注意点

- 同じ HP を共有しているため、[TTK](TTK.md) 見積もり（初期配置の単純合算）では実戦より過大に出ることがある。
- 1 ショットで触れた敵どうしにダメージを等分する敵アビリティ `DamageLink`（ダメージリンク）とは別の仕組み。

## 関連資料

- [ステージの仕掛け（ステージの決まり）](../specs/stage.md#ステージの決まり)
- [TTK（撃破目安手数）](TTK.md)
