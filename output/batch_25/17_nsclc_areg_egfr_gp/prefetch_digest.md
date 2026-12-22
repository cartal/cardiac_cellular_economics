# Prefetch digest: 17_nsclc_areg_egfr_gp
Spec SHA-256 8fc47a7c016df158. Niche 2- Tumor interior; Tumour to Tumour; ligands AREG; receptors EGFR, ERBB2, ERBB3, MMP9.
Open prefetch.json only for a record this digest points at.

## Curated edges (all PRIOR_RECOVERY: they restate the prior mask)
- OmniPath AREG -> EGFR (ligand_to_receptor, sign +, curation 21, refs SIGNOR:10209155, SignaLink3:10085134, LRdb:101)
- OmniPath AREG -> ERBB2 (ligand_to_receptor, sign +, curation 3, refs SignaLink3:7679104, SignaLink3:23331499, SIGNOR:7679104)
- OmniPath AREG -> ERBB3 (ligand_to_receptor, sign ?, curation 5, refs CellTalkDB:8702723, talklr:8702723, Ramilowski2015:8702723)
- OmniPath AREG -> EGFR_ERBB2 (ligand_to_receptor, sign ?, curation 2, refs Cellinker:2466334, Cellinker:10085134)
- OmniPath AREG -> MMP9 (ligand_to_receptor, sign +, curation 2, refs HPRD:10389762, SPIKE_LC:16713569)
- SIGNOR SIGNOR-67000 AREG -> EGFR: up-regulates activity, PMID 10209155
- SIGNOR SIGNOR-236356 AREG -> EGFR: up-regulates, PMID 20513444
- SIGNOR SIGNOR-65576 AREG -> EGFR: up-regulates, PMID 10085134
- SIGNOR SIGNOR-31199 AREG -> ERBB2: up-regulates, PMID 7679104
- SIGNOR SIGNOR-34752 EGFR -> ERBB3: up-regulates [BTO:0000150], PMID 7929151
- SIGNOR SIGNOR-236475 EGFR -> EGFR: up-regulates activity [BTO:0000567], PMID 10653583
- SIGNOR SIGNOR-251093 EGFR -> EGFR: up-regulates activity, PMID 10635327
- SIGNOR SIGNOR-106500 EGFR -> ERBB2: up-regulates, PMID 11279155
- SIGNOR SIGNOR-236523 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-236479 EGFR -> EGFR: up-regulates activity [BTO:0000567], PMID 10653583
- SIGNOR SIGNOR-236531 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-236487 EGFR -> EGFR: up-regulates activity [BTO:0000567], PMID 10653583
- SIGNOR SIGNOR-236516 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-236471 EGFR -> EGFR: up-regulates activity [BTO:0000567], PMID 10653583
- SIGNOR SIGNOR-147838 ERBB2 -> EGFR: up-regulates, PMID 8816440
- SIGNOR SIGNOR-278474 ERBB2 -> EGFR: up-regulates activity, PMID 23027125
- SIGNOR SIGNOR-235951 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-251094 EGFR -> ERBB2: up-regulates activity [BTO:0000356], PMID 12354693
- SIGNOR SIGNOR-34748 EGFR -> ERBB3: up-regulates [BTO:0000150], PMID 7929151
- SIGNOR SIGNOR-236483 EGFR -> EGFR: up-regulates activity, PMID 10653583
- SIGNOR SIGNOR-235956 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-236467 EGFR -> EGFR: up-regulates activity [BTO:0000567], PMID 10653583
- SIGNOR SIGNOR-236527 EGFR -> EGFR: up-regulates activity [BTO:0002882], PMID 16122376
- SIGNOR SIGNOR-251130 ERBB2 -> ERBB2: up-regulates activity, PMID 1706616
- SIGNOR SIGNOR-251128 ERBB2 -> ERBB2: up-regulates activity, PMID 1706616
- SIGNOR SIGNOR-124860 ERBB2 -> ERBB2: up-regulates, PMID 15156151
- SIGNOR SIGNOR-21199 ERBB2 -> ERBB2: up-regulates, PMID 1706616
- SIGNOR SIGNOR-251129 ERBB2 -> ERBB2: up-regulates activity, PMID 1706616
- SIGNOR SIGNOR-43841 ERBB2 -> ERBB3: up-regulates, PMID 8816440
- SIGNOR SIGNOR-21203 ERBB2 -> ERBB2: up-regulates, PMID 1706616
- SIGNOR SIGNOR-99569 ERBB2 -> ERBB3: up-regulates, PMID 12648465
- SIGNOR SIGNOR-251127 ERBB2 -> ERBB2: up-regulates activity, PMID 1706616
- SIGNOR SIGNOR-21211 ERBB2 -> ERBB2: down-regulates, PMID 1706616
- SIGNOR SIGNOR-124856 ERBB2 -> ERBB2: up-regulates [BTO:0000150], PMID 15156151
- SIGNOR SIGNOR-278200 ERBB2 -> ERBB3: up-regulates activity, PMID 23912457

