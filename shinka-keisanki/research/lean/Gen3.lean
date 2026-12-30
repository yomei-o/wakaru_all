/-
  なぜ世代は三つか：331 模型（「進化は計算機」番外編㊵）
  弱い力を SU(2) から SU(3)_L に広げると、各世代は三重項 3 か反三重項 3̄ に入る。
  n 世代のうち、レプトンは n 個の 3、クォークは k 世代が 3、残り n − k 世代が 3̄（それぞれ色で 3 倍）。
  SU(3)_L³ の量子異常は「3 の数 − 3̄ の数 = 0」：n + 3k − 3(n − k) = 0。
  強い力の漸近的自由（クォークの香り n_f ≤ 16、331 では 1 世代 3 香り）と合わせると n = 3。
-/
import Mathlib

namespace Gen3

/-- 量子異常の打ち消し：世代数は 3 の倍数（n = 3k/… の形）。 -/
theorem anomaly_mult3 (n k : ℕ) (hk : k ≤ n) (h : n + 3 * k = 3 * (n - k)) : 3 ∣ n := by
  omega

/-- 量子異常と漸近的自由（3n ≤ 16）と、世代が少なくとも 1 つで、n = 3。 -/
theorem three_generations (n k : ℕ) (hk : k ≤ n) (h : n + 3 * k = 3 * (n - k))
    (hn : 0 < n) (haf : 3 * n ≤ 16) : n = 3 ∧ k = 1 := by
  omega

/-- 漸近的自由：1 ループの係数 b₃ = 11 − (2/3) n_f が正 ⇔ n_f ≤ 16（香りの数は自然数）。 -/
theorem asymptotic_freedom (nf : ℕ) : (0 : ℚ) < 11 - 2/3 * nf ↔ nf ≤ 16 := by
  constructor
  · intro h
    by_contra hc
    push_neg at hc
    have : (17 : ℚ) ≤ nf := by exact_mod_cast hc
    linarith
  · intro h
    have : (nf : ℚ) ≤ 16 := by exact_mod_cast h
    linarith

/-- 標準模型（SU(2) では 2 と 2̄ が同じなので条件なし）：漸近的自由だけだと 2n ≤ 16 で n ≤ 8。 -/
theorem sm_bound (n : ℕ) (haf : 2 * n ≤ 16) : n ≤ 8 := by omega

end Gen3
