/-
  陽子崩壊の寿命の目安（「進化は計算機」番外編㊱）
  次元 6 の X ボソン交換では Γ ∝ α² m_p⁵ / M_X⁴、寿命 τ = K M_X⁴ / α²。
-/
import Mathlib

namespace Proton

/-- 寿命の目安 τ = K M⁴ / α²。 -/
noncomputable def tau (K M α : ℝ) : ℝ := K * M ^ 4 / α ^ 2

/-- M を c 倍すると寿命は c⁴ 倍（2 倍なら 16 倍）。 -/
theorem tau_scale (K M α c : ℝ) : tau K (c * M) α = c ^ 4 * tau K M α := by
  unfold tau; ring

theorem tau_double (K M α : ℝ) : tau K (2 * M) α = 16 * tau K M α := by
  rw [tau_scale]; norm_num

/-- 重い X ほど長生き（K, α > 0、0 ≤ M₁ ≤ M₂）。 -/
theorem tau_mono (K M₁ M₂ α : ℝ) (hK : 0 < K) (hα : α ≠ 0) (h0 : 0 ≤ M₁) (h : M₁ ≤ M₂) :
    tau K M₁ α ≤ tau K M₂ α := by
  unfold tau
  have : M₁ ^ 4 ≤ M₂ ^ 4 := pow_le_pow_left₀ h0 h 4
  have hα2 : 0 < α ^ 2 := by positivity
  gcongr

/-- 実験の感度 T に届く ⇔ M⁴ ≤ T α² / K。 -/
theorem reach_iff (K M α T : ℝ) (hK : 0 < K) (hα : α ≠ 0) :
    tau K M α ≤ T ↔ M ^ 4 ≤ T * α ^ 2 / K := by
  unfold tau
  have hα2 : 0 < α ^ 2 := by positivity
  rw [div_le_iff₀ hα2, le_div_iff₀ hK]
  constructor <;> intro h <;> linarith

end Proton
