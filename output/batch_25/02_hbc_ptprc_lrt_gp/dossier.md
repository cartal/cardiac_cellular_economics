# NicheCompass Mechanistic Target Discovery Dossier: PTPRC_ligand_receptor_target_gene_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `3f64de0b102f4c897b8047f476f4527bf0448916220e02ace4ec6e0203a5d3de`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `CD8+T` -> `PTPRC / CD22, MRC1, DPP4, CD247, CD4` -> `EMT` -> `PTPRC_ligand_receptor_target_gene_GP`

## 1. Niche Level
### EMT-Immune (`xenium_human_breast_cancer_emt_immune`)
- **Disease Indication**: invasive breast carcinoma (`EFO:0000305`, `MONDO:0007254`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_02_hbc_ptprc_lrt_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.94 (empirical p=0.0011 at 30.0 um), progression Spearman rho=0.64"
- [PMID:41211807] (verified=True): "Siglec-2, or CD22, has been extensively characterized as a co-receptor for the B cell receptor (BCR) and is critical for the prevention of self-reactive B cell responses through its recognition of α2,6-linked sialic acids."
- [PMID:36305631] (verified=True): "We found that IGHA1_B plays a coordinated role in T cell recruitment through the CD22‐PTPRC/CD45 signalling axis (Figure S4D)."

## 2. Cell Types in Niche
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (PTPRC) adjacent to EMT.)
- **Quote** [Fixture:nc_02_hbc_ptprc_lrt_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.94 (empirical p=0.0011 at 30.0 um), progression Spearman rho=0.64"
### EMT (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD22, MRC1, DPP4, CD247, CD4 with intrinsic PTPRC_ligand_receptor_target_gene_GP activation.)
- **Quote** [Fixture:nc_02_hbc_ptprc_lrt_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.94 (empirical p=0.0011 at 30.0 um), progression Spearman rho=0.64"

#### 3. Gene Programme: PTPRC_ligand_receptor_target_gene_GP (`ligand_receptor_target_gene_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| PTPRC | `ENSG00000081237` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41211807 |
| CD22 | `ENSG00000012124` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:41211807 |
| MRC1 | `ENSG00000260314` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PTPRC |
| DPP4 | `ENSG00000197635` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PTPRC |
| CD247 | `ENSG00000198821` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PTPRC |
| CD4 | `ENSG00000010610` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PTPRC |
| A2M | `ENSG00000175899` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ADAM17 | `ENSG00000151694` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ADM | `ENSG00000148926` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| AIM2 | `ENSG00000163568` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ALDOC | `ENSG00000109107` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ANKRD1 | `ENSG00000148677` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| APP | `ENSG00000142192` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000142192 |
| ARL4C | `ENSG00000188042` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ARRDC3 | `ENSG00000113369` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ASNS | `ENSG00000070669` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ASS1 | `ENSG00000130707` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| ATF3 | `ENSG00000162772` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BATF | `ENSG00000156127` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BAX | `ENSG00000087088` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BCL2 | `ENSG00000171791` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BCL2L1 | `ENSG00000171552` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BCL3 | `ENSG00000069399` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BCL6 | `ENSG00000113916` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BDNF | `ENSG00000176697` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BHLHE40 | `ENSG00000134107` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BIRC3 | `ENSG00000023445` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BIRC5 | `ENSG00000089685` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BRCA1 | `ENSG00000012048` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |
| BST2 | `ENSG00000130303` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821 |

##### 4. Gene-Level Verified Verbatim Quotes
- **PTPRC** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41211807, verified=True] "Siglec-2, or CD22, has been extensively characterized as a co-receptor for the B cell receptor (BCR) and is critical for the prevention of self-reactive B cell responses through its recognition of α2,6-linked sialic acids."
- **CD22** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:41211807, verified=True] "Siglec-2, or CD22, has been extensively characterized as a co-receptor for the B cell receptor (BCR) and is critical for the prevention of self-reactive B cell responses through its recognition of α2,6-linked sialic acids."
- **MRC1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PTPRC, verified=True] "PTPRC	CD22	ligand_to_receptor	False	False	10"
- **DPP4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PTPRC, verified=True] "PTPRC	CD22	ligand_to_receptor	False	False	10"
- **CD247** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PTPRC, verified=True] "PTPRC	CD22	ligand_to_receptor	False	False	10"
- **CD4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PTPRC, verified=True] "PTPRC	CD22	ligand_to_receptor	False	False	10"
- **A2M** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ADAM17** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ADM** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **AIM2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ALDOC** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ANKRD1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **APP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000142192, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Approved Drug, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; OC [Advanced Clinical]; clinical candidates n=13"
- **ARL4C** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ARRDC3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ASNS** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ASS1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **ATF3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BATF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BAX** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BCL2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BCL2L1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BCL3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BCL6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BDNF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BHLHE40** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BIRC3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BIRC5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BRCA1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
- **BST2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000081237+ENSG00000260314+ENSG00000198821, verified=True] "tractability SM [High-Quality Ligand, Med-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_02_hbc_ptprc_lrt_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.94 (empirical p=0.0011 at 30.0 um), progression Spearman rho=0.64"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (30 genes)**: PTPRC, CD22, MRC1, DPP4, CD247, CD4, A2M, ADAM17, ADM, AIM2, ALDOC, ANKRD1, APP, ARL4C, ARRDC3, ASNS, ASS1, ATF3, BATF, BAX, BCL2, BCL2L1, BCL3, BCL6, BDNF, BHLHE40, BIRC3, BIRC5, BRCA1, BST2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:41211807] (verified=True): "Siglec-2, or CD22, has been extensively characterized as a co-receptor for the B cell receptor (BCR) and is critical for the prevention of self-reactive B cell responses through its recognition of α2,6-linked sialic acids."
- [PMID:36305631] (verified=True): "We found that IGHA1_B plays a coordinated role in T cell recruitment through the CD22‐PTPRC/CD45 signalling axis (Figure S4D)."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:41211807, verified=True): Tier 1 adversarial triage signal (2025): Ablation of CD22 induces a pro-inflammatory transcriptome shift and endocytic deficits in M2-like macrophages. Quote: "Siglec-2, or CD22, has been extensively characterized as a co-receptor for the B cell receptor (BCR) and is critical for the prevention of self-reactive B cell responses through its recognition of α2,6-linked sialic acids."
- **[MAJOR] clinical_safety_efficacy** (PMID:36305631, verified=True): Tier 1 adversarial triage signal (2022): Characterization of the tumour microenvironment phenotypes in malignant tissues and pleural effusion from advanced osteoblastic osteosarcoma patients. Quote: "We found that IGHA1_B plays a coordinated role in T cell recruitment through the CD22‐PTPRC/CD45 signalling axis (Figure S4D)."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `1`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 3, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
