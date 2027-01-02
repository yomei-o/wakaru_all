/-
  重みの種類とベルの破れ（「進化は計算機」番外編 92）
-/
import Mathlib

namespace Tsirelson

/-- ツィレルソンの核心：S = a·(b+b') + a'·(b−b') ≤ |b+b'| + |b−b'| = u + v、
    単位ベクトルなら u² + v² = 4。このとき u + v ≤ 2√2 -/
theorem tsirelson (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (h : u^2 + v^2 = 4) :
    u + v ≤ 2 * Real.sqrt 2 := by
  have h2 : (u + v)^2 ≤ 8 := by nlinarith [sq_nonneg (u - v)]
  have hs : Real.sqrt ((u+v)^2) ≤ Real.sqrt 8 := Real.sqrt_le_sqrt h2
  rw [Real.sqrt_sq (by linarith)] at hs
  have : Real.sqrt 8 = 2 * Real.sqrt 2 := by
    rw [show (8:ℝ) = 2^2 * 2 by norm_num, Real.sqrt_mul (by norm_num), Real.sqrt_sq (by norm_num)]
  linarith

/-- 符号つきの重み：負の量 ν で S ≤ 2 + 4ν。量子の最大 2√2 は ν = (√2 − 1)/2 -/
theorem quantum_negativity : 2 + 4 * ((Real.sqrt 2 - 1) / 2) = 2 * Real.sqrt 2 := by ring

/-- PR 箱（S = 4）は ν = 1/2 -/
theorem pr_box : (2:ℝ) + 4 * (1/2) = 4 := by norm_num

end Tsirelson
