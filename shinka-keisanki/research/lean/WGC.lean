/-
  弱い重力予想（「進化は計算機」番外編㉙）
  荷電粒子を積分すると光子の自己相互作用 (F²)² が正の係数で出る（オイラー–ハイゼンベルク）。
  磁荷 P のブラックホール（G = 1）の計量関数 f(r) = 1 − 2M/r + P²/r² − 2γP⁴/r⁶（γ > 0）。
  (1) M = P − γ/P のとき r = P が外側の地平線（f(P) = 0、r > P で f > 0、f'(P) > 0）
      ⇒ 電荷 P、質量 P − γ/P < P のブラックホールがある：電荷のほうが重さより大きい。
  (2) 一般の変分の不等式：積分して消すと作用は下がり、下がった関数の最小値は下がる。
-/
import Mathlib

namespace WGC

noncomputable def f (M P γ r : ℝ) : ℝ := 1 - 2 * M / r + P ^ 2 / r ^ 2 - 2 * γ * P ^ 4 / r ^ 6

theorem horizon_at_P (P γ : ℝ) (hP : 0 < P) : f (P - γ / P) P γ P = 0 := by
  unfold f; field_simp; ring

theorem outside_positive (P γ r : ℝ) (hP : 0 < P) (hγ : 0 < γ) (hr : P < r) :
    0 < f (P - γ / P) P γ r := by
  have hr0 : 0 < r := hP.trans hr
  -- f = (1 − P/r)² + 2γ (1/(P r) − P⁴/r⁶)
  have key : f (P - γ / P) P γ r
      = (1 - P / r) ^ 2 + 2 * γ * (r ^ 5 - P ^ 5) / (P * r ^ 6) := by
    unfold f; field_simp; ring
  rw [key]
  have h5 : P ^ 5 < r ^ 5 := by gcongr
  have : 0 < 2 * γ * (r ^ 5 - P ^ 5) / (P * r ^ 6) := by
    apply div_pos (by nlinarith) (by positivity)
  nlinarith [sq_nonneg (1 - P / r)]

/-- 地平線での傾き f'(P) = 10γ/P³ > 0（温度が正：極限ではなく、まだ余裕のある地平線）。 -/
theorem slope_at_P (P γ : ℝ) (hP : 0 < P) (hγ : 0 < γ) :
    0 < 2 * (P - γ / P) / P ^ 2 - 2 * P ^ 2 / P ^ 3 + 12 * γ * P ^ 4 / P ^ 7 := by
  have : 2 * (P - γ / P) / P ^ 2 - 2 * P ^ 2 / P ^ 3 + 12 * γ * P ^ 4 / P ^ 7 = 10 * γ / P ^ 3 := by
    field_simp; ring
  rw [this]; positivity

/-- 弱い重力予想の向き：γ > 0 なら、電荷 P が質量 M = P − γ/P を上回るブラックホールがある。 -/
theorem charge_exceeds_mass (P γ : ℝ) (hP : 0 < P) (hγ : 0 < γ) (hsmall : γ < P ^ 2) :
    0 < P - γ / P ∧ 1 < P / (P - γ / P) ∧ f (P - γ / P) P γ P = 0 ∧
      ∀ r, P < r → 0 < f (P - γ / P) P γ r := by
  have hM : 0 < P - γ / P := by
    rw [sub_pos, div_lt_iff₀ hP]; nlinarith
  refine ⟨hM, ?_, horizon_at_P P γ hP, fun r hr => outside_positive P γ r hP hγ hr⟩
  rw [one_lt_div hM]; linarith [div_pos hγ hP]

/-- 変分の不等式：重い場 χ を消した有効作用 inf_χ I(φ, χ) は、χ = 0 を入れた値以下。 -/
theorem integrate_out_le {X : Type*} (I : X → ℝ) (x0 : X) (hb : BddBelow (Set.range I)) :
    ⨅ x, I x ≤ I x0 := ciInf_le hb x0

/-- 包絡線：関数が下がれば、その最小値（極限の質量）も下がる。 -/
theorem min_decreases {R : Type*} [Nonempty R] (M0 δ : R → ℝ) (hδ : ∀ r, δ r ≤ 0)
    (hb' : BddBelow (Set.range fun r => M0 r + δ r)) :
    ⨅ r, (M0 r + δ r) ≤ ⨅ r, M0 r := by
  apply le_ciInf; intro r
  exact (ciInf_le hb' r).trans (by linarith [hδ r])

end WGC