## Tractability and clinical precedence (Open Targets)
- AREG: SM Druggable Family; AB GO CC high conf,UniProt SigP or TMHMM; 0 clinical candidates, 0 in non-small cell lung cancer (); safety: no liability records (absence of records, not clearance)
- EGFR: SM Approved Drug,Structure with Ligand; AB Approved Drug,UniProt loc high conf; 82 clinical candidates, 29 in non-small cell lung cancer (AFATINIB, AFATINIB DIMALEATE, AZD-3759, BMS-690514, BRIGATINIB, CANERTINIB DIHYDROCHLORIDE); safety: ALT increase, AST increase, Diarrhea, Hepatotoxicity
- ERBB2: SM Approved Drug,Structure with Ligand; AB Approved Drug,UniProt loc high conf; 48 clinical candidates, 23 in non-small cell lung cancer (AFATINIB, BMS-690514, CANERTINIB, CANERTINIB DIHYDROCHLORIDE, CUDC-101, DACOMITINIB); safety: cardiotoxicity, heart disease, more sensitive to trastuzamab
- ERBB3: SM Approved Drug,Structure with Ligand; AB Advanced Clinical,UniProt loc high conf; 17 clinical candidates, 11 in non-small cell lung cancer (DULIGOTUZUMAB, ISTIRATUMAB, LUMRETUZUMAB, PATRITUMAB, PATRITUMAB DERUXTECAN, POZIOTINIB); safety: no liability records (absence of records, not clearance)
- MMP9: SM Advanced Clinical,Structure with Ligand; AB Advanced Clinical,UniProt loc high conf; 5 clinical candidates, 3 in non-small cell lung cancer (ANDECALIXIMAB, MARIMASTAT, REBIMASTAT); safety: regulation of catalytic activity, regulation of gene expression

