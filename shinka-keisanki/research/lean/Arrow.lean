/-
  時間の矢は、有限の桁の計算機から（「進化は計算機」番外編 98）
  ずれ ε が e^{λt} で育ち、許容 δ に届く時刻 t* = ln(δ/ε)/λ
-/
import Mathlib

namespace Arrow

theorem reach (ε δ lam : ℝ) (hε : 0 < ε) (hδ : 0 < δ) (hl : 0 < lam) :
    ε * Real.exp (lam * (Real.log (δ / ε) / lam)) = δ := by
  have : lam * (Real.log (δ / ε) / lam) = Real.log (δ / ε) := by field_simp
  rw [this, Real.exp_log (by positivity)]; field_simp

/-- 桁を 1000 倍細かくしても（ε → ε/1000）、逆回しできる時間は ln 1000/λ だけしか延びない（足し算） -/
theorem log_gain (ε δ lam : ℝ) (hε : 0 < ε) (hδ : 0 < δ) (hl : 0 < lam) :
    Real.log (δ / (ε / 1000)) / lam - Real.log (δ / ε) / lam = Real.log 1000 / lam := by
  have h1 : δ / (ε / 1000) = (δ / ε) * 1000 := by field_simp
  rw [h1, Real.log_mul (by positivity) (by norm_num)]; ring

/-- ビット数 n の計算機（ε = 2^(−n)）：逆回しできる時間は n に比例（n·ln2/λ ＋ 一定） -/
theorem bits_linear (n : ℕ) (δ lam : ℝ) (hδ : 0 < δ) (hl : 0 < lam) :
    Real.log (δ / (2:ℝ)^(-(n:ℤ))) / lam = (Real.log δ + n * Real.log 2) / lam := by
  rw [Real.log_div hδ.ne' (by positivity), zpow_neg, zpow_natCast, Real.log_inv, Real.log_pow]; ring

end Arrow
