/-
  選択の速度制限（「進化は計算機」番外編⑰）の形式証明
  世界 Ω は有限集合。P は試しの分布、Q は選ばれた試しの分布。
  (A) ギブスの不等式（ドンスカー–ヴァラダン）：E_Q[h] ≤ KL(Q‖P) + log E_P[e^h]
  (B) Q ≤ K·P なら KL(Q‖P) ≤ log K
  (C) K 個の独立な試しからの任意の（ソフトな）選択は Q ≤ K·P を満たす
  (主定理) 揺らぎがサブガウス（log E_P[e^{λX}] ≤ λ²σ²/2）なら E_Q[X] ≤ σ√(2 log K)
-/
import Mathlib

open Real Finset BigOperators

namespace SpeedLimit

variable {Ω : Type*} [Fintype Ω]

/-- KL 情報量（有限版）。q ω = 0 の項は Real.log の規約で 0 になる。 -/
noncomputable def kl (q p : Ω → ℝ) : ℝ := ∑ ω, q ω * Real.log (q ω / p ω)

/-- (B) 密度の比が K 以下なら、KL ≤ log K。 -/
theorem kl_le_log_of_dom (q p : Ω → ℝ) (K : ℝ) (hK : 0 < K)
    (hq : ∀ ω, 0 ≤ q ω) (hsum : ∑ ω, q ω = 1) (hdom : ∀ ω, q ω ≤ K * p ω) :
    kl q p ≤ Real.log K := by
  have key : ∀ ω, q ω * Real.log (q ω / p ω) ≤ q ω * Real.log K := by
    intro ω
    rcases (hq ω).lt_or_eq with hpos | hzero
    · have hp : 0 < p ω := by
        by_contra h
        push Not at h
        have : K * p ω ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hK.le h
        linarith [hdom ω]
      apply mul_le_mul_of_nonneg_left _ (hq ω)
      apply Real.log_le_log (div_pos hpos hp)
      rw [div_le_iff₀ hp]
      linarith [hdom ω]
    · rw [← hzero]; simp
  calc kl q p = ∑ ω, q ω * Real.log (q ω / p ω) := rfl
    _ ≤ ∑ ω, q ω * Real.log K := Finset.sum_le_sum (fun ω _ => key ω)
    _ = (∑ ω, q ω) * Real.log K := by rw [Finset.sum_mul]
    _ = Real.log K := by rw [hsum, one_mul]

