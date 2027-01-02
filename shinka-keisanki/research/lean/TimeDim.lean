/-
  なぜ時間は 1 次元か（「進化は計算機」番外編 97）
-/
import Mathlib

namespace TimeDim

/-- 時間 1 つ：モードは e^{ikτ}、大きさはいつも 1（格子を細かくしても増えない） -/
theorem wave_bounded (k τ : ℝ) : ‖Complex.exp (Complex.I * k * τ)‖ = 1 := by
  rw [Complex.norm_exp]; simp

/-- 時間 0 または 2 つ：伸び率 e^{kτ} は k（格子の細かさ）とともに際限なく大きくなる：どんな上限 M も越える -/
theorem ill_posed (τ : ℝ) (hτ : 0 < τ) (M : ℝ) : ∃ k : ℝ, 0 < k ∧ M < Real.exp (k * τ) := by
  refine ⟨(|M| + 1) / τ, by positivity, ?_⟩
  have : (|M| + 1) / τ * τ = |M| + 1 := by field_simp
  rw [this]
  have := Real.add_one_le_exp (|M| + 1)
  linarith [le_abs_self M]

/-- 2 つ目の時間のモード：k_s > k_x なら ω² = k_x² − k_s² < 0（振動せず伸びる） -/
theorem two_times_grow (kx ks : ℝ) (h : |kx| < |ks|) : kx^2 - ks^2 < 0 := by
  have := sq_lt_sq.2 h; linarith

end TimeDim
