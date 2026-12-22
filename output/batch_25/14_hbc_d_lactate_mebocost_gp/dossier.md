# NicheCompass Mechanistic Target Discovery Dossier: D-Lactic acid_metabolite_enzyme_sensor_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `b8cecb6cad041e5c536ddeadb5a9bcb3747febb9cc0aaefcff2c106803f60d9c`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `EMT` -> `HAGH, HAGHL / ` -> `Macrophage` -> `D-Lactic acid_metabolite_enzyme_sensor_GP`

## 1. Niche Level
### Stromal (`xenium_human_breast_cancer_stromal`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"
- [10.1101/2025.10.28.685091] (verified=True): "A human colonic epithelial cell model, Caco2, activated Gαi signalling in response to both L- and D-lactate, although L-lactate exhibited a more potent and rapid Gi signal profile."
- [PMID:28916747] (verified=True): "Although both U87-MG and MDA-MB-231 cells responded to high MG stress by increasing their GLO1 expression and activity, we noticed that U87-MG cells did not produce as much D-lactate as MDA-MB-231 cells."

## 2. Cell Types in Niche
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (HAGH, HAGHL) adjacent to Macrophage.)
- **Quote** [PMID:41750552] (verified=True): "To directly test whether D-lactate mediates the effects of Glo2 on FAK/Src signaling and tumor cell aggressiveness, we performed rescue experiments in Glo2-silenced PC3 cells by exogenous D-lactate supplementation."
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing  with intrinsic D-Lactic acid_metabolite_enzyme_sensor_GP activation.)
- **Quote** [PMID:42738259] (verified=True): "Among the candidate receptors, GPR65 showed the highest expression in macrophages and was enriched in the macrophage cluster (Figure 8B,C)."

#### 3. Gene Programme: D-Lactic acid_metabolite_enzyme_sensor_GP (`metabolite_enzyme_sensor_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| HAGH | `ENSG00000063854` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41750552 |
| HAGHL | `ENSG00000103253` | neighbourhood_source_enzyme | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41972161 |
| HCAR1 | `ENSG00000196917` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42738259 |
| SLC16A1 | `ENSG00000155380` | self_target_sensor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42738259 |

