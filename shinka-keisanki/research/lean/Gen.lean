/-
  定数を縛る (4)：世代の数（「進化は計算機」番外編 75）
-/
import Mathlib

namespace Gen

/-- n 世代の混合行列のうち CP を破る位相の数 (n−1)(n−2)/2：2 世代で 0、3 世代で 1 -/
def phases (n : ℕ) : ℕ := (n - 1) * (n - 2) / 2
theorem two : phases 2 = 0 := by decide
theorem three : phases 3 = 1 := by decide

/-- 位相の勘定：ユニタリ行列の位相 n(n+1)/2 から、クォークの位相の付け直し 2n − 1 を引くと (n−1)(n−2)/2 -/
theorem count (n : ℚ) : n * (n + 1) / 2 - (2 * n - 1) = (n - 1) * (n - 2) / 2 := by ring

/-- 強い力が漸近的に自由：11 − 2n_f/3 > 0 ⇔ n_f ≤ 16（整数で 33 > 2n_f） -/
theorem af (nf : ℕ) : 2 * nf < 33 ↔ nf ≤ 16 := by omega

/-- CP の破れが要り（3 世代以上）、漸近的自由（8 世代以下）で、Z が見る軽いニュートリノが 3 種 -/
theorem window (n : ℕ) : (1 ≤ phases n ∧ 2 * (2 * n) < 33) ↔ (3 ≤ n ∧ n ≤ 8) := by
  unfold phases
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, by omega⟩
    by_contra h; push Not at h
    interval_cases n <;> simp_all
  · rintro ⟨h1, h2⟩
    refine ⟨?_, by omega⟩
    interval_cases n <;> decide

end Gen
