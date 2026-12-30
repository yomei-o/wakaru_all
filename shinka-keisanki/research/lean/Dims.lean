/-
  空間はなぜ 3 次元か（「進化は計算機」番外編 70）
-/
import Mathlib

namespace Dims

/-- 力 ∝ 1/r^k の円軌道：有効ポテンシャルの 2 階微分は (3 − k)·x（x = r^(−k−1) > 0）。安定 ⇔ k < 3 -/
theorem orbit_stable (k x : ℝ) (hx : 0 < x) : 0 < (3 - k) * x ↔ k < 3 := by
  constructor
  · intro h; by_contra hk; push_neg at hk
    have : (3 - k) * x ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hx.le
    linarith
  · intro hk; exact mul_pos (by linarith) hx

/-- 空間 n 次元：重力波がある（n + 1 ≥ 4）かつ軌道が安定（力の指数 n − 1 < 3）を満たすのは n = 3 だけ -/
theorem only_three (n : ℕ) : (4 ≤ n + 1 ∧ n - 1 < 3 ∧ 1 ≤ n) ↔ n = 3 := by omega

end Dims
