# 選択の速度制限の形式証明（「進化は計算機」番外編⑰）

`SpeedLimit.lean`：K 個の独立な試しから任意の重みで選んだとき、揺らぎがサブガウス（σ）なら選ばれた試しの期待値は σ√(2 log K) を超えない（`selection_speed_limit`）。調和トラップの系 `demon_work`（½κA² ≤ kT log K）つき。

検査：
```
lake exe cache get
lake env lean SpeedLimit.lean
```
Lean 4.38.0-rc2、Mathlib v4.38.0-rc2。sorry なし、公理は propext / Classical.choice / Quot.sound のみ。
