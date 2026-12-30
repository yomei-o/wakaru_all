/-
  一番小さな「手のある」矛盾のない理論（「進化は計算機」番外編㊹）
  一世代の型 (3,2)_q (3̄,1)_u (3̄,1)_d (1,2)_l (1,1)_e に対する量子異常の条件と、
  ウィッテンの SU(2) 大域量子異常（二重項の数が偶数）。
-/
import Mathlib

namespace Minimal

/-- 色 3 つと SU(2) 二重項 2 つを数えた、六つの条件 -/
def su3sq (q u d : ℚ) : ℚ := 2 * q + u + d
def su2sq (q l : ℚ) : ℚ := 3 * q + l
def grav (q u d l e : ℚ) : ℚ := 6 * q + 3 * u + 3 * d + 2 * l + e
def cubic (q u d l e : ℚ) : ℚ := 6 * q ^ 3 + 3 * u ^ 3 + 3 * d ^ 3 + 2 * l ^ 3 + e ^ 3

/-- 標準模型（6 倍して整数にした電荷） -/
theorem sm_ok :
    su3sq 1 (-4) 2 = 0 ∧ su2sq 1 (-3) = 0 ∧ grav 1 (-4) 2 (-3) 6 = 0 ∧
      cubic 1 (-4) 2 (-3) 6 = 0 := by
  unfold su3sq su2sq grav cubic; norm_num

/-- 電荷の符号をすべて反転しても解のまま（四つの条件はどれも y について奇関数） -/
theorem neg_ok (q u d l e : ℚ) :
    su3sq (-q) (-u) (-d) = -su3sq q u d ∧ su2sq (-q) (-l) = -su2sq q l ∧
      grav (-q) (-u) (-d) (-l) (-e) = -grav q u d l e ∧
        cubic (-q) (-u) (-d) (-l) (-e) = -cubic q u d l e := by
  unfold su3sq su2sq grav cubic; refine ⟨by ring, by ring, by ring, by ring⟩

/-- ウィッテンの条件：二重項の数（色も数える）が偶数。標準模型は 1 世代で 3 + 1 = 4 -/
def doublets (nq nl : ℕ) : ℕ := 3 * nq + nl

theorem sm_witten : Even (doublets 1 1) := ⟨2, rfl⟩

/-- 色つきの二重項 (3,2) が一つなら、色のない二重項は奇数個でなければならない -/
theorem lepton_odd (nl : ℕ) : Even (doublets 1 nl) ↔ Odd nl := by
  unfold doublets
  rw [← Nat.not_even_iff_odd]
  constructor
  · intro h hl; exact absurd ((Nat.even_add.mp h).mpr hl) (by decide)
  · intro h; exact Nat.even_add.mpr ⟨fun h3 => absurd h3 (by decide), fun hl => absurd hl h⟩

/-! ### 成分 16 個：一重項 (1,1) を二つにした解と、湯川の条件 -/

/-- 進化が見つけた 16 成分の解（符号反転した形）：(3,2)₁ (3̄,1)₋₁ (3̄,1)₋₁ (1,2)₋₃ (1,1)₃ (1,1)₃ -/
theorem sixteen_ok :
    su3sq 1 (-1) (-1) = 0 ∧ su2sq 1 (-3) = 0 ∧
      6 * 1 + 3 * (-1) + 3 * (-1) + 2 * (-3) + 3 + (3 : ℚ) = 0 ∧
        6 * 1 ^ 3 + 3 * (-1) ^ 3 + 3 * (-1) ^ 3 + 2 * (-3) ^ 3 + 3 ^ 3 + (3 : ℚ) ^ 3 = 0 := by
  unfold su3sq su2sq; norm_num

/-- 16 成分の解の族（q = 1 に規格化）：u は自由、d = −2 − u、L = −3、一重項 2 − u と 4 + u。
  四つの量子異常の条件は u によらず恒等的に成り立つ（㊳の Y + ε(B − L) の族、ν_R が電荷 4 + u を持つ） -/
theorem family16 (u : ℚ) :
    su3sq 1 u (-2 - u) = 0 ∧ su2sq 1 (-3) = 0 ∧
      6 * 1 + 3 * u + 3 * (-2 - u) + 2 * (-3) + (2 - u) + (4 + u) = 0 ∧
        6 * 1 ^ 3 + 3 * u ^ 3 + 3 * (-2 - u) ^ 3 + 2 * (-3) ^ 3 + (2 - u) ^ 3 + (4 + u) ^ 3 = 0 := by
  unfold su3sq su2sq; refine ⟨by ring, by ring, by ring, by ring⟩

/-- この族では、一つのヒッグス（6Y = H = −1 − u）でクォークとレプトンの湯川がすべて書ける：
  Q u H、Q d H*、L e₁ H* の電荷の和が 0 -/
theorem family_yukawa (u : ℚ) :
    1 + u + (-1 - u) = 0 ∧ 1 + (-2 - u) - (-1 - u) = 0 ∧ -3 + (2 - u) - (-1 - u) = 0 := by
  refine ⟨by ring, by ring, by ring⟩

/-- 光子の電荷 Q_em = T₃ + 6Y/(2H)（ヒッグスの中性成分が 0 になる規格化）。
  中性子 udd の電荷は −1/2 + 3/(2H)。中性子が中性 ⇔ H = 3 ⇔ u = −4（標準模型）、
  そのとき二つ目の一重項の電荷 4 + u は 0（右巻きニュートリノ） -/
theorem neutron_neutral (u : ℚ) (hH : -1 - u ≠ 0) :
    -1 / 2 + 3 / (2 * (-1 - u)) = 0 ↔ u = -4 := by
  constructor
  · intro h
    field_simp at h
    linarith
  · intro h; subst h; norm_num

theorem nu_R_neutral : (4 : ℚ) + (-4) = 0 := by norm_num

end Minimal
