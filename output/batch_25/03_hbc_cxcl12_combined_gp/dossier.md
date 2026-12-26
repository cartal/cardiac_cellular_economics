# NicheCompass Mechanistic Target Discovery Dossier: CXCL12_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `c2fc1d1c3950264e6d86f6e7374d29f655b791eaae38a05c0bbed4082aac8415`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `CXCL12 / ACKR3, CD4, CXCR3, CXCR4, DPP4, ITGA4, ITGA5, ITGAV, ITGB1, ITGB3` -> `CD4+T` -> `CXCL12_ligand_receptor_GP`

## 1. Niche Level
### FB-Lymphoid (`xenium_human_breast_cancer_fb_lymphoid`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_03_hbc_cxcl12_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.04 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"
- [PMID:37564657] (verified=True): "CXCL12 mainly interacts with the seven-transmembrane receptors CXCR4 and ACKR3, also known as chemokine receptor RDC-1 or CXCR7."
- [PMID:38004606] (verified=True): "CXCL12, also referred to as stromal cell-derived factor-1 (SDF-1), enhances cancer cell metastasis via TGF-β1 secretion [34]."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CXCL12) adjacent to CD4+T.)
- **Quote** [Fixture:nc_03_hbc_cxcl12_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.04 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"
### CD4+T (`CL:0000624`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ACKR3, CD4, CXCR3, CXCR4, DPP4, ITGA4, ITGA5, ITGAV, ITGB1, ITGB3 with intrinsic CXCL12_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_03_hbc_cxcl12_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.04 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"

#### 3. Gene Programme: CXCL12_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CXCL12 | `ENSG00000107562` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37564657 |
| ACKR3 | `ENSG00000144476` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37564657 |
| CD4 | `ENSG00000010610` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| CXCR3 | `ENSG00000186810` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| CXCR4 | `ENSG00000121966` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| DPP4 | `ENSG00000197635` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| ITGA4 | `ENSG00000115232` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| ITGA5 | `ENSG00000161638` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| ITGAV | `ENSG00000138448` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| ITGB1 | `ENSG00000150093` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |
| ITGB3 | `ENSG00000259207` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CXCL12 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CXCL12** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37564657, verified=True] "CXCL12 mainly interacts with the seven-transmembrane receptors CXCR4 and ACKR3, also known as chemokine receptor RDC-1 or CXCR7."
- **ACKR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37564657, verified=True] "CXCL12 mainly interacts with the seven-transmembrane receptors CXCR4 and ACKR3, also known as chemokine receptor RDC-1 or CXCR7."
- **CD4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **CXCR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **CXCR4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **DPP4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **ITGA4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **ITGA5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **ITGAV** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **ITGB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
- **ITGB3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CXCL12, verified=True] "CXCL12	ACKR3	ligand_to_receptor	True	False	22"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_03_hbc_cxcl12_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.04 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (11 genes)**: CXCL12, ACKR3, CD4, CXCR3, CXCR4, DPP4, ITGA4, ITGA5, ITGAV, ITGB1, ITGB3
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:37564657] (verified=True): "CXCL12 mainly interacts with the seven-transmembrane receptors CXCR4 and ACKR3, also known as chemokine receptor RDC-1 or CXCR7."
- [PMID:21300915] (verified=True): "Recently, CXCR7 (formerly RDC-1) has been identified as an alternative receptor for CXCL12 that also binds CXCL11 (Burns et al., 2006)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:37564657, verified=True): Tier 1 adversarial triage signal (2023): Integrative multi-omics analyses unravel the immunological implication and prognostic significance of CXCL12 in breast cancer. Quote: "CXCL12 mainly interacts with the seven-transmembrane receptors CXCR4 and ACKR3, also known as chemokine receptor RDC-1 or CXCR7."
- **[MAJOR] clinical_safety_efficacy** (PMID:21300915, verified=True): Tier 1 adversarial triage signal (2011): CXCR7 influences leukocyte entry into the CNS parenchyma by controlling abluminal CXCL12 abundance during autoimmunity. Quote: "Recently, CXCR7 (formerly RDC-1) has been identified as an alternative receptor for CXCL12 that also binds CXCL11 (Burns et al., 2006)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04639245, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04639245: Genetically Engineered Cells (MAGE-A1-specific T Cell Receptor-transduced Autologous T-cells) and Atezolizumab for the Treatment of Metastatic Triple Negative Breast Cancer, Urothelial Cancer, or Non-small Cell Lung Cancer Quote: "overallStatus=TERMINATED. whyStopped: Terminated due to slow accrual."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05465590, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT05465590: A Phase 1 Study to Evaluate Paclitaxel Conjugated CXC Receptor 4 Antagonist (MB1707) in Patients With Advanced Cancer Quote: "overallStatus=WITHDRAWN. whyStopped: The study was terminated due to Sponsor decision"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05385705, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT05385705: A Study of Allogenic Natural Killer Cells in Combination With Trastuzumab and Pertuzumab in Adult Patients With Refractory Metastatic Her2 Positive Breast Cancer. NK-ACT-BC_2020 Quote: "overallStatus=TERMINATED. whyStopped: Slow recruitment rate"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05378464, verified=True): ClinicalTrials.gov API v2 SUSPENDED trial NCT05378464: Adoptive T Cell Therapy Following HER2-Pulsed Dendritic Cell Vaccine & Pepinemab /Trastuzumab in Patients w/ Metastatic HER2+ Breast Cancer Quote: "overallStatus=SUSPENDED. whyStopped: Wait for the DLT period with our current patient and will not be enrolling any more."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
