/-
  一世代は一つの組に収まる（「進化は計算機」番外編㊶）
  SU(N) の対角な生成子 T = diag(t₁, …, t_N)（Σ tᵢ = 0）で、量子異常は Tr T³。
  基本表現 N：Σ tᵢ³。反対称 2 階（N(N−1)/2 次元）：Σ_{i<j} (tᵢ + tⱼ)³ = (N − 4) Σ tᵢ³。
  SU(5) では 10 の係数は 1、5̄ は −1 で、5̄ + 10 はちょうど打ち消す。
-/
import Mathlib

open Finset BigOperators

namespace SU5

/-- 全ての順序対の和から対角を引くと、反対称 2 階の 2 倍：= 2(N − 4) Σ tᵢ³。 -/
theorem antisym_anomaly (N : ℕ) (t : Fin N → ℝ) (h : ∑ i, t i = 0) :
    (∑ i, ∑ j, (t i + t j) ^ 3) - ∑ i, (2 * t i) ^ 3 = 2 * ((N : ℝ) - 4) * ∑ i, t i ^ 3 := by
  have e : ∀ i j, (t i + t j) ^ 3
      = t i ^ 3 + 3 * t i ^ 2 * t j + 3 * t i * t j ^ 2 + t j ^ 3 := fun i j => by ring
  simp only [e, sum_add_distrib]
  have h1 : ∑ i : Fin N, ∑ _j : Fin N, t i ^ 3 = N * ∑ i, t i ^ 3 := by
    simp [sum_const, card_univ, Fintype.card_fin, mul_sum]
  have h2 : ∑ i : Fin N, ∑ j : Fin N, 3 * t i ^ 2 * t j = 0 := by
    simp [← mul_sum, h]
  have h3 : ∑ i : Fin N, ∑ j : Fin N, 3 * t i * t j ^ 2 = 0 := by
    simp_rw [← mul_sum]; rw [← sum_mul, ← mul_sum, h]; ring
  have h4 : ∑ _i : Fin N, ∑ j : Fin N, t j ^ 3 = N * ∑ j, t j ^ 3 := by
    simp [sum_const, card_univ, Fintype.card_fin]
  have h5 : ∑ i : Fin N, (2 * t i) ^ 3 = 8 * ∑ i, t i ^ 3 := by
    rw [mul_sum]; congr 1; ext i; ring
  rw [h1, h2, h3, h4, h5]; ring

/-- SU(5) のハイパー電荷の生成子 diag(−1/3, −1/3, −1/3, 1/2, 1/2)。 -/
noncomputable def Y : Fin 5 → ℝ := ![-1/3, -1/3, -1/3, 1/2, 1/2]

theorem Y_traceless : ∑ i, Y i = 0 := by
  simp [Y, Fin.sum_univ_five]; norm_num

/-- 5̄（電荷 −Y）と 10（電荷 Yᵢ + Yⱼ、i<j）の Y³ の和は 0。10 の 10 成分を書き下す。 -/
theorem five_bar_plus_ten :
    (∑ i, (-Y i) ^ 3) +
    ((Y 0 + Y 1) ^ 3 + (Y 0 + Y 2) ^ 3 + (Y 1 + Y 2) ^ 3 +
     (Y 0 + Y 3) ^ 3 + (Y 0 + Y 4) ^ 3 + (Y 1 + Y 3) ^ 3 + (Y 1 + Y 4) ^ 3 +
     (Y 2 + Y 3) ^ 3 + (Y 2 + Y 4) ^ 3 + (Y 3 + Y 4) ^ 3) = 0 := by
  simp [Y, Fin.sum_univ_five]; norm_num

/-- 10 の中身：3 個の −2/3（反アップ）、6 個の 1/6（クォーク二重項）、1 個の 1（反電子）。
    5̄ の中身：3 個の 1/3（反ダウン）、2 個の −1/2（レプトン二重項）。 -/
theorem ten_content :
    Y 0 + Y 1 = -2/3 ∧ Y 0 + Y 3 = 1/6 ∧ Y 3 + Y 4 = 1 ∧ -Y 0 = 1/3 ∧ -Y 3 = -1/2 := by
  simp [Y]; norm_num

/-- 一般の N では 5̄ 型と 10 型が打ち消すのは N − 4 = 1、すなわち N = 5 のときだけ。 -/
theorem only_five (N : ℕ) (h : (N : ℝ) - 4 = 1) : N = 5 := by
  have : (N : ℝ) = 5 := by linarith
  exact_mod_cast this

/-- SO(10) の 16 = 10 + 5̄ + 1：右巻きニュートリノ（Y = 0）を足しても Y³ の和は 0 のまま、
    B − L（10：Q 1/3、ū −1/3、ē 1；5̄：d̄ −1/3、L −1；1：ν̄ 1）の 3 乗の和も 0。 -/
theorem sixteen_BL :
    6 * (1/3 : ℝ) ^ 3 + 3 * (-1/3) ^ 3 + 1 ^ 3 + 3 * (-1/3) ^ 3 + 2 * (-1) ^ 3 + 1 ^ 3 = 0 ∧
    6 * (1/3 : ℝ) + 3 * (-1/3) + 1 + 3 * (-1/3) + 2 * (-1) + 1 = 0 := by
  norm_num

end SU5
