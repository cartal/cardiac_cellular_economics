# NicheCompass Mechanistic Target Discovery Dossier: TNFSF13B_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `4cc0206e67f57f55c3fd14470607d291c7009a9ddec4c57d4a4920b5bd77b936`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Macrophage` -> `TNFSF13B / CD40, MAP3K14, TNFRSF13B, TNFRSF13C, TNFRSF17` -> `Plasmablast` -> `TNFSF13B_ligand_receptor_GP`

## 1. Niche Level
### 9- Plasmablast rich stroma (`nanostring_cosmx_human_nsclc_9_plasmablast_rich_stroma`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_22_nsclc_tnfsf13b_tnfrsf17_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.09 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"
- [PMID:40687263] (verified=True): "In the MPE samples, we observed an increase in specific ligands, such as TNFSF13B, SELPLG, PTPRC, MIF, LGALS9, HLA, and CD22, between B cells and myeloid cells (Figure 7D)."
- [PMID:42440361] (verified=True): "MPR tumors exhibited significant upregulation of genes involved in T- and B-cell activation and signaling (e.g., CD8A, CD8B, TRAC, TRBC1/2, CD27, CD69, IL2RB, PDCD1, IL32, JAK3, PTPRC, SH2B2, WIPF1, CD48, CD19, CD22, CD37, CD79A, POU2AF1, TNFRSF13B, and TNFRSF13C), antigen presentation (HLA-C, HLA-E, CD74, NLRC5, and CD40), and tumor-specific antigens (MAGEA3/4/6 and CTAG1B)."

## 2. Cell Types in Niche
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (TNFSF13B) adjacent to Plasmablast.)
- **Quote** [PMID:40687263] (verified=True): "In the MPE samples, we observed an increase in specific ligands, such as TNFSF13B, SELPLG, PTPRC, MIF, LGALS9, HLA, and CD22, between B cells and myeloid cells (Figure 7D)."
### Plasmablast (`CL:0000980`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD40, MAP3K14, TNFRSF13B, TNFRSF13C, TNFRSF17 with intrinsic TNFSF13B_ligand_receptor_GP activation.)
- **Quote** [PMID:41137079] (verified=True): "BCMA signals through NF-kB upon BAFF/APRIL binding, upregulating genes that control B-cell maturation and MM cell survival [5, 6]."

#### 3. Gene Programme: TNFSF13B_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 3 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| TNFSF13B | `ENSG00000102524` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:40687263 |
| CD40 | `ENSG00000101017` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42440361 |
| MAP3K14 | `ENSG00000006062` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41570465 |
| TNFRSF13B | `ENSG00000240505` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42440361 |
| TNFRSF13C | `ENSG00000159958` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42440361 |
| TNFRSF17 | `ENSG00000048462` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41663648 |

