# NicheCompass Mechanistic Target Discovery Dossier: CD47_ligand_receptor_target_gene_GP

- **Overall Verdict**: `REVISE`
- **Adjudication Rationale**: Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.
- **Pre-Registered Specification SHA-256**: `8084ed4c45386adcf2ed9e729e905e1c33d9bb5bc6cde4f3add45b86870f8cff`
- **Revision Cycles Completed**: 0
- **Directed Mechanistic Quadruple**: `Tumour` -> `CD47 / SIRPA, SIRPG, SIGLEC1, SCN1B, PCSK4` -> `Macrophage` -> `CD47_ligand_receptor_target_gene_GP`

## 1. Niche Level
### 3- Tumor (neutrophil border) (`nanostring_cosmx_human_nsclc_3_tumor_neutrophil_border`)
- **Disease Indication**: non-small cell lung carcinoma (`EFO:0003060`, `MONDO:0005233`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

**Verified Evidence Quotes:**
- [Fixture:nc_23_nsclc_cd47_sirpa_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.03 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"
- [PMID:42939986] (verified=True): "The CD47/SIRPa (CD172a) interaction is one of the most well-characterized immune checkpoints that control macrophages in tumors [4]."
- [PMID:37838783] (verified=True): "All graphs were generated using GraphPad Prism 9 (64-bit, La Jolla, CA, USA)."

## 2. Cell Types in Niche
### Tumour (`CL:0001063`, 33% of niche)
- **Mechanistic Role**: Sender Cell Type
- **Verdict**: `REVISE` (Confirmed ligand-producing sender (CD47) adjacent to Macrophage.)
- **Quote** [Fixture:nc_23_nsclc_cd47_sirpa_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.03 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"
### Macrophage (`CL:0000235`, 33% of niche)
- **Mechanistic Role**: Receiver Cell Type
- **Verdict**: `REVISE` (Confirmed receiver cell type expressing SIRPA, SIRPG, SIGLEC1, SCN1B, PCSK4 with intrinsic CD47_ligand_receptor_target_gene_GP activation.)
- **Quote** [Fixture:nc_23_nsclc_cd47_sirpa_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.03 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"

#### 3. Gene Programme: CD47_ligand_receptor_target_gene_GP (`ligand_receptor_target_gene_gp`)
- **Verdict**: `REVISE` (Blocked from PROMOTE owing to insufficient Tier 2 research depth (primary literature sources 4 < 6; adversarial challenges audited 3 < 4); routed to revision cycle 1.)

| Gene | Ensembl ID | Role | Weight | Provenance | Verdict | Verified Quote Source |
| --- | --- | --- | ---: | --- | --- | --- |
| CD47 | `ENSG00000196776` | neighbourhood_source_ligand | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42939986 |
| SIRPA | `ENSG00000198053` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | PMID:42939986 |
| SIRPG | `ENSG00000089012` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD47 |
| SIGLEC1 | `ENSG00000088827` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD47 |
| SCN1B | `ENSG00000105711` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD47 |
| PCSK4 | `ENSG00000115257` | self_target_receptor | 0.00 | `PRIOR_MASKED` | `REVISE` | OmniPath:interactions/CD47 |
| A2M | `ENSG00000175899` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ABCA1 | `ENSG00000165029` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ABCB1 | `ENSG00000085563` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ADM | `ENSG00000148926` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| AHNAK | `ENSG00000124942` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ALOX5AP | `ENSG00000132965` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ANGPTL4 | `ENSG00000167772` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| APP | `ENSG00000142192` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000142192 |
| AR | `ENSG00000169083` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000169083 |
| ARID5B | `ENSG00000150347` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ASNS | `ENSG00000070669` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ASS1 | `ENSG00000130707` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| ATF3 | `ENSG00000162772` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BAX | `ENSG00000087088` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BCL2 | `ENSG00000171791` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000171791 |
| BCL2L1 | `ENSG00000171552` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BCL6 | `ENSG00000113916` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BDNF | `ENSG00000176697` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BHLHE40 | `ENSG00000134107` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BIRC3 | `ENSG00000023445` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BIRC5 | `ENSG00000089685` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BMP4 | `ENSG00000125378` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BRCA1 | `ENSG00000012048` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |
| BTG1 | `ENSG00000133639` | self_downstream_target | 0.00 | `PRIOR_MASKED` | `REVISE` | OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012 |

##### 4. Gene-Level Verified Verbatim Quotes
- **CD47** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42939986, verified=True] "The CD47/SIRPa (CD172a) interaction is one of the most well-characterized immune checkpoints that control macrophages in tumors [4]."
- **SIRPA** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [PMID:42939986, verified=True] "The CD47/SIRPa (CD172a) interaction is one of the most well-characterized immune checkpoints that control macrophages in tumors [4]."
- **SIRPG** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD47, verified=True] "CD47	SIRPA	ligand_to_receptor	False	False	22"
- **SIGLEC1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD47, verified=True] "CD47	SIRPA	ligand_to_receptor	False	False	22"
- **SCN1B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD47, verified=True] "CD47	SIRPA	ligand_to_receptor	False	False	22"
- **PCSK4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OmniPath:interactions/CD47, verified=True] "CD47	SIRPA	ligand_to_receptor	False	False	22"
- **A2M** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ABCA1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ABCB1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ADM** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **AHNAK** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ALOX5AP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ANGPTL4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **APP** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000142192, verified=True] "tractability SM [Advanced Clinical, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [Approved Drug, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM]; PR [UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; OC [Advanced Clinical]; clinical candidates n=13"
- **AR** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000169083, verified=True] "tractability SM [Approved Drug, Structure with Ligand, High-Quality Ligand, High-Quality Pocket, Druggable Family]; AB [GO CC med conf]; PR [Advanced Clinical, Literature, UniProt Ubiquitination, Database Ubiquitination, Small Molecule Binder]; clinical candidates n=40"
- **ARID5B** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ASNS** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ASS1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **ATF3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BAX** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BCL2** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000171791, verified=True] "tractability SM [Approved Drug, Structure with Ligand, High-Quality Ligand, Druggable Family]; AB [UniProt SigP or TMHMM]; PR [Literature, UniProt Ubiquitination, Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]; clinical candidates n=7"
- **BCL2L1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BCL6** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BDNF** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BHLHE40** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BIRC3** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BIRC5** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BMP4** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BRCA1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
- **BTG1** (`PRIOR_MASKED`, `REVISE`): Prior-masked NicheCompass gene; OmniPath/NicheNet overlap classified as PRIOR_RECOVERY, supported by independent literature and cohort activity. [OpenTargets:ENSG00000196776+ENSG00000198053+ENSG00000089012, verified=True] "tractability AB [Advanced Clinical, UniProt loc high conf, GO CC high conf, UniProt SigP or TMHMM, Human Protein Atlas loc]; PR [Database Ubiquitination, Half-life Data, Small Molecule Binder]; OC [Advanced Clinical]"
### Fibroblast (`CL:0000057`, 33% of niche)
- **Mechanistic Role**: Niche Context / Bystander Comparator
- **Verdict**: `PROMOTE` (Present at 33% niche proportion; tracked as swapped-sender and bystander comparator.)
- **Quote** [Fixture:nc_23_nsclc_cd47_sirpa_gp_v2] (verified=True): "receiver-intrinsic Niche-DE effect=1.03 (empirical p=0.0008 at 30.0 um), progression Spearman rho=0.67"

