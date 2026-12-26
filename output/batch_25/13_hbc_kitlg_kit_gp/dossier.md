# NicheCompass Mechanistic Target Discovery Dossier: KITLG_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `5df1c188e1eccef66413ef42c28e2617f198317724585c9295fc40c2a4ae204a`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `KITLG / EPOR, KIT, STAT3` -> `Mast` -> `KITLG_ligand_receptor_GP`

## 1. Niche Level
### Mast-Stromal (`xenium_human_breast_cancer_mast_stromal`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_13_hbc_kitlg_kit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.64 (empirical p=0.0042 at 30.0 um), progression Spearman rho=0.46"
- [PMC13243316] (verified=True): "(c) Immunohistochemical staining of CD117 (c-kit)."
- [PMID:42938240] (verified=True): "Proto-oncogene c-kit (CD117) is a transmembrane tyrosine kinase receptor and can be activated through binding to a ligand called stem cell factor (SCF)."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (KITLG) adjacent to Mast.)
- **Quote** [Fixture:nc_13_hbc_kitlg_kit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.64 (empirical p=0.0042 at 30.0 um), progression Spearman rho=0.46"
### Mast (`CL:0000097`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing EPOR, KIT, STAT3 with intrinsic KITLG_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_13_hbc_kitlg_kit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.64 (empirical p=0.0042 at 30.0 um), progression Spearman rho=0.46"

#### 3. Gene Programme: KITLG_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| KITLG | `ENSG00000049130` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMC13243316 |
| EPOR | `ENSG00000187266` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMC13243316 |
| KIT | `ENSG00000157404` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/KITLG |
| STAT3 | `ENSG00000168610` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/KITLG |

##### 4. Gene-Level Verified Verbatim Quotes
- **KITLG** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMC13243316, verified=True] "(c) Immunohistochemical staining of CD117 (c-kit)."
- **EPOR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMC13243316, verified=True] "(c) Immunohistochemical staining of CD117 (c-kit)."
- **KIT** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/KITLG, verified=True] "KITLG	KIT	ligand_to_receptor	True	False	43"
- **STAT3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/KITLG, verified=True] "KITLG	KIT	ligand_to_receptor	True	False	43"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_13_hbc_kitlg_kit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.64 (empirical p=0.0042 at 30.0 um), progression Spearman rho=0.46"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: KITLG, EPOR, KIT, STAT3
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMC13243316] (verified=True): "(c) Immunohistochemical staining of CD117 (c-kit)."
- [PMID:30487967] (verified=True): "Immunoperoxidase CD117 (c-KIT) stained tissue section of a skin biopsy of the left breast."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMC13243316, verified=True): Tier 1 adversarial triage signal (2026): Adenoid cystic carcinoma of the breast: a case report and literature review Quote: "(c) Immunohistochemical staining of CD117 (c-kit)."
- **[MAJOR] clinical_safety_efficacy** (PMID:30487967, verified=True): Tier 1 adversarial triage signal (2018): Radiotherapy for breast cancer associated with a cutaneous presentation of systemic mastocytosis-a case report and literature review. Quote: "Immunoperoxidase CD117 (c-KIT) stained tissue section of a skin biopsy of the left breast."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT00005993, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT00005993: Biological Therapies Following Peripheral Stem Cell Transplantation in Treating Patients With Non-Hodgkin's Lymphoma, Hodgkin's Disease, or Advanced Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: Reason not specified in registry."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03199040, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT03199040: Neoantigen DNA Vaccine Alone vs. Neoantigen DNA Vaccine Plus Durvalumab in Triple Negative Breast Cancer Patients Following Standard of Care Therapy Quote: "overallStatus=TERMINATED. whyStopped: Drugs/equipment unavailable and insufficient funding"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02696759, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02696759: Gut Microbiome & Gastrointestinal Toxicities as Determinants of Response to Neoadjuvant Chemo for Advanced Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: PI left institution in 2019. Study was placed on hold at that time and will not be resuming. No data analysis was performed."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT00869674, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT00869674: GeneSearch™ Breast Lymph Node (BLN) Assay China Registration Study Quote: "overallStatus=TERMINATED. whyStopped: Investigational products has been suspended from the US market"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
