/-
  四つの換算表の強さが出会う点（「進化は計算機」番外編 66）
-/
import Mathlib

namespace Meet

/-- 重力の強さ (E/M)² が α になる E は M √α：E = M √α なら (E/M)² = α -/
theorem crossing (M α : ℝ) (hM : 0 < M) (hα : 0 ≤ α) : (M * Real.sqrt α / M) ^ 2 = α := by
  rw [mul_div_assoc, mul_div_cancel₀ _ hM.ne', Real.sq_sqrt hα]

/-- 1 ループの走り α⁻¹(μ) = α⁻¹(M_Z) − b/(2π)·t は t の 1 次式：二つの線が出会う t は (a₁ − a₂)·2π/(b₁ − b₂) -/
theorem meet_t (a1 a2 b1 b2 : ℝ) (hb : b1 ≠ b2) :
    a1 - b1 / (2 * Real.pi) * ((a1 - a2) * (2 * Real.pi) / (b1 - b2)) =
    a2 - b2 / (2 * Real.pi) * ((a1 - a2) * (2 * Real.pi) / (b1 - b2)) := by
  have hpi : (2 * Real.pi) ≠ 0 := by positivity
  have hb' : b1 - b2 ≠ 0 := sub_ne_zero.mpr hb
  field_simp; ring

end Meet
