import json, re, os

TMP = "/tmp"

def plain(path):
    x = open(os.path.join(TMP, path), encoding="utf-8").read()
    x = re.sub(r"<[^>]+>", "", x)
    x = re.sub(r"[ \t]+", " ", x)
    return x

def abstract(path):
    r = json.load(open(os.path.join(TMP, path), encoding="utf-8"))["resultList"]["result"][0]
    a = r["abstractText"]
    a = re.sub(r"<[^>]+>", "", a)
    a = re.sub(r"[ \t]+", " ", a)
    return a

def span(text, start_marker, end_marker, pad_before=0, pad_after=0):
    i = text.index(start_marker)
    j = text.index(end_marker, i) + len(end_marker)
    return text[max(0, i - pad_before): j + pad_after]

def quote(passage, start_marker, end_marker):
    i = passage.index(start_marker)
    j = passage.index(end_marker, i) + len(end_marker)
    return passage[i:j]

claims = []

def add(**kw):
    assert kw["verbatim_quote"] in kw["source_passage"], kw["source_id"]
    claims.append(kw)

# ---------------- 1 & 2: PMID 39806382, TLS single-cell + Xenium/Visium atlas ----------------
t1 = plain("ftx_11727541.xml")

p1 = span(t1,
          "To further understand the main receptor-ligand interactions",
          "cycling CD8+ T cells through this ligand-receptor interaction")
q1 = quote(p1,
           "the CXCL12-CXCR4 ligand-receptor pair exhibited the stronger signal intensity",
           "IL7R+ regulatory T cells")
add(source_type="pubmed", source_id="PMID:39806382",
    title="Characterizing tertiary lymphoid structures associated single-cell atlas in breast cancer patients.",
    claim_text=("In a breast cancer single-cell atlas of tertiary lymphoid structure associated regions, the whole "
                "fibroblast to CXCL12 to CXCR4 to T lymphocyte module is recovered as the dominant CXCL-family "
                "interaction, with APOD+ and CCL21+ fibroblasts as the sending compartment and several CD4+ and CD8+ "
                "T cell states, including IL7R+ regulatory T cells and CXCL13+ follicular helper T cells, as receivers."),
    verbatim_quote=q1, source_passage=p1,
    retrieval_depth="full_text_xml", confidence=0.86,
    target_genes=["CXCL12", "CXCR4"],
    target_cell_types=["Fibroblast", "CD4+T", "Regulatory T cell", "Follicular helper T cell", "CD8+T", "B cell"],
    evidence_scope="programme_as_unit",
    atlas_or_cohort="Breast cancer scRNA-seq plus 10x Xenium and 10x Visium spatial transcriptomics, TLS associated regions")

p2 = span(t1,
          "Additionally, we employed stLearn to calculate the spatial communication intensity",
          "further supporting our findings.")
q2 = quote(p2,
           "Our analysis revealed that CXCL12-CXCR4 exhibited significantly higher communication intensity",
           "further supporting our findings.")
add(source_type="pubmed", source_id="PMID:39806382",
    title="Characterizing tertiary lymphoid structures associated single-cell atlas in breast cancer patients.",
    claim_text=("The same programme is reproduced on the programme's own assay platform: in a 10x Xenium human breast "
                "cancer section the CXCL12 to CXCR4 communication intensity is significantly raised inside "
                "pathologist-annotated lymphoid regions relative to the rest of the tissue, which is a spatial, "
                "cell-resolved recurrence of the module rather than a gene-by-gene coincidence."),
    verbatim_quote=q2, source_passage=p2,
    retrieval_depth="full_text_xml", confidence=0.82,
    target_genes=["CXCL12", "CXCR4"],
    target_cell_types=["Fibroblast", "CD4+T", "B cell"],
    evidence_scope="programme_as_unit_spatial_validation",
    atlas_or_cohort="10x Xenium human breast cancer, 313-gene panel, plus three 10x Visium breast sections")

# ---------------- 3: Costa 2018 ----------------
a3 = abstract("epmc_29455927.json")
q3 = quote(a3, "By secreting CXCL12, CAF-S1 attracts CD4+CD25+ T lymphocytes", "B7H3, CD73, and DPP4.")
add(source_type="pubmed", source_id="PMID:29455927",
    title="Fibroblast Heterogeneity and Immunosuppressive Environment in Human Breast Cancer.",
    claim_text=("An independent, flow-cytometry-defined fibroblast taxonomy of human breast cancer recovers the same "
                "module unit: the CAF-S1 subset secretes CXCL12 and acts on CD4+CD25+ T lymphocytes, and two further "
                "receptors carried by this programme, DPP4 and the retention molecules, operate in the same multi-step "
                "mechanism, so the ligand and several receptors co-occur in one sender to receiver axis."),
    verbatim_quote=q3, source_passage=a3,
    retrieval_depth="abstract", confidence=0.84,
    target_genes=["CXCL12", "CD4", "DPP4"],
    target_cell_types=["Fibroblast", "CD4+T", "Regulatory T cell"],
    evidence_scope="programme_as_unit",
    atlas_or_cohort="Human breast cancer CAF subsets, four subsets by flow cytometry and immunohistochemistry")

