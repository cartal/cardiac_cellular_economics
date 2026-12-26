# NicheCompass Mechanistic Target Discovery Dossier: CD274_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `c62fb47256d6b0be0a3da1520feb4ad0d0838cd9018b3cfc38c037c896139359`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Epithelial` -> `CD274 / CD80, PDCD1, PDCD1LG2` -> `CD8+T` -> `CD274_ligand_receptor_GP`

## 1. Niche Level
### Epi-Immune (`xenium_human_breast_cancer_epi_immune`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"
- [PMID:39510069] (verified=True): "In particular, colocalizations of PD-1+ T cells with any PD-L1+ cell or with PD-L1+ tumor cells, as well as colocalization of PD-1+ CD8+ Tc cells with any PD-L1+ cell, were associated with pCR in both TN and HR+HER2− tumors."
- [PMID:36609566] (verified=True): "However, some tumor subtypes did show spatial proximity to other cell types: hypoxic and apoptotic tumor cells had a higher likelihood of neighboring immune cells (box 4) and PD-1high T cells were more likely to border tumor cells than PD-1low T cells (box 5)."

## 2. Cell Types in Niche
### Epithelial (`CL:0000066`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CD274) adjacent to CD8+T.)
- **Quote** [PMID:39510069] (verified=True): "In particular, colocalizations of PD-1+ T cells with any PD-L1+ cell or with PD-L1+ tumor cells, as well as colocalization of PD-1+ CD8+ Tc cells with any PD-L1+ cell, were associated with pCR in both TN and HR+HER2− tumors."
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD80, PDCD1, PDCD1LG2 with intrinsic CD274_ligand_receptor_GP activation.)
- **Quote** [PMID:39510069] (verified=True): "In particular, colocalizations of PD-1+ T cells with any PD-L1+ cell or with PD-L1+ tumor cells, as well as colocalization of PD-1+ CD8+ Tc cells with any PD-L1+ cell, were associated with pCR in both TN and HR+HER2− tumors."

