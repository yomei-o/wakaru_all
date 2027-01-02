/-
  質量の根（「進化は計算機」番外編 105）
  88 の学習率 η_R は歩幅（長さ）、94 の学習率 η_S は拡散（長さ²）。η_R² = 2 η_S。
-/
import Mathlib

namespace RootMass

/-- 88 の関係 m = ħ/η_R² は、η_R² = 2η_S を入れると m = ħ/(2η_S)：質量は SGD の学習率の逆数 -/
theorem root (hb etaR etaS m : ℝ) (hR : etaR ^ 2 = 2 * etaS)
    (hm : m = hb / etaR ^ 2) : m = hb / (2 * etaS) := by
  rw [hm, hR]

/-- 歩幅の 2 乗は、コンプトン長と光の 1 回の歩みの積：2η_S = λ_C · (c Δτ) -/
theorem geo_mean (hb m c dt : ℝ) (hm : 0 < m) (hc : 0 < c) :
    2 * (hb * dt / (2 * m)) = (hb / (m * c)) * (c * dt) := by
  field_simp

/-- η_S = C·t^(−p) なら m = (ħ/2C)·t^p：学習率を 1/t で下げることと、質量 ∝ t は同じこと -/
theorem mass_power (hb C p t : ℝ) (hC : 0 < C) (ht : 0 < t) :
    hb / (2 * (C * t ^ (-p))) = hb / (2 * C) * t ^ p := by
  rw [Real.rpow_neg ht.le]
  have : 0 < t ^ p := Real.rpow_pos_of_pos ht p
  field_simp

/-- SGLD（ウェリング–テー）の条件：Σ η = ∞ かつ Σ η² < ∞ を η = 1/n^p で満たすのは 1/2 < p ≤ 1 だけ。
    質量 ∝ t^p なので、質量の伸びは √t より速く、t より遅くない：c·t=一定（p = 1）が端 -/
theorem sgld_window (p : ℝ) :
    (¬ Summable (fun n : ℕ => 1 / (n : ℝ) ^ p) ∧ Summable (fun n : ℕ => 1 / (n : ℝ) ^ (2 * p)))
      ↔ (1 / 2 < p ∧ p ≤ 1) := by
  rw [Real.summable_one_div_nat_rpow, Real.summable_one_div_nat_rpow]
  constructor
  · rintro ⟨h1, h2⟩; push Not at h1; constructor <;> linarith
  · rintro ⟨h1, h2⟩; refine ⟨by push Not; linarith, by linarith⟩

end RootMass
