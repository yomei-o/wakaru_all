/-
  決まりを仮定せず、有限の計算資源から作り直す（「進化は計算機」番外編 56）
-/
import Mathlib

namespace Budget

/-- 2 乗の和の予算 r² + v² = 1（r ≥ 0）なら、内部の時計の進みは r = √(1 − v²)（特殊相対論の時間の遅れ） -/
theorem quad_budget (r v : ℝ) (hr : 0 ≤ r) (h : r ^ 2 + v ^ 2 = 1) : r = Real.sqrt (1 - v ^ 2) := by
  rw [← h]; simp [Real.sqrt_sq hr]

/-- 足し算の予算 1 − v は、2 乗の和の予算 √(1 − v²) より必ず小さい（0 < v < 1）：二つは実験で区別できる -/
theorem linear_lt_quad (v : ℝ) (h0 : 0 < v) (h1 : v < 1) : 1 - v < Real.sqrt (1 - v ^ 2) := by
  apply Real.lt_sqrt_of_sq_lt; nlinarith

/-- 量子ウォークの群速度は 1 を超えない：cos²m · sin²k ≤ 1 − cos²m · cos²k（= sin²ω） -/
theorem group_le_one (m k : ℝ) :
    Real.cos m ^ 2 * Real.sin k ^ 2 ≤ 1 - Real.cos m ^ 2 * Real.cos k ^ 2 := by
  have h1 := Real.sin_sq_add_cos_sq k
  have h2 : Real.cos m ^ 2 ≤ 1 := by nlinarith [Real.sin_sq_add_cos_sq m, sq_nonneg (Real.sin m)]
  nlinarith

/-- 質量 0 なら分散関係 cos ω = cos m · cos k は cos ω = cos k：光は波長によらず同じ速さ -/
theorem massless (k : ℝ) : Real.cos 0 * Real.cos k = Real.cos k := by simp

end Budget
