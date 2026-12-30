/-
  量子異常の打ち消しと電荷の量子化（「進化は計算機」番外編㊳）
  1 世代の左巻きワイル粒子：Q（クォーク二重項、色 3・弱 2）、u・d（反クォーク、色 3）、
  L（レプトン二重項、弱 2）、e（反電子）。ハイパー電荷 Q u d L e が満たすべき条件：
    SU(3)²U(1)：2Q + u + d = 0
    SU(2)²U(1)：3Q + L = 0
    重力²U(1)：6Q + 3u + 3d + 2L + e = 0
    U(1)³    ：6Q³ + 3u³ + 3d³ + 2L³ + e³ = 0
  定理：Q ≠ 0 なら、解は標準模型の比（u, d の入れ替えを除く）ただ一つ。
-/
import Mathlib

namespace Anomaly

theorem classify (Q u d L e : ℝ) (hQ : Q ≠ 0)
    (h3 : 2 * Q + u + d = 0) (h2 : 3 * Q + L = 0)
    (hg : 6 * Q + 3 * u + 3 * d + 2 * L + e = 0)
    (hc : 6 * Q ^ 3 + 3 * u ^ 3 + 3 * d ^ 3 + 2 * L ^ 3 + e ^ 3 = 0) :
    L = -3 * Q ∧ e = 6 * Q ∧
      ((u = -4 * Q ∧ d = 2 * Q) ∨ (u = 2 * Q ∧ d = -4 * Q)) := by
  have hL : L = -3 * Q := by linarith
  have hd : d = -2 * Q - u := by linarith
  have he : e = 6 * Q := by subst hL hd; linarith
  refine ⟨hL, he, ?_⟩
  subst hL hd he
  have key : Q * ((u + 4 * Q) * (u - 2 * Q)) = 0 := by linear_combination (-1/18 : ℝ) * hc
  rcases mul_eq_zero.mp key with h | h
  · exact absurd h hQ
  rcases mul_eq_zero.mp h with h | h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- 標準模型の値（Q = 1/6）：u = −2/3、d = 1/3、L = −1/2、e = 1。 -/
theorem sm_solution :
    2 * (1/6 : ℝ) + (-2/3) + (1/3) = 0 ∧ 3 * (1/6 : ℝ) + (-1/2) = 0 ∧
    6 * (1/6 : ℝ) + 3 * (-2/3) + 3 * (1/3) + 2 * (-1/2) + 1 = 0 ∧
    6 * (1/6 : ℝ) ^ 3 + 3 * (-2/3) ^ 3 + 3 * (1/3) ^ 3 + 2 * (-1/2) ^ 3 + 1 ^ 3 = 0 := by
  norm_num

/-- 電荷の比：d の電荷は e の電荷の −1/3 倍（Q ≠ 0 の解すべてで、u と d を入れ替えた場合を含め
    {u, d} の一方は e の −1/3 倍、もう一方は 2/3 倍）。 -/
theorem third (Q u d L e : ℝ) (hQ : Q ≠ 0)
    (h3 : 2 * Q + u + d = 0) (h2 : 3 * Q + L = 0)
    (hg : 6 * Q + 3 * u + 3 * d + 2 * L + e = 0)
    (hc : 6 * Q ^ 3 + 3 * u ^ 3 + 3 * d ^ 3 + 2 * L ^ 3 + e ^ 3 = 0) :
    (u = -(2/3) * e ∧ d = (1/3) * e) ∨ (u = (1/3) * e ∧ d = -(2/3) * e) := by
  obtain ⟨-, he, h⟩ := classify Q u d L e hQ h3 h2 hg hc
  rcases h with ⟨hu, hd⟩ | ⟨hu, hd⟩
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- 右巻きニュートリノ n を加えると、Y + ε(B − L) の 1 パラメータの族がすべて許される
    （B−L：Q 1/3、u −1/3、d −1/3、L −1、e 1、n 1）。電荷の量子化が崩れる。 -/
theorem bl_family (ε : ℝ) :
    let Q := 1/6 + ε/3; let u := -2/3 - ε/3; let d := 1/3 - ε/3
    let L := -1/2 - ε; let e := 1 + ε; let n := ε
    2 * Q + u + d = 0 ∧ 3 * Q + L = 0 ∧
    6 * Q + 3 * u + 3 * d + 2 * L + e + n = 0 ∧
    6 * Q ^ 3 + 3 * u ^ 3 + 3 * d ^ 3 + 2 * L ^ 3 + e ^ 3 + n ^ 3 = 0 := by
  intro Q u d L e n
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- n にマヨラナ質量（n n の項）を許すには n の電荷が 0：ε = 0 に戻り、量子化が復活する。 -/
theorem majorana_restores (ε : ℝ) (h : 2 * ε = 0) : ε = 0 := by linarith

end Anomaly
