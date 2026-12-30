/-
  2 次元 CDT の臨界点（「量子重力自由研究」第1回、「進化は計算機」番外編㉓）
  長さ l と l' の輪のあいだの帯の埋め方は C(l+l'−1, l−1) 通り、三角形は l+l' 枚。
  三角形の総数 n = m+1 ごとにまとめると、帯の数は Σ_{j<m} C(m, j) = 2^m − 1。
  一段の分配関数 Σ_n (帯の数)·g^n が収束するのは g < 1/2 のときだけ（臨界点 g_c = 1/2）。
-/
import Mathlib

open Finset Filter Topology

namespace CDT

/-- 三角形 m+1 枚の帯の数（l = j+1、l' = m−j）。 -/
def strips (m : ℕ) : ℕ := ∑ j ∈ range m, m.choose j

theorem strips_eq (m : ℕ) : strips m + 1 = 2 ^ m := by
  unfold strips
  have h := Nat.sum_range_choose m
  rw [Finset.sum_range_succ, Nat.choose_self] at h
  exact h

theorem critical (g : ℝ) (hg : 0 ≤ g) :
    Summable (fun m : ℕ => (strips m : ℝ) * g ^ (m + 1)) ↔ g < 1 / 2 := by
  have hs : ∀ m, (strips m : ℝ) = 2 ^ m - 1 := by
    intro m; have := strips_eq m
    have : ((strips m : ℕ) : ℝ) + 1 = (2 : ℝ) ^ m := by exact_mod_cast this
    linarith
  constructor
  · intro hsum
    by_contra hcon
    push Not at hcon
    -- 項 (2^m − 1) g^{m+1} ≥ (2^m − 1)/2^{m+1} → 1/2 なので 0 に行かない
    have ht := hsum.tendsto_atTop_zero
    have hlow : ∀ m ≥ 1, (1 : ℝ) / 4 ≤ (strips m : ℝ) * g ^ (m + 1) := by
      intro m hm
      rw [hs m]
      have h2 : (2 : ℝ) ^ m ≥ 2 := by
        calc (2 : ℝ) ^ m ≥ 2 ^ 1 := pow_le_pow_right₀ (by norm_num) hm
          _ = 2 := by norm_num
      have hgp : (1 / 2 : ℝ) ^ (m + 1) ≤ g ^ (m + 1) := pow_le_pow_left₀ (by norm_num) hcon _
      have hpos : (0 : ℝ) ≤ 2 ^ m - 1 := by linarith
      calc (1 : ℝ) / 4 ≤ (2 ^ m - 1) * (1 / 2) ^ (m + 1) := by
            rw [pow_succ, div_pow, one_pow]
            have : (2 : ℝ) ^ m > 0 := by positivity
            have e : ((2 : ℝ) ^ m - 1) * (1 / 2 ^ m * (1 / 2)) = (1 - 1 / 2 ^ m) / 2 := by
              field_simp
            rw [e]
            have : 1 / (2 : ℝ) ^ m ≤ 1 / 2 := by
              rw [div_le_div_iff₀ (by positivity) (by norm_num)]; linarith
            linarith
        _ ≤ (2 ^ m - 1) * g ^ (m + 1) := mul_le_mul_of_nonneg_left hgp hpos
    have hev : ∀ᶠ m in atTop, (1 : ℝ) / 4 ≤ (strips m : ℝ) * g ^ (m + 1) :=
      eventually_atTop.2 ⟨1, hlow⟩
    have := ge_of_tendsto ht hev
    norm_num at this
  · intro hlt
    -- 0 ≤ 項 ≤ g·(2g)^m、等比級数
    have hgeo : Summable (fun m : ℕ => g * (2 * g) ^ m) :=
      (summable_geometric_of_lt_one (by positivity) (by linarith)).mul_left g
    refine Summable.of_nonneg_of_le (fun m => ?_) (fun m => ?_) hgeo
    · rw [hs m]
      have : (1 : ℝ) ≤ 2 ^ m := one_le_pow₀ (by norm_num)
      exact mul_nonneg (by linarith) (pow_nonneg hg _)
    · rw [hs m, mul_pow, pow_succ]
      have : (0 : ℝ) ≤ g ^ m * g := by positivity
      nlinarith [pow_nonneg hg m]

