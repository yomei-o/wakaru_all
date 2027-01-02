/-
  量子版の時間の矢：ħ は宇宙の計算機の桁か（「進化は計算機」番外編 99）
-/
import Mathlib

namespace QArrow

/-- ユニタリな更新は状態のずれを育てない：‖U a − U b‖ = ‖a − b‖ -/
theorem unitary_no_growth {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (U : E →ₗᵢ[ℂ] E) (a b : E) (n : ℕ) : ‖(U^[n]) a - (U^[n]) b‖ = ‖a - b‖ := by
  induction n generalizing a b with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ih, ← map_sub, U.norm_map]

/-- 時間外順序相関 C(t) = C₀ e^{2λt}/j² が c に届く時刻 t_E = (ln(c/C₀) + 2 ln j)/(2λ)。
    j を 2 倍にすると（ħ を半分）、t_E は ln 2/λ だけ延びる（足し算） -/
theorem ehrenfest_double (c C0 lam j : ℝ) (hc : 0 < c) (hC : 0 < C0) (hl : 0 < lam) (hj : 0 < j) :
    (Real.log (c / C0) + 2 * Real.log (2 * j)) / (2 * lam)
      - (Real.log (c / C0) + 2 * Real.log j) / (2 * lam) = Real.log 2 / lam := by
  rw [Real.log_mul (by norm_num) hj.ne']; field_simp; ring

theorem ehrenfest_reach (c C0 lam j : ℝ) (hc : 0 < c) (hC : 0 < C0) (hl : 0 < lam) (hj : 0 < j) :
    C0 * Real.exp (2 * lam * ((Real.log (c / C0) + 2 * Real.log j) / (2 * lam))) / j^2 = c := by
  have : 2 * lam * ((Real.log (c / C0) + 2 * Real.log j) / (2 * lam)) = Real.log (c / C0) + 2 * Real.log j := by
    field_simp
  rw [this, Real.exp_add, Real.exp_log (by positivity), show 2 * Real.log j = Real.log (j^2) by
    rw [Real.log_pow]; norm_num, Real.exp_log (by positivity)]
  field_simp

end QArrow
