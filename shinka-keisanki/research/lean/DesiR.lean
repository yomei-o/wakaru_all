/-
  宇宙の摩擦 r = 3tH と暗黒エネルギー（「進化は計算機」番外編 95）
  a ∝ t^p なら tH = p、r = 3p。全体の実効的な状態方程式 w = 2/(3p) − 1
-/
import Mathlib

namespace DesiR

/-- r = 3 ⟺ p = 1 ⟺ 全体の w = −1/3（加速も減速もしない境目） -/
theorem r3_iff (p : ℝ) (hp : 0 < p) : 3 * p = 3 ↔ 2 / (3 * p) - 1 = -1/3 := by
  constructor
  · intro h; have : p = 1 := by linarith
    subst this; norm_num
  · intro h
    have h3 : 2 / (3 * p) = 2/3 := by linarith
    have : 3 * p ≠ 0 := by positivity
    field_simp at h3; linarith

/-- 加速（ä > 0）は p > 1、つまり r > 3。減速は r < 3 -/
theorem accel_iff (p : ℝ) (hp : 0 < p) : (1 < p ↔ 3 < 3 * p) := by
  constructor <;> intro h <;> linarith

/-- 宇宙定数の時代：H → 一定 なら tH → ∞、r は上限なく増える（r が 3 に張りつかない） -/
theorem lambda_runaway (H : ℝ) (hH : 0 < H) (M : ℝ) : ∃ t : ℝ, M < 3 * t * H := by
  refine ⟨(|M| + 1) / (3 * H), ?_⟩
  have : 3 * ((|M| + 1) / (3 * H)) * H = |M| + 1 := by field_simp
  rw [this]; linarith [le_abs_self M]

end DesiR
