# NicheCompass Mechanistic Target Discovery Dossier: VEGFA_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `96ae1772a7313b4f0969fb3b218c07e454c822f3b2ec383c477c704ada4f1762`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `EMT` -> `VEGFA / CD44, CDH5, EPHB2, FLT1, GPC1, ITGA9, ITGB1, KDR, NOS3, NRP1, NRP2` -> `Endothelial` -> `VEGFA_ligand_receptor_GP`

## 1. Niche Level
### EMT-Endo (`xenium_human_breast_cancer_emt_endo`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_05_hbc_vegfa_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.02 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"
- [PMID:37948997] (verified=True): "Aim To assess the relationship between intratumoral VEGF -A, -C and CDH5 levels and clinical outcome, in primary, early-stage, breast cancer patients."
- [PMID:40654354] (verified=True): "(A) Therapeutic schedule; (B) The tumor volume variations and (C) tumor weight; (D, E) The image of lung nodules of groups and the statistical analysis; (F) Representative H&E staining images of the lungs after different treatments (The area circled by the red line represents breast cancer lung metastasis nodules), scale bar = 50 μm; (G) Western blot analysis and quantization of β-Catenin, PKM2, OCT4, SOX2, NANOG, CDH5, VEGFA, Vimentin and E-Cadherin in tumor tissues; (H) Representative CD31/PAS staining of tumor tissue after different treatments."

## 2. Cell Types in Niche
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (VEGFA) adjacent to Endothelial.)
- **Quote** [Fixture:nc_05_hbc_vegfa_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.02 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD44, CDH5, EPHB2, FLT1, GPC1, ITGA9, ITGB1, KDR, NOS3, NRP1, NRP2 with intrinsic VEGFA_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_05_hbc_vegfa_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.02 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"

#### 3. Gene Programme: VEGFA_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| VEGFA | `ENSG00000112715` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37948997 |
| CD44 | `ENSG00000026508` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37948997 |
| CDH5 | `ENSG00000179776` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| EPHB2 | `ENSG00000133216` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| FLT1 | `ENSG00000102755` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| GPC1 | `ENSG00000063660` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| ITGA9 | `ENSG00000144668` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| ITGB1 | `ENSG00000150093` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| KDR | `ENSG00000128052` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| NOS3 | `ENSG00000164867` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| NRP1 | `ENSG00000099250` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |
| NRP2 | `ENSG00000118257` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/VEGFA |

##### 4. Gene-Level Verified Verbatim Quotes
- **VEGFA** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37948997, verified=True] "Aim To assess the relationship between intratumoral VEGF -A, -C and CDH5 levels and clinical outcome, in primary, early-stage, breast cancer patients."
- **CD44** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37948997, verified=True] "Aim To assess the relationship between intratumoral VEGF -A, -C and CDH5 levels and clinical outcome, in primary, early-stage, breast cancer patients."
- **CDH5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **EPHB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **FLT1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **GPC1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **ITGA9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **ITGB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **KDR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **NOS3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **NRP1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
- **NRP2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/VEGFA, verified=True] "VEGFA	FLT1	ligand_to_receptor	True	False	45"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_05_hbc_vegfa_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.02 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (12 genes)**: VEGFA, CD44, CDH5, EPHB2, FLT1, GPC1, ITGA9, ITGB1, KDR, NOS3, NRP1, NRP2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:37948997] (verified=True): "Background Vascular endothelial growth factor (VEGF) -A and -C act as multifunctional molecules and growth factors, while VE-cadherin (cadherin 5, CDH5) is the endothelial junction protein."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:37948997, verified=True): Tier 1 adversarial triage signal (2023): Vascular endothelial growth factor (VEGF) -A, -C and VE-cadherin as potential biomarkers in early breast cancer patients. Quote: "Background Vascular endothelial growth factor (VEGF) -A and -C act as multifunctional molecules and growth factors, while VE-cadherin (cadherin 5, CDH5) is the endothelial junction protein."
- **[MAJOR] clinical_safety_efficacy** (PMID:37948997, verified=True): Tier 1 adversarial triage signal (2023): Vascular endothelial growth factor (VEGF) -A, -C and VE-cadherin as potential biomarkers in early breast cancer patients. Quote: "Aim To assess the relationship between intratumoral VEGF -A, -C and CDH5 levels and clinical outcome, in primary, early-stage, breast cancer patients."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03878524, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT03878524: Serial Measurements of Molecular and Architectural Responses to Therapy (SMMART) PRIME Trial Quote: "overallStatus=TERMINATED. whyStopped: Low accrual"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01552434, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT01552434: Bevacizumab and Temsirolimus Alone or in Combination With Valproic Acid or Cetuximab in Treating Patients With Advanced or Metastatic Malignancy or Other Benign Disease Quote: "overallStatus=TERMINATED. whyStopped: \< 75 % participation"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01265225, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT01265225: Prognostic Value of Stem Cell Related Markers Quote: "overallStatus=WITHDRAWN. whyStopped: no finance"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02202746, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02202746: A Study to Assess the Safety and Efficacy of the VEGFR-FGFR-PDGFR Inhibitor, Lucitanib, Given to Patients With Metastatic Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: Sponsor decision to end monotherapy development of the compound in breast cancer."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 1, 'depth_deficits': ['primary literature sources 3 < 6']}`
