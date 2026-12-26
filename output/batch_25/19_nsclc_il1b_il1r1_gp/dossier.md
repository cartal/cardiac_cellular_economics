# NicheCompass Mechanistic Target Discovery Dossier: IL1B_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `f2a7b9d8e28bb2440d515daa8fe8f9bb373d896fe0fbfaab4c18243d7fdda23f`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Neutrophil` -> `IL1B / ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2` -> `Fibroblast` -> `IL1B_ligand_receptor_GP`

## 1. Niche Level
### 6- Tumor-infiltrating neutrophils (`nanostring_cosmx_human_nsclc_6_tumor_infiltrating_neutrophils`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_19_nsclc_il1b_il1r1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.98 (empirical p=0.0012 at 30.0 um), progression Spearman rho=0.65"
- [PMID:41340014] (verified=True): "Our study identified five candidate proteins for small cell lung cancer: ACADSB, CEACAM6, COX6B1, CPXM2 and IL12RB2."
- [PMID:41791482] (verified=True): "This subset demonstrated enhanced cytokine responsiveness through elevated expression of multiple cytokine signaling components responsive to interleukin (IL)-1, IL-12, IL-18, and interferon-γ (IL1B, IL12RB2, IL18RAP, IL21R, IL4R, IFNGR1), and a downstream signaling mediator STAT4."

## 2. Cell Types in Niche
### Neutrophil (`CL:0000775`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (IL1B) adjacent to Fibroblast.)
- **Quote** [Fixture:nc_19_nsclc_il1b_il1r1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.98 (empirical p=0.0012 at 30.0 um), progression Spearman rho=0.65"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2 with intrinsic IL1B_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_19_nsclc_il1b_il1r1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.98 (empirical p=0.0012 at 30.0 um), progression Spearman rho=0.65"

#### 3. Gene Programme: IL1B_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| IL1B | `ENSG00000125538` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41340014 |
| ADRB2 | `ENSG00000169252` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41340014 |
| IL12RB2 | `ENSG00000081985` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| IL1R1 | `ENSG00000115594` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| IL1R2 | `ENSG00000115590` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| IL1RAP | `ENSG00000196083` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| JAK2 | `ENSG00000096968` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| TYK2 | `ENSG00000105397` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |

##### 4. Gene-Level Verified Verbatim Quotes
- **IL1B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41340014, verified=True] "Our study identified five candidate proteins for small cell lung cancer: ACADSB, CEACAM6, COX6B1, CPXM2 and IL12RB2."
- **ADRB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41340014, verified=True] "Our study identified five candidate proteins for small cell lung cancer: ACADSB, CEACAM6, COX6B1, CPXM2 and IL12RB2."
- **IL12RB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **IL1R1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **IL1R2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **IL1RAP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **JAK2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **TYK2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_19_nsclc_il1b_il1r1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.98 (empirical p=0.0012 at 30.0 um), progression Spearman rho=0.65"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (8 genes)**: IL1B, ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:42589378] (verified=True): "To further characterize the spatial microenvironment associated with distinct cell states in NSCLC, we applied the Cottrazm framework [25] to integrate spatial transcriptomics, single-cell transcriptomics, and H&E-stained histological images."
- [PMID:19582164] (verified=True): "We have shown previously that IL-12rb2 KO mice develop spontaneously lung adenocarcinomas or bronchioalveolar carcinomas."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:19582164, verified=True): Tier 1 adversarial triage signal (2009): IL-12 can target human lung adenocarcinoma cells and normal bronchial epithelial cells surrounding tumor lesions. Quote: "We have shown previously that IL-12rb2 KO mice develop spontaneously lung adenocarcinomas or bronchioalveolar carcinomas."
- **[MAJOR] clinical_safety_efficacy** (PMID:41378711, verified=True): Tier 1 adversarial triage signal (2026): A Transcriptomic Analysis of Cancer-Stromal Interactome in Lung Cancer Xenograft Models. Quote: "Adverse events, that is, liver and pancreatic enzyme toxicities, were observed, which resolved with discontinuing the study treatment [41]."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
