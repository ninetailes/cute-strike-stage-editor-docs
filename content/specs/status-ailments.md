---
title: 状態異常・バフとアイコン対応表
verified_step: 244
updated: 2026-12-19
publish: true
tags:
  - spec
  - status-ailments
  - icons
---

# 状態異常・バフとアイコン対応表

目次に戻る / ホーム / [アイコンの一覧](ui-icons.md)

2026-12-18（STEP244）時点。味方の駒にかかる状態異常は **14 種類**。バトル中は駒の左下および左下パーティカード上にアイコン（バッジ）として表示される（STEP240）。

## 状態異常の一覧（14 種・全アイコン対応表）

| アイコン | 画面の名前 | 日本語 | 何が起きるか | 範囲（最初の値） |
|---|---|---|---|---|
| ![毒](images/ui/icons/state/poison.png) | POISON | 毒 | ショットが終わるたびに、チームの HP が減る | 1〜99999（3000） |
| ![攻撃ダウン](images/ui/icons/state/atk-down.png) | ATK DOWN | 攻撃ダウン | 与えるダメージが下がる | 10〜90 %（50） |
| ![防御ダウン](images/ui/icons/state/def-down.png) | DEF DOWN | 防御ダウン | 受けるダメージが増える | 110〜900 %（200） |
| ![速度ダウン](images/ui/icons/state/speed-down.png) | SPEED DOWN | 速度ダウン | 撃ち出す速さが下がる | 10〜90 %（50） |
| ![友情コンボロック](images/ui/icons/state/combo-seal.png) | COMBO SEAL | 友情コンボロック | 友情コンボが出ない | — |
| ![アビリティロック](images/ui/icons/state/ability-seal.png) | ABILITY SEAL | アビリティロック | アビリティが働かない | — |
| ![ひよこ](images/ui/icons/state/chick.png) | CHICK | ひよこ | 攻撃・友情コンボ・速さが 1/3 になり、SS が使えない | — |
| ![スタン](images/ui/icons/state/stun.png) | STUN | スタン | 番が飛ぶ | — |
| ![眠り](images/ui/icons/state/sleep.png) | SLEEP | 眠り | 番が飛ぶ。攻撃を受けるか味方が触れると起きる | — |
| ![混乱](images/ui/icons/state/confuse.png) | CONFUSE | 混乱 | 味方に触れるたびに、チームの HP が減る | 最初 5000 |
| ![雪だるま1](images/ui/icons/state/snowman-1.png) ![雪だるま2](images/ui/icons/state/snowman-2.png) ![雪だるま3](images/ui/icons/state/snowman-3.png) | SNOWMAN | 雪だるま | 段階ごとに遅くなり、3段階目で番が飛ぶ（1→2→3段階） | — |
| ![狂化](images/ui/icons/state/berserk.png) | BERSERK | 狂化 | 攻撃が上がるが、回復できない（味方に触れるとうつる） | 110〜900 %（150） |
| ![方向指定](images/ui/icons/state/direction.png) | DIRECTION | 方向指定 | 撃つ向きで、与えるダメージが変わる | 下の説明 |
| ![ロックオン地雷](images/ui/icons/state/lockon-mine.png) | LOCK-ON MINE | ロックオン地雷 | 決めた数のショットのあとで爆発する | 1〜99999（10000） |

## 関連するバフ・強化・特殊状態のアイコン対応表

バトル中に駒やカードへ表示される主な強化・所持・制限アイコンの見え方です。

| アイコン | 意味 | 説明 |
|---|---|---|
| ![攻撃アップ](images/ui/icons/state/atk-up.png) / ![防御アップ](images/ui/icons/state/def-up.png) | 攻撃アップ / 防御アップ | 駒またはチーム全体の攻撃・防御が上昇中 |
| ![追い風](images/ui/icons/state/tailwind.png) | 追い風（速度アップ） | 撃ち出す速さが上昇中 |
| ![ニワトリ](images/ui/icons/state/chicken.png) | ニワトリ | Super AntiMagicCircle の駒が魔法陣を踏んだ状態（攻撃・友情 1.5 倍、SS 不可） |
| ![SSロック](images/ui/icons/state/lock.png) | SS 使用不可 | ひよこ・ニワトリ等で SS が撃てない印 |
| ![クリティカル](images/ui/icons/state/critical.png) | クリティカル | クローバー取得中（次の直殴りがクリティカル） |
| ![剣](images/ui/icons/state/sword.png) / ![盾](images/ui/icons/state/shield.png) | 剣 / 盾 | アイテム生成パネル・盾の効果中 |
| ![パワーリング青](images/ui/icons/state/ring-0.png) ![パワーリング黄](images/ui/icons/state/ring-1.png) ![パワーリング赤](images/ui/icons/state/ring-2.png) | パワーリング（青 / 黄 / 赤） | 味方に触れるたびに色が変化（クエスト全体強化） |
| ![エナジー](images/ui/icons/state/energy.png) / ![フォトン](images/ui/icons/state/photon.png) / ![バルーン](images/ui/icons/state/balloon.png) | 所持アイテム | エナジーコンテナ（ターン非持ち越し）・フォトン・ヒーリングバルーン所持中 |
| ![バトン](images/ui/icons/state/baton.png) / ![ストックボム](images/ui/icons/state/bomb-stock.png) | バトン / ストックボム | パワーバトン所持中／ストックボム所持中 |

## 共通の決まり

