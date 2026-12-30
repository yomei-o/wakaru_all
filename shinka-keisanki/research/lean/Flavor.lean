/-
  フレーバー：質量は一つの数のべき乗か（「進化は計算機」番外編 78）
-/
import Mathlib

namespace Flavor

/-- ガット–サルトリ–トニン：m_d/m_s = 4.67/93.4 = 1/20、√(1/20) は 0.2236 と 0.2237 の間（|V_us| = 0.2250） -/
theorem ratio : (4.67:ℝ) / 93.4 = 1 / 20 := by norm_num
theorem gst : (0.2236:ℝ) < Real.sqrt (1/20) ∧ Real.sqrt (1/20) < 0.2237 := by
  constructor
  · rw [Real.lt_sqrt (by norm_num)]; norm_num
  · rw [Real.sqrt_lt' (by norm_num)]; norm_num

/-- フロッガット–ニールセン：質量 ∝ ε^(q_i + q_j)。べきは足し算で重なる -/
theorem fn_mass (ε : ℝ) (a b : ℕ) : ε ^ (a + b) = ε ^ a * ε ^ b := pow_add ε a b

/-- 混合角は「重さ」の差：ε^3 / ε^2 = ε（ε ≠ 0） -/
theorem fn_mix (ε : ℝ) (h : ε ≠ 0) : ε ^ 3 / ε ^ 2 = ε := by
  field_simp

end Flavor