/-! ### 臨界点での時間発展（「量子重力自由研究」第2回） -/

/-- 臨界点 g = 1/2 での変数の取り替え y ↦ g/(1 − g y) = 1/(2 − y)。 -/
noncomputable def M (y : ℝ) : ℝ := 1 / (2 - y)

/-- 母関数の漸化式：F₀(y) = y（一点から始まる宇宙）、F_{t+1}(y) = F_t(M y) − F_t(1/2)。 -/
noncomputable def F : ℕ → ℝ → ℝ
  | 0, y => y
  | t + 1, y => F t (M y) - F t (1 / 2)

lemma M_le_one {y : ℝ} (hy : y ≤ 1) : M y ≤ 1 := by
  unfold M; rw [div_le_one (by linarith)]; linarith

/-- 厳密解：F_t(y) = y / ((t+1)((t+1) − t y))（y ≤ 1）。 -/
theorem F_closed (t : ℕ) : ∀ y : ℝ, y ≤ 1 → F t y = y / ((t + 1) * ((t + 1) - t * y)) := by
  induction t with
  | zero => intro y _; simp [F]
  | succ n ih =>
    intro y hy
    have hM := M_le_one hy
    simp only [F]
    rw [ih (M y) hM, ih (1 / 2) (by norm_num)]
    unfold M
    have h2 : (0 : ℝ) < 2 - y := by linarith
    have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    have d1 : (0 : ℝ) < (n + 1) * (2 - y) - n := by nlinarith
    have d2 : (0 : ℝ) < (n + 1 + 1) - (n + 1) * y := by nlinarith
    have d3 : (0 : ℝ) < (n + 1) - n * (1 / 2) := by nlinarith
    push_cast
    rw [div_sub_div _ _ (by
          apply mul_ne_zero (by positivity)
          rw [show ((n : ℝ) + 1) - n * (1 / (2 - y)) = ((n + 1) * (2 - y) - n) / (2 - y) by
            field_simp]
          exact div_ne_zero d1.ne' h2.ne') (by positivity)]
    rw [div_eq_div_iff (by
          apply mul_ne_zero
          · apply mul_ne_zero (by positivity)
            rw [show ((n : ℝ) + 1) - n * (1 / (2 - y)) = ((n + 1) * (2 - y) - n) / (2 - y) by
              field_simp]
            exact div_ne_zero d1.ne' h2.ne'
          · positivity) (by positivity)]
    field_simp
    ring

/-- 分布：時刻 t の輪の長さ l = n+1 の確率 P_t(n+1) = (1/(t+1)) (t/(t+1))^n。 -/
noncomputable def P (t : ℕ) (n : ℕ) : ℝ := (1 / (t + 1)) * ((t : ℝ) / (t + 1)) ^ n

theorem P_sum (t : ℕ) : HasSum (fun n : ℕ => P t n) 1 := by
  have hq0 : (0 : ℝ) ≤ (t : ℝ) / (t + 1) := by positivity
  have hq1 : (t : ℝ) / (t + 1) < 1 := by rw [div_lt_one (by positivity)]; linarith
  have h := (hasSum_geometric_of_lt_one hq0 hq1).mul_left (1 / ((t : ℝ) + 1))
  have e : 1 / ((t : ℝ) + 1) * (1 - (t : ℝ) / (t + 1))⁻¹ = 1 := by field_simp; ring
  rw [e] at h
  exact h

/-- 平均：⟨l(t)⟩ = Σ (n+1) P_t(n+1) = t + 1（「1 ティックに 1 セル」）。 -/
theorem mean_length (t : ℕ) : HasSum (fun n : ℕ => ((n : ℝ) + 1) * P t n) ((t : ℝ) + 1) := by
  set q : ℝ := (t : ℝ) / (t + 1)
  have hq0 : 0 ≤ q := by positivity
  have hq1 : q < 1 := by simp only [q]; rw [div_lt_one (by positivity)]; linarith
  have hn : ‖q‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hq0]; exact hq1
  have h1 := hasSum_coe_mul_geometric_of_norm_lt_one hn
  have h2 := hasSum_geometric_of_lt_one hq0 hq1
  have h3 := (h1.add h2).mul_left (1 / ((t : ℝ) + 1))
  have e : 1 / ((t : ℝ) + 1) * (q / (1 - q) ^ 2 + (1 - q)⁻¹) = (t : ℝ) + 1 := by
    simp only [q]; field_simp; ring
  rw [e] at h3
  convert h3 using 1
  ext n; simp only [P, q]; ring

