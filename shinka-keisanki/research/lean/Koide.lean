/-
  小出の関係式（「進化は計算機」番外編 79）
  x, y, z = √m。Q = (x² + y² + z²)/(x + y + z)²
-/
import Mathlib

namespace Koide

/-- Q は 1/3 以上（3 つが等しいとき最小）：3(x² + y² + z²) ≥ (x + y + z)² -/
theorem lower (x y z : ℝ) : (x + y + z) ^ 2 ≤ 3 * (x ^ 2 + y ^ 2 + z ^ 2) := by
  nlinarith [sq_nonneg (x - y), sq_nonneg (y - z), sq_nonneg (x - z)]

/-- Q は 1 以下（負でない x, y, z）：x² + y² + z² ≤ (x + y + z)² -/
theorem upper (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    x ^ 2 + y ^ 2 + z ^ 2 ≤ (x + y + z) ^ 2 := by
  nlinarith [mul_nonneg hx hy, mul_nonneg hy hz, mul_nonneg hx hz]

/-- Q = 2/3 ⇔ (√m) と (1,1,1) のなす角の cos² が 1/2（45°）：cos²θ = (x+y+z)²/(3(x²+y²+z²)) -/
theorem fortyfive (s n : ℝ) (hs : 0 < s) (hn : 0 < n) : n / s ^ 2 = 2 / 3 ↔ s ^ 2 / (3 * n) = 1 / 2 := by
  rw [div_eq_div_iff (by positivity) (by norm_num), div_eq_div_iff (by positivity) (by norm_num)]
  constructor <;> intro h <;> linarith

end Koide