/-- (A) ギブスの不等式（ドンスカー–ヴァラダンの有限版）。 -/
theorem gibbs (q p h : Ω → ℝ)
    (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1)
    (hac : ∀ ω, 0 < q ω → 0 < p ω) :
    ∑ ω, q ω * h ω ≤ kl q p + Real.log (∑ ω, p ω * Real.exp (h ω)) := by
  set Z := ∑ ω, p ω * Real.exp (h ω) with hZ
  have hZpos : 0 < Z := by
    have hne : ∃ ω, 0 < p ω := by
      by_contra hcon
      push Not at hcon
      have : ∑ ω, p ω ≤ 0 := Finset.sum_nonpos (fun ω _ => hcon ω)
      linarith
    obtain ⟨ω0, hω0⟩ := hne
    have hterm : ∀ ω ∈ (Finset.univ : Finset Ω), 0 ≤ p ω * Real.exp (h ω) :=
      fun ω _ => mul_nonneg (hp ω) (Real.exp_pos _).le
    have : p ω0 * Real.exp (h ω0) ≤ Z :=
      Finset.single_le_sum hterm (Finset.mem_univ ω0)
    have : 0 < p ω0 * Real.exp (h ω0) := mul_pos hω0 (Real.exp_pos _)
    linarith
  -- 各項：q h − q log(q/p) − q log Z ≤ p e^h / Z − q
  have key : ∀ ω, q ω * h ω - q ω * Real.log (q ω / p ω) - q ω * Real.log Z
      ≤ p ω * Real.exp (h ω) / Z - q ω := by
    intro ω
    rcases (hq ω).lt_or_eq with hpos | hzero
    · have hpp : 0 < p ω := hac ω hpos
      set r := p ω * Real.exp (h ω) / Z with hr
      have hrpos : 0 < r := div_pos (mul_pos hpp (Real.exp_pos _)) hZpos
      have hlog : Real.log (r / q ω) = h ω - Real.log (q ω / p ω) - Real.log Z := by
        rw [hr, Real.log_div (ne_of_gt (div_pos (mul_pos hpp (Real.exp_pos _)) hZpos))
              (ne_of_gt hpos),
            Real.log_div (ne_of_gt (mul_pos hpp (Real.exp_pos _))) (ne_of_gt hZpos),
            Real.log_mul (ne_of_gt hpp) (ne_of_gt (Real.exp_pos _)), Real.log_exp,
            Real.log_div (ne_of_gt hpos) (ne_of_gt hpp)]
        ring
      have hle : Real.log (r / q ω) ≤ r / q ω - 1 :=
        Real.log_le_sub_one_of_pos (div_pos hrpos hpos)
      have : q ω * Real.log (r / q ω) ≤ q ω * (r / q ω - 1) :=
        mul_le_mul_of_nonneg_left hle (hq ω)
      have hsimp : q ω * (r / q ω - 1) = r - q ω := by
        field_simp
      rw [hlog, hsimp] at this
      linarith
    · rw [← hzero]
      simp only [zero_mul, sub_zero, zero_div, mul_zero]
      exact div_nonneg (mul_nonneg (hp ω) (Real.exp_pos _).le) hZpos.le
  have hsum := Finset.sum_le_sum (fun ω (_ : ω ∈ (Finset.univ : Finset Ω)) => key ω)
  have hR : ∑ ω, (p ω * Real.exp (h ω) / Z - q ω) = 0 := by
    rw [Finset.sum_sub_distrib, ← Finset.sum_div, hqs, ← hZ, div_self (ne_of_gt hZpos)]
    ring
  have hL : ∑ ω, (q ω * h ω - q ω * Real.log (q ω / p ω) - q ω * Real.log Z)
      = ∑ ω, q ω * h ω - kl q p - Real.log Z := by
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, hqs, one_mul]
    rfl
  rw [hL, hR] at hsum
  linarith

/-- KL は非負（ギブスの不等式で h = 0）。 -/
theorem kl_nonneg (q p : Ω → ℝ)
    (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1)
    (hac : ∀ ω, 0 < q ω → 0 < p ω) : 0 ≤ kl q p := by
  have := gibbs q p (fun _ => 0) hq hqs hp hps hac
  simp only [mul_zero, Finset.sum_const_zero, Real.exp_zero, mul_one, hps,
    Real.log_one, add_zero] at this
  exact this

/-- 主定理の中身：サブガウスなら E_Q[X] ≤ σ √(2 KL)。 -/
theorem mean_le_sqrt_kl (q p X : Ω → ℝ) (σ : ℝ) (hσ : 0 < σ)
    (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1)
    (hac : ∀ ω, 0 < q ω → 0 < p ω)
    (hsub : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * X ω)) ≤ l ^ 2 * σ ^ 2 / 2) :
    ∑ ω, q ω * X ω ≤ σ * Real.sqrt (2 * kl q p) := by
  set D := kl q p with hD
  set A := ∑ ω, q ω * X ω with hA
  have hD0 : 0 ≤ D := kl_nonneg q p hq hqs hp hps hac
  -- 任意の l > 0 で l·A ≤ D + l²σ²/2
  have hl : ∀ l : ℝ, 0 < l → l * A ≤ D + l ^ 2 * σ ^ 2 / 2 := by
    intro l _
    have g := gibbs q p (fun ω => l * X ω) hq hqs hp hps hac
    have : ∑ ω, q ω * (l * X ω) = l * A := by
      rw [hA, Finset.mul_sum]; congr 1; ext ω; ring
    rw [this] at g
    linarith [hsub l]
  rcases hD0.lt_or_eq with hDpos | hDzero
  · -- l = √(2D)/σ
    set s := Real.sqrt (2 * D) with hs
    have hspos : 0 < s := Real.sqrt_pos.mpr (by linarith)
    have hss : s ^ 2 = 2 * D := Real.sq_sqrt (by linarith)
    have h1 := hl (s / σ) (div_pos hspos hσ)
    have h2 : (s / σ) ^ 2 * σ ^ 2 / 2 = D := by
      field_simp
      rw [hss]
    rw [h2] at h1
    -- (s/σ) A ≤ 2D = s²  →  A ≤ σ s
    have h3 : s / σ * A ≤ s ^ 2 := by rw [hss]; linarith
    have h4 : A ≤ σ * s := by
      have := mul_le_mul_of_nonneg_left h3 (le_of_lt (div_pos hσ hspos))
      have e1 : σ / s * (s / σ * A) = A := by field_simp
      have e2 : σ / s * s ^ 2 = σ * s := by field_simp
      linarith [e1 ▸ this, e2]
    exact h4
  · -- D = 0：任意の l > 0 で A ≤ lσ²/2 → A ≤ 0
    rw [← hDzero]
    simp only [mul_zero, Real.sqrt_zero]
    by_contra hcon
    push Not at hcon
    have hl' := hl (A / σ ^ 2) (div_pos hcon (by positivity))
    rw [← hDzero, zero_add] at hl'
    have e : A / σ ^ 2 * A = A ^ 2 / σ ^ 2 := by ring
    have e2 : (A / σ ^ 2) ^ 2 * σ ^ 2 / 2 = A ^ 2 / σ ^ 2 / 2 := by
      field_simp
    rw [e, e2] at hl'
    have : 0 < A ^ 2 / σ ^ 2 := by positivity
    linarith

