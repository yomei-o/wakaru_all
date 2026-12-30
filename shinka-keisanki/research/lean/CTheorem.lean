/-
  c 定理（「進化は計算機」番外編㉜）
  強劣加法性を、互いにブーストした二つの区間に使うと S(r) + S(R) ≤ 2 S(√(rR))（Casini–Huerta 2004）。
  u = ln r で書くと「中点で凹」。そこから c = dS/du が単調に減ることを示す。
-/
import Mathlib

namespace CTheorem

/-- 離散版：等比の半径 r_k = r₀ q^k の上で S_k + S_{k+2} ≤ 2 S_{k+1} なら、c_k = S_{k+1} − S_k は減る。 -/
theorem c_antitone (S : ℕ → ℝ) (h : ∀ k, S k + S (k + 2) ≤ 2 * S (k + 1)) :
    Antitone (fun k => S (k + 1) - S k) := by
  apply antitone_nat_of_succ_le
  intro k; have := h k; show S (k + 1 + 1) - S (k + 1) ≤ S (k + 1) - S k; linarith

/-- 連続版：S が u = ln r について凹で微分可能なら、c(u) = S'(u) は減る。 -/
theorem c_antitone_cont (S : ℝ → ℝ) (hc : ConcaveOn ℝ Set.univ S)
    (hd : ∀ u, DifferentiableAt ℝ S u) : Antitone (deriv S) := by
  have := hc.antitoneOn_deriv (fun u _ => hd u)
  intro a b hab; exact this (Set.mem_univ a) (Set.mem_univ b) hab

/-- 独立な場は足し算：c 関数も種ごとの和。 -/
theorem c_add (S₁ S₂ : ℕ → ℝ) (k : ℕ) :
    (S₁ (k + 1) + S₂ (k + 1)) - (S₁ k + S₂ k) = (S₁ (k + 1) - S₁ k) + (S₂ (k + 1) - S₂ k) := by
  ring

/-- UV ≥ IR：どこから見ても、細かいところの c は粗いところの c 以上。 -/
theorem c_uv_ge_ir (S : ℕ → ℝ) (h : ∀ k, S k + S (k + 2) ≤ 2 * S (k + 1)) (i j : ℕ) (hij : i ≤ j) :
    S (j + 1) - S j ≤ S (i + 1) - S i :=
  c_antitone S h hij

end CTheorem
