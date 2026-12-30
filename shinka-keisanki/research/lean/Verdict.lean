/-
  宇宙は計算機か（「進化は計算機」番外編 84）
-/
import Mathlib

namespace Verdict

/-- 古典的で局所的な計算機（各測定の結果が前もって ±1 に決まっている）では、CHSH の組み合わせは 2 を超えない -/
theorem chsh (a a' b b' : ℤ) (ha : a = 1 ∨ a = -1) (ha' : a' = 1 ∨ a' = -1)
    (hb : b = 1 ∨ b = -1) (hb' : b' = 1 ∨ b' = -1) :
    |a * b + a * b' + a' * b - a' * b'| ≤ 2 := by
  rcases ha with rfl | rfl <;> rcases ha' with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hb' with rfl | rfl <;> norm_num

/-- 量子の値 2√2 は 2 を超える（観測は 2 を超えた） -/
theorem quantum_exceeds : (2 : ℝ) < 2 * Real.sqrt 2 := by
  have : (1 : ℝ) < Real.sqrt 2 := by
    rw [show (1:ℝ) = Real.sqrt 1 by simp]; exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  linarith

/-- 演算の回数と記憶の上限は、どちらも (t/t_Pl)² に比例するので、比は時刻によらない -/
theorem same_scaling (c₁ c₂ x : ℝ) (hx : x ≠ 0) (h2 : c₂ ≠ 0) : (c₁ * x^2) / (c₂ * x^2) = c₁ / c₂ := by
  field_simp

end Verdict
