/-
  ヒッグスの真空の寿命（「進化は計算機」番外編㊷）
  λ < 0 の谷へのトンネルの作用は S = 8π²/(3|λ|)（フビニのバウンス）。
  宇宙が生き延びる目安 S ≥ X は |λ| ≤ 8π²/(3X) と同値。λ が浅いほど S は大きい。
-/
import Mathlib

open Real

namespace Vacuum

noncomputable def S (l : ℝ) : ℝ := 8 * π ^ 2 / (3 * |l|)

/-- 生き延びる条件の言い換え。 -/
theorem survive_iff (l X : ℝ) (hl : l ≠ 0) (hX : 0 < X) :
    X ≤ S l ↔ |l| ≤ 8 * π ^ 2 / (3 * X) := by
  unfold S
  have ha : 0 < |l| := abs_pos.mpr hl
  rw [le_div_iff₀ (by positivity), le_div_iff₀ (by positivity)]
  constructor <;> intro h <;> linarith

/-- 浅い谷ほど作用が大きい（長生き）。 -/
theorem S_anti (l₁ l₂ : ℝ) (h1 : l₁ ≠ 0) (h : |l₁| ≤ |l₂|) : S l₂ ≤ S l₁ := by
  unfold S
  have ha : 0 < |l₁| := abs_pos.mpr h1
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  linarith

end Vacuum