/-- (主定理) 選択の速度制限：Q ≤ K·P かつサブガウスなら E_Q[X] ≤ σ √(2 log K)。 -/
theorem speed_limit (q p X : Ω → ℝ) (σ K : ℝ) (hσ : 0 < σ) (hK : 0 < K)
    (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1)
    (hdom : ∀ ω, q ω ≤ K * p ω)
    (hsub : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * X ω)) ≤ l ^ 2 * σ ^ 2 / 2) :
    ∑ ω, q ω * X ω ≤ σ * Real.sqrt (2 * Real.log K) := by
  have hac : ∀ ω, 0 < q ω → 0 < p ω := by
    intro ω hpos
    by_contra h
    push Not at h
    have : K * p ω ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hK.le h
    linarith [hdom ω]
  have h1 := mean_le_sqrt_kl q p X σ hσ hq hqs hp hps hac hsub
  have h2 := kl_le_log_of_dom q p K hK hq hqs hdom
  calc ∑ ω, q ω * X ω ≤ σ * Real.sqrt (2 * kl q p) := h1
    _ ≤ σ * Real.sqrt (2 * Real.log K) := by
      apply mul_le_mul_of_nonneg_left _ hσ.le
      apply Real.sqrt_le_sqrt
      linarith

/-! ### (C) K 個の独立な試しからの選択は Q ≤ K·P を満たす -/

/-- K 個の独立な試し x : Fin K → Ω の確率。 -/
noncomputable def prodP (p : Ω → ℝ) {K : ℕ} (x : Fin K → Ω) : ℝ := ∏ i, p (x i)

/-- 選ばれた試しの分布：重み w x i（試しの結果から好きに決めてよい）で i 番目を選ぶ。 -/
noncomputable def selQ [DecidableEq Ω] (p : Ω → ℝ) {K : ℕ}
    (w : (Fin K → Ω) → Fin K → ℝ) (ω : Ω) : ℝ :=
  ∑ x : Fin K → Ω, prodP p x * ∑ i, w x i * (if x i = ω then 1 else 0)