/-- P_t は F_t の展開係数：F_t(y) = Σ_n (1/(t+1)) P_t(n) y^{n+1}（0 ≤ y ≤ 1）。 -/
theorem F_series (t : ℕ) (y : ℝ) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    HasSum (fun n : ℕ => (1 / ((t : ℝ) + 1)) * P t n * y ^ (n + 1)) (F t y) := by
  set q : ℝ := (t : ℝ) / (t + 1)
  have hq0 : 0 ≤ q := by positivity
  have hq1 : q < 1 := by simp only [q]; rw [div_lt_one (by positivity)]; linarith
  have hr0 : 0 ≤ q * y := mul_nonneg hq0 hy0
  have hr1 : q * y < 1 := by
    calc q * y ≤ q * 1 := mul_le_mul_of_nonneg_left hy1 hq0
      _ < 1 := by linarith
  have h := (hasSum_geometric_of_lt_one hr0 hr1).mul_left (y / ((t : ℝ) + 1) ^ 2)
  rw [F_closed t y hy1]
  have e : y / ((t : ℝ) + 1) ^ 2 * (1 - q * y)⁻¹ = y / ((t + 1) * ((t + 1) - t * y)) := by
    have : (0 : ℝ) < (t + 1) - t * y := by
      have : (t : ℝ) * y ≤ t := by nlinarith [Nat.cast_nonneg (α := ℝ) t]
      linarith
    simp only [q]; field_simp
  rw [e] at h
  convert h using 1
  ext n; simp only [P, q]; rw [mul_pow, pow_succ]; field_simp

/-! ### 帯の数え上げから母関数の漸化式へ（自由研究第2回の①②） -/

