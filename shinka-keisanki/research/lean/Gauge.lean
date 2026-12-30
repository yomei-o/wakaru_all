/-
  電磁気力は位相の換算表（「進化は計算機」番外編 62）
-/
import Mathlib

namespace Gauge

/-- マスの位相を付け直しても確率は同じ：‖e^{iα} ψ‖ = ‖ψ‖ -/
theorem relabel_prob (α : ℝ) (ψ : ℂ) : ‖Complex.exp (α * Complex.I) * ψ‖ = ‖ψ‖ := by
  rw [norm_mul, Complex.norm_exp_ofReal_mul_I, one_mul]

/-- 隣への換算（リンク）θᵢⱼ は付け直しで θᵢⱼ + αᵢ − αⱼ に変わるが、四角形を一周した和（磁場）は変わらない -/
theorem plaquette (θ12 θ23 θ34 θ41 α1 α2 α3 α4 : ℝ) :
    (θ12 + α1 - α2) + (θ23 + α2 - α3) + (θ34 + α3 - α4) + (θ41 + α4 - α1) = θ12 + θ23 + θ34 + θ41 := by
  ring

/-- 換算のずれの位相は 2π ごとに同じ：e^{i(Φ + 2π)} = e^{iΦ}（アハラノフ–ボームの周期） -/
theorem ab_period (Φ : ℝ) : Complex.exp ((Φ + 2 * Real.pi) * Complex.I) = Complex.exp (Φ * Complex.I) := by
  rw [add_mul, Complex.exp_add]
  have : Complex.exp (2 * Real.pi * Complex.I) = 1 := by
    have := Complex.exp_two_pi_mul_I; simpa [mul_comm, mul_assoc, mul_left_comm] using this
  push_cast; rw [this, mul_one]

end Gauge
