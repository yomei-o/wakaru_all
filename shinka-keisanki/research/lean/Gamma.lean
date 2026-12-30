/-
  アインシュタイン 1911 の「半分」を直す（「進化は計算機」番外編 60）
-/
import Mathlib

namespace Gamma

/-- 遠くの目盛りでの光の速さ N/A、N = 1 + φ、A = 1 − γφ。1 次の係数は (1 + γ)：(1+φ) − (1+(1+γ)φ)(1−γφ) = γ(1+γ)φ²（2 次） -/
theorem first_order (φ γ : ℝ) : (1 + φ) - (1 + (1 + γ) * φ) * (1 - γ * φ) = γ * (1 + γ) * φ ^ 2 := by ring

/-- 負荷を流れまで数えると、速さ v の粒子の結合は 2φE(1 + γ v²)：光（v = 1、γ = 1）は遅い物の 2 倍 -/
theorem coupling (φ E γ v : ℝ) : 2 * φ * E + 2 * γ * φ * (v ^ 2 * E) = 2 * φ * E * (1 + γ * v ^ 2) := by ring

theorem light_double (φ E : ℝ) : 2 * φ * E * (1 + 1 * 1 ^ 2) = 2 * (2 * φ * E * (1 + 1 * 0 ^ 2)) := by ring

/-- 水星の近日点の係数 (2 + 2γ − β)/3：γ = β = 1 で 1、時計だけ（γ = 0、β = 1）で 1/3 -/
theorem mercury_gr : (2 + 2 * (1:ℝ) - 1) / 3 = 1 := by norm_num
theorem mercury_clock : (2 + 2 * (0:ℝ) - 1) / 3 = 1 / 3 := by norm_num

end Gamma
