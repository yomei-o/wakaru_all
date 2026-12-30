/-
  3 世代の量子異常と、世代ごとの電荷（「進化は計算機」番外編㊴）
  世代 i の電荷を Q_i u_i d_i L_i e_i とし、量子異常は 3 世代の和で打ち消せばよい。
  ハイパー電荷に L_μ − L_τ や B₁ − B₂ を ε だけ混ぜても、4 本の条件がすべての ε で成立する（混合の条件も含む）：
  量子異常だけでは「ミューオンの電荷 = 電子の電荷」は出ない。
  それを止めるのは、世代をまたぐ質量項（ニュートリノ振動、カビボ混合）。
-/
import Mathlib

namespace Anomaly3

/-- 1 世代の寄与：SU(3)²Y、SU(2)²Y、重力²Y、Y³。 -/
def a3 (Q u d : ℝ) : ℝ := 2 * Q + u + d
def a2 (Q L : ℝ) : ℝ := 3 * Q + L
def ag (Q u d L e : ℝ) : ℝ := 6 * Q + 3 * u + 3 * d + 2 * L + e
def ac (Q u d L e : ℝ) : ℝ := 6 * Q ^ 3 + 3 * u ^ 3 + 3 * d ^ 3 + 2 * L ^ 3 + e ^ 3

/-- L_μ − L_τ を混ぜたハイパー電荷（第 2 世代のレプトンに +ε、第 3 世代に −ε）。 -/
theorem lmu_ltau (ε : ℝ) :
    let Q := (1:ℝ)/6; let u := (-2:ℝ)/3; let d := (1:ℝ)/3
    a3 Q u d + a3 Q u d + a3 Q u d = 0 ∧
    a2 Q (-1/2) + a2 Q (-1/2 + ε) + a2 Q (-1/2 - ε) = 0 ∧
    ag Q u d (-1/2) 1 + ag Q u d (-1/2 + ε) (1 - ε) + ag Q u d (-1/2 - ε) (1 + ε) = 0 ∧
    ac Q u d (-1/2) 1 + ac Q u d (-1/2 + ε) (1 - ε) + ac Q u d (-1/2 - ε) (1 + ε) = 0 := by
  intro Q u d
  simp only [a3, a2, ag, ac, Q, u, d]
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- B₁ − B₂ を混ぜたハイパー電荷（第 1 世代のクォークに +ε/3、第 2 世代に −ε/3）。 -/
theorem b1_b2 (ε : ℝ) :
    let q := ε / 3
    a3 (1/6 + q) (-2/3 - q) (1/3 - q) + a3 (1/6 - q) (-2/3 + q) (1/3 + q) + a3 (1/6) (-2/3) (1/3) = 0 ∧
    a2 (1/6 + q) (-1/2) + a2 (1/6 - q) (-1/2) + a2 (1/6) (-1/2) = 0 ∧
    ag (1/6 + q) (-2/3 - q) (1/3 - q) (-1/2) 1 + ag (1/6 - q) (-2/3 + q) (1/3 + q) (-1/2) 1
      + ag (1/6) (-2/3) (1/3) (-1/2) 1 = 0 ∧
    ac (1/6 + q) (-2/3 - q) (1/3 - q) (-1/2) 1 + ac (1/6 - q) (-2/3 + q) (1/3 + q) (-1/2) 1
      + ac (1/6) (-2/3) (1/3) (-1/2) 1 = 0 := by
  intro q
  simp only [a3, a2, ag, ac, q]
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- 電荷 = T₃ + Y。L_μ − L_τ を混ぜると、ミューオンの電荷は −1 + ε。 -/
theorem muon_charge (ε : ℝ) : (-1/2 : ℝ) + (-1/2 + ε) = -1 + ε := by ring

/-- ニュートリノの質量（ワインバーグ演算子 L_i L_j H H）の電荷は Y_{L_i} + Y_{L_j} + 1。
    e–μ の項は ε、e–τ の項は −ε。どちらかが（振動の観測どおり）ゼロでないなら ε = 0。 -/
theorem weinberg_emu (ε : ℝ) : (-1/2 : ℝ) + (-1/2 + ε) + 1 = ε := by ring
theorem weinberg_etau (ε : ℝ) : (-1/2 : ℝ) + (-1/2 - ε) + 1 = -ε := by ring
theorem weinberg_mutau (ε : ℝ) : (-1/2 + ε : ℝ) + (-1/2 - ε) + 1 = 0 := by ring

/-- e–μ（または e–τ）の質量項が許される ⇔ ε = 0。 -/
theorem oscillation_forces (ε : ℝ) (h : (-1/2 : ℝ) + (-1/2 + ε) + 1 = 0) : ε = 0 := by linarith

/-- 許される項が ee と μτ（と μμ、ττ は ±2ε で禁止）だけなら、電子ニュートリノは混ざらない：
    質量行列 [[a,0,0],[0,0,b],[0,b,0]] は e 方向を固有ベクトルに持つ。 -/
theorem e_decouples (a b : ℝ) :
    Matrix.mulVec !![a, 0, 0; 0, 0, b; 0, b, 0] ![1, 0, 0] = a • ![(1:ℝ), 0, 0] := by
  ext i; fin_cases i <;> simp [Matrix.mulVec, dotProduct, Fin.sum_univ_three]

/-- クォーク：カビボ混合 Q₁ H d₂ の電荷は (1/6 + ε/3) − 1/2 + (1/3 + ε/3) = 2ε/3。 -/
theorem cabibbo (ε : ℝ) : (1/6 + ε/3 : ℝ) + (-1/2) + (1/3 + ε/3) = 2 * ε / 3 := by ring
theorem cabibbo_forces (ε : ℝ) (h : 2 * ε / 3 = 0) : ε = 0 := by linarith

end Anomaly3
