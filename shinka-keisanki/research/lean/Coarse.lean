/-
  粗視化と相対エントロピー（「進化は計算機」番外編㉑）
  (1) データ処理不等式：粗くすると KL は減る（log-sum 不等式から）
  (2) 粗くするとエントロピーも減る（＝細かくするとエントロピーは増え続けうる）
  (3) 細かくしていく列で、KL は単調増加。Q ≤ K·P なら log K で頭打ちになり、収束する
-/
import Mathlib

open Real Finset BigOperators Filter Topology

namespace Coarse

noncomputable def kl {Ω : Type*} [Fintype Ω] (q p : Ω → ℝ) : ℝ :=
  ∑ ω, q ω * Real.log (q ω / p ω)

noncomputable def ent {Ω : Type*} [Fintype Ω] (q : Ω → ℝ) : ℝ :=
  -∑ ω, q ω * Real.log (q ω)

/-- 粗視化 f による押し出し。 -/
noncomputable def push {Ω Ω' : Type*} [Fintype Ω] [DecidableEq Ω'] (f : Ω → Ω') (p : Ω → ℝ)
    (y : Ω') : ℝ := ∑ ω ∈ univ.filter (fun ω => f ω = y), p ω

lemma term (q p Q P : ℝ) (hq : 0 ≤ q) (hp : 0 < p) (hQ : 0 < Q) (hP : 0 < P) :
    q * Real.log (Q / P) + q - p * (Q / P) ≤ q * Real.log (q / p) := by
  rcases hq.lt_or_eq with hq | hq
  · have hx : 0 < q * P / (p * Q) := by positivity
    have h := Real.one_sub_inv_le_log_of_pos hx
    have hsplit : Real.log (q / p) = Real.log (Q / P) + Real.log (q * P / (p * Q)) := by
      rw [← Real.log_mul (by positivity) (by positivity)]
      congr 1; field_simp
    have hinv : q * (q * P / (p * Q))⁻¹ = p * (Q / P) := by
      field_simp
    rw [hsplit, mul_add]
    nlinarith [mul_le_mul_of_nonneg_left h hq.le]
  · subst hq; simp; positivity

/-- log-sum 不等式。 -/
lemma log_sum {ι : Type*} (s : Finset ι) (q p : ι → ℝ) (hq : ∀ i ∈ s, 0 ≤ q i)
    (hp : ∀ i ∈ s, 0 < p i) :
    (∑ i ∈ s, q i) * Real.log ((∑ i ∈ s, q i) / ∑ i ∈ s, p i)
      ≤ ∑ i ∈ s, q i * Real.log (q i / p i) := by
  set Q := ∑ i ∈ s, q i
  set P := ∑ i ∈ s, p i
  have hQ0 : 0 ≤ Q := Finset.sum_nonneg hq
  rcases hQ0.lt_or_eq with hQ | hQ
  · have hne : s.Nonempty := by
      by_contra h; rw [Finset.not_nonempty_iff_eq_empty] at h
      simp [Q, h] at hQ
    have hP : 0 < P := Finset.sum_pos hp hne
    have := Finset.sum_le_sum (fun i hi => term (q i) (p i) Q P (hq i hi) (hp i hi) hQ hP)
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul] at this
    have hPQ : P * (Q / P) = Q := by field_simp
    linarith
  · rw [← hQ]; simp
    apply Finset.sum_nonneg
    intro i hi
    have hz : q i = 0 := by
      have := (Finset.sum_eq_zero_iff_of_nonneg hq).1 hQ.symm i hi
      exact this
    simp [hz]

variable {Ω Ω' : Type*} [Fintype Ω] [Fintype Ω'] [DecidableEq Ω']

lemma sum_push (f : Ω → Ω') (g : Ω → ℝ) : ∑ y, push f g y = ∑ ω, g ω := by
  unfold push
  exact Finset.sum_fiberwise univ f g

/-- (1) データ処理不等式：粗くすると KL は増えない。 -/
theorem kl_push_le (f : Ω → Ω') (q p : Ω → ℝ) (hq : ∀ ω, 0 ≤ q ω) (hp : ∀ ω, 0 < p ω) :
    kl (push f q) (push f p) ≤ kl q p := by
  unfold kl
  rw [← Finset.sum_fiberwise univ f (fun ω => q ω * Real.log (q ω / p ω))]
  apply Finset.sum_le_sum
  intro y _
  exact log_sum _ q p (fun i _ => hq i) (fun i _ => hp i)

/-- (2) 粗くするとエントロピーは増えない（細かくすると増える）。 -/
theorem ent_push_le (f : Ω → Ω') (q : Ω → ℝ) (hq : ∀ ω, 0 ≤ q ω) :
    ent (push f q) ≤ ent q := by
  unfold ent
  rw [neg_le_neg_iff, ← Finset.sum_fiberwise univ f (fun ω => q ω * Real.log (q ω))]
  apply Finset.sum_le_sum
  intro y _
  have hle : ∀ ω ∈ univ.filter (fun ω => f ω = y), q ω * Real.log (q ω)
      ≤ q ω * Real.log (push f q y) := by
    intro ω hω
    rcases (hq ω).lt_or_eq with h | h
    · apply mul_le_mul_of_nonneg_left _ (hq ω)
      apply Real.log_le_log h
      exact Finset.single_le_sum (fun i _ => hq i) hω
    · rw [← h]; simp
  calc ∑ ω ∈ univ.filter (fun ω => f ω = y), q ω * Real.log (q ω)
      ≤ ∑ ω ∈ univ.filter (fun ω => f ω = y), q ω * Real.log (push f q y) :=
        Finset.sum_le_sum hle
    _ = push f q y * Real.log (push f q y) := by rw [← Finset.sum_mul]; rfl

/-- 優越 Q ≤ K·P は粗視化で保たれる。 -/
theorem push_dom (f : Ω → Ω') (q p : Ω → ℝ) (K : ℝ) (hdom : ∀ ω, q ω ≤ K * p ω) (y : Ω') :
    push f q y ≤ K * push f p y := by
  unfold push; rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun ω _ => hdom ω)

/-- Q ≤ K·P なら KL ≤ log K（番外編⑰の (B) の再掲）。 -/
theorem kl_le_log (q p : Ω → ℝ) (K : ℝ) (hK : 0 < K) (hq : ∀ ω, 0 ≤ q ω)
    (hsum : ∑ ω, q ω = 1) (hp : ∀ ω, 0 < p ω) (hdom : ∀ ω, q ω ≤ K * p ω) :
    kl q p ≤ Real.log K := by
  have key : ∀ ω, q ω * Real.log (q ω / p ω) ≤ q ω * Real.log K := by
    intro ω
    rcases (hq ω).lt_or_eq with hpos | hzero
    · apply mul_le_mul_of_nonneg_left _ (hq ω)
      apply Real.log_le_log (div_pos hpos (hp ω))
      rw [div_le_iff₀ (hp ω)]; linarith [hdom ω]
    · rw [← hzero]; simp
  calc kl q p ≤ ∑ ω, q ω * Real.log K := Finset.sum_le_sum (fun ω _ => key ω)
    _ = Real.log K := by rw [← Finset.sum_mul, hsum, one_mul]

/-- (3) 細かくしていく列：Ω n は段 n の世界、g n : Ω (n+1) → Ω n は一段粗くする写像。
    KL は単調に増え、Q ≤ K·P なら log K で頭打ちになり、上限に収束する。 -/
theorem kl_refine_tendsto (Ωs : ℕ → Type*) [∀ n, Fintype (Ωs n)] [∀ n, DecidableEq (Ωs n)]
    (g : ∀ n, Ωs (n + 1) → Ωs n) (q p : ∀ n, Ωs n → ℝ)
    (hq : ∀ n ω, 0 ≤ q n ω) (hp : ∀ n ω, 0 < p n ω) (hsum : ∀ n, ∑ ω, q n ω = 1)
    (hcq : ∀ n, q n = push (g n) (q (n + 1))) (hcp : ∀ n, p n = push (g n) (p (n + 1)))
    (K : ℝ) (hK : 0 < K) (hdom : ∀ n ω, q n ω ≤ K * p n ω) :
    Monotone (fun n => kl (q n) (p n)) ∧ (∀ n, kl (q n) (p n) ≤ Real.log K) ∧
    Tendsto (fun n => kl (q n) (p n)) atTop (𝓝 (⨆ n, kl (q n) (p n))) := by
  have hmono : Monotone (fun n => kl (q n) (p n)) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [hcq n, hcp n]
    exact kl_push_le (g n) _ _ (hq (n + 1)) (hp (n + 1))
  have hbd : ∀ n, kl (q n) (p n) ≤ Real.log K :=
    fun n => kl_le_log _ _ K hK (hq n) (hsum n) (hp n) (hdom n)
  refine ⟨hmono, hbd, ?_⟩
  exact tendsto_atTop_ciSup hmono ⟨Real.log K, by rintro _ ⟨n, rfl⟩; exact hbd n⟩

/-- 一様分布のエントロピーは log m：2ⁿ 個に刻めば n log 2 で限りなく増える。 -/
theorem ent_uniform (m : ℕ) (hm : 0 < m) :
    ent (fun _ : Fin m => (1 : ℝ) / m) = Real.log m := by
  unfold ent
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  rw [one_div, Real.log_inv]
  field_simp

end Coarse
