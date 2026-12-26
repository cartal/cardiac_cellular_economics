# NicheCompass Mechanistic Target Discovery Dossier: CCL5_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `f3c1faa6be6917bcb4917b0e87046e3887c12188ce7526a9938f48e205b9a103`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `CD8+T` -> `CCL5 / ACKR1, ACKR2, ACKR4, CCR1, CCR3, CCR4, CCR5, CXCR3, DPP4, GPR75, SDC1` -> `CD4+T` -> `CCL5_ligand_receptor_GP`

## 1. Niche Level
### CD4+T (`xenium_human_breast_cancer_cd4_t`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_07_hbc_ccl5_ccr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.88 (empirical p=0.0018 at 30.0 um), progression Spearman rho=0.61"
- [PMID:42773463] (verified=True): "For other CCL5-binding receptors including CCR1, CCR4, ACKR1, ACKR2 and CCRL2, breast cancer-specific mechanistic research is extremely scarce at present."
- [PMID:40853589] (verified=True): "Among Sub-Saharan African populations, the FY- genetic variant predominates, inhibiting DARC/ACKR1 expression in red blood cells and conferring malaria resistance."

## 2. Cell Types in Niche
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CCL5) adjacent to CD4+T.)
- **Quote** [Fixture:nc_07_hbc_ccl5_ccr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.88 (empirical p=0.0018 at 30.0 um), progression Spearman rho=0.61"
### CD4+T (`CL:0000624`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ACKR1, ACKR2, ACKR4, CCR1, CCR3, CCR4, CCR5, CXCR3, DPP4, GPR75, SDC1 with intrinsic CCL5_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_07_hbc_ccl5_ccr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.88 (empirical p=0.0018 at 30.0 um), progression Spearman rho=0.61"

#### 3. Gene Programme: CCL5_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CCL5 | `ENSG00000271503` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42773463 |
| ACKR1 | `ENSG00000213088` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42773463 |
| ACKR2 | `ENSG00000144648` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| ACKR4 | `ENSG00000129048` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| CCR1 | `ENSG00000163823` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| CCR3 | `ENSG00000183625` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| CCR4 | `ENSG00000183813` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| CCR5 | `ENSG00000160791` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| CXCR3 | `ENSG00000186810` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| DPP4 | `ENSG00000197635` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| GPR75 | `ENSG00000119737` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |
| SDC1 | `ENSG00000115884` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL5 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CCL5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42773463, verified=True] "For other CCL5-binding receptors including CCR1, CCR4, ACKR1, ACKR2 and CCRL2, breast cancer-specific mechanistic research is extremely scarce at present."
- **ACKR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42773463, verified=True] "For other CCL5-binding receptors including CCR1, CCR4, ACKR1, ACKR2 and CCRL2, breast cancer-specific mechanistic research is extremely scarce at present."
- **ACKR2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **ACKR4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **CCR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **CCR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **CCR4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **CCR5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **CXCR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **DPP4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **GPR75** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
- **SDC1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL5, verified=True] "CCL5	CCR5	ligand_to_receptor	True	False	62"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_07_hbc_ccl5_ccr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.88 (empirical p=0.0018 at 30.0 um), progression Spearman rho=0.61"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (12 genes)**: CCL5, ACKR1, ACKR2, ACKR4, CCR1, CCR3, CCR4, CCR5, CXCR3, DPP4, GPR75, SDC1
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:29497024] (verified=True): "ACKR1 (DARC) was undetected, while ACKR2 (D6) and ACKR4 (CCRL1) were underexpressed in PC-3 cells."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:29497024, verified=True): Tier 1 adversarial triage signal (2017): Atypical chemokine receptor CCRL2 is overexpressed in prostate cancer cells. Quote: "ACKR1 (DARC) was undetected, while ACKR2 (D6) and ACKR4 (CCRL1) were underexpressed in PC-3 cells."
- **[MAJOR] clinical_safety_efficacy** (PMID:29497024, verified=True): Tier 1 adversarial triage signal (2017): Atypical chemokine receptor CCRL2 is overexpressed in prostate cancer cells. Quote: "This family of atypical receptors comprises five members: ACKR1/DARC, ACKR2/D6, ACKR3/CXCR7, ACKR4/CCRL1, and ACKR5/CCRL2."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 3 < 6', 'adversarial challenges audited 2 < 4']}`