#### 3. Gene Programme: CD274_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 5 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CD274 | `ENSG00000120217` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:39510069 |
| CD80 | `ENSG00000121594` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:38382468 |
| PDCD1 | `ENSG00000188389` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:39510069 |
| PDCD1LG2 | `ENSG00000197646` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:38382468 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CD274** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:39510069, verified=True] "In particular, colocalizations of PD-1+ T cells with any PD-L1+ cell or with PD-L1+ tumor cells, as well as colocalization of PD-1+ CD8+ Tc cells with any PD-L1+ cell, were associated with pCR in both TN and HR+HER2− tumors."
- **CD80** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:38382468, verified=True] "PD-L1 blocking antibody did not suppress the stimulatory of PD-L1+ monocyte/macrophages on T cell proliferation (Figure 7D) despite PD1 expression on T cells (Figure S11I), indicating that the stimulatory effects of PD-L1+/hi macrophages on T cell proliferation may not be mediated via PD-L1:PD1 interaction."
- **PDCD1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:39510069, verified=True] "In particular, colocalizations of PD-1+ T cells with any PD-L1+ cell or with PD-L1+ tumor cells, as well as colocalization of PD-1+ CD8+ Tc cells with any PD-L1+ cell, were associated with pCR in both TN and HR+HER2− tumors."
- **PDCD1LG2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:38382468, verified=True] "PD-L1 blocking antibody did not suppress the stimulatory of PD-L1+ monocyte/macrophages on T cell proliferation (Figure 7D) despite PD1 expression on T cells (Figure S11I), indicating that the stimulatory effects of PD-L1+/hi macrophages on T cell proliferation may not be mediated via PD-L1:PD1 interaction."
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_08_hbc_cd274_pdcd1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.24 (empirical p=0.0002 at 30.0 um), progression Spearman rho=0.76"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: CD274, CD80, PDCD1, PDCD1LG2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: False
- **Protein Caveat**: Human Protein Atlas core data (registry_record): PDCD1 protein sits on stromal immune cells (T-cells) and is absent from cancer cells, which supports the receiver side. CD274 protein is found on tumour-cell membranes in only a few breast cancer cases and mainly in immune cell subsets, so the epithelial sender is weakly supported at protein level. CD80 is negative in cancer tissue (immune cell product). PDCD1LG2 shows moderate cytoplasmic staining in most cancers, and the 2024 breast IHC study places PD-L2 mainly on cancer cells. CD274 is a membrane-bound (not a freely secreted paracrine) ligand, so absent protein in the sender is not treated as a veto, but here the protein and spatial data point to a myeloid rather than epithelial source for most PD-L1, so no asymmetric protein boost is applied. CPTAC and PaxDb were unreachable (GAP, not a negative result).
- [HPA:ENSG00000120217] (verified=True): "Moderate to strong membranous staining was observed in a few cases of melanoma, lung, urothelial, skin, cervical, breast and stomach cancer."
- [HPA:ENSG00000188389] (verified=True): "Distinct staining of immune cells was observed in the stroma of several cases."
- [HPA:ENSG00000121594] (verified=True): "Cancer tissues were in general negative."
- [PMID:38793060] (verified=True): "PD-L1-positivity was higher in immune cells than in cancer cells (median = 5.0% vs. 0.0%; p = 0.001), whereas PD-L2-positivity was higher in cancer cells than immune cells (median = 30% vs. 5.0%; p = 0.001)."
- [PMID:38382468] (verified=True): "These spatial differences indicate that PD-L1+ TAMs have a higher tendency to interact with T cells, while PD-L1– TAMs tend to interact more frequently with cancer cells."
- [PMID:36674951] (verified=True): "Indeed, most of the cells in direct contact carrying the PD1 receptor and PD-L1 ligand are M1 macrophages or M1 macrophages and T lymphocytes and their number is greater in PD-L1-negative tumors."
- [PMID:39510069] (verified=True): "Measures of the spatial distributions of immune cells within the tumor microenvironment, in particular colocalization or close spatial proximity of PD-1+ T cells with PD-L1+ cells (immune and tumor cells), are significantly associated with response"
- [PMID:41315371] (verified=True): "For example, we detected a higher number of interactions between tumor and CD8 + T cells via PD-1 in favorable responders compared to unfavorable responders at baseline."
- [PMID:26527522] (verified=True): "Eighty-nine percent of PD-L1(+) carcinomas contained brisk TIL infiltrates, compared to only 24% of PD-L1(-) carcinomas; this included CD3(+) (P = .02), CD4(+) (P = .04), CD8(+) (P = .002), and FoxP3(+) T cells (P = .02)."
- [PMID:38614094] (verified=True): "T cell InteractPrint was predictive of response in both trials versus PD-L1 (AUC = 0.82, 0.83 vs. 0.50, 0.72)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_failure_or_safety** (PMID:33676601, verified=True): The programme's clinical support rests entirely on chemotherapy combination trials in PD-L1 CPS-high triple-negative disease. The only randomised test of PD-1 blockade as a single agent in metastatic triple-negative breast cancer, KEYNOTE-119 (622 patients, phase 3), missed its primary overall-survival endpoint in every PD-L1 stratum, including CPS 10 or more. If an epithelial CD274 to CD8+ T cell PD-1 brake were the dominant constraint on the receiver cell, releasing it pharmacologically should produce a survival signal on its own in the PD-L1-enriched stratum, and it did not. Quote: "(hazard ratio [HR] 0·78 [95% CI 0·57-1·06]; log-rank p=0·057)"
- **[MAJOR] clinical_failure_or_safety** (PMID:33676601, verified=True): No Phase A claim records the harm side of blocking this axis in breast cancer beyond a bare grade 3 to 5 rate in the positive trial. In KEYNOTE-119 one in five patients given pembrolizumab had a serious adverse event and one treatment-related death was recorded, with no overall-survival gain in any stratum. Open Targets clinical-candidate counts (deep_causal_015 to deep_causal_018) are listed as precedence while the claims themselves concede that absence of safety records is not clearance, so the programme carries a safety blind spot rather than safety support. Quote: "Three (<1%) of 601 participants had treatment-related adverse events that led to death"
- **[MAJOR] clinical_failure_or_safety** (NCT03051672, verified=True): The programme is specified for invasive breast carcinoma as a whole (EFO:0000305), but every positive clinical datum cited is from PD-L1 CPS-high triple-negative disease. A phase 2 trial of pembrolizumab in metastatic hormone-receptor-positive breast cancer was stopped at the first stage of a two-stage design for want of any sign of activity. Hormone-receptor-positive tumours are the majority of invasive breast carcinoma and of the Xenium breast panel cohorts, so the indication label is broader than the evidence. Quote: "the study ended at stage 1 with no evidence of promise based on pre-specified decision rule"
- **[MAJOR] competing_ligands** (PMID:38382468, verified=True): CD80 is listed as a receiver-side receptor for the epithelial CD274 signal, and the OmniPath edge CD274 to CD80 is recorded as stimulatory. The interaction is in fact a cis heterodimerisation between PD-L1 and CD80 on the surface of one and the same cell, and its effect is to block PD-1 engagement while preserving CD28 co-stimulation. The CD80 arm is therefore mis-signed and mis-assigned: it is not an epithelial-to-CD8+ T cell trans signal, and where it operates it opposes the suppressive direction the programme asserts. Human Protein Atlas core data (deep_orth_003) independently place CD80 on antigen-presenting cells, not on breast epithelium. Quote: "PD-L1 can also bind CD80 on the same cell via cis interaction"
- **[MAJOR] cellular_attribution** (PMID:37792212, verified=True): A spatial histological study designed to ask which cell carries PD-L1 at the invasive margin of triple-negative breast cancer found PD-L1 on macrophages there, and attributed its induction to contact with CD8+ T cells rather than to the tumour epithelium. This is the same marginal compartment in which the programme places its epithelial sender, and it reverses both the carrier cell and the direction. Taken with the tumour-draining lymph node evidence that PD-L1 to PD-1 contacts are mainly made by dendritic cells, the epithelial sender assignment in this programme is the least supported of the available attributions. Quote: "The colocalization of CD8+ T cells in the marginal region indicates that PD-L1 expression in MΦs would be induced by interaction with CD8+ T cells."
- **[MAJOR] cellular_attribution** (PMID:38382468, verified=True): Where PD-L1 to PD-1 contacts have been enumerated directly rather than inferred, the ligand-bearing partner of the PD-1-positive CD8+ T cell is a dendritic cell, and PD-L1 deletion in dendritic cells but not in macrophages restored tumour immunity. The programme's epithelial sender is thus competing against a myeloid attribution that has both contact-level and genetic-perturbation support, while the epithelial assignment has neither in this tissue. Quote: "PD-L1:PD1 interactions are mainly established between PD1+ CD8+ T cells and PD-L1+ DCs"
- **[MAJOR] functional_direction_contradiction** (PMID:43195055, verified=True): The only mechanistic perturbation work cited for epithelial CD274 regulation in breast cancer runs in the opposite direction to the programme: soluble IFN-gamma from activated CD8+ T cells drives STAT1 and IRF1 and induces CD274 in breast carcinoma cells without contact, and in tissue greater CD8+ T cell infiltration goes with higher PD-L1. Epithelial CD274 in a Xenium section is therefore expected wherever CD8+ T cells have already arrived, so colocalisation of the two is predicted by the reverse edge alone. This is uncontrolled upstream collinearity: the niche programme cannot distinguish an epithelial signal sent to CD8+ T cells from an epithelial response to them. Worker A2 nevertheless recorded this claim as supporting the specified direction. Quote: "In breast tumour tissues, greater CD8 + T-cell infiltration was associated with higher IRF1 and PD-L1 expression."
- **[MAJOR] spatial_contradiction** (PMID:42810342, verified=True): The one imaging study that locates PD-L1-positive breast tumour epithelium in a defined spatial neighbourhood places it with hypoxic carbonic-anhydrase-positive cells inside a mural-cell-rich, fibrotic neighbourhood that marked worse transcriptomic risk, while the immune-enriched neighbourhoods in the same tumours had low mural content. The epithelial CD274 niche as observed is therefore an immune-excluded one, which is incompatible with a contact-dependent epithelial-to-CD8+ T cell signalling programme. Visium and multiplex work in triple-negative disease agrees that direct PD-1 to PD-L1 contacts are rare and not epithelial. Quote: "CN14 captured hypoxic carbonic anhydrase+, PD-L1+ tumor cells embedded within a mural cell-rich neighborhood"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04442126, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04442126: A Study of NM21-1480 in Adult Patients With Advanced Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: A business decision was made to discontinue further enrollment. There were no safety concerns that contributed to this decision."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04244552, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04244552: A Phase 1b Trial of ATRC-101 in Adults With Advanced Solid Malignancies Quote: "overallStatus=TERMINATED. whyStopped: Sponsor Decision"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT03110445, verified=True): ClinicalTrials.gov API v2 WITHDRAWN trial NCT03110445: Cancer/Testis Antigen Immunotherapy Phase I Study With 740-CTA Vaccinia Virus Quote: "overallStatus=WITHDRAWN. whyStopped: not sufficiently staff available to perform trial"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05742269, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT05742269: Molecular PD-L1 PET/CT Imaging With 89Zr-atezolizumab in Metastatic Triple Negative Breast Cancer Quote: "overallStatus=TERMINATED. whyStopped: Slow patient accrual; decreasing use of IMP."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 5, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 12, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 5 < 6']}`
