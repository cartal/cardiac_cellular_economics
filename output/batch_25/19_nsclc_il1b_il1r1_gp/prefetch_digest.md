# Prefetch digest: 19_nsclc_il1b_il1r1_gp
Spec SHA-256 8808e5d00b98a64a. Niche 6- Tumor-infiltrating neutrophils; Neutrophil to Fibroblast; ligands IL1B; receptors ADRB2, IL12RB2, IL1R1, IL1R2, IL1RAP, JAK2, TYK2.
Open prefetch.json only for a record this digest points at.

## Curated edges (all PRIOR_RECOVERY: they restate the prior mask)
- OmniPath IL1B -> IL1R2 (ligand_to_receptor, sign +, curation 22, refs LRdb:8332913, HINT:1833184, InnateDB:20802483)
- OmniPath IL1B -> IL1R1 (ligand_to_receptor, sign +, curation 30, refs HINT:22426547, Lit-BM-17:9062193, InnateDB:8142597)
- OmniPath IL1B -> IL1RAP (ligand_to_receptor, sign +, curation 12, refs HINT:22426547, HINT:20802483, HPRD:9820540)
- OmniPath IL1B -> IL1R1_IL1RAP (ligand_to_receptor, sign +, curation 5, refs ICELLNET:20959797, Cellinker:9820540, ICELLNET:24332029)
- OmniPath IL1B -> IL1R2_IL1RAP (ligand_to_receptor, sign ?, curation 2, refs ICELLNET:20959797, ICELLNET:24332029)
- OmniPath IL1B -> ADRB2 (ligand_to_receptor, sign ?, curation 3, refs HPRD:11238007, LRdb:11238007, CellTalkDB:11238007)
- OmniPath IL1B -> IL1B_IL1R1_IL1RAP (ligand_to_receptor, sign ?, curation 0, refs )
- OmniPath IL1B -> IL1B_IL1R2_IL1RAP (ligand_to_receptor, sign ?, curation 0, refs )
- OmniPath IL1B -> JAK2 (ligand_to_receptor, sign +, curation 6, refs ProtMapper:7594594, ProtMapper:10198225, ProtMapper:8943050)
- OmniPath IL1B -> IL12RB2 (ligand_to_receptor, sign +, curation 6, refs ProtMapper:7594594, ProtMapper:10198225, ProtMapper:8943050)
- OmniPath IL1B -> TYK2 (ligand_to_receptor, sign +, curation 6, refs ProtMapper:7594594, ProtMapper:10198225, ProtMapper:8943050)
- SIGNOR SIGNOR-38302 IL1B -> IL1R2: down-regulates [BTO:0000876], PMID 8332913
- SIGNOR SIGNOR-58122 IL1B -> IL1R1: up-regulates, PMID 9625767
- SIGNOR SIGNOR-61744 IL1B -> IL1RAP: up-regulates, PMID 9820540
- SIGNOR SIGNOR-249511 IL1B -> IL1R1: up-regulates activity [BTO:0000801], PMID 24166242
- SIGNOR SIGNOR-251981 IL1R1 -> IL1RAP: up-regulates activity [BTO:0000007], PMID 10854325
- SIGNOR SIGNOR-97396 IL1RAP -> IL1R1: up-regulates, PMID 12530978
- SIGNOR SIGNOR-236298 JAK2 -> JAK2: up-regulates [BTO:0000007], PMID 20304997
- SIGNOR SIGNOR-236502 JAK2 -> JAK2: down-regulates [BTO:0000007], PMID 19364823
- SIGNOR SIGNOR-251359 JAK2 -> JAK2: down-regulates activity [BTO:0000007], PMID 15143187
- SIGNOR SIGNOR-236506 JAK2 -> JAK2: up-regulates [BTO:0000007], PMID 15143187
- SIGNOR SIGNOR-235885 JAK2 -> JAK2: up-regulates activity [BTO:0000007], PMID 19364823
- SIGNOR SIGNOR-251356 JAK2 -> JAK2: up-regulates activity [BTO:0000007], PMID 15143187
- SIGNOR SIGNOR-236290 JAK2 -> JAK2: up-regulates [BTO:0000007], PMID 20304997
- SIGNOR SIGNOR-251358 JAK2 -> JAK2: unknown, PMID 9111318
- SIGNOR SIGNOR-236294 JAK2 -> JAK2: up-regulates activity [BTO:0000007], PMID 20304997
- SIGNOR SIGNOR-235910 JAK2 -> JAK2: up-regulates activity [BTO:0000007], PMID 15121872
- SIGNOR SIGNOR-251360 JAK2 -> JAK2: up-regulates activity [BTO:0000298], PMID 17027227
- SIGNOR SIGNOR-176054 JAK2 -> JAK2: down-regulates activity, PMID 21841788
- SIGNOR SIGNOR-251357 JAK2 -> JAK2: up-regulates activity, PMID 9111318
- SIGNOR SIGNOR-176058 JAK2 -> JAK2: down-regulates activity, PMID 21841788
- SIGNOR SIGNOR-43092 TYK2 -> TYK2: up-regulates activity [BTO:0000452], PMID 8702790
- SIGNOR SIGNOR-43088 TYK2 -> TYK2: up-regulates activity [BTO:0000452], PMID 8702790

