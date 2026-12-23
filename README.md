# pj-kahmul

AIはゲームのコードを読んで、普通の操作だけで起こせるグリッチを見つけられるか？

AIが判定処理から仮説を立て、入力を1更新ずつ変えて試す。うまくいった操作と失敗した操作を比べ、最後にゲーム本体を変更せずに再現できるか確認する。

プロジェクト名は『DARK SOULS』で数々のグリッチを発見したKahmulさんにちなんでいる。

## 最初の実験 · Only

**二段ジャンプを覚える前に、トゲの上でさらに2回跳べた。** 足元の床を探す判定が、トゲに触れて死ぬ判定より先に成立する。2回のうち片方でも入力を1更新ずらすと、同じ経路ではトゲに当たった。

[スロー解説](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/Air.mp4) · [出口を先に使う比較動画](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/Skip.mp4) · [未改変版の通し再生](https://github.com/tmokmss/pj-kahmul/releases/download/only-experiment/external.mp4)

[実験レポート](reports/only.md)には、出口を操作した後に鍵を取る方法、トゲ壁でダッシュが回復する条件、5経路の計測結果をまとめた。人が試すなら、入口で一度止まれる第4面の鍵が候補になる。トゲ越えは2回の跳び直しに精密な操作が必要なため、今回の経路ではTAS向けと判断した。

## 次のゲームで試す

このリポジトリをCodexで開き、対象ゲームのソースとゴールを指定する。

> $game-glitch-report でこのゲームの移動判定を調べて。通常入力だけで最初の面を短縮できるか、100試行・5分を上限に探して。

|場所|内容|
|---|---|
|[.agents/skills/](.agents/skills/game-glitch-report/SKILL.md)|Codexで使うグリッチ探索と検証の手順|
|[reports/](reports/)|仮説、成功と失敗の条件、計測結果|
|[games/](games/)|ゲーム別の入力列、計測と再生のコード。ゲーム本体は配布元から取得する|