/-- 周辺分布：i 番目の試しが ω である確率は p ω。 -/
theorem marginal [DecidableEq Ω] (p : Ω → ℝ) (hps : ∑ ω, p ω = 1) {K : ℕ} (i : Fin K) (ω : Ω) :
    ∑ x : Fin K → Ω, prodP p x * (if x i = ω then 1 else 0) = p ω := by
  have : ∀ x : Fin K → Ω, prodP p x * (if x i = ω then 1 else 0)
      = ∏ j, (p (x j) * (if j = i then (if x j = ω then 1 else 0) else 1)) := by
    intro x
    rw [prodP, Finset.prod_mul_distrib]
    congr 1
    rw [Finset.prod_ite_eq' Finset.univ i]
    simp
  simp_rw [this]
  rw [← Fintype.prod_sum (fun j a => p a * (if j = i then (if a = ω then 1 else 0) else 1))]
  rw [Finset.prod_eq_single i]
  · simp
  · intro j _ hj
    simp [hj, hps]
  · intro h; exact absurd (Finset.mem_univ i) h

theorem sel_dom [DecidableEq Ω] (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1) {K : ℕ}
    (w : (Fin K → Ω) → Fin K → ℝ) (hw0 : ∀ x i, 0 ≤ w x i) (hw1 : ∀ x, ∑ i, w x i = 1)
    (ω : Ω) : selQ p w ω ≤ (K : ℝ) * p ω := by
  have hwle : ∀ x i, w x i ≤ 1 := by
    intro x i
    have := Finset.single_le_sum (fun j _ => hw0 x j) (Finset.mem_univ i)
    rw [hw1 x] at this; exact this
  have hprod : ∀ x : Fin K → Ω, 0 ≤ prodP p x := fun x => Finset.prod_nonneg (fun i _ => hp _)
  calc selQ p w ω
      ≤ ∑ x : Fin K → Ω, prodP p x * ∑ i : Fin K, (if x i = ω then (1:ℝ) else 0) := by
        apply Finset.sum_le_sum; intro x _
        apply mul_le_mul_of_nonneg_left _ (hprod x)
        apply Finset.sum_le_sum; intro i _
        split_ifs <;> simp [hwle x i]
    _ = ∑ i : Fin K, ∑ x : Fin K → Ω, prodP p x * (if x i = ω then (1:ℝ) else 0) := by
        rw [Finset.sum_comm]; congr 1; ext x; rw [Finset.mul_sum]
    _ = ∑ i : Fin K, p ω := by
        congr 1; ext i; exact marginal p hps i ω
    _ = (K : ℝ) * p ω := by simp

theorem selQ_nonneg [DecidableEq Ω] (p : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) {K : ℕ}
    (w : (Fin K → Ω) → Fin K → ℝ) (hw0 : ∀ x i, 0 ≤ w x i) (ω : Ω) : 0 ≤ selQ p w ω := by
  apply Finset.sum_nonneg; intro x _
  apply mul_nonneg (Finset.prod_nonneg (fun i _ => hp _))
  apply Finset.sum_nonneg; intro i _
  split_ifs <;> simp [hw0 x i]

theorem selQ_sum [DecidableEq Ω] (p : Ω → ℝ) (hps : ∑ ω, p ω = 1) {K : ℕ}
    (w : (Fin K → Ω) → Fin K → ℝ) (hw1 : ∀ x, ∑ i, w x i = 1) : ∑ ω, selQ p w ω = 1 := by
  unfold selQ
  rw [Finset.sum_comm]
  have h1 : ∀ x : Fin K → Ω,
      ∑ ω, prodP p x * ∑ i, w x i * (if x i = ω then (1:ℝ) else 0) = prodP p x := by
    intro x
    rw [← Finset.mul_sum, Finset.sum_comm]
    simp only [mul_ite, mul_one, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, if_true]
    rw [hw1 x, mul_one]
  simp_rw [h1]
  unfold prodP
  rw [← Fintype.prod_sum (fun _ a => p a)]
  simp [hps]

/-- 選択の速度制限（完全版）：K 個の独立な試しから、結果を見て好きな重みで選んでも、
    選ばれた試しの X の期待値は σ √(2 log K) を超えない。 -/
theorem selection_speed_limit [DecidableEq Ω] (p X : Ω → ℝ) (σ : ℝ) (hσ : 0 < σ)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1) {K : ℕ} (hK : 0 < K)
    (w : (Fin K → Ω) → Fin K → ℝ) (hw0 : ∀ x i, 0 ≤ w x i) (hw1 : ∀ x, ∑ i, w x i = 1)
    (hsub : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * X ω)) ≤ l ^ 2 * σ ^ 2 / 2) :
    ∑ ω, selQ p w ω * X ω ≤ σ * Real.sqrt (2 * Real.log K) :=
  speed_limit (selQ p w) p X σ K hσ (by exact_mod_cast hK)
    (selQ_nonneg p hp w hw0) (selQ_sum p hps w hw1) hp hps (sel_dom p hp hps w hw0 hw1) hsub

