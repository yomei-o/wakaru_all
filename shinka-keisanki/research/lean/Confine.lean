/-
  強い力：掛ける順番で変わる換算表と、閉じ込め（「進化は計算機」番外編 63）
-/
import Mathlib

namespace Confine

/-- 2 成分のデータの換算（パウリ行列）は、掛ける順番で結果が変わる：σx σz ≠ σz σx -/
theorem noncomm : !![(0:ℤ), 1; 1, 0] * !![(1:ℤ), 0; 0, -1] ≠ !![(1:ℤ), 0; 0, -1] * !![(0:ℤ), 1; 1, 0] := by
  intro h
  have := congrFun (congrFun h 0) 1
  simp [Matrix.mul_apply, Fin.sum_univ_two] at this

/-- 一周の換算（ウィルソンループ）のトレースは、出発点のマスでの付け直し g P g⁻¹ で変わらない -/
theorem loop_invariant {n : ℕ} (g P gi : Matrix (Fin n) (Fin n) ℂ) (h : gi * g = 1) :
    Matrix.trace (g * P * gi) = Matrix.trace P := by
  rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, h, Matrix.one_mul]

/-- 面積則：1 枚あたり c（0 < c < 1）の確率で、面積 A のループは c^A。面積が 1 増えるごとに c 倍に減る -/
theorem area_law (c : ℝ) (A : ℕ) : c ^ (A + 1) = c * c ^ A := by ring

/-- クロイツ比：W(R,T) = e^{−σRT − p(R+T) − k} なら、χ(2,2) = −ln[W(2,2)W(1,1)/W(1,2)²] = σ（周の項と定数が消える） -/
theorem creutz (σ p k : ℝ) :
    -((-(σ * 4) - p * 4 - k) + (-(σ * 1) - p * 2 - k) - 2 * (-(σ * 2) - p * 3 - k)) = σ := by ring

end Confine
