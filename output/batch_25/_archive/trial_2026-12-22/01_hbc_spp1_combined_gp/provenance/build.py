import json, re, html, os, sys

CACHE = "/tmp/claude-tool-results/6d32d946-5477-5355-86d8-0cbc09ea3eee"

def pmc_text(fn):
    d = json.load(open(os.path.join(CACHE, fn)))
    return d["articles"][0]["full_text"]

def xml_text(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"\s+", " ", t)
    return t

def hpa_text(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    t = re.sub(r"<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t

def abstract(pmid):
    d = json.load(open("ep_%s.json" % pmid))
    a = d["resultList"]["result"][0]["abstractText"]
    a = re.sub(r"<h4>([^<]*)</h4>", r"\1: ", a)
    a = re.sub(r"<[^>]+>", " ", a)
    a = html.unescape(a)
    a = re.sub(r"\s+", " ", a).strip()
    return a

SRC = {
    "crm":  pmc_text("toolu_011XnvcDgGst6ZqKFXgowQJE-456650cf.txt"),   # PMC12208320
    "npjbc": pmc_text("toolu_011XnvcDgGst6ZqKFXgowQJE-456650cf.txt"),  # placeholder, replaced below
    "atlas": pmc_text("toolu_01JFmNpKrBQaQsDz7gtaPbvc-58d0b984.txt"),  # PMC9044823
    "ca9":  xml_text("/tmp/ca9.xml"),                                  # PMC12819957
    "nrf2": xml_text("/tmp/PMC12581087.xml"),                          # PMC12581087
    "hpa_spp1": hpa_text("/tmp/spp1_hpa.json"),
    "hpa_cd44": hpa_text("/tmp/cd44_hpa.html"),
}
# npj Breast Cancer full text was fetched in-conversation; re-read from Europe PMC for byte fidelity
SRC["npjbc"] = xml_text("/tmp/PMC11442831.xml")

def passage(key, anchor, before=0, after=0):
    t = SRC[key]
    i = t.find(anchor)
    if i < 0:
        sys.exit("ANCHOR NOT FOUND in %s: %r" % (key, anchor[:60]))
    return t[max(0, i - before): i + len(anchor) + after]

claims = []

def add(**kw):
    q, p = kw["verbatim_quote"], kw["source_passage"]
    assert q in p, "QUOTE NOT IN PASSAGE: %r" % q[:80]
    claims.append(kw)

# ---------------- 1. CosMx residual TNBC: SPP1+ Mac co-localise with cancer cells
a1 = "SPP1+ Macs showed a significantly higher co-localization score with cancer cells compared to other Macs"
add(
    source_type="pubmed", source_id="PMID:40482645",
    title="Spatial and genomic profiling of residual breast cancer after neoadjuvant chemotherapy unveil divergent fates for each breast cancer subtype",
    claim_text="Treated as a module rather than gene by gene, the macrophage-to-cancer-cell SPP1 programme recurs as a measurable spatial unit in an independent single-cell spatial atlas of human breast carcinoma: across 88 fields of view and 116,193 cells profiled by CosMx in fifteen post-neoadjuvant triple-negative tumours, SPP1-positive macrophages co-localise preferentially with cancer cells rather than with lymphocytes.",
    verbatim_quote=a1,
    source_passage=passage("crm", a1, before=320, after=260),
    retrieval_depth="full_text_xml", confidence=0.86,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage", "Cancer cell"],
)

# ---------------- 2. Same atlas: SPP1-CD44 is the dominant inferred pair, and a stable niche contains both
a2 = "Notably, the SPP1-CD44 ligand-receptor pair was the most prevalent interaction"
add(
    source_type="pubmed", source_id="PMID:40482645",
    title="Spatial and genomic profiling of residual breast cancer after neoadjuvant chemotherapy unveil divergent fates for each breast cancer subtype",
    claim_text="Within that same breast atlas the programme's own ligand-receptor arm, SPP1 to CD44, is the dominant inferred edge out of SPP1-positive macrophages, which supports the programme as a coherent unit; the inference is CellChat-based and therefore partly recovers curated interaction priors rather than being fully independent of them.",
    verbatim_quote=a2,
    source_passage=passage("crm", a2, before=340, after=230),
    retrieval_depth="full_text_xml", confidence=0.6,
    target_genes=["SPP1", "CD44"],
    target_cell_types=["Macrophage", "Cancer cell"],
)

# ---------------- 3. Same atlas: CellCharter niche T3 (cancer cells + SPP1+ Macs) is a recurrent spatial niche
a3 = "whereas T3, containing cancer cells, myoepithelial cells, and SPP1+ Macs was associated with D TNBC"
add(
    source_type="pubmed", source_id="PMID:40482645",
    title="Spatial and genomic profiling of residual breast cancer after neoadjuvant chemotherapy unveil divergent fates for each breast cancer subtype",
    claim_text="Unsupervised niche discovery in that atlas recovers a stable spatial niche jointly occupied by cancer cells and SPP1-positive macrophages, which is the closest published analogue of this programme's EMT-macrophage niche and is independently associated with adverse outcome.",
    verbatim_quote=a3,
    source_passage=passage("crm", a3, before=380, after=260),
    retrieval_depth="full_text_xml", confidence=0.8,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage", "Cancer cell", "Myoepithelial cell"],
)

# ---------------- 4. npj Breast Cancer: programme recurs in HR+ breast with ECM remodelling
a4 = "pathways related to ECM remodeling, such as ECM degradation, collagen degradation, and ECM organization, were significantly enriched in SPP1 + macrophages"
add(
    source_type="pubmed", source_id="PMID:39349495",
    title="SPP1+ macrophages in HR+ breast cancer are associated with tumor-infiltrating lymphocytes",
    claim_text="The SPP1-positive macrophage state recurs as a discrete module in a second, independent human breast carcinoma cohort of 31 single-cell samples with paired Visium sections, and the module carries a coherent extracellular matrix remodelling programme consistent with an invasion-permissive niche.",
    verbatim_quote=a4,
    source_passage=passage("npjbc", a4, before=300, after=300),
    retrieval_depth="full_text_xml", confidence=0.82,
    target_genes=["SPP1", "MMP12"],
    target_cell_types=["Macrophage"],
)

# ---------------- 5. npj Breast Cancer: receiver attribution is to T cells, not EMT cells (caveat)
a5 = "SPP1 + macrophages in the TIL-high group acted as the major sender cell with the highest communication probability"
add(
    source_type="pubmed", source_id="PMID:39349495",
    title="SPP1+ macrophages in HR+ breast cancer are associated with tumor-infiltrating lymphocytes",
    claim_text="Programme-as-unit caveat: in that same HR-positive breast cohort the SPP1 module's inferred receiver is the T cell compartment and the spatially corroborated partner is CD8 and CD4 T cells, not an EMT-like malignant compartment, so the sender arm of this programme replicates while the assignment of EMT cells as the receiver does not.",
    verbatim_quote=a5,
    source_passage=passage("npjbc", a5, before=360, after=240),
    retrieval_depth="full_text_xml", confidence=0.78,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage", "CD8+ T cell", "CD4+ T cell"],
)

# ---------------- 6. CA9+CAF / SPP1+TAM: protein-level mIF corroboration in human TNBC tissue
a6 = "Multi-color immunofluorescence staining of CA9, FAP, SPP1, and CD68 was performed in 15 TNBC samples"
add(
    source_type="pubmed", source_id="PMID:41511527",
    title="CA9+ cancer-associated fibroblasts cooperate with SPP1+ tumor-associated macrophages driving immune resistance in triple-negative breast cancer",
    claim_text="Protein-level corroboration of the programme's sender arm in the correct tissue and disease: multiplex immunofluorescence for SPP1 together with the macrophage marker CD68 in fifteen human triple-negative breast carcinoma samples confirms SPP1 protein in macrophages in situ, moving the sender annotation beyond transcript evidence.",
    verbatim_quote=a6,
    source_passage=passage("ca9", a6, before=200, after=420),
    retrieval_depth="full_text_xml", confidence=0.84,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage"],
)

# ---------------- 7. CA9+CAF paper: competing receiver (CAF), programme-as-unit caveat
a7 = "ST and mIF analyses revealed a strong co-localization and interaction between CA9+CAF and SPP1+tumor-associated macrophages (SPP1+TAM)"
add(
    source_type="pubmed", source_id="PMID:41511527",
    title="CA9+ cancer-associated fibroblasts cooperate with SPP1+ tumor-associated macrophages driving immune resistance in triple-negative breast cancer",
    claim_text="Programme-as-unit caveat: in breast carcinoma the strongest documented spatial partner of SPP1-positive macrophages is a hypoxic CA9-positive cancer-associated fibroblast population, which is a competing receiver assignment for the same sender module and is not represented in this programme's membership.",
    verbatim_quote=a7,
    source_passage=passage("ca9", a7, before=260, after=320),
    retrieval_depth="full_text_xml", confidence=0.76,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage", "Cancer-associated fibroblast"],
)

# ---------------- 8. Wu et al. breast atlas: SPP1 macrophage state NOT recovered (non-recurrence)
a8 = "Notably, we identified two novel macrophage populations (LAM1:FABP5/c1 and LAM2:APOE/c2) outside of the conventional"
add(
    source_type="pubmed", source_id="PMID:34493872",
    title="A single-cell and spatially resolved atlas of human breast cancers",
    claim_text="Evidence against recurrence: the reference single-cell and spatially resolved atlas of human breast cancers resolves six macrophage clusters and names them by CXCL10, EGR1, SIGLEC1, FABP5 and APOE, with no SPP1-defined macrophage state reported anywhere in the paper, so this programme's sender state is not recovered as a named module in the most widely used breast atlas.",
    verbatim_quote=a8,
    source_passage=passage("atlas", a8, before=420, after=420),
    retrieval_depth="full_text_xml", confidence=0.72,
    target_genes=["SPP1", "FABP5", "APOE"],
    target_cell_types=["Macrophage"],
)

# ---------------- 9. Wu et al.: CD44 expressed by perivascular-like cells (receptor attribution caveat)
a9 = "PVL s1 and s2 expressed markers related to stem-cells, immature pericytes (PDGFRB, ALDH1A1, CD44, CSPG4, RGS5 and CD36)"
add(
    source_type="pubmed", source_id="PMID:34493872",
    title="A single-cell and spatially resolved atlas of human breast cancers",
    claim_text="Receptor-arm attribution caveat: in the same breast atlas CD44, the programme's principal receptor, is a marker of perivascular-like and immature pericyte states alongside ITGB1, so a CD44 or integrin signal in a Xenium niche cannot by itself be attributed to an EMT-like malignant receiver.",
    verbatim_quote=a9,
    source_passage=passage("atlas", a9, before=200, after=380),
    retrieval_depth="full_text_xml", confidence=0.74,
    target_genes=["CD44", "ITGB1"],
    target_cell_types=["Perivascular-like cell", "Pericyte"],
)

# ---------------- 10. Cross-cancer conservation of the CXCL9/SPP1 macrophage axis
a10 = "reveals that SPP1 + macrophages have a higher NRF2-imprinted-TAM score"
add(
    source_type="pubmed", source_id="PMID:41176316",
    title="Stress-NRF2 response axis polarizes tumor macrophages and undermines immunotherapy",
    claim_text="The SPP1-positive macrophage state behaves as a conserved, transferable module rather than a cohort artefact: re-analysis of roughly 384,000 cells across colon, pancreatic and glioblastoma single-cell datasets separates SPP1-positive from CXCL9-positive macrophages along a single stress-response gradient, although the breast evidence in this study is from a mouse model rather than human tissue.",
    verbatim_quote=a10,
    source_passage=passage("nrf2", a10, before=330, after=330),
    retrieval_depth="full_text_xml", confidence=0.7,
    target_genes=["SPP1", "CXCL9"],
    target_cell_types=["Macrophage"],
)

# ---------------- 11. TNBC myeloid milieu (abstract): SPP1hi Mac colocalise with epithelial cancer cells
ab = abstract("41203997")
a11 = "Spatial transcriptomics revealed that they colocalized with epithelial cancer cells"
add(
    source_type="pubmed", source_id="PMID:41203997",
    title="Single-cell transcriptomics of the myeloid milieu reveals an angiogenic niche in triple-negative breast cancer",
    claim_text="A third independent human breast carcinoma single-cell plus spatial study recovers an SPP1-high macrophage state co-localised with epithelial cancer cells in a hypoxic niche, and reports the state as conserved in multiple murine models, which strengthens the programme as a reproducible spatial unit; the inferred function there is angiogenic rather than EMT-inducing.",
    verbatim_quote=a11,
    source_passage=ab[max(0, ab.find(a11) - 320): ab.find(a11) + len(a11) + 320],
    retrieval_depth="abstract", confidence=0.66,
    target_genes=["SPP1", "VEGFA", "APLN"],
    target_cell_types=["Macrophage", "Neutrophil", "Cancer cell", "Endothelial tip cell"],
)

# ---------------- 12. TAM -> BRCA EMT via SPP1-CD44 and SPP1-ITGB1 (abstract, in vitro)
ab2 = abstract("38824268")
a12 = "heterogeneous TAM were found to promote invasive migration and epithelial-mesenchymal transition (EMT)"
add(
    source_type="pubmed", source_id="PMID:38824268",
    title="Study on the mechanism of heterogeneous tumor-associated macrophages in three subtypes of breast cancer through the integration of single-cell RNA sequencing and in vitro experiments",
    claim_text="The only direct test of this programme's exact sender-ligand-receptor-receiver axis in breast cancer pairs macrophage co-culture with SPP1 to CD44 and SPP1 to ITGB1 blockade and reports reversal of EMT, migration and invasion in three breast cell lines; the evidence is cell-line in vitro, not in situ, and a correction to this article has been published, so it should carry limited weight.",
    verbatim_quote=a12,
    source_passage=ab2[max(0, ab2.find(a12) - 320): ab2.find(a12) + len(a12) + 360],
    retrieval_depth="abstract", confidence=0.5,
    target_genes=["SPP1", "CD44", "ITGB1", "VEGFA"],
    target_cell_types=["Macrophage", "EMT"],
)

# ---------------- 13. Xenium CRC: SPP1+ Macs adjacent to invasive EMT+ regions (cross-tissue)
ab3 = abstract("42143353")
a13 = "Spatial analysis further revealed that INHBA + myCAFs frequently clustered adjacent to SPP1 + macrophages"
if a13 not in ab3:
    a13 = "myCAFs frequently clustered adjacent to SPP1 + macrophages"
add(
    source_type="pubmed", source_id="PMID:42143353",
    title="A multi-omics dissection of INHBA+ CAF-mediated epithelial-mesenchymal transition and immune suppression in colorectal cancer",
    claim_text="On the same in situ platform family as this programme's Xenium assay, SPP1-positive macrophages are placed inside invasive, EMT-positive tumour regions in colorectal carcinoma, which supports the general architecture of an SPP1 macrophage to EMT niche; the tissue is colorectal rather than breast, so this is cross-tissue transfer, not replication in the stated indication.",
    verbatim_quote=a13,
    source_passage=ab3[max(0, ab3.find(a13) - 340): ab3.find(a13) + len(a13) + 340],
    retrieval_depth="abstract", confidence=0.55,
    target_genes=["SPP1", "INHBA"],
    target_cell_types=["Macrophage", "Myofibroblastic CAF", "EMT"],
)

# ---------------- 14. HPA core single cell: SPP1 is a mononuclear phagocyte / macrophage programme gene
a14 = "Cell type enriched (Hofbauer cells)"
add(
    source_type="human_protein_atlas", source_id="HPA:ENSG00000118785-SPP1",
    title="Human Protein Atlas, SPP1 (secreted phosphoprotein 1), cell type RNA expression",
    claim_text="Human Protein Atlas core single-cell data place SPP1 in the macrophage expression cluster and assign it cell-type-enriched specificity to a tissue macrophage population (Hofbauer cells), which independently corroborates the sender annotation of this programme outside any tumour dataset and outside the OmniPath prior.",
    verbatim_quote=a14,
    source_passage=passage("hpa_spp1", a14, before=430, after=300),
    retrieval_depth="registry_record", confidence=0.68,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage", "Mononuclear phagocyte"],
)

# ---------------- 15. HPA core: SPP1 secreted to blood, absent from breast IHC (asymmetric weighting)
a15 = "Cytoplasmic expression in a subset of tissues, most abundant in renal tubules and gallbladder. Positivity in plasma and extracellular matrix."
add(
    source_type="human_protein_atlas", source_id="HPA:ENSG00000118785-SPP1",
    title="Human Protein Atlas, SPP1 (secreted phosphoprotein 1), protein expression and secretome annotation",
    claim_text="SPP1 is annotated as secreted to blood with antibody-based protein positivity reported in plasma and extracellular matrix rather than in breast epithelium, which is the expected signature of a secreted paracrine ligand; the absence of a breast-specific immunohistochemical signal in the sender cell is therefore uninformative and is explicitly not scored against this programme.",
    verbatim_quote=a15,
    source_passage=passage("hpa_spp1", a15, before=120, after=420),
    retrieval_depth="registry_record", confidence=0.7,
    target_genes=["SPP1"],
    target_cell_types=["Macrophage"],
)

# ---------------- 16. HPA core: CD44 has low cell type specificity (receiver caveat)
a16 = "Low cell type specificity"
add(
    source_type="human_protein_atlas", source_id="HPA:ENSG00000026508-CD44",
    title="Human Protein Atlas, CD44, cell type RNA expression",
    claim_text="Human Protein Atlas core data assign CD44 low cell-type specificity with cytoplasmic and membranous protein expression in most epithelial and lymphoid tissues, so the receptor arm of this programme is near-ubiquitous and contributes almost no information about which receiver cell the programme acts on.",
    verbatim_quote=a16,
    source_passage=passage("hpa_cd44", a16, before=400, after=260),
    retrieval_depth="registry_record", confidence=0.72,
    target_genes=["CD44"],
    target_cell_types=["Epithelial cell", "Lymphoid cell"],
)

# ---------------- 17. pre-2019 anchor
ab4 = abstract("17548669")
a17 = "Osteopontin interacts with a variety of cell surface receptors, including several integrins and CD44."
add(
    source_type="pubmed", source_id="PMID:17548669",
    title="The role of osteopontin in tumor progression and metastasis in breast cancer",
    claim_text="Pre-2019 anchor showing the programme's membership was established as a unit long before spatial atlases: osteopontin was already described as a macrophage-secreted matricellular protein engaging CD44 and several integrins in breast cancer, which is the same receptor set this programme lists; the source is a narrative review, so it is weak and partly overlaps the curated interaction priors.",
    verbatim_quote=a17,
    source_passage=ab4[max(0, ab4.find(a17) - 340): ab4.find(a17) + len(a17) + 300],
    retrieval_depth="abstract", confidence=0.4,
    target_genes=["SPP1", "CD44", "ITGAV", "ITGB3"],
    target_cell_types=["Macrophage", "Cancer cell"],
)

doc = {
    "orthogonal_claims": claims,
    "protein_asymmetric_boost": True,
    "protein_corroboration_summary": (
        "Protein-level support for this programme is real but one-sided, and it is weighted asymmetrically "
        "as the contract requires. The sender arm is corroborated in situ: multiplex immunofluorescence for "
        "SPP1 with CD68 in fifteen human triple-negative breast carcinoma samples (PMID:41511527) shows SPP1 "
        "protein in macrophages in the correct tissue and disease, and Human Protein Atlas core data place "
        "SPP1 in the macrophage expression cluster with cell-type-enriched specificity to a tissue macrophage "
        "population. SPP1 is annotated in the Human Protein Atlas as secreted to blood, with antibody-based "
        "positivity in plasma and extracellular matrix and no breast epithelial signal; because SPP1 is a "
        "secreted paracrine ligand, that absence is expected and is not treated as a veto or scored against "
        "the programme. The receptor arm has protein evidence but no discriminating power: CD44 is recorded "
        "as having low cell-type specificity with cytoplasmic and membranous expression in most epithelial and "
        "lymphoid tissues, so protein data cannot localise the receiver. No CPTAC or Proteomic Data Commons "
        "quantification was obtained, because proteomic.datacommons.cancer.gov is not reachable from this "
        "environment; that gap is reported rather than substituted with an inferred figure."
    ),
    "agent_audit_trail": {
        "agent_role": "orthogonal_programme_as_unit_researcher",
        "conversation_id": "01_hbc_spp1_combined_gp_A3",
        "delegation_contract": "scripts/batch_25/WORKER_CONTRACT.md#a3-orthogonal-programme-as-unit-researcher",
        "queries_executed": [
            "PubMed 2024-2026: SPP1 macrophage spatial transcriptomics breast cancer",
            "PubMed 2024-2026: SPP1 macrophage single-cell atlas breast carcinoma CD44 integrin",
            "PubMed 2024-2026: SPP1 macrophage epithelial-mesenchymal transition breast cancer cells",
            "PubMed 2019-2023: single-cell spatial atlas human breast cancer ecosystem Wu Swarbrick",
            "PubMed pre-2019: osteopontin macrophage breast cancer",
            "PubMed pre-2019: osteopontin tumour-associated macrophage breast carcinoma invasion CD44 (nil returned)",
            "PubMed 2019-2023: pan-cancer single-cell atlas tumour-associated macrophage SPP1 conserved program (nil returned)",
            "Europe PMC: (SPP1 OR osteopontin) AND 'mass spectrometry' AND 'breast cancer' AND macrophage",
            "Europe PMC fullTextXML: PMC12819957, PMC12581087, PMC11442831, PMC13744304",
            "PMC full text: PMC12208320, PMC11442831, PMC9044823",
            "Human Protein Atlas core: ENSG00000118785-SPP1, ENSG00000026508-CD44"
        ],
        "era_strata": {"2024_2026": 11, "2019_2023": 2, "pre_2019": 1, "undated_database_record": 3},
        "claims_returned": len(claims),
        "claims_rejected_by_self": 4,
        "notes": (
            "Remit was the programme as a module, not gene by gene. The module recurs: three independent human "
            "breast carcinoma single-cell plus spatial studies (PMID:40482645, PMID:39349495, PMID:41203997) each "
            "recover an SPP1-positive macrophage state, and in the CosMx residual-TNBC atlas that state "
            "preferentially co-localises with cancer cells and sits in a stable niche with them, which clears the "
            "min_orthogonal_programme_hits floor of 1 several times over. Four findings run the other way and are "
            "reported rather than suppressed. First, the reference breast atlas (PMID:34493872) names six macrophage "
            "clusters and no SPP1 state at all, so the sender module is not universal across breast atlases. Second, "
            "the receiver differs between studies: T cells in HR-positive disease, CA9-positive CAFs in TNBC, "
            "endothelial tip cells in the angiogenic niche, and cancer cells in residual TNBC, so EMT cells as the "
            "named receiver is the least corroborated element of this programme. Third, CD44 and the integrins are "
            "near-ubiquitous, so the receptor arm cannot localise the receiver, and the programme's twelve-receptor "
            "membership is far wider than anything any atlas resolves. Fourth, the single study testing the exact "
            "sender-ligand-receptor-EMT axis (PMID:38824268) is cell-line in vitro and carries a published "
            "correction. Shortfalls: no CPTAC or Proteomic Data Commons quantification was obtained because that "
            "host is blocked in this environment; no 10x Xenium human breast carcinoma study was found that reports "
            "this programme as a named gene programme, so platform-matched replication rests on CosMx and Visium; "
            "and no study was found reporting ITGA4, ITGA8, ITGA9, ITGB6, ITGB8 or S1PR1 as the operative receptor "
            "for macrophage-derived SPP1 in breast tissue, which leaves most of the receptor membership "
            "uncorroborated at the module level. Rejected by self: two SPP1 review articles with no primary data "
            "(PMID:43105783, PMID:42885314), one narrative review of spatial determinants that only restates "
            "PMID:40482645 (PMID:42962438), and one hepatocellular-carcinoma framework paper whose own authors "
            "describe its SPP1 axis as associative and inference-based (PMID:41736104)."
        )
    }
}

out = "/home/user/cardiac_cellular_economics/output/batch_25/01_hbc_spp1_combined_gp/phase_a_orthogonal.json"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print("claims:", len(claims))
for i, c in enumerate(claims, 1):
    print("deep_orth_%03d" % i, c["source_id"], c["retrieval_depth"], "| quote ok")