/-- 調和トラップの系：σ² = kT/κ のとき、選択で動かせる距離 A ≥ 0 から得るエネルギー ½κA² は kT log K 以下。 -/
theorem demon_work (κ kT σ A K : ℝ) (hκ : 0 < κ) (hσ : 0 < σ) (hσ2 : σ ^ 2 = kT / κ)
    (hK : 1 ≤ K) (hA0 : 0 ≤ A) (hA : A ≤ σ * Real.sqrt (2 * Real.log K)) :
    κ * A ^ 2 / 2 ≤ kT * Real.log K := by
  have hlog : 0 ≤ Real.log K := Real.log_nonneg hK
  have hA2 : A ^ 2 ≤ σ ^ 2 * (2 * Real.log K) := by
    have h := pow_le_pow_left₀ hA0 hA 2
    rw [mul_pow, Real.sq_sqrt (by linarith)] at h
    exact h
  have : κ * A ^ 2 ≤ κ * (σ ^ 2 * (2 * Real.log K)) := mul_le_mul_of_nonneg_left hA2 hκ.le
  rw [hσ2] at this
  have e : κ * (kT / κ * (2 * Real.log K)) = 2 * (kT * Real.log K) := by field_simp
  linarith

/-- 仮定が空でないことの確認：±1 が等確率（ラデマッハ）の揺らぎはサブガウス（σ = 1）。 -/
theorem rademacher_subgaussian (l : ℝ) :
    Real.log (∑ b : Bool, (1/2 : ℝ) * Real.exp (l * (if b then 1 else -1))) ≤ l ^ 2 * 1 ^ 2 / 2 := by
  have hs : ∑ b : Bool, (1/2 : ℝ) * Real.exp (l * (if b then 1 else -1)) = Real.cosh l := by
    rw [Fintype.sum_bool, Real.cosh_eq]; simp; ring
  rw [hs]
  have h := Real.cosh_le_exp_half_sq l
  have hpos : 0 < Real.cosh l := Real.cosh_pos l
  calc Real.log (Real.cosh l) ≤ Real.log (Real.exp (l ^ 2 / 2)) := Real.log_le_log hpos h
    _ = l ^ 2 * 1 ^ 2 / 2 := by rw [Real.log_exp]; ring

/-- 正の重みの効率の上限（番外編⑰ 04 の有限版）：w ≥ 0 なら
    E_P[w z] ≤ √(E_P[w²]) · √(E_P[max(z,0)²])。
    z が標準正規なら E[z_+²] = ½ なので、効率 η = (E[wz])²/E[w²] は（E[wz] ≥ 0 のとき）½ 以下。
    注：両辺を二乗した形は E[wz] < 0 のとき偽（Lean の場合分けで判明）。 -/
theorem positive_weight_efficiency (p w z : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hw : ∀ ω, 0 ≤ w ω) :
    ∑ ω, p ω * w ω * z ω
      ≤ Real.sqrt (∑ ω, p ω * w ω ^ 2) * Real.sqrt (∑ ω, p ω * (max (z ω) 0) ^ 2) := by
  have h1 : ∑ ω, p ω * w ω * z ω ≤ ∑ ω, p ω * w ω * max (z ω) 0 :=
    Finset.sum_le_sum (fun ω _ =>
      mul_le_mul_of_nonneg_left (le_max_left _ _) (mul_nonneg (hp ω) (hw ω)))
  have := Real.sum_mul_le_sqrt_mul_sqrt Finset.univ
    (fun ω => Real.sqrt (p ω) * w ω) (fun ω => Real.sqrt (p ω) * max (z ω) 0)
  have e1 : ∀ ω, Real.sqrt (p ω) * w ω * (Real.sqrt (p ω) * max (z ω) 0)
      = p ω * w ω * max (z ω) 0 := by
    intro ω
    have hs := Real.mul_self_sqrt (hp ω)
    calc Real.sqrt (p ω) * w ω * (Real.sqrt (p ω) * max (z ω) 0)
        = (Real.sqrt (p ω) * Real.sqrt (p ω)) * w ω * max (z ω) 0 := by ring
      _ = p ω * w ω * max (z ω) 0 := by rw [hs]
  have e2 : ∀ ω, (Real.sqrt (p ω) * w ω) ^ 2 = p ω * w ω ^ 2 := by
    intro ω; rw [mul_pow, Real.sq_sqrt (hp ω)]
  have e3 : ∀ ω, (Real.sqrt (p ω) * max (z ω) 0) ^ 2 = p ω * (max (z ω) 0) ^ 2 := by
    intro ω; rw [mul_pow, Real.sq_sqrt (hp ω)]
  simp only [e1, e2, e3] at this
  linarith

