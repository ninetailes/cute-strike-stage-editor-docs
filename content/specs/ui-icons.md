# アイコンの一覧

画面の見た目に戻る

2026-12-19（STEP248）時点。状態アイコンと一覧シートを再生成済み。

![ゲームにあるアイコンの一覧](images/ui/icon-sheet.jpg)

種類が増えたら、[足すとき](#足すとき)の手順で表に1行足す。この一覧の絵も、表から作り直せる。

## 反射・貫通

| アイコン | 画面の名前 | 日本語 |
|---|---|---|
| ![反射](images/ui/icons/reflect.png) | REFLECT | 反射 |
| ![貫通](images/ui/icons/pierce.png) | PIERCE | 貫通 |

![上は止まっているとき、下は光が走っているとき](images/ui/type-icon.jpg)

- 顔の枠の右下の角に重ねる。そこだけ、矢に沿って光の尾が付き、ときどき光が走る。選択中は、強く、たびたび走る。
- 並べ替えの欄とキャラクター編集では、光の無い菱形だけを出す。選んでいない側は、暗く薄くする。
- 敵には、反射・貫通で効き方が変わる敵だけに付く。

値の場所: CuteStrikeGame.TypeIcon159.cs、画像は TypeIcons

## 属性

| アイコン | 画面の名前 | 日本語 |
|---|---|---|
| ![火](images/ui/icons/element-fire.png) | FIRE | 火 |
| ![水](images/ui/icons/element-water.png) | WATER | 水 |
| ![木](images/ui/icons/element-wood.png) | WOOD | 木 |
| ![光](images/ui/icons/element-light.png) | LIGHT | 光 |
| ![闇](images/ui/icons/element-dark.png) | DARK | 闇 |
| ![天](images/ui/icons/element-heaven.png) | HEAVEN | 天 |
| ![冥](images/ui/icons/element-underworld.png) | UNDERWORLD | 冥 |
| ![虹](images/ui/icons/element-rainbow.png) | RAINBOW | 虹 |
| ![なし](images/ui/icons/element-none.png) | NONE | なし |

使う所: 属性を選ぶ窓、キャラクターと敵の編集、一覧の絞り込み、友情コンボの枠。

値の場所: 画像は ElementIcons、読み込みは StrikeElementIcons.cs

## SS

| アイコン | 意味 |
|---|---|
| ![SS の印](images/ui/icons/ss-ready.png) | SS が使える。たまるまでは、こぶしの代わりに残りのターン数が出る。左上の数字は、たまった段階 |
| ![鍵](images/ui/icons/ss-lock.png) | SS が使えない状態 |

使う所: バトルの顔の右下（SS のたまり具合）。

## 札と印

| 絵 | 意味 | 使う所 |
|---|---|---|
| ![NEW](images/ui/icons/new.png) | 初めて引いたキャラクター | SUMMON の結果 |
| ![上のランク](images/ui/icons/rank-2.png) | 上のランク | SUMMON、枠の右下 |
| ![下のランク](images/ui/icons/rank-1.png) | 下のランク | SUMMON、枠の右下 |
| ![あと3ターン](images/ui/icons/attack-3.png) | 敵の攻撃まで、あと3ターン | バトル、敵のそば |
| ![次に攻撃](images/ui/icons/attack-1.png) | このショットのあとに攻撃する | バトル、敵のそば |
| ![休み](images/ui/icons/attack-rest.png) | 休み（HP の条件に合わない） | バトル、敵のそば |

目玉のキャラクターは、枠のまわりが虹色に光る（顔の枠）。

値の場所: NEW と枠は CuteStrikeGame.FacePlate159.cs、ランクは CuteStrikeGame.Summon159.cs、敵の攻撃の札は CuteStrikeGame.QuestEnemies.cs

## 絵の無いもの

- **アビリティ**: アイコンは無く、名前の文字で出す。
- **友情コンボ**: アイコンは無く、名前の文字で出す。属性を持つコンボは、名前の左に属性のアイコンが付く。

## 状態

### 良い効果（味方の駒）

攻撃・防御・速さの変化と、拾った物・持っている物。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![攻撃アップ](images/ui/icons/state/atk-up.png) | ATK UP | 攻撃アップ | 与えるダメージが上がる | 駒の左下 |
| ![防御アップ](images/ui/icons/state/def-up.png) | DEF UP | 防御アップ | 受けるダメージが減る | 駒の左下 |
| ![追い風・速度アップ](images/ui/icons/state/tailwind.png) | SPEED UP | 追い風・速度アップ | 撃ち出す速さが上がる | 駒の左下 |
| ![クリティカル](images/ui/icons/state/critical.png) | CRIT | クリティカル | 次の直殴りが大きく上がる（クローバー） | 駒の左下 |
| ![ニワトリ](images/ui/icons/state/chicken.png) | CHICKEN | ニワトリ | 攻撃と友情コンボが 1.5 倍。SS は使えない | 駒の左下 |
| ![属性の薬](images/ui/icons/state/potion.png) | ELEMENT POTION | 属性の薬 | 有利な属性へのダメージが上がる | 駒の左下 |
| ![パワーバトン](images/ui/icons/state/baton.png) | POWER BATON | パワーバトン | 直殴りと友情コンボが上がる。味方に触れると移る | 駒の左下 |
| ![パワーリング（青）](images/ui/icons/state/ring-0.png) | POWER RING | パワーリング（青） | 攻撃が上がる。色で倍率が変わる | 駒の左下 |
| ![パワーリング（黄）](images/ui/icons/state/ring-1.png) | POWER RING | パワーリング（黄） | 攻撃が上がる。色で倍率が変わる | 駒の左下 |
| ![パワーリング（赤）](images/ui/icons/state/ring-2.png) | POWER RING | パワーリング（赤） | 攻撃が上がる。色で倍率が変わる | 駒の左下 |
| ![エナジー](images/ui/icons/state/energy.png) | ENERGY | エナジー | 直殴りのたびに1個使い、その当たりが上がる | 駒の左下 |
| ![ヒーリングバルーン](images/ui/icons/state/balloon.png) | BALLOON | ヒーリングバルーン | 触れた味方か敵を回復する | 駒の左下 |
| ![フォトン](images/ui/icons/state/photon.png) | PHOTON | フォトン | 決まった数を持って当たると、敵の守りが外れる | 駒の左下 |
| ![レンジブーストボム（青）](images/ui/icons/state/boost-0.png) | RANGE BOMB | レンジブーストボム（青） | 持って動いた距離で強くなる爆弾 | 駒の左下 |
| ![レンジブーストボム（黄）](images/ui/icons/state/boost-1.png) | RANGE BOMB | レンジブーストボム（黄） | 持って動いた距離で強くなる爆弾 | 駒の左下 |
| ![レンジブーストボム（赤）](images/ui/icons/state/boost-2.png) | RANGE BOMB | レンジブーストボム（赤） | 持って動いた距離で強くなる爆弾 | 駒の左下 |
| ![ストックボム](images/ui/icons/state/bomb-stock.png) | STOCK BOMB | ストックボム | 敵に当たると、その敵に付く | 駒の左下 |
| ![味方全体の段階（黄）](images/ui/icons/state/power-change-1.png) | POWER CHANGE | 味方全体の段階（黄） | 直殴りが上がる（パワーチェンジウォール） | 駒の左下 |
| ![味方全体の段階（赤）](images/ui/icons/state/power-change-2.png) | POWER CHANGE | 味方全体の段階（赤） | 直殴りがもっと上がる | 駒の左下 |
| ![パワースイッチ](images/ui/icons/state/power-switch.png) | POWER SWITCH | パワースイッチ | 全部そろえた。そのショットの直殴りが上がる | 駒の左下 |

### 良い効果（そのショットのあいだだけ）

状態ウィンドウにだけ出る。攻撃アップ床・弱点アップ床・撃種変化の床の効果も、床と同じアイコンで出る。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![グローボム](images/ui/icons/state/glow.png) | GLOW | グローボム | 攻撃が上がる | 状態ウィンドウ |
| ![剣](images/ui/icons/state/sword.png) | ITEM（剣） | 剣 | 直殴りが上がる | 状態ウィンドウ |
| ![盾](images/ui/icons/state/shield.png) | SHIELD | 盾 | 煙とグローボムのダメージが減る | 状態ウィンドウ |
| ![触れると攻撃アップ](images/ui/icons/state/touch-power.png) | POWER TOUCH | 触れると攻撃アップ | 攻撃が上がる | 状態ウィンドウ |
| ![パワーアップウォール](images/ui/icons/state/power-up-wall.png) | POWER UP WALL | パワーアップウォール | 次の1回の直殴りが上がる | 状態ウィンドウ |
| ![リミットパワーウォール（水色）](images/ui/icons/state/limit-wall-0.png) | LIMIT POWER WALL | リミットパワーウォール（水色） | 直殴りが上がる | 状態ウィンドウ |
| ![リミットパワーウォール（黄）](images/ui/icons/state/limit-wall-1.png) | LIMIT POWER WALL | リミットパワーウォール（黄） | 直殴りが上がる | 状態ウィンドウ |
| ![リミットパワーウォール（赤）](images/ui/icons/state/limit-wall-2.png) | LIMIT POWER WALL | リミットパワーウォール（赤） | 直殴りが上がる | 状態ウィンドウ |
| ![リミットパワーウォール（灰）](images/ui/icons/state/limit-wall-3.png) | LIMIT POWER WALL | リミットパワーウォール（灰） | もう上がらない | 状態ウィンドウ |
| ![ヒットチャージ](images/ui/icons/state/wall-hit-charge.png) | CHARGE | ヒットチャージ | 駒の周りの敵にダメージが出て、次の直殴りも上がる | 状態ウィンドウ |

### 悪い効果（味方の駒）

くわしい動きは [状態異常](status-ailments.md)。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![毒](images/ui/icons/state/poison.png) | POISON | 毒 | ショットが終わるたびに、チームの HP が減る | 駒の左下 |
| ![攻撃ダウン](images/ui/icons/state/atk-down.png) | ATK DOWN | 攻撃ダウン | 与えるダメージが下がる | 駒の左下 |
| ![防御ダウン](images/ui/icons/state/def-down.png) | DEF DOWN | 防御ダウン | 受けるダメージが増える | 駒の左下 |
| ![速度ダウン](images/ui/icons/state/speed-down.png) | SPEED DOWN | 速度ダウン | 撃ち出す速さが下がる | 駒の左下 |
| ![友情コンボロック](images/ui/icons/state/combo-seal.png) | COMBO SEAL | 友情コンボロック | 友情コンボが出ない | 駒の左下 |
| ![アビリティロック](images/ui/icons/state/ability-seal.png) | ABILITY SEAL | アビリティロック | アビリティが働かない | 駒の左下 |
| ![ひよこ](images/ui/icons/state/chick.png) | CHICK | ひよこ | 攻撃・友情コンボ・速さが 1/3。SS は使えない | 駒の左下 |
| ![SS の鍵](images/ui/icons/state/lock.png) | — | SS の鍵 | SS が使えない | SS の札の上 |
| ![スタン](images/ui/icons/state/stun.png) | STUN | スタン | 番が飛ぶ | 駒の左下 |
| ![眠り](images/ui/icons/state/sleep.png) | SLEEP | 眠り | 番が飛ぶ。途中で起きることがある | 駒の左下 |
| ![混乱](images/ui/icons/state/confuse.png) | CONFUSE | 混乱 | 味方に触れるたびに、チームの HP が減る | 駒の左下 |
| ![雪だるま（1段階目）](images/ui/icons/state/snowman-1.png) | SNOWMAN | 雪だるま（1段階目） | 遅くなる | 駒の左下 |
| ![雪だるま（2段階目）](images/ui/icons/state/snowman-2.png) | SNOWMAN | 雪だるま（2段階目） | もっと遅くなる | 駒の左下 |
| ![雪だるま（3段階目）](images/ui/icons/state/snowman-3.png) | SNOWMAN | 雪だるま（3段階目） | 番が飛ぶ | 駒の左下 |
| ![狂化](images/ui/icons/state/berserk.png) | BERSERK | 狂化 | 攻撃が上がるが、回復できない | 駒の左下 |
| ![方向指定](images/ui/icons/state/direction.png) | DIRECTION | 方向指定 | 撃つ向きで、与えるダメージが変わる | 駒の左下 |
| ![ロックオン地雷](images/ui/icons/state/lockon-mine.png) | LOCK-ON MINE | ロックオン地雷 | 決めた数のショットのあとで爆発する | 駒の左下 |

### 踏んでいる物

状態ウィンドウの、駒ごとの欄に出る。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![減速床](images/ui/icons/state/on-slow-floor.png) | SLOW FLOOR | 減速床 | 減速する | 状態ウィンドウ |
| ![加速床](images/ui/icons/state/speed.png) | BOOST FLOOR | 加速床 | 加速する | 状態ウィンドウ |
| ![ダメージ床](images/ui/icons/state/damage.png) | THORN FLOOR | ダメージ床 | チームの HP が減る | 状態ウィンドウ |
| ![回復床](images/ui/icons/state/heal.png) | HEAL FLOOR | 回復床 | チームの HP が増える | 状態ウィンドウ |
| ![撃種変化の床](images/ui/icons/state/swap.png) | SWITCH FLOOR | 撃種変化の床 | 反射と貫通が入れ替わる | 状態ウィンドウ |
| ![攻撃アップ床](images/ui/icons/state/attack.png) | POWER FLOOR | 攻撃アップ床 | 直殴りが上がる | 状態ウィンドウ |
| ![弱点アップ床](images/ui/icons/state/weak.png) | WEAK SPOT FLOOR | 弱点アップ床 | 弱点の倍率が上がる | 状態ウィンドウ |
| ![リセットの床](images/ui/icons/state/clear.png) | CLEAR FLOOR | リセットの床 | 強化を消す | 状態ウィンドウ |
| ![エレメントパネル](images/ui/icons/state/element.png) | ELEMENT PANEL | エレメントパネル | 円の中で、有利な属性が強くなる | 状態ウィンドウ |
| ![透明の切り替えの床](images/ui/icons/state/invisible-toggle.png) | INVISIBLE PANEL | 透明の切り替えの床 | 敵の透明が入れ替わる | 状態ウィンドウ |
| ![移動床](images/ui/icons/state/arrow.png) | MOVING FLOOR | 移動床 | 矢印の向きへ進む | 状態ウィンドウ |
| ![キャノンベース](images/ui/icons/state/cannon.png) | CANNON BASE | キャノンベース | 近い敵へ弾を撃つ | 状態ウィンドウ |
| ![魔法陣](images/ui/icons/state/on-magic-circle.png) | MAGIC CIRCLE | 魔法陣 | ひよこ・ニワトリになる | 状態ウィンドウ |
| ![ワープ](images/ui/icons/state/on-warp.png) | WARP | ワープ | 別のワープへ移る | 状態ウィンドウ |
| ![地雷](images/ui/icons/state/on-mine.png) | MINE | 地雷 | 踏むと爆発する | 状態ウィンドウ |
| ![重力バリア](images/ui/icons/state/on-gravity-area.png) | GRAVITY AREA | 重力バリア | 減速する | 状態ウィンドウ |
| ![ダメージエリア](images/ui/icons/state/on-damage-area.png) | DAMAGE AREA | ダメージエリア | 入った瞬間に、チームの HP が減る | 状態ウィンドウ |
| ![エレメントエリア](images/ui/icons/state/in-element-area.png) | ELEMENT AREA | エレメントエリア | 有利な属性が強くなる | 状態ウィンドウ |
| ![トライアングルエリア](images/ui/icons/state/in-triangle.png) | TRIANGLE | トライアングルエリア | 攻撃と防御が強くなる | 状態ウィンドウ |
| ![ステータスエリア（攻撃）](images/ui/icons/state/in-status-area-0-up.png) | STATUS AREA | ステータスエリア（攻撃） | 攻撃が上がる | 状態ウィンドウ |
| ![ステータスエリア（攻撃）](images/ui/icons/state/in-status-area-0-down.png) | STATUS AREA | ステータスエリア（攻撃） | 攻撃が下がる | 状態ウィンドウ |
| ![ステータスエリア（防御）](images/ui/icons/state/in-status-area-1-up.png) | STATUS AREA | ステータスエリア（防御） | 防御が上がる | 状態ウィンドウ |
| ![ステータスエリア（防御）](images/ui/icons/state/in-status-area-1-down.png) | STATUS AREA | ステータスエリア（防御） | 防御が下がる | 状態ウィンドウ |
| ![ステータスエリア（速さ）](images/ui/icons/state/in-status-area-2-up.png) | STATUS AREA | ステータスエリア（速さ） | 速さが上がる | 状態ウィンドウ |
| ![ステータスエリア（速さ）](images/ui/icons/state/in-status-area-2-down.png) | STATUS AREA | ステータスエリア（速さ） | 速さが下がる | 状態ウィンドウ |

アイコンが無く、名前だけが出る床: ウォールチェンジパネル（WALL CHANGE PANEL）、パワースイッチ（床）（POWER SWITCH）、撃種加速パネル（TYPE SPEED PANEL）、ビジョンベース（VISION BASE）、ランチャーパネル（LAUNCHER PANEL）、レンジブーストボム（床）（RANGE BOOST BOMB）、ボムスイッチ（BOMB SWITCH）。

### 敵の印

敵のそばに出る。攻撃・防御・速さの変化は、味方と同じアイコン。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![弱点ダウン](images/ui/icons/state/enemy-weakdown.png) | WEAK DOWN | 弱点ダウン | 弱点に当てたときのダメージが下がる | 敵のそば |
| ![透明](images/ui/icons/state/enemy-invisible.png) | INVISIBLE | 透明 | 敵が透明になっている | 敵のそば |
| ![ガードモード（閉じた盾）](images/ui/icons/state/enemy-guard.png) | GUARD MODE | ガードモード（閉じた盾） | ダメージが通らない | 敵のそば |
| ![ガードモード（開いた盾）](images/ui/icons/state/enemy-guardopen.png) | GUARD MODE | ガードモード（開いた盾） | ダメージが通る | 敵のそば |
| ![ダメージリンク](images/ui/icons/state/enemy-link.png) | DAMAGE LINK | ダメージリンク | つながった敵が、いっしょにダメージを受ける | 敵のそば |
| ![HP の共有](images/ui/icons/state/enemy-hplink.png) | HP LINK | HP の共有 | 同じ色の鎖の敵どうしで、HP を共有する | 敵の HP バーの横 |
| ![封印弱点](images/ui/icons/state/enemy-seal.png) | SEALED | 封印弱点 | 弱点が封印されている | 敵の弱点の上 |
| ![触れると加速](images/ui/icons/state/enemy-boosttouch.png) | BOOST TOUCH | 触れると加速 | 触れた駒が加速する | 敵のそば |
| ![触れると攻撃アップ](images/ui/icons/state/touch-power.png) | POWER TOUCH | 触れると攻撃アップ | 触れた駒の攻撃が上がる | 敵のそば |
| ![レンジブーストボム](images/ui/icons/state/boost-2.png) | RANGE BOMB | レンジブーストボム | 付いた爆弾が、ショットの終わりに爆発する | 敵のそば |
| ![ストックボム](images/ui/icons/state/enemy-stock.png) | STOCK BOMB | ストックボム | 付いた爆弾が、ボムスイッチで爆発する | 敵のそば |
| ![装置の弾だけ通る](images/ui/icons/state/cannon-cannon-only.png) | CANNON ONLY | 装置の弾だけ通る | ほかの攻撃は 1 ダメージ | 敵のそば |
| ![分身だけ通る](images/ui/icons/state/vision-only.png) | VISION ONLY | 分身だけ通る | ほかの攻撃は 1 ダメージ | 敵のそば |
| ![クリティカルだけ通る](images/ui/icons/state/crit-only.png) | CRIT ONLY | クリティカルだけ通る | ほかの攻撃は 1 ダメージ | 敵のそば |
| ![フォトンで外れる守り](images/ui/icons/state/photon.png) | PHOTON | フォトンで外れる守り | フォトンを持って当たると外れる | 敵のそば |
| ![色ドクロ（赤）](images/ui/icons/state/skull-0.png) | COLOR SKULL | 色ドクロ（赤） | 倒したときの色で、起きることが変わる | 敵の HP バーの横 |
| ![色ドクロ（黄）](images/ui/icons/state/skull-1.png) | COLOR SKULL | 色ドクロ（黄） | 倒したときの色で、起きることが変わる | 敵の HP バーの横 |
| ![色ドクロ（青）](images/ui/icons/state/skull-2.png) | COLOR SKULL | 色ドクロ（青） | 倒したときの色で、起きることが変わる | 敵の HP バーの横 |
| ![ON ドクロ](images/ui/icons/state/skull-on.png) | ON/OFF SKULL | ON ドクロ | 倒したときの ON・OFF で、起きることが変わる | 敵の HP バーの横 |
| ![OFF ドクロ](images/ui/icons/state/skull-off.png) | ON/OFF SKULL | OFF ドクロ | 倒したときの ON・OFF で、起きることが変わる | 敵の HP バーの横 |

### 仕掛けの印

装置やブロックのそば、または状態ウィンドウに出る。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![ビットン（誰でも壊せる）](images/ui/icons/state/device-0.png) | BITTON | ビットン（誰でも壊せる） | HP のある障害物 | 装置の上 |
| ![ビットン（BREAKER ONLY）](images/ui/icons/state/device-1.png) | BITTON | ビットン（BREAKER ONLY） | DeviceBreaker の駒だけが壊せる | 装置の上 |
| ![壊れない装置](images/ui/icons/state/device-2-lock.png) | UNBREAKABLE | 壊れない装置 | 壊せない | 装置の上 |
| ![敵に付いた装置](images/ui/icons/state/device-attached.png) | — | 敵に付いた装置 | 敵といっしょに動く | 編集画面 |
| ![壁](images/ui/icons/state/device-hold-wall.png) | — | 壁 | 装置が出している物 | 装置の HP の下 |
| ![ワープ](images/ui/icons/state/device-hold-warp.png) | — | ワープ | 装置が出している物 | 装置の HP の下 |
| ![地雷](images/ui/icons/state/device-hold-mine.png) | — | 地雷 | 装置が出している物 | 装置の HP の下 |
| ![床](images/ui/icons/state/device-hold-floor.png) | — | 床 | 装置が出している物 | 装置の HP の下 |
| ![ブロック](images/ui/icons/state/device-hold-block.png) | — | ブロック | 装置が出している物 | 装置の HP の下 |
| ![結界](images/ui/icons/state/barrier.png) | BARRIER | 結界 | 決めた回数触れると壊れる囲い | 状態ウィンドウ |
| ![キャノンユニット](images/ui/icons/state/cannon-cannon.png) | CANNON UNIT | キャノンユニット | 触れると弾を撃つ | 状態ウィンドウ |
| ![壁バウンドキャノン](images/ui/icons/state/cannon-wall-cannon.png) | WALL BOUND CANNON | 壁バウンドキャノン | 外壁に触れた数で撃つ | 状態ウィンドウ |
| ![回転式レーザーベース](images/ui/icons/state/beam-laser.png) | ROTATING LASER BASE | 回転式レーザーベース | 止めた向きへレーザーを撃つ | 状態ウィンドウ |
| ![回転式レーザーベース（止まった）](images/ui/icons/state/beam-stopped.png) | ROTATING LASER BASE | 回転式レーザーベース（止まった） | 向きが決まった | 装置の上 |
| ![左回り](images/ui/icons/state/beam-spin-left.png) | ROTATING LASER BASE | 左回り | 回る向き | 装置の上 |
| ![右回り](images/ui/icons/state/beam-spin-right.png) | ROTATING LASER BASE | 右回り | 回る向き | 装置の上 |
| ![チェイスビームユニット](images/ui/icons/state/beam-chase.png) | CHASE BEAM UNIT | チェイスビームユニット | 駒に付いて、近い敵へ撃ち続ける | 装置の上 |
| ![ピアッシングウォール](images/ui/icons/state/beam-spear.png) | PIERCING WALL | ピアッシングウォール | 槍が出て、触れるたびに伸びる | 状態ウィンドウ |
| ![使い終わり](images/ui/icons/state/beam-spent.png) | — | 使い終わり | このショットではもう使えない | 装置の上 |
| ![バニッシュボックス](images/ui/icons/state/path-vanish.png) | VANISH BOX | バニッシュボックス | 最後に触れた箱が、次の手番だけ消える | ブロックの上 |
| ![バニッシュボックス（次に消える）](images/ui/icons/state/path-vanish-next.png) | VANISH BOX | バニッシュボックス（次に消える） | 次の手番に消える | ブロックの上 |
| ![撃種制限ボックス（赤）](images/ui/icons/state/path-lock-reflect.png) | TYPE LOCK BOX | 撃種制限ボックス（赤） | 反射の駒を止める | ブロックの上 |
| ![撃種制限ボックス（青）](images/ui/icons/state/path-lock-pierce.png) | TYPE LOCK BOX | 撃種制限ボックス（青） | 貫通の駒を止める | ブロックの上 |
| ![撃種制限ボックス（入れ替わる）](images/ui/icons/state/path-flip.png) | TYPE LOCK BOX | 撃種制限ボックス（入れ替わる） | 次の手番に色が入れ替わる | ブロックの上 |
| ![テレポトンネル（入口）](images/ui/icons/state/path-warp-in.png) | ENTRANCE | テレポトンネル（入口） | 出口へ移る | 編集画面 |
| ![テレポトンネル（出口）](images/ui/icons/state/path-warp-out.png) | EXIT | テレポトンネル（出口） | 編集画面に出る | 編集画面 |
| ![キャラポトンネル（青）](images/ui/icons/state/path-warp-ally-1.png) | TUNNEL P1 | キャラポトンネル（青） | 印の付いた味方に触れると、この色の所から出る | 編集画面 |
| ![キャラポトンネル（黄）](images/ui/icons/state/path-warp-ally-2.png) | TUNNEL P2 | キャラポトンネル（黄） | 印の付いた味方に触れると、この色の所から出る | 編集画面 |
| ![キャラポトンネル（赤）](images/ui/icons/state/path-warp-ally-3.png) | TUNNEL P3 | キャラポトンネル（赤） | 印の付いた味方に触れると、この色の所から出る | 編集画面 |

### 敵と装置の札

敵の攻撃までの数字は、[札と印](#札と印)にある。

| アイコン | 画面の名前 | 日本語 | 意味 | 出る所 |
|---|---|---|---|---|
| ![反撃（反射の駒）](images/ui/icons/mark/counter-reflect.png) | — | 反撃（反射の駒） | 反射の駒が触れると反撃する | 敵のそば |
| ![反撃（貫通の駒）](images/ui/icons/mark/counter-pierce.png) | — | 反撃（貫通の駒） | 貫通の駒が触れると反撃する | 敵のそば |
| ![反撃（全部の駒）](images/ui/icons/mark/counter.png) | — | 反撃（全部の駒） | 触れると反撃する | 敵のそば |
| ![反撃（使い終わり）](images/ui/icons/mark/counter-used.png) | — | 反撃（使い終わり） | この番はもう反撃しない | 敵のそば |
| ![壁カウント（回復）](images/ui/icons/mark/wall-heal.png) | — | 壁カウント（回復） | 決めた数の壁に触れると、チームが回復する | 敵の壁カウントの札 |
| ![壁カウント（防御ダウン）](images/ui/icons/mark/wall-def.png) | — | 壁カウント（防御ダウン） | 決めた数の壁に触れると、敵の防御が下がる | 敵の壁カウントの札 |
| ![壁カウント（攻撃）](images/ui/icons/mark/wall-attack.png) | — | 壁カウント（攻撃） | 決めた数の壁に触れると、敵が攻撃する | 敵の壁カウントの札 |
| ![ガードの盾](images/ui/icons/mark/guard.png) | — | ガードの盾 | 数字の回数だけ、当たりを防ぐ | 敵のそば |
| ![印 A](images/ui/icons/mark/mark-a.png) | A | 印 A | 同じ印の物どうしが組になる | 敵・装置のそば |
| ![印 B](images/ui/icons/mark/mark-b.png) | B | 印 B | 同じ印の物どうしが組になる | 敵・装置のそば |
| ![印 C](images/ui/icons/mark/mark-c.png) | C | 印 C | 同じ印の物どうしが組になる | 敵・装置のそば |
| ![印 D](images/ui/icons/mark/mark-d.png) | D | 印 D | 同じ印の物どうしが組になる | 敵・装置のそば |
| ![ボス](images/ui/icons/mark/star.png) | ★ | ボス | 倒すとクリアになる敵 | 編集画面 |

## 盤面の物

盤面には3Dで置く。編集画面の GIMMICKS では、右の絵のカードになる。

| 盤面 | 編集画面 | 画面の名前 | 日本語 | 意味 |
|---|---|---|---|---|
| ![ワープ](images/ui/icons/board/warp.png) | ![ワープ（編集）](images/ui/icons/card/warp.png) | WARP | ワープ | 触れると、別のワープへ移る |
| ![地雷の場所](images/ui/icons/board/mine.png) | ![地雷の場所（編集）](images/ui/icons/card/mine.png) | MINE POINT | 地雷の場所 | 地雷が出てくる所 |
| ![転送の出口](images/ui/icons/board/exit.png) | ![転送の出口（編集）](images/ui/icons/card/exit.png) | TRANSFER EXIT | 転送の出口 | 転送の壁に触れた駒が出てくる所 |
| ![減速床](images/ui/icons/board/slow.png) | ![減速床（編集）](images/ui/icons/card/slow.png) | SLOW FLOOR | 減速床 | 減速する |
| ![加速床](images/ui/icons/board/speed.png) | ![加速床（編集）](images/ui/icons/card/speed.png) | BOOST FLOOR | 加速床 | 加速する |
| ![ダメージ床](images/ui/icons/board/damage.png) | ![ダメージ床（編集）](images/ui/icons/card/damage.png) | THORN FLOOR | ダメージ床 | 1ショットに1回、チームの HP が減る |
| ![回復床](images/ui/icons/board/heal.png) | ![回復床（編集）](images/ui/icons/card/heal.png) | HEAL FLOOR | 回復床 | 1ショットに1回、チームの HP が増える |
| ![撃種変化の床](images/ui/icons/board/swap.png) | ![撃種変化の床（編集）](images/ui/icons/card/swap.png) | SWITCH FLOOR | 撃種変化の床 | 反射と貫通が入れ替わる |
| ![攻撃アップ床](images/ui/icons/board/attack.png) | ![攻撃アップ床（編集）](images/ui/icons/card/attack.png) | POWER FLOOR | 攻撃アップ床 | 直殴りが上がる |
| ![弱点アップ床](images/ui/icons/board/weak.png) | ![弱点アップ床（編集）](images/ui/icons/card/weak.png) | WEAK SPOT FLOOR | 弱点アップ床 | 弱点の倍率が上がる |
| ![リセットの床](images/ui/icons/board/clear.png) | ![リセットの床（編集）](images/ui/icons/card/clear.png) | CLEAR FLOOR | リセットの床 | 攻撃・防御の強化と、床の強化を消す |
| ![エレメントパネル](images/ui/icons/board/element.png) | ![エレメントパネル（編集）](images/ui/icons/card/element.png) | ELEMENT PANEL | エレメントパネル | 円の中で、有利な属性が強くなる |
| ![透明の切り替えの床](images/ui/icons/board/invisible.png) | ![透明の切り替えの床（編集）](images/ui/icons/card/invisible.png) | INVISIBLE PANEL | 透明の切り替えの床 | 敵の透明が入れ替わる |
| ![移動床](images/ui/icons/board/arrow.png) | ![移動床（編集）](images/ui/icons/card/arrow.png) | MOVING FLOOR | 移動床 | 矢印の向きへ進む |
| ![キャノンベース](images/ui/icons/board/cannon-base.png) | ![キャノンベース（編集）](images/ui/icons/card/cannon-base.png) | CANNON BASE | キャノンベース | 近い敵へ弾を撃つ |
| ![ウォールチェンジパネル](images/ui/icons/board/wall-change.png) | ![ウォールチェンジパネル（編集）](images/ui/icons/card/wall-change.png) | WALL CHANGE PANEL | ウォールチェンジパネル | 外壁に触れた数で効果が変わる |
| ![パワースイッチ](images/ui/icons/board/power-switch.png) | ![パワースイッチ（編集）](images/ui/icons/card/power-switch.png) | POWER SWITCH | パワースイッチ | 全部そろえると攻撃が上がる |
| ![撃種加速パネル](images/ui/icons/board/type-speed.png) | ![撃種加速パネル（編集）](images/ui/icons/card/type-speed.png) | TYPE SPEED PANEL | 撃種加速パネル | 撃種で加速か減速になる |
| ![ビジョンベース](images/ui/icons/board/vision.png) | ![ビジョンベース（編集）](images/ui/icons/card/vision.png) | VISION BASE | ビジョンベース | 同じ組の次のベースから、分身が撃たれる |
| ![ランチャーパネル](images/ui/icons/board/launcher.png) | ![ランチャーパネル（編集）](images/ui/icons/card/launcher.png) | LAUNCHER PANEL | ランチャーパネル | 最後に踏んだ駒が乗り、次の番に逆向きにも撃ち出される |
| ![レンジブーストボム](images/ui/icons/board/range-boost.png) | ![レンジブーストボム（編集）](images/ui/icons/card/range-boost.png) | RANGE BOOST BOMB | レンジブーストボム | 持って動いた距離で強くなる爆弾が出る |
| ![ボムスイッチ](images/ui/icons/board/bomb-switch.png) | ![ボムスイッチ（編集）](images/ui/icons/card/bomb-switch.png) | BOMB SWITCH | ボムスイッチ | 敵に付けたストックボムを爆発させる |
| ![魔法陣](images/ui/icons/board/magic-circle.png) | ![魔法陣（編集）](images/ui/icons/card/magic-circle.png) | MAGIC CIRCLE | 魔法陣 | 駒がひよこになる。もう一度触れると戻る |
| （見えない） | ![砲台（編集）](images/ui/icons/card/fire-point.png) | FIRE POINT | 砲台 | 火柱・噴火が狙う所。プレイ中は見えない |
| ![ダメージの煙](images/ui/icons/board/damage-smoke.png) | ![ダメージの煙（編集）](images/ui/icons/card/damage-smoke.png) | DAMAGE SMOKE | ダメージの煙 | 最初に触れたときに、チームの HP が減って消える煙の線 |
| ![三角の印](images/ui/icons/board/triangle.png) | ![三角の印（編集）](images/ui/icons/card/triangle.png) | TRIANGLE MARKER | 三角の印 | 外壁に2つ置く。触れた壁との三角の中で、攻撃と防御が変わる |
| ![装置（ビットン）](images/ui/icons/board/device.png) | ![装置（ビットン）（編集）](images/ui/icons/card/device.png) | DEVICE | 装置（ビットン） | HP のある障害物 |
| ![ベクトルウォール](images/ui/icons/board/vector.png) | ![ベクトルウォール（編集）](images/ui/icons/card/vector.png) | VECTOR WALL | ベクトルウォール | 触れると、矢印の向きへ曲がって加速する |
| ![キャノンユニット](images/ui/icons/board/cannon.png) | ![キャノンユニット（編集）](images/ui/icons/card/cannon.png) | CANNON UNIT | キャノンユニット | 触れると、来た向きへ弾を撃つ |
| ![赤い玉のユニット](images/ui/icons/board/cannon-red.png) | ![赤い玉のユニット（編集）](images/ui/icons/card/cannon-red.png) | RED BALL UNIT | 赤い玉のユニット | 触れると、跳ね返る玉を撃つ |
| ![青い玉のユニット](images/ui/icons/board/cannon-blue.png) | ![青い玉のユニット（編集）](images/ui/icons/card/cannon-blue.png) | BLUE BALL UNIT | 青い玉のユニット | 触れると、貫通する玉を撃つ |
| ![回転式レーザーベース](images/ui/icons/board/laser-base.png) | ![回転式レーザーベース（編集）](images/ui/icons/card/laser-base.png) | LASER BASE | 回転式レーザーベース | 止めた向きへレーザーを撃つ |
| ![チェイスビーム](images/ui/icons/board/chase-beam.png) | ![チェイスビーム（編集）](images/ui/icons/card/chase-beam.png) | CHASE BEAM | チェイスビーム | 駒に付いて、近い敵へ撃ち続ける |
| ![結界](images/ui/icons/board/barrier.png) | ![結界（編集）](images/ui/icons/card/barrier.png) | BARRIER | 結界 | 駒を閉じ込める囲い。何度か触れると壊れる |
| ![エナジー](images/ui/icons/board/energy.png) | ![エナジー（編集）](images/ui/icons/card/energy.png) | ENERGY | エナジー | 持って当てると、攻撃が上がる |
| ![盾](images/ui/icons/board/shield.png) | ![盾（編集）](images/ui/icons/card/shield.png) | SHIELD | 盾 | 加速して、煙のダメージも減る |
| ![アイテム生成パネル](images/ui/icons/board/item-panel.png) | ![アイテム生成パネル（編集）](images/ui/icons/card/item-panel.png) | ITEM GENERATION PANEL | アイテム生成パネル | 拾い物が出る。取るまで残る |
| ![属性の薬](images/ui/icons/board/potion.png) | ![属性の薬（編集）](images/ui/icons/card/potion.png) | ELEMENT POTION | 属性の薬 | 有利な属性へのダメージが上がる |
| ![パワーバトン](images/ui/icons/board/baton.png) | ![パワーバトン（編集）](images/ui/icons/card/baton.png) | POWER BATON | パワーバトン | 味方に渡すと攻撃が上がる |
| ![ヒーリングバルーン](images/ui/icons/board/balloon.png) | ![ヒーリングバルーン（編集）](images/ui/icons/card/balloon.png) | HEALING BALLOON | ヒーリングバルーン | 持って味方に触れると回復する（敵に触れると敵が回復） |
| ![スロータイマー](images/ui/icons/board/timer.png) | ![スロータイマー（編集）](images/ui/icons/card/timer.png) | SLOW TIMER | スロータイマー | 敵の攻撃が遅れる |
| ![フォトン](images/ui/icons/board/photon.png) | ![フォトン（編集）](images/ui/icons/card/photon.png) | PHOTON | フォトン | 決まった数を持って当たると、敵の守りが外れる |
| ![クローバー](images/ui/icons/board/clover.png) | ![クローバー（編集）](images/ui/icons/card/clover.png) | CLOVER | クローバー | 次の直殴りがクリティカルになる。育つと全員に効く |
| ![グローボム](images/ui/icons/board/glow.png) | ![グローボム（編集）](images/ui/icons/card/glow.png) | GLOW BOMB | グローボム | チームの HP が減る代わりに、そのショットの攻撃が上がる |
| ![ストックボム](images/ui/icons/board/stock.png) | ![ストックボム（編集）](images/ui/icons/card/stock.png) | STOCK BOMB | ストックボム | 敵に付けて爆発させる |
| ![ブロック](images/ui/icons/board/block.png) | — | NORMAL | ブロック | 跳ね返る箱 |
| ![バニッシュボックス](images/ui/icons/board/block-vanish.png) | — | VANISH BOX | バニッシュボックス | 最後に触れた箱が、次の手番だけ消える |
| ![撃種制限ボックス（赤）](images/ui/icons/board/block-reflect.png) | — | TYPE LOCK BOX | 撃種制限ボックス（赤） | 反射の駒を止める |
| ![撃種制限ボックス（青）](images/ui/icons/board/block-pierce.png) | — | TYPE LOCK BOX | 撃種制限ボックス（青） | 貫通の駒を止める |

## 外壁

外壁の一部に付く効果。盤面の縁に、色の光や動きで出る。

| 外壁 | 画面の名前 | 日本語 | 意味 |
|---|---|---|---|
| ![ダメージの壁](images/ui/icons/board/wall-damage.png) | DAMAGE | ダメージの壁 | 触れると、チームの HP が減る |
| ![回復の壁](images/ui/icons/board/wall-heal.png) | HEAL | 回復の壁 | 触れると、チームの HP が増える |
| ![減速の壁](images/ui/icons/board/wall-slow.png) | SLOW | 減速の壁 | 触れると遅くなる |
| ![加速の壁](images/ui/icons/board/wall-speed-up.png) | SPEED UP WALL | 加速の壁 | 触れると速くなる |
| ![転送の壁](images/ui/icons/board/wall-transfer.png) | TRANSFER | 転送の壁 | 触れると、同じ組の転送の出口へ移る |
| ![ベクトルウォール](images/ui/icons/board/wall-vector.png) | VECTOR WALL | ベクトルウォール | 矢印の向きへ曲がって加速する |
| ![パワーアップウォール](images/ui/icons/board/wall-power-up.png) | POWER UP WALL | パワーアップウォール | 触れるたびに、次の1回の直殴りが上がる |
| ![リミットパワーウォール](images/ui/icons/board/wall-limit-power.png) | LIMIT POWER WALL | リミットパワーウォール | 触れるたびに直殴りが上がる。同じ壁に2回触れると終わる |
| ![ピアッシングウォール](images/ui/icons/board/wall-piercing.png) | PIERCING WALL | ピアッシングウォール | 槍が出て、別のピアッシングウォールに触れるたびに伸びる |
| ![パワーチェンジウォール](images/ui/icons/board/wall-power-change.png) | POWER CHANGE WALL | パワーチェンジウォール | 触れるたびに、味方全体の段階が青・黄・赤と変わる |
| ![スルーチェンジウォール](images/ui/icons/board/wall-through.png) | THROUGH CHANGE WALL | スルーチェンジウォール | 通り抜けて、反対側の壁から出る |
| ![ヒットチャージウォール](images/ui/icons/board/wall-hit-charge.png) | HIT CHARGE WALL | ヒットチャージウォール | 触れるたびに力がたまり、駒の周りの敵にダメージが出る |
| ![レーザージェネレーター](images/ui/icons/board/wall-laser-gen.png) | LASER GENERATOR | レーザージェネレーター | 触れた所に置かれ、駒が止まるとレーザーを撃つ |
| ![カウントブーストウォール](images/ui/icons/board/wall-count-boost.png) | COUNT BOOST WALL | カウントブーストウォール | 触れるたびに攻撃が上がり、壁の段階が進む |

値の場所: 状態の形と色は CuteStrikeGame.StatusIcons.cs の `StatusShape119`・`StatusIconTint119`、編集画面のカードは CuteStrikeGame.ObjectKinds128.cs の `GimmickCards128`、外壁の種類は StrikeWallKinds.cs

## 足すとき

1. 絵を png で images/ui/icons に置く（72px ほど。状態は `state/`、札は `mark/`、カードは `card/`、盤面と外壁は `board/`）。
2. 合う表に1行足す。名前は、絵の `![ ]` の中にも書く。
3. `CuteStrike/` で `swift scripts/ui_icon_sheet.swift` を流すと、先頭の一覧の絵ができる。
