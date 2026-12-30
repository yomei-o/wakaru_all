/-
  暗黒エネルギーと宇宙の記憶容量（「進化は計算機」番外編 76）
-/
import Mathlib

namespace Lambda

/-- 臨界密度 ρ = 3M²H²/(8π) と地平線のエントロピー S = πM²/H² の積は 3M⁴/8：ρ = (3/8)·M⁴/S -/
theorem rho_times_S (M H : ℝ) (hH : H ≠ 0) :
    (3 * M ^ 2 * H ^ 2 / (8 * Real.pi)) * (Real.pi * M ^ 2 / H ^ 2) = 3 * M ^ 4 / 8 := by
  have hp : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp

/-- 記憶容量が 2 倍になると、許される真空のエネルギーは半分 -/
theorem halve (M S : ℝ) (hS : S ≠ 0) : 3 / 8 * M ^ 4 / (2 * S) = (3 / 8 * M ^ 4 / S) / 2 := by
  field_simp

/-- Li の模型で c = 1、Ω = 0.685 なら w > −1（−1/3 − (2/3)√Ω > −1 ⇔ √Ω < 1） -/
theorem li_w (Ω : ℝ) (h0 : 0 ≤ Ω) (h1 : Ω < 1) : -1 < -1/3 - 2/3 * Real.sqrt Ω := by
  have : Real.sqrt Ω < 1 := by
    rw [show (1:ℝ) = Real.sqrt 1 by simp]; exact Real.sqrt_lt_sqrt h0 h1
  linarith

end Lambda