/-- ボルツマン重みはギブスの不等式の等号を与える：q = p e^h / Z なら E_Q[h] = KL(Q‖P) + log Z。 -/
theorem gibbs_equality [Nonempty Ω] (p h : Ω → ℝ) (hp : ∀ ω, 0 < p ω) :
    ∑ ω, (p ω * Real.exp (h ω) / (∑ ν, p ν * Real.exp (h ν))) * h ω
      = kl (fun ω => p ω * Real.exp (h ω) / (∑ ν, p ν * Real.exp (h ν))) p
        + Real.log (∑ ν, p ν * Real.exp (h ν)) := by
  set Z := ∑ ν, p ν * Real.exp (h ν) with hZdef
  have hZ : 0 < Z := Finset.sum_pos (fun ω _ => mul_pos (hp ω) (Real.exp_pos _)) Finset.univ_nonempty
  have hlog : ∀ ω, Real.log (p ω * Real.exp (h ω) / Z / p ω) = h ω - Real.log Z := by
    intro ω
    have : p ω * Real.exp (h ω) / Z / p ω = Real.exp (h ω) / Z := by
      field_simp [ne_of_gt (hp ω)]
    rw [this, Real.log_div (ne_of_gt (Real.exp_pos _)) (ne_of_gt hZ), Real.log_exp]
  have hqs : ∑ ω, p ω * Real.exp (h ω) / Z = 1 := by
    rw [← Finset.sum_div, ← hZdef, div_self (ne_of_gt hZ)]
  unfold kl
  simp only [hlog, mul_sub]
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, hqs, one_mul]
  ring

/-! ### ベッケンシュタイン上限（カシーニ 2008 の形）
  真空 p = e^{-k}/Z（k はモジュラー・ハミルトニアン）、励起状態 q。
  ΔS = S(q) − S(p)、ΔK = E_q[k] − E_p[k] とすると、KL(q‖p) = ΔK − ΔS。
  よって ΔS ≤ ΔK（ベッケンシュタイン）、さらに q ≤ K·p なら ΔK − ΔS ≤ log K。 -/

/-- シャノン・エントロピー。 -/
noncomputable def ent (q : Ω → ℝ) : ℝ := -∑ ω, q ω * Real.log (q ω)

