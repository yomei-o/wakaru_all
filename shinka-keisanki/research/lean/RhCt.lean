/-
  c·t=一定 を膨張の法則として読む（「進化は計算機」番外編 106）
  平坦な R_h = ct：D = (c/H0) ln(1+z)。空っぽのミルン：D = (c/H0) sinh(ln(1+z))。
-/
import Mathlib

namespace RhCt

/-- ミルン宇宙の距離の閉じた形：sinh(ln(1+z)) = z(2+z)/(2(1+z)) -/
theorem milne (z : ℝ) (hz : 0 ≤ z) :
    Real.sinh (Real.log (1 + z)) = z * (2 + z) / (2 * (1 + z)) := by
  have h1 : 0 < 1 + z := by linarith
  rw [Real.sinh_eq, Real.exp_neg, Real.exp_log h1]
  field_simp
  ring

/-- 同じ H0 で、平坦な R_h = ct の距離はミルンより短い（超新星は明るく見える） -/
theorem rhct_le_milne (z : ℝ) (hz : 0 ≤ z) :
    Real.log (1 + z) ≤ z * (2 + z) / (2 * (1 + z)) := by
  rw [← milne z hz]
  exact Real.self_le_sinh_iff.mpr (Real.log_nonneg (by linarith))

/-- a ∝ t なら H = 1/t で、t·H = 1（c·t=一定 の宇宙では年齢とハッブル時間が一致） -/
theorem tH_one (t : ℝ) (ht : 0 < t) : t * (1 / t) = 1 := by
  field_simp

end RhCt
