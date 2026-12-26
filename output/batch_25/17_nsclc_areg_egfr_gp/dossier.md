# NicheCompass Mechanistic Target Discovery Dossier: AREG_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `5307d2f9d7c56c304b011524524df11d6639021d4c3f17ed9225a23e771dd5c7`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Tumour` -> `AREG / EGFR, ERBB2, ERBB3, MMP9` -> `Tumour` -> `AREG_ligand_receptor_GP`

## 1. Niche Level
### 2- Tumor interior (`nanostring_cosmx_human_nsclc_2_tumor_interior`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_17_nsclc_areg_egfr_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.16 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.72"
- [PMID:41513629] (verified=True): "The EGFR family consists of four receptor subtypes: EGFR/ErbB1/HER1, ErbB2/Neu/HER2, ErbB3/HER3, and ErbB4/HER4."
- [PMID:35494243] (verified=True): "The human HER/ERBB family of RTKs includes ERBB1 (EGFR, also known as HER1), ERBB2 (HER2), ERBB3 (HER3), and ERBB4 (HER4)."

## 2. Cell Types in Niche
### Tumour (`CL:0001063`, 50% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (AREG) adjacent to Tumour.)
- **Quote** [Fixture:nc_17_nsclc_areg_egfr_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.16 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.72"
### Fibroblast (`CL:0000057`, 50% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 50% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_17_nsclc_areg_egfr_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.16 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.72"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (5 genes)**: AREG, EGFR, ERBB2, ERBB3, MMP9
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:41513629] (verified=True): "The EGFR family consists of four receptor subtypes: EGFR/ErbB1/HER1, ErbB2/Neu/HER2, ErbB3/HER3, and ErbB4/HER4."
- [PMID:35494243] (verified=True): "The human HER/ERBB family of RTKs includes ERBB1 (EGFR, also known as HER1), ERBB2 (HER2), ERBB3 (HER3), and ERBB4 (HER4)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:41513629, verified=True): Tier 1 adversarial triage signal (2026): Investigating the role of EGFR signalling in muscle dystrophies: implications for Duchenne muscular dystrophy. Quote: "The EGFR family consists of four receptor subtypes: EGFR/ErbB1/HER1, ErbB2/Neu/HER2, ErbB3/HER3, and ErbB4/HER4."
- **[MAJOR] clinical_safety_efficacy** (PMID:35494243, verified=True): Tier 1 adversarial triage signal (2022): Betacellulin promotes tumor development and EGFR mutant lung cancer growth by stimulating the EGFR pathway and suppressing apoptosis. Quote: "The human HER/ERBB family of RTKs includes ERBB1 (EGFR, also known as HER1), ERBB2 (HER2), ERBB3 (HER3), and ERBB4 (HER4)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05045404, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT05045404: Poziotinib and Ramucirumab for the Treatment of EGFR Exon 20 Mutant Stage IV Non-small Cell Lung Cancer Quote: "overallStatus=WITHDRAWN. whyStopped: Study closed due to funding, 0 patient accrual."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT06714617, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT06714617: Evaluate BL-M17D1 in Patients w/HER2-Expressing/Mutant Advanced or Metastatic Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: The decision is based only on the Sponsor's internal portfolio prioritization and resource management considerations and is not due to the investigational product's toxicity considerations."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02775006, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02775006: Docetaxel Versus Intercalated Erlotinib-docetaxel in Patients With Relapsed EGFR Wild Type, ALK Negative Non Squamous Cell Carcinoma Quote: "overallStatus=TERMINATED. whyStopped: accrual to slow, target not achievable"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02342353, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02342353: Pacritinib in Patients With Endothelial Growth Factor (EGFR) Mutant Non-small Cell Lung Cancer (NSCLC) After EGFR Tyrosine Kinase Inhibitor (TKI) Quote: "overallStatus=TERMINATED. whyStopped: Drug shortage"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
