# NicheCompass Mechanistic Target Discovery Dossier: TGFB1_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `b49d993e131ffeb8921336eade7cabf4b55c7da4fb37327df9d1748272208ea5`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Macrophage` -> `TGFB1 / ACVR1, ACVR1B, ACVR1C, ACVRL1, APP, DCN, EGFR, ITGA8, ITGAV, ITGB1, ITGB3, ITGB6, ITGB8, MMP2, MMP9, MTOR, NOS2, PDGFRA, SDC2, TGFBR1, TGFBR2, TGFBR3, VASN` -> `Fibroblast` -> `TGFB1_ligand_receptor_GP`

## 1. Niche Level
### FB-EMT (`xenium_human_breast_cancer_fb_emt`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_04_hbc_tgfb1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.18 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.74"
- [PMID:42123714] (verified=True): "Canonical TGFβ1-3 or activin A signaling results from their binding to type 2 TGFβ receptors (Tgfbr2), thereby phosphorylating and activating type 1 TGFβ receptors (Tgfbr1 (ALK5), Acvr1b (ALK4), Acvr1 (ALK1) or Acvr1a (ALK2)) (reviewed in [111])."
- [PMID:41249602] (verified=True): "E Violin plots showing expression of TGFB signaling components (TGFB1, TGFB3, TGFBR1, TGFBR2, and ACVR1) across cell populations, with endothelial and dendritic cells exhibiting distinct expression profiles"

## 2. Cell Types in Niche
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (TGFB1) adjacent to Fibroblast.)
- **Quote** [Fixture:nc_04_hbc_tgfb1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.18 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.74"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ACVR1, ACVR1B, ACVR1C, ACVRL1, APP, DCN, EGFR, ITGA8, ITGAV, ITGB1, ITGB3, ITGB6, ITGB8, MMP2, MMP9, MTOR, NOS2, PDGFRA, SDC2, TGFBR1, TGFBR2, TGFBR3, VASN with intrinsic TGFB1_ligand_receptor_GP activation.)
- **Quote** [Fixture:nc_04_hbc_tgfb1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.18 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.74"

#### 3. Gene Programme: TGFB1_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| TGFB1 | `ENSG00000105329` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42123714 |
| ACVR1 | `ENSG00000115170` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42123714 |
| ACVR1B | `ENSG00000135503` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000105329+ENSG00000115170+ENSG00000135503 |
| ACVR1C | `ENSG00000123612` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000105329+ENSG00000115170+ENSG00000135503 |
| ACVRL1 | `ENSG00000139567` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| APP | `ENSG00000142192` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| DCN | `ENSG00000011465` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| EGFR | `ENSG00000146648` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGA8 | `ENSG00000077943` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGAV | `ENSG00000138448` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGB1 | `ENSG00000150093` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGB3 | `ENSG00000259207` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGB6 | `ENSG00000115221` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| ITGB8 | `ENSG00000105855` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| MMP2 | `ENSG00000087245` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| MMP9 | `ENSG00000100985` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| MTOR | `ENSG00000198793` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| NOS2 | `ENSG00000007171` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| PDGFRA | `ENSG00000134853` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| SDC2 | `ENSG00000169439` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| TGFBR1 | `ENSG00000106799` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| TGFBR2 | `ENSG00000163513` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| TGFBR3 | `ENSG00000069702` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |
| VASN | `ENSG00000168140` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/TGFB1 |

##### 4. Gene-Level Verified Verbatim Quotes
- **TGFB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42123714, verified=True] "Canonical TGFβ1-3 or activin A signaling results from their binding to type 2 TGFβ receptors (Tgfbr2), thereby phosphorylating and activating type 1 TGFβ receptors (Tgfbr1 (ALK5), Acvr1b (ALK4), Acvr1 (ALK1) or Acvr1a (ALK2)) (reviewed in [111])."
- **ACVR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42123714, verified=True] "Canonical TGFβ1-3 or activin A signaling results from their binding to type 2 TGFβ receptors (Tgfbr2), thereby phosphorylating and activating type 1 TGFβ receptors (Tgfbr1 (ALK5), Acvr1b (ALK4), Acvr1 (ALK1) or Acvr1a (ALK2)) (reviewed in [111])."
- **ACVR1B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000105329+ENSG00000115170+ENSG00000135503, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Approved Drug]"
- **ACVR1C** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000105329+ENSG00000115170+ENSG00000135503, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Approved Drug]"
- **ACVRL1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **APP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **DCN** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **EGFR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGA8** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGAV** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGB3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGB6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **ITGB8** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **MMP2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **MMP9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **MTOR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **NOS2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **PDGFRA** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **SDC2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **TGFBR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **TGFBR2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **TGFBR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
- **VASN** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/TGFB1, verified=True] "TGFB1	NOS2	ligand_to_receptor	False	True	2"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_04_hbc_tgfb1_combined_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.18 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.74"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (24 genes)**: TGFB1, ACVR1, ACVR1B, ACVR1C, ACVRL1, APP, DCN, EGFR, ITGA8, ITGAV, ITGB1, ITGB3, ITGB6, ITGB8, MMP2, MMP9, MTOR, NOS2, PDGFRA, SDC2, TGFBR1, TGFBR2, TGFBR3, VASN
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:42123714] (verified=True): "Canonical TGFβ1-3 or activin A signaling results from their binding to type 2 TGFβ receptors (Tgfbr2), thereby phosphorylating and activating type 1 TGFβ receptors (Tgfbr1 (ALK5), Acvr1b (ALK4), Acvr1 (ALK1) or Acvr1a (ALK2)) (reviewed in [111])."
- [PMID:41249602] (verified=True): "E Violin plots showing expression of TGFB signaling components (TGFB1, TGFB3, TGFBR1, TGFBR2, and ACVR1) across cell populations, with endothelial and dendritic cells exhibiting distinct expression profiles"

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:42123714, verified=True): Tier 1 adversarial triage signal (2026): Epidermal PPARγ Signaling as a Suppressor of Toll-like Receptor-Mediated Inflammation and Fibrosis: Relevance to Cutaneous Squamous Cell Carcinoma. Quote: "Canonical TGFβ1-3 or activin A signaling results from their binding to type 2 TGFβ receptors (Tgfbr2), thereby phosphorylating and activating type 1 TGFβ receptors (Tgfbr1 (ALK5), Acvr1b (ALK4), Acvr1 (ALK1) or Acvr1a (ALK2)) (reviewed in [111])."
- **[MAJOR] clinical_safety_efficacy** (PMID:41249602, verified=True): Tier 1 adversarial triage signal (2025): Integrated bulk and single-cell transcriptomic profiling reveals NECTIN-TIGIT interaction underlies T cell exhaustion in papillary thyroid carcinoma. Quote: "E Violin plots showing expression of TGFB signaling components (TGFB1, TGFB3, TGFBR1, TGFBR2, and ACVR1) across cell populations, with endothelial and dendritic cells exhibiting distinct expression profiles"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
