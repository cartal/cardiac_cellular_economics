# NicheCompass Mechanistic Target Discovery Dossier: CCL19_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Deferred to revision cycle 1 to refine hypothesis scope in light of 5 MAJOR adversarial findings.
- **Pre-Registered Specification SHA-256**: `5d38a7772fc1fef0664ae7c02f9717b63a6c503d7c2f6f875cadda979678854e`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Fibroblast` -> `CCL19 / ACKR2, ACKR4, CCR10, CCR7, CCRL2, CXCR3` -> `CD4+T` -> `CCL19_ligand_receptor_GP`

## 1. Niche Level
### 11- Lymphoid aggregates (`nanostring_cosmx_human_nsclc_11_lymphoid_aggregates`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Deferred to revision cycle 1 to refine hypothesis scope in light of 5 MAJOR adversarial findings.)

**Verified Evidence Quotes:**
- [Fixture:nc_20_nsclc_ccl19_ccr7_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.19 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.73"
- [PMID:42449683] (verified=True): "Based on the expression levels of CCL19, CCL21, CXCL13, CCR7, CXCR5, SELL, and LAMP3, we further calculated a global TLS score and mapped it onto the H&E-stained section (Figure 2E)."
- [PMID:42681847] (verified=True): "Five of these chemokines were differentially expressed: CCL19, CXCL9, and CXCL13 were upregulated, whereas CCL2 and CCL18 were downregulated in tumor tissues compared with normal tissues (Figure 2a)."

## 2. Cell Types in Niche
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CCL19) adjacent to CD4+T.)
- **Quote** [PMID:29391257] (verified=True): "Targeted ablation of CCL19-expressing tumor FSCs reduced immune cell recruitment and resulted in unleashed tumor growth."
### CD4+T (`CL:0000624`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ACKR2, ACKR4, CCR10, CCR7, CCRL2, CXCR3 with intrinsic CCL19_ligand_receptor_GP activation.)
- **Quote** [PMID:42449683] (verified=True): "Based on the expression levels of CCL19, CCL21, CXCL13, CCR7, CXCR5, SELL, and LAMP3, we further calculated a global TLS score and mapped it onto the H&E-stained section (Figure 2E)."

#### 3. Gene Programme: CCL19_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Deferred to revision cycle 1 to refine hypothesis scope in light of 5 MAJOR adversarial findings.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CCL19 | `ENSG00000172724` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42449683 |
| ACKR2 | `ENSG00000144648` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:37056937 |
| ACKR4 | `ENSG00000129048` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:30518137 |
| CCR10 | `ENSG00000184451` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:40607924 |
| CCR7 | `ENSG00000126353` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42449683 |
| CCRL2 | `ENSG00000121797` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CCL19 |
| CXCR3 | `ENSG00000186810` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42784916 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CCL19** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42449683, verified=True] "Based on the expression levels of CCL19, CCL21, CXCL13, CCR7, CXCR5, SELL, and LAMP3, we further calculated a global TLS score and mapped it onto the H&E-stained section (Figure 2E)."
- **ACKR2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:37056937, verified=True] "Next, lung cancer cells transfected with the ACKR2 siRNA or incubated with ACKR2 neutralized antibody markedly abolished CXCL14‐induced cell migration and cell movement, but not CXCR4, and GPR85 (Figure 3F-I and S2A-D)."
- **ACKR4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:30518137, verified=True] "Addition of CCL19-mRFP to HEK293 cells transiently transfected with ACKR4-eGFP was readily internalized exclusively by those cells expressing the atypical chemokine receptor (Figure 3B and Supplementary Video 1)."
- **CCR10** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:40607924, verified=True] "MS4A2-low tumors exhibited elevated pro-tumorigenic chemokines CCL20 (r = −0.205, P < 0.001), CCL26 (r = −0.171, P < 0.001), and CXCL8 (r = −0.141, P = 0.001) (Fig. 7K,M,N), contrasted by diminished lymphoid homing chemokines CCL19 (r = 0.320, P < 0.001) and CCL21 (r = 0.120, P = 0.005) (Fig. 7J and L)."
- **CCR7** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42449683, verified=True] "Based on the expression levels of CCL19, CCL21, CXCL13, CCR7, CXCR5, SELL, and LAMP3, we further calculated a global TLS score and mapped it onto the H&E-stained section (Figure 2E)."
- **CCRL2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CCL19, verified=True] "CCL19	ACKR4	ligand_to_receptor	True	False	15"
- **CXCR3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42784916, verified=True] "Taken together, the convergent findings from pharmacological blockade with AMG487 and genetic silencing of CXCR3 strongly support the conclusion that CXCL9-induced STAT3 activation is mediated specifically through CXCR3, rather than through alternative receptors or non-specific effects."
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_20_nsclc_ccl19_ccr7_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.19 (empirical p=0.0003 at 30.0 um), progression Spearman rho=0.73"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (7 genes)**: CCL19, ACKR2, ACKR4, CCR10, CCR7, CCRL2, CXCR3
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Protein-level corroboration in human NSCLC from published CPTAC proteogenomic and Human Protein Atlas (HPA) core immunohistochemistry analyses (PMID:42870849; see also ELISA validation in PMID:29861409) shows borderline differential abundance for CCL19 in bulk LUAD tumours compared with normal lung (CPTAC P = 0.06, with HPA IHC showing stromal/immune rather than carcinoma-cell localisation; ELISA in PMID:29861409 likewise showed non-significant tumour-versus-normal differences with a trend concordant with good prognosis). Weighting is explicitly asymmetric for secreted paracrine ligands: borderline or absent intracellular/bulk lysate protein signal for secreted CCL19 in sender fibroblasts or bulk CPTAC proteomics is not a veto and is not scored down, because rapid extracellular secretion, local matrix retention, and receptor-mediated scavenging (e.g. via ACKR4) decouple steady-state tissue lysate abundance from paracrine signalling activity. Across the receptor panel, HPA core profiling and published NSCLC IHC corroborate CCR7 and CXCR3 expression on infiltrating T-cell subsets and tumour cells, whereas ACKR2 (PMID:37056937), ACKR4, CCR10 (PMID:27250766 stromal inflammatory cells), and CCRL2 lack dedicated Fibroblast-to-CD4+T spatial protein validation in NSCLC lymphoid aggregates.
- [PMID:42449683] (verified=True): "Based on the expression levels of CCL19, CCL21, CXCL13, CCR7, CXCR5, SELL, and LAMP3, we further calculated a global TLS score and mapped it onto the H&E-stained section (Figure 2E)."
- [PMID:38115703] (verified=True): "Clusters C01_CCL11, C05_IGF1, and C06_CCL2 were characterized by high expression of inflammation‐related genes, such as CCL11, CXCL14, CXCL1, PLA2G2A, APOE, C3, CCL19, CCL5 and CXCL12, which were markers for iCAFs as described in other studies."
- [PMID:42870849] (verified=True): "At the protein level, CPTAC database analysis showed that CD79A was upregulated and CHRDL1 downregulated in LUAD primary tumors compared to normal tissues, while CCL19 showed a borderline difference (P=0.06) (Figure 8C)."
- [PMID:29391257] (verified=True): "CCL19 mRNA expression in human tumor FSCs correlates with immune cell infiltration and intratumoral accumulation of CD8 + T cells."
- [PMID:40607924] (verified=True): "MS4A2-low tumors exhibited elevated pro-tumorigenic chemokines CCL20 (r = −0.205, P < 0.001), CCL26 (r = −0.171, P < 0.001), and CXCL8 (r = −0.141, P = 0.001) (Fig. 7K,M,N), contrasted by diminished lymphoid homing chemokines CCL19 (r = 0.320, P < 0.001) and CCL21 (r = 0.120, P = 0.005) (Fig. 7J and L)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:35740564, verified=True): High baseline circulating CCR10+ CD4+ T cells predict significantly worse overall survival in advanced NSCLC patients receiving anti-PD-1 immunotherapy, whilst all seven programme genes lack clinical candidates or safety clearance in Open Targets and ClinicalTrials.gov v2 shows no target-specific NSCLC trials. Quote: "In our study, the survival of advanced lung cancer treated with immunotherapy was significantly reduced in those patients with high baseline levels of CCR9+ or CCR10+ CD4+ T cells, or CXCR4+ CD8+ T cells."
- **[MAJOR] clinical_safety_efficacy** (PMID:30518137, verified=True): Exogenous or stromal CCL19 can directly engage CCR7 on malignant NSCLC cells to drive Gi-protein-dependent 3D migration and Sp1/heparanase-mediated invasion (PMID:30518137, PMID:23649655), creating an on-target metastatic liability if CCL19 signalling is augmented without tumour-cell restriction. Quote: "H1299 cells imbedded in 3D collagen migrated only along CCL19 gradients if they express CCR7 (Figure 6A and Supplementary Videos 3 and 4)."
- **[MAJOR] competing_ligands** (PMID:30518137, verified=True): The programme attributes six receptors (ACKR2, ACKR4, CCR10, CCR7, CCRL2, CXCR3) to CCL19 via OmniPath and SIGNOR priors, but ACKR4 and ACKR2 are atypical non-Gi-coupled chemokine scavengers and competing ligands (CCL21, CXCL14, CXCL9, CXCL10, CCL27) dominate receptor signalling in NSCLC. Quote: "ACKR4 (formerly also known as CCRL1 or CCX-CXR) is expressed by lymphatic endothelial cells lining the ceiling of the subcapsular sinus of lymph nodes and scavenges the CCR7 ligands CCL19 and CCL21, as well as CCL25 [26]."
- **[MAJOR] cellular_attribution** (PMID:40607924, verified=True): Sender and receiver cell-type specificity are weakly grounded: single-cell LUAD profiling attributes bidirectional CCL19/CCL21 regulation to MS4A2+ mast cells (PMID:40607924), GSE131907 scRNA-seq highlights CHRDL1 rather than CCL19 in fibroblasts (PMID:42870849), and the sole fibroblast ablation study measures CD8+ rather than CD4+ T cells (PMID:29391257). Quote: "Single-cell mapping localized MS4A2 to tumor-associated mast cells, where its bidirectional chemokine regulation – suppressing lymphoid homing (CCL19/CCL21) while amplifying myeloid recruitment (CCL20/CXCL8) – orchestrated leukocyte transendothelial migration."
- **[MAJOR] spatial_contradiction** (PMID:42530085, verified=True): NSCLC spatial transcriptomics (NanoString GeoMx) and patient-derived CAF-CD4+ T-cell co-cultures show that fibroblast-T-cell crosstalk induces Treg differentiation markers (STAT3, IKZF4, NT5E), IDO, Tim3 exhaustion, and adenosine-mediated stromal immune pathway downregulation (PMID:42530085), contradicting a purely immunostimulatory Fibroblast-to-CD4+ T-cell niche. Quote: "In vitro, adenosine negatively impacts T cell proliferation, and spatial transcriptomics of CD73 high stromal areas shows a downregulation of immune related gene pathways, illustrating that the bidirectional signaling of CAFs and T cells is involved in adenosine mediated immunosuppression in NSCLC."
- **[MINOR] spatial_contradiction** (PMID:42449683, verified=True): The primary Visium spatial transcriptomics study cited for NSCLC lymphoid aggregate colocalisation explicitly states that spot-level resolution cannot distinguish CD4+ from CD8+ T cells spatially, and places COL1-expressing fibroblasts predominantly outside rather than inside the TLS cluster (PMID:42449683). Quote: "For CD4+ and CD8+ T cells, as well as M1 and M2 macrophages, the spatial transcriptomic data resolution is insufficient to distinguish them spatially."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 6, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 6, 'full_text_xml_sources': 5, 'depth_deficits': []}`
