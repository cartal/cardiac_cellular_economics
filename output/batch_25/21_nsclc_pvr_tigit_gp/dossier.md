# NicheCompass Mechanistic Target Discovery Dossier: PVR_ligand_receptor_target_gene_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `2495b02e58583c80cb7d16d5d37b2fd14d04da5b079540b78a103e9e4c3ccdd4`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Tumour` -> `PVR / CD226, TIGIT, CD96, PVRIG, NECTIN3, KIR2DL5A, NECTIN4` -> `CD8+T` -> `PVR_ligand_receptor_target_gene_GP`

## 1. Niche Level
### 5- Infiltrated tumor (`nanostring_cosmx_human_nsclc_5_infiltrated_tumor`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_21_nsclc_pvr_tigit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.00 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"
- [PMID:43113308] (verified=True): "CD226 competes with TIGIT for CD155 binding and is frequently downregulated in non-small cell lung cancer (NSCLC).9 Preclinical data show minimal benefit from TIGIT inhibition when CD226 is defective."
- [PMID:35008385] (verified=True): "TIGIT competes with the immune activator CD226 (DNAM-1) molecule for the same ligands: CD155 (PVR) and CD112 (Nectin-2 or PVRL2)."

## 2. Cell Types in Niche
### Tumour (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (PVR) adjacent to CD8+T.)
- **Quote** [Fixture:nc_21_nsclc_pvr_tigit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.00 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"
### CD8+T (`CL:0000625`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing CD226, TIGIT, CD96, PVRIG, NECTIN3, KIR2DL5A, NECTIN4 with intrinsic PVR_ligand_receptor_target_gene_GP activation.)
- **Quote** [Fixture:nc_21_nsclc_pvr_tigit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.00 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"

#### 3. Gene Programme: PVR_ligand_receptor_target_gene_GP (`ligand_receptor_target_gene_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| PVR | `ENSG00000073008` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:43113308 |
| CD226 | `ENSG00000150637` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:43113308 |
| TIGIT | `ENSG00000181847` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| CD96 | `ENSG00000153283` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| PVRIG | `ENSG00000213413` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| NECTIN3 | `ENSG00000177707` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| KIR2DL5A | `` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| NECTIN4 | `ENSG00000143217` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/PVR |
| A2M | `ENSG00000175899` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| ADM | `ENSG00000148926` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| AHNAK | `ENSG00000124942` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| ANKRD1 | `ENSG00000148677` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| APP | `ENSG00000142192` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000142192 |
| AR | `ENSG00000169083` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000169083 |
| ARID5B | `ENSG00000150347` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| ASS1 | `ENSG00000130707` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| ATF3 | `ENSG00000162772` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BAMBI | `ENSG00000095739` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BAX | `ENSG00000087088` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BCL2 | `ENSG00000171791` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BCL2L1 | `ENSG00000171552` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BCL2L11 | `ENSG00000153094` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BCL3 | `ENSG00000069399` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BCL6 | `ENSG00000113916` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BDNF | `ENSG00000176697` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BHLHE40 | `ENSG00000134107` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BIRC3 | `ENSG00000023445` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BIRC5 | `ENSG00000089685` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BMP4 | `ENSG00000125378` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BRCA1 | `ENSG00000012048` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BTG1 | `ENSG00000133639` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |
| BTG2 | `ENSG00000159388` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283 |

##### 4. Gene-Level Verified Verbatim Quotes
- **PVR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:43113308, verified=True] "CD226 competes with TIGIT for CD155 binding and is frequently downregulated in non-small cell lung cancer (NSCLC).9 Preclinical data show minimal benefit from TIGIT inhibition when CD226 is defective."
- **CD226** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:43113308, verified=True] "CD226 competes with TIGIT for CD155 binding and is frequently downregulated in non-small cell lung cancer (NSCLC).9 Preclinical data show minimal benefit from TIGIT inhibition when CD226 is defective."
- **TIGIT** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **CD96** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **PVRIG** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **NECTIN3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **KIR2DL5A** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **NECTIN4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/PVR, verified=True] "PVR	CD226	ligand_to_receptor	True	False	14"
- **A2M** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **ADM** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **AHNAK** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **ANKRD1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **APP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000142192, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Approved Drug, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; OC [Advanced Clinical]; clinical candidates n=13"
- **AR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000169083, verified=True] "tractability SM [Approved Drug, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [GO CC med conf]; PR [Advanced Clinical, Literature, UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; clinical candidates n=40"
- **ARID5B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **ASS1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **ATF3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BAMBI** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BAX** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BCL2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BCL2L1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BCL2L11** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BCL3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BCL6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BDNF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BHLHE40** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BIRC3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BIRC5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BMP4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BRCA1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BTG1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
- **BTG2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000073008+ENSG00000150637+ENSG00000153283, verified=True] "tractability SM [Structure with Ligand, Med-Quality Pocket]; AB [GO CC high conf, UniProt loc med conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data]"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_21_nsclc_pvr_tigit_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.00 (empirical p=0.0009 at 30.0 um), progression Spearman rho=0.66"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (32 genes)**: PVR, CD226, TIGIT, CD96, PVRIG, NECTIN3, KIR2DL5A, NECTIN4, A2M, ADM, AHNAK, ANKRD1, APP, AR, ARID5B, ASS1, ATF3, BAMBI, BAX, BCL2, BCL2L1, BCL2L11, BCL3, BCL6, BDNF, BHLHE40, BIRC3, BIRC5, BMP4, BRCA1, BTG1, BTG2
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:35008385] (verified=True): "TIGIT competes with the immune activator CD226 (DNAM-1) molecule for the same ligands: CD155 (PVR) and CD112 (Nectin-2 or PVRL2)."
- [PMID:37261087] (verified=True): "Previous research has established that human TIGIT interacts with PVR (also known as CD155 or Necl-5), Nectin-2 (CD1112 or PVRL2), Nectin-3 (CD113 or PVRL3), and Nectin-4 (CD113 or PVRL4)8."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:35008385, verified=True): Tier 1 adversarial triage signal (2022): High Plus Low Dose Radiation Strategy in Combination with TIGIT and PD1 Blockade to Promote Systemic Antitumor Responses. Quote: "TIGIT competes with the immune activator CD226 (DNAM-1) molecule for the same ligands: CD155 (PVR) and CD112 (Nectin-2 or PVRL2)."
- **[MAJOR] clinical_safety_efficacy** (PMID:37261087, verified=True): Tier 1 adversarial triage signal (2023): Studying TIGIT activity against tumors through the generation of knockout mice. Quote: "Previous research has established that human TIGIT interacts with PVR (also known as CD155 or Necl-5), Nectin-2 (CD1112 or PVRL2), Nectin-3 (CD113 or PVRL3), and Nectin-4 (CD113 or PVRL4)8."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04746924, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04746924: A Study of Ociperlimab With Tislelizumab Compared to Pembrolizumab in Participants With Untreated Lung Cancer Quote: "overallStatus=TERMINATED. whyStopped: This decision was conducted by the sponsor based on lack of efficacy and not driven by safety concerns."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT04585815, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT04585815: Study of Immunotherapy (Sasanlimab) in Combination With Targeted Therapies in People With Advanced Non-small Cell Lung Cancer (NSCLC) (Landscape 1011 Study) Quote: "overallStatus=TERMINATED. whyStopped: Study was terminated due to portfolio re-prioritization and strategic considerations. The decision was not based on any safety concerns and/or regulatory interactions"
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT05757492, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT05757492: Study to Evaluate Safety and PK of CHS-006 in Combination With Toripalimab in Patients With Advanced Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: The study was terminated for strategic reasons (not for safety concerns)"

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `2`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 5, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6']}`
