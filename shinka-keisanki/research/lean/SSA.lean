/-
  強劣加法性（古典版）：H(XYZ) + H(Y) ≤ H(XY) + H(YZ)
  （「進化は計算機」番外編㉜の c 定理で使った不等式の、古典の分布での証明）
  鍵は log x ≤ x − 1（ギブスの不等式と同じ道具）。
-/
import Mathlib

namespace SSA

open Finset

variable {α β γ : Type*} [Fintype α] [Fintype β] [Fintype γ]

noncomputable def H {ι : Type*} [Fintype ι] (f : ι → ℝ) : ℝ := -∑ i, f i * Real.log (f i)

/-- 一項ごとの不等式：p > 0、A, B, C > 0 なら p log p − p log A − p log B + p log C ≥ p − AB/C。 -/
lemma term (p A B C : ℝ) (hp : 0 < p) (hA : 0 < A) (hB : 0 < B) (hC : 0 < C) :
    p - A * B / C ≤ p * Real.log p - p * Real.log A - p * Real.log B + p * Real.log C := by
  have hx : 0 < A * B / (C * p) := by positivity
  have hl := Real.log_le_sub_one_of_pos hx
  rw [Real.log_div (by positivity) (by positivity), Real.log_mul hA.ne' hB.ne',
    Real.log_mul hC.ne' hp.ne'] at hl
  have e : p * (A * B / (C * p)) = A * B / C := by field_simp
  nlinarith [mul_le_mul_of_nonneg_left hl hp.le]

theorem ssa (p : α → β → γ → ℝ) (hp : ∀ a b c, 0 ≤ p a b c) (hs : ∑ a, ∑ b, ∑ c, p a b c = 1) :
    H (fun x : α × β × γ => p x.1 x.2.1 x.2.2) + H (fun b => ∑ a, ∑ c, p a b c)
      ≤ H (fun x : α × β => ∑ c, p x.1 x.2 c) + H (fun x : β × γ => ∑ a, p a x.1 x.2) := by
  set A : α → β → ℝ := fun a b => ∑ c, p a b c
  set B : β → γ → ℝ := fun b c => ∑ a, p a b c
  set C : β → ℝ := fun b => ∑ a, ∑ c, p a b c
  have hA0 : ∀ a b, 0 ≤ A a b := fun a b => sum_nonneg fun c _ => hp a b c
  have hB0 : ∀ b c, 0 ≤ B b c := fun b c => sum_nonneg fun a _ => hp a b c
  have hC0 : ∀ b, 0 ≤ C b := fun b => sum_nonneg fun a _ => hA0 a b
  have hpA : ∀ a b c, p a b c ≤ A a b := fun a b c =>
    single_le_sum (f := fun c => p a b c) (fun c _ => hp a b c) (mem_univ c)
  have hpB : ∀ a b c, p a b c ≤ B b c := fun a b c =>
    single_le_sum (f := fun a => p a b c) (fun a _ => hp a b c) (mem_univ a)
  have hAC : ∀ a b, A a b ≤ C b := fun a b =>
    single_le_sum (f := fun a => A a b) (fun a _ => hA0 a b) (mem_univ a)
  -- 各項：p − AB/C ≤ p log p − p log A − p log B + p log C
  have hterm : ∀ a b c, p a b c - A a b * B b c / C b
      ≤ p a b c * Real.log (p a b c) - p a b c * Real.log (A a b)
        - p a b c * Real.log (B b c) + p a b c * Real.log (C b) := by
    intro a b c
    rcases (hp a b c).eq_or_lt with h0 | hpos
    · rw [← h0]; simp only [zero_mul, zero_sub, sub_zero, add_zero]
      have : 0 ≤ A a b * B b c / C b := div_nonneg (mul_nonneg (hA0 a b) (hB0 b c)) (hC0 b)
      linarith
    · exact term _ _ _ _ hpos (hpos.trans_le (hpA a b c)) (hpos.trans_le (hpB a b c))
        ((hpos.trans_le (hpA a b c)).trans_le (hAC a b))
  -- 和を取る
  have hsum := Finset.sum_le_sum (fun a (_ : a ∈ univ) => Finset.sum_le_sum
    (fun b (_ : b ∈ univ) => Finset.sum_le_sum (fun c (_ : c ∈ univ) => hterm a b c)))
  -- Σ AB/C ≤ 1
  have hq : ∑ a, ∑ b, ∑ c, A a b * B b c / C b ≤ 1 := by
    have e : ∑ a, ∑ b, ∑ c, A a b * B b c / C b = ∑ b, (∑ a, A a b) * (∑ c, B b c) / C b := by
      rw [Finset.sum_comm]; refine sum_congr rfl fun b _ => ?_
      rw [Finset.sum_mul, Finset.sum_div]; refine sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum, Finset.sum_div]
    have hBC : ∀ b, ∑ c, B b c = C b := fun b => by
      simp only [B, C]; rw [Finset.sum_comm]
    rw [e]
    calc ∑ b, (∑ a, A a b) * (∑ c, B b c) / C b ≤ ∑ b, C b := by
          refine sum_le_sum fun b _ => ?_
          rw [hBC b]; show C b * C b / C b ≤ C b
          rcases (hC0 b).eq_or_lt with h | h
          · rw [← h]; simp
          · rw [mul_div_assoc, div_self h.ne', mul_one]
      _ = 1 := by simp only [C]; rw [Finset.sum_comm]; exact hs
  -- 左右の和を H で書き直す
  have hL : ∑ a, ∑ b, ∑ c, (p a b c - A a b * B b c / C b)
      = 1 - ∑ a, ∑ b, ∑ c, A a b * B b c / C b := by
    simp only [Finset.sum_sub_distrib, hs]
  have hR : ∑ a, ∑ b, ∑ c, (p a b c * Real.log (p a b c) - p a b c * Real.log (A a b)
        - p a b c * Real.log (B b c) + p a b c * Real.log (C b))
      = -H (fun x : α × β × γ => p x.1 x.2.1 x.2.2) + H (fun x : α × β => A x.1 x.2)
        + H (fun x : β × γ => B x.1 x.2) - H C := by
    simp only [H, Fintype.sum_prod_type, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    have e1 : ∑ a, ∑ b, ∑ c, p a b c * Real.log (A a b) = ∑ a, ∑ b, A a b * Real.log (A a b) := by
      refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => ?_
      simp only [A]; rw [Finset.sum_mul]
    have e2 : ∑ a, ∑ b, ∑ c, p a b c * Real.log (B b c) = ∑ b, ∑ c, B b c * Real.log (B b c) := by
      rw [Finset.sum_comm]; refine sum_congr rfl fun b _ => ?_
      rw [Finset.sum_comm]; refine sum_congr rfl fun c _ => ?_
      simp only [B]; rw [Finset.sum_mul]
    have e3 : ∑ a, ∑ b, ∑ c, p a b c * Real.log (C b) = ∑ b, C b * Real.log (C b) := by
      rw [Finset.sum_comm]; refine sum_congr rfl fun b _ => ?_
      simp only [C]; rw [Finset.sum_mul]; refine sum_congr rfl fun a _ => ?_
      rw [Finset.sum_mul]
    rw [e1, e2, e3]; ring
  rw [hL, hR] at hsum
  simp only [A, B, C] at hsum hq ⊢
  linarith

end SSA