/-- KL = ΔK − ΔS（真空がギブス状態 e^{-k}/Z のとき）。 -/
theorem kl_eq_dK_sub_dS [Nonempty Ω] (q k : Ω → ℝ) (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1) :
    let Z := ∑ ν, Real.exp (-k ν)
    let p := fun ω => Real.exp (-k ω) / Z
    kl q p = ((∑ ω, q ω * k ω) - ∑ ω, p ω * k ω) - (ent q - ent p) := by
  intro Z p
  have hZ : 0 < Z := Finset.sum_pos (fun ω _ => Real.exp_pos _) Finset.univ_nonempty
  have hlogp : ∀ ω, Real.log (p ω) = -k ω - Real.log Z := by
    intro ω
    show Real.log (Real.exp (-k ω) / Z) = _
    rw [Real.log_div (Real.exp_pos _).ne' hZ.ne', Real.log_exp]
  have hps : ∑ ω, p ω = 1 := by
    show ∑ ω, Real.exp (-k ω) / Z = 1
    rw [← Finset.sum_div, div_self hZ.ne']
  have hkl : ∀ ω, q ω * Real.log (q ω / p ω) = q ω * Real.log (q ω) - q ω * Real.log (p ω) := by
    intro ω
    rcases (hq ω).lt_or_eq with hpos | hzero
    · rw [Real.log_div hpos.ne' (div_pos (Real.exp_pos _) hZ).ne']; ring
    · rw [← hzero]; simp
  unfold kl ent
  simp only [hkl, hlogp, Finset.sum_sub_distrib]
  have e1 : ∑ ω, q ω * (-k ω - Real.log Z) = -(∑ ω, q ω * k ω) - Real.log Z := by
    rw [show (fun ω => q ω * (-k ω - Real.log Z)) = fun ω => -(q ω * k ω) - q ω * Real.log Z by
      ext ω; ring]
    rw [Finset.sum_sub_distrib, Finset.sum_neg_distrib, ← Finset.sum_mul, hqs, one_mul]
  have e2 : ∑ ω, p ω * (-k ω - Real.log Z) = -(∑ ω, p ω * k ω) - Real.log Z := by
    rw [show (fun ω => p ω * (-k ω - Real.log Z)) = fun ω => -(p ω * k ω) - p ω * Real.log Z by
      ext ω; ring]
    rw [Finset.sum_sub_distrib, Finset.sum_neg_distrib, ← Finset.sum_mul, hps, one_mul]
  rw [e1, e2]
  ring

/-- ベッケンシュタイン上限（カシーニの形）：ΔS ≤ ΔK。 -/
theorem bekenstein_casini [Nonempty Ω] (q k : Ω → ℝ) (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1) :
    let Z := ∑ ν, Real.exp (-k ν)
    let p := fun ω => Real.exp (-k ω) / Z
    ent q - ent p ≤ (∑ ω, q ω * k ω) - ∑ ω, p ω * k ω := by
  intro Z p
  have hZ : 0 < Z := Finset.sum_pos (fun ω _ => Real.exp_pos _) Finset.univ_nonempty
  have hp : ∀ ω, 0 < p ω := fun ω => div_pos (Real.exp_pos _) hZ
  have hps : ∑ ω, p ω = 1 := by
    show ∑ ω, Real.exp (-k ω) / Z = 1
    rw [← Finset.sum_div, div_self hZ.ne']
  have h0 := kl_nonneg q p hq hqs (fun ω => (hp ω).le) hps (fun ω _ => hp ω)
  have h1 := kl_eq_dK_sub_dS q k hq hqs
  simp only at h1
  linarith

/-- 選択で作った励起（q ≤ K·p）なら、逆向きに ΔK − ΔS ≤ log K。 -/
theorem bekenstein_selection [Nonempty Ω] (q k : Ω → ℝ) (K : ℝ) (hK : 0 < K)
    (hq : ∀ ω, 0 ≤ q ω) (hqs : ∑ ω, q ω = 1)
    (hdom : ∀ ω, q ω ≤ K * (Real.exp (-k ω) / ∑ ν, Real.exp (-k ν))) :
    let Z := ∑ ν, Real.exp (-k ν)
    let p := fun ω => Real.exp (-k ω) / Z
    ((∑ ω, q ω * k ω) - ∑ ω, p ω * k ω) - (ent q - ent p) ≤ Real.log K := by
  intro Z p
  have h1 := kl_eq_dK_sub_dS q k hq hqs
  simp only at h1
  have h2 := kl_le_log_of_dom q p K hK hq hqs hdom
  linarith

/-! ### 符号つきの選択（実時間・複素の重みへの入口） -/

/-- 重み 0 ≤ w ≤ 1、平均 a = E_P[w] で選ぶと、E_P[wX] ≤ a σ √(2 log(1/a))。（a = 0 なら両辺 0 の側に落ちる） -/
theorem weighted_speed_limit (p w X : Ω → ℝ) (σ : ℝ) (hσ : 0 < σ)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1)
    (hw0 : ∀ ω, 0 ≤ w ω) (hw1 : ∀ ω, w ω ≤ 1)
    (hsub : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * X ω)) ≤ l ^ 2 * σ ^ 2 / 2) :
    ∑ ω, p ω * w ω * X ω
      ≤ (∑ ω, p ω * w ω) * (σ * Real.sqrt (2 * Real.log (1 / ∑ ω, p ω * w ω))) := by
  set a := ∑ ω, p ω * w ω with ha
  have ha0 : 0 ≤ a := Finset.sum_nonneg (fun ω _ => mul_nonneg (hp ω) (hw0 ω))
  rcases ha0.lt_or_eq with hapos | hazero
  · set q : Ω → ℝ := fun ω => p ω * w ω / a
    have hq : ∀ ω, 0 ≤ q ω := fun ω => div_nonneg (mul_nonneg (hp ω) (hw0 ω)) ha0
    have hqs : ∑ ω, q ω = 1 := by
      simp only [q]; rw [← Finset.sum_div, ← ha]; exact div_self hapos.ne'
    have hdom : ∀ ω, q ω ≤ (1 / a) * p ω := by
      intro ω; simp only [q]
      rw [div_le_iff₀ hapos]
      have : p ω * w ω ≤ p ω := by nlinarith [hp ω, hw1 ω]
      calc p ω * w ω ≤ p ω := this
        _ = 1 / a * p ω * a := by field_simp
    have h := speed_limit q p X σ (1 / a) hσ (by positivity) hq hqs hp hps hdom hsub
    have e : ∑ ω, q ω * X ω = (∑ ω, p ω * w ω * X ω) / a := by
      simp only [q]; rw [Finset.sum_div]; congr 1; ext ω; field_simp
    rw [e, div_le_iff₀ hapos] at h
    linarith
  · have hz : ∀ ω, p ω * w ω = 0 :=
      fun ω => (Finset.sum_eq_zero_iff_of_nonneg
        (fun ω _ => mul_nonneg (hp ω) (hw0 ω))).1 hazero.symm ω (Finset.mem_univ ω)
    rw [← hazero, zero_mul]
    simp [hz]

