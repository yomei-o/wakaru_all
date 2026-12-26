/-
  ES のガウス平滑化 = 熱核（虚時間の自由粒子の伝播関数）
  フーリエ成分 e^{ik θ} は平滑化で e^{-k²σ²/2} 倍される（固有関数）。
  量子回路の期待値 f(θ) は各パラメータについて周波数 0, ±1 の三角多項式なので、
  ES の地形は f を項ごとに減衰させたものになる。
-/
import Mathlib

open MeasureTheory ProbabilityTheory Complex
open scoped NNReal

namespace HeatMode

/-- フーリエ成分の平滑化：E_z[e^{ik(θ+σz)}] = e^{-k²σ²/2} e^{ikθ}（z ~ N(0,1)）。 -/
theorem smooth_mode (k θ σ : ℝ) :
    ∫ x, cexp (k * (θ + σ * x) * I) ∂(gaussianReal 0 1)
      = cexp (-((k * σ : ℝ) : ℂ) ^ 2 / 2) * cexp (k * θ * I) := by
  have h : ∀ x : ℝ, cexp (k * (θ + σ * x) * I)
      = cexp (k * θ * I) * cexp (((k * σ : ℝ) : ℂ) * x * I) := by
    intro x; rw [← Complex.exp_add]; congr 1; push_cast; ring
  simp_rw [h]
  rw [integral_const_mul, ← charFun_apply_real, charFun_gaussianReal, mul_comm]
  congr 1
  simp only [Complex.ofReal_zero, mul_zero, zero_mul, NNReal.coe_one, Complex.ofReal_one,
    one_mul, zero_sub, neg_div]

/-- 実数版：E_z[cos(θ+σz)] = e^{-σ²/2} cos θ。 -/
theorem smooth_cos (θ σ : ℝ) :
    ∫ x, Real.cos (θ + σ * x) ∂(gaussianReal 0 1) = Real.exp (-σ ^ 2 / 2) * Real.cos θ := by
  have h := congrArg Complex.re (smooth_mode 1 θ σ)
  have hint : Integrable (fun x : ℝ ↦ cexp ((1:ℝ) * (θ + σ * x) * I)) (gaussianReal 0 1) := by
    apply Integrable.of_bound (C := 1)
    · fun_prop
    · filter_upwards with x
      rw [Complex.norm_exp]; simp
  have hre := integral_re hint
  simp only [RCLike.re_to_complex] at hre
  rw [← hre] at h
  have e1 : ∀ x : ℝ, (cexp ((1:ℝ) * (θ + σ * x) * I)).re = Real.cos (θ + σ * x) := by
    intro x
    rw [show ((1:ℝ):ℂ) * (θ + σ * x) * I = ((θ + σ * x : ℝ) : ℂ) * I by push_cast; ring]
    exact Complex.exp_ofReal_mul_I_re _
  simp_rw [e1] at h
  rw [h]
  rw [show -(((1 * σ : ℝ)) : ℂ) ^ 2 / 2 = ((-σ ^ 2 / 2 : ℝ) : ℂ) by push_cast; ring,
    show ((1:ℝ) : ℂ) * θ * I = (θ : ℂ) * I by push_cast; ring,
    ← Complex.ofReal_exp, Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]

end HeatMode
