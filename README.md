# pj-kahmul

AIはゲームのコードを読んで、普通の操作だけで起こせるグリッチを見つけられるか？

AIが判定処理から仮説を立て、入力を1更新ずつ変えて試す。うまくいった操作と失敗した操作を比べ、実際のゲームエンジンで再現できる条件と、人がプレイ中に使えるかどうかを調べる。

プロジェクト名は『DARK SOULS』で数々のグリッチを発見したKahmulさんにちなんでいる。

## 最初の実験 · Only

**二段ジャンプを覚える前に、トゲの上でさらに2回跳べた。** 足元の床を探す判定が、トゲに触れて死ぬ判定より先に成立する。2回のうち片方でも入力を1更新ずらすと、同じ経路ではトゲに当たった。

[スロー解説](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/Air.mp4) · [出口を先に使う比較動画](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/Skip.mp4) · [未改変版の通し再生](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/external.mp4)

[実験レポート](reports/only.md)には、出口を操作した後に鍵を取る方法、トゲ壁でダッシュが回復する条件、5経路の計測結果をまとめた。人が試すなら、入口で一度止まれる第4面の鍵が候補になる。トゲ越えは2回の跳び直しに精密な操作が必要なため、今回の経路ではTAS向けと判断した。

## 2つ目の実験 · 洞窟物語「血塗られた聖域」

**通常の操作だけでボロスを倒し、ゲーム内タイム1分54.98秒を記録した。** 封印の間の扉の手前では、右噴射をやめると横速度が半分になる。噴射中にブースターを外すと、勢いを保ったまま扉まで進めた。

[実験レポート](reports/sanctuary.md) · [再現手順](games/sanctuary/README.md) · [通し入力](games/sanctuary/turnearly.txt) · [通常進行相当のセーブでの検証](reports/sanctuary-start.md)

落石ありのdoukutsu-rs計測版で乱数シードを12345に固定し、高速再生3回と通常速度1回で同じ記録を確認した。[別の64シードで同じ入力を再生](games/sanctuary/turnearlycheck.json)すると、全て地下2階で死亡した。さらに別の64シードで[落石に応じて操作を変える](games/sanctuary/turnadapt.json)と、53回は地下3階に進めたものの、完走はなかった。

## 次のゲームで試す

このリポジトリをCodexで開き、対象ゲームのソースとゴールを指定する。

> $game-glitch-report でこのゲームの移動判定を調べて。通常入力だけで最初の面を短縮できるか、100試行・5分を上限に探して。

|場所|内容|
|---|---|
|[.agents/skills/](.agents/skills/game-glitch-report/SKILL.md)|Codexで使うグリッチ探索と検証の手順|
|[reports/](reports/)|仮説、成功と失敗の条件、計測結果|
|[games/](games/)|ゲーム別の入力列、計測と再生のコード。ゲーム本体は配布元から取得する|
