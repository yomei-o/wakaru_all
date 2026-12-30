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

end CDT
