---
title: ギミックの一覧
verified_step: 244
updated: 2026-12-19
publish: true
tags:
  - spec
  - gimmick
  - index
---

# ギミックの一覧

目次に戻る / ホーム

2026-12-18（STEP244）時点の早見表。細かい値と決まりは、各章の「詳しい説明」にある。
主要ギミック・敵アビリティの共通項目は、クエスト／ステージ共通設定（`GimmickSettings`）による 3 階層継承に対応している（STEP238・239）。

| 探す物 | 章 |
|---|---|
| 盤に置く物 | [ブロック・ワープなど](#盤に置く物)、[床](#床)、[拾う物](#拾う物)、[装置](#装置) |
| 外周の壁 | [外壁](#外壁) |
| 条件やルール | [ステージイベント](#ステージイベント)、[ステージの決まり](#ステージの決まり) |
| 敵 | [敵の能力](#敵の能力)、[敵の攻撃](#敵の攻撃) |
| 味方 | [味方のアビリティ](#味方のアビリティ)、[状態異常](#状態異常) |

## 盤に置く物

[詳しい説明](stage.md)

| アイコン | 画面の名前 | 日本語 | 一言 | STEP |
|---|---|---|---|---|
| ![ブロック](images/ui/icons/board/block.png) | BLOCK | ブロック | 跳ね返る障害物 | 07 |
| ![バニッシュボックス](images/ui/icons/board/block-vanish.png) | VANISH BOX | バニッシュボックス | 最後に触れた箱が、次の手番だけ消える | 136 |
| ![撃種制限反射](images/ui/icons/board/block-reflect.png) ![撃種制限貫通](images/ui/icons/board/block-pierce.png) | TYPE LOCK BOX | 撃種制限ボックス | 反射か貫通の駒だけを止める | 136 |
| ![ワープ](images/ui/icons/board/warp.png) | WARP | ワープ | 同じグループの別のワープへ移る | 07 |
| ![テレポ入口](images/ui/icons/state/path-warp-in.png) ![テレポ出口](images/ui/icons/state/path-warp-out.png) | WARP（ENTRANCE・EXIT） | テレポトンネル | 入口から出口へだけ移る | 136 |
| ![キャラポ1](images/ui/icons/state/path-warp-ally-1.png) ![キャラポ2](images/ui/icons/state/path-warp-ally-2.png) | WARP（ALLY） | キャラポトンネル | 印の付いた味方に触れると、その色の出口から出る | 136 |
| ![地雷](images/ui/icons/board/mine.png) | MINE POINT | 地雷 | 踏むと爆発する | 36 |
| ![魔法陣](images/ui/icons/board/magic-circle.png) | MAGIC CIRCLE | 魔法陣 | 駒がひよこになる | 82 |
| ![ダメージスモーク](images/ui/icons/board/damage-smoke.png) | DAMAGE SMOKE | ダメージスモーク | 触れると1回ダメージを受ける煙 | 130 |
| ![トライアングル](images/ui/icons/board/triangle.png) | TRIANGLE MARKER | トライアングルエリア | 三角形の中の駒が強くなる | 132 |
| ![出現ポイント](images/ui/icons/board/exit.png) | TRANSFER EXIT | 出現ポイント（転送先） | 転送壁の出口 | 80 |
| — | FIRE POINT | 火柱の置き場 | 火柱と噴火が出る場所（プレイ中は不可視） | 124 |
| ![色ドクロ](images/ui/icons/state/skull-0.png) ![ONドクロ](images/ui/icons/state/skull-on.png) | SKULL | 色ドクロ・ON/OFF ドクロ | 触れるたびに敵の印の状態が変わる | 143 |

## 床

[詳しい説明](floors.md)

| アイコン | 画面の名前 | 日本語 | 一言 | STEP |
|---|---|---|---|---|
| ![減速床](images/ui/icons/board/slow.png) | SLOW FLOOR | 減速床 | 減速する | 81 |
| ![加速パネル](images/ui/icons/board/speed.png) | BOOST FLOOR | 加速パネル（加速床） | 加速する（1ターン1回でオフ・ターン終了で復活） | 128・242 |
| ![ニードル](images/ui/icons/board/damage.png) | THORN FLOOR | ニードル（ダメージ床） | HP が減る | 128・241 |
| ![回復床](images/ui/icons/board/heal.png) | HEAL FLOOR | 回復床 | HP が増える | 128 |
| ![撃種変化](images/ui/icons/board/swap.png) | SWITCH FLOOR | 撃種変化の床 | 反射と貫通が入れ替わる | 128 |
| ![攻撃アップ床](images/ui/icons/board/attack.png) | POWER FLOOR | 攻撃アップ床 | 直殴りが上がる | 128 |
| ![弱点アップ床](images/ui/icons/board/weak.png) | WEAK SPOT FLOOR | 弱点アップ床 | 弱点の倍率が上がる | 128 |
| ![リセット床](images/ui/icons/board/clear.png) | CLEAR FLOOR | リセットの床 | 強化を消す | 128 |
| ![属性パネル](images/ui/icons/board/element.png) | ELEMENT PANEL | エレメントパネル | 円の中で、有利な属性が強くなる | 132 |
| ![透明パネル](images/ui/icons/board/invisible.png) | INVISIBLE PANEL | 透明の切り替えの床 | 敵の透明が入れ替わる | 133 |
| ![移動床](images/ui/icons/board/arrow.png) | MOVING FLOOR | 移動床 | 矢印の向きへ倍率直指定（×0.10〜×5.00）で進む（旧装置版ベクトルウォールを統合） | 136・238 |
| ![キャノンベース](images/ui/icons/board/cannon-base.png) | CANNON BASE | キャノンベース | 近い敵へ弾を撃つ | 137・238 |
| ![ウォールチェンジ](images/ui/icons/board/wall-change.png) | WALL CHANGE PANEL | ウォールチェンジパネル | 外壁に触れた数で効果が変わる | 142 |
| ![パワースイッチ](images/ui/icons/board/power-switch.png) | POWER SWITCH | パワースイッチ | 全部そろえると攻撃が上がる | 142 |
| ![撃種加速パネル](images/ui/icons/board/type-speed.png) | TYPE SPEED PANEL | 撃種加速パネル | 撃種で加速か減速になる | 142 |
| ![ビジョンベース](images/ui/icons/board/vision.png) | VISION BASE | ビジョンベース | 駒の分身が出る | 146 |
| ![ランチャーパネル](images/ui/icons/board/launcher.png) | LAUNCHER PANEL | ランチャーパネル | 次のショットで逆向きに撃ち出される | 153 |
| ![レンジブーストボム](images/ui/icons/board/range-boost.png) | RANGE BOOST BOMB | レンジブーストボム | 動いた距離で強くなる爆弾 | 156 |
| ![ボムスイッチ](images/ui/icons/board/bomb-switch.png) | BOMB SWITCH | ボムスイッチ | 敵に付けたストックボムを爆発させる | 156 |

## 外壁

[詳しい説明](walls.md)

| アイコン | 画面の名前 | 日本語 | 一言 | STEP |
|---|---|---|---|---|
| ![ダメージウォール](images/ui/icons/board/wall-damage.png) | DAMAGE | ダメージウォール | HP が減る | 36 |
| ![減速壁](images/ui/icons/board/wall-slow.png) | SLOW | 減速壁 | 減速する | 36 |
| ![加速壁](images/ui/icons/board/wall-speed-up.png) | SPEED UP WALL | 加速壁 | 加速する（減速壁の値がマイナス） | 129 |
| ![転送壁](images/ui/icons/board/wall-transfer.png) | TRANSFER | 転送壁 | 出現ポイントへ移る | 80 |
| ![回復の壁](images/ui/icons/board/wall-heal.png) | HEAL WALL | 回復の壁 | HP が増える | 120 |
| ![ベクトルウォール](images/ui/icons/board/wall-vector.png) | VECTOR WALL | ベクトルウォール | 矢印の向きへ加速する | 129 |
| ![パワーアップウォール](images/ui/icons/board/wall-power-up.png) | POWER UP WALL | パワーアップウォール | 次の1回の直殴りが上がる | 129 |
| ![リミットパワーウォール](images/ui/icons/board/wall-limit-power.png) | LIMIT POWER WALL | リミットパワーウォール | 直殴りが上がる。同じ枠に2回触れると終わり | 129 |
| ![ピアッシングウォール](images/ui/icons/board/wall-piercing.png) | PIERCING WALL | ピアッシングウォール | 槍が出て、触れるたびに伸びる | 138・157 |
| ![パワーチェンジウォール](images/ui/icons/board/wall-power-change.png) | POWER CHANGE WALL | パワーチェンジウォール | 味方全体の段階が変わる | 142 |
| ![スルーチェンジウォール](images/ui/icons/board/wall-through.png) | THROUGH CHANGE WALL | スルーチェンジウォール | 真向かいの壁から出る | 144 |
| ![ヒットチャージウォール](images/ui/icons/board/wall-hit-charge.png) | HIT CHARGE WALL | ヒットチャージウォール | 駒の周りにダメージが出る | 144 |
| ![レーザージェネレーター](images/ui/icons/board/wall-laser-gen.png) | LASER GENERATOR | レーザージェネレーター | 触れた所からレーザーが出る | 144 |
| ![カウントブーストウォール](images/ui/icons/board/wall-count-boost.png) | COUNT BOOST WALL | カウントブーストウォール | 触れるたびに攻撃の倍率が増える | 157 |

## 拾う物

[詳しい説明](pickups.md)

| アイコン | 画面の名前 | 日本語 | 一言 | STEP |
|---|---|---|---|---|
| ![エナジーコンテナ](images/ui/icons/board/energy.png) | ENERGY CONTAINER | エナジーコンテナ | 1×1 実体ブロック（アンチブロック無効）。直殴り倍率固定（×10）・最大 4 所持・ターン非持ち越し | 131・242 |
| ![盾](images/ui/icons/board/shield.png) | SHIELD | 盾 | 加速して、煙などのダメージが減る | 131 |
| ![アイテム生成パネル](images/ui/icons/board/item-panel.png) | ITEM GENERATION PANEL | アイテム生成パネル | 剣か盾が出る | 131 |
| ![属性の薬](images/ui/icons/board/potion.png) | ELEMENT POTION | 属性の薬 | 有利な属性が強くなる | 131・242 |
| ![パワーバトン](images/ui/icons/board/baton.png) | POWER BATON | パワーバトン | 持つ駒が強くなる（初期 ×10）。味方に渡る | 131・242 |
| ![パワーリング](images/ui/icons/state/ring-0.png) | POWER RING | パワーリング | 輪の色で攻撃が上がる（クエストの設定） | 131 |
| ![ヒーリングバルーン](images/ui/icons/board/balloon.png) | HEALING BALLOON | ヒーリングバルーン | 触れた味方か敵を回復する | 145 |
| ![スロータイマー](images/ui/icons/board/timer.png) | SLOW TIMER | スロータイマー | 敵の攻撃が遅れる | 145 |
| ![フォトン](images/ui/icons/board/photon.png) | PHOTON | フォトン | 敵の守りを外す | 145 |
| ![クローバー](images/ui/icons/board/clover.png) | CLOVER | クローバー | 次の直殴りがクリティカルになる（初期金／通常切替可） | 145・242 |
| ![グローボム](images/ui/icons/board/glow.png) | GLOW BOMB | グローボム | ダメージを受けて攻撃が上がる（初期青／黄／赤切替可） | 156・242 |
| ![ストックボム](images/ui/icons/board/stock.png) | STOCK BOMB | ストックボム | 敵に付けて、まとめて爆発させる | 156 |

## 装置

[詳しい説明](devices.md)

| アイコン | 画面の名前 | 日本語 | 一言 | STEP |
|---|---|---|---|---|
| ![ビットン](images/ui/icons/board/device.png) | BITTON | ビットン | HP のある障害物。ほかの物を出しておける | 134 |
| ![キャノンユニット](images/ui/icons/board/cannon.png) | CANNON UNIT | キャノンユニット（ボールユニット） | 触れると弾を撃つ（`UNBREAKABLE` 固定） | 137・238 |
| ![回転式レーザーベース](images/ui/icons/board/laser-base.png) | ROTATING LASER BASE | 回転式レーザーベース | 止めた向きへレーザーを撃つ（`UNBREAKABLE` 固定） | 138・238 |
| ![チェイスビームユニット](images/ui/icons/board/chase-beam.png) | CHASE BEAM UNIT | チェイスビームユニット | ユニット位置から操作駒の方向へ外壁まで連射（`UNBREAKABLE` 固定） | 138・238 |
| ![結界](images/ui/icons/board/barrier.png) | BARRIER | 結界 | 決めた回数で壊れる囲い（通常破壊は `UNBREAKABLE` 固定） | 143・238 |

## ステージイベント

[詳しい説明](stage.md#ステージイベント)

条件は、お供を倒した、ボスの HP、印の敵を倒した、の3つ。効果は次のとおり。

| 効果 | 一言 | STEP |
|---|---|---|
| MINES・WALLS・WARPS | 地雷・外壁・ワープを出す | 36 |
| POTIONS | 薬などを出す | 131 |
| TEAM HEAL | チームを回復する | 118 |
| ATTACK・DEFENSE・CLEAR BUFFS | 攻撃・防御を変える、強化を消す | 118 |
| SHOW BLOCKS・HIDE BLOCKS | ブロックを出す・隠す | 120 |
| SHOW ENEMIES・HIDE ENEMIES | 敵を出す・隠す | 121 |
| MOVE ENEMIES | 敵を動かす | 122 |
| SHOW FLOORS・HIDE FLOORS | 床を出す・隠す | 128 |
| INVISIBLE ON・OFF | 敵を透明にする・戻す | 133 |
| COUNTER ON・OFF | 敵の撃種反撃モードを有効・無効にする | 244 |

## ステージの決まり

[詳しい説明](stage.md#ステージの決まり)

| 画面の名前 | 日本語 | STEP |
|---|---|---|
| CUBE | キューブ（手番でない味方が箱になる） | 127 |
| DIRECT ATTACK UP | 直殴り強化 | 130 |
| FRIEND COMBO % | 友情コンボ倍率（既定 100%） | 244 |
| ENEMY TOUCH POWER | 敵に触れた数で強化 | 130 |
| ALLY TOUCH POWER | 味方に触れた数で強化 | 130 |
| HP POWER | HP が多いほど強化 | 130 |
| DAMAGE POWER | 受けたダメージで強化 | 130 |
| SLOW POWER | 遅いほど強化 | 130 |
| HP LINK | HP の共有 | 133 |
| WALL BOUND CANNON | 壁バウンドキャノン | 137 |
| ROTATING LAUNCHER | 回転ランチャー | 153 |

## 敵の能力

[詳しい説明](enemy-abilities.md)

| 画面の名前 | 日本語 | STEP |
|---|---|---|
| GravityArea | 重力バリア | 12 |
| DamageArea | ダメージエリア | 83 |
| StatusArea | ステータスエリア | 132 |
| Sensor | センサー | 140 |
| BoostTouch | 触れると加速 | 129 |
| PowerTouch | 触れると攻撃アップ | 129 |
| MultiTouch | 多重接触 | 130 |
| PuniKachi | ぷに・カチ | 12 |
| MultiLayerGuard | 多重の守り | 12 |
| LaserGuard | レーザーの盾 | 116 |
| HomingGuard | ホーミングの守り | 116 |
| OneDamageGuard | 1ダメージ | 116 |
| DirectionGuard | ディレクションガード | 143 |
| ThresholdGuard | しきい値のバリア | 116 |
| GuardMode | ガードモード | 135 |
| MineOnlyGuard | 地雷だけ通る | 116 |
| DeviceOnlyGuard | 装置の弾だけ通る | 137 |
| VisionOnlyGuard | 分身だけ通る | 146 |
| CritOnlyGuard | クリティカルだけ通る | 145 |
| PhotonGuard | フォトンで外れる守り | 146 |
| ConvergeWeak | 収束する弱点 | 135 |
| Armor | 装甲 | 135 |
| DamageLink | ダメージリンク | 135・157 |
| SEALED | 封印弱点 | 133 |
| INVISIBLE | 透明 | 133 |

## 敵の攻撃

詳しい説明

| 種類 | 攻撃 |
|---|---|
| ダメージ | ALL ATTACK 全体攻撃、RANGE ATTACK 範囲攻撃、LASER レーザー、8-WAY LASER 8方向レーザー、SCATTER SHOT ばらまき弾、HOMING 追尾弾、SCATTER BEAMS ランダムビーム、LINK MIST 同じキャラに広がる弾、ELEMENT WAVE 属性の波、TRIBE PULSE 種族の攻撃、CRESCENDO ATTACK だんだん強くなる攻撃、SPEED BOMB スピード爆弾、PERCENT ATTACK 割合攻撃、FLAME PILLAR 火柱、ERUPTION 噴火 |
| 味方のじゃま | MAX HP DOWN 最大 HP を下げる、SS DELAY SS を遅らせる、STATUS SHOT 強さを変える弾、STATUS BUBBLE 強さを変える泡、WIND 風 |
| 敵を助ける | ENEMY HEAL 回復、HASTE 攻撃を早める、ENEMY BOOST 強さを変える、WEAK DOWN 弱点を効きにくくする、REVIVE 復活、TOUCH DOWN 触れた数を戻す、HOP 移動 |
| 仕掛けを出す | PLACE MINES 地雷、PLACE WALLS 外壁、PLACE WARPS ワープ、PLACE SMOKE 煙、PLACE POTIONS 薬、PLACE GLOW BOMBS グローボム |
| 味方の助け | TEAM HEAL チームを回復 |

攻撃が出る条件:

| 画面の名前 | 日本語 | STEP |
|---|---|---|
| EVERY N TURNS | 決めたターンごと | 20 |
| EVERY N TURNS IN HP | HP が決めた範囲のとき、決めたターンごと | 26 |
| WALL COUNT | 外壁に触れた数 | 124 |
| COUNTER | 触れた瞬間の反撃 | 139 |

攻撃ターンゲージを付けると、次の攻撃までに敵の HP を決めた分だけ減らせば、その攻撃が止まる（STEP139）。

## 味方のアビリティ

一覧、アンチの詳しい動き

AntiGravityArea、AntiDamageArea、AntiWind、AntiWarp、AntiBlock、AntiDamageWall、AntiSlowWall、AntiTransferWall、AntiMine、AntiSlowFloor、AntiMagicCircle、KILLER 1〜4（特攻）、FriendCombo x2、Cleanse（状態異常の回復）、DeviceBreaker（装置を壊す）。

## 状態異常

[詳しい説明](status-ailments.md)

POISON 毒、ATK DOWN 攻撃ダウン、DEF DOWN 防御ダウン、SPEED DOWN 速度ダウン、COMBO SEAL 友情コンボロック、ABILITY SEAL アビリティロック、CHICK ひよこ、STUN スタン、SLEEP 眠り、CONFUSE 混乱、SNOWMAN 雪だるま、BERSERK 狂化、DIRECTION 方向指定、LOCK-ON MINE ロックオン地雷。
