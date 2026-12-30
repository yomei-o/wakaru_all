/-
  シーソー機構（「進化は計算機」番外編㊲）
  質量行列 [[0, m], [m, M]] の小さい固有値 λ₋ = (M − √(M² + 4m²))/2。
  m²M/(M² + m²) ≤ −λ₋ ≤ m²/M：軽い質量はほぼ m²/M、相対誤差は m²/M² 以下。
-/
import Mathlib

namespace Seesaw

noncomputable def lam (m M : ℝ) : ℝ := (M - Real.sqrt (M ^ 2 + 4 * m ^ 2)) / 2

/-- λ₋ は固有方程式 λ² − Mλ − m² = 0 を満たす。 -/
theorem lam_eig (m M : ℝ) : lam m M ^ 2 - M * lam m M - m ^ 2 = 0 := by
  unfold lam
  have h := Real.sq_sqrt (show (0:ℝ) ≤ M ^ 2 + 4 * m ^ 2 by positivity)
  nlinarith [h]

/-- 有理化：−λ₋ = 2m²/(M + √(M² + 4m²))。 -/
theorem neg_lam (m M : ℝ) (hM : 0 < M) :
    -lam m M = 2 * m ^ 2 / (M + Real.sqrt (M ^ 2 + 4 * m ^ 2)) := by
  unfold lam
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ M ^ 2 + 4 * m ^ 2 by positivity)
  have hpos : 0 < M + Real.sqrt (M ^ 2 + 4 * m ^ 2) := by positivity
  field_simp
  nlinarith [hs]

theorem upper (m M : ℝ) (hM : 0 < M) : -lam m M ≤ m ^ 2 / M := by
  rw [neg_lam m M hM]
  have hle : M ≤ Real.sqrt (M ^ 2 + 4 * m ^ 2) :=
    Real.le_sqrt_of_sq_le (by nlinarith [sq_nonneg m])
  rw [div_le_div_iff₀ (by positivity) hM]
  nlinarith [sq_nonneg m]

theorem lower (m M : ℝ) (hM : 0 < M) : m ^ 2 * M / (M ^ 2 + m ^ 2) ≤ -lam m M := by
  rw [neg_lam m M hM]
  have hle : Real.sqrt (M ^ 2 + 4 * m ^ 2) ≤ M + 2 * m ^ 2 / M := by
    apply Real.sqrt_le_iff.mpr
    refine ⟨by positivity, ?_⟩
    have : (M + 2 * m ^ 2 / M) ^ 2 = M ^ 2 + 4 * m ^ 2 + 4 * m ^ 4 / M ^ 2 := by
      field_simp; ring
    rw [this]; have : 0 ≤ 4 * m ^ 4 / M ^ 2 := by positivity
    linarith
  have hs0 : 0 ≤ Real.sqrt (M ^ 2 + 4 * m ^ 2) := Real.sqrt_nonneg _
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have h2 : Real.sqrt (M ^ 2 + 4 * m ^ 2) * M ≤ M ^ 2 + 2 * m ^ 2 := by
    have := mul_le_mul_of_nonneg_right hle hM.le
    rw [add_mul, div_mul_cancel₀ _ hM.ne'] at this; nlinarith
  nlinarith [sq_nonneg m, mul_le_mul_of_nonneg_left h2 (sq_nonneg m)]

end Seesaw