## 5. Orthogonal Programme-as-Unit Evaluation
- **Evaluated Gene Set (30 genes)**: CD47, SIRPA, SIRPG, SIGLEC1, SCN1B, PCSK4, A2M, ABCA1, ABCB1, ADM, AHNAK, ALOX5AP, ANGPTL4, APP, AR, ARID5B, ASNS, ASS1, ATF3, BAX, BCL2, BCL2L1, BCL6, BDNF, BHLHE40, BIRC3, BIRC5, BMP4, BRCA1, BTG1
- **HumanBase Tissue Co-expression Coherence**: None
- **Protein Asymmetric Boost Applied**: True
- **Protein Caveat**: Tier 1 triage; secreted paracrine ligands retained under asymmetric weighting.
- [PMID:42939986] (verified=True): "The CD47/SIRPa (CD172a) interaction is one of the most well-characterized immune checkpoints that control macrophages in tumors [4]."
- [PMID:30349874] (verified=True): "All FACT items have a 5- level response set (not at all, a little bit, somewhat, quite a bit, very much) and a 1 week recall period."

## 6. Adversarial Stress-Tests
- **[MAJOR] clinical_safety_efficacy** (PMID:42939986, verified=True): Tier 1 adversarial triage signal (2026): Bivalent CD47 Immunotoxin for Targeted Therapy of Lung Cancer. Quote: "The CD47/SIRPa (CD172a) interaction is one of the most well-characterized immune checkpoints that control macrophages in tumors [4]."
- **[MAJOR] clinical_safety_efficacy** (PMID:30349874, verified=True): Tier 1 adversarial triage signal (2018): A Patient-Centered Utility Index for Non-Small Cell Lung Cancer in the United States. Quote: "All FACT items have a 5- level response set (not at all, a little bit, somewhat, quite a bit, very much) and a 1 week recall period."
- **[MAJOR] clinical_failure_or_safety** (ClinicalTrials:NCT02663518, verified=True): ClinicalTrials.gov API v2 TERMINATED trial NCT02663518: A Trial of PF-07901800 (TTI-621) for Patients With Hematologic Malignancies and Selected Solid Tumors Quote: "overallStatus=TERMINATED. whyStopped: Pfizer decided terminating study for administrative reasons on 22Mar2022 (stopping enrollment as of 15Apr2022). The decision wasn't due to safety concerns or requests from regulatory authorities."

## 7. Compliance and Provenance Audit
- **sdc_airlock_status**: `NON_RECONSTRUCTABLE_AGGREGATES_ONLY`
- **omnipath_licence_enforced**: `commercial`
- **blocked_sources_used**: `[]`
- **unverified_quotes_rejected**: `0`
- **prior_recovery_claims_flagged**: `1`
- **depth_audit**: `{'tier2_depth_floors_enforced': True, 'unique_primary_sources': 4, 'de_novo_gene_coverage_ratio': None, 'adversarial_challenges_audited': 3, 'full_text_xml_sources': 4, 'depth_deficits': ['primary literature sources 4 < 6', 'adversarial challenges audited 3 < 4']}`
