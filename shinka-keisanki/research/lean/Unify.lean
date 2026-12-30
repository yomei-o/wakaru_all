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

end Unify
