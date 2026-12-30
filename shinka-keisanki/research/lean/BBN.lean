/-
  最初の 3 分：ヘリウムの割合（「進化は計算機」番外編 82）
-/
import Mathlib

namespace BBN

/-- 中性子と陽子の比が n/p = r のとき、中性子が全部 He-4 に入ると、ヘリウムの質量の割合は Y = 2r/(1 + r) -/
theorem helium (r : ℝ) (hr : 0 ≤ r) : 2 * (r / (1 + r)) = 2 * r / (1 + r) := by ring

/-- 有名な目安：n/p = 1/7 なら Y = 1/4 -/
theorem quarter : 2 * (1/7:ℝ) / (1 + 1/7) = 1 / 4 := by norm_num

/-- 平衡の比 n/p = e^(−Q/T) は、温度が下がるほど小さい（Q > 0） -/
theorem cooler (Q T₁ T₂ : ℝ) (hQ : 0 < Q) (h1 : 0 < T₁) (h : T₁ < T₂) :
    Real.exp (-Q / T₁) < Real.exp (-Q / T₂) := by
  apply Real.exp_lt_exp.mpr
  rw [neg_div, neg_div, neg_lt_neg_iff]
  exact div_lt_div_of_pos_left hQ h1 h

end BBN
