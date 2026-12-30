/-
  虚数は、計算途中の保存量と解像度か（「進化は計算機」番外編 61）
-/
import Mathlib

namespace Imag

/-- 位相を掛けても長さは変わらない：‖e^{iθ}‖ = 1 -/
theorem phase_norm (θ : ℝ) : ‖Complex.exp (θ * Complex.I)‖ = 1 := by
  rw [Complex.norm_exp_ofReal_mul_I]

/-- 実数の回転は 2 乗の和を保つ（cos² + sin² = 1）：i は「長さを保つ回転」の 2 成分の書き方 -/
theorem rotation_preserves (x y θ : ℝ) :
    (Real.cos θ * x - Real.sin θ * y) ^ 2 + (Real.sin θ * x + Real.cos θ * y) ^ 2 = x ^ 2 + y ^ 2 := by
  have h := Real.sin_sq_add_cos_sq θ
  nlinarith [h]

/-- 実数の 2×2 行列 J = [[0, −1], [1, 0]] は J² = −1 -/
theorem J_sq : !![(0:ℝ), -1; 1, 0] * !![(0:ℝ), -1; 1, 0] = -1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]

/-- i を取った実数の指数 e^{a}（a ≠ 0）は長さを変える：保存できない -/
theorem real_exp_not_conserve (a : ℝ) (ha : a ≠ 0) : Real.exp a ≠ 1 := by
  intro h; exact ha (by simpa using (Real.exp_eq_one_iff a).mp h)

end Imag
