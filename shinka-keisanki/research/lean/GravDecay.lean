/-
  重い粒子は、自分の重力で崩壊しなくなるか（「進化は計算機」番外編㊾）
-/
import Mathlib

namespace GravDecay

/-- 電荷を持つブラックホールのホーキング温度（G = c = ħ = 1）：
  T = √(M² − Q²) / (2π (M + √(M² − Q²))²)。T ≥ 0 -/
noncomputable def T (M Q : ℝ) : ℝ := Real.sqrt (M ^ 2 - Q ^ 2) / (2 * Real.pi * (M + Real.sqrt (M ^ 2 - Q ^ 2)) ^ 2)

theorem T_nonneg (M Q : ℝ) : 0 ≤ T M Q := by
  unfold T; positivity

/-- 温度が 0 になるのは、電荷が最大（Q² = M²、極限ブラックホール）のときだけ -/
theorem T_zero_iff (M Q : ℝ) (hM : 0 < M) (hQ : Q ^ 2 ≤ M ^ 2) : T M Q = 0 ↔ Q ^ 2 = M ^ 2 := by
  unfold T
  have hden : 0 < 2 * Real.pi * (M + Real.sqrt (M ^ 2 - Q ^ 2)) ^ 2 := by
    have : 0 < M + Real.sqrt (M ^ 2 - Q ^ 2) := by positivity
    positivity
  rw [div_eq_zero_iff, or_iff_left hden.ne', Real.sqrt_eq_zero (by linarith)]
  constructor <;> intro h <;> linarith

/-- 電荷のないとき T = 1/(8π M) -/
theorem T_schwarzschild (M : ℝ) (hM : 0 < M) : T M 0 = 1 / (8 * Real.pi * M) := by
  unfold T
  have : Real.sqrt (M ^ 2 - 0 ^ 2) = M := by simp [Real.sqrt_sq hM.le]
  rw [this]; field_simp; ring

/-- 蒸発の寿命 τ = K M³：質量が 2 倍なら寿命は 8 倍。重いほど長生き、軽いほど速く消える -/
theorem evap_double (K M : ℝ) : K * (2 * M) ^ 3 = 8 * (K * M ^ 3) := by ring

theorem evap_mono (K M₁ M₂ : ℝ) (hK : 0 ≤ K) (h0 : 0 ≤ M₁) (h : M₁ ≤ M₂) : K * M₁ ^ 3 ≤ K * M₂ ^ 3 := by
  gcongr

/-- 時間の遅れ：外から見た寿命 τ/√(1 − x)（x = r_s/r ∈ [0,1)）は、その場の寿命 τ 以上 -/
theorem redshift (τ x : ℝ) (hτ : 0 ≤ τ) (h0 : 0 ≤ x) (h1 : x < 1) : τ ≤ τ / Real.sqrt (1 - x) := by
  have hs : 0 < Real.sqrt (1 - x) := Real.sqrt_pos.mpr (by linarith)
  have hle : Real.sqrt (1 - x) ≤ 1 := by
    rw [Real.sqrt_le_one]; linarith
  rw [le_div_iff₀ hs]; nlinarith

/-- 粒子自身の重力の強さ (m/M_Pl)² が 1 に届くのは、m = M_Pl のときだけ -/
theorem selfgrav_one (m Mp : ℝ) (hm : 0 < m) (hp : 0 < Mp) : (m / Mp) ^ 2 = 1 ↔ m = Mp := by
  have hq : 0 < m / Mp := div_pos hm hp
  constructor
  · intro h
    have h' : m / Mp = 1 := by nlinarith [sq_nonneg (m / Mp - 1)]
    field_simp at h'; linarith
  · intro h; subst h; simp [hp.ne']

end GravDecay
