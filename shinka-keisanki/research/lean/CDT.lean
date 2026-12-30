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

end CDT
