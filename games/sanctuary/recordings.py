import hashlib
import json
import subprocess

from run import Path, encode

labels = {
    "first": "落石なしの初完走",
    "best": "落石なしの短縮",
    "sanctuary": "落石ありの初完走",
    "route": "ボロスの目を1周早く破壊",
    "fastest": "地下1階と地下2階の移動を短縮",
    "dual": "スネークで爆弾2個を連続起動",
    "recovered": "最終戦で入力を3更新中断して復帰",
    "finish": "最終戦の射撃タイミングを変更",
    "capsule": "地下1階でライフカプセルを取得",
    "cancel": "インベントリを挟んで噴射",
    "lower": "地下3階の下段を突破",
    "close": "ボロスの弱点に接近して連射",
    "reverse": "地下3階の爆弾の起動順を逆転",
    "press": "ヘヴィプレスでミサイルを1発使用",
    "volley": "ミサイル30発持ち込みで連射",
    "downward": "ボロス最終形態で下向きに連射",
    "bridge": "地下3階の爆弾を撃ってから早めに退避",
    "retreat": "最後の爆弾を短い噴射で早期起動",
    "lap": "ボロスの目を最初の周回で全て破壊",
    "sidestep": "最終形態で左側から頭上へジャンプ",
    "glide": "地下3階の爆弾起動と回復を早める",
    "slope": "地下1階の斜面で左噴射を2回に減らす",
    "grounded": "ボロスの2回目のジャンプを省く",
    "ring": "回転する目を崩して横から連射",
    "overlap": "地下3階の爆弾2個を壁越しに並行起動",
    "rearm": "弾切れ後にネメシスに戻してHP1で撃破",
    "rightstep": "最後の爆弾起動後に短く右へ噴射して退避",
    "firstjoin": "地下3階の最初の爆弾に命中する前に切り返す",
    "dropxp": "地下3階で経験値をスネークに配分してネメシスの威力を維持",
    "leftfire": "ボロスの出現を左へ移して目8個を破壊",
    "closefire": "最終形態の直前に右噴射を早めて接近",
    "lastturn": "回転する目との接触後に左右へ1更新ずつ射撃",
    "pressfall": "ヘヴィプレスの落下中に穴へ戻る",
    "charged": "経験値カプセル7個でスーパーミサイルをレベル3に強化",
    "spare": "地下3階の奥の爆弾を早期起動しボロス用にミサイルを温存",
    "recenter": "最後の目を上射撃で破壊し最終形態前に右へ移動",
    "divejoin": "地下1階で2個目のカプセル取得後に左ジャンプ",
    "fastfinish": "下段の爆弾を回復前に起動し最後の爆風を回避",
    "earlyturn": "ヘヴィプレスへの最後の着弾前に武器切替を終了",
    "higheyes": "メサの頭上からミサイルで遠射しボロスをHP1で撃破",
    "preweapon": "会話前に最後の爆弾2個に命中させて追撃",
    "skyheal": "爆発待ちに宝箱で24発補給し回転する目にミサイルを使用",
    "skyland": "ボロス第一形態からミサイルを使い最終形態で足場に着地",
    "rocklink": "地下2階の段差で上噴射から右へ切り替え落石を回避",
    "risefree": "地下1階の着地を省き縦穴でジャンプを離して経験値を回収",
    "stairfull": "階段の会話前後で右噴射を繰り返し着地して扉へ",
    "entrymatch": "ボロス戦の会話後に右を3更新離して位置と速度を合わせる",
    "earlydoor": "階段の扉で下入力を1更新早める",
    "shaftpress": "地下3階で下噴射し被弾後に足場の端から跳んで経験値を回収",
    "bonusround": "目の破壊中に補給されたミサイル1発を最終形態で使用",
    "firebank": "目を壊す射撃を減らし最終形態に9発残す",
    "eyesalvo": "最終形態の攻撃判定が出る直前からミサイル11発を連射",
    "openfinish": "第二形態の射撃を追加し最終形態をHP1で撃破",
    "lastdash": "最終形態の無敵が切れる前に右へ寄って連射",
    "fusejoin": "壁越しにミサイル2発で奥の爆弾を起動し退避を短縮",
    "kickjoin": "地下1階の経験値を拾った直後に左へ噴射して縦穴へ",
    "stonecarry": "地下2階で接地と燃料を見て噴射しHP40で地下3階へ",
    "orbitmix": "ボロスを左に出し目を1周で破壊してミサイルとネメシスを併用",
    "orbitbest": "足場で左を押してカーリーをボロスに向けて連射",
    "eyefinish": "ボロス第二形態のジャンプを省いて回転する目を1周で破壊",
    "backclear": "地下3階で折り返しを早め着地後に再噴射",
    "backsave": "地下3階でミサイルを1発残し最終形態を短縮",
    "backearly": "ヘヴィプレス前の噴射と撃破後の退避を早める",
    "ceilingdoor": "着地直前に横噴射して低い通路を通過",
    "ceilingmenu": "インベントリでジャンプを離して低い通路を最高速で通過",
    "hillrelease": "地下2階で接地直前にジャンプを離して出口へ加速",
    "hilltight": "地下2階の着地直後に跳び直しHP40で地下3階に入室",
    "snackfall": "地下3階でライフポットを早く使い、爆風を無敵時間で通過",
    "lefteight": "ボロスを左に出し、ミサイル8発を残して右側から撃破",
    "slitsalvo": "地下3階で壁の隙間から爆弾を早く起動し、残弾21発を維持",
    "carryfinal": "ボロス最終形態でミサイルの発射を早め、ネメシスで撃破",
    "reservelast": "地下1階でミサイル2発を温存し、第一形態を早く倒して完走",
    "stockfinish": "地下1階でミサイル3発を温存し、ボロス第二形態と最終形態を短縮",
    "driftcap": "地下1階で落下中に右へ加速し、経験値を回収して6tick短縮",
    "driftboost": "横噴射を延ばして会話を早め、1tick短縮",
    "driftsync": "会話開始に後続の入力を合わせ、さらに8tick短縮",
    "driftearly": "上噴射を短くして会話を6tick早く開始",
    "driftlate": "横噴射25更新の後に上噴射12更新で会話を4tick短縮",
    "highjoin": "地下3階の小さな足場で燃料を回復し、最初の爆弾を21tick早く起動",
    "sprinttrim": "ボロス入室直後のジャンプを低くし、会話までを8tick短縮",
    "shelfarm": "地下3階で棘の被弾後にミサイルへ持ち替え、奥の爆弾を早く起動",
    "bypassrope": "地下1階でライフカプセルを省き、足場の端から右へ噴射してHP3で完走",
    "bypassdouble": "地下1階で着地の前後に1更新ずつ下噴射し、HP3で完走",
    "phasecontrol": "ボロス第二形態を早く撃破し、待機中に追加射撃しない対照",
    "phaseshot": "ボロス最終形態を待つ間に上向きに3回撃ち、ミサイルを連射",
    "gatefinal": "地下3階の爆弾を早め、ボロス最終形態にミサイル8発を残す",
    "gatefour": "ヘヴィプレスで持ち替えを4回減らし、最終形態に9発を残す",
    "seamboost": "地下3階の下段で爆発直後に左へ再噴射",
    "seamjoin": "会話終了後も噴射を維持して回復地点へ先行",
    "seamfall": "ヘヴィプレス撃破に合わせて退避を1更新早めて落下",
    "seamdoor": "ボロス前の会話終了直後にジャンプして扉に6更新早く入る",
    "blastland": "ボロス最終形態の弱点の横に先回りしてミサイル9発を連射",
    "blastpress": "ヘヴィプレス前の左噴射を26更新延長",
    "blastjump": "ヘヴィプレス前で離陸を早めて燃料50を使い切る",
    "blastwall": "着地直前に4更新だけ左噴射してから燃料を全回復",
    "blastshot": "ヘヴィプレス戦前に上撃ち4回を加え、撃破直後から退避を調整",
    "rockrise": "地下2階の着地後のジャンプを伸ばし横噴射を前倒し",
    "keyboard": "既定のキーボード配置で回復中の不要な連射を解除",
    "dashfinal": "ボロス第一形態を右へ誘導して最終形態で持ち替えを遅らせる",
    "dashcarry": "第一形態撃破後の上射撃で最終形態の連射を維持",
    "dashbridge": "ボロス第一形態の噴射を変え残りHP3で同タイム",
    "speedburst": "回転足場の側面で押し出されてから上噴射で右目へ着地",
    "speedempty": "回転足場から上昇してミサイルを使い切るまで持ち替えを遅らせた走行",
    "relaywait": "落下中に経験値を拾い、爆弾を2個早く起動",
    "relaypress": "ヘヴィプレス戦で跳躍を早め、終盤の持ち替えを削減",
    "arcstore": "ボロスの部屋でミサイルを撃ち再発射のタイミングを調整",
    "arcpass": "地下3階の爆弾を早く起動し通路から再発射待ちを持ち越す",
    "lidfinish": "第二形態で連続射撃し移行後に緑の悪魔から被弾",
    "lidrest": "最終形態直前に射撃を中断",
    "liddrop": "緑の悪魔からミサイルを補充",
    "lidlast": "ミサイル10発を最終形態で使用",
    "lidburst": "最終形態に持ち物の開閉を挟んで連続射撃",
    "lidpress": "ヘヴィプレスと最終形態で連続射撃",
    "lidtrim": "同じ記録で持ち物の開閉を64回から38回に削減",
    "ledgekeep": "地下3階のブロックに横噴射で着地し速度を維持",
    "detach": "地下1階で噴射中にブースターを外し空中で再装備",
    "detachdoor": "地下2階で横噴射の速度を維持し落石地帯を通過",
    "detachclimb": "地下1階で燃料を温存し上昇後に再噴射",
    "detachdiagonal": "地下1階の階段状の縦穴を斜めに降下",
    "detachshaft": "経験値を集める縦穴で下噴射に切り替え",
    "detachshots": "地下3階で装備解除後の被弾とミサイル2発の時刻を調整",
    "batwalk": "ボロス戦の入口で噴射中に装備を外し上射撃で被弾を調整",
    "pressrise": "ヘヴィプレス戦で早めにジャンプして上噴射",
    "pressfine": "ヘヴィプレス戦でジャンプと噴射の長さを調整",
    "mesadelay": "地下3階の投石の合間にミサイル2発で爆弾を起動",
    "mesawait": "ヘヴィプレス前で射撃を18更新休み撃破を早める",
    "slopeblastpress": "爆発前に跳び、被弾直後に左へ噴射して斜面に着地",
    "delaygate": "横864pxの爆弾前で待機を10更新短縮",
    "capslink": "地下1階で下噴射して経験値カプセルへ接近",
    "elbowshelf": "曲がり角で下左下と噴射し縦穴出口で燃料を節約",
    "firstfinish": "ボロス第一形態で交互射撃を早めて回転する目を下撃ち",
    "plungelink": "落下中にカプセルを下撃ちして右へ噴射",
    "plungefast": "下撃ちを早めて縦穴で経験値を維持",
    "presscurlylink": "降下中のカーリーにヘヴィプレスを撃たせる",
    "pressreverse": "ヘヴィプレスに密着してカーリーで2連射",
    "balloslast": "ボロス第一形態で下撃ちを2回入れ最終形態前に上撃ち",
    "orbitreturn": "左に出したボロスの目を壊し頭上から降りて撃破",
    "exitfall": "地下2階の出口でブースターを外して落下",
    "exitjump": "地下3階の着地直後に跳んで2分切り",
    "trimroute": "ヘヴィプレス前の上噴射を5更新短縮",
    "trimjoin": "上噴射の変更とボロス前の早いジャンプを併用",
    "trimsix": "地下1階からボロス最終形態まで6か所を短縮",
    "twinhammer": "下噴射から爆弾2個を早く起動して縦穴を降下",
    "hammerdrum": "ヘヴィプレス戦で上撃ちと持ち物操作を併用",
    "hammerfloat": "上噴射中にブースターを外して慣性で上昇",
    "hammerreturn": "再装備と武器切替を調整しミサイル1発を温存",
    "gapfall": "左噴射の慣性で棘を越え、宝箱の後の降下を短縮",
    "ledgeexit": "低い天井の下で跳び直して左向きの速度を維持",
    "story5998": "通常進行相当の持ち物と武器順で旧入力を再現",
    "story5941": "通常進行相当の持ち物と武器順で最速入力を再現",
    "centerhold": "地下1階で右噴射後に右入力を延長",
    "story5939": "通常進行相当の武器順で地下1階の短縮を再現",
    "centerxp": "地下3階でミサイルに経験値3を振り替え",
    "story5938": "通常進行相当の武器順で経験値の振り替えを再現",
    "firstcoast": "地下3階の最初の爆弾を早期起動し左噴射から滑空",
    "story5918": "通常進行相当の武器順で爆弾の早期起動を再現",
    "shortexit": "斜面から爆弾を下撃ちしプレス撃破後すぐに跳ぶ",
    "curvejoin": "地下1階の縦穴手前で左噴射から滑空",
    "story5910": "通常進行相当の武器順で縦穴手前の滑空を再現",
    "delayrise": "地下1階の左壁まで再装備を遅らせて右上へ噴射",
    "pairedcoast": "地下3階で爆弾を早く起動して待機を2更新短縮",
    "mesatwin": "地下3階で終盤の2発を調整して待機を3更新短縮",
    "rocksplice": "地下2階で上噴射を1更新に短縮して足場を通過",
    "shaftcross": "地下2階でネメシスで迎撃し出口手前の足場を通過",
    "capsuleturn": "地下1階でミサイルを遅らせて左へ跳ぶ",
    "capsulecoast": "地下1階で下噴射を早めて縦穴への進入を調整",
    "orbitshift": "ボロスの目の回転中に上入力を1更新外し最終戦の位置を調整",
    "blastarcjoin": "爆発直後に左噴射を解除し慣性で斜面へ移動",
    "blastarcfast": "左噴射の時間を短縮して下噴射の位置を調整",
    "blastarcdoor": "ネメシスの射撃を休みヘヴィプレス後の扉に同期",
    "pressapproach": "ヘヴィプレス直前の左上射撃を左下に変更",
    "splashstep": "回転する目にミサイルを追加し、棘の被弾後のジャンプを前倒し",
    "splashland": "回転する最後の目の前で一瞬左を向き射撃を1更新ずらす",
    "stairgate": "ボロス前の通路で着地直後に跳び直して減速を抑える",
    "butelink": "地下3階で連射を休んで爆弾2個を早く起動しプレス撃破後に同期",
    "ridgepair": "地下3階の着地前に左噴射し射撃を2回省く",
    "ridgepulse": "地下1階の入口で2更新だけ下噴射し落下を加速",
    "archammo": "地下3階で左噴射を早め斜面からの下撃ちで爆弾を早期起動",
    "archfollow": "ミサイルへの切替を早め最後の爆弾への射撃を調整",
    "archpixel": "左入力を空中で1更新離して棘の先の壁での減速を回避",
    "dropshot": "爆風を無敵時間で抜けて上撃ちを追加しヘヴィプレス撃破を前倒し",
    "dropcenter": "ヘヴィプレスの落下後に出口の真上で下噴射",
    "mesapress": "地下3階でメサとの衝突を避け爆弾を早期起動",
    "mesatandem": "退避と最後の2射を調整してヘヴィプレス戦へ早く進入",
    "presscouple": "ヘヴィプレス戦で下撃ち2回を加えてカーリーの射撃を上に向ける",
    "presstriple": "下撃ち3回でヘヴィプレス撃破と退避を早める",
    "presschain4": "下撃ち4回でヘヴィプレス撃破を早める",
    "presschain5": "下撃ち5回でヘヴィプレス撃破を早める",
    "presschain6": "下撃ち6回でヘヴィプレス撃破を早める",
    "pressstock": "下撃ち6回と射撃休止後にミサイルを2更新選択",
    "crownpause": "第一形態の横撃ちと撃破後の射撃休止で被弾位置を維持",
    "crownfour": "第一形態で開閉20回を加え回転する目への下撃ちを調整",
    "crownshort": "第一形態の開閉を6回に減らして同タイムを維持",
    "shaftrejoin": "地下1階で右噴射を1更新だけ使い空中で経験値を回収",
    "ridgecover": "地下3階で着地直前に持ち物を開き最初の接地更新で跳ぶ",
    "pulsefinish": "ボロス第2形態でミサイルを1発増やし回転する目に左撃ち",
    "driftjoin": "地下2階でブースターを外して落石を320px移動",
    "driftbrake": "着地直後の左入力で落石をかわしHP40を維持",
    "flarecoast": "最後の爆弾の直後に左噴射して燃料切れ前に装備解除",
    "flareland": "ブースターを戻すときも左を押して横速度を維持",
    "flarerest": "ヘヴィプレス開戦直後の右入力で射撃位置を調整",
    "flareup": "乱数329030で床からボロスの目を撃って完走",
    "salvostop": "斜面で右に移動して爆弾を早く起動し最終形態で弾切れ",
    "salvosave": "ボロス第1形態の照準変更で第3形態でミサイルを回収",
    "arcfinish": "ヘヴィプレスで下撃ちの時刻を2回変更",
    "orbitfinishjet": "上噴射から右噴射で回転する目を破壊",
    "crownstreamburst": "第2形態撃破直後に水平射撃を追加",
    "crownstreamtail": "最後の持ち物画面の開閉を4回追加",
    "crowntailfinish": "回転する目の前でスネークに経験値を配分",
    "mesahoverfinish": "メサとの接触で先行しヘヴィプレスを無傷で撃破",
    "mesahoverfast": "ヘヴィプレスからの退避を5更新早める",
    "curlypulse": "地下1階で燃料補給を省いて空中で8回着脱",
    "curlyseven": "地下1階で初回噴射を延ばして着脱を7回に削減",
    "curlyfinish": "ボロス第2形態で連射しグリーンデビルからHP2回復",
    "volleyfinish": "地下3階の弾道を保ち最終形態でミサイル8発使用",
    "ninefinish": "通路の射撃を省き最終形態でミサイル9発使用",
    "stepfinish": "封印の間の手前で着地に合わせて持ち物画面を開く",
    "walkfinish": "封印の間で着地と同時に跳び会話後の歩きを変更",
    "pairfinish": "地下1階で跳びながら経験値を回収し縦穴の射撃を遅らせる",
    "gazeend": "回転する目を早く倒しスネークの上射撃で弾道を調整",
    "orderend": "ボロス第2形態でミサイルを2発多く使い最終形態の着地位置を調整",
    "dropend": "地下3階の最後の爆弾の手前で噴射を遅らせて低く通過",
    "wallpass": "地下3階の壁際の噴射とヘヴィプレス撃破後の折り返しを調整",
    "wallend": "ヘヴィプレス上昇中の持ち替えと撃破後の右移動を短縮",
    "landend": "ボロス最終形態前のスネークの射撃数と着地位置を調整",
    "coverend": "地下3階で弾薬を回収し、ヘヴィプレス開戦時の雷を抑える",
    "exitend": "地下3階のメサの前で下噴射し、奥の爆弾を早く起動",
    "exitfour": "手前の爆弾へのミサイルを早めて爆風を回避",
    "exitfast": "爆弾の前での停止を短縮し、最後の壁の前で噴射を調整",
    "lipstep": "地下1階で下噴射を1更新前倒し",
    "lipend": "地下1階で右噴射を延ばして下噴射を2更新前倒し",
    "lipturn": "縦穴で横移動しながら経験値を回収",
    "lipfast": "地下1階で持ち物画面を2回挟んで噴射方向を変更",
    "bendpass": "地下1階で左へ飛びながら右を押し、壁の減速を回避",
    "ledgepass": "地下2階で落石の出現位置と高さを調整",
    "ledgefast": "地下2階の入口で噴射を前倒しし、出口の床を回避",
    "presselbow": "ヘヴィプレス直下で下・左・下に噴射",
    "hallcoast": "封印の間の扉手前でブースターを外して減速を回避",
    "hallrise": "通路の入口でジャンプを1更新前倒し",
    "presscrossfire": "ヘヴィプレス戦の持ち替え中に下撃ちを追加",
    "pressbute": "ヘヴィプレスを早く倒し、降下中に右のビュートを撃破",
    "pressglide": "ヘヴィプレス戦で空中噴射を遅らせ、次の噴射を短縮",
    "turnearly": "地下1階の会話前後で噴射を切り替え、経験値41を維持",
}