## Tractability and clinical precedence (Open Targets)
- IL1B: SM Structure with Ligand,High-Quality Ligand; AB Approved Drug,UniProt loc high conf; 5 clinical candidates, 1 in non-small cell lung cancer (CANAKINUMAB); safety: drug toxicities, peptic ulcer, weight gain
- ADRB2: SM Approved Drug,Structure with Ligand; AB UniProt loc high conf,GO CC high conf; 96 clinical candidates, 2 in non-small cell lung cancer (FORMOTEROL FUMARATE, VILANTEROL); safety: Promotion, mesovarian leiomyomas, bradycardia, bronchodilation, bronchospasm
- IL12RB2: SM none; AB GO CC high conf,UniProt SigP or TMHMM; 0 clinical candidates, 0 in non-small cell lung cancer (); safety: no liability records (absence of records, not clearance)
- IL1R1: SM High-Quality Ligand; AB Advanced Clinical,UniProt loc high conf; 3 clinical candidates, 1 in non-small cell lung cancer (ANAKINRA); safety: no liability records (absence of records, not clearance)
- IL1R2: SM none; AB UniProt loc high conf,GO CC high conf; 0 clinical candidates, 0 in non-small cell lung cancer (); safety: no liability records (absence of records, not clearance)
- IL1RAP: SM none; AB Approved Drug,GO CC high conf; 3 clinical candidates, 0 in non-small cell lung cancer (); safety: no liability records (absence of records, not clearance)
- JAK2: SM Approved Drug,Structure with Ligand; AB GO CC high conf,UniProt loc med conf; 31 clinical candidates, 8 in non-small cell lung cancer (AZD-1480, BARICITINIB, MOMELOTINIB, NEZULCITINIB, PACRITINIB, RUXOLITINIB); safety: heart disease, regulation of catalytic activity
- TYK2: SM Approved Drug,Structure with Ligand; AB GO CC high conf; 17 clinical candidates, 4 in non-small cell lung cancer (NEZULCITINIB, RUXOLITINIB, TOFACITINIB, UPADACITINIB); safety: no liability records (absence of records, not clearance)

## Terminated, withdrawn or suspended non-small cell lung cancer trials matched to a programme gene or its drugs
Many match a receptor through an established class of drug (for example HER2 therapy) and do not test this axis. Judge relevance; do not count them as evidence for or against by number.

