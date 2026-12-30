/-
  光速は「定義」か（「進化は計算機」番外編 55）
-/
import Mathlib

namespace VarC

/-- シュヴァルツシルト時空の動径方向の光：遠くの目盛りでの速さは c·f（f = 1 − r_s/r < 1 で遅くなる）。
    その場の物差し dℓ = dr/√f と時計 dτ = √f dt で測り直すと、ちょうど c に戻る -/
theorem local_c (c f : ℝ) (hf : 0 < f) : (c * f / Real.sqrt f) / Real.sqrt f = c := by
  have hs : Real.sqrt f * Real.sqrt f = f := Real.mul_self_sqrt hf.le
  have hs0 : Real.sqrt f ≠ 0 := (Real.sqrt_pos.mpr hf).ne'
  rw [div_div, hs]; field_simp

/-- 遠くの目盛りでは遅い：0 < f < 1 なら c·f < c -/
theorem coord_slower (c f : ℝ) (hc : 0 < c) (hf1 : f < 1) : c * f < c := by nlinarith

/-- 単位を変えても α は変わらない：c → k c、ħ → ħ/k（k ≠ 0）と同時に変えると e²/(ε ħ c) は同じ。
    次元のある定数の値だけを変えることは、観測では区別できない -/
theorem alpha_units (e ε ħ c k : ℝ) (hk : k ≠ 0) :
    e ^ 2 / (ε * (ħ / k) * (k * c)) = e ^ 2 / (ε * ħ * c) := by
  congr 1; field_simp

/-- 二つの信号の遅れの差：遅れの係数 (1+γ₁)/2、(1+γ₂)/2 で同じ基準 T を遅らせたとき、到着差 Δ から |γ₁ − γ₂| = 2Δ/T -/
theorem gamma_diff (T γ₁ γ₂ : ℝ) (hT : 0 < T) :
    |(1 + γ₁) / 2 * T - (1 + γ₂) / 2 * T| * 2 / T = |γ₁ - γ₂| := by
  have : (1 + γ₁) / 2 * T - (1 + γ₂) / 2 * T = (γ₁ - γ₂) * T / 2 := by ring
  rw [this, abs_div, abs_mul, abs_of_pos hT, abs_of_pos (by norm_num : (0:ℝ) < 2)]
  field_simp

end VarC