##### 4. Gene-Level Verified Verbatim Quotes
- **HAGH** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41750552, verified=True] "To directly test whether D-lactate mediates the effects of Glo2 on FAK/Src signaling and tumor cell aggressiveness, we performed rescue experiments in Glo2-silenced PC3 cells by exogenous D-lactate supplementation."
- **HAGHL** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41972161, verified=True] "Our study is the first to demonstrate that the key Macrophage gene HAGHL acts as an oncogenic factor in BRCA, with its knockdown capable of inhibiting the proliferation and invasion of BRCA cells."
- **HCAR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42738259, verified=True] "Among the candidate receptors, GPR65 showed the highest expression in macrophages and was enriched in the macrophage cluster (Figure 8B,C)."
- **SLC16A1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42738259, verified=True] "Among the candidate receptors, GPR65 showed the highest expression in macrophages and was enriched in the macrophage cluster (Figure 8B,C)."
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_14_hbc_d_lactate_mebocost_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.01 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (4 genes)**: HAGH, HAGHL, HCAR1, SLC16A1
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: False
- **Protein Caveat**: HPA core data give protein-level evidence for HAGH (cytosol, three antibodies) and SLC16A1 (plasma membrane, four antibodies), both broadly expressed so non-discriminating. HCAR1 has no HPA antibody and only transcript-level HPA evidence, and HAGHL has one antibody with transcript-level HPA evidence; so two of four programme proteins lack HPA protein corroboration. Tissue immunostaining in the literature places MCT1 in CD163-positive macrophages at the invasive margin (supportive, correlative) but places GPR81 in tumour cells and adipocytes, not macrophages. The signal is a metabolite (D-lactate), so absence of protein for the metabolite itself is not scored as a veto and no asymmetric boost is applied; the judgement rests on enzymes, transporter and sensor only. CPTAC and PaxDb were unreachable: a gap, not a negative result.
- [PMID:41972161] (verified=True): "We found that HSPB6 was highly expressed mainly in fibroblasts, whereas SLPI and HAGHL were coexpressed in epithelial cells (Figures 7C, D)."
- [PMID:42738259] (verified=True): "Among the candidate receptors, GPR65 showed the highest expression in macrophages and was enriched in the macrophage cluster (Figure 8B,C)."
- [PMID:33178603] (verified=True): "A significant correlation existed between MCT1 and CD163 expression in the margin, and high infiltration of MCT1+CD163+ macrophages into the margin predicted rapid progression and poor survival outcomes for breast cancer patients."
- [PMID:35428832] (verified=True): "In contrast, stromal cells near the breast cancer tissue showed weak expression of GPR81 (Supplementary Fig."
- [PMID:37249360] (verified=True): "Furthermore, GPR81 agonist 1 exerted no significant impact on the secretion of cytokines in THP-1 cells."
- [PMID:39456676] (verified=True): "Specifically, the study was conducted on MCF7 tumor cells, which showed overexpression of Glo2 in both Western blotting and immunofluorescence analyses."
- [PMID:28916747] (verified=True): "In glycolytic cancer cells cultured in high glucose, we observed a significant increase of the conversion of MG to D-lactate through the glyoxalase system."
- [HPA:ENSG00000063854+ENSG00000155380] (verified=True): ""HPA evidence":"Evidence at protein level""
- [HPA:ENSG00000196917+ENSG00000103253] (verified=True): ""HPA evidence":"Evidence at transcript level","UniProt evidence":"Evidence at protein level","

