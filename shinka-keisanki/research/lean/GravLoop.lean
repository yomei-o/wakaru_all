/-
  重力も換算表の一周のずれ（「進化は計算機」番外編 65）
-/
import Mathlib

namespace GravLoop

/-- 正二十面体：12 個の頂点にそれぞれ正三角形 5 枚（角 π/3）が集まり、欠損角 2π − 5π/3 = π/3。合計は 4π（離散のガウス–ボネ） -/
theorem icosa : 12 * (2 * Real.pi - 5 * (Real.pi / 3)) = 4 * Real.pi := by ring

/-- 細かく分けても、新しい頂点は 6 枚の三角形に囲まれ、平らな場合の欠損 2π − 6·(π/3) = 0。曲がりは元の 12 頂点にだけ残る（正三角形なら） -/
theorem flat_six : 2 * Real.pi - 6 * (Real.pi / 3) = 0 := by ring

/-- 測地歳差の係数 1/2 + γ：γ = 1 で 3/2、時計だけ（γ = 0）で 1/2（3 分の 1） -/
theorem geodetic : (1 / 2 + (1:ℝ)) = 3 * (1 / 2 + 0) := by norm_num

/-- 緯度 θ₀ の円を一周する回転は 2π(1 − cos θ₀)：赤道（cos = 0）で 2π、北極に近づく（cos → 1）と 0 -/
theorem equator : 2 * Real.pi * (1 - Real.cos (Real.pi / 2)) = 2 * Real.pi := by
  rw [Real.cos_pi_div_two]; ring

end GravLoop