open ENNReal in
/-- ① Σ_{b≥0} C(a+b+1, a) z^{b+1} + 1 = 1/(1−z)^{a+1}（負の二項級数）。l = a+1、l' = b+1。 -/
lemma inner_sum (a : ℕ) (z : ℝ) (hz0 : 0 ≤ z) (hz1 : z < 1) :
    (∑' b : ℕ, (((a + b + 1).choose a : ℕ) : ℝ≥0∞) * ENNReal.ofReal z ^ (b + 1)) + 1
      = ENNReal.ofReal ((1 / (1 - z)) ^ (a + 1)) := by
  have hn : ‖z‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hz0]; exact hz1
  have h := hasSum_choose_mul_geometric_of_norm_lt_one (𝕜 := ℝ) a hn
  have hnn : ∀ n : ℕ, 0 ≤ ((n + a).choose a : ℝ) * z ^ n := fun n => by positivity
  rw [show (1 / (1 - z)) ^ (a + 1) = 1 / (1 - z) ^ (a + 1) by rw [one_div_pow]]
  rw [← h.tsum_eq, ENNReal.ofReal_tsum_of_nonneg hnn h.summable]
  have hshift : (∑' n : ℕ, ENNReal.ofReal (((n + a).choose a : ℕ) * z ^ n))
      = 1 + ∑' b : ℕ, ENNReal.ofReal ((((b + 1) + a).choose a : ℕ) * z ^ (b + 1)) := by
    rw [tsum_eq_zero_add' ENNReal.summable]; simp
  rw [hshift, add_comm]
  congr 1
  refine tsum_congr (fun b => ?_)
  rw [ENNReal.ofReal_mul (by positivity), ENNReal.ofReal_pow hz0, ENNReal.ofReal_natCast]
  congr 3; ring

open ENNReal in
/-- 一段の時間発展：v は長さ a+1 の輪の重み。帯の重み C(a+b+1, a) g^{(a+1)+(b+1)} をかけて長さ b+1 へ。 -/
noncomputable def step (g : ℝ≥0∞) (v : ℕ → ℝ≥0∞) (b : ℕ) : ℝ≥0∞ :=
  ∑' a : ℕ, v a * (((a + b + 1).choose a : ℕ) : ℝ≥0∞) * g ^ (a + 1 + (b + 1))

open ENNReal in
noncomputable def Gen (v : ℕ → ℝ≥0∞) (y : ℝ≥0∞) : ℝ≥0∞ := ∑' a : ℕ, v a * y ^ (a + 1)

open ENNReal in
/-- ② 母関数の漸化式（足し算の形）：F_{t+1}(y) + F_t(g) = F_t(g/(1 − g y))。 -/
theorem step_gen (v : ℕ → ℝ≥0∞) (g y : ℝ) (hg : 0 ≤ g) (hy : 0 ≤ y) (hgy : g * y < 1) :
    Gen (step (ENNReal.ofReal g) v) (ENNReal.ofReal y) + Gen v (ENNReal.ofReal g)
      = Gen v (ENNReal.ofReal (g / (1 - g * y))) := by
  unfold Gen step
  have hz0 : 0 ≤ g * y := mul_nonneg hg hy
  -- 左の第一項：和の順序を入れ替える
  have e1 : (∑' b : ℕ, (∑' a : ℕ, v a * (((a + b + 1).choose a : ℕ) : ℝ≥0∞)
        * ENNReal.ofReal g ^ (a + 1 + (b + 1))) * ENNReal.ofReal y ^ (b + 1))
      = ∑' a : ℕ, v a * ENNReal.ofReal g ^ (a + 1) *
          ∑' b : ℕ, (((a + b + 1).choose a : ℕ) : ℝ≥0∞) * ENNReal.ofReal (g * y) ^ (b + 1) := by
    simp_rw [← ENNReal.tsum_mul_right, ← ENNReal.tsum_mul_left]
    rw [ENNReal.tsum_comm]
    congr 1; ext a; congr 1; ext b
    rw [ENNReal.ofReal_mul hg, mul_pow, pow_add]; ring
  rw [e1, ← ENNReal.tsum_add]
  congr 1; ext a
  rw [← mul_add_one, inner_sum a (g * y) hz0 hgy, ← ENNReal.ofReal_pow hg,
    mul_assoc, ← ENNReal.ofReal_mul (by positivity)]
  rw [← ENNReal.ofReal_pow (div_nonneg hg (by linarith)), ← mul_pow]
  congr 3; ring

open ENNReal in
/-- t 段の重み：一点（長さ 1 の輪）から始めて、臨界点 g = 1/2 の帯を t 回かける。 -/
noncomputable def v : ℕ → ℕ → ℝ≥0∞
  | 0 => fun a => if a = 0 then 1 else 0
  | t + 1 => step (ENNReal.ofReal (1 / 2)) (v t)

lemma F_nonneg (t : ℕ) (y : ℝ) (hy0 : 0 ≤ y) (hy1 : y ≤ 1) : 0 ≤ F t y := by
  rw [F_closed t y hy1]
  have : (t : ℝ) * y ≤ t := by nlinarith [Nat.cast_nonneg (α := ℝ) t]
  apply div_nonneg hy0; apply mul_nonneg (by positivity); linarith

open ENNReal in
/-- 数え上げと厳密解をつなぐ：帯の数え上げの重みの母関数は、ちょうど F_t。 -/
theorem Gen_v (t : ℕ) : ∀ y : ℝ, 0 ≤ y → y ≤ 1 →
    Gen (v t) (ENNReal.ofReal y) = ENNReal.ofReal (F t y) := by
  induction t with
  | zero =>
    intro y hy0 _
    unfold Gen v
    rw [tsum_eq_single 0 (fun b hb => by simp [hb])]
    simp [F]
  | succ n ih =>
    intro y hy0 hy1
    have hgy : (1 / 2 : ℝ) * y < 1 := by linarith
    have hs := step_gen (v n) (1 / 2) y (by norm_num) hy0 hgy
    have hM : (1 / 2 : ℝ) / (1 - 1 / 2 * y) = M y := by
      unfold M; field_simp
    rw [hM, ih (1 / 2) (by norm_num) (by norm_num), ih (M y)
      (by unfold M; apply div_nonneg zero_le_one; linarith) (M_le_one hy1)] at hs
    show Gen (step (ENNReal.ofReal (1 / 2)) (v n)) (ENNReal.ofReal y) = _
    have hfin : ENNReal.ofReal (F n (1 / 2)) ≠ ⊤ := ENNReal.ofReal_ne_top
    rw [ENNReal.eq_sub_of_add_eq hfin hs, ← ENNReal.ofReal_sub _ (F_nonneg n _ (by norm_num) (by norm_num))]
    rfl

open ENNReal in
/-- 重みそのものの厳密解：v_t(a) = (1/(t+1)²)·(t/(t+1))^a（長さ l = a+1）。
    母関数を経由せず、帯を一段かけるごとに負の二項級数で直接確かめる。 -/
theorem v_closed (t : ℕ) : ∀ a : ℕ,
    v t a = ENNReal.ofReal ((1 / ((t : ℝ) + 1) ^ 2) * ((t : ℝ) / (t + 1)) ^ a) := by
  induction t with
  | zero =>
    intro a; simp only [v, Nat.cast_zero, zero_add, one_pow, div_one, zero_div, one_mul]
    rcases a with _ | a <;> simp
  | succ n ih =>
    intro b
    show step (ENNReal.ofReal (1 / 2)) (v n) b = _
    unfold step
    set q : ℝ := (n : ℝ) / (n + 1)
    have hq0 : 0 ≤ q := by positivity
    have hq1 : q < 1 := by simp only [q]; rw [div_lt_one (by positivity)]; linarith
    have hx0 : 0 ≤ q / 2 := by positivity
    have hxn : ‖q / 2‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hx0]; linarith
    have h := hasSum_choose_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (b + 1) hxn
    have hterm : ∀ a : ℕ, v n a * (((a + b + 1).choose a : ℕ) : ℝ≥0∞)
        * ENNReal.ofReal (1 / 2) ^ (a + 1 + (b + 1))
        = ENNReal.ofReal ((1 / ((n : ℝ) + 1) ^ 2 * (1 / 2) ^ (b + 2))
            * ((((a + (b + 1)).choose (b + 1) : ℕ) : ℝ) * (q / 2) ^ a)) := by
      intro a
      rw [ih a, ← ENNReal.ofReal_natCast, ← ENNReal.ofReal_pow (by norm_num),
        ← ENNReal.ofReal_mul (by positivity), ← ENNReal.ofReal_mul (by positivity)]
      congr 1
      have hc : (a + b + 1).choose a = (a + (b + 1)).choose (b + 1) := by
        rw [show a + b + 1 = a + (b + 1) by ring]; exact Nat.choose_symm_add
      rw [hc, div_pow]; simp only [q]; ring
    simp_rw [hterm]
    have hnn : ∀ a : ℕ, 0 ≤ (1 / ((n : ℝ) + 1) ^ 2 * (1 / 2) ^ (b + 2))
        * ((((a + (b + 1)).choose (b + 1) : ℕ) : ℝ) * (q / 2) ^ a) := fun a => by positivity
    have h2 := h.mul_left (1 / ((n : ℝ) + 1) ^ 2 * (1 / 2) ^ (b + 2))
    rw [← ENNReal.ofReal_tsum_of_nonneg hnn h2.summable, h2.tsum_eq]
    congr 1
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    have e0 : 1 - q / 2 = ((n : ℝ) + 2) / (2 * ((n : ℝ) + 1)) := by
      simp only [q]; field_simp; ring
    have e1 : 1 / (1 - q / 2) = 2 * ((n : ℝ) + 1) / (n + 2) := by
      rw [e0, one_div_div]
    rw [show (1 : ℝ) / (1 - q / 2) ^ (b + 1 + 1) = (1 / (1 - q / 2)) ^ (b + 2) by
      rw [one_div_pow]]
    rw [e1, mul_assoc, ← mul_pow]
    have e2 : (1 / 2 : ℝ) * (2 * ((n : ℝ) + 1) / (n + 2)) = ((n : ℝ) + 1) / (n + 2) := by
      field_simp
    rw [e2, pow_add]
    push_cast
    rw [show ((n : ℝ) + 1 + 1) = n + 2 by ring]
    field_simp

end CDT