/-- 符号つきの重み |w| ≤ 1 を w = w⁺ − w⁻ に分けると、
    E_P[wX] ≤ σ (a⁺√(2 log(1/a⁺)) + a⁻√(2 log(1/a⁻)))。
    これを E_P[w] = a⁺ − a⁻ で割ったものが、符号つきの選択で動ける距離。 -/
theorem signed_speed_limit (p w X : Ω → ℝ) (σ : ℝ) (hσ : 0 < σ)
    (hp : ∀ ω, 0 ≤ p ω) (hps : ∑ ω, p ω = 1) (hw : ∀ ω, |w ω| ≤ 1)
    (hsub : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * X ω)) ≤ l ^ 2 * σ ^ 2 / 2) :
    ∑ ω, p ω * w ω * X ω
      ≤ (∑ ω, p ω * max (w ω) 0) * (σ * Real.sqrt (2 * Real.log (1 / ∑ ω, p ω * max (w ω) 0)))
        + (∑ ω, p ω * max (-w ω) 0)
          * (σ * Real.sqrt (2 * Real.log (1 / ∑ ω, p ω * max (-w ω) 0))) := by
  have hb := fun ω => abs_le.1 (hw ω)
  have h1 := weighted_speed_limit p (fun ω => max (w ω) 0) X σ hσ hp hps
    (fun ω => le_max_right _ _) (fun ω => max_le (hb ω).2 zero_le_one) hsub
  have hsub' : ∀ l : ℝ, Real.log (∑ ω, p ω * Real.exp (l * (-X ω))) ≤ l ^ 2 * σ ^ 2 / 2 := by
    intro l; have := hsub (-l)
    simp only [neg_mul, mul_neg, neg_sq] at this ⊢; exact this
  have h2 := weighted_speed_limit p (fun ω => max (-w ω) 0) (fun ω => -X ω) σ hσ hp hps
    (fun ω => le_max_right _ _) (fun ω => max_le (by linarith [(hb ω).1]) zero_le_one) hsub'
  have split : ∑ ω, p ω * w ω * X ω
      = ∑ ω, p ω * max (w ω) 0 * X ω + ∑ ω, p ω * max (-w ω) 0 * (-X ω) := by
    rw [← Finset.sum_add_distrib]; congr 1; ext ω
    rcases le_total 0 (w ω) with h | h
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  rw [split]
  exact add_le_add h1 h2

end SpeedLimit
