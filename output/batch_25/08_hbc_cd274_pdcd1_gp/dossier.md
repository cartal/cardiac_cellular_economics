# NicheCompass Mechanistic Target Discovery Dossier: CD274_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `9bd1a4988bcca6fc44d2f74849e4ce051a7a14edd8c64fc8a0bac012e1039d52`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Epithelial` -> `CD274 / CD80, PDCD1, PDCD1LG2` -> `CD8+T` -> `CD274_ligand_receptor_GP`

## 1. Niche Level
### Epi-Immune (`xenium_human_breast_cancer_epi_immune`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"
- [PMID:42094596] (verified=True): "Besides binding to PD-1, PD-L1 has also been demonstrated to bind to B7-1 (CD80), inhibiting T cell costimulatory signaling by displacing CD80 from CD28 and further restricting T cell activation 35, 36."
- [PMID:42212164] (verified=True): "To date, 10 B7 family members have been identified: B7-1 (CD80), B7-2 (CD86), B7-DC (PD-L2/CD273), B7-H1, B7-H2, B7-H3, B7-H4, B7-H5, B7-H6, and B7-H7 (14–16)."

## 2. Cell Types in Niche
### Epithelial (`CL:0000066`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CD274) adjacent to CD8+T.)
- **Quote** [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD80, PDCD1, PDCD1LG2 with intrinsic CD274_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"

#### 3. Gene Programme: CD274_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CD274 | `ENSG00000120217` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42094596 |
| CD80 | `ENSG00000121594` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42094596 |
| PDCD1 | `ENSG00000188389` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD274 |
| PDCD1LG2 | `ENSG00000197646` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD274 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CD274** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42094596, verified=True] "Besides binding to PD-1, PD-L1 has also been demonstrated to bind to B7-1 (CD80), inhibiting T cell costimulatory signaling by displacing CD80 from CD28 and further restricting T cell activation 35, 36."
- **CD80** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42094596, verified=True] "Besides binding to PD-1, PD-L1 has also been demonstrated to bind to B7-1 (CD80), inhibiting T cell costimulatory signaling by displacing CD80 from CD28 and further restricting T cell activation 35, 36."
- **PDCD1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD274, verified=True] "CD274	PDCD1	ligand_to_receptor	True	False	30"
- **PDCD1LG2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD274, verified=True] "CD274	PDCD1	ligand_to_receptor	True	False	30"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: CD274, CD80, PDCD1, PDCD1LG2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:30603685] (verified=True): "(B) No PD-1 and CD80 (B7-1) expression by Mock/624mel and B7-H1/624mel cells."
- [PMID:30607158] (verified=True): "The most-studied immune mediators include CTLA-4 and its shared ligands, CD80 (B7-1), and CD86 (B7-2), as well as programmed cell death (PD)-1 and its shared ligands, CD274 (B7-H1) and PDCD1LG2 (B7-DC)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:30603685, verified=True): Tier 1 adversarial triage signal (2018): Targeting B7-H1 (PD-L1) sensitizes cancer cells to chemotherapy. Quote: "(B) No PD-1 and CD80 (B7-1) expression by Mock/624mel and B7-H1/624mel cells."
- **[MAJOR] clinical_safety_efficacy** (PMID:30607158, verified=True): Tier 1 adversarial triage signal (2018): miR-195/miR-497 Regulate CD274 Expression of Immune Regulatory Ligands in Triple-Negative Breast Cancer. Quote: "The most-studied immune mediators include CTLA-4 and its shared ligands, CD80 (B7-1), and CD86 (B7-2), as well as programmed cell death (PD)-1 and its shared ligands, CD274 (B7-H1) and PDCD1LG2 (B7-DC)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03330405, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT03330405: Javelin Parp Medley: Avelumab Plus Talazoparib In Locally Advanced Or Metastatic Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: The study was terminated since there was no need for further safety or efficacy data to be collected. The participants having benefit from the investigational treatments have been moved to a continuation study (NCT05059522)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04740918, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04740918: A Study of Trastuzumab Emtansine in Combination With Atezolizumab or Placebo as a Treatment for Participants With Human Epidermal Growth Factor 2 (HER2)-Positive and Programmed Death-ligand 1 (PD-L1)-Positive Locally Advanced (LABC) or Metastatic Breast Cancer (MBC) Quote: "overallStatus=TERMINATED. whyStopped: Due to low enrollment, the Sponsor decided to prematurely terminate the study"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04690855, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04690855: A Study to Evaluate TAlazoparib, Radiotherapy and Atezolizumab in gBRCA 1/2 Negative Patients With PD-L1+ Metastatic Triple Negative Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: This study has been terminated due to Lack of Accrual."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03644589, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT03644589: Effect of Pembrolizumab and Cisplatin on Metastatic, Locally Recurrent or Inoperable Triple-Negative Breast Cancer Quote: "overallStatus=WITHDRAWN. whyStopped: No participants enrolled."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
