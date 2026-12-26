# NicheCompass Mechanistic Target Discovery Dossier: CSF1_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `ded326e3a66a3489ebcb100ff8f588f8e569829978fffd8c13b1bc50a2bca330`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `CSF1 / CSF1R, CSF2RA, CSF3R` -> `Macrophage` -> `CSF1_ligand_receptor_GP`

## 1. Niche Level
### FB-Myeloid (`xenium_human_breast_cancer_fb_myeloid`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_09_hbc_csf1_csf1r_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.07 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"
- [PMID:34830923] (verified=True): "Colony stimulating factor-1 receptor (CSF-1R) is a class III receptor tyrosine kinase that is encoded by the CSF1R gene, previously called the c-fms protooncogene [1]."
- [PMID:34073849] (verified=True): "As evident from Table 1, KAIMRC2 cells highly express CD47, CD116 (GM-CSFR), CD49c (ITGA3), CD324 (E-cadherin), Aldehyde Dehydrogenase 1 (ALDH1A1), and CD44 suggesting a breast epithelial phenotype."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CSF1) adjacent to Macrophage.)
- **Quote** [Fixture:nc_09_hbc_csf1_csf1r_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.07 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CSF1R, CSF2RA, CSF3R with intrinsic CSF1_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_09_hbc_csf1_csf1r_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.07 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"

#### 3. Gene Programme: CSF1_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CSF1 | `ENSG00000184371` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:34830923 |
| CSF1R | `ENSG00000182578` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:34830923 |
| CSF2RA | `ENSG00000198223` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CSF1 |
| CSF3R | `ENSG00000119535` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CSF1 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CSF1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:34830923, verified=True] "Colony stimulating factor-1 receptor (CSF-1R) is a class III receptor tyrosine kinase that is encoded by the CSF1R gene, previously called the c-fms protooncogene [1]."
- **CSF1R** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:34830923, verified=True] "Colony stimulating factor-1 receptor (CSF-1R) is a class III receptor tyrosine kinase that is encoded by the CSF1R gene, previously called the c-fms protooncogene [1]."
- **CSF2RA** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CSF1, verified=True] "CSF1	CSF2RA	ligand_to_receptor	True	False	3"
- **CSF3R** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CSF1, verified=True] "CSF1	CSF2RA	ligand_to_receptor	True	False	3"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_09_hbc_csf1_csf1r_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.07 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: CSF1, CSF1R, CSF2RA, CSF3R
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:29796177] (verified=True): "CSF-1R is the product of the receptor tyrosine kinase c-fms proto-oncogene [7]."
- [PMID:34830923] (verified=True): "Colony stimulating factor-1 receptor (CSF-1R) is a class III receptor tyrosine kinase that is encoded by the CSF1R gene, previously called the c-fms protooncogene [1]."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:29796177, verified=True): Tier 1 adversarial triage signal (2018): Differential prognostic impact of interleukin-34 mRNA expression and infiltrating immune cell composition in intrinsic breast cancer subtypes. Quote: "CSF-1R is the product of the receptor tyrosine kinase c-fms proto-oncogene [7]."
- **[MAJOR] clinical_safety_efficacy** (PMID:34830923, verified=True): Tier 1 adversarial triage signal (2021): Prognostic Significance of CSF-1R Expression in Early Invasive Breast Cancer. Quote: "Colony stimulating factor-1 receptor (CSF-1R) is a class III receptor tyrosine kinase that is encoded by the CSF1R gene, previously called the c-fms protooncogene [1]."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03285607, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT03285607: MCS110 Combined With Neoadjuvant Doxorubicin, Cyclophosphamide, and Weekly Paclitaxel in Patients With Hormone-Receptor Positive and HER2- Breast Cancer Quote: "overallStatus=WITHDRAWN. whyStopped: Drug provider decided not to move forward with the study."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT00095862, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT00095862: Vaccine Therapy in Treating Patients With HER2/Neu Positive or Negative Stage IV Breast Cancer or Other HER2/Neu Positive Cancers Quote: "overallStatus=TERMINATED. whyStopped: Reason not specified in registry."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03498716, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT03498716: A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In Patients With Operable Triple-Negative Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: The study was terminated by the sponsor following interim analysis as the primary endpoint of iDFS crossed the pre-specified futility boundary of hazard ratio \> 1 in the Intent-to-Treat (ITT) population."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 5, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 3 < 6']}`
