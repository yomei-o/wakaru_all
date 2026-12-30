/-
  表の波は何通りか（「進化は計算機」番外編 69）
  d 次元の時空：対称な表は d(d+1)/2 成分、座標の付け直し（ゲージ）で d、制約で d が消え、残りは d(d−3)/2
-/
import Mathlib

namespace GW

def pol (d : ℕ) : ℕ := d * (d + 1) / 2 - 2 * d

theorem pol3 : pol 3 = 0 := by decide
theorem pol4 : pol 4 = 2 := by decide
theorem pol5 : pol 5 = 5 := by decide

/-- 公式 d(d−3)/2 との一致（d ≥ 3） -/
theorem pol_formula (d : ℕ) (h : 3 ≤ d) : pol d = d * (d - 3) / 2 := by
  unfold pol
  obtain ⟨k, rfl⟩ : ∃ k, d = k + 3 := ⟨d - 3, by omega⟩
  have h1 : (k + 3) * (k + 3 + 1) = 2 * (2 * (k + 3)) + (k + 3) * k := by ring
  have h2 : k + 3 - 3 = k := by omega
  rw [h1, h2, Nat.mul_add_div (by norm_num)]
  omega

/-- 電磁気（ベクトル）は d − 2：4 次元で 2 -/
theorem photon4 : 4 - 2 = 2 := by norm_num

end GW