## Terminated, withdrawn or suspended non-small cell lung cancer trials matched to a programme gene or its drugs
Many match a receptor through an established class of drug (for example HER2 therapy) and do not test this axis. Judge relevance; do not count them as evidence for or against by number.
### gene EGFR: 45 trials
- NCT00503971 TERMINATED: Phase I/II of Oral Vorinostat Combination With Erlotinib in NSCLC Patients With EGFR Mutations With DP After E | why: Reason not specified in registry.
- NCT00830245 TERMINATED: A Study to Assess the Efficacy of Erlotinib for Leptomeningeal Carcinomatosis in EGFR Mutation Positive Non-sm | why: low accrual rate
- NCT01380795 TERMINATED: Feasibility of the Research for Mutation of K-ras and EGFR in CTCs From Metastatic Non Small Cells Bronchial C | why: Reason not specified in registry.
- NCT01526928 TERMINATED: Study to Evaluate Safety, Pharmacokinetics, and Efficacy of Rociletinib (CO-1686) in Previously Treated Mutant | why: Reason not specified in registry.
- NCT01646125 TERMINATED: An Open-label, Randomized Phase II Study to Evaluate the Efficacy of AUY922 vs Pemetrexed or Docetaxel in NSCL | why: An interim analysis was conducted in May-2014. Upon review of the data, the committee recommended study termination due to futility.
- NCT01836341 WITHDRAWN: Afatinib In Combination With Cisplatin Or Carboplatin + Pemetrexed In Patients With EGFR-Mutant Lung Cancers U | why: Reason not specified in registry.
- NCT01953926 TERMINATED: Basket Study of Neratinib in Participants With Solid Tumors Harboring Somatic HER2 or EGFR Exon 18 Mutations | why: The study was terminated to align with the sponsor's current development plans for neratinib. The decision was not based on any new efficacy
- NCT02147990 TERMINATED: Multicenter Study of Rociletinib Administered to Patients With Previously Treated Mutant EGFR Non-small Cell L | why: Sponsor discontinued development of CO-1686 for NSCLC.
- NCT02186301 TERMINATED: TIGER-1: Safety and Efficacy Study of Rociletinib (CO-1686) or Erlotinib in Patients With EGFR-mutant/Metastat | why: Sponsor discontinued development of CO-1686 for NSCLC
- NCT02192697 TERMINATED: An Open Study of ASP8273 in Patients With Non-Small-Cell Lung Cancer (NSCLC) Who Have Epidermal Growth Factor  | why: Following recommendation by SOLAR Study IDMC, Astellas closed enrollment in ASP8273 studies.
- ... 35 more in prefetch.json
### drug erlotinib: 9 trials
- NCT00452075 TERMINATED: Erlotinib as First-line Treatment of Advanced Non-small Cell Lung Cancer (NSCLC) for Patients Unfit for Chemot | why: Poor recruitment
- NCT01244191 TERMINATED: Tivantinib Plus Erlotinib Versus Placebo Plus Erlotinib for the Treatment of Non-squamous, Non-small-cell Lung | why: Sponsor decision due to the protocol-defined stopping boundary for futility was met based on the interim OS data.
- NCT01504542 WITHDRAWN: Immune Response and Safety of HS110 Vaccine in Combination With Erlotinib in Patients With Non-Small Cell Lung | why: Lack of enrollment
- NCT01857271 TERMINATED: Erlotinib Hydrochloride Before Surgery in Treating Patients With Stage III Non-Small Cell Lung Cancer | why: low accrual
- NCT01928160 WITHDRAWN: Pemetrexed Disodium and Carboplatin or Cisplatin With or Without Erlotinib Hydrochloride in Treating Patient W | why: study not accruing
- NCT01990261 TERMINATED: A Study to Assess the Survival of Non-small Cell Lung Cancer Patients Treated With Tarceva After Failed Chemot | why: Reason not specified in registry.
- NCT02034097 WITHDRAWN: A Study to Evaluate Foretinib in Subjects With Non-Small-Cell Lung Cancer | why: GSK has decided to terminate the Product Development of foretinib and conclude our Development Agreement with Exelixis
- NCT02277457 WITHDRAWN: Personalized Adaptive Radiation Therapy With Individualized Systemic Targeted Therapy (PARTIST) for Locally Ad | why: Reason not specified in registry.
- NCT02991651 TERMINATED: Study of IRX4204 With Erlotinib in Previously Treated Advanced NSCLC | why: Study drug supply expired. No replacement manufactured. Sponsor did not want to continue study.
### drug trastuzumab: 5 trials
- NCT00758134 TERMINATED: Trastuzumab Therapy in Non-Small Cell Lung Cancer Patients | why: Insufficient accrual
- NCT01679743 WITHDRAWN: GRN1005 for Brain Metastases From Breast or Lung Cancer | why: Reason not specified in registry.
- NCT03505710 TERMINATED: DS-8201a in Human Epidermal Growth Factor Receptor 2 (HER2)-Expressing or -Mutated Non-Small Cell Lung Cancer | why: Last participant transitioned to alternative study.
- NCT05395052 TERMINATED: FT536 Monotherapy and in Combination With Monoclonal Antibodies in Advanced Solid Tumors | why: This study was terminated by the Sponsor.
- NCT07428044 WITHDRAWN: A Study of Trastuzumab Deruxtecan in People With Non-Small Cell Lung Cancer | why: sponsor closed study
### drug poziotinib: 4 trials
- NCT03066206 TERMINATED: Poziotinib in EGFR Exon 20 Mutant Advanced NSCLC | why: \<75% participation
- NCT04044170 TERMINATED: Poziotinib in Patients With NSCLC Having EGFR or HER2 Exon 20 Insertion Mutation | why: Study termination by the Sponsor
- NCT04402008 TERMINATED: Study of Poziotinib in Japanese Patients With NSCLC | why: Business decision, not related to safety.
- NCT05378763 SUSPENDED: A Study of Poziotinib in Previously Treated Participants With Locally Advanced or Metastatic NSCLC Harboring H | why: The study has not enrolled any patients. The study design is under discussion and will likely be redesigned in consultation with the FDA.
### drug afatinib: 2 trials
- NCT02470065 SUSPENDED: Neoadjuvant Afatinib in Early Stage Non Small Cell Lung Cancer. | why: Study never started
- NCT02491775 TERMINATED: Afatinib Genomic Landscape | why: Changes in treatment plan affecting drug therapy choices
### drug lapatinib: 1 trials
- NCT00073008 TERMINATED: A Study Of Oral GW572016 In Advanced Or Metastatic Non-Small Cell Lung Cancer | why: Based on interim analysis at the end of Stage 1, and predefined stopping rules for futility, further enrollment was stopped due to lack of e
### drug seribantumab: 1 trials
- NCT02538627 TERMINATED: Phase 1 Combination Study of MM-151 With MM-121, MM-141, or Trametinib | why: Sponsor decision
### drug rociletinib: 1 trials
- NCT02580708 TERMINATED: Phase 1/2 Study of the Safety and Efficacy of Rociletinib in Combination With Trametinib in Patients With mEGF | why: Discontinued development of rociletinib in NSCLC. Stopped enrollment of new patients into all studies involving rociletinib.
### drug tucatinib: 1 trials
- NCT05091528 TERMINATED: A Safety and Activity Study of SBT6050 in Combination With Other HER2-directed Therapies for HER2-positive Can | why: Sponsor decision based on strategic re-alignment
### drug dacomitinib: 1 trials
- NCT06075615 WITHDRAWN: A Study to Learn About Dacomitnib in Patients With Non-small Cell Lung Cancer Which Has Spread to the Brain. | why: Sponsor Decision