## 6. Adversarial Stress-Tests
- **[MAJOR] competing_ligand_or_signal** (PMID:26208712, verified=True): The programme names HCAR1 as a sensor of D-lactic acid, but the direct pharmacology of HCAR1 is L-selective at the receptor's canonical Gi/o-coupled readout. In HeLa cells expressing HCAR1, L-lactate inhibited forskolin-stimulated cAMP formation more actively than D-lactate, and the same passage calls D-lactate's inhibition of cAMP accumulation weak. The sensor arm of the programme is therefore assigned to a receptor whose measured preference is for the stereoisomer the programme does not nominate, while the tumour's abundant glycolytic L-lactate remains an uncontrolled competing agonist at the same receptor. Quote: "We observed dose-dependent inhibition of cAMP formation by lactate treatment in forskolin-stimulated cells and found L-lactate to be a more active agonist than D-lactate (Fig. 5c)."
- **[MAJOR] competing_ligand_or_signal** (PMID:36615018, verified=True): The signal the programme attributes to EMT-cell HAGH or HAGHL is a metabolite with a large and well-described competing source. The glycolytic lactate that dominates the tumour microenvironment is the L isomer, whereas D-lactate is characteristically bacterial, and circulating D-lactate in humans is also raised in diabetic ketoacidosis and after small bowel resection. Spatial transcriptomics cannot distinguish D-lactate arising locally from a glyoxalase reaction in an EMT cell from D-lactate of systemic or microbial origin that perfuses the whole niche, so the sender assignment is not identified by the data. Quote: "The lactate produced here is the L-lactate isomer, whereas bacterial cells typically produce D-Lactate [2]."
- **[MAJOR] upstream_collinearity** (PMID:34742347, verified=True): The rate-determining node for cellular D-lactate output is GLO1 (glyoxalase 1), not the programme's HAGH or HAGHL. Chiral NMR in cancer cells shows that deleting GLO1 abolishes glucose-derived D-lactate altogether and that re-expressing GLO1 restores it, so D-lactate flux tracks the upstream enzyme. HAGH and HAGHL were selected by the MEBOCOST prior as the annotated producers, but their expression is collinear with the whole glyoxalase and glycolytic programme; neither Phase A claim shows that varying HAGH or HAGHL while holding GLO1 and glycolytic rate fixed changes extracellular D-lactate. Quote: "A GLO1-deleted parental cell line (3553T3) showed no production of d-lactate from glucose while re-expression of GLO1 resulted in higher production of d-lactate."
- **[MAJOR] cellular_attribution** (PMID:35428832, verified=True): In breast cancer the documented site of HCAR1 function is the tumour cell, not the macrophage. GPR81 is highly expressed in breast cancer lines but not in normal breast epithelium, and knocking it down in the tumour cell reduces proliferation, tumour growth, migration and invasion, an autocrine tumour-cell-autonomous loop. Phase A's own protein-level claim places GPR81 in tumour cells and adipocytes with only weak stromal signal, and HPA records no HCAR1 antibody and no monocyte or macrophage transcript. The receiver assignment of the programme is therefore carried by one non-tumour mouse study and a prognostic correlation, against direct breast evidence that the receptor acts in the sender compartment. Quote: "We found that GPR81 is highly expressed in breast cancer cell lines but not in normal breast epithelial cells. Knockdown of GPR81 decreased breast cancer cell proliferation, and tumor growth."
- **[MAJOR] spatial_or_functional_contradiction** (PMID:29299159, verified=True): The direction of the EMT-to-macrophage axis is inverted in the best-matched breast experiment. Lactate-activated human macrophages secrete CCL5 through Notch signalling and, in co-culture, drive loss of E-cadherin and gain of vimentin and N-cadherin in breast cancer cells, with anti-CCL5 antibody abolishing the transition. In that model the macrophage is upstream and the EMT state is the response, and the mediator is a protein chemokine acting on CCR5, not a metabolite acting on HCAR1 or SLC16A1. A spatial co-occurrence of an EMT state and macrophages at the invasive margin is therefore equally consistent with the opposite direction of causation. Quote: "These results indicated that CCL5 was the cytokine responsible for breast cancer EMT induced by lactate-activated THP-1 macrophages."
- **[MINOR] clinical_failure_or_safety** (NCT03039868, verified=True): A live sweep of ClinicalTrials.gov v2 for terminated, withdrawn and suspended studies of these targets returns one human study of GPR81 (HCAR1) expression, and it was terminated after enrolling 180 participants with the stated reason that results were not as hypothesized. It is a cervical biomarker study in healthy volunteers rather than breast cancer, so it does not refute the axis, but it is the only human registry precedent for GPR81 as a measurable biomarker and its outcome was negative. No registry study tests HAGH, HAGHL or D-lactate in breast cancer in any status. Quote: ""overallStatus":"TERMINATED","whyStopped":"results were not as hypothesized""
- **[MAJOR] clinical_failure_or_safety** (NCT01791595, verified=True): The only node of this programme with a clinical agent is SLC16A1, and that programme neither reached breast cancer nor cleared safety. The first-in-human MCT1 inhibitor AZD3965 ran a single phase I study whose expansion was confined to diffuse large B-cell lymphoma and Burkitt lymphoma, with no breast cohort in any registry record, and Phase A's own entry records dose-limiting ocular toxicity, a grade 3 cardiac troponin rise and grade 3 acidosis. Because MCT1 in macrophages is reported to serve a mitochondrial lactate shuttle whose loss drives M1-like polarisation, pharmacological MCT1 blockade would also act on the receiver cell in the direction opposite to the one the programme implies, on top of an unrelated systemic toxicity profile. Quote: "In Part 2, the dose found to be safe in Part 1 is given to patients with diffuse large B-cell lymphoma (DLBCL) and Burkitt's lymphoma (BL)."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `0`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 7, 'full_text_xml_sources': 2, 'depth_deficits': ['primary literature sources 4 < 6']}`
