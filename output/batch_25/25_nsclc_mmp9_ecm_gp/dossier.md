# NicheCompass Mechanistic Target Discovery Dossier: MMP9_ligand_receptor_target_gene_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `1553b5e53386f2065150dd1770c515b2f525caaed09a217f5419605e3e31564a`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Neutrophil` -> `MMP9 / ITGAM, RECK, CD44, ITGB2, EPHB2, LRP1, IFNAR1, TLR9, DDR1` -> `Fibroblast` -> `MMP9_ligand_receptor_target_gene_GP`

## 1. Niche Level
### 8- Stroma (`nanostring_cosmx_human_nsclc_8_stroma`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_25_nsclc_mmp9_ecm_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.96 (empirical p=0.0013 at 30.0 um), progression Spearman rho=0.64"
- [PMC13865566] (verified=True): "(E–F) Correlations between EV‐associated MMP9 and circulating CD11b+ cells as well as dendritic cells (DC)."
- [PMID:41824427] (verified=True): "ITGAM (CD11b) is an important myeloid integrin predominantly expressed on macrophages and monocytes, where it participates in adhesion, phagocytosis, inflammatory regulation, and innate immune responses [23,24]."

## 2. Cell Types in Niche
### Neutrophil (`CL:0000775`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (MMP9) adjacent to Fibroblast.)
- **Quote** [Fixture:nc_25_nsclc_mmp9_ecm_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.96 (empirical p=0.0013 at 30.0 um), progression Spearman rho=0.64"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing ITGAM, RECK, CD44, ITGB2, EPHB2, LRP1, IFNAR1, TLR9, DDR1 with intrinsic MMP9_ligand_receptor_target_gene_GP activation.)
- **Quote** [Fixture:nc_25_nsclc_mmp9_ecm_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.96 (empirical p=0.0013 at 30.0 um), progression Spearman rho=0.64"

#### 3. Gene Programme: MMP9_ligand_receptor_target_gene_GP (`ligand_receptor_target_gene_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 2 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| MMP9 | `ENSG00000100985` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMC13865566 |
| ITGAM | `ENSG00000169896` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMC13865566 |
| RECK | `ENSG00000122707` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| CD44 | `ENSG00000026508` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| ITGB2 | `ENSG00000160255` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| EPHB2 | `ENSG00000133216` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| LRP1 | `ENSG00000123384` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| IFNAR1 | `ENSG00000142166` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| TLR9 | `ENSG00000239732` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| DDR1 | `ENSG00000204580` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/MMP9 |
| ABCA1 | `ENSG00000165029` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| ABCB1 | `ENSG00000085563` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| ADM | `ENSG00000148926` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| AGT | `ENSG00000135744` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| AKT1 | `ENSG00000142208` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000142208 |
| ANKRD1 | `ENSG00000148677` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| APP | `ENSG00000142192` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000142192 |
| AR | `ENSG00000169083` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000169083 |
| ARID5B | `ENSG00000150347` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| ASS1 | `ENSG00000130707` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| ATF3 | `ENSG00000162772` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| ATG5 | `ENSG00000057663` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BAX | `ENSG00000087088` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BBC3 | `ENSG00000105327` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BCL2 | `ENSG00000171791` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BCL2L1 | `ENSG00000171552` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BCL2L11 | `ENSG00000153094` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BCL3 | `ENSG00000069399` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BCL6 | `ENSG00000113916` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BDNF | `ENSG00000176697` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BECN1 | `ENSG00000126581` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BEVI | `` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | Fixture:nc_25_nsclc_mmp9_ecm_gp_v2 |
| BHLHE40 | `ENSG00000134107` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |
| BIRC2 | `ENSG00000110330` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707 |

##### 4. Gene-Level Verified Verbatim Quotes
- **MMP9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMC13865566, verified=True] "(E–F) Correlations between EV‐associated MMP9 and circulating CD11b+ cells as well as dendritic cells (DC)."
- **ITGAM** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMC13865566, verified=True] "(E–F) Correlations between EV‐associated MMP9 and circulating CD11b+ cells as well as dendritic cells (DC)."
- **RECK** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **CD44** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **ITGB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **EPHB2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **LRP1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **IFNAR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **TLR9** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **DDR1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/MMP9, verified=True] "MMP9	RECK	ligand_to_receptor	False	False	3"
- **ABCA1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **ABCB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **ADM** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **AGT** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **AKT1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000142208, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [UniProt loc high conf, GO CC high conf]; PR [Literature, UniProt Ubiquitination, Database Ubiquitination, Half-life Data, Small Molecule Binder]; clinical candidates n=15"
- **ANKRD1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **APP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000142192, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Approved Drug, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; OC [Advanced Clinical]; clinical candidates n=13"
- **AR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000169083, verified=True] "tractability SM [Approved Drug, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [GO CC med conf]; PR [Advanced Clinical, Literature, UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; clinical candidates n=40"
- **ARID5B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **ASS1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **ATF3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **ATG5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BAX** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BBC3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BCL2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BCL2L1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BCL2L11** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BCL3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BCL6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BDNF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BECN1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BEVI** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [Fixture:nc_25_nsclc_mmp9_ecm_gp_v2, verified=True] "receiver-intrinsic Niche-DE effect=0.96 (empirical p=0.0013 at 30.0 um), progression Spearman rho=0.64"
- **BHLHE40** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
- **BIRC2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000100985+ENSG00000169896+ENSG00000122707, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [Half-life Data, Small Molecule Binder]"
### Endothelial (`CL:0000115`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_25_nsclc_mmp9_ecm_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=0.96 (empirical p=0.0013 at 30.0 um), progression Spearman rho=0.64"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (34 genes)**: MMP9, ITGAM, RECK, CD44, ITGB2, EPHB2, LRP1, IFNAR1, TLR9, DDR1, ABCA1, ABCB1, ADM, AGT, AKT1, ANKRD1, APP, AR, ARID5B, ASS1, ATF3, ATG5, BAX, BBC3, BCL2, BCL2L1, BCL2L11, BCL3, BCL6, BDNF, BECN1, BEVI, BHLHE40, BIRC2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMC13865566] (verified=True): "(E–F) Correlations between EV‐associated MMP9 and circulating CD11b+ cells as well as dendritic cells (DC)."
- [PMID:41824427] (verified=True): "ITGAM (CD11b) is an important myeloid integrin predominantly expressed on macrophages and monocytes, where it participates in adhesion, phagocytosis, inflammatory regulation, and innate immune responses [23,24]."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMC13865566, verified=True): Tier 1 adversarial triage signal (2026): Multiplex Extracellular Vesicle Proteomic Profiling Identifies Plasma EV‐Associated MMP9 as a Candidate Prognostic Biomarker for NSCLC Immunotherapy:  Quote: "(E–F) Correlations between EV‐associated MMP9 and circulating CD11b+ cells as well as dendritic cells (DC)."
- **[MAJOR] clinical_safety_efficacy** (PMID:41824427, verified=True): Tier 1 adversarial triage signal (2026): Elucidating the mechanistic association of xylene inducing non-small cell lung cancer through network toxicology and molecular docking analysis. Quote: "ITGAM (CD11b) is an important myeloid integrin predominantly expressed on macrophages and monocytes, where it participates in adhesion, phagocytosis, inflammatory regulation, and innate immune responses [23,24]."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 2, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 2 < 4']}`