| 決まり | 中身 |
|---|---|
| 1ターンの数え方 | どの駒のショットでも、終わるたびに全員の残りが 1 減る。番が飛んだときも減る。敵の番に付いた分は、次のショットの終わりから数える |
| 重ねがけ | 同じ状態は、後から受けたほうで上書きする。違う状態は同時に持てる |
| 付く条件 | 攻撃が当たれば、ダメージが 0 でも付く |
| 次のステージ | 残りがあれば持ち越す。ロックオン地雷だけは持ち越さない |
| クエストのやり直し | 全部消える |

チームは4体なので、残りが3ターン以下だと、その駒の番が来る前に切れることがある。

## それぞれの動き

### POISON（毒）

毒の駒1体ごとに、決めた数だけ減る。属性や防御は関係しない。チームの HP が 0 になれば負け。そのショットで敵を全部倒していれば、クリアが先。

### ATK DOWN・DEF DOWN（攻撃ダウン・防御ダウン）

直殴り、SS、その駒の友情コンボのすべてに掛かる。同じ駒の攻撃アップ・防御アップは上書きする。

### SPEED DOWN（速度ダウン）

撃ち出す速さにだけ掛かる。狙いの線も同じ速さで出る。

### COMBO SEAL（友情コンボロック）

触れられても、爆発の連鎖でも出ない。

### ABILITY SEAL（アビリティロック）

アンチ（SUPER も）、特攻、FriendCombo x2、Cleanse などが働かない。SS は使える。反射・貫通も変わらない。

### CHICK（ひよこ）

敵の攻撃で付くひよこには、残りターンがある。魔法陣のひよこは、時間では戻らない。魔法陣に触れると、どちらも元の姿に戻る。AntiMagicCircle の駒には付かない。

### STUN・SLEEP（スタン・眠り）

- 番が来ると、撃たずに飛ばされる。そのあと敵の番になる。
- 一度飛ばされた駒は、次に自分が撃つまで、もう一度スタンや眠りにならない。
- 眠りは、敵の攻撃を受けるか、動いている味方が触れると起きる。起こした接触では、友情コンボは出ない。

### CONFUSE（混乱）

混乱の駒が動いて味方に触れるたびに、チームの HP が減る。その接触では、味方の友情コンボが出ない。

### SNOWMAN（雪だるま）

攻撃が当たるたびに、1段階進む。撃ち出す速さは、1段階目で 70 %、2段階目で 40 %。3段階目は番が飛び、友情コンボも出ない。そのあと2段階目に戻る。動いている味方が触れると、1段階戻る。ターンでは治らない。

### BERSERK（狂化）

狂化の駒が起こす回復（回復の壁・床、回復の友情コンボなど）では、HP が増えない。動いて味方に触れると、その味方にもうつる。

### DIRECTION（方向指定）

FROM から TO までの向きに撃つと IN %、ほかの向きなら OUT % のダメージになる。0° は画面の上で、時計回りに数える。最初は 315°〜45°、IN 200 %、OUT 50 %。

### LOCK-ON MINE（ロックオン地雷）

- 残りが 0 になるショットの終わりに爆発し、チームの HP が減る。
- AntiMine の駒が触れるか、AntiMine の駒に触れると、回収できる。
- 敵を全部倒したショットでは爆発しない。Cleanse では治らない。

## 治し方

- アビリティ **Cleanse** の駒が動いて味方に触れると、触れられた味方の状態異常が治る。自分は治らない。友情コンボより先に治る。
- 治らない物: ロックオン地雷、魔法陣のひよこ・ニワトリ、上がった攻撃・防御、チーム全体の状態。
- SS の効果でも治せる物がある（SS）。

## 付ける敵の攻撃

ENEMY ATTACK EDIT の STATUS で、攻撃1つに状態を1つ付ける。範囲と続くターンも決める（使い方）。

| 攻撃 | 状態が付く駒 |
|---|---|
| ALL ATTACK・ELEMENT WAVE・CRESCENDO ATTACK | 全員 |
| RANGE ATTACK・LASER・8-WAY LASER・SCATTER BEAMS・TRIBE PULSE | 当たった駒 |
| SCATTER SHOT・HOMING | 弾が当たった駒 |
| WIND | 範囲の中の駒（AntiWind の駒には付かない） |
| FLAME PILLAR・ERUPTION | 爆発の円の中の駒 |

状態が付く攻撃は、ダメージを 0 にできる。状態だけを付ける攻撃になる。

## 画面での見え方

- 駒の左下にアイコンを 1 つ表示する（状態が 2 つ以上あれば 2 秒ごとに切り替わる）。
- 左下のパーティカード上にも、睡眠・麻痺・封印・ロックオン地雷残りターン等の主要状態異常バッジが表示される（STEP240）。
- ギミック接触時の攻撃力アップ等のバフ通知は、画面右上のスタック＆スクロール表示へ統一されている（STEP242）。
- 残りターンと値は、状態ウィンドウ で見る。`2T` は残り 2 ターン、`∞` は最後まで続く。

下の画像は STEP125 のもので、いまの画面とは色が違う。

![盤面の全体](images/status-ailments/screen-board.jpg)

| ある時 | 約2秒後 |
|---|---|
| ![駒の左下のアイコン](images/status-ailments/closeup-board.jpg) | ![切り替わったアイコン](images/status-ailments/closeup-board2.jpg) |

![状態ウィンドウ](images/status-ailments/screen-status.jpg)

| 攻撃の編集 | 状態を選ぶ窓 |
|---|---|
| ![攻撃の編集](images/status-ailments/screen-attack-edit.jpg) | ![状態を選ぶ窓](images/status-ailments/screen-picker.jpg) |

## 試せる場所

開発用のクエスト STATE TEST 125、STATE TEST 127、MINE TEST 140。
