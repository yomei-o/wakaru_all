/-
  物質が残った理由：レプトジェネシス（「進化は計算機」番外編 81）
-/
import Mathlib

namespace Lepto

/-- 洗い流しの式 dN_BL/dz = −W N_BL の解 N_BL e^(−Wz) は、W > 0 なら減っていく -/
theorem washout (W z₁ z₂ N : ℝ) (hW : 0 < W) (hz : z₁ < z₂) (hN : 0 < N) :
    N * Real.exp (-W * z₂) < N * Real.exp (-W * z₁) := by
  apply mul_lt_mul_of_pos_left _ hN
  apply Real.exp_lt_exp.mpr; nlinarith

/-- デビッドソン–イバラ：ε ≤ c·M なら、必要な ε₀ を出すには M ≥ ε₀/c -/
theorem di_bound (c M ε₀ : ℝ) (hc : 0 < c) (h : ε₀ ≤ c * M) : ε₀ / c ≤ M := by
  rw [div_le_iff₀ hc]; linarith

/-- 必要な非対称：η = 0.0096 × 0.75 × κ × ε を ε について解く（κ > 0） -/
theorem need (η κ : ℝ) (hk : 0 < κ) : 0.0096 * 0.75 * κ * (η / (0.0096 * 0.75 * κ)) = η := by
  field_simp

end Lepto
