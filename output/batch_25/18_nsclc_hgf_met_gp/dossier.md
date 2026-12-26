# NicheCompass Mechanistic Target Discovery Dossier: HGF_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `9058048a95faef326bb5bb85e750d2fe691bd455298c77a7435725025586b140`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `HGF / CD44, EGFR, FN1, MAPK1, MAPK3, MET, NRP1, SDC1, SDC2, STAT3` -> `Tumour` -> `HGF_ligand_receptor_GP`

## 1. Niche Level
### 1- Tumor (stroma border) (`nanostring_cosmx_human_nsclc_1_tumor_stroma_border`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_18_nsclc_hgf_met_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.06 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"
- [PMID:36922519] (verified=True): "Epithelial growth factor receptor (EGFR also ERBB1or HER1) has been the most well studied of the four members of the ErbB family."
- [PMID:39640056] (verified=True): "AFA, an irreversible TKI, exerts its pharmacological activity by inhibiting certain tyrosine kinases, particularly in the ErbB family, including EGFR (ErbB1), HER2 (ErbB2), and HER4 (ErbB4)."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (HGF) adjacent to Tumour.)
- **Quote** [Fixture:nc_18_nsclc_hgf_met_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.06 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"
### Tumour (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD44, EGFR, FN1, MAPK1, MAPK3, MET, NRP1, SDC1, SDC2, STAT3 with intrinsic HGF_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_18_nsclc_hgf_met_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.06 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"

#### 3. Gene Programme: HGF_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| HGF | `ENSG00000019991` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:36922519 |
| CD44 | `ENSG00000026508` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:36922519 |
| EGFR | `ENSG00000146648` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| FN1 | `ENSG00000115414` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| MAPK1 | `ENSG00000100030` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| MAPK3 | `ENSG00000102882` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| MET | `ENSG00000105976` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| NRP1 | `ENSG00000099250` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| SDC1 | `ENSG00000115884` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| SDC2 | `ENSG00000169439` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |
| STAT3 | `ENSG00000168610` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/HGF |

##### 4. Gene-Level Verified Verbatim Quotes
- **HGF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:36922519, verified=True] "Epithelial growth factor receptor (EGFR also ERBB1or HER1) has been the most well studied of the four members of the ErbB family."
- **CD44** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:36922519, verified=True] "Epithelial growth factor receptor (EGFR also ERBB1or HER1) has been the most well studied of the four members of the ErbB family."
- **EGFR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **FN1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **MAPK1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **MAPK3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **MET** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **NRP1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **SDC1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **SDC2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
- **STAT3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/HGF, verified=True] "HGF	MET	ligand_to_receptor	True	False	64"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `REVISE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_18_nsclc_hgf_met_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.06 (empirical p=0.0007 at 30.0 um), progression Spearman rho=0.68"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (11 genes)**: HGF, CD44, EGFR, FN1, MAPK1, MAPK3, MET, NRP1, SDC1, SDC2, STAT3
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:36922519] (verified=True): "Epithelial growth factor receptor (EGFR also ERBB1or HER1) has been the most well studied of the four members of the ErbB family."
- [PMID:39640056] (verified=True): "AFA, an irreversible TKI, exerts its pharmacological activity by inhibiting certain tyrosine kinases, particularly in the ErbB family, including EGFR (ErbB1), HER2 (ErbB2), and HER4 (ErbB4)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:36922519, verified=True): Tier 1 adversarial triage signal (2023): Comprehensive characterization of B7 family members in NSCLC and identification of its regulatory network. Quote: "Epithelial growth factor receptor (EGFR also ERBB1or HER1) has been the most well studied of the four members of the ErbB family."
- **[MAJOR] clinical_safety_efficacy** (PMID:39640056, verified=True): Tier 1 adversarial triage signal (2024): Biopharmaceutical and pharmacokinetic attributes to drive nanoformulations of small molecule tyrosine kinase inhibitors. Quote: "AFA, an irreversible TKI, exerts its pharmacological activity by inhibiting certain tyrosine kinases, particularly in the ErbB family, including EGFR (ErbB1), HER2 (ErbB2), and HER4 (ErbB4)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05045404, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT05045404: Poziotinib and Ramucirumab for the Treatment of EGFR Exon 20 Mutant Stage IV Non-small Cell Lung Cancer Quote: "overallStatus=WITHDRAWN. whyStopped: Study closed due to funding, 0 patient accrual."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02775006, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02775006: Docetaxel Versus Intercalated Erlotinib-docetaxel in Patients With Relapsed EGFR Wild Type, ALK Negative Non Squamous Cell Carcinoma Quote: "overallStatus=TERMINATED. whyStopped: accrual to slow, target not achievable"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02342353, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02342353: Pacritinib in Patients With Endothelial Growth Factor (EGFR) Mutant Non-small Cell Lung Cancer (NSCLC) After EGFR Tyrosine Kinase Inhibitor (TKI) Quote: "overallStatus=TERMINATED. whyStopped: Drug shortage"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT00694603, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT00694603: Cetuximab as Therapy for Recurrent Non-Small Cell Lung Cancer Patients Who Have Received Prior Therapy Quote: "overallStatus=TERMINATED. whyStopped: Slow accrual"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 3 < 6']}`
