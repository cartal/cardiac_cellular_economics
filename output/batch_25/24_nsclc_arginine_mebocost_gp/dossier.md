# NicheCompass Mechanistic Target Discovery Dossier: L-Arginine_metabolite_enzyme_sensor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `a296b4aabc48a6f6d3c4f3ef4ac658b3f913d79f7db303d786ae11631553e0e7`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Macrophage` -> `ADPRH, ASL / ` -> `CD8+T` -> `L-Arginine_metabolite_enzyme_sensor_GP`

## 1. Niche Level
### 10- Lymphoid rich stroma (`nanostring_cosmx_human_nsclc_10_lymphoid_rich_stroma`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_24_nsclc_arginine_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.91 (empirical p=0.0016 at 30.0 um), progression Spearman rho=0.62"
- [PMID:33854592] (verified=True): "Background: ADPRH is a modulator of CD8+ T cell functions, and dysregulation of ADPRH has been identified to involve in carcinogenesis of cancers."
- [PMID:40801020] (verified=True): "ARH2, a member of the ARH family, includes ADPRH1 (ARH1), ADPRHL1 (ARH2), and ADPRHL2 (ARH3)."

## 2. Cell Types in Niche
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (ADPRH, ASL) adjacent to CD8+T.)
- **Quote** [Fixture:nc_24_nsclc_arginine_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.91 (empirical p=0.0016 at 30.0 um), progression Spearman rho=0.62"
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing  with intrinsic L-Arginine_metabolite_enzyme_sensor_GP activation.)
- **Quote** [Fixture:nc_24_nsclc_arginine_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.91 (empirical p=0.0016 at 30.0 um), progression Spearman rho=0.62"

#### 3. Gene Programme: L-Arginine_metabolite_enzyme_sensor_GP (`metabolite_enzyme_sensor_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| ADPRH | `ENSG00000144843` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:33854592 |
| ASL | `ENSG00000126522` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |
| AVPR2 | `ENSG00000126895` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000126895 |
| GPRC6A | `ENSG00000173612` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |
| SLC38A4 | `ENSG00000139209` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |
| SLC7A1 | `ENSG00000139514` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |
| SLC7A2 | `ENSG00000003989` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |
| SLC7A3 | `ENSG00000165349` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612 |

##### 4. Gene-Level Verified Verbatim Quotes
- **ADPRH** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:33854592, verified=True] "Background: ADPRH is a modulator of CD8+ T cell functions, and dysregulation of ADPRH has been identified to involve in carcinogenesis of cancers."
- **ASL** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
- **AVPR2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000126895, verified=True] "tractability SM [Approved Drug, Structure with Ligand, High-Quality Ligand, Druggable Family]; AB [UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Small Molecule Binder]; OC [Approved Drug]; clinical candidates n=13"
- **GPRC6A** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
- **SLC38A4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
- **SLC7A1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
- **SLC7A2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
- **SLC7A3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000144843+ENSG00000126522+ENSG00000173612, verified=True] "tractability SM [Structure with Ligand]; PR [Half-life Data]"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_24_nsclc_arginine_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.91 (empirical p=0.0016 at 30.0 um), progression Spearman rho=0.62"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (8 genes)**: ADPRH, ASL, AVPR2, GPRC6A, SLC38A4, SLC7A1, SLC7A2, SLC7A3
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:42346508] (verified=True): "In this study, we integrated spatial transcriptomic and single-cell RNA sequencing datasets spanning mouse embryonic lung development from E10.5 to E18.5 and developed a bin-based spatial deconvolution strategy enabling single-cell-resolved spatial annotation."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:40459707, verified=True): Tier 1 adversarial triage signal (2025): Augmentation of [&lt;sup&gt;18&lt;/sup&gt;F]-C-SNAT4 PET imaging of apoptosis after radiotherapy using a cold mixing strategy. Quote: "No toxicity or adverse effects were observed in rat models over 15 days."
- **[MAJOR] clinical_safety_efficacy** (PMID:36473401, verified=True): Tier 1 adversarial triage signal (2023): Natural flavonoids exhibit potent anticancer activity by targeting microRNAs in cancer: A signature step hinting towards clinical perfection. Quote: "Novel therapeutic strategies using miRNA may not only provide an alternative route of treatment but may also reduce toxicity and adverse effects."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `0`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 2, 'depth_deficits': ['primary literature sources 3 < 6', 'adversarial challenges audited 2 < 4']}`
