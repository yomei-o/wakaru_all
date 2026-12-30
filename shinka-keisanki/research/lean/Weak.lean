/-
  弱い力：既定値（ヒッグス）が入ると届く距離が短くなる（「進化は計算機」番外編 64）
-/
import Mathlib

namespace Weak

/-- m_W = g v/2、m_Z = √(g² + g′²) v/2、cos θ_W = g/√(g² + g′²) なら m_Z cos θ_W = m_W -/
theorem mz_cos (g g' v : ℝ) (hg : 0 < g ^ 2 + g' ^ 2) :
    Real.sqrt (g ^ 2 + g' ^ 2) * v / 2 * (g / Real.sqrt (g ^ 2 + g' ^ 2)) = g * v / 2 := by
  have hs : Real.sqrt (g ^ 2 + g' ^ 2) ≠ 0 := (Real.sqrt_pos.mpr hg).ne'
  field_simp

/-- 電荷 e = g g′/√(g² + g′²) は g sin θ_W（sin θ_W = g′/√(g² + g′²)） -/
theorem charge (g g' : ℝ) : g * g' / Real.sqrt (g ^ 2 + g' ^ 2) = g * (g' / Real.sqrt (g ^ 2 + g' ^ 2)) := by
  ring

/-- 届き方：運動量 q での弱い力の強さ α/(q² + m²) は、電磁気の α/q² より必ず小さい（m ≠ 0） -/
theorem weaker (α q m : ℝ) (hα : 0 < α) (hq : q ≠ 0) (hm : m ≠ 0) : α / (q ^ 2 + m ^ 2) < α / q ^ 2 := by
  have hq2 : 0 < q ^ 2 := by positivity
  have hm2 : 0 < m ^ 2 := by positivity
  exact div_lt_div_of_pos_left hα hq2 (by linarith)

/-- しかし q が大きいと差は消える：q²/(q² + m²) = 1 − m²/(q² + m²) -/
theorem catch_up (q m : ℝ) (h : 0 < q ^ 2 + m ^ 2) : q ^ 2 / (q ^ 2 + m ^ 2) = 1 - m ^ 2 / (q ^ 2 + m ^ 2) := by
  field_simp; ring

end Weak