# ---------------- 4: Kieffer 2020 ----------------
a4 = abstract("epmc_32434947.json")
q4 = quote(a4, "Here, we identify 8 CAF-S1 clusters", "highlighting their relevance.")
add(source_type="pubmed", source_id="PMID:32434947",
    title="Single-Cell Analysis Reveals Fibroblast Clusters Linked to Immunotherapy Resistance in Cancer.",
    claim_text=("At single-cell resolution the sending compartment of this programme is not one cell type but eight "
                "CAF-S1 clusters in breast cancer, so a fibroblast-level programme assignment aggregates "
                "transcriptionally distinct fibroblast states, and the module should be read as a state-restricted "
                "rather than a pan-fibroblast programme."),
    verbatim_quote=q4, source_passage=a4,
    retrieval_depth="abstract", confidence=0.72,
    target_genes=["CXCL12"],
    target_cell_types=["Fibroblast", "Regulatory T cell", "CD4+T"],
    evidence_scope="programme_granularity_caveat",
    atlas_or_cohort="More than 19,000 single CAF-S1 fibroblasts from breast cancer")

# ---------------- 5: Pelon 2020 ----------------
a5 = abstract("e_31964880.json")
q5 = quote(a5, "While CAF-S1 stimulate cancer cell migration", "through CXCL12 and TGF\u03b2 pathways")
add(source_type="pubmed", source_id="PMID:31964880",
    title="Cancer-associated fibroblast heterogeneity in axillary lymph nodes drives metastases in breast cancer through complementary mechanisms.",
    claim_text=("The CXCL12-bearing CAF-S1 state recurs in a second anatomical compartment of the same disease, the "
                "metastatic axillary lymph node, which shows that the sender side of the module is a reproducible "
                "fibroblast state across breast cancer sites rather than a single-cohort artefact. The functional "
                "readout reported here is nevertheless on cancer cells, not on CD4+ T cells."),
    verbatim_quote=q5, source_passage=a5,
    retrieval_depth="abstract", confidence=0.66,
    target_genes=["CXCL12"],
    target_cell_types=["Fibroblast"],
    evidence_scope="programme_recurrence_other_compartment",
    atlas_or_cohort="Metastatic axillary lymph nodes, breast cancer, flow cytometry, immunohistochemistry and RNA-sequencing")

# ---------------- 6: PMC7362513 protein-level IHC, opposite direction ----------------
t6 = plain("ft_7362513.xml")
p6 = span(t6,
          "As recently reported [22, 23], we observed that the total account of lymphocytes",
          "lower in cases than in controls")
q6 = quote(p6,
           "the proportion of CD4+ T lymphocytes at the surface of the stroma was significantly lower in cases than in controls",
           "significantly lower in cases than in controls")
add(source_type="pubmed", source_id="PMID:32665033",
    title="A subset of activated fibroblasts is associated with distant relapse in early luminal breast cancer.",
    claim_text=("Protein-level immunohistochemistry in 104 early luminal breast carcinomas places CD4+ T lymphocytes "
                "overwhelmingly at the fibroblastic stromal surface rather than in the epithelium, which corroborates "
                "the fibroblast to CD4+ T cell adjacency this programme encodes, but in the same cohort CAF-S1 "
                "enrichment accompanies fewer, not more, stromal CD4+ T lymphocytes, so the module's directionality "
                "is not uniform across breast carcinoma subtypes."),
    verbatim_quote=q6, source_passage=p6,
    retrieval_depth="full_text_xml", confidence=0.78,
    target_genes=["CD4", "ITGB1"],
    target_cell_types=["Fibroblast", "CD4+T"],
    evidence_scope="protein_level_programme_adjacency_and_direction_caveat",
    atlas_or_cohort="104 T1N0 luminal breast carcinomas, quantitative immunohistochemistry, 52 cases and 52 controls")

# ---------------- 7: 2026 CAF multi-omics, CXCL12 defines the sending state ----------------
t7 = plain("ft_13642949.xml")
p7 = span(t7,
          "Differential gene expression analysis revealed specific marker genes characterizing each subpopulation",
          "CXCL12, ACTA2, FAP, and PDGFRB")
