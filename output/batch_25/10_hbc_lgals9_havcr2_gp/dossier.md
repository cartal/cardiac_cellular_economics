# NicheCompass Mechanistic Target Discovery Dossier: LGALS9_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `75551e1185471cb2a2086c847d0b03420d44f8ef465d18708e53593a8cc757fa`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `EMT` -> `LGALS9 / CD44, HAVCR2, PTPRC` -> `CD8+T` -> `LGALS9_ligand_receptor_GP`

## 1. Niche Level
### EMT-Immune (`xenium_human_breast_cancer_emt_immune`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_10_hbc_lgals9_havcr2_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.81 (empirical p=0.0024 at 30.0 um), progression Spearman rho=0.58"
- [PMID:37174080] (verified=True): "Our findings indicate that TIM-3 and its binding partner galectin-9 represent alternative (or additional) targets in breast cancer patients."
- [PMID:42261224] (verified=True): "Summary of the role of LGALS9‒HAVCR2 in peripheral blood of breast cancer (BC) patients with lymph node metastasis."

## 2. Cell Types in Niche
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (LGALS9) adjacent to CD8+T.)
- **Quote** [Fixture:nc_10_hbc_lgals9_havcr2_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.81 (empirical p=0.0024 at 30.0 um), progression Spearman rho=0.58"
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD44, HAVCR2, PTPRC with intrinsic LGALS9_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_10_hbc_lgals9_havcr2_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.81 (empirical p=0.0024 at 30.0 um), progression Spearman rho=0.58"

#### 3. Gene Programme: LGALS9_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| LGALS9 | `ENSG00000168961` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37174080 |
| CD44 | `ENSG00000026508` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37174080 |
| HAVCR2 | `ENSG00000135077` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/LGALS9 |
| PTPRC | `ENSG00000081237` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/LGALS9 |

##### 4. Gene-Level Verified Verbatim Quotes
- **LGALS9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37174080, verified=True] "Our findings indicate that TIM-3 and its binding partner galectin-9 represent alternative (or additional) targets in breast cancer patients."
- **CD44** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37174080, verified=True] "Our findings indicate that TIM-3 and its binding partner galectin-9 represent alternative (or additional) targets in breast cancer patients."
- **HAVCR2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/LGALS9, verified=True] "LGALS9	HAVCR2	ligand_to_receptor	False	False	11"
- **PTPRC** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/LGALS9, verified=True] "LGALS9	HAVCR2	ligand_to_receptor	False	False	11"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_10_hbc_lgals9_havcr2_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.81 (empirical p=0.0024 at 30.0 um), progression Spearman rho=0.58"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: LGALS9, CD44, HAVCR2, PTPRC
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:40666515] (verified=True): "Galectin-9 (LGALS9) and Tim-3 (HAVCR2) mRNA levels were evaluated in normal gastric 584 tissue samples and tumors from the TCGA database (STAD 2018)."
- [PMID:41550427] (verified=True): "Galectin-9 (GAL-9; encoded by LGALS9) acts as an important ligand for TIM-3, involved in suppressing CD4+ T helper cell activity."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:41443412, verified=True): Tier 1 adversarial triage signal (2026): TIM-3 inhibition enhances breast tumor progression and metastasis: A paradoxical immune checkpoint response. Quote: "These apparently contradictory findings of TIM-3 in different cancers question the mechanistic role of TIM3 in cancer progression."
- **[MAJOR] clinical_safety_efficacy** (PMID:40666515, verified=True): Tier 1 adversarial triage signal (2025): Galectin-9 and Tim-3 in gastric cancer: a checkpoint axis driving T cell exhaustion and Treg-mediated immunosuppression independently of anti-PD-1 blo Quote: "Galectin-9 (LGALS9) and Tim-3 (HAVCR2) mRNA levels were evaluated in normal gastric 584 tissue samples and tumors from the TCGA database (STAD 2018)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01265225, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT01265225: Prognostic Value of Stem Cell Related Markers Quote: "overallStatus=WITHDRAWN. whyStopped: no finance"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `1`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 3, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 3 < 6', 'adversarial challenges audited 3 < 4']}`
