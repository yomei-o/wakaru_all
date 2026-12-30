/-
  重力の場を表（テンソル）にする（「進化は計算機」番外編 67）
  η = diag(−1, 1, 1, 1)、h_{μν} = 16π U (T_{μν} − ½ η_{μν} T)、T = η^{μν} T_{μν}
-/
import Mathlib

namespace Tensor

/-- 止まった質量（T₀₀ = 1、他は 0、T = −1）：時計の成分 T₀₀ − ½η₀₀T と物差しの成分 Tᵢᵢ − ½ηᵢᵢT は同じ 1/2 -/
theorem trace_reverse : ((1:ℝ) - 1/2 * (-1) * (-1)) = (0 - 1/2 * 1 * (-1)) := by norm_num

/-- 光（k = (1, m̂)、|m̂| = 1）では η_{μν}k^μk^ν = −1 + |m̂|² = 0：トレースの部分（スカラー）は光に効かない -/
theorem null (m1 m2 m3 : ℝ) (h : m1 ^ 2 + m2 ^ 2 + m3 ^ 2 = 1) : -1 * 1 * 1 + (m1 ^ 2 + m2 ^ 2 + m3 ^ 2) = 0 := by
  rw [h]; norm_num

/-- 光のビーム n = (1, n̂) と試しの光 k = (1, m̂)：n_μ k^μ = −1 + n̂·m̂。結合 (n·k)² = (1 − n̂·m̂)²：平行 0、直角 1、反平行 4 -/
theorem beam (c : ℝ) : (-1 + c) ^ 2 = (1 - c) ^ 2 := by ring
theorem parallel : (1 - (1:ℝ)) ^ 2 = 0 := by norm_num
theorem antiparallel : (1 - (-1:ℝ)) ^ 2 = 4 := by norm_num

/-- 止まった質量で光の結合は h₀₀ + h_xx = 2 × h₀₀（時計だけの 2 倍） -/
theorem double (a : ℝ) : a * (1/2) + a * (1/2) = 2 * (a * (1/2)) := by ring

end Tensor