## Primary-study candidates by era (title, PMID, open access)
### 2024_2026: 27 candidates
- PMID:42942547 PMC13706909 OA [EGFR,ERBB2] &lt;i&gt;ADAM10&lt;/i&gt; as a Potential Biomarker in Non-Small Cell Lung Cancer and Its Major Histologic Subtypes.
- PMID:42794883 PMC13604284 OA [EGFR,ERBB2] A Computational Histology Artificial Intelligence Prognostic Biomarker in Non-Small Cell Lung Cancer Using the Cancer Ge
- PMID:41671297 PMC12893602 OA [ERBB2,MMP9] Identifying regulatory driver motifs in non-small cell lung carcinoma via a systematic approach.
- PMID:42393288 PMC13407172 OA [AREG] Amphiregulin-mediated EGFR activation drives both intrinsic and acquired resistance to KRAS G12C inhibitors in KRAS G12C
- PMID:42063689 PMC13125418 OA [ERBB3] Analysis of Somatic Mutations and Immunotherapy Biomarkers in Chinese Patients With Non-Small Cell Lung Cancer During 20
- PMID:41808714 PMC12969179 OA [ERBB3] Analysis of clinical and genomic features in a Chinese cohort with &lt;i&gt;NRG1&lt;/i&gt; variations: a retrospective s
- PMID:42180617 PMC13195410 OA [AREG] Breaking senescence restriction: MAFK-AREG axis promotes NSCLC cells to resist doxorubicin.
- PMID:42106797 PMC13156893 OA [AREG] CASK promotes non-small cell lung cancer growth through coordinated regulation of EGFR expression, trafficking, and p21 
- PMID:42780026 PMC13597235 OA [ERBB3] Dynamic clonal evolution of multiple bypass resistance mechanisms in &lt;i&gt;EGFR&lt;/i&gt;-mutant lung adenocarcinoma:
- PMID:42724720 PMC13559556 OA [EGFR] Evaluation of the subtype-specific epigenetic prognostic association of HELLS in non-small cell lung cancer: integrated 
- PMID:42958376 PMC13721247 OA [EGFR] Fibrinogen alpha chain is associated with response to immune checkpoint inhibitors in non-small cell lung cancer: a mult
- PMID:42945595  -- [EGFR] Genomic characteristics and immunotherapy benefit in MSI-H/dMMR lung cancer: Insights from comparative analyses of Chine
- PMID:42394988 PMC13323327 OA [ERBB2] HER2-mutated lung squamous cell carcinoma responding to trastuzumab deruxtecan followed by pyrotinib: a Case Report.
- PMID:41931244 PMC13076752 OA [MMP9] HIF-1α siRNA Enhances the Efficacy of Erlotinib in Non-small Cell Lung Cancer: A Novel Strategy to Reverse Hypoxia-Induc
- PMID:43027861 PMC13762795 OA [MMP9] High Intratumoral PROS1 Expression Is Associated with Improved Survival, Reduced Hypoxia Score Markers, and Alterations 
- PMID:42723788 PMC13557874 OA [ERBB3] Identification of candidate variants in plasma associated with early versus late disease progression under anti-PD-1 the
- PMID:42883968 PMC13665066 OA [ERBB3] Integrated Molecular, Clinicopathological and Immune Profiling of Non-Small Cell Lung Cancer: The MONREPOS Hellenic Coop
- PMID:43135199 PMC13830579 OA [MMP9] Integrated network pharmacology, molecular simulation and &lt;i&gt;in vitro&lt;/i&gt; validation identify salidroside as
- PMID:43060757 PMC13782795 OA [MMP9] KDELR2 promotes the progression of non-small cell lung cancer by regulating HIF-1α mediated glycolysis.
- PMID:42996685 PMC13740723 OA [EGFR] Lactate dehydrogenase to albumin ratio as a potential indicator of pathological response and prognosis in non-small cell
- PMID:42381268 PMC13319413 OA [ERBB3] MET Dependence Oversteps EGFR Dependence via Balancing Dimerization of the Receptor Tyrosine Kinases in Osimertinib-Resi
- PMID:None PMC13865566 OA [MMP9] Multiplex Extracellular Vesicle Proteomic Profiling Identifies Plasma EV‐Associated MMP9 as a Candidate Prognostic Bioma
- PMID:42523944 PMC13408373 OA [AREG] Spatially fractionated radiotherapy for liver metastases: two cases of intrahepatic response dissociation.
- PMID:42592740 PMC13470766 OA [ERBB2] TERT Promoter Mutations Are Preferentially Associated With the ERBB2 G776-Altered Subtype of HER2-Mutant NSCLC.
- PMID:39858622 PMC11764513 OA [AREG] The X-Linked Tumor Suppressor TSPX Regulates Genes Involved in the EGFR Signaling Pathway and Cell Viability to Suppress
### 2019_2023: 27 candidates
- PMID:38204702 PMC10775106 OA [EGFR,ERBB2,ERBB3] Genomic profiling and metastatic risk in early-stage non-small cell lung cancer.
- PMID:37704455 PMC10643798 OA [EGFR,ERBB2] Clinical significance of DNA damage response mutations in stage I and stage IIIa NSCLC.
- PMID:37766998 PMC10520875 -- [AREG] An immunosuppressive subtype of senescent tumor cells predicted worse immunotherapy response in lung adenocarcinoma.
- PMID:37171352 PMC10174420 OA [EGFR] Analysis of immune subtypes in non-small-cell lung cancer based on TCGA database.
- PMID:36647494 PMC9840037 OA [ERBB2] Characterization of driver mutations in Chinese non-small cell lung cancer patients using a novel targeted sequencing pa
- PMID:36922519 PMC10017798 OA [ERBB3] Comprehensive characterization of B7 family members in NSCLC and identification of its regulatory network.
- PMID:37924135 PMC10623851 OA [EGFR] DNA damage response and repair gene mutations are associated with tumor mutational burden and outcomes to platinum-based
- PMID:37073425 PMC10260498 OA [ERBB3] Downregulation of circ_PLXND1 inhibits tumorigenesis of non-small cell lung carcinoma via miR-1287-5p/ERBB3 axis.
- PMID:37587479 PMC10428614 OA [ERBB3] Durable response to afatinib in advanced lung adenocarcinoma harboring a novel NPTN-NRG1 fusion: a case report.
- PMID:38020306 PMC10660168 OA [EGFR] Efficacy of neoadjuvant therapy for lung squamous cell carcinoma and lung adenocarcinoma: A retrospective comparative st
- PMID:37575065 PMC10642926 OA [AREG] Establishment of a prognostic model toward lung squamous cell carcinoma based on m 7 G-related genes in the cancer genom
- PMID:37363568 PMC10289698 OA [ERBB2] Exploration of HER2 (ERBB2) immunohistochemistry in non-small cell lung cancer: correlation with ERBB2 mutational status
- PMID:36439487 PMC9686304 OA [AREG] Heparin binding epidermal growth factor-like growth factor is a prognostic marker correlated with levels of macrophages 
- PMID:37746966 PMC10519496 OA [MMP9] Identification of a cancer-associated fibroblast classifier for predicting prognosis and therapeutic response in lung sq
- PMID:35373517 PMC9178359 OA [AREG] Inhibition of epidermal growth factor receptor suppresses parathyroid hormone-related protein expression in tumours and 
- PMID:35968342 PMC9360236 -- [AREG] Interfering with ITGB1-DT expression delays cancer progression and promotes cell sensitivity of NSCLC to cisplatin by in
- PMID:36612193 PMC9818269 OA [ERBB2] Intrinsic and Extrinsic Transcriptional Profiles That Affect the Clinical Response to PD-1 Inhibitors in Patients with N
- PMID:34309639 PMC8312254 OA [ERBB3] MUSTARD-a comprehensive resource of mutation-specific therapies in cancer.
- PMID:34659558 PMC8517996 OA [MMP9] Overexpression of P4HA1 associates with poor prognosis and promotes cell proliferation and metastasis of lung adenocarci
- PMID:37337223 PMC10278297 OA [ERBB3] PSMD3-ILF3 signaling cascade drives lung cancer cell proliferation and migration.
- PMID:37978381 PMC10657002 OA [MMP9] Prediction and validation of common targets in atherosclerosis and non-small cell lung cancer influenced by atorvastatin
- PMID:36245823 PMC9557165 OA [MMP9] Prognostic significance of SPARC expression in non-small cell lung cancer: A meta-analysis and bioinformatics analysis.
- PMID:38025400 PMC10676108 OA [MMP9] Single-Cell Profiling of Tumor-Associated Neutrophils in Advanced Non-Small Cell Lung Cancer.
- PMID:36276869 PMC9586741 OA [AREG] The Pharmacological Mechanism of Curcumin against Drug Resistance in Non-Small Cell Lung Cancer: Findings of Network Pha
- PMID:37583652 PMC10424693 OA [EGFR] Transformation of Lung Squamous Cell Carcinoma to Small Cell Lung Cancer After Immunotherapy Resistance: A Case Report.
### pre_2019: 28 candidates
- PMID:30066858 PMC6086630 OA [EGFR,ERBB3] Downregulation of HOXA3 in lung adenocarcinoma and its relevant molecular mechanism analysed by RT-qPCR, TCGA and in sil
- PMID:29384143 PMC5802325 OA [EGFR,MMP9] Expression and Comparison of Cbl-b in Lung Squamous Cell Carcinoma and Adenocarcinoma.
- PMID:30233241 PMC6130280 OA [MMP9] A novel SWIM domain protein ZSWIM5 inhibits the malignant progression of non-small-cell lung cancer.
- PMID:30584328 PMC6287414 OA [ERBB2] Clinical benefit from afatinib in an advanced squamous cell lung carcinoma patient harboring HER2 S310Y mutation: a case
- PMID:30400986 PMC6219073 OA [ERBB2] Clinical utility of tumor genomic profiling in patients with high plasma circulating tumor DNA burden or metabolically a
- PMID:28954633 PMC5618728 OA [EGFR] Clusterin modulates transdifferentiation of non-small-cell lung cancer.
- PMID:30412601 PMC6226179 OA [AREG] Comparative mRNA and miRNA transcriptome analysis of a mouse model of IGFIR-driven lung cancer.
- PMID:26486077 PMC4741453 OA [ERBB3] Comprehensive investigation of oncogenic driver mutations in Chinese non-small cell lung cancer patients.
- PMID:25735706 PMC4348413 OA [AREG] Exosomal proteins as potential diagnostic markers in advanced non-small cell lung carcinoma.
- PMID:30505499 PMC6236175 -- [ERBB2] Exploratory analysis of introducing next-generation sequencing-based method to treatment-naive lung cancer patients.
- PMID:30498362 PMC6207221 OA [MMP9] FAM129B promoted tumor invasion and proliferation via facilitating the phosphorylation of FAK signaling and associated w
- PMID:29139039  -- [ERBB2] Genetic screening and molecular characterization of MET alterations in non-small cell lung cancer.
- PMID:30221693 PMC6203151 OA [MMP9] High expression of Copine 1 promotes cell growth and metastasis in human lung adenocarcinoma.
- PMID:30416860 PMC6220136 -- [AREG] Immunotherapy strategy of EGFR mutant lung cancer.
- PMID:30662813 PMC6325473 -- [AREG] Incense burning smoke sensitizes lung cancer cells to EGFR TKI by inducing AREG expression.
- PMID:29207124 PMC5783456 OA [MMP9] Inhibiting proliferation and migration of lung cancer using small interfering RNA targeting on Aldo-keto reductase famil
- PMID:28148898 PMC5386658 OA [MMP9] Multiple functional SNPs in differentially expressed genes modify risk and survival of non-small cell lung cancer in Chi
- PMID:30643577 PMC6310320 -- [ERBB3] NRG1 : a cinderella fusion in lung cancer?
- PMID:29282042 PMC5745773 OA [EGFR] Overexpression of EMMPRIN is associated with lymph node metastasis and advanced stage of non-small cell lung cancer: a r
- PMID:29207658 PMC5710938 OA [EGFR] Overexpression of RAD51B predicts a preferable prognosis for non-small cell lung cancer patients.
- PMID:28415726 PMC5458206 OA [AREG] PGE2/EP3/SRC signaling induces EGFR nuclear translocation and growth through EGFR ligands release in lung adenocarcinoma
- PMID:28472537 PMC5517339 -- [AREG] Phase 1/2 study of rilotumumab (AMG 102), a hepatocyte growth factor inhibitor, and erlotinib in patients with advanced 
- PMID:29556275 PMC5843997 OA [ERBB3] Sequencing of circulating tumor DNA for dynamic monitoring of gene mutations in advanced non-small cell lung cancer.
- PMID:29391810 PMC5769570 OA [ERBB2] The clinical characteristics and prognostic analysis of Chinese advanced NSCLC patients based on circulating tumor DNA s
- PMID:29285225 PMC5739612 OA [ERBB3] The protective value of miR-204-5p for prognosis and its potential gene network in various malignancies: a comprehensive

