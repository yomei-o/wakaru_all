/-
  結合定数の統一（「進化は計算機」番外編㉛）
  1 ループでは α_i⁻¹(t) = a_i − b_i t（t = ln(μ/M_Z)/2π）は直線。三本が一点で交わる条件は B 検定。
-/
import Mathlib

namespace Unify

/-- 三本の直線 a_i − b_i t が一点で交わる ⇔ (a₃ − a₂)(b₂ − b₁) = (a₂ − a₁)(b₃ − b₂)（b₁ ≠ b₂）。 -/
theorem concurrent_iff (a₁ a₂ a₃ b₁ b₂ b₃ : ℝ) (h : b₁ ≠ b₂) :
    (∃ t, a₁ - b₁ * t = a₂ - b₂ * t ∧ a₂ - b₂ * t = a₃ - b₃ * t)
      ↔ (a₃ - a₂) * (b₂ - b₁) = (a₂ - a₁) * (b₃ - b₂) := by
  have hb : b₂ - b₁ ≠ 0 := sub_ne_zero.2 (Ne.symm h)
  constructor
  · rintro ⟨t, h1, h2⟩
    have ht : a₂ - a₁ = (b₂ - b₁) * t := by linarith
    have ht' : a₃ - a₂ = (b₃ - b₂) * t := by linarith
    rw [ht, ht']; ring
  · intro hc
    refine ⟨(a₂ - a₁) / (b₂ - b₁), ?_, ?_⟩
    · field_simp; ring
    · have : (a₃ - a₂) = (b₃ - b₂) * ((a₂ - a₁) / (b₂ - b₁)) := by
        field_simp; linarith
      linarith

/-- 標準模型の B = (b₃ − b₂)/(b₂ − b₁) = 115/218、超対称（MSSM）は 5/7。 -/
theorem B_SM : ((-7 : ℚ) - (-19/6)) / ((-19/6) - 41/10) = 115 / 218 := by norm_num
theorem B_MSSM : ((-3 : ℚ) - 1) / (1 - 33/5) = 5 / 7 := by norm_num

/-- B 検定：測定値 B_exp が範囲 [0.715, 0.720] にあれば、MSSM の 5/7 とは 0.006 以内、標準模型の 115/218 とは 0.18 以上離れる。 -/
theorem B_test (B : ℝ) (h1 : 0.715 ≤ B) (h2 : B ≤ 0.720) :
    |B - 5 / 7| < 0.006 ∧ 0.18 < |B - 115 / 218| := by
  constructor
  · rw [abs_lt]; constructor <;> norm_num <;> linarith
  · rw [lt_abs]; left; norm_num; linarith

/-! ### 統一理論の帰結（番外編㉝） -/

/-- 電荷の量子化：SU(5) の 5̄ の電荷の和は 0（生成子は跡がゼロ）。d̄ が三色、e、ν なら、
    3 q_d̄ + q_e + q_ν = 0、q_ν = 0 ⇒ q_d̄ = −q_e/3。 -/
theorem charge_quantization (qd qe qν : ℚ) (htr : 3 * qd + qe + qν = 0) (hν : qν = 0) :
    qd = -qe / 3 := by
  subst hν; linarith

/-- 統一点のワインバーグ角：5̄ の上で Σ T₃² / Σ Q² = 3/8。
    T₃ = (0,0,0,1/2,−1/2)、Q = (1/3,1/3,1/3,−1,0)。 -/
theorem weinberg_gut :
    ((0:ℚ)^2 + 0^2 + 0^2 + (1/2)^2 + (-1/2)^2) / ((1/3)^2 + (1/3)^2 + (1/3)^2 + (-1)^2 + 0^2)
      = 3 / 8 := by norm_num

/-- ディラックの量子化 e g = 2π の最小の磁荷では g²/4π = 1/(4α)（α = e²/4π）。 -/
theorem dirac_strength (e : ℝ) (he : 0 < e) :
    (2 * Real.pi / e) ^ 2 / (4 * Real.pi) = 1 / (4 * (e ^ 2 / (4 * Real.pi))) := by
  have := Real.pi_pos; field_simp; ring

/-- 単極子がブラックホールにならない：質量 M = M_X/α、芯の半径 1/M_X、2 G M ≤ 1/M_X
    （G = 1/M_Pl²）⇔ M_X² ≤ (α/2) M_Pl²。磁荷版の弱い重力予想 Λ ≲ g M_Pl の形。 -/
theorem monopole_not_bh (MX α Mpl : ℝ) (hX : 0 < MX) (hα : 0 < α) (hP : 0 < Mpl) :
    2 * (MX / α) / Mpl ^ 2 ≤ 1 / MX ↔ MX ^ 2 ≤ α / 2 * Mpl ^ 2 := by
  rw [div_le_div_iff₀ (by positivity) hX]
  constructor
  · intro h
    have : 2 * MX * MX ≤ α * Mpl ^ 2 := by
      have h' : 2 * (MX / α) * MX ≤ Mpl ^ 2 := by linarith
      rw [show 2 * (MX / α) * MX = 2 * MX ^ 2 / α by ring, div_le_iff₀ hα] at h'
      nlinarith
    nlinarith
  · intro h
    have : 2 * (MX / α) * MX ≤ Mpl ^ 2 := by
      rw [show 2 * (MX / α) * MX = 2 * MX ^ 2 / α by ring, div_le_iff₀ hα]; nlinarith
    linarith

/-! ### 超対称のしきい値（番外編㉞） -/

/-- 1 ループ、しきい値 s = ln(M_S/M_Z)/2π までは標準模型の傾き bS、上は MSSM の傾き bM。
    上の区間で一点に交わる条件を α₃⁻¹(M_Z) について解くと
    a₃ = a₂ + B_M (a₂ − a₁) + s · [(bS₃ − bS₂) − B_M (bS₂ − bS₁)]、B_M = 5/7。
    その s の係数は 19/14 > 0：超対称が重いほど α₃⁻¹ の予言は上がり、α_s は下がる。 -/
theorem threshold_slope :
    ((-7 : ℚ) - (-19/6)) - 5/7 * ((-19/6) - 41/10) = 19 / 14 := by norm_num

theorem threshold_prediction (a₁ a₂ s : ℝ) :
    let bS₁ : ℝ := 41/10; let bS₂ : ℝ := -19/6; let bS₃ : ℝ := -7
    let bM₁ : ℝ := 33/5; let bM₂ : ℝ := 1; let bM₃ : ℝ := -3
    let a₃ := a₂ + 5/7 * (a₂ - a₁) + s * 19/14
    -- しきい値での値
    let d₁ := a₁ - bS₁ * s; let d₂ := a₂ - bS₂ * s; let d₃ := a₃ - bS₃ * s
    (d₃ - d₂) * (bM₂ - bM₁) = (d₂ - d₁) * (bM₃ - bM₂) := by
  intro bS₁ bS₂ bS₃ bM₁ bM₂ bM₃ a₃ d₁ d₂ d₃
  simp only [d₁, d₂, d₃, a₃, bS₁, bS₂, bS₃, bM₁, bM₂, bM₃]; ring

end Unify
