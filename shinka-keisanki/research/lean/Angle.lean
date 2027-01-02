/-
  予想 J の試し：学習率の角度のずれ ε（「進化は計算機」番外編 104）
-/
import Mathlib

namespace Angle

/-- 2 準位：重み p, 1−p、エネルギー 0, Δ。e^{−2εE t} で重みを移したとき、平均 ⟨E⟩(t) = (1−p)Δe^{−at}/(p + (1−p)e^{−at})（a = 2εΔ）。
    商の微分を t = 0 で計算すると −2ε·Var(E)、Var = p(1−p)Δ² -/
theorem two_level_slope (p Δ ε : ℝ) :
    let a := 2 * ε * Δ
    ((-(a) * (1 - p) * Δ) * (p + (1 - p)) - ((1 - p) * Δ) * (-(a) * (1 - p))) / (p + (1 - p))^2
      = -2 * ε * (p * (1 - p) * Δ^2) := by
  simp only; ring

/-- エネルギーは増えない（Var ≥ 0、ε ≥ 0） -/
theorem never_heats (ε Var ħ : ℝ) (hε : 0 ≤ ε) (hV : 0 ≤ Var) (hħ : 0 < ħ) : -2 * ε * Var / ħ ≤ 0 := by
  have : 0 ≤ 2 * ε * Var / ħ := by positivity
  linarith [show -2 * ε * Var / ħ = -(2 * ε * Var / ħ) by ring]

/-- 上限：失われる仕事率 2ε k T² C/ħ が観測の熱流 P を越えないなら ε ≤ P ħ/(2 k T² C) -/
theorem bound (ε P ħ k T C : ℝ) (hk : 0 < k) (hT : 0 < T) (hC : 0 < C) (hħ : 0 < ħ)
    (h : 2 * ε * (k * T^2 * C) / ħ ≤ P) : ε ≤ P * ħ / (2 * k * T^2 * C) := by
  have hd : 0 < 2 * k * T^2 * C := by positivity
  rw [le_div_iff₀ hd]; rw [div_le_iff₀ hħ] at h; nlinarith

end Angle