q7 = quote(p7,
           "iCAFs were distinguished by high expression of immunomodulatory factors such as IL6 and CXCL12",
           "CXCL12, ACTA2, FAP, and PDGFRB")
add(source_type="pubmed", source_id="PMID:42436124",
    title="Single-cell multi-omics deciphers the myofibro-inflammatory program of cancer-associated fibroblasts in triple-negative breast cancer.",
    claim_text=("A 2026 single-cell RNA and ATAC multi-omic dissection of breast cancer fibroblasts independently "
                "recovers CXCL12 as a defining marker of the inflammatory and hybrid myofibro-inflammatory fibroblast "
                "states, confirming that the ligand side of this programme marks a discrete, reproducible fibroblast "
                "module and not diffuse stromal expression."),
    verbatim_quote=q7, source_passage=p7,
    retrieval_depth="full_text_xml", confidence=0.8,
    target_genes=["CXCL12"],
    target_cell_types=["Fibroblast"],
    evidence_scope="programme_as_unit_sender_state",
    atlas_or_cohort="Integrated scRNA-seq and scATAC-seq of TNBC and HR-positive HER2-negative breast cancer")

# ---------------- 8: 2026 CXCL12/CXCR4 axis in breast CAFs, autocrine competing attribution ----------------
t8 = plain("ft_13696515.xml")
p8 = span(t8,
          "Elevated levels of CXCR4 were identified exclusively in CAF",
          "to CXCR4-mediated regulation of CXCL12.")
q8 = quote(p8,
           "Elevated levels of CXCR4 were identified exclusively in CAF",
           "ITGAV, FAP, and ITGB1 remained positive.")
add(source_type="pubmed", source_id="PMID:42935956",
    title="The CXCL12/CXCR4 axis in breast cancer-associated fibroblasts: a transcriptome analysis and systematic literature review.",
    claim_text=("A 2026 secondary analysis of 101 breast fibroblast transcriptomes finds CXCR4 raised in the "
                "fibroblasts themselves and CXCL12 positively co-expressed with ITGAV and ITGB1, two integrin "
                "receptors carried by this programme. The module's receptor arm is therefore partly resident in the "
                "sender cell, so a programme score built from CXCL12 together with CXCR4 and integrin receptors can "
                "be satisfied by fibroblast-autonomous signalling without any CD4+ T cell involvement."),
    verbatim_quote=q8, source_passage=p8,
    retrieval_depth="full_text_xml", confidence=0.7,
    target_genes=["CXCL12", "CXCR4", "ITGAV", "ITGB1"],
    target_cell_types=["Fibroblast"],
    evidence_scope="competing_attribution_within_programme",
    atlas_or_cohort="101 bulk RNA-seq fibroblast samples, normal fibroblasts and CAF-S1 to CAF-S4")

# ---------------- 9 & 10: Human Protein Atlas core data ----------------
hpa_l = json.load(open(os.path.join(TMP, "hpa_cxcl12_full.json"), encoding="utf-8"))
p9 = json.dumps({k: hpa_l[k] for k in [
    "Gene", "Gene description", "RNA single cell type specificity", "RNA single cell type distribution",
    "RNA single cell type specific nCPM", "RNA tissue cell type enrichment", "Single cell expression cluster",
    "Protein cell type specificity", "Protein cell type specific Intensity", "Protein tissue specific Intensity",
    "Reliability (IH)", "Secretome location", "Secretome function"]}, ensure_ascii=False)
q9 = '"RNA tissue cell type enrichment": ["Kidney - Fibroblasts", "Liver - Hepatic stellate cells", "Lung - Fibroblasts_2", "Minor Salivary Gland - Fibroblasts", "Prostate - Fibroblasts", "Skeletal muscle - Fibroblasts", "Stomach - Fibroblasts"]'
add(source_type="database", source_id="HPA:ENSG00000107562",
    title="Human Protein Atlas core data, CXCL12 (ENSG00000107562), tissue and single cell type sections",
    claim_text=("Human Protein Atlas core data assign CXCL12 transcript enrichment to fibroblasts in every tissue for "
                "which a cell type enrichment is called, and place the gene in the mesenchymal single cell expression "
                "cluster, which supports the programme's fibroblast sender assignment from a source entirely "
                "independent of the OmniPath prior mask."),
    verbatim_quote=q9, source_passage=p9,
    retrieval_depth="registry_record", confidence=0.74,
    target_genes=["CXCL12"], target_cell_types=["Fibroblast"],
    evidence_scope="protein_and_transcript_atlas_sender",
    atlas_or_cohort="Human Protein Atlas core tissue, single cell type and secretome sections")

