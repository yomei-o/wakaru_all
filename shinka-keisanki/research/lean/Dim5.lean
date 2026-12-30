/-
  次元 5 の陽子崩壊 p → K⁺ν̄（「進化は計算機」番外編㊺）
  c = (−1, 3, −2) の組み合わせ 3α₂⁻¹ − 2α₃⁻¹ − α₁⁻¹ では、X ボソン・Σ・ゲージーノ・完全な SU(5) 多重項の
  スフェルミオンが消え、色つきヒッグス三重項 M_HC と、ヒッグシーノ・重いヒッグスだけが残る。
-/
import Mathlib

namespace Dim5

def cdot (b : Fin 3 → ℚ) : ℚ := -b 0 + 3 * b 1 - 2 * b 2

theorem c_MSSM : cdot ![33/5, 1, -3] = 12/5 := by simp [cdot]; norm_num
theorem c_SM : cdot ![41/10, -19/6, -7] = 2/5 := by simp [cdot]; norm_num
theorem c_X : cdot ![-10, -6, -4] = 0 := by simp [cdot]; norm_num
theorem c_Sigma : cdot ![0, 2, 3] = 0 := by simp [cdot]; norm_num
theorem c_triplet : cdot ![2/5, 0, 1] = -12/5 := by simp [cdot]; norm_num
/-- ウィーノ (0, 4/3, 0) とグルイーノ (0, 0, 2) は打ち消し合う -/
theorem c_gauginos : cdot ![0, 4/3, 2] = 0 := by simp [cdot]; norm_num
/-- 5̄ + 10 のスフェルミオン一式（完全な SU(5) 多重項）は消える -/
theorem c_sfermions : cdot ![1, 1, 1] = 0 := by simp [cdot]; norm_num
/-- ヒッグシーノ (2/5, 2/3, 0) と重いヒッグス (1/10, 1/6, 0) で合計 2：これが −2 ln(M_S/M_Z) の 2 -/
theorem c_higgs : cdot ![2/5, 2/3, 0] + cdot ![1/10, 1/6, 0] = 2 := by simp [cdot]; norm_num

/-- 1 ループ：(12/5) ln M_HC = 定数 + 2 ln M_S なので、ln M_HC の ln M_S に対する傾きは 5/6 -/
theorem slope : (2 : ℚ) / (12/5) = 5/6 := by norm_num

/-- τ ∝ M_S² M_HC² と M_HC ∝ M_S^(5/6) から τ ∝ M_S^(11/3) -/
theorem tau_exponent (A K M : ℝ) (hK : 0 ≤ K) (hM : 0 < M) :
    A * M ^ (2:ℝ) * (K * M ^ ((5:ℝ)/6)) ^ (2:ℝ) = A * K ^ (2:ℝ) * M ^ ((11:ℝ)/3) := by
  have hMp : 0 ≤ M ^ ((5:ℝ)/6) := (Real.rpow_pos_of_pos hM _).le
  rw [Real.mul_rpow hK hMp, ← Real.rpow_mul hM.le]
  have : M ^ (2:ℝ) * M ^ ((5:ℝ)/6 * 2) = M ^ ((11:ℝ)/3) := by
    rw [← Real.rpow_add hM]; norm_num
  calc A * M ^ (2:ℝ) * (K ^ (2:ℝ) * M ^ ((5:ℝ)/6 * 2))
      = A * K ^ (2:ℝ) * (M ^ (2:ℝ) * M ^ ((5:ℝ)/6 * 2)) := by ring
    _ = _ := by rw [this]

/-- 寿命の感度を r 倍にしても、届く M_S は r^(3/11) 倍にしかならない -/
theorem reach (r : ℝ) (hr : 0 < r) : (r ^ ((3:ℝ)/11)) ^ ((11:ℝ)/3) = r := by
  rw [← Real.rpow_mul hr.le]; norm_num

/-- sin 2β = 2t/(1+t²) ≤ 1：tanβ = 1 で最大、大きな tanβ ほど寿命は sin⁴2β で縮む -/
theorem sin2b_le (t : ℝ) : 2 * t / (1 + t ^ 2) ≤ 1 := by
  rw [div_le_one (by positivity)]; nlinarith [sq_nonneg (t - 1)]

end Dim5
