# 選択の速度制限の形式証明（「進化は計算機」番外編⑰）

`SpeedLimit.lean`：K 個の独立な試しから任意の重みで選んだとき、揺らぎがサブガウス（σ）なら選ばれた試しの期待値は σ√(2 log K) を超えない（`selection_speed_limit`）。調和トラップの系 `demon_work`（½κA² ≤ kT log K）つき。

検査：
```
lake exe cache get
lake env lean SpeedLimit.lean
```
Lean 4.38.0-rc2、Mathlib v4.38.0-rc2。sorry なし、公理は propext / Classical.choice / Quot.sound のみ。

## 番外編⑲で追加
- `SpeedLimitGauss.lean`：測度論の上の連続版。ドンスカー–ヴァラダン、ガウス N(0,v) で ∫x dμ ≤ √(2v D)、μ ≤ K·N(0,v) なら ≤ √(2v log K)（`gaussian_speed_limit_of_le_smul`）。
- `HeatMode.lean`：ガウス平滑化はフーリエ成分を e^{-k²σ²/2} 倍する（`smooth_mode`、`smooth_cos`）。

検査：`lake env lean SpeedLimitGauss.lean`、`lake env lean HeatMode.lean`
