/-
  定数を縛る (2)：トップの準固定点と b–τ（「進化は計算機」番外編 73）
-/
import Mathlib

namespace Yukawa

/-- QCD で走る質量の指数 4/β₀、フレーバー 5 個で β₀ = 11 − 2·5/3 = 23/3、指数 12/23 -/
theorem exponent : (4:ℝ) / (11 - 2 * 5 / 3) = 12 / 23 := by norm_num

/-- 準固定点の形：dy/dt = y(a y² − b) は y² = b/a で止まる（a > 0） -/
theorem fixed (a b y : ℝ) (ha : 0 < a) : y * (a * y ^ 2 - b) = 0 ↔ y = 0 ∨ y ^ 2 = b / a := by
  rw [mul_eq_zero, sub_eq_zero, eq_div_iff ha.ne']
  constructor <;> rintro (h | h) <;> [left; right; left; right] <;> linarith

/-- 標準模型の 1 ループで、トップ自身の項 (9/2)y_t² が QCD の 8g₃² と釣り合う点：y_t² = 16 g₃²/9 -/
theorem balance (g : ℝ) : 9 / 2 * (16 * g ^ 2 / 9) - 8 * g ^ 2 = 0 := by ring

end Yukawa
