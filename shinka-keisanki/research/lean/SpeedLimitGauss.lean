/-
  選択の速度制限・連続版（「進化は計算機」番外編⑰）
  測度論の上で：任意の確率測度 μ, ν について
  (DV) ドンスカー–ヴァラダン：∫ f dμ ≤ ∫ llr μ ν dμ + log ∫ e^f dν
  (G)  ν がガウス N(0, v) なら ∫ x dμ ≤ √(2 v D(μ‖ν))
  (B)  密度 dμ/dν ≤ K なら D(μ‖ν) ≤ log K
  (主定理) ガウスの試しから密度比 K 以下で選ぶと、平均の移動は √(2 v log K) 以下
-/
import Mathlib

open MeasureTheory ProbabilityTheory Real
open scoped ENNReal NNReal

namespace SpeedLimitGauss

variable {α : Type*} [MeasurableSpace α]

/-- ドンスカー–ヴァラダンの不等式（連続版）。傾けた測度 ν.tilted f との KL が 0 以上であることから。 -/
theorem donsker_varadhan {μ ν : Measure α} [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    {f : α → ℝ} (hμν : μ ≪ ν) (h_int : Integrable (llr μ ν) μ)
    (hfμ : Integrable f μ) (hfν : Integrable (fun x ↦ exp (f x)) ν) :
    ∫ x, f x ∂μ ≤ ∫ x, llr μ ν x ∂μ + log (∫ x, exp (f x) ∂ν) := by
  have : IsProbabilityMeasure (ν.tilted f) := isProbabilityMeasure_tilted hfν
  have hac : μ ≪ ν.tilted f := hμν.trans (absolutelyContinuous_tilted hfν)
  have hint' : Integrable (llr μ (ν.tilted f)) μ :=
    integrable_llr_tilted_right hμν hfμ h_int hfν
  have h0 := InformationTheory.integral_llr_add_sub_measure_univ_nonneg hac hint'
  rw [integral_llr_tilted_right hμν hfμ hfν h_int] at h0
  simp only [probReal_univ] at h0
  linarith

/-- KL（積分の形）は 0 以上。 -/
theorem integral_llr_nonneg' {μ ν : Measure α} [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (hμν : μ ≪ ν) (h_int : Integrable (llr μ ν) μ) : 0 ≤ ∫ x, llr μ ν x ∂μ := by
  have h0 := InformationTheory.integral_llr_add_sub_measure_univ_nonneg hμν h_int
  simp only [probReal_univ] at h0
  linarith

/-- 実数の補題：すべての l > 0 で l A ≤ D + l² s/2 なら A ≤ √(2 s D)。 -/
theorem opt_bound (A D s : ℝ) (hs : 0 < s)
    (h : ∀ l : ℝ, 0 < l → l * A ≤ D + l ^ 2 * s / 2) : A ≤ Real.sqrt (2 * s * D) := by
  rcases le_or_gt A 0 with hA | hA
  · exact hA.trans (Real.sqrt_nonneg _)
  · have h1 := h (A / s) (div_pos hA hs)
    have e1 : A / s * A = A ^ 2 / s := by ring
    have e2 : (A / s) ^ 2 * s / 2 = A ^ 2 / s / 2 := by field_simp
    rw [e1, e2] at h1
    have h2 : A ^ 2 ≤ 2 * s * D := by
      have : A ^ 2 / s ≤ 2 * D := by linarith
      rw [div_le_iff₀ hs] at this; linarith
    exact Real.le_sqrt_of_sq_le h2

/-- ガウス測度の指数モーメント。 -/
theorem integral_exp_gaussian (v : ℝ≥0) (l : ℝ) :
    ∫ x, exp (l * x) ∂(gaussianReal 0 v) = exp ((v : ℝ) * l ^ 2 / 2) := by
  have := congrFun (mgf_fun_id_gaussianReal (μ := 0) (v := v)) l
  simp only [mgf, zero_mul, zero_add] at this
  exact this

/-- (G) ガウスの試しに対して：選んだ分布 μ の平均 ≤ √(2 v D(μ‖N(0,v)))。 -/
theorem gaussian_mean_le_sqrt_kl (μ : Measure ℝ) [IsProbabilityMeasure μ] (v : ℝ≥0) (hv : 0 < v)
    (hac : μ ≪ gaussianReal 0 v) (h_int : Integrable (llr μ (gaussianReal 0 v)) μ)
    (hx : Integrable (fun x ↦ x) μ) :
    ∫ x, x ∂μ ≤ Real.sqrt (2 * v * ∫ x, llr μ (gaussianReal 0 v) x ∂μ) := by
  apply opt_bound _ _ _ (by exact_mod_cast hv)
  intro l _
  have dv := donsker_varadhan (f := fun x ↦ l * x) hac h_int (hx.const_mul l)
    (integrable_exp_mul_gaussianReal (μ := 0) (v := v) l)
  rw [integral_exp_gaussian, Real.log_exp, integral_const_mul] at dv
  linarith

/-- (B) 密度比が K 以下なら KL ≤ log K。 -/
theorem integral_llr_le_log {μ ν : Measure α} [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (K : ℝ) (hK : 1 ≤ K) (hdom : ∀ᵐ x ∂μ, (μ.rnDeriv ν x).toReal ≤ K) :
    ∫ x, llr μ ν x ∂μ ≤ Real.log K := by
  have hlogK : 0 ≤ Real.log K := Real.log_nonneg hK
  by_cases hi : Integrable (llr μ ν) μ
  · have hle : ∀ᵐ x ∂μ, llr μ ν x ≤ Real.log K := by
      filter_upwards [hdom] with x hx
      rw [llr_def]
      rcases (ENNReal.toReal_nonneg (a := μ.rnDeriv ν x)).lt_or_eq with hpos | hzero
      · exact Real.log_le_log hpos hx
      · simp only [← hzero, Real.log_zero]; exact hlogK
    calc ∫ x, llr μ ν x ∂μ ≤ ∫ _, Real.log K ∂μ := integral_mono_ae hi (integrable_const _) hle
      _ = Real.log K := by simp
  · rw [integral_undef hi]; exact hlogK

/-- (主定理・連続版) ガウスの試し N(0, v) から、密度比 K 以下の任意の選び方をしたとき、
    選ばれた試しの平均は √(2 v log K) を超えない。 -/
theorem gaussian_speed_limit (μ : Measure ℝ) [IsProbabilityMeasure μ] (v : ℝ≥0) (hv : 0 < v)
    (K : ℝ) (hK : 1 ≤ K)
    (hac : μ ≪ gaussianReal 0 v) (h_int : Integrable (llr μ (gaussianReal 0 v)) μ)
    (hx : Integrable (fun x ↦ x) μ)
    (hdom : ∀ᵐ x ∂μ, (μ.rnDeriv (gaussianReal 0 v) x).toReal ≤ K) :
    ∫ x, x ∂μ ≤ Real.sqrt (2 * v * Real.log K) := by
  calc ∫ x, x ∂μ ≤ Real.sqrt (2 * v * ∫ x, llr μ (gaussianReal 0 v) x ∂μ) :=
        gaussian_mean_le_sqrt_kl μ v hv hac h_int hx
    _ ≤ Real.sqrt (2 * v * Real.log K) := by
        apply Real.sqrt_le_sqrt
        have := integral_llr_le_log K hK hdom
        have hv' : (0 : ℝ) ≤ v := v.2
        nlinarith

/-- 和集合の上界 μ ≤ K·ν（「K 回試して一つ選ぶ」の測度の形）から、密度比 ≤ K（ν-ほとんど至る所）。 -/
theorem rnDeriv_le_of_le_smul {μ ν : Measure α} [IsFiniteMeasure μ] [SigmaFinite ν]
    (K : ℝ≥0∞) (h : μ ≤ K • ν) : μ.rnDeriv ν ≤ᵐ[ν] fun _ ↦ K := by
  refine ae_le_of_forall_setLIntegral_le_of_sigmaFinite (μ.measurable_rnDeriv ν) fun s _ _ ↦ ?_
  rw [setLIntegral_const]
  calc ∫⁻ x in s, μ.rnDeriv ν x ∂ν ≤ μ s := Measure.setLIntegral_rnDeriv_le s
    _ ≤ (K • ν) s := h s
    _ = K * ν s := by simp

/-- (主定理・測度の形) ガウスの試し N(0, v) を K 倍した測度で抑えられる任意の選び方 μ ≤ K·N(0,v) について、
    選ばれた試しの平均は √(2 v log K) を超えない。 -/
theorem gaussian_speed_limit_of_le_smul (μ : Measure ℝ) [IsProbabilityMeasure μ] (v : ℝ≥0)
    (hv : 0 < v) (K : ℝ) (hK : 1 ≤ K)
    (hle : μ ≤ ENNReal.ofReal K • gaussianReal 0 v)
    (h_int : Integrable (llr μ (gaussianReal 0 v)) μ) (hx : Integrable (fun x ↦ x) μ) :
    ∫ x, x ∂μ ≤ Real.sqrt (2 * v * Real.log K) := by
  have hac : μ ≪ gaussianReal 0 v := by
    intro s hs
    have := hle s
    rw [Measure.smul_apply, hs, smul_eq_mul, mul_zero] at this
    exact le_antisymm this (zero_le)
  have hd := rnDeriv_le_of_le_smul _ hle
  have hdom : ∀ᵐ x ∂μ, (μ.rnDeriv (gaussianReal 0 v) x).toReal ≤ K := by
    filter_upwards [hac.ae_le hd] with x hx
    calc (μ.rnDeriv (gaussianReal 0 v) x).toReal ≤ (ENNReal.ofReal K).toReal :=
          ENNReal.toReal_mono ENNReal.ofReal_ne_top hx
      _ = K := ENNReal.toReal_ofReal (by linarith)
  exact gaussian_speed_limit μ v hv K hK hac h_int hx hdom

/-- 0 ≤ x ≤ K（K ≥ 1）なら |x log x| ≤ K² + 1。 -/
lemma abs_mul_log_le (x K : ℝ) (hx0 : 0 ≤ x) (hxK : x ≤ K) (hK : 1 ≤ K) :
    |x * Real.log x| ≤ K ^ 2 + 1 := by
  rcases hx0.lt_or_eq with hx | hx
  · have h1 := Real.log_le_sub_one_of_pos hx
    have h2 := Real.one_sub_inv_le_log_of_pos hx
    have hlo : x - 1 ≤ x * Real.log x := by
      have := mul_le_mul_of_nonneg_left h2 hx.le
      rw [mul_sub, mul_one, mul_inv_cancel₀ hx.ne'] at this; linarith
    have hhi : x * Real.log x ≤ x * (x - 1) := mul_le_mul_of_nonneg_left h1 hx.le
    rw [abs_le]; constructor <;> nlinarith
  · subst hx; simp; positivity

/-- (主定理・仮定なし版) μ ≤ K·N(0,v) だけから、積分可能性も自動で出る。 -/
theorem gaussian_speed_limit_sel (μ : Measure ℝ) [IsProbabilityMeasure μ] (v : ℝ≥0)
    (hv : 0 < v) (K : ℝ) (hK : 1 ≤ K)
    (hle : μ ≤ ENNReal.ofReal K • gaussianReal 0 v) :
    ∫ x, x ∂μ ≤ Real.sqrt (2 * v * Real.log K) := by
  have hac : μ ≪ gaussianReal 0 v := by
    intro s hs
    have := hle s
    rw [Measure.smul_apply, hs, smul_eq_mul, mul_zero] at this
    exact le_antisymm this (zero_le)
  -- x は N(0,v) で可積分、μ ≤ K•N なので μ でも可積分
  have hx : Integrable (fun x ↦ x) μ := by
    have hg : Integrable (fun x : ℝ ↦ x) (gaussianReal 0 v) :=
      (memLp_id_gaussianReal (μ := 0) (v := v) 1).integrable le_rfl
    exact (hg.smul_measure ENNReal.ofReal_ne_top).mono_measure hle
  -- llr：密度 f ∈ [0, K] なので f log f は有界、よって可積分
  have hd := rnDeriv_le_of_le_smul _ hle
  have h_int : Integrable (llr μ (gaussianReal 0 v)) μ := by
    rw [← integrable_rnDeriv_mul_log_iff hac]
    refine Integrable.of_bound ?_ (K ^ 2 + 1) ?_
    · exact ((μ.measurable_rnDeriv _).ennreal_toReal.mul
        (μ.measurable_rnDeriv _).ennreal_toReal.log).aestronglyMeasurable
    · filter_upwards [hd] with x hx
      rw [Real.norm_eq_abs]
      apply abs_mul_log_le _ K ENNReal.toReal_nonneg _ hK
      calc (μ.rnDeriv (gaussianReal 0 v) x).toReal ≤ (ENNReal.ofReal K).toReal :=
            ENNReal.toReal_mono ENNReal.ofReal_ne_top hx
        _ = K := ENNReal.toReal_ofReal (by linarith)
  exact gaussian_speed_limit_of_le_smul μ v hv K hK hle h_int hx

/-- 連続版の (C)：K 個の独立な試し（各 ν）から、可測な規則 J で一つ選ぶと、選ばれた値の分布は K·ν 以下。 -/
theorem sel_le_smul {K : ℕ} (ν : Measure ℝ) [IsProbabilityMeasure ν]
    (J : (Fin K → ℝ) → Fin K) (hJ : Measurable J) :
    (Measure.pi (fun _ : Fin K => ν)).map (fun x => x (J x)) ≤ (K : ℝ≥0∞) • ν := by
  have hm : Measurable (fun x : Fin K → ℝ => x (J x)) := by
    have hg : Measurable (fun p : (Fin K → ℝ) × Fin K => p.1 p.2) :=
      measurable_from_prod_countable_left (fun i => measurable_pi_apply i)
    exact hg.comp (measurable_id.prodMk hJ)
  rw [Measure.le_iff]
  intro s hs
  rw [Measure.map_apply hm hs, Measure.smul_apply, smul_eq_mul]
  calc Measure.pi (fun _ : Fin K => ν) ((fun x : Fin K → ℝ => x (J x)) ⁻¹' s)
      ≤ Measure.pi (fun _ : Fin K => ν) (⋃ i, (fun x : Fin K → ℝ => x i) ⁻¹' s) := by
        apply measure_mono
        intro x hx
        exact Set.mem_iUnion.2 ⟨J x, hx⟩
    _ ≤ ∑ i, Measure.pi (fun _ : Fin K => ν) ((fun x : Fin K → ℝ => x i) ⁻¹' s) :=
        measure_iUnion_fintype_le _ _
    _ = ∑ _i : Fin K, ν s := by
        congr 1; ext i
        rw [← Measure.map_apply (measurable_pi_apply i) hs,
          (measurePreserving_eval (fun _ : Fin K => ν) i).map_eq]
    _ = K * ν s := by simp

/-- 選択の速度制限・連続版の完成形：N(0,v) からの K 個の独立な試しから、どんな可測な規則で選んでも、
    選ばれた値の平均は √(2 v log K) を超えない。仮定は K ≥ 1 だけ。 -/
theorem selection_speed_limit_gauss {K : ℕ} (hK : 1 ≤ K) (v : ℝ≥0) (hv : 0 < v)
    (J : (Fin K → ℝ) → Fin K) (hJ : Measurable J) :
    ∫ x, x (J x) ∂(Measure.pi (fun _ : Fin K => gaussianReal 0 v))
      ≤ Real.sqrt (2 * v * Real.log K) := by
  have hm : Measurable (fun x : Fin K → ℝ => x (J x)) := by
    have hg : Measurable (fun p : (Fin K → ℝ) × Fin K => p.1 p.2) :=
      measurable_from_prod_countable_left (fun i => measurable_pi_apply i)
    exact hg.comp (measurable_id.prodMk hJ)
  set μ := (Measure.pi (fun _ : Fin K => gaussianReal 0 v)).map (fun x => x (J x))
  have hle : μ ≤ ENNReal.ofReal (K : ℝ) • gaussianReal 0 v := by
    rw [ENNReal.ofReal_natCast]; exact sel_le_smul _ J hJ
  have hK' : (1 : ℝ) ≤ K := by exact_mod_cast hK
  have := gaussian_speed_limit_sel μ v hv K hK' hle
  have hmap : ∫ x, x ∂μ = ∫ x, x (J x) ∂(Measure.pi (fun _ : Fin K => gaussianReal 0 v)) :=
    integral_map hm.aemeasurable (measurable_id.aestronglyMeasurable)
  rwa [hmap] at this

end SpeedLimitGauss
