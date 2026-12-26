# NicheCompass Mechanistic Target Discovery Dossier: SPP1_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `62c93fff8e7c35961c990ed6cca5a5fc2dccd2d7e168cc145d8b3dadb4700210`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Macrophage` -> `SPP1 / CD44, ITGA4, ITGA5, ITGA8, ITGA9, ITGAV, ITGB1, ITGB3, ITGB5, ITGB6, ITGB8, S1PR1` -> `EMT` -> `SPP1_ligand_receptor_GP`

## 1. Niche Level
### EMT-Mɸ (`xenium_human_breast_cancer_emt_mɸ`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_01_hbc_spp1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.12 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.71"
- [PMID:39911068] (verified=True): "Expression of ITGA4, the gene encoding the alpha 4 subunit (CD49d) of VLA-4, was evaluated in a variety of cancer tissues from publicly available datasets."
- [PMID:43168887] (verified=True): "All treatment groups promoted M1 macrophage (CD49d+iNOS+) infiltration and suppressed M2 (CD49d+CD163+) infiltration compared to the control group."

## 2. Cell Types in Niche
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (SPP1) adjacent to EMT.)
- **Quote** [Fixture:nc_01_hbc_spp1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.12 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.71"
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD44, ITGA4, ITGA5, ITGA8, ITGA9, ITGAV, ITGB1, ITGB3, ITGB5, ITGB6, ITGB8, S1PR1 with intrinsic SPP1_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_01_hbc_spp1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.12 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.71"

#### 3. Gene Programme: SPP1_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| SPP1 | `ENSG00000118785` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:39911068 |
| CD44 | `ENSG00000026508` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:39911068 |
| ITGA4 | `ENSG00000115232` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGA5 | `ENSG00000161638` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGA8 | `ENSG00000077943` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGA9 | `ENSG00000144668` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGAV | `ENSG00000138448` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGB1 | `ENSG00000150093` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGB3 | `ENSG00000259207` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGB5 | `ENSG00000082781` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGB6 | `ENSG00000115221` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| ITGB8 | `ENSG00000105855` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |
| S1PR1 | `ENSG00000170989` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/SPP1 |

##### 4. Gene-Level Verified Verbatim Quotes
- **SPP1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:39911068, verified=True] "Expression of ITGA4, the gene encoding the alpha 4 subunit (CD49d) of VLA-4, was evaluated in a variety of cancer tissues from publicly available datasets."
- **CD44** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:39911068, verified=True] "Expression of ITGA4, the gene encoding the alpha 4 subunit (CD49d) of VLA-4, was evaluated in a variety of cancer tissues from publicly available datasets."
- **ITGA4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGA5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGA8** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGA9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGAV** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGB3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGB5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGB6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **ITGB8** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
- **S1PR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/SPP1, verified=True] "SPP1	ITGA9_ITGB1	ligand_to_receptor	True	False	6"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_01_hbc_spp1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.12 (empirical p=0.0004 at 30.0 um), progression Spearman rho=0.71"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (13 genes)**: SPP1, CD44, ITGA4, ITGA5, ITGA8, ITGA9, ITGAV, ITGB1, ITGB3, ITGB5, ITGB6, ITGB8, S1PR1
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:39911068] (verified=True): "Expression of ITGA4, the gene encoding the alpha 4 subunit (CD49d) of VLA-4, was evaluated in a variety of cancer tissues from publicly available datasets."
- [PMID:43168887] (verified=True): "All treatment groups promoted M1 macrophage (CD49d+iNOS+) infiltration and suppressed M2 (CD49d+CD163+) infiltration compared to the control group."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:39911068, verified=True): Tier 1 adversarial triage signal (2025): Evaluation of VLA-4 (Integrin α4β1) as a Shared Target for Radiopharmaceutical Therapy across Solid Tumors. Quote: "Expression of ITGA4, the gene encoding the alpha 4 subunit (CD49d) of VLA-4, was evaluated in a variety of cancer tissues from publicly available datasets."
- **[MAJOR] clinical_safety_efficacy** (PMID:43168887, verified=True): Tier 1 adversarial triage signal (2026): Multifunctional nano codelivery regulates ferroptosis and efferocytosis to mitigate radioresistance and immune escape in glioblastoma. Quote: "All treatment groups promoted M1 macrophage (CD49d+iNOS+) infiltration and suppressed M2 (CD49d+CD163+) infiltration compared to the control group."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT01265225, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT01265225: Prognostic Value of Stem Cell Related Markers Quote: "overallStatus=WITHDRAWN. whyStopped: no finance"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 3, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 3 < 4']}`
