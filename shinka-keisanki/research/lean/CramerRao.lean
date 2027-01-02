/-
  不確定性関係は推定の限界から（「進化は計算機」番外編 91）
  離散のクラメール–ラオ：部分積分で Σ (x_i − μ)·p'_i = −1 となる。u_i = (x_i − μ)√p_i、v_i = p'_i/√p_i とおくと
  1 = (Σ u_i v_i)² ≤ (Σ u_i²)(Σ v_i²) = Var·I_F
-/
import Mathlib

namespace CramerRao

/-- コーシー–シュワルツから：Σ u v = 1 なら Var·I = (Σu²)(Σv²) ≥ 1 -/
theorem cr {ι : Type*} (s : Finset ι) (u v : ι → ℝ) (h : ∑ i ∈ s, u i * v i = 1) :
    1 ≤ (∑ i ∈ s, u i ^ 2) * (∑ i ∈ s, v i ^ 2) := by
  have := Finset.sum_mul_sq_le_sq_mul_sq s u v
  rw [h] at this; simpa using this

/-- 実の振幅では ⟨p²⟩ = ħ²·I_F/4。Var·I_F ≥ 1 と合わせて Δx²·Δp² ≥ ħ²/4（ハイゼンベルク） -/
theorem heisenberg (Var I ħ : ℝ) (h : 1 ≤ Var * I) :
    ħ^2 / 4 ≤ Var * (ħ^2 * I / 4) := by
  have : Var * (ħ^2 * I / 4) = (ħ^2 / 4) * (Var * I) := by ring
  rw [this]; nlinarith [sq_nonneg ħ]

/-- ガウス（分散 σ²）では I_F = 1/σ² で等号：Var·I = 1 -/
theorem gauss_equality (σ : ℝ) (hσ : σ ≠ 0) : σ^2 * (1 / σ^2) = 1 := by
  field_simp

/-- 損失 ⟨V⟩ + (ħ²/8m)·I_F で、正則化の強さ ħ²/(8m) を 4 倍にすると（ħ を 2 倍）、調和ポテンシャルの Δx² は 2 倍：
    最小は σ² = ħ/(2√(mk))、ħ に比例 -/
theorem reg_strength (ħ m k : ℝ) (hm : 0 < m) (hk : 0 < k) :
    (2*ħ) / (2 * Real.sqrt (m*k)) = 2 * (ħ / (2 * Real.sqrt (m*k))) := by
  ring

end CramerRao

namespace CramerRao

/-- 学習率の角度 θ：係数 exp(−e^{iθ}·E·t) の大きさは exp(−cos θ·E·t)。θ = 0 で最速に減り（学習）、θ = π/2 で減らない（物理） -/
theorem complex_rate (θ E t : ℝ) :
    ‖Complex.exp (-(Complex.exp (θ * Complex.I)) * E * t)‖ = Real.exp (-(Real.cos θ) * E * t) := by
  rw [Complex.norm_exp]
  congr 1
  rw [Complex.exp_mul_I]
  simp [Complex.mul_re, Complex.cos_ofReal_re, Complex.sin_ofReal_re, ← Complex.ofReal_cos, ← Complex.ofReal_sin]

theorem physics_conserves (E t : ℝ) :
    ‖Complex.exp (-(Complex.exp ((Real.pi/2 : ℝ) * Complex.I)) * E * t)‖ = 1 := by
  rw [complex_rate]; simp [Real.cos_pi_div_two]

end CramerRao
