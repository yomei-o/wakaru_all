/-
  インフレーション：初期値を作る計算（「進化は計算機」番外編 83）
  換算プランク質量 = 1。スローロール：ε = (V'/V)²/2、η = V''/V、n_s = 1 − 6ε + 2η、r = 16ε
-/
import Mathlib

namespace Inflation

/-- V = m²φ²/2：ε = η = 2/φ²。φ² = 4N + 2（終わり ε = 1 の φ² = 2 から N e-fold 前）なら
    n_s = 1 − 2/(N + 1/2)、r = 8/(N + 1/2) -/
theorem quad_ns (N : ℝ) (hN : 0 < N) :
    let φ2 := 4 * N + 2
    1 - 6 * (2 / φ2) + 2 * (2 / φ2) = 1 - 2 / (N + 1/2) := by
  simp only; field_simp; ring

theorem quad_r (N : ℝ) (hN : 0 < N) :
    let φ2 := 4 * N + 2
    16 * (2 / φ2) = 8 / (N + 1/2) := by
  simp only; field_simp; ring

/-- m²φ² では r = 4(1 − n_s)：n_s = 0.965 なら r = 0.14、観測の上限 0.036 を超える -/
theorem quad_line (ns r : ℝ) (h : r = 4 * (1 - ns)) (hns : ns ≤ 0.97) : 0.036 < r := by
  rw [h]; linarith

/-- スタロビンスキー（主要項）：n_s = 1 − 2/N、r = 12/N² なら r = 3(1 − n_s)² -/
theorem staro (N : ℝ) (hN : 0 < N) : 12 / N^2 = 3 * (1 - (1 - 2 / N))^2 := by
  field_simp; ring

/-- n_s ≥ 0.95 なら、スタロビンスキーの r は 0.0075 以下 -/
theorem staro_small (ns : ℝ) (h1 : 0.95 ≤ ns) (h2 : ns ≤ 1) : 3 * (1 - ns)^2 ≤ 0.0075 := by
  nlinarith

end Inflation
