# NicheCompass Mechanistic Target Discovery Dossier: IL1B_ligand_receptor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 2 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `16b945a4a823ff15ebb061df15021a09f7fffddcaed3f6f6480d33088aa4238a`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Neutrophil` -> `IL1B / ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2` -> `Fibroblast` -> `IL1B_ligand_receptor_GP`

## 1. Niche Level
### 6- Tumor-infiltrating neutrophils (`nanostring_cosmx_human_nsclc_6_tumor_infiltrating_neutrophils`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 2 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_19_nsclc_il1b_il1r1_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.98 (empirical p=0.0012 at 30.0 um), progression Spearman rho=0.65"
- [PMID:36107485] (verified=True): "Neutrophil-derived IL-1β emerged as a novel mediator of stromal inflammation, inducing inflammatory CAF polarization and CAF-tumor cell IL-6/STAT-3 signaling in ex vivo co-cultures."
- [PMID:35471938] (verified=True): "Strong positive correlations were observed between IL1B expression and neutrophil infiltration (r = 0.4; P < 0.0001) or the expression of the neutrophil chemoattractant CXCL1 (r = 0.5; P < 0.0001) in LUAD (Figure 2, J and K)."

## 2. Cell Types in Niche
### Neutrophil (`CL:0000775`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (IL1B) adjacent to Fibroblast.)
- **Quote** [PMID:27320908] (verified=True): "Myeloid-specific inhibition of NF-κB augmented pro-IL-1β processing by cathepsin G in neutrophils, leading to increased IL-1β and enhanced epithelial cell proliferation."
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2 with intrinsic IL1B_ligand_receptor_GP activation.)
- **Quote** [PMID:36107485] (verified=True): "Neutrophil-derived IL-1β emerged as a novel mediator of stromal inflammation, inducing inflammatory CAF polarization and CAF-tumor cell IL-6/STAT-3 signaling in ex vivo co-cultures."

#### 3. Gene Programme: IL1B_ligand_receptor_GP (`combined_interaction_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 2 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| IL1B | `ENSG00000125538` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:27320908 |
| ADRB2 | `ENSG00000169252` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| IL12RB2 | `ENSG00000081985` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| IL1R1 | `ENSG00000115594` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:27320908 |
| IL1R2 | `ENSG00000115590` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMC9438093 |
| IL1RAP | `ENSG00000196083` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:39694705 |
| JAK2 | `ENSG00000096968` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |
| TYK2 | `ENSG00000105397` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/IL1B |

