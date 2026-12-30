/-
  更新の速さは、計算の重さで遅くなるか（「進化は計算機」番外編 53）
-/
import Mathlib

namespace Update

/-- 1/r は（原点の外で）3 次元のラプラス方程式の動径の形 (r² u′)′ = 0 を満たす：r² · (1/r)′ = −1 は定数 -/
theorem inv_deriv (r : ℝ) (hr : r ≠ 0) : r ^ 2 * deriv (fun x : ℝ => 1 / x) r = -1 := by
  have : deriv (fun x : ℝ => 1 / x) r = -(r ^ 2)⁻¹ := by
    simp only [one_div]; exact deriv_inv
  rw [this]; field_simp

/-- 伝わる速さの差：片方が時間 T、もう片方が T − Δt で着いたなら、速さの差の割合（1 − 時間の比）は Δt/T -/
theorem speed_bound (T Δt : ℝ) (hT : 0 < T) :
    1 - (T - Δt) / T = Δt / T := by
  field_simp; ring

/-- 時計の遅れの足し算（弱い場）：重力の項 a と速さの項 b を足すと、GPS の 45.7 − 7.2 = 38.5 -/
theorem gps : (45.7 : ℝ) - 7.2 = 38.5 := by norm_num

/-- マーゴラス–レヴィティン：演算の速さの上限 2E/(πħ) はエネルギーについて単調 -/
theorem ml_mono (E₁ E₂ ħ : ℝ) (hħ : 0 < ħ) (h : E₁ ≤ E₂) : 2 * E₁ / (Real.pi * ħ) ≤ 2 * E₂ / (Real.pi * ħ) := by
  apply div_le_div_of_nonneg_right (by linarith) (by positivity)

/-- 反応の速さは結合の 2 乗：結合が k 倍弱いと、速さは k² 倍遅い -/
theorem rate_sq (g k : ℝ) : (g / k) ^ 2 = g ^ 2 / k ^ 2 := by
  rw [div_pow]

end Update