## Primary-study candidates by era (title, PMID, open access)
### 2024_2026: 44 candidates
- PMID:41577803 PMC12920623 OA [IL1R1,IL1R2,IL1RAP] An integrated single-cell lung cancer atlas reveals distinct fibroblast phenotypes between adenocarcinoma and squamous c
- PMID:41417784 PMC12716744 OA [IL1R1,IL1R2] A novel prognostic model for lung squamous cell carcinoma based on multi-omics analysis and machine learning.
- PMID:42085932 PMC13157008 OA [IL1R1,IL1R2] TCF1+CD4+ T cells and microglia co-orchestrate tertiary lymphoid structures to enhance prognosis and immunotherapy in no
- PMID:41378711 PMC12951093 OA [IL1RAP] A Transcriptomic Analysis of Cancer-Stromal Interactome in Lung Cancer Xenograft Models.
- PMID:43161619 PMC13853644 OA [JAK2] Association of expression of mitotic spindle positioning protein with clinicopathologic features and postoperative progn
- PMID:42528570 PMC13414110 OA [ADRB2] Bioinformatics-based identification of glycolysis-related signatures associated with drug resistance and prognosis in lu
- PMID:41029793 PMC12482677 OA [TYK2] Brain metastasis-associated cancer fibroblasts drive tumor progression and therapeutic resistance through IL26 and CX3CL
- PMID:41811864 PMC12978463 OA [ADRB2] C1RL-AS1/microRNA-424-5p/adrenoceptor β2 axis: A novel regulatory mechanism in lung adenocarcinoma associated with immun
- PMID:42151497  -- [JAK2] CXCL2 is associated with IL-6/JAK2/STAT3 signaling and the immune microenvironment in lung squamous cell carcinoma.
- PMID:42530085 PMC13432865 OA [IL1B] Cancer associated fibroblast-T cell crosstalk promotes purinergic synthesis in non-small cell lung cancer (NSCLC).
- PMID:42623870 PMC13524508 OA [IL12RB2] Clostridium Butyricum and butyrate enhance PD-1 inhibitor therapy in non-small cell lung cancer by regulating the HDAC1/
- PMID:40797025 PMC12343932 OA [ADRB2] Deciphering functional landscape and clinical implications of enhancer RNAs in lung adenocarcinoma.
- PMID:42725405 PMC13586802 OA [JAK2] Effect of EZH2 regulation of the JAK2/STAT3 signaling pathway on proliferation and apoptosis in non‑small cell lung canc
- PMID:41869485 PMC13004000 OA [IL12RB2] Efficiency of Immunological Blood Biomarkers in Predicting Chemotherapy Response and Survival Outcome for Non-Targetable
- PMID:41594226 PMC12839716 OA [IL1B] FGF2 as a Potential Tumor Suppressor in Lung Adenocarcinoma.
- PMID:43075958  -- [JAK2] FanBei SanJie Capsule inhibits the JAK2/STAT3 pathway to regulate lipid synthesis for the treatment of non-small cell lu
- PMID:42958376 PMC13721247 OA [TYK2] Fibrinogen alpha chain is associated with response to immune checkpoint inhibitors in non-small cell lung cancer: a mult
- PMID:None PMC12601204 -- [IL1R2] IMMU-86. Dynamic Treg-myeloid crosstalk dictates glioblastoma progression
- PMID:41741906 PMC13038718 OA [IL1R1] Integrated ICD-based subtyping and prognostic model reveal KCNN4 as a novel therapeutic target in NSCLC.
- PMID:42469184 PMC13379369 OA [IL1R1] Interleukin-1α-Mediated Activation of TNF-α/NF-κB Signaling Confers Resistance to Osimertinib in EGFR-Mutant Non-Small-C
- PMID:42589378 PMC13467122 OA [IL1B] Landscape of Cell States and Multicellular Ecotypes in Non-Small Cell Lung Cancer.
- PMID:42057885 PMC13122755 OA [TYK2] Mechanism of action of alkaloids in &lt;i&gt;Fritillaria&lt;/i&gt;-induced autophagy and apoptosis in non-small cell lun
- PMID:42724375 PMC13559581 OA [IL1B] Midkine restrains T-cell mediated anti-tumor immunity by suppressing macrophage M1 polarization in lung adenocarcinoma.
- PMID:42092113 PMC13338245 OA [IL12RB2] Muscle loss and pentraxin-3 as predictors of immunotherapy outcomes in non-small cell lung cancer: a prospective study.
- PMID:41454327 PMC12860169 OA [TYK2] Network pharmacology analysis and in vitro experimental validation of liriodenine against non-small cell lung cancer.
### 2019_2023: 47 candidates
- PMID:37985999 PMC10658741 OA [IL1R1,IL1RAP] IL-1β mediates the induction of immune checkpoint regulators IDO1 and PD-L1 in lung adenocarcinoma cells.
- PMID:36552262 PMC9774707 OA [ADRB2] A Systems Biology and LASSO-Based Approach to Decipher the Transcriptome-Interactome Signature for Predicting Non-Small 
- PMID:37990309 PMC10664478 OA [ADRB2] A real-world study and network pharmacology analysis of EGFR-TKIs combined with ZLJT to delay drug resistance in advance
- PMID:37815661 PMC11797292 -- [JAK2] Alteration of serum bile acids in non-small cell lung cancer identified by a validated LC-MS/MS method.
- PMID:34967077 PMC8898732 OA [IL1R2] An aging-related signature predicts favorable outcome and immunogenicity in lung adenocarcinoma.
- PMID:35372081 PMC8971721 OA [IL1R2] Association of Polymorphisms in Inflammation Genes With the Prognosis of Advanced Non-Small Cell Lung Cancer Patients Re
- PMID:37898752 PMC10612243 OA [IL12RB2] CD28/PD1 co-expression: dual impact on CD8 + T cells in peripheral blood and tumor tissue, and its significance in NSCLC
- PMID:36591516 PMC9797958 OA [TYK2] Case report: Liquid biopsy, the sooner the better?
- PMID:38044943 PMC10690610 OA [IL1B] Cellular crosstalk of macrophages and therapeutic implications in non-small cell lung cancer revealed by integrative inf
- PMID:36999050 PMC10043753 OA [TYK2] Clinical relevance of RNA editing profiles in lung adenocarcinoma.
- PMID:35047409 PMC8761744 OA [JAK2] Comprehensive Analysis of Immune Implication and Prognostic Value of IFI44L in Non-Small Cell Lung Cancer.
- PMID:36171885 PMC9511574 OA [IL12RB2] Comprehensive analysis about prognostic and immunological role of WTAP in pan-cancer.
- PMID:36625357 PMC9834935 OA [IL1R2] Construction and Validation of a Novel Immune-Related Gene Pairs-Based Prognostic Model in Lung Adenocarcinoma.
- PMID:36865560 PMC9972222 OA [IL1R2] Construction of IL-1 signalling pathway correlation model in lung adenocarcinoma and association with immune microenviro
- PMID:35645820 PMC9130494 OA [IL1B] Deciphering the Effects and Mechanisms of Yi-Fei-San-Jie-pill on Non-Small Cell Lung Cancer With Integrating Network Tar
- PMID:35584864 PMC9119185 OA [IL1B] Deconvolution of malignant pleural effusions immune landscape unravels a novel macrophage signature associated with wors
- PMID:33284895 PMC7716130 -- [IL1R1] Differences in key genes in human alveolar macrophages between phenotypically normal smokers and nonsmokers: diagnostic 
- PMID:32102656 PMC7045575 OA [IL1RAP] Downregulation of hsa-microRNA-204-5p and identification of its potential regulatory network in non-small cell lung canc
- PMID:37069494 PMC10111667 OA [ADRB2] EZH2 as a prognostic-related biomarker in lung adenocarcinoma correlating with cell cycle and immune infiltrates.
- PMID:38102594 PMC10724919 OA [IL1R1] Establishment of a prognosis prediction model for lung squamous cell carcinoma related to PET/CT: basing on immunogenic 
- PMID:36059804 PMC9439898 OA [JAK2] Expression of Mucin Family Proteins in Non-Small-Cell Lung Cancer and its Role in Evaluation of Prognosis.
- PMID:34903842 PMC8980035 -- [IL1RAP] First-in-human phase 1 dose-escalation study of CAN04, a first-in-class interleukin-1 receptor accessory protein (IL1RAP
- PMID:37958349 PMC10650702 OA [IL1RAP] Flow Cytometric Analysis of Macrophages and Cytokines Profile in the Bronchoalveolar Lavage Fluid in Patients with Lung 
- PMID:38102678 PMC10724909 OA [TYK2] Genetic and observational associations of lung function with gastrointestinal tract diseases: pleiotropic and mendelian 
- PMID:32953510 PMC7481578 OA [TYK2] High integrin α3 expression is associated with poor prognosis in patients with non-small cell lung cancer.
### pre_2019: 45 candidates
- PMID:28359318 PMC5372268 OA [IL1R1,IL1R2] 24h-gene variation effect of combined bevacizumab/erlotinib in advanced non-squamous non-small cell lung cancer using ex
- PMID:28989534 PMC5620486 OA [JAK2,TYK2] Activation of Janus kinase 1 confers poor prognosis in patients with non-small cell lung cancer.
- PMID:29772705 PMC5983693 OA [IL1B,IL1R1] B-Myb Mediates Proliferation and Migration of Non-Small-Cell Lung Cancer via Suppressing IGFBP3.
- PMID:29200719 PMC5701397 OA [IL1RAP] Anti-cancer Effects of Polyphenolic Compounds in Epidermal Growth Factor Receptor Tyrosine Kinase Inhibitor-resistant No
- PMID:25250715 PMC4175467 OA [IL1R2] Association between gene expression profiles and clinical outcome of pemetrexed-based treatment in patients with advance
- PMID:27935865 PMC5386655 OA [IL1R2] Bronchial airway gene expression signatures in mouse lung squamous cell carcinoma and their modulation by cancer chemopr
- PMID:27446945 PMC4944087 OA [IL12RB2] Classification of Non-Small Cell Lung Cancer Using Significance Analysis of Microarray-Gene Set Reduction Algorithm.
- PMID:29062084 PMC5653836 OA [TYK2] Comparative Network Analysis of Patients with Non-Small Cell Lung Cancer and Smokers for Representing Potential Therapeu
- PMID:28930110  -- [IL1B] Cytokine single-nucleotide polymorphisms and risk of non-small-cell lung cancer.
- PMID:27230571 PMC4882747 OA [IL1RAP] Different dietary patterns and reduction of lung cancer risk: A large case-control study in the U.S.
- PMID:30287499 PMC6435557 OA [IL1R1] Effect of miR-495 on lower extremity deep vein thrombosis through the TLR4 signaling pathway by regulation of IL1R1.
- PMID:28515924 PMC5431311 -- [IL1RAP] Effect of serum interleukin-1 receptor antagonist level on survival of patients with non-small cell lung cancer.
- PMID:29440769 PMC5811447 OA [IL1B] Epithelial-mesenchymal transition (EMT) signature is inversely associated with T-cell infiltration in non-small cell lun
- PMID:25695486  -- [IL12RB2] Estrogen receptorβ2 regulates interlukin-12 receptorβ2 expression via p38 mitogen-activated protein kinase signaling and
- PMID:28977839 PMC5617399 OA [JAK2] Genetic defects of the IRF1-mediated major histocompatibility complex class I antigen presentation pathway occur prevale
- PMID:29642553 PMC6023530 OA [TYK2] Genomic Profiling on an Unselected Solid Tumor Population Reveals a Highly Mutated Wnt/β-Catenin Pathway Associated with
- PMID:29942094  -- [IL1R2] Global characterization of T cells in non-small-cell lung cancer by single-cell sequencing.
- PMID:26483173  -- [IL1R2] High-throughput alternative splicing detection using dually constrained correspondence analysis (DCCA).
- PMID:30008938 PMC6036325 OA [ADRB2] Hub genes and key pathways of non-small lung cancer identified using bioinformatics.
- PMID:28881680 PMC5584281 OA [ADRB2] Identification of dysregulated long non-coding RNAs/microRNAs/mRNAs in TNM I stage lung adenocarcinoma.
- PMID:25597281 PMC4475444 -- [IL1R1] Interleukin polymorphisms associated with overall survival, disease-free survival, and recurrence in non-small cell lung
- PMID:28807247  -- [IL1B] Interleukins as new prognostic genetic biomarkers in non-small cell lung cancer.
- PMID:30400936 PMC6218988 OA [ADRB2] Investigate the mechanisms of Chinese medicine Fuzhengkangai towards EGFR mutation-positive lung adenocarcinomas by netw
- PMID:30320341  -- [IL1RAP] Involvement of caspase‑8 in apoptosis enhancement by cotreatment with retinoic acid‑inducible gene‑I‑like receptor agoni
- PMID:28729401 PMC5628136 -- [TYK2] JAK1/STAT3 Activation through a Proinflammatory Cytokine Pathway Leads to Resistance to Molecularly Targeted Therapy in 

## Exact full-text sentences (copy a sentence verbatim to use it as a quote)
### PMC12716744 PMID:41417784 2025 A novel prognostic model for lung squamous cell carcinoma based on multi-omics analysis and machine 
- In our study, we found that most TLS-related genes, such as CD40, CCL20, CD200, IL1R2, CD38, exhibited alterations in both expression and mutation in LUSC patients.
- Furthermore, immunohistochemical analysis revealed higher IL1R2 expression in tumor tissues of LUAD patients, with lower IL1R2 levels being associated with better prognosis [44].
### PMC13414110 PMID:42528570 2026 Bioinformatics-based identification of glycolysis-related signatures associated with drug resistance
- In vitro and in vivo studies using A549 cells and their cisplatin-resistant derivative A549/DDP revealed aberrant expression of VIPR1, ADRB2, RXFP1, PDGFB, WNT3A, and SPRY1 in the resistant cell line and in corresponding xenograft tumor tissues.
- Notably, six of the 19 prognostic genes are non-enzymatic regulators that modulate glycolytic flux via receptor signaling or transcriptional control (16–21).Quantitative real-time PCR (qRT-PCR) analysis demonstrated that the mRNA expression levels of WNT3A, VIPR1, ADRB2, SPRY1, PDGFB, and RXFP1 were elevated in cisplatin-resistant cell lines compared with their parental counterparts.
- In vitro cell experiments have shown that the mRNA expression levels of WNT3A, VIPR1, ADRB2, SPRY1, PDGFB, and RXFP1 are significantly higher in drug-resistant NSCLC cell lines compared to non-resistant cell lines, with particularly significant differences observed in WNT3A, ADRB2, and SPRY1.
