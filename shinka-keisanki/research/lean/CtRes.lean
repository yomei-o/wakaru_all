/-
  c·t=一定 の絵で、初期の宇宙の解像度とあいまいさ（「進化は計算機」番外編 85）
-/
import Mathlib

namespace CtRes

/-- 放射期：地平線 R ∝ t、温度 T ∝ t^(−1/2)。使用率 S/S_max ∝ T³R³/R² = T³R ∝ 1/√t は時間とともに下がる -/
theorem usage_falls (t₁ t₂ : ℝ) (h1 : 0 < t₁) (h : t₁ < t₂) : 1 / Real.sqrt t₂ < 1 / Real.sqrt t₁ :=
  one_div_lt_one_div_of_lt (Real.sqrt_pos.2 h1) (Real.sqrt_lt_sqrt h1.le h)

/-- 地平線の中の熱のビット S ∝ T³R³ ∝ t^(3/2) は時間とともに増える（初期ほどあいまいの絶対量は少ない） -/
theorem bits_grow (t₁ t₂ : ℝ) (h1 : 0 < t₁) (h : t₁ < t₂) : t₁ * Real.sqrt t₁ < t₂ * Real.sqrt t₂ :=
  mul_lt_mul h (Real.sqrt_le_sqrt h.le) (Real.sqrt_pos.2 h1) (by linarith)

/-- 質量の絵（m̃ = m·t/t₀、温度は固定）：kT/(m̃c²) は t に反比例して下がる。比なので標準の絵と同じ値 -/
theorem mass_frame (kT m t t₀ : ℝ) (hm : 0 < m) (ht : 0 < t) (h0 : 0 < t₀) :
    kT / (m * (t / t₀)) = (kT / m) * (t₀ / t) := by
  field_simp

end CtRes
