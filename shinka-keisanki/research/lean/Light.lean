/-
  止まって見える計算（「進化は計算機」番外編 51）
-/
import Mathlib

namespace Light

/-- 飛んでいる本人の時計：固有時間 t√(1 − v²)（c = 1）。光（v = 1）では 0、それ以外でも t を超えない -/
theorem proper_photon (t : ℝ) : t * Real.sqrt (1 - 1 ^ 2) = 0 := by simp

theorem proper_le (t v : ℝ) (ht : 0 ≤ t) (hv : v ^ 2 ≤ 1) : t * Real.sqrt (1 - v ^ 2) ≤ t := by
  have : Real.sqrt (1 - v ^ 2) ≤ 1 := by rw [Real.sqrt_le_one]; nlinarith [sq_nonneg v]
  nlinarith [Real.sqrt_nonneg (1 - v ^ 2)]

/-- 散乱されずに届く割合 e^(−τ) は 1 − τ 以上：光学的厚さ τ = 0.04 なら 96% 以上が素通り -/
theorem survive (τ : ℝ) : 1 - τ ≤ Real.exp (-τ) := by
  have := Real.add_one_le_exp (-τ); linarith

/-- 地平線の凍結：外から見た落下物の時計の進み e^(−t/a) は、時間とともに単調に減る -/
theorem freeze (a t₁ t₂ : ℝ) (ha : 0 < a) (h : t₁ ≤ t₂) : Real.exp (-t₂ / a) ≤ Real.exp (-t₁ / a) := by
  apply Real.exp_le_exp.mpr
  exact div_le_div_of_nonneg_right (by linarith) ha.le

/-- 反応が止まる条件：頻度 Γ と膨張 H の比 Γ/H < 1 なら、宇宙年齢 1/H のあいだの反応の回数 Γ·(1/H) は 1 未満 -/
theorem fewer_than_one (Γ H : ℝ) (hH : 0 < H) (h : Γ < H) : Γ * (1 / H) < 1 := by
  rw [mul_one_div, div_lt_one hH]; exact h

end Light
