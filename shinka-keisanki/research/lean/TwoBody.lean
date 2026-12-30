/-
  物質が自分でクロックを遅らせ、その遅れが局所的に伝わって相手を引き寄せる（「進化は計算機」番外編 59）
-/
import Mathlib

namespace TwoBody

/-- 場の 1 ステップの更新（格子の波動方程式、隣とだけやりとりする） -/
def next (μ κ : ℝ) (φ φo s : ℤ → ℝ) (x : ℤ) : ℝ :=
  2 * φ x - φo x + (φ (x + 1) + φ (x - 1) - 2 * φ x) - μ ^ 2 * φ x - κ * s x

/-- 光円錐：今と一つ前の場と源が |x| > R で 0 なら、次の場は |x| > R + 1 で 0（1 ステップに 1 マスより速く伝わらない） -/
theorem light_cone (μ κ : ℝ) (φ φo s : ℤ → ℝ) (R : ℤ)
    (h : ∀ y : ℤ, R < |y| → φ y = 0 ∧ φo y = 0 ∧ s y = 0) :
    ∀ x : ℤ, R + 1 < |x| → next μ κ φ φo s x = 0 := by
  intro x hx
  have h0 := h x (by linarith)
  have h1 := h (x + 1) (by
    rcases abs_cases x with ⟨hx1, _⟩ | ⟨hx1, _⟩ <;> rcases abs_cases (x + 1) with ⟨hy, _⟩ | ⟨hy, _⟩ <;> omega)
  have h2 := h (x - 1) (by
    rcases abs_cases x with ⟨hx1, _⟩ | ⟨hx1, _⟩ <;> rcases abs_cases (x - 1) with ⟨hy, _⟩ | ⟨hy, _⟩ <;> omega)
  simp [next, h0.1, h0.2.1, h0.2.2, h1.1, h2.1]

/-- 作用・反作用：A の加速度 F/mA、B の加速度 −F/mB なら、mA·aA + mB·aB = 0（重心は動かない） -/
theorem momentum (F mA mB : ℝ) (hA : mA ≠ 0) (hB : mB ≠ 0) : mA * (F / mA) + mB * (-F / mB) = 0 := by
  field_simp; ring

end TwoBody
