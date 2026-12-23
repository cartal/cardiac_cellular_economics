# NicheCompass Mechanistic Target Discovery Dossier: CXCL13_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `98be8e20db40afef2af357c4946abf1205c566ce83fc5cec26b7eeddb3320fe1`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `CD4+T` -> `CXCL13 / ACKR1, ACKR4, CCR10, CXCR3, CXCR5` -> `B_cells` -> `CXCL13_ligand_receptor_GP`

## 1. Niche Level
### Epi-Bcells (`xenium_human_breast_cancer_epi_bcells`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_11_hbc_cxcl13_cxcr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.14 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.70"
- [PMID:42695096] (verified=True): "In this specific model, high CXCL13 expression correlates with favorable prognosis."
- [PMID:42794931] (verified=True): "Additionally, CXCL13 expression, a chemokine critical for B-cell recruitment and tertiary lymphoid structure formation, was significantly elevated in BM+ tumors (47.4% vs. 22.7%, p = 0.001, r = 0.26)."

## 2. Cell Types in Niche
### CD4+T (`CL:0000624`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CXCL13) adjacent to B_cells.)
- **Quote** [PMID:23778140] (verified=True): "A comparison of extensively versus minimally infiltrated tumors showed that CXCL13-producing CD4⁺ Tfh cells distinguish extensive immune infiltrates, principally located in tertiary lymphoid structure germinal centers."
### B_cells (`CL:0000236`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ACKR1, ACKR4, CCR10, CXCR3, CXCR5 with intrinsic CXCL13_ligand_receptor_GP activation.)
- **Quote** [PMID:23778140] (verified=True): "A comparison of extensively versus minimally infiltrated tumors showed that CXCL13-producing CD4⁺ Tfh cells distinguish extensive immune infiltrates, principally located in tertiary lymphoid structure germinal centers."

