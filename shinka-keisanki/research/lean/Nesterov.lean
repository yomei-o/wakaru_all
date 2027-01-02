/-
  宇宙の膨張はネステロフ法の摩擦か（「進化は計算機」番外編 86）
  x'' + (r/t) x' + f'(x) = 0。a ∝ t^p の宇宙の場の方程式では r = 3p。
  リャプノフ関数 ℰ = 2t²(f − f*)/(r−1) + (r−1)(x + t v/(r−1) − x*)²
-/
import Mathlib

namespace Nesterov

/-- ℰ の時間微分（a = x'' = −(r/t) v − g を代入）は (4t/(r−1))F − 2t·g·(x − x*) に等しい -/
theorem dE (t r x v xs F g : ℝ) (ht : t ≠ 0) (hr : r - 1 ≠ 0) :
    let a := -(r / t) * v - g
    (4 * t / (r - 1)) * F + (2 * t^2 / (r - 1)) * g * v
      + 2 * (r - 1) * (x + t * v / (r - 1) - xs) * (v + (v + t * a) / (r - 1))
      = (4 * t / (r - 1)) * F - 2 * t * g * (x - xs) := by
  simp only
  field_simp
  ring

/-- 凸性 g(x − x*) ≥ F = f − f* があれば、dℰ/dt ≤ 2t(3 − r)/(r − 1)·F。r ≥ 3 なら ≤ 0 -/
theorem critical (t r x xs F g : ℝ) (ht : 0 < t) (hr : 3 ≤ r) (hF : 0 ≤ F)
    (hconv : F ≤ g * (x - xs)) :
    (4 * t / (r - 1)) * F - 2 * t * g * (x - xs) ≤ 0 := by
  have h1 : 0 < r - 1 := by linarith
  have h2 : 4 * t / (r - 1) ≤ 2 * t := by
    rw [div_le_iff₀ h1]; nlinarith
  nlinarith [mul_le_mul_of_nonneg_right h2 hF]

/-- a ∝ t^p なら H = p/t、摩擦 3H = 3p/t。臨界 r = 3 は p = 1（c·t=一定、a ∝ t）-/
theorem crit_p (p : ℝ) : 3 * p = 3 ↔ p = 1 := by constructor <;> intro h <;> linarith

end Nesterov
