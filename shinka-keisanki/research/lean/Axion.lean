/-
  強い CP 問題とアクシオン（「進化は計算機」番外編 80）
-/
import Mathlib

namespace Axion

/-- アクシオンのポテンシャル V ∝ 1 − cos θ は負にならず、θ = 0 で最小（0）：場は自分で θ を 0 に戻す -/
theorem nonneg (θ : ℝ) : 0 ≤ 1 - Real.cos θ := by linarith [Real.cos_le_one θ]
theorem zero_at_zero : 1 - Real.cos 0 = 0 := by simp

/-- 中性子の電気双極子からの上限：1.8 × 10⁻²⁶ / (2.4 × 10⁻¹⁶) < 10⁻¹⁰ -/
theorem theta_bound : (1.8e-26:ℝ) / 2.4e-16 < 1e-10 := by norm_num

/-- 小さな角では残るエネルギーは θ₀² に比例：θ₀ を半分にすると 1/4 -/
theorem quarter (k θ : ℝ) : k * (θ / 2) ^ 2 = k * θ ^ 2 / 4 := by ring

end Axion
