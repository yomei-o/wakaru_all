/-
  たくさん集まると崩壊しなくなるか（「進化は計算機」番外編㊽）
-/
import Mathlib

namespace Collective

open Finset

/-- パウリの排他：終状態 i の重み s_i ≥ 0 に、空いている割合 (1 − f_i)（0 ≤ f_i ≤ 1）を掛けると、
  崩壊率は自由なときを超えない。すべてふさがっていれば（f_i = 1）崩壊率は 0 -/
theorem pauli_le {n : ℕ} (s f : Fin n → ℝ) (hs : ∀ i, 0 ≤ s i) (hf0 : ∀ i, 0 ≤ f i) :
    ∑ i, s i * (1 - f i) ≤ ∑ i, s i := by
  apply sum_le_sum; intro i _; nlinarith [hs i, hf0 i]

theorem pauli_zero {n : ℕ} (s f : Fin n → ℝ) (hf : ∀ i, f i = 1) :
    ∑ i, s i * (1 - f i) = 0 := by
  simp [hf]

/-- ゼノン：時間 t を n 回に区切って測ると、一回あたり生き残る確率は 1 − (t/n)²/τ²。
  n 回とも生き残る確率は 1 − t²/(n τ²) 以上（ベルヌーイの不等式）で、n → ∞ で 1 に近づく -/
theorem zeno (t τ : ℝ) (n : ℕ) (hn : 0 < n) (hτ : 0 < τ) (hsmall : (t / n) ^ 2 / τ ^ 2 ≤ 2) :
    1 - t ^ 2 / (n * τ ^ 2) ≤ (1 - (t / n) ^ 2 / τ ^ 2) ^ n := by
  have hb := one_add_mul_le_pow (a := -((t / n) ^ 2 / τ ^ 2)) (by linarith) n
  have hnr : (0:ℝ) < n := by exact_mod_cast hn
  have : (n:ℝ) * -((t / n) ^ 2 / τ ^ 2) = -(t ^ 2 / (n * τ ^ 2)) := by
    field_simp
  rw [this] at hb
  simpa [sub_eq_add_neg] using hb

/-- ディッケ：集団の崩壊率の和は、行列の対角和 = N（一個ずつの崩壊率の和）で変わらない。
  速く崩壊する状態ができれば、そのぶん遅い状態ができる -/
theorem dicke_sum (N : ℕ) (M : Matrix (Fin N) (Fin N) ℂ) (hd : ∀ i, M i i = 1) :
    M.trace = N := by
  simp [Matrix.trace, hd]

end Collective
