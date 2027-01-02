/-
  なぜ確率は振幅の 2 乗か（「進化は計算機」番外編 102）
-/
import Mathlib

namespace Born

/-- 回転（ユニタリの最小の部品）は 2 乗の和を保つ -/
theorem rot_preserves_sq (θ a b : ℝ) :
    (Real.cos θ * a - Real.sin θ * b)^2 + (Real.sin θ * a + Real.cos θ * b)^2 = a^2 + b^2 := by
  have h := Real.sin_sq_add_cos_sq θ
  nlinarith [h]

/-- 1 乗の和は保たない：45° の回転で (1, 0) → (√2/2, √2/2)、和は 1 → √2 -/
theorem rot_breaks_abs :
    |Real.cos (Real.pi/4) * 1 - Real.sin (Real.pi/4) * 0| + |Real.sin (Real.pi/4) * 1 + Real.cos (Real.pi/4) * 0|
      = Real.sqrt 2 := by
  simp [Real.cos_pi_div_four, Real.sin_pi_div_four]
  rw [abs_of_pos (by positivity)]; ring

theorem sqrt2_ne_one : Real.sqrt 2 ≠ 1 := by
  intro h; have := Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num); rw [h] at this; norm_num at this

/-- 4 乗の和も保たない：45° で 1 → 1/2 -/
theorem rot_breaks_fourth :
    (Real.cos (Real.pi/4))^4 + (Real.sin (Real.pi/4))^4 = 1/2 := by
  rw [Real.cos_pi_div_four, Real.sin_pi_div_four]
  have h : (Real.sqrt 2)^2 = 2 := Real.sq_sqrt (by norm_num)
  have h4 : (Real.sqrt 2)^4 = 4 := by nlinarith [h]
  field_simp; nlinarith [h4]

end Born
