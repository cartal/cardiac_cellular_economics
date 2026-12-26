# NicheCompass Mechanistic Target Discovery Dossier: NRG1_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `d3a2a313651744dd466343f00adcd772bf07aba1ead3ba6750e6432b519b71e1`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `NRG1 / EGFR, ERBB2, ERBB3, ERBB4, ITGAV, ITGB3, PTK2` -> `Epithelial` -> `NRG1_ligand_receptor_GP`

## 1. Niche Level
### FB-Epi (`xenium_human_breast_cancer_fb_epi`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_06_hbc_nrg1_erbb3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.15 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.72"
- [PMID:41476674] (verified=True): "Neuregulin-1 (NRG1), a membrane glycoprotein and member of the epidermal growth factor (EGF) family, plays essential roles in cell growth and differentiation by binding to HER3 and HER4 receptors and activating downstream ErbB signaling.15,16 Although NRG1 has been implicated in resistance to HER2-targeted therapies in breast cancer, its role in TNBC remains poorly understood.17 Given the heterogeneity of CAFs and their dynamic interactions with tumor cells, this study aimed to investigate the expression and functional role of NRG1 in TNBC, particularly its secretion by CAFs, and its impact on tumor progression and patient prognosis."
- [PMID:40737710] (verified=True): "The EGFR family consists of 4 members: EGFR (ErbB1, HER1), ErbB2 (HER2, neu in rodents), ErbB3 (HER3), and ErbB4 (HER4)."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (NRG1) adjacent to Epithelial.)
- **Quote** [Fixture:nc_06_hbc_nrg1_erbb3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.15 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.72"
### Epithelial (`CL:0000066`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing EGFR, ERBB2, ERBB3, ERBB4, ITGAV, ITGB3, PTK2 with intrinsic NRG1_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_06_hbc_nrg1_erbb3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.15 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.72"

#### 3. Gene Programme: NRG1_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| NRG1 | `ENSG00000157168` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41476674 |
| EGFR | `ENSG00000146648` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41476674 |
| ERBB2 | `ENSG00000141736` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |
| ERBB3 | `ENSG00000065361` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |
| ERBB4 | `ENSG00000178568` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |
| ITGAV | `ENSG00000138448` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |
| ITGB3 | `ENSG00000259207` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |
| PTK2 | `ENSG00000169398` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/NRG1 |

##### 4. Gene-Level Verified Verbatim Quotes
- **NRG1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41476674, verified=True] "Neuregulin-1 (NRG1), a membrane glycoprotein and member of the epidermal growth factor (EGF) family, plays essential roles in cell growth and differentiation by binding to HER3 and HER4 receptors and activating downstream ErbB signaling.15,16 Although NRG1 has been implicated in resistance to HER2-targeted therapies in breast cancer, its role in TNBC remains poorly understood.17 Given the heterogeneity of CAFs and their dynamic interactions with tumor cells, this study aimed to investigate the expression and functional role of NRG1 in TNBC, particularly its secretion by CAFs, and its impact on tumor progression and patient prognosis."
- **EGFR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41476674, verified=True] "Neuregulin-1 (NRG1), a membrane glycoprotein and member of the epidermal growth factor (EGF) family, plays essential roles in cell growth and differentiation by binding to HER3 and HER4 receptors and activating downstream ErbB signaling.15,16 Although NRG1 has been implicated in resistance to HER2-targeted therapies in breast cancer, its role in TNBC remains poorly understood.17 Given the heterogeneity of CAFs and their dynamic interactions with tumor cells, this study aimed to investigate the expression and functional role of NRG1 in TNBC, particularly its secretion by CAFs, and its impact on tumor progression and patient prognosis."
- **ERBB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
- **ERBB3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
- **ERBB4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
- **ITGAV** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
- **ITGB3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
- **PTK2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/NRG1, verified=True] "NRG1	ERBB2	ligand_to_receptor	True	False	13"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_06_hbc_nrg1_erbb3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.15 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.72"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (8 genes)**: NRG1, EGFR, ERBB2, ERBB3, ERBB4, ITGAV, ITGB3, PTK2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:40737710] (verified=True): "The EGFR family consists of 4 members: EGFR (ErbB1, HER1), ErbB2 (HER2, neu in rodents), ErbB3 (HER3), and ErbB4 (HER4)."
- [PMID:28653173] (verified=True): "Finally, the effect of Ad-DCN transduction on the expression of the ErbB family members, EGFR (ErbB1), ErbB2 (HER-2, c-Neu), ErbB3 and ErbB4 was also analyzed."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:40737710, verified=True): Tier 1 adversarial triage signal (2025): Single Ascending-Dose Study of Selective ErbB4 Agonist JK07 in Heart Failure With Reduced Ejection Fraction. Quote: "The EGFR family consists of 4 members: EGFR (ErbB1, HER1), ErbB2 (HER2, neu in rodents), ErbB3 (HER3), and ErbB4 (HER4)."
- **[MAJOR] clinical_safety_efficacy** (PMID:28653173, verified=True): Tier 1 adversarial triage signal (2017): Human Metaplastic Breast Carcinoma and Decorin. Quote: "Finally, the effect of Ad-DCN transduction on the expression of the ErbB family members, EGFR (ErbB1), ErbB2 (HER-2, c-Neu), ErbB3 and ErbB4 was also analyzed."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT00016276, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT00016276: Combination Chemotherapy, Surgery, and Radiation Therapy With or Without Dexrazoxane and Trastuzumab in Treating Women With Stage III or Stage IV Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: Administratively complete."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT06714617, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT06714617: Evaluate BL-M17D1 in Patients w/HER2-Expressing/Mutant Advanced or Metastatic Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: The decision is based only on the Sponsor's internal portfolio prioritization and resource management considerations and is not due to the investigational product's toxicity considerations."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01512199, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT01512199: Phase 1b/2 Study of U3-1287 in Combination With Trastuzumab Plus Paclitaxel in Newly Diagnosed Metastatic Breast Cancer (MBC) Quote: "overallStatus=TERMINATED. whyStopped: Improved, different standard of care caused business decision to terminate"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01368263, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT01368263: Goserelin and Letrozole or Anastrozole in Premenopausal Patients With Stage II-III Estrogen Receptor-Positive Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: Due to funding source and lack of accrual"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
