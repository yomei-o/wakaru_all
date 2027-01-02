/-
  零点ゆらぎは、適応的な学習率のノイズと同じ形か（「進化は計算機」番外編 86）
  曲率 k の方向で、勾配のノイズの分散が c·k（ラベルのノイズのあるミニバッチ学習）のとき、
  定常なゆらぎ ≈ η_eff·(ノイズの分散)/(2k)
-/
import Mathlib

namespace AdamZP

/-- ふつうの SGD（η_eff = η）：ゆらぎは η c/2 で、曲率によらない -/
theorem sgd (η c k : ℝ) (hk : 0 < k) : η * (c * k) / (2 * k) = η * c / 2 := by
  field_simp

/-- 一定のノイズ σ²（古典の熱と同じ）：ゆらぎは 1/k に比例 -/
theorem thermal (η σ2 k : ℝ) (hk : 0 < k) : η * σ2 / (2 * k) = (η * σ2 / 2) * (1 / k) := by
  field_simp

/-- RMSprop（η_eff = η/√(ck)）：ゆらぎは η√c/(2√k)。量子の零点 ħ/(2√(mk)) と同じ 1/√k -/
theorem rmsprop (η c k : ℝ) (hc : 0 < c) (hk : 0 < k) :
    (η / Real.sqrt (c * k)) * (c * k) / (2 * k) = η * Real.sqrt c / (2 * Real.sqrt k) := by
  have hs := Real.sqrt_pos.2 hc; have ht := Real.sqrt_pos.2 hk
  have key : ∀ s t : ℝ, 0 < s → 0 < t →
      (η / (s * t)) * (s^2 * t^2) / (2 * t^2) = η * s / (2 * t) := by
    intro s t hs ht; field_simp
  have h := key _ _ hs ht
  rw [Real.sq_sqrt hc.le, Real.sq_sqrt hk.le, ← Real.sqrt_mul hc.le] at h
  exact h

/-- 量子と合わせると ħ/√m = η√c：学習率が 2 倍なら、質量は 1/4 -/
theorem mass_lr (ħ η c : ℝ) (hη : 0 < η) (hc : 0 < c) (hħ : 0 < ħ) :
    (ħ / (η * Real.sqrt c))^2 / 4 = (ħ / ((2*η) * Real.sqrt c))^2 := by
  have := Real.sqrt_pos.2 hc
  field_simp; ring

end AdamZP
