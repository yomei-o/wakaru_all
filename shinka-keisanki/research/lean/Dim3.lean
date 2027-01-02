/-
  なぜ 3 次元か（「進化は計算機」番外編 96）
  信号がくっきり届く（ホイヘンスの原理）：奇数の d ≥ 3。軌道が安定：d < 4。両方を満たす自然数は 3 だけ
-/
import Mathlib

namespace Dim3

/-- 円軌道の安定：力 ∝ r^(−n) のとき、半径方向の振動数の 2 乗は (3 − n)·(L²/r⁴) に比例。n = d − 1 -/
theorem radial_freq (L r n : ℝ) (hr : 0 < r) :
    -- 有効ポテンシャル U = L²/(2r²) + k r^(1−n)/(1−n)、円軌道で k = L² r^(n−3)、U'' = 3L²/r⁴ − n k r^(−n−1)
    3 * L^2 / r^4 - n * (L^2 * r^(-(3:ℤ)) ) * r^(-(1:ℤ)) = (3 - n) * (L^2 / r^4) := by
  have : r ≠ 0 := hr.ne'
  simp [zpow_neg]
  field_simp

theorem orbit_stable_iff (d : ℕ) (L r : ℝ) (hL : L ≠ 0) (hr : 0 < r) :
    0 < (3 - ((d:ℝ) - 1)) * (L^2 / r^4) ↔ d < 4 := by
  have hpos : 0 < L^2 / r^4 := by positivity
  rw [mul_pos_iff_of_pos_right hpos]
  constructor
  · intro h; have : (d:ℝ) < 4 := by linarith
    exact_mod_cast this
  · intro h; have : (d:ℝ) < 4 := by exact_mod_cast h
    linarith

/-- くっきり届く（奇数で 3 以上）かつ 軌道が安定（4 未満）な次元は 3 だけ -/
theorem only_three (d : ℕ) : ((Odd d ∧ 3 ≤ d) ∧ d < 4) ↔ d = 3 := by
  constructor
  · rintro ⟨⟨_, h3⟩, h4⟩; omega
  · rintro rfl; exact ⟨⟨⟨1, rfl⟩, le_rfl⟩, by norm_num⟩

/-- 原子：d 次元の動径方程式の遠心項は (d−1)(d−3)/(8r²)。d = 4 でクーロン型 −1/r² と合わせた係数 3/8 − 1 は −1/8 より小さい（中心へ落ちる） -/
theorem atom_d4 : ((4:ℝ) - 1) * (4 - 3) / 8 - 1 < -1/8 := by norm_num

end Dim3