hpa_r = json.load(open(os.path.join(TMP, "hpa_ENSG00000121966.json"), encoding="utf-8"))
p10 = json.dumps({k: hpa_r[k] for k in [
    "Gene", "RNA single cell type specificity", "RNA blood cell specificity", "RNA tissue cell type enrichment",
    "Single cell expression cluster", "Protein cell type specificity", "Protein tissue specific Intensity"]}, ensure_ascii=False)
q10 = '"RNA tissue cell type enrichment": ["Adipose subcutaneous - T-cells", "Adipose visceral - T-cells", "Breast - T-cells", "Colon - T-cells", "Kidney - T-cells", "Prostate - T-cells", "Skin - T-cells", "Spleen - B-cells (Spleen)", "Thyroid gland - T-cells"]'
add(source_type="database", source_id="HPA:ENSG00000121966",
    title="Human Protein Atlas core data, CXCR4 (ENSG00000121966), tissue and single cell type sections",
    claim_text=("Human Protein Atlas core data call CXCR4 transcript enrichment in breast tissue specifically to "
                "T cells, which is tissue-matched, cell-type-resolved corroboration of the receiving arm of this "
                "programme in breast tissue from a source independent of the OmniPath prior mask. The same record "
                "reports CXCR4 protein as not detected by immunohistochemistry outside lymphoid tissue, which is a "
                "limit of the antibody evidence rather than a contradiction."),
    verbatim_quote=q10, source_passage=p10,
    retrieval_depth="registry_record", confidence=0.71,
    target_genes=["CXCR4"], target_cell_types=["CD4+T", "T cell", "Fibroblast"],
    evidence_scope="protein_and_transcript_atlas_receiver",
    atlas_or_cohort="Human Protein Atlas core tissue and single cell type sections, breast tissue")

