/-
  負荷でクロックが遅れる格子で、光は曲がるか（「進化は計算機」番外編 57）
-/
import Mathlib

namespace Bend

/-- 時計と物差しの両方が N 倍になると、伝わる速さは N²、屈折率の対数は 2 倍：log(1/N²) = 2 log(1/N) -/
theorem log_double (N : ℝ) (hN : 0 < N) : Real.log (1 / N ^ 2) = 2 * Real.log (1 / N) := by
  rw [one_div, one_div, Real.log_inv, Real.log_inv, Real.log_pow]; push_cast; ring

/-- 曲がりの角度（弱い場、点の質量の軟化つき）α_k = 2kεb/(b² + a²)：時計＋物差し（k = 2）は時計だけ（k = 1）のちょうど 2 倍 -/
theorem bend_double (ε b a : ℝ) : 2 * 2 * ε * b / (b ^ 2 + a ^ 2) = 2 * (2 * 1 * ε * b / (b ^ 2 + a ^ 2)) := by
  ring

/-- 太陽：時計だけなら 0.875 秒角、両方なら 1.75 秒角 -/
theorem sun : (2 : ℝ) * 0.875 = 1.75 := by norm_num

end Bend