## Exact full-text sentences (copy a sentence verbatim to use it as a quote)
### PMC13706909 PMID:42942547 2026 &lt;i&gt;ADAM10&lt;/i&gt; as a Potential Biomarker in Non-Small Cell Lung Cancer and Its Major Histo
- In LUAD, ADAM10 expression was positively correlated with KRAS expression (ρ = 0.286, p < 0.001), BRAF expression (ρ = 0.145, p = 0.001), and EGFR expression (ρ = 0.187, p < 0.001), while it was negatively correlated with TP53 expression (ρ = −0.12, p = 0.005), whereas in LUSC, it was positively correlated with PIK3CA.
- We evaluated the associations of ADAM10 expression with clinicopathological characteristics, clinically relevant oncogenic driver alterations, including EGFR and KRAS, and overall survival (OS) and recurrence-free survival (RFS) using stage-adjusted analyses.
- ADAM10 mRNA expression and clinicopathological data, including age, sex, smoking status, pathologic stage, tumor–node–metastasis classification, and EGFR mutation status, were collected when available (Figure 1).
- Due to the small sample sizes in the other mutation groups, statistical comparisons of ADAM10 expression were limited to the EGFR, KRAS, and BRAF mutation groups.
- In the LUAD cohort, ADAM10 expression was correlated with the expression levels of KRAS, TP53, ALK, BRAF, and EGFR.
- The variables included in the analyses were age, gender, smoking status, pathologic stage, EGFR mutation status, and ADAM10 expression group.
### PMC6086630 PMID:30066858 2018 Downregulation of HOXA3 in lung adenocarcinoma and its relevant molecular mechanism analysed by RT-q
- Based on TCGA data, the results of Pearson's correlation analysis revealed that the 4 genes, EGFR, MAPK1, COL1A1 and TNC, all exhibited a potential positive correlation with HOXA3 expression in NSCLC (Fig. 14).
### PMC5802325 PMID:29384143 2018 Expression and Comparison of Cbl-b in Lung Squamous Cell Carcinoma and Adenocarcinoma.
- Gastric cancer patients with low Cbl-b expression were more likely to have tumor invasion and lymph node metastasis, and upregulation of Cbl-b inhibited cell migration in vitro and in vivo through inhibition of the EGFR-ERK/AKT-miR-200c-ZEB1 axis [33].
- They also found that phosphorylation-EGFR endured up to 30 min after EGF incentive in Cbl triple-deficient mammary epithelial cells, but reached its peak at 5 min after stimulation and decreased quickly to the WT cell level; the mild upregulation of subsequent signaling molecules, such as ERK and AKT, suggests that these biochemical actions can be disconnected from cell proliferation [47].
### PMC13407172 PMID:42393288 2026 Amphiregulin-mediated EGFR activation drives both intrinsic and acquired resistance to KRAS G12C inh
- We identified that tumor cell–autocrine amphiregulin (AREG)-mediated epidermal growth factor receptor (EGFR) phosphorylation plays a pivotal role in both intrinsic and acquired resistance to KRAS inhibitors.
- RNAscope in situ hybridization detected AREG mRNA in tumor tissues and may serve as a diagnostic tool for assessing AREG expression.
- Notably, high AREG mRNA expression was observed in three of nine tumor samples from patients harboring the KRAS G12C mutation, including two patients who exhibited a poor response to sotorasib and one patient who achieved a partial response.
- Moreover, bypass signaling through genetic alterations in upstream or downstream pathways—including mutations in NRAS, BRAF, EGFR, and FGFR2, as well as amplifications of MET and MYC—enables tumor cells to reactivate MAPK or PI3K–AKT signaling, thereby reducing inhibitor efficacy [17, 18].
- A commercially available probe targeting human AREG mRNA (Bio-Techne; #313111) was used to assess AREG expression in tumor sections.
- Hybridization signals appeared as distinct brown punctate dots in individual cells under a bright-field microscope, indicating AREG mRNA expression.
