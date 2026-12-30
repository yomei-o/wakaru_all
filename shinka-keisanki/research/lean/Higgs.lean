/-
  ヒッグスの質量は「壊れない」条件でどこまで縛られるか（「進化は計算機」番外編 72）
-/
import Mathlib

namespace Higgs

/-- 木のレベルの自己結合 λ = m_H²/(2v²)：m_H = 125.1、v = 246.22 で 0.129 と 0.1292 の間 -/
theorem lam_tree : (0.129:ℝ) < 125.1 ^ 2 / (2 * 246.22 ^ 2) ∧ 125.1 ^ 2 / (2 * 246.22 ^ 2) < (0.1292:ℝ) := by
  constructor <;> norm_num

/-- 準安定の条件：抜ける指数 8π²/(3|λ|) が L = 4 ln(μT_U) を超える ⇔ |λ| < 8π²/(3L) -/
theorem metastable (a L : ℝ) (ha : 0 < a) (hL : 0 < L) :
    L < 8 * Real.pi ^ 2 / (3 * a) ↔ a < 8 * Real.pi ^ 2 / (3 * L) := by
  have hp : 0 < 8 * Real.pi ^ 2 := by positivity
  rw [lt_div_iff₀ (by positivity), lt_div_iff₀ (by positivity)]
  constructor <;> intro h <;> nlinarith

/-- トップの寄与 −6y_t⁴ は、y_t が 1 % 増えると約 4 % 増える：(1.01)⁴ > 1.04 -/
theorem top_sensitive : (1.04:ℝ) < 1.01 ^ 4 := by norm_num

end Higgs