#### 3. Gene Programme: CXCL13_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CXCL13 | `ENSG00000156234` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42959908 |
| ACKR1 | `ENSG00000213088` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:35754051 |
| ACKR4 | `ENSG00000129048` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:19383822 |
| CCR10 | `ENSG00000184451` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41420480 |
| CXCR3 | `ENSG00000186810` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:25879435 |
| CXCR5 | `ENSG00000160683` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42959908 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CXCL13** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42959908, verified=True] "Our findings establish tumor-intrinsic CXCR5 as a pivotal determinant of chemo-immunotherapy efficacy in TNBC, mechanistically linked to enhanced CD8+T cell infiltration and apoptotic signaling."
- **ACKR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:35754051, verified=True] "ACKR1 can regulate chemokine bioavailability and leukocyte recruitment when expressed on endothelial cells."
- **ACKR4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:19383822, verified=True] "Lack or low expression of CCX-CKR correlated with a poor survival rate in the breast cancer patients."
- **CCR10** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41420480, verified=True] "Its natural ligands are CCL27 and CCL28, which are highly expressed in cutaneous and mucosal tissues."
- **CXCR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:25879435, verified=True] "CXCL13 has also been shown to interact along with the inflammatory chemokines CXCL9, CXCL10 and CXCL11, with the receptor CXCR3, albeit at lower affinity than with CXCR5."
- **CXCR5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42959908, verified=True] "Our findings establish tumor-intrinsic CXCR5 as a pivotal determinant of chemo-immunotherapy efficacy in TNBC, mechanistically linked to enhanced CD8+T cell infiltration and apoptotic signaling."
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_11_hbc_cxcl13_cxcr5_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.14 (empirical p=0.0005 at 30.0 um), progression Spearman rho=0.70"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (6 genes)**: CXCL13, ACKR1, ACKR4, CCR10, CXCR3, CXCR5
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Human Protein Atlas core data only (CPTAC/PDC and PaxDb are refused by the network policy: reported as a GAP, not a negative result). CXCR5 RNA is B cell specific in HPA (blood immune cells and single-cell types) and IHC reliability is Enhanced, but HPA tissue protein is Not detected, so no breast protein confirmation. CXCL13 is annotated as a secreted chemokine, lymphoid-tissue enriched at protein level (IHC reliability Uncertain) and absent from HPA blood immune cells; because CXCL13 is a secreted paracrine ligand, absence of protein in the CD4+ T sender is not a veto and no score was reduced for it (asymmetric boost applied to the ligand side only). The other four mask receptors are not B cell receptors in HPA: ACKR1 is vascular endothelial (a non-signalling decoy), CXCR3 is T, NK and pDC, CCR10 is plasma cell and Treg RNA with protein Not detected, and ACKR4 has low cell-type specificity and no protein detection. HPA TCGA, GTEx and other excluded subsections were not used.
- [PMID:37158690] (verified=True): "the prominent ICOSLG‐ICOS and CXCL13‐CXCR5 interaction helps the TIME build a favorable environment for B cells to differentiate into plasma cells"
- [PMID:36609566] (verified=True): "CXCL13 is a common marker of PD-1highCD8+ and PD-1highCD4+ T cells and we find that sites of B cell and CXCL13high T cell accumulation, but not mature TLS, are more frequent in exhausted immune environments."
- [PMID:34411002] (verified=True): "The present study found that CD4+ Tfh TIL, CD8+ TIL, and TIL-B, colocalizing in TLS, all express the CXCL13 receptor CXCR5."
- [PMID:40971094] (verified=True): "In addition, CD8Teff cells are linked to the expression of CXCL13, a key cytokine that helps regulate immune responses and further amplifies CD8Teff cell activity."
- [PMID:40199901] (verified=True): "Meanwhile, the ACKR1 receptor on the surface of venular ECs differs from typical chemokine receptors; upon binding with chemokine ligands, ACKR1 does not activate intracellular signaling but rather internalizes and transports these ligands, thus facilitating intercellular signaling between ECs and perivascular cells"
- [PMID:18781150] (verified=True): "Importantly, we did not observe significant numbers of tumour-infiltrating leukocytes expressing CXCL13 or CXCR5."
- [PMID:42959908] (verified=True): "Immunofluorescence confirmed that CXCL13+CD8+ T cells co-localized with CXCR5-expressing tumor cells within TLS-rich areas"
- [HPA:ENSG00000160683] (verified=True): "RNA blood cell specific nTPM: {"memory B-cell": "67.9", "naive B-cell": "92.5"}"
- [HPA:ENSG00000156234] (verified=True): "Secretome location: Secreted to blood. Secretome function: Chemokine."
- [HPA:ENSG00000213088] (verified=True): "RNA single cell type specific nCPM: {"Vascular endothelial cells": "926.7"}"

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_failure_or_safety** (PMID:38845046, verified=True): The only agent ever dosed in humans against this axis, the anti-CXCR5 antibody PF-06835375, is not receiver-selective: it depletes CXCR5-positive B cells and CXCR5-positive follicular helper T cells together. In this programme the specified sender (CD4+ T, that is the Tfh compartment) and the specified receiver (B cells) both carry CXCR5, so no CXCR5-directed pharmacology can test a CD4+T to B_cell direction, and any translation of the programme into a CXCR5 intervention would remove the putative sender along with the receiver. Phase A treated the terminated PF-06835375 trial only as proof that the target has been dosed, without noting this sender-receiver collinearity. Quote: "PF-06835375 is in development for the treatment of autoimmune diseases through depletion of CXCR5-positive B and Tfh cells and antagonism of C-X-C motif chemokine ligand 13-dependent signaling"
- **[MAJOR] clinical_failure_or_safety** (PMID:38845046, verified=True): In the same first-in-human study, 91 to 99.6 per cent depletion of circulating CXCR5-positive B cells left humoral responses to both a recall (Td) and a neoantigen (MenB) vaccine intact. Functional B cell output in humans therefore survives near-complete loss of the CXCR5-positive B compartment, which weakens any inference that CXCL13-CXCR5 receipt is the load-bearing step for B cell function in a niche. Phase A nowhere tests whether the proposed receipt event is necessary for anything the B cell does. Quote: "intact humoral immune responses to vaccinations, despite potent B and cTfh cell depletion"
- **[MAJOR] cellular_attribution** (PMID:41857057, verified=True): A 2026 Nature Communications study, which includes the 4T1 mammary model, finds that the CXCR5-positive cells recruited by tumour CXCL13 are monocytes, not B cells, and that CXCR5 expression on those monocytes is induced by tumour-derived VEGF. Both ends of the programme are reassigned: the sender is the tumour cell, the receiver is a myeloid cell. Phase A's cell-type attribution rests almost entirely on single-cell co-expression (deep_lit_007, deep_orth_001), which cannot exclude a myeloid receiver because the 10x Xenium targeted breast panel and CellChat-style inference both score CXCR5 wherever it is transcribed. Quote: "Local radiation enhances CXCL13 expression from tumor cells, a specific ligand of CXCR5, which leads to the recruitment of CXCR5 + monocytes."
- **[MAJOR] spatial_or_functional_contradiction** (PMID:41857057, verified=True): The same study reports the therapeutic sign opposite to the programme's implied one: tumour cells were the main source of CXCL13, and neutralising CXCL13 improved tumour control, alone or with anti-PD-L1. If removing the ligand improves outcome, the axis as instantiated in tumour tissue is net immunosuppressive, which conflicts with the Phase A framing of CXCL13 as a favourable B cell organising signal (deep_lit_003, deep_lit_005, deep_orth_001). Quote: "neutralizing CXCL13 inhibited CXCR5 + monocyte infiltration, which enhanced tumor control alone or with anti-PD-L1 during IR"
- **[MAJOR] spatial_or_functional_contradiction** (PMID:24337540, verified=True): In human infiltrating duct carcinoma, CXCL13 and CXCR5 are co-expressed by the breast cancer cells themselves, the co-expression correlates with lymph node metastasis, and CXCL13 stimulation drives epithelial to mesenchymal transition in breast cancer lines. This is a tumour-cell autocrine route with an adverse sign, in the same indication, and it competes directly with the paracrine CD4+T to B_cell reading for the Xenium CXCL13 and CXCR5 signal in epithelial-rich regions, which matters because the niche is named Epi-Bcells. Quote: "co-expression of CXCL13 and CXCR5 showed a significant correlation with LNM"
- **[MAJOR] competing_ligands** (PMID:43105325, verified=True): Four of the five receptors in this programme have other, better-evidenced ligands, and at least one of the OmniPath edges this programme rests on is treated as disputed in the current literature. A 2026 review of chemokine organisation in tumour-associated tertiary lymphoid structures states that the CXCL13-ACKR1 assignment still requires independent binding and transport evidence, and places follicular positioning under CXCL13-CXCR5 together with CCL19/CCL21-CCR7. Phase A's deep_causal_013 nonetheless enters all five OmniPath edges as support. Quote: "CXCL13–ACKR1 requires independent binding and transport evidence"
- **[MAJOR] cellular_attribution** (PMID:30872264, verified=True): The best-characterised CXCL13-producing tumour-infiltrating population in human cancer is a TGF-beta dependent CD103+CD8+ T cell subset, whose abundance correlates with B cell recruitment, tertiary lymphoid structures and neoantigen load across six cohorts. This creates both an alternative sender and an uncontrolled upstream variable: TGF-beta receptor signalling drives CXCL13 production, so CXCL13 and B cell content can be collinear consequences of TGF-beta tone rather than a CD4+T to B_cell edge. Phase A marks the CD8 attribution as counter-evidence in two places but never treats TGF-beta as the confounder. Quote: "CXCL13 + CD103 + CD8 + TILs correlated with B-cell recruitment, TLSs, and neoantigen burden in six cohorts of human tumors."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `1`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 5, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 7, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 5 < 6']}`