##### 4. Gene-Level Verified Verbatim Quotes
- **TNFSF13B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:40687263, verified=True] "In the MPE samples, we observed an increase in specific ligands, such as TNFSF13B, SELPLG, PTPRC, MIF, LGALS9, HLA, and CD22, between B cells and myeloid cells (Figure 7D)."
- **CD40** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42440361, verified=True] "MPR tumors exhibited significant upregulation of genes involved in T- and B-cell activation and signaling (e.g., CD8A, CD8B, TRAC, TRBC1/2, CD27, CD69, IL2RB, PDCD1, IL32, JAK3, PTPRC, SH2B2, WIPF1, CD48, CD19, CD22, CD37, CD79A, POU2AF1, TNFRSF13B, and TNFRSF13C), antigen presentation (HLA-C, HLA-E, CD74, NLRC5, and CD40), and tumor-specific antigens (MAGEA3/4/6 and CTAG1B)."
- **MAP3K14** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41570465, verified=True] "To corroborate the RNA-seq results, we conducted real-time PCR to confirm the expression of key genes involved in the NF-κB pathway: (a) Mitogen-activated protein kinase 14 (MAP3K14) (NF-kappa-B-inducing kinase (NIK)) (NIK), (b) Baculoviral IAP Repeat Containing 3 (BRIC3) ((Cellular Inhibitors of Apoptosis 2 (c-IAP2)), (c) NF-κB2, and (d) v-rel reticuloendotheliosis viral oncogene homolog B (RELB) (Fig. 5c)."
- **TNFRSF13B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42440361, verified=True] "MPR tumors exhibited significant upregulation of genes involved in T- and B-cell activation and signaling (e.g., CD8A, CD8B, TRAC, TRBC1/2, CD27, CD69, IL2RB, PDCD1, IL32, JAK3, PTPRC, SH2B2, WIPF1, CD48, CD19, CD22, CD37, CD79A, POU2AF1, TNFRSF13B, and TNFRSF13C), antigen presentation (HLA-C, HLA-E, CD74, NLRC5, and CD40), and tumor-specific antigens (MAGEA3/4/6 and CTAG1B)."
- **TNFRSF13C** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42440361, verified=True] "MPR tumors exhibited significant upregulation of genes involved in T- and B-cell activation and signaling (e.g., CD8A, CD8B, TRAC, TRBC1/2, CD27, CD69, IL2RB, PDCD1, IL32, JAK3, PTPRC, SH2B2, WIPF1, CD48, CD19, CD22, CD37, CD79A, POU2AF1, TNFRSF13B, and TNFRSF13C), antigen presentation (HLA-C, HLA-E, CD74, NLRC5, and CD40), and tumor-specific antigens (MAGEA3/4/6 and CTAG1B)."
- **TNFRSF17** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41663648, verified=True] "TNFRSF17, also known as B-cell maturation antigen (BCMA), is another B-cell–restricted TNF receptor that engages BAFF and APRIL to promote plasma cell survival via NF-κB, JNK, and p38 MAPK signaling."
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_22_nsclc_tnfsf13b_tnfrsf17_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.09 (empirical p=0.0006 at 30.0 um), progression Spearman rho=0.69"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (6 genes)**: TNFSF13B, CD40, MAP3K14, TNFRSF13B, TNFRSF13C, TNFRSF17
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Protein-level corroboration is partial and reveals cellular attribution caveats. Because TNFSF13B (BAFF) is a secreted paracrine ligand, absent intracellular protein staining in macrophage sender cells is not a veto and is weighted asymmetrically. Direct immunohistochemistry in resected human NSCLC confirms protein overexpression of TNFRSF17 (BCMA) in 28/38 tumours and TNFRSF13B (TACI) in 29/38 tumours (PMID:27900003), and detects CD40 and TNFRSF13C (BAFFR) protein in 119 NSCLC specimens (PMID:31137630). However, BAFFR protein is ubiquitous in tumour-associated macrophages (100%) and cancer-associated fibroblasts (100%) as well as tumour cells, and CD40 is detected in 96.6% of macrophages and 97.5% of fibroblasts versus only 5% of tumour-infiltrating lymphocytes, indicating broader stromal and myeloid receptor expression than a strictly plasmablast-restricted module. Core Human Protein Atlas single-cell transcriptomics confirms plasmablast restriction of TNFRSF17 in healthy peripheral blood (PMID:41137079); direct Human Protein Atlas web API queries and CPTAC/PDC lookups were blocked by sandbox network policy and remain an assay gap.
- [PMID:40687263] (verified=True): "In the MPE samples, we observed an increase in specific ligands, such as TNFSF13B, SELPLG, PTPRC, MIF, LGALS9, HLA, and CD22, between B cells and myeloid cells (Figure 7D)."
- [PMID:42440361] (verified=True): "MPR tumors exhibited significant upregulation of genes involved in T- and B-cell activation and signaling (e.g., CD8A, CD8B, TRAC, TRBC1/2, CD27, CD69, IL2RB, PDCD1, IL32, JAK3, PTPRC, SH2B2, WIPF1, CD48, CD19, CD22, CD37, CD79A, POU2AF1, TNFRSF13B, and TNFRSF13C), antigen presentation (HLA-C, HLA-E, CD74, NLRC5, and CD40), and tumor-specific antigens (MAGEA3/4/6 and CTAG1B)."
- [PMID:41137079] (verified=True): "Single-cell RNA-seq confirmed that BCMA expression is highest in plasmablasts, with low levels in memory B-cells and none in T-cells or CD34+ progenitors (Fig. 1A)."
- [PMID:31137630] (verified=True): "TAMs and CAFs were positive for BAFFR in all samples, whereas TILs expressed BAFFR in 83% of the cases."
- [PMID:27900003] (verified=True): "BCMA was positive in 28/38 cases of cancer and in 3/9 normal lung tissues, while TACI was positive in 29/38 cases of cancer and in 2/9 normal lung tissues."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (NCT02376699, verified=True): Clinical development of programme receptors in non-small cell lung carcinoma faces both lack of indication-specific efficacy precedent and premature trial terminations: CD40 agonist trials in NSCLC or solid tumours (NCT02376699 evaluating SEA-CD40 with pembrolizumab or chemotherapy; NCT04491084 evaluating CDX-1140 with FLT3 ligand and radiotherapy) were terminated for portfolio prioritisation and low accrual, Open Targets records a gene-expression regulation safety liability for CD40, and no clinical trials have tested TNFSF13B, TNFRSF17, TNFRSF13B, TNFRSF13C, or MAP3K14 blockade for NSCLC efficacy (with Open Targets belimumab flags reflecting autoimmune diseases rather than NSCLC). Quote: "overallStatus=TERMINATED. whyStopped: Study closed due to portfolio prioritization"
- **[MAJOR] clinical_safety_efficacy** (PMID:29058636, verified=True): Targeting TNFRSF17 (BCMA) carries severe on-target clinical toxicities, including cytokine release syndrome observed in 74% (14/19) of evaluable patients in BCMA-directed CAR-T myeloma trials (PMID:29058636), prolonged hypogammaglobulinaemia from plasma-cell depletion (PMID:41137079), and the regulatory withdrawal of belantamab mafodotin (OpenTargets:ENSG00000048462), while ablating plasma cells in NSCLC risks impairing humoral antitumour responses that correlate with major pathological response after chemoimmunotherapy (PMID:42440361). Quote: "CRS was observed in 14 (74%) patients."
- **[MAJOR] competing_ligands** (PMID:27047662, verified=True): TNFRSF17 (BCMA) and TNFRSF13B (TACI) are shared receptors for the competing ligand APRIL (TNFSF13), while CD40 is canonically activated by CD40LG rather than TNFSF13B; in human NSCLC tissues and cell lines, APRIL is produced by alveolar macrophages, B cells, neutrophils, and alveolar epithelial cells (PMID:27047662) and drives carcinoma proliferation, migration, and ERK1/2 signalling via TACI and BCMA (PMID:29312608, PMID:27900003), confounding attribution to Macrophage-derived TNFSF13B. Quote: "Regulation of B-cell homeostasis involves two members of the TNF-alpha family: B-cell Activating Factor (BAFF) and A proliferation-inducing ligand (APRIL, TNFSF13, TRDL-1, TNF-related death ligand-1), which share two receptors (B-cell maturation antigen (BCMA) and transmembrane activator and calcium-modulator and cyclophilin ligand interactor (TACI)."
- **[MAJOR] cellular_attribution** (PMID:31137630, verified=True): Immunohistochemistry across 119 resected human NSCLC specimens refutes plasmablast-restricted expression of programme receptors: CD40 protein was detected in 96.6% of tumour-associated macrophages, 97.5% of cancer-associated fibroblasts, and 99% of carcinoma cell cytoplasms versus only 5% of tumour-infiltrating lymphocytes, while TNFRSF13C (BAFFR) protein was positive in 100% of TAMs, CAFs, and carcinoma cell cytoplasms (PMID:31137630), and TNFRSF17/MAP3K14 function intrinsically in NSCLC epithelial cells (PMID:41663648, PMID:41570465). Quote: "CD40 staining was positive in 5, 96.6 and 97.5% of the cases in TILs, TAMs and CAFs, respectively."
- **[MAJOR] cellular_attribution** (PMID:27364554, verified=True): Sender attribution exclusively to macrophages and receiver attribution to plasmablasts is further challenged by functional in vivo evidence in lung carcinoma showing that activin A-stimulated dendritic cells (rather than macrophages) produce TNFSF13B (BAFF) and APRIL to drive BAFF-R- and TACI-mediated cytotoxic T-cell antitumour immunity (PMID:27364554), whereas NSCLC scRNA-seq (PMID:40687263) resolves only broad myeloid-to-B-cell interactions without macrophage-to-plasmablast specificity. Quote: "BAFF and APRIL derived from activin A-treated DCs upregulate proliferation and survival of T cells expressing the corresponding receptors, BAFF-R and TACI."
- **[MAJOR] spatial_contradiction** (PMID:40687263, verified=True): The primary single-cell study cited for enriched myeloid-to-B-cell TNFSF13B signalling in NSCLC (PMID:40687263) reveals a spatial and cellular contradiction: BAFF pathway and TNFSF13B enrichment occurred specifically in malignant pleural effusion (MPE) relative to primary tumours (PT), yet MPE exhibited a reduction in plasma cells, an increase in naive B cells, and lower macrophage abundance compared with primary tumours, while GeoMx spatial profiling (PMID:42440361) links plasma-cell receptor upregulation to favourable lymphoid-enriched response rather than poorer myeloid-enriched outcomes. Quote: "Compared to PT, the reduction in plasma cells and the increase in naive B cells were observed in MPE (Figure 6B)."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02376699, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02376699: Safety Study of SEA-CD40 in Cancer Patients Quote: "overallStatus=TERMINATED. whyStopped: Study closed due to portfolio prioritization"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04491084, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04491084: FLT3 Ligand, CD40 Agonist Antibody, and Stereotactic Radiotherapy Quote: "overallStatus=TERMINATED. whyStopped: Low accrual"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 3, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 8, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 3 < 6']}`
