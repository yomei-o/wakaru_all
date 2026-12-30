/-
  種の上限（「進化は計算機」番外編㉚）
  (1) 独立な場のエントロピーは足し算：H(p ⊗ q) = H(p) + H(q)（N 種なら N 倍）
  (2) 面積則 S = N κ R² Λ² がブラックホールのエントロピー π R² M² を超えない ⇒ Λ² ≤ π M² / (κ N)
-/
import Mathlib

namespace Species

open Finset

noncomputable def ent {α : Type*} [Fintype α] (p : α → ℝ) : ℝ := -∑ a, p a * Real.log (p a)

theorem ent_prod {α β : Type*} [Fintype α] [Fintype β] (p : α → ℝ) (q : β → ℝ)
    (hp : ∀ a, 0 ≤ p a) (hq : ∀ b, 0 ≤ q b) (hps : ∑ a, p a = 1) (hqs : ∑ b, q b = 1) :
    ent (fun x : α × β => p x.1 * q x.2) = ent p + ent q := by
  unfold ent
  have key : ∀ a b, p a * q b * Real.log (p a * q b)
      = q b * (p a * Real.log (p a)) + p a * (q b * Real.log (q b)) := by
    intro a b
    rcases (hp a).eq_or_lt with ha | ha
    · rw [← ha]; simp
    rcases (hq b).eq_or_lt with hb | hb
    · rw [← hb]; simp
    rw [Real.log_mul ha.ne' hb.ne']; ring
  rw [Fintype.sum_prod_type]
  simp only [key, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hqs, hps]
  ring

/-- N 種：同じ分布の場を一つずつ足していくと、エントロピーは N 倍。 -/
theorem ent_species (n : ℕ) {α : Type} [Fintype α] (p : α → ℝ) (hp : ∀ a, 0 ≤ p a)
    (hps : ∑ a, p a = 1) :
    ∃ (β : Type) (_ : Fintype β) (r : β → ℝ), (∀ b, 0 ≤ r b) ∧ ∑ b, r b = 1 ∧
      ent r = n * ent p := by
  induction n with
  | zero => exact ⟨Unit, inferInstance, fun _ => 1, fun _ => zero_le_one, by simp, by simp [ent]⟩
  | succ k ih =>
    obtain ⟨β, hβ, r, hr0, hr1, hr⟩ := ih
    refine ⟨β × α, inferInstance, fun x => r x.1 * p x.2,
      fun x => mul_nonneg (hr0 _) (hp _), ?_, ?_⟩
    · rw [Fintype.sum_prod_type]
      simp only [← Finset.mul_sum, hps, mul_one, hr1]
    · rw [ent_prod r p hr0 hp hr1 hps, hr]; push_cast; ring

/-- 種の上限：N 種の面積則 N κ R² Λ² がブラックホールのエントロピー π R² M² 以下なら Λ² ≤ π M² / (κ N)。 -/
theorem species_bound (N κ R Λ M : ℝ) (hN : 0 < N) (hκ : 0 < κ) (hR : 0 < R)
    (h : N * κ * R ^ 2 * Λ ^ 2 ≤ Real.pi * R ^ 2 * M ^ 2) :
    Λ ^ 2 ≤ Real.pi * M ^ 2 / (κ * N) := by
  rw [le_div_iff₀ (by positivity)]
  have hR2 : 0 < R ^ 2 := by positivity
  nlinarith [h, hR2]

end Species
