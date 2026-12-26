# NicheCompass Mechanistic Target Discovery Dossier: DLL4_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `5b6f77b5e888c48f459e42b1d0c7365499738b7be732fb8b954eb6cf7ce3acc6`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Endothelial` -> `DLL4 / NOTCH1, NOTCH2, NOTCH3, NOTCH4` -> `Fibroblast` -> `DLL4_ligand_receptor_GP`

## 1. Niche Level
### FB-Endo (`xenium_human_breast_cancer_fb_endo`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_12_hbc_dll4_notch3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.95 (empirical p=0.0014 at 30.0 um), progression Spearman rho=0.63"
- [PMID:35382168] (verified=True): "Based on our data, activated forms of Notch1, Notch2, Notch3, and Notch4 (N1ICD, N2ICD, N3ICD, and N4ICD) in stomach-cancer cells were all upregulated, especially N1ICD and N2ICD, after the co-culture of cancer cells and macrophages."
- [PMID:36139447] (verified=True): "In addition, Notch2 was found could inhibit tumor growth, and continuous activation of N2ICD increases apoptosis in human breast cancer cells [36]."

## 2. Cell Types in Niche
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (DLL4) adjacent to Fibroblast.)
- **Quote** [Fixture:nc_12_hbc_dll4_notch3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.95 (empirical p=0.0014 at 30.0 um), progression Spearman rho=0.63"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing NOTCH1, NOTCH2, NOTCH3, NOTCH4 with intrinsic DLL4_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_12_hbc_dll4_notch3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.95 (empirical p=0.0014 at 30.0 um), progression Spearman rho=0.63"

#### 3. Gene Programme: DLL4_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| DLL4 | `ENSG00000128917` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:35382168 |
| NOTCH1 | `ENSG00000148400` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:35382168 |
| NOTCH2 | `ENSG00000134250` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/DLL4 |
| NOTCH3 | `ENSG00000074181` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/DLL4 |
| NOTCH4 | `ENSG00000204301` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/DLL4 |

##### 4. Gene-Level Verified Verbatim Quotes
- **DLL4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:35382168, verified=True] "Based on our data, activated forms of Notch1, Notch2, Notch3, and Notch4 (N1ICD, N2ICD, N3ICD, and N4ICD) in stomach-cancer cells were all upregulated, especially N1ICD and N2ICD, after the co-culture of cancer cells and macrophages."
- **NOTCH1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:35382168, verified=True] "Based on our data, activated forms of Notch1, Notch2, Notch3, and Notch4 (N1ICD, N2ICD, N3ICD, and N4ICD) in stomach-cancer cells were all upregulated, especially N1ICD and N2ICD, after the co-culture of cancer cells and macrophages."
- **NOTCH2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/DLL4, verified=True] "DLL4	NOTCH4	ligand_to_receptor	True	False	21"
- **NOTCH3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/DLL4, verified=True] "DLL4	NOTCH4	ligand_to_receptor	True	False	21"
- **NOTCH4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/DLL4, verified=True] "DLL4	NOTCH4	ligand_to_receptor	True	False	21"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (DLL4) adjacent to Fibroblast.)
- **Quote** [Fixture:nc_12_hbc_dll4_notch3_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.95 (empirical p=0.0014 at 30.0 um), progression Spearman rho=0.63"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (5 genes)**: DLL4, NOTCH1, NOTCH2, NOTCH3, NOTCH4
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:35382168] (verified=True): "Based on our data, activated forms of Notch1, Notch2, Notch3, and Notch4 (N1ICD, N2ICD, N3ICD, and N4ICD) in stomach-cancer cells were all upregulated, especially N1ICD and N2ICD, after the co-culture of cancer cells and macrophages."
- [PMID:36139447] (verified=True): "In addition, Notch2 was found could inhibit tumor growth, and continuous activation of N2ICD increases apoptosis in human breast cancer cells [36]."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:37149651, verified=True): Tier 1 adversarial triage signal (2023): Silencing Notch4 promotes tumorigenesis and inhibits metastasis of triple-negative breast cancer via Nanog and Cdc42. Quote: "These studies showed that pan-Notch inhibitors failed to prove clinical benefits and led to adverse events in clinical trials with breast cancer."
- **[MAJOR] clinical_safety_efficacy** (PMID:35382168, verified=True): Tier 1 adversarial triage signal (2022): Elevated DLL3 in stomach cancer by tumor-associated macrophages enhances cancer-cell proliferation and cytokine secretion of macrophages. Quote: "Based on our data, activated forms of Notch1, Notch2, Notch3, and Notch4 (N1ICD, N2ICD, N3ICD, and N4ICD) in stomach-cancer cells were all upregulated, especially N1ICD and N2ICD, after the co-culture of cancer cells and macrophages."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
