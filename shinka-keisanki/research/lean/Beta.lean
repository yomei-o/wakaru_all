/-
  遅れは足し算か掛け算か（「進化は計算機」番外編 68）
-/
import Mathlib

namespace Beta

/-- 掛け算の遅れ：負荷 a と b の層を重ねた時計の速さは、それぞれの速さの積 -/
theorem compose (a b : ℝ) : Real.exp (-(a + b)) = Real.exp (-a) * Real.exp (-b) := by
  rw [neg_add, Real.exp_add]

/-- 近日点の係数 (2 + 2γ − β)/3：足し算（β = 0, γ = 1）は 4/3、掛け算（β = 1, γ = 1）は 1 -/
theorem additive : (2 + 2 * (1:ℝ) - 0) / 3 = 4 / 3 := by norm_num
theorem multiplicative : (2 + 2 * (1:ℝ) - 1) / 3 = 1 := by norm_num

/-- e^(−2U) の 2 次の係数は 2（g₀₀ = −1 + 2U − 2βU² で β = 1）：(−2)²/2 = 2 -/
theorem second_order : ((-2:ℝ)) ^ 2 / 2 = 2 := by norm_num

/-- 足し算の時計 1 − U は U = 1 で止まり、それより先は負になる。掛け算の時計 e^(−U) は決して 0 にならない -/
theorem additive_stops : (1:ℝ) - 1 = 0 := by norm_num
theorem multiplicative_never (U : ℝ) : 0 < Real.exp (-U) := Real.exp_pos _

end Beta
