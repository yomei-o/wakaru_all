/-
  量子の基底状態は、拡散モデルのサンプリング（「進化は計算機」番外編 101）
  ネルソンの確率力学：ドリフト b = D·∇ln p、拡散 D = ħ/(2m)
-/
import Mathlib

namespace Score

/-- 定常：流れ J = p·(D·p'/p) − D·p' は 0（スコアで動かすと分布 p のまま） -/
theorem flux_zero (D p dp : ℝ) (hp : p ≠ 0) : p * (D * (dp / p)) - D * dp = 0 := by
  field_simp; ring

/-- 浸透運動量の 2 乗平均：m u = m D s、D = ħ/(2m) なら ⟨(m u)²⟩ = (ħ²/4)·I_F（91 の ⟨p²⟩ と同じ） -/
theorem osmotic (m ħ I : ℝ) (hm : m ≠ 0) : m^2 * (ħ / (2*m))^2 * I = ħ^2 * I / 4 := by
  field_simp; ring

/-- スコアマッチングの損失の最小値 J* = −I/2 と運動エネルギー K = ħ² I/(8m)：J* = −(4m/ħ²)·K -/
theorem loss_is_kinetic (m ħ I : ℝ) (hm : m ≠ 0) (hh : ħ ≠ 0) :
    -(I / 2) = -(4 * m / ħ^2) * (ħ^2 * I / (8 * m)) := by
  field_simp; ring

/-- ヒュバリネンの損失は、真のスコア s* で最小：E[½s² + s′] − E[½s*² + s*′] = ½E[(s − s*)²]
   （部分積分で E[s′] = −E[s·s*] を使う。ここでは各点の代数：½s² − s s* − (½s*² − s*²) = ½(s − s*)²） -/
theorem hyvarinen (s sstar : ℝ) :
    (1/2 * s^2 - s * sstar) - (1/2 * sstar^2 - sstar * sstar) = 1/2 * (s - sstar)^2 := by ring

end Score