##### 4. Gene-Level Verified Verbatim Quotes
- **IL1B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:27320908, verified=True] "Myeloid-specific inhibition of NF-κB augmented pro-IL-1β processing by cathepsin G in neutrophils, leading to increased IL-1β and enhanced epithelial cell proliferation."
- **ADRB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **IL12RB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/IL1B, verified=True] "IL1B	IL1R2	ligand_to_receptor	True	True	22"
- **IL1R1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:27320908, verified=True] "Myeloid-specific inhibition of NF-κB augmented pro-IL-1β processing by cathepsin G in neutrophils, leading to increased IL-1β and enhanced epithelial cell proliferation."
- **IL1R2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMC9438093, verified=True] "The scRNA-seq analysis of whole tumors also revealed that CAFs were the predominant cell type that expressed IL1R1 in the TME, suggesting a main function of Treg-expressed IL1R2 is to inhibit IL-1 signaling in CAFs."
- **IL1RAP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:39694705, verified=True] "These findings suggest that signaling through the IL1RAP/IL1R1 complex on CAFs induces the expression of multiple chemokines, which can be blocked by nadunolimab."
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
- **Protein Caveat**: Human Protein Atlas core data only (CPTAC/PDC and PaxDb are refused by the network policy: reported as a gap, not a negative). IL1B is secreted to blood (immunoassay 1680 pg/L) and its RNA is enhanced in neutrophils, monocytes and macrophages, but tissue immunohistochemistry does not detect it; because IL1B is a secreted paracrine ligand, absent protein evidence in the sender cell is not scored against the programme (asymmetric weighting applied). Receptor side: IL1R1 has protein-level evidence with approved antibody reliability, yet HPA single cell data list it as neutrophil-enriched with no fibroblast entry, and IL1RAP and IL1R2 antibody reliability is uncertain. Protein evidence therefore neither corroborates nor refutes fibroblasts as receiver.
- [PMID:41577803] (verified=True): "Further examination of individual ligand‒receptor pairs revealed that OSM-(OSMR + IL6ST), OSM-(LIFR + IL6ST), LIF-(LIFR + IL6ST), IL1B-IL1R2, IL1B-(IL1R1 + IL1RAP), and CLCF1–(CNTFR + LIFR) interacted more strongly between cancer cells and iCAFs in LUAD than LUSC (Fig. 6E)."
- [PMID:37441079] (verified=True): "Comprehensive analysis of public databases and published data revealed that macrophages are a major source of IL-1β in the TME of NSCLC."
- [PMID:41202811] (verified=True): "We find epithelial alveolar progenitors expressing tumor-associated meta-programs and residing in niches enriched with proinflammatory subsets including IL1B high macrophages."
- [PMID:36368318] (verified=True): "Additionally, given the scarcity of neutrophil single-cell data, we complemented the atlas by analyzing samples from 17 patients with NSCLC using a platform that captures cells with very low transcript count and carried out deep characterization of tissue-resident neutrophils (TRNs) including both tumor-associated neutrophils (TANs) and normal adjacent tissue-associated neutrophils (NANs)."
- [PMC9438093] (verified=True): "The scRNA-seq analysis of whole tumors also revealed that CAFs were the predominant cell type that expressed IL1R1 in the TME, suggesting a main function of Treg-expressed IL1R2 is to inhibit IL-1 signaling in CAFs."
- [PMID:35471938] (verified=True): "Strong positive correlations were observed between IL1B expression and neutrophil infiltration (r = 0.4; P < 0.0001) or the expression of the neutrophil chemoattractant CXCL1 (r = 0.5; P < 0.0001) in LUAD (Figure 2, J and K)."
- [PMID:41271647] (verified=True): "In both cohorts, patients with high IL1B and high IL1R1 expression had better PFS and OS than other patients (Fig. 1F and Supplementary Fig. 3B)."
- [HPA:ENSG00000125538] (verified=True): ""RNA single cell type specific nCPM": {"cDCs": "567.5", "Macrophages": "1049.0", "monocytes": "4496.2", "Neutrophils": "2008.0"}"
- [HPA:ENSG00000115594] (verified=True): ""RNA single cell type specific nCPM": {"Neutrophils": "3728.3"}"

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_failure_or_safety** (NCT03447769, verified=True): The adjuvant phase III CANOPY-A trial of canakinumab in 1382 patients with completely resected NSCLC was terminated after the primary analysis on benefit-risk grounds, and Novartis then terminated the 350-patient phase III lung cancer prevention trial CANAL because of that result. Together with the negative CANOPY-1 and CANOPY-2 trials this means IL-1β neutralisation has failed in advanced, adjuvant and preventive NSCLC settings. Phase A nevertheless carries the exploratory CANTOS lung cancer signal as supporting evidence, which the later confirmatory programme has now overturned. Quote: "Upon review of the primary analysis results, the benefit-risk was assessed by the Steering Committee Members with the decision that the study will be closed. No new safety signals were observed for canakinumab."
- **[MAJOR] clinical_failure_or_safety** (NCT03267316, verified=True): The only clinical evidence offered for the receptor half of the programme, nadunolimab (CAN04) against IL1RAP, comes from an open-label single-arm dose-escalation and expansion trial with no randomised comparator, in a mixed solid-tumour population, and Phase A itself notes a higher grade 3 or worse haematological toxicity rate than reported for chemotherapy alone. Single-arm median progression-free and overall survival cannot distinguish drug effect from selection, and the haematological signal is a real safety cost of blocking a receptor that the Human Protein Atlas places most strongly on neutrophils themselves. Quote: "An Open Label, Dose Escalation Followed by Dose Expansion, Safety and Tolerability Trial of CAN04, a Fully Humanized Monoclonal Antibody Against IL1RAP"
- **[MAJOR] competing_ligands** (PMID:39694705, verified=True): The strongest receptor-side evidence in the Phase A set comes from pancreatic co-cultures in which IL-1α, not IL-1β, was the dominant ligand: the medium held roughly fifty times more IL-1α than IL-1β and the IL-1α came from the cancer cells. Fibroblast IL1R1 and IL1RAP signalling in that system is therefore evidence for the shared receptor complex being active, not for IL1B being the mediating ligand, and certainly not for a neutrophil source. Two Phase A claims drawn from this paper are nevertheless recorded as supporting the IL1B axis. Quote: "Notably, the co-culture media contained approximately 50-fold more IL-1α than IL-1β, and nadunolimab did not affect the IL-1 concentrations (figure 3C)."
- **[MAJOR] cellular_attribution** (PMID:37020004, verified=True): In lung specifically, the published IL-1β source is repeatedly a mononuclear phagocyte rather than a neutrophil: air-pollution-driven lung adenocarcinoma promotion runs through macrophage release of IL-1β acting on mutant AT2 cells, a public-database analysis names macrophages as a major NSCLC source, spatial work on adenocarcinoma precursors places IL1B-high macrophages next to alveolar progenitors, and a mouse KRAS study adds mast cells. The Human Protein Atlas record that Phase A uses to support the neutrophil sender in fact shows monocytes at 4496.2 nCPM against 2008.0 for neutrophils. The neutrophil sender attribution is thus the least supported element of the programme. Quote: "We observed that PM induces an altered progenitor state in EGFR mutant AT2 cells through the macrophage release of IL-1β, which promotes lung cancer."
- **[MAJOR] spatial_or_functional_contradiction** (PMID:42711068, verified=True): A 2026 human NSCLC study that does exactly the experiment this programme needs, spatial transcriptomics of neutrophil-enriched regions followed by neutrophil and CAF co-culture, finds the neutrophil-to-fibroblast effect running through a HIF1A and CSF3R hypoxic programme and producing myofibroblastic markers (αSMA, FAP, S100A4, PDGFβ) rather than an IL-1-driven inflammatory CAF state. In the same paper the IL1B-positive neutrophil subset is tied to proliferation and anti-apoptosis genes in tumour cells, not in fibroblasts. This is a direct, indication-matched alternative mediator and an alternative receiver for the neutrophil output. Quote: "We confirmed that high infiltration of HIF1A + neutrophils promoted CAFs infiltration and upregulated the expression of fibroblast-associated proteins such as αSMA, FAP, S100A4 and PDGFβ"
- **[MAJOR] spatial_or_functional_contradiction** (PMID:41271647, verified=True): The functional sign of the axis is contested in NSCLC itself. In mouse lung cancer models recombinant IL-1β had no effect on tumour growth at all, its overexpression moved tumour growth in opposite directions in two cell lines, and the net effect of IL-1β was antitumour through cancer-cell CXCL10 and CD8 T cell recruitment, with high IL1B plus high IL1R1 marking better survival in two patient cohorts. A programme that reads an IL1B to IL1R1 edge as pro-tumour fibroblast activation therefore has the sign unsettled, and the Phase A correlative claims built on bulk IL1B expression cannot settle it. Quote: "While recombinant IL-1β had no effect on tumor growth, its overexpression led to opposite effects with an increase in LLC1 tumor growth and a delay in KP1.9 tumor growth (Supplementary Fig. 1A)."
- **[MAJOR] competing_ligands** (OmniPath:interactions/IL1B, verified=True): The receptor membership of the programme is not an IL-1 receptor set. ADRB2 is an adrenoceptor and IL12RB2 an IL-12 receptor chain, and the OmniPath table Phase A relies on records the IL1B to ADRB2 edge as unsigned with a curation effort of 3, while the IL1B to IL1R2 edge is flagged both is_stimulation and is_inhibition because IL1R2 is a decoy. The scripted causal claim nonetheless counts IL1R2 among the stimulatory edges and presents the whole set as directed IL1B signalling, and three further claims import clinical candidate counts for ADRB2, JAK2 and TYK2 as if they were tractability of this axis. Quote: "IL1B	ADRB2	ligand_to_receptor	False	False	3"
- **[MAJOR] cellular_attribution** (PMC9438093, verified=True): The fibroblast receiver rests largely on one paper whose figure legend shows the scRNA-seq was of MC38 tumours, a mouse colon carcinoma line, and whose actual finding is that IL-1 signalling on CAFs is inhibited by IL1R2 expressed on regulatory T cells. The receiver evidence is therefore neither NSCLC nor human, and the IL1R2 member of the programme is attributed to a different cell type altogether, with the sign of its contribution negative. Phase A records this source as against the mechanism in the literature file and as support in the causal and orthogonal files. Quote: "Treg cell-expressed IL1R2 inhibited IL-1/IL1R1 signaling and thereby enhanced MHC-II expression on CAFs."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 2, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 8, 'full_text_xml_sources': 2, 'depth_deficits': ['primary literature sources 2 < 6']}`
