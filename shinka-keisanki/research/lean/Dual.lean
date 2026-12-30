/-
  巨大と極小は同じに見える（「進化は計算機」番外編 52）
-/
import Mathlib

namespace Dual

/-- 一般化された不確定性（プランク単位）：見える最小の長さ Δx(p) = 1/p + p は p ↔ 1/p で変わらない -/
theorem gup_sym (p : ℝ) (hp : p ≠ 0) : 1 / p + p = 1 / (1 / p) + 1 / p := by
  field_simp; ring

/-- Δx ≥ 2：プランク長の 2 倍より細かくは見えない -/
theorem gup_min (p : ℝ) (hp : 0 < p) : 2 ≤ 1 / p + p := by
  rw [div_add' _ _ _ hp.ne', le_div_iff₀ hp]; nlinarith [sq_nonneg (p - 1)]

/-- 等号はプランク運動量 p = 1 のときだけ -/
theorem gup_eq (p : ℝ) (hp : 0 < p) : 1 / p + p = 2 ↔ p = 1 := by
  constructor
  · intro h
    have h' : 1 + p ^ 2 = 2 * p := by field_simp at h; linarith
    nlinarith [sq_nonneg (p - 1)]
  · intro h; subst h; norm_num

/-- 物体の大きさ：コンプトン波長 1/m とシュヴァルツシルト半径 2m のどちらが大きいかは、m² = 1/2 で入れ替わる -/
theorem crossover (m : ℝ) (hm : 0 < m) : 1 / m ≤ 2 * m ↔ 1 / 2 ≤ m ^ 2 := by
  rw [div_le_iff₀ hm]; constructor <;> intro h <;> nlinarith

/-- 弦の T 双対性（α' = 1）：巻き付き数 w と運動量 n を入れ替え、半径を R ↔ 1/R にすると質量² は同じ -/
theorem t_duality (n w R : ℝ) (hR : R ≠ 0) :
    (n / R) ^ 2 + (w * R) ^ 2 = (w / (1 / R)) ^ 2 + (n * (1 / R)) ^ 2 := by
  field_simp; ring

/-- 自己双対半径 R = 1 は T 双対の固定点 -/
theorem self_dual : (1 : ℝ) / 1 = 1 := by norm_num

end Dual
