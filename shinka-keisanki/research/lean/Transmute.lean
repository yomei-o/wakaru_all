/-
  次元転移：陽子の質量は結合の逆数の指数で決まる（「進化は計算機」番外編 74）
  α⁻¹(μ) = a − (b/2π)·ln(μ/M)、b < 0（強い力は低いエネルギーで強くなる）
-/
import Mathlib

namespace Transmute

/-- α⁻¹ が 1 になる ln(μ/M) は 2π(1 − a)/(−b) -/
theorem hits_one (a b : ℝ) (hb : b < 0) :
    a - b / (2 * Real.pi) * (2 * Real.pi * (1 - a) / (-b)) = 1 := by
  have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
  have hb' : b ≠ 0 := hb.ne
  field_simp
  ring

/-- α_G⁻¹ を 1 増やすと、その点のエネルギーは e^(−2π/(−b)) 倍になる -/
theorem shift (a b : ℝ) :
    Real.exp (2 * Real.pi * (1 - (a + 1)) / (-b)) =
      Real.exp (2 * Real.pi * (1 - a) / (-b)) * Real.exp (-(2 * Real.pi) / (-b)) := by
  rw [← Real.exp_add]; congr 1; ring

/-- 指数の効き方：e^(−44) は 10⁻¹⁹ より小さい（2.71⁴⁴ > 10¹⁹、e > 2.71） -/
theorem tiny : (10:ℝ) ^ 19 < 2.71 ^ 44 := by norm_num

end Transmute
