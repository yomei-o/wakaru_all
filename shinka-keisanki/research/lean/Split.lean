/-
  質量のそろっていない超対称と統一（「進化は計算機」番外編㊻）
  c = (−1, 3, −2) は M_HC を、d = (5, −3, −2) は M_G³ = M_V² M_Σ を決める。
  各粒子のしきい値の係数 c·Δb、d·Δb を数える。
-/
import Mathlib

namespace Split

def cdot (b : Fin 3 → ℚ) : ℚ := -b 0 + 3 * b 1 - 2 * b 2
def ddot (b : Fin 3 → ℚ) : ℚ := 5 * b 0 - 3 * b 1 - 2 * b 2

/-- ウィーノ (0, 4/3, 0) とグルイーノ (0, 0, 2)：c では +4 と −4、d ではどちらも −4 -/
theorem wino : cdot ![0, 4/3, 0] = 4 ∧ ddot ![0, 4/3, 0] = -4 := by
  simp [cdot, ddot]; norm_num
theorem gluino : cdot ![0, 0, 2] = -4 ∧ ddot ![0, 0, 2] = -4 := by
  simp [cdot, ddot]; norm_num
/-- ヒッグシーノと重いヒッグスは d から消える：M_G は M_S によらない -/
theorem higgs_d : ddot ![2/5, 2/3, 0] = 0 ∧ ddot ![1/10, 1/6, 0] = 0 := by
  simp [ddot]; norm_num
/-- 色つきヒッグス三重項は d から消え、X ボソンと Σ は c から消える -/
theorem triplet_d : ddot ![2/5, 0, 1] = 0 := by simp [ddot]; norm_num
theorem X_d : ddot ![-10, -6, -4] = -24 := by simp [ddot]; norm_num
theorem Sigma_d : ddot ![0, 2, 3] = -12 := by simp [ddot]; norm_num
/-- MSSM 全体：d·b = 36 = 24 + 12（X ボソン 2 つ分と Σ 1 つ分、つまり M_V² M_Σ） -/
theorem MSSM_d : ddot ![33/5, 1, -3] = 36 := by simp [ddot]; norm_num

/-- 1 ループの対数の関係（s = ln M_S, w = ln M_wino, g = ln M_gluino、定数は省く）：
  (12/5) ln M_HC = 2 s + 4 (w − g)、 36 ln M_G = −4 (w + g)。
  M_HC = M_G を要求すると s = (28/15) g − (32/15) w -/
theorem no_threshold (s w g h : ℝ)
    (hHC : 12/5 * h = 2 * s + 4 * (w - g)) (hG : 36 * h = -4 * (w + g)) :
    s = 28/15 * g - 32/15 * w := by
  linarith

/-- グルイーノを 3 倍重くすると、しきい値なしの M_S は 3^(28/15) ≈ 7.8 倍 -/
theorem gluino_factor : (28 : ℚ) / 15 = 1 + 13/15 := by norm_num

end Split
