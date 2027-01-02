/-
  繰り込み群は、解像度を落として学び直すこと（「進化は計算機」番外編 93）
  学び直しの写像 K ↦ K'。固定点 K* の近くで K' − K* ≈ λ(K − K*)。解像度を b 倍粗くすると相関長は 1/b 倍、
  だから ξ ∝ |K − K*|^(−ν)、ν = ln b / ln λ
-/
import Mathlib

namespace RGLearn

/-- 線形化した学び直し：固定点からのずれは n 回で λⁿ 倍 -/
theorem iterate_dev (lam Ks K : ℝ) (n : ℕ) :
    (fun x => Ks + lam * (x - Ks))^[n] K - Ks = lam ^ n * (K - Ks) := by
  induction n generalizing K with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply, ih]; ring

/-- λ > 1 なら、固定点以外は離れていく（臨界点は不安定な固定点：わずかなずれが粗い解像度で拡大する） -/
theorem unstable (lam d : ℝ) (hl : 1 < lam) (hd : d ≠ 0) (n : ℕ) (hn : 0 < n) :
    |d| < |lam ^ n * d| := by
  rw [abs_mul, abs_of_pos (pow_pos (by linarith : (0:ℝ) < lam) n)]
  have : 1 < lam ^ n := one_lt_pow₀ hl (by omega)
  have hd' : 0 < |d| := abs_pos.2 hd
  nlinarith

/-- 指数：ν = ln b / ln λ。2 次元イジング（b = 2）で λ = 2 なら ν = 1 -/
theorem nu_ising : Real.log 2 / Real.log 2 = 1 := by
  have : Real.log 2 ≠ 0 := by positivity
  field_simp

/-- 相関長の整合：ずれ d が λ 倍になると相関長は 1/b 倍。ξ = C·d^(−ν)、ν = ln b/ln λ なら (λd)^(−ν) = d^(−ν)/b -/
theorem corr_consistent (b lam d : ℝ) (hb : 1 < b) (hl : 1 < lam) (hd : 0 < d) :
    (lam * d) ^ (-(Real.log b / Real.log lam)) = d ^ (-(Real.log b / Real.log lam)) / b := by
  have hlp : 0 < lam := by linarith
  have hlog : Real.log lam ≠ 0 := (Real.log_pos hl).ne'
  rw [Real.mul_rpow hlp.le hd.le]
  have : lam ^ (-(Real.log b / Real.log lam)) = 1 / b := by
    rw [Real.rpow_def_of_pos hlp]
    have : Real.log lam * (-(Real.log b / Real.log lam)) = -Real.log b := by field_simp
    rw [this, Real.exp_neg, Real.exp_log (by linarith)]; ring
  rw [this]; ring

end RGLearn
