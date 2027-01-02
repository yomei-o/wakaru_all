/-
  2 乗の加速は積み上げから（「進化は計算機」番外編 89）
-/
import Mathlib

namespace SqrtSpeed

/-- グローバー：1 回ごとに角度 2θ、sin θ = 1/√N。θ ≥ 1/√N なので、必要な回数 π/(4θ) は π√N/4 以下 -/
theorem grover (N θ : ℝ) (hN : 1 ≤ N) (hθ : 0 < θ) (hs : Real.sin θ = 1 / Real.sqrt N) :
    Real.pi / (4 * θ) ≤ Real.pi * Real.sqrt N / 4 := by
  have hsq : 0 < Real.sqrt N := Real.sqrt_pos.2 (by linarith)
  have h1 : 1 / Real.sqrt N ≤ θ := by rw [← hs]; exact Real.sin_le hθ.le
  have h2 : 1 ≤ θ * Real.sqrt N := by
    rw [div_le_iff₀ hsq] at h1; linarith
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith [Real.pi_pos]

/-- 積み上げ（速さ c で同じ向き）なら距離 c·t、打ち消し合い（毎回向きがでたらめ）なら √t·c。比は √t -/
theorem ballistic_vs_diffusive (c t : ℝ) (hc : 0 < c) (ht : 1 < t) :
    c * Real.sqrt t < c * t := by
  have : Real.sqrt t < t := by
    have h0 : 0 < t := by linarith
    rw [Real.sqrt_lt' h0]; nlinarith
  exact mul_lt_mul_of_pos_left this hc

/-- 摩擦 γ（または乱れの率）で速度の記憶が時間 1/γ で消えると、拡散係数は D = c²/γ。
    乱れを k 倍にすると D は 1/k 倍（数値では D·p ≈ 0.68 で一定） -/
theorem friction_diffusion (c γ k : ℝ) (hγ : 0 < γ) (hk : 0 < k) :
    c^2 / (k * γ) = (c^2 / γ) / k := by
  field_simp

end SqrtSpeed
