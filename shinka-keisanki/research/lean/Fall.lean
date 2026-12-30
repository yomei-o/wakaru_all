/-
  クロックの遅い場所へ落ちる（「進化は計算機」番外編 58）
-/
import Mathlib

namespace Fall

/-- 止まった粒子の振動数（エネルギー）は m·N(x) = m(1 − g x)。その傾き（力）は −m g で、質量に比例する -/
theorem force (m g x h : ℝ) (hh : h ≠ 0) : (m * (1 - g * (x + h)) - m * (1 - g * x)) / h = -(m * g) := by
  field_simp; ring

/-- 力 m g を慣性質量 m で割ると、加速度は g：質量によらない（等価原理） -/
theorem universal (m g : ℝ) (hm : m ≠ 0) : m * g / m = g := by field_simp

/-- 格子では慣性質量が tan m になり、加速度は g·m/tan m。0 < m < π/2 なら m < tan m なので、重いほどわずかに遅く落ちる -/
theorem lattice_slower (m : ℝ) (h0 : 0 < m) (h1 : m < Real.pi / 2) : m / Real.tan m < 1 := by
  have ht : m < Real.tan m := Real.lt_tan h0 h1
  rw [div_lt_one (by linarith)]; exact ht

end Fall
