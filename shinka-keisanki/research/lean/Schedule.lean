/-
  c·t = 一定 は最適な学習率スケジュールか（「進化は計算機」番外編 94）
  学習率 η_t = 1/t^α。ロビンス–モンロー条件：Σ η = ∞ かつ Σ η² < ∞ ⟺ 1/2 < α ≤ 1
-/
import Mathlib

namespace Schedule

/-- ロビンス–モンロー条件は 1/2 < α ≤ 1 とちょうど同じ -/
theorem robbins_monro (α : ℝ) :
    (¬ Summable (fun n : ℕ => 1 / (n:ℝ) ^ α) ∧ Summable (fun n : ℕ => 1 / (n:ℝ) ^ (2*α)))
      ↔ (1/2 < α ∧ α ≤ 1) := by
  rw [Real.summable_one_div_nat_rpow, Real.summable_one_div_nat_rpow]
  constructor
  · rintro ⟨h1, h2⟩; push Not at h1; constructor <;> linarith
  · rintro ⟨h1, h2⟩; refine ⟨by push Not; linarith, by linarith⟩

/-- c ∝ 1/t（α = 1）はロビンス–モンロー条件を満たす境目：これより速く落とすと届かない範囲（地平線）ができる -/
theorem ct_const_is_edge : (¬ Summable (fun n : ℕ => 1 / (n:ℝ) ^ (1:ℝ))) ∧
    ∀ ε : ℝ, 0 < ε → Summable (fun n : ℕ => 1 / (n:ℝ) ^ (1 + ε)) := by
  refine ⟨?_, fun ε hε => ?_⟩
  · rw [Real.summable_one_div_nat_rpow]; norm_num
  · rw [Real.summable_one_div_nat_rpow]; linarith

/-- 最良の係数：η = a/t で漸近の誤差 t⟨w²⟩ → σ²a²/(2ak − 1)。a = 1/k で最小値 σ²/k²（クラメール–ラオの下限） -/
theorem best_coeff (σ k a : ℝ) (hk : 0 < k) (ha : 1 < 2*a*k) :
    σ^2 / k^2 ≤ σ^2 * a^2 / (2*a*k - 1) := by
  have hd : 0 < 2*a*k - 1 := by linarith
  rw [div_le_div_iff₀ (by positivity) hd]
  have : σ^2 * (2*a*k - 1) ≤ σ^2 * (a^2 * k^2) := by
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg σ); nlinarith [sq_nonneg (a*k - 1)]
  nlinarith [this]

theorem best_coeff_eq (σ k : ℝ) (hk : 0 < k) :
    σ^2 * (1/k)^2 / (2*(1/k)*k - 1) = σ^2 / k^2 := by
  field_simp; ring

end Schedule
