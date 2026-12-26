# NicheCompass Mechanistic Target Discovery Dossier: D-Lactic acid_metabolite_enzyme_sensor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `5b68e196b5432ff52dc900bd2cdf005941ca1f0c7278e24d473a2a33ff3f1a55`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `EMT` -> `HAGH, HAGHL / ` -> `Macrophage` -> `D-Lactic acid_metabolite_enzyme_sensor_GP`

## 1. Niche Level
### Stromal (`xenium_human_breast_cancer_stromal`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"
- [PMID:34790575] (verified=True): "In contrast, there was no significant association of Glo2 (gene HAGH) expression with breast cancer patient survival ( Figure 5C )."
- [PMID:36747547] (verified=True): "HAGHL, Hydroxy acyl glutathione Hydrolase-Like Protein, is an important paralog of HAGH."

## 2. Cell Types in Niche
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (HAGH, HAGHL) adjacent to Macrophage.)
- **Quote** [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing  with intrinsic D-Lactic acid_metabolite_enzyme_sensor_GP activation.)
- **Quote** [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"

#### 3. Gene Programme: D-Lactic acid_metabolite_enzyme_sensor_GP (`metabolite_enzyme_sensor_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| HAGH | `ENSG00000063854` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:34790575 |
| HAGHL | `ENSG00000103253` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917 |
| HCAR1 | `ENSG00000196917` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917 |
| SLC16A1 | `ENSG00000155380` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917 |

##### 4. Gene-Level Verified Verbatim Quotes
- **HAGH** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:34790575, verified=True] "In contrast, there was no significant association of Glo2 (gene HAGH) expression with breast cancer patient survival ( Figure 5C )."
- **HAGHL** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917, verified=True] "tractability SM [Med-Quality Pocket]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **HCAR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917, verified=True] "tractability SM [Med-Quality Pocket]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **SLC16A1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000063854+ENSG00000103253+ENSG00000196917, verified=True] "tractability SM [Med-Quality Pocket]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: HAGH, HAGHL, HCAR1, SLC16A1
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:34790575] (verified=True): "In contrast, there was no significant association of Glo2 (gene HAGH) expression with breast cancer patient survival ( Figure 5C )."
- [PMID:36747547] (verified=True): "HAGHL, Hydroxy acyl glutathione Hydrolase-Like Protein, is an important paralog of HAGH."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:34790575, verified=True): Tier 1 adversarial triage signal (2021): Studies of Glyoxalase 1-Linked Multidrug Resistance Reveal Glycolysis-Derived Reactive Metabolite, Methylglyoxal, Is a Common Contributor in Cancer Ch Quote: "In contrast, there was no significant association of Glo2 (gene HAGH) expression with breast cancer patient survival ( Figure 5C )."
- **[MAJOR] clinical_safety_efficacy** (PMID:36747547, verified=True): Tier 1 adversarial triage signal (2023): Identification and validation of a five-gene prognostic signature based on bioinformatics analyses in breast cancer. Quote: "HAGHL, Hydroxy acyl glutathione Hydrolase-Like Protein, is an important paralog of HAGH."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `0`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
