/-
  重い粒子どうしは出会えない（「進化は計算機」番外編㊿）
-/
import Mathlib

namespace Freeze

/-- 熱平衡での速さ v = √(3T/m)：重いほど遅い -/
theorem slower (T m₁ m₂ : ℝ) (hT : 0 ≤ T) (h1 : 0 < m₁) (h : m₁ ≤ m₂) :
    Real.sqrt (3 * T / m₂) ≤ Real.sqrt (3 * T / m₁) := by
  apply Real.sqrt_le_sqrt
  exact div_le_div_of_nonneg_left (by linarith) h1 h

/-- 凍結：残る数 Y ∝ 1/(m ⟨σv⟩)、量 Ω ∝ m Y。質量が打ち消して Ω ∝ 1/⟨σv⟩ -/
theorem omega_sv (A B m sv : ℝ) (hm : m ≠ 0) (hs : sv ≠ 0) :
    A * m * (B / (m * sv)) = A * B / sv := by
  field_simp

/-- ユニタリティ：⟨σv⟩ ≤ C/m² なら Ω ≥ (AB/C) m²。重いほど消えきれずに多く残る -/
theorem unitarity (A B C m sv : ℝ) (hAB : 0 ≤ A * B) (hC : 0 < C) (hm : 0 < m) (hs : 0 < sv)
    (hu : sv ≤ C / m ^ 2) : A * B / C * m ^ 2 ≤ A * B / sv := by
  have hm2 : 0 < m ^ 2 := by positivity
  rw [le_div_iff₀ hs]
  have : sv * m ^ 2 ≤ C := by rwa [le_div_iff₀ hm2] at hu
  calc A * B / C * m ^ 2 * sv = A * B / C * (sv * m ^ 2) := by ring
    _ ≤ A * B / C * C := by gcongr
    _ = A * B := by field_simp

/-- したがって Ω ≤ Ω_obs を満たすには m² ≤ Ω_obs C / (AB)：暗黒物質の質量の上限 -/
theorem mass_bound (A B C m sv Ωobs : ℝ) (hAB : 0 < A * B) (hC : 0 < C) (hm : 0 < m) (hs : 0 < sv)
    (hu : sv ≤ C / m ^ 2) (hobs : A * B / sv ≤ Ωobs) : m ^ 2 ≤ Ωobs * C / (A * B) := by
  have h := le_trans (unitarity A B C m sv hAB.le hC hm hs hu) hobs
  rw [le_div_iff₀ hAB]
  have : A * B / C * m ^ 2 * C = m ^ 2 * (A * B) := by field_simp
  nlinarith [mul_le_mul_of_nonneg_right h hC.le]

end Freeze