out = {
    "orthogonal_claims": claims,
    "protein_asymmetric_boost": True,
    "protein_corroboration_summary": (
        "Protein-level support for this programme is read asymmetrically, as the contract requires for a secreted "
        "paracrine ligand. CXCL12 is a secreted chemokine, and Human Protein Atlas core immunohistochemistry calls its "
        "protein cell type enrichment in smooth muscle cells and its protein tissue enrichment in blood vessel and "
        "skin, with no breast fibroblast call. That absence is not treated as a veto and the programme is not scored "
        "down for it: a chemokine that is secreted to blood is expected to be depleted in the producing cell and "
        "enriched where it is immobilised, so antibody staining in the sender cell is a weak instrument. The positive "
        "protein-level evidence is therefore taken from the receiving and structural arms. First, quantitative "
        "immunohistochemistry in 104 early luminal breast carcinomas (PMID:32665033) stains the CAF-S1 sender state "
        "with FAP, alpha smooth muscle actin, CD29 which is the programme member ITGB1, and PDGFR beta, and counts "
        "CD4+ T lymphocytes almost entirely at the fibroblastic stromal surface rather than in the epithelium, so the "
        "fibroblast to CD4+ T cell adjacency the programme encodes is visible at protein level. Second, Human Protein "
        "Atlas core data place CXCR4 protein in lymphoid tissue and call CXCR4 transcript enrichment in breast tissue "
        "specifically to T cells. Third, Costa and colleagues (PMID:29455927) resolved the CAF-S1 to CD4+CD25+ T "
        "lymphocyte axis by flow cytometry and immunohistochemistry on protein markers including DPP4, another "
        "programme member. CPTAC and PDC proteomics could not be queried from this session because the Proteomic Data "
        "Commons host is blocked by the session network policy, so mass-spectrometry corroboration of CXCL12 and CXCR4 "
        "abundance in breast tumour proteomes is an acknowledged gap rather than a negative result."),
    "agent_audit_trail": {
        "agent_role": "orthogonal_programme_as_unit_researcher",
        "conversation_id": "03_hbc_cxcl12_combined_gp_A3",
        "delegation_contract": "scripts/batch_25/WORKER_CONTRACT.md#a3-orthogonal-programme-as-unit-researcher",
        "queries_executed": [
            "PubMed 2024-2026: CXCL12 fibroblast breast cancer spatial transcriptomics T cell",
            "PubMed 2024-2026: CXCL12 cancer-associated fibroblast single-cell breast",
            "PubMed 2024-2026: CXCL12 fibroblast reticular lymphoid structure tumour spatial atlas (no hits)",
            "PubMed 2024-2026: Xenium breast cancer niche fibroblast lymphocyte spatial neighbourhood (no hits)",
            "PubMed 2019-2023: breast cancer single-cell atlas fibroblast subpopulations CXCL12 (no hits)",
            "PubMed 2019-2023: CXCL12 fibroblast breast tumour single cell RNA sequencing",
            "PubMed 2019-2023: fibroblast clusters immunotherapy resistance single-cell CAF-S1",
            "PubMed 2019-2023: Pelon Mechta-Grigoriou cancer-associated fibroblast subsets breast cancer metastasis",
            "PubMed pre-2019: CAF-S1 CXCL12 regulatory T lymphocytes breast cancer",
            "Europe PMC: (TITLE_ABS:CXCL12) AND (TITLE_ABS:breast) AND (TITLE_ABS:fibroblast) AND PUB_YEAR:[2024 TO 2026] AND OPEN_ACCESS:Y",
            "Europe PMC fullTextXML: PMC11727541, PMC7362513, PMC13642949, PMC13696515",
            "Europe PMC core records: EXT_ID:29455927, EXT_ID:32434947, EXT_ID:31964880, EXT_ID:32665033",
            "Human Protein Atlas core data: ENSG00000107562 (CXCL12), ENSG00000121966 (CXCR4), ENSG00000197635 (DPP4)",
            "Proteomic Data Commons GraphQL for CXCL12 in breast proteomes (host blocked, no data retrieved)"
        ],
        "era_strata": {"2024_2026": 4, "2019_2023": 3, "pre_2019": 1},
        "claims_returned": len(claims),
        "claims_rejected_by_self": 4,
        "notes": (
            "Depth floor min_orthogonal_programme_hits of 1 is cleared several times over: PMID:39806382 recovers the "
            "entire fibroblast to CXCL12 to CXCR4 to T lymphocyte module as a unit in a breast cancer single-cell "
            "atlas and then reproduces it spatially on the programme's own 10x Xenium platform, and PMID:29455927 "
            "recovers the same unit with an orthogonal, non-sequencing method. Era split counts sources, not claims: "
            "PMID:39806382 contributes two claims from one 2025 source, and the two Human Protein Atlas records are "
            "release-dated rather than publication-dated and are counted in the 2024 to 2026 stratum. Four candidate "
            "items were rejected by self: PMID:40898538 and PMID:39935756 because their stromal inference rests on "
            "TCGA bulk data, which the licence rules exclude; PMID:43049905 because its CXCL12 to CXCR4 fibroblast "
            "axis is hepatocellular carcinoma and not this indication; and the Human Protein Atlas Pathology Atlas "
            "prognostics for breast invasive carcinoma because that section is TCGA-derived and blocked. "
            "Circularity: the CXCL12 to CXCR4, CXCL12 to ACKR3 and integrin edges are themselves OmniPath prior-mask "
            "edges, so no claim here is counted as independent support for the existence of those edges. What is "
            "independent, and what these claims carry, is the cell-type assignment, the tissue, the disease and the "
            "spatial co-location, none of which OmniPath encodes. No claim is tagged PRIOR_RECOVERY because none "
            "merely restates a prior database record. Shortfalls: CPTAC and PDC could not be reached, so there is no "
            "mass-spectrometry protein abundance evidence; the Xenium validation in PMID:39806382 infers cell "
            "identities with a fine-tuned Geneformer model on a 313-gene panel rather than by direct marker "
            "annotation, and its CD4+ T cell receiver assignment is therefore model-dependent; and no study was found "
            "that tests the module in the brief's exact FB-Lymphoid niche definition. Two claims record evidence that "
            "cuts against the programme and are deliberately retained: PMID:32665033 finds CAF-S1 enrichment "
            "accompanied by fewer stromal CD4+ T lymphocytes in early luminal disease, and PMID:42935956 shows CXCR4 "
            "and the programme's integrin receptors are expressed by the fibroblasts themselves, which permits a "
            "fibroblast-autonomous reading of the same programme score. The 10 ACKR3, CD4, CXCR3, DPP4 and integrin "
            "receptors are not separately corroborated as a set by any atlas; only CXCL12, CXCR4, DPP4, ITGAV and "
            "ITGB1 appear in the retrieved module-level evidence, so the programme's receptor membership is wider "
            "than the orthogonal evidence supports.")
    }
}

dest = "/home/user/cardiac_cellular_economics/output/batch_25/03_hbc_cxcl12_combined_gp/phase_a_orthogonal.json"
with open(dest, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("wrote", dest, "claims:", len(claims))
for c in claims:
    print(" ok", c["source_id"], c["retrieval_depth"], len(c["verbatim_quote"]))
