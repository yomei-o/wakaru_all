/-
  客観的な事実は、何度も書き写された 1 ビット（「進化は計算機」番外編 103）
  完全な写し（全体は純粋状態）：断片 F が全部でなければ H(F) = H(S)、H(S ∪ F) = H(残り) = H(S)
-/
import Mathlib

namespace Darwin

/-- 台地：I(S:F) = H(S) + H(F) − H(SF) = H(S)（断片が全部でないとき） -/
theorem plateau (H : ℝ) : H + H - H = H := by ring

/-- 全部を見たとき（全体は純粋で H(SF) = 0）：I = 2H(S)（量子の相関の分） -/
theorem whole (H : ℝ) : H + H - 0 = 2 * H := by ring

/-- 冗長度：N 個の環境のうち f 個で台地に届くなら、同じ事実の独立な写しは N/f 個。f ≥ 1 なら N 以下 -/
theorem redundancy_le (N f : ℝ) (hN : 0 ≤ N) (hf : 1 ≤ f) : N / f ≤ N := by
  rw [div_le_iff₀ (by linarith)]; nlinarith

/-- 2 値の系のエントロピーの上限：確率 0.3 で H ≈ 0.881 ビット。ここでは H(p) ≤ 1 の核心 p(1−p) ≤ 1/4 -/
theorem binary_max (p : ℝ) : p * (1 - p) ≤ 1/4 := by nlinarith [sq_nonneg (p - 1/2)]

end Darwin
