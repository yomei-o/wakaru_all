/-
  標準模型は何ビットか、探すのにどれだけ問い合わせが要るか（「進化は計算機」番外編㊼）
-/
import Mathlib

namespace Bits

/-- 針探し：「これが答えか」だけを返す問い合わせで、M 個の候補のうち M − 2 個以下しか調べていなければ、
  調べていない候補が 2 つ残り、どちらが答えか区別できない（最悪の場合 M − 1 回は要る） -/
theorem needle (M : ℕ) (S : Finset (Fin M)) (h : S.card + 2 ≤ M) :
    ∃ a b : Fin M, a ≠ b ∧ a ∉ S ∧ b ∉ S := by
  have hc : 2 ≤ (Sᶜ).card := by
    rw [Finset.card_compl, Fintype.card_fin]; omega
  obtain ⟨a, ha, b, hb, hab⟩ := Finset.one_lt_card.mp (by omega : 1 < (Sᶜ).card)
  exact ⟨a, b, hab, Finset.mem_compl.mp ha, Finset.mem_compl.mp hb⟩

/-- 決定木：答えが K 通りの問い合わせを G 回して M 個の候補を見分けられるなら M ≤ K^G -/
theorem decision_tree (G K M : ℕ) (f : (Fin G → Fin K) → Fin M) (hf : Function.Surjective f) :
    M ≤ K ^ G := by
  have := Fintype.card_le_of_surjective f hf
  simpa [Fintype.card_fun, Fintype.card_fin] using this

/-- 選択の増幅：集団 P から一部 S ⊆ P を選ぶとき、ある型 X の個数は増えないので、
  割合は「選んだ割合 f = |S|/|P|」で割った分しか増えない：|S ∩ X|/|S| ≤ (|P ∩ X|/|P|) / f -/
theorem selection_amp {α : Type*} [DecidableEq α] (P S X : Finset α) (hS : S ⊆ P) (hSpos : 0 < S.card) :
    ((S ∩ X).card : ℚ) / S.card ≤ ((P ∩ X).card / P.card) / (S.card / P.card) := by
  have hP : (0:ℚ) < P.card := by
    have := Finset.card_le_card hS; exact_mod_cast (lt_of_lt_of_le hSpos this)
  have hsub : (S ∩ X).card ≤ (P ∩ X).card := Finset.card_le_card (Finset.inter_subset_inter_right hS)
  have hSq : (0:ℚ) < S.card := by exact_mod_cast hSpos
  rw [div_div_div_cancel_right₀ hP.ne']
  exact div_le_div_of_nonneg_right (by exact_mod_cast hsub) hSq.le

/-- 半分を残す選択では、ある型の割合は 1 世代で高々 2 倍：割合 1/N から始めると g 世代後でも 2^g/N 以下。
  過半数（1/2）に届くには 2^g ≥ N/2、つまり g ≥ log₂ N − 1 世代かかる -/
theorem doubling (N : ℚ) (p : ℕ → ℚ) (h0 : p 0 = 1 / N)
    (hstep : ∀ t, p (t + 1) ≤ 2 * p t) : ∀ g : ℕ, p g ≤ 2 ^ g / N := by
  intro g
  induction g with
  | zero => simp [h0]
  | succ n ih =>
    calc p (n+1) ≤ 2 * p n := hstep n
      _ ≤ 2 * (2 ^ n / N) := by linarith
      _ = 2 ^ (n+1) / N := by ring

end Bits
