/-
  b–τ の統一（「進化は計算機」番外編㉟）
  1 ループでは α⁻¹(t) = a − b t/(2π) は直線。湯川の比 R = y_b/y_τ の対数の走りのうち、
  ゲージが寄与する分 ∫ α dt は閉じた式で解け、ln(α⁻¹(t₀)/α⁻¹(t₁)) の (2π/b) 倍になる。
  湯川の寄与が正（ y_t² が押し上げる）なら、R は「ゲージだけ」の値より必ず大きい。
-/
import Mathlib

open Real intervalIntegral

namespace BTau

/-- 1 ループの逆結合定数（直線）。 -/
noncomputable def ainv (a b t : ℝ) : ℝ := a - b * t / (2 * π)

/-- ゲージの寄与の閉じた式：∫_{t₀}^{t₁} α dt = (2π/b) ln(α⁻¹(t₀)/α⁻¹(t₁))。 -/
theorem gauge_integral (a b t₀ t₁ : ℝ) (hb : b ≠ 0)
    (hpos : ∀ t ∈ Set.uIcc t₀ t₁, 0 < ainv a b t) :
    ∫ t in t₀..t₁, 1 / ainv a b t
      = (2 * π / b) * Real.log (ainv a b t₀ / ainv a b t₁) := by
  have hπ : (0:ℝ) < 2 * π := by positivity
  have hder : ∀ t ∈ Set.uIcc t₀ t₁,
      HasDerivAt (fun s => -(2 * π / b) * Real.log (ainv a b s)) (1 / ainv a b t) t := by
    intro t ht
    have h1 : HasDerivAt (fun s => ainv a b s) (-(b / (2 * π))) t := by
      unfold ainv
      have := ((hasDerivAt_id t).const_mul (b / (2 * π))).const_sub a
      convert this using 1
      · funext s; simp only [id]; ring
      · ring
    have h2 := (h1.log (hpos t ht).ne').const_mul (-(2 * π / b))
    convert h2 using 1
    field_simp
  have hcont : ContinuousOn (fun t => 1 / ainv a b t) (Set.uIcc t₀ t₁) := by
    apply ContinuousOn.div continuousOn_const
    · exact (show Continuous (fun t => a - b * t / (2 * π)) by fun_prop).continuousOn
    · intro t ht; exact (hpos t ht).ne'
  rw [integral_eq_sub_of_hasDerivAt hder (hcont.intervalIntegrable)]
  have h0 := hpos t₀ Set.left_mem_uIcc
  have h1 := hpos t₁ Set.right_mem_uIcc
  rw [Real.log_div h0.ne' h1.ne']
  ring

/-- 湯川の寄与が非負なら、比の対数はゲージだけの値以上。 -/
theorem yukawa_pushes_up (lnR₀ G Y : ℝ) (hY : 0 ≤ Y) : lnR₀ + G ≤ lnR₀ + G + Y := by
  linarith

/-- 統一点で R = 1 になるのに湯川が稼ぐべき量は、ちょうど −(ln R₀ + G)。 -/
theorem needed_yukawa (lnR₀ G Y : ℝ) : lnR₀ + G + Y = 0 ↔ Y = -(lnR₀ + G) := by
  constructor <;> intro h <;> linarith

end BTau
