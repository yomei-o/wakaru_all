/-
  物理の LOD：大きさごとに計算方法を変える（「進化は計算機」番外編 54）
-/
import Mathlib

namespace LOD

/-- 量子（プランク）の式は古典（レイリー–ジーンズ）の式を超えない：x/(eˣ − 1) ≤ 1（x = hν/kT > 0） -/
theorem planck_le_classical (x : ℝ) (hx : 0 < x) : x / (Real.exp x - 1) ≤ 1 := by
  have h := Real.add_one_le_exp x
  have hpos : 0 < Real.exp x - 1 := by have := Real.add_one_lt_exp hx.ne'; linarith
  rw [div_le_one hpos]; linarith

/-- 古典の式は大きな振動数で多項式的に増え続ける：ν² ≥ N にいくらでもできる（発散） -/
theorem classical_unbounded (N : ℝ) : ∃ ν : ℝ, N ≤ ν ^ 2 := ⟨|N| + 1, by nlinarith [abs_nonneg N, le_abs_self N]⟩

/-- フェルミ理論の断面積 G² s は、ユニタリティの上限 C/s をいつか超える（s > 0、G ≠ 0、C > 0） -/
theorem fermi_breaks (G C : ℝ) (hG : G ≠ 0) (hC : 0 < C) : ∃ s : ℝ, 0 < s ∧ C / s < G ^ 2 * s := by
  have hG2 : 0 < G ^ 2 := by positivity
  refine ⟨C / G ^ 2 + 1, by positivity, ?_⟩
  set s := C / G ^ 2 + 1 with hs
  have hspos : 0 < s := by positivity
  rw [div_lt_iff₀ hspos]
  have : C < G ^ 2 * s := by
    rw [hs, mul_add, mul_div_cancel₀ _ hG2.ne']; linarith
  have hs1 : 1 ≤ s := by rw [hs]; have : 0 ≤ C / G ^ 2 := by positivity
                         linarith
  have : G ^ 2 * s * 1 ≤ G ^ 2 * s * s := mul_le_mul_of_nonneg_left hs1 (by positivity)
  linarith

/-- 重心のまわりの双極子は消える：Σ mᵢ (xᵢ − X) = 0、X = Σ mᵢ xᵢ / Σ mᵢ。だから遠くでは 1 点で近似でき、誤差は 2 次から -/
theorem dipole_zero {n : ℕ} (m x : Fin n → ℝ) (hM : ∑ i, m i ≠ 0) :
    ∑ i, m i * (x i - (∑ j, m j * x j) / ∑ j, m j) = 0 := by
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
  field_simp
  ring

end LOD