def build():
    folder = Path(".local/録画")
    folder.mkdir(exist_ok=True)
    playlist = ["#EXTM3U"]
    table = [
        "# 血塗られた聖域の通し録画",
        "",
        "記録は290カウンターの値。動画には会話や演出も含む。すべて無音、50fps。下の時刻は全編動画内の開始位置。",
        "",
    ]
    for i, (name, title) in enumerate(labels.items(), 1):
        if i in (1, 3, 15):
            table.extend(
                [
                    "## "
                    + {
                        1: "落石なし・参考用",
                        3: "落石あり・ミサイル10発",
                        15: "落石あり・ミサイル30発",
                    }[i],
                    "",
                    "|録画|記録|地下2階|地下3階|ヘヴィプレス|ボロス|最終形態|撃破時HP|",
                    "|---|---:|---:|---:|---:|---:|---:|---:|",
                ]
            )
        data = json.loads(Path(name + ".json").read_text())
        file = data["file"]
        movie = Path(".local", file + ".mp4")
        keys = encode(Path(file).read_text())
        assert hashlib.sha256(keys).hexdigest() == data["input_sha256"], name
        assert (
            hashlib.sha256(movie.with_suffix(".movie.trace").read_bytes()).hexdigest()
            == data["trace_sha256"]
        ), name
        meta = json.loads(
            subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_streams", "-of", "json", movie]
            )
        )
        (stream,) = meta["streams"]
        assert stream["codec_type"] == "video" and stream["avg_frame_rate"] == "50/1"
        assert int(stream["nb_frames"]) == len(keys) // 2, (
            name,
            stream["nb_frames"],
            len(keys) // 2,
        )
        mins, rest = divmod(data["ticks"], 3000)
        score = f"{mins}分{rest / 50:05.2f}秒"
        label = f"{i:02d}_{score}_{title}"
        out = folder / (label + ".mp4")
        if not out.exists():
            out.hardlink_to(movie)
        assert out.samefile(movie)
        playlist.extend([f"#EXTINF:{stream['duration']},{label}", out.name])
        marks = []
        for split in ["hell2", "hell3", "heavy_press", "ballos", "final"]:
            m, s = divmod(data["splits"][split][0] // 50, 60)
            marks.append(f"{m}:{s:02d}")
        short = movie.with_suffix(".repeat.mp4")
        link = f"[{i:02d} {title}]({out.name})"
        if short.exists():
            link += f" [再挑戦時の語りのみ省略](../{short.name})"
        table.append(
            "|".join(
                [
                    "",
                    link,
                    score,
                    *marks,
                    str(data["splits"]["defeated"][2]),
                    "",
                ]
            )
        )
        print(label, stream["nb_frames"])
        if i in (2, 14):
            table.append("")
    (folder / "一覧.md").write_text("\n".join(table) + "\n")
    (folder / "連続再生.m3u8").write_text("\n".join(playlist) + "\n")


if __name__ == "__main__":
    build()
