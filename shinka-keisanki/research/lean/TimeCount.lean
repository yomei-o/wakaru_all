/-
  時間と更新回数（「進化は計算機」番外編 87）
-/
import Mathlib

namespace TimeCount

/-- 宇宙の演算の回数 Ω = (t/t_P)²/(2πp) を逆に解くと、年齢 t = t_P √(2πpΩ) -/
theorem age_from_ops (t tP p : ℝ) (ht : 0 ≤ t) (htP : 0 < tP) (hp : 0 < p) :
    tP * Real.sqrt (2 * Real.pi * p * ((t / tP)^2 / (2 * Real.pi * p))) = t := by
  have hpi := Real.pi_pos
  have : 2 * Real.pi * p * ((t / tP)^2 / (2 * Real.pi * p)) = (t / tP)^2 := by
    field_simp
  rw [this, Real.sqrt_sq (div_nonneg ht htP.le)]
  field_simp

/-- 地平線（半径 R、プランク単位）：ビット数 N = πR²、エネルギー E = R/2。E = √N/(2√π)：エネルギーはビット数の平方根 -/
theorem energy_sqrt_bits (R : ℝ) (hR : 0 ≤ R) :
    R / 2 = Real.sqrt (Real.pi * R^2) / (2 * Real.sqrt Real.pi) := by
  have hpi := Real.pi_pos
  rw [Real.sqrt_mul hpi.le, Real.sqrt_sq hR]
  have : 0 < Real.sqrt Real.pi := Real.sqrt_pos.2 hpi
  field_simp

/-- 独立な n 個の部分：エネルギーのゆらぎの 2 乗は足し算（n·σ²）、ゆらぎは √n 倍。
    全体の区別できる更新の速さ（∝ ΔE）は √n、部分の更新の合計（∝ ⟨E⟩ = n·e）は n -/
theorem global_vs_local (n σ : ℝ) (hn : 0 ≤ n) (hσ : 0 ≤ σ) :
    Real.sqrt (n * σ^2) = Real.sqrt n * σ := by
  rw [Real.sqrt_mul hn, Real.sqrt_sq hσ]

/-- 一回の更新の予算：t² = τ² + x²（56）。動かなければ τ = t、光なら τ = 0 -/
theorem budget (t x : ℝ) (h : x^2 ≤ t^2) : ∃ τ : ℝ, 0 ≤ τ ∧ t^2 = τ^2 + x^2 :=
  ⟨Real.sqrt (t^2 - x^2), Real.sqrt_nonneg _, by rw [Real.sq_sqrt (by linarith)]; ring⟩

end TimeCount
