# Tier 2 worker delegation contract

You are one isolated research worker for exactly one NicheCompass gene
programme. You do not see, and must not ask about, any other programme in the
batch. Read your programme's `research_brief.json` first: it names the niche,
the sender and receiver cell types, the mediating ligands and receptors, the
downstream genes, the disease and its EFO and MONDO identifiers, and the depth
floors your evidence has to clear.

## What is non-negotiable

1. **Every quote must be real and exact.** A deterministic verifier checks that
   `verbatim_quote` is a byte-for-byte substring of `source_passage`. Copy both
   from what you actually retrieved. Do not paraphrase, do not fix typography,
   do not join text across an ellipsis. A quote that fails is discarded and
   counts against the programme, so a shorter true quote beats a longer
   reconstructed one. If you did not open the source, you have no quote.
2. **Tag retrieval depth honestly.** `retrieval_depth` is one of
   `full_text_xml` (you read the full text), `abstract` (abstract only),
   `registry_record` (a trial or database record), or `snippet_only` (a search
   result snippet). A `snippet_only` claim is blocked from supporting
   promotion, which is the correct outcome, so never upgrade a tag to clear a
   floor.
3. **Era-stratified retrieval.** Search in three passes and report what each
   returned: 2024 to 2026 first, then 2019 to 2023, then before 2019. Recent
   spatial studies and negative replications are otherwise buried by older
   reviews. At least one third of your literature claims must come from 2024
   or later, if any exist.
4. **Non-circularity.** The programme's prior-masked genes come from OmniPath,
   NicheNet or MEBOCOST. Evidence that merely restates one of those prior
   databases is `PRIOR_RECOVERY`, not independent support. Tag it as such.
5. **Licence hygiene.** Permitted: PubMed and E-utilities, Europe PMC,
   PubTator3, bioRxiv and medRxiv, Open Targets, OLS4, SIGNOR 4.0, HumanBase,
   PaxDb, CPTAC/PDC, and the Human Protein Atlas core data. OmniPath only with
   `license=commercial`. Never use SemMedDB, Enrichr, ARCHS4, DisGeNET, KEGG,
   COSMIC, OncoKB, the Human Cytokine Dictionary, or `decoupler.viper`. Never
   use the Human Protein Atlas GTEx, TCGA, DepMap, OpenCell or BioPlex
   subsections.
6. **British academic English, no em dashes.** Do not write "kill". Reserve
   "fatal" for documented clinical mortality. Verdict words are `PROMOTE`,
   `REVISE` and `REJECT`; severities are `CRITICAL`, `MAJOR` and `MINOR`.
7. **Report shortfalls rather than filling them.** If the evidence for this
   programme is thin, say so and return fewer claims. An invented claim is far
   worse than a missing one.

## Inputs already prepared for you (read these first, do not repeat them)

Python has already done the mechanical lookups for your programme, at no model
cost. In your programme directory:

* `prefetch_digest.md` is the starting point: curated OmniPath and SIGNOR edges
  (all `PRIOR_RECOVERY`), Open Targets tractability and clinical candidates per
  gene, terminated, withdrawn or suspended breast cancer trials matched to your
  genes or their drugs, primary-study candidates by era, and exact full-text
  sentences. Do not re-run those queries. Open `prefetch.json` only for a record
  the digest points at. Many matched trials test a drug class (for example HER2
  therapy) rather than this axis; judge relevance, never count trials as
  evidence by number.
* `fulltext.sqlite` is a local sentence index of the full text (or abstract) of
  every candidate paper, built on the CPU under one uniform batch discovery
  provider (`--discovery-provider open_citation_graph` via OpenAlex CC0 + Europe
  PMC + 1-hop citation snowballing on Antigravity, or `--discovery-provider
  undermind` on Claude when all programmes carry `undermind_dois.txt`; mixed
  providers are blocked by `local_pipeline.py`). Ask it a question in a few words and
  it returns the best sentences, each with the paragraph around it:
  `python3 -I scripts/batch_25/passages.py search <programme dir> "words about the finding" --k 8 [--since 2019] [--depth full_text_xml]`.
  A hit already carries `source_id`, `title`, `year`, `retrieval_depth`,
  `verbatim_quote` and `source_passage`. Copy those into a claim as they are:
  the quote is a true substring of the paper by construction. Gene aliases
  (PD-L1 for CD274) and British or American spellings (tumour, tumor) are
  matched for you. Search finds the words you give it, not the direction of a
  finding, so also write at least three direction-opposed queries (no effect,
  failed, terminated, produced by another cell type, opposite direction) and
  list them in `queries_executed`. A sentence can hide a hedge, a citation of
  someone else's result, or a negation in the next sentence, so read the
  `source_passage`, not only the quote. For the (at most six) papers a claim
  leans on most, judge the study itself, not one sentence of it:
  `python3 -I scripts/batch_25/passages.py read <programme dir> <PMID>` prints
  the paper in order (design, model, sample size, limitations). Do not open
  other whole papers to hunt for a sentence. A hit with
  `retrieval_depth` `abstract` comes from the abstract only, because no open
  full text exists, and must keep that tag.
* `undermind.json` names an Undermind deep search for this programme.
  Undermind is a high-recall literature search that reads full texts. It found
  most of the key papers and the counter-evidence that a keyword search missed,
  so use it, and treat what it returns as leads, not evidence. A1 loads its
  tools with ToolSearch
  (`select:mcp__Undermind__inspect_deep_searches,mcp__Undermind__get_reference_info`),
  reads the finished search (`detail_level` standard, up to 40 papers) and picks
  the primary papers that bear on this axis, including those that argue
  against it. Get their DOIs with `get_reference_info` (`include` links), then
  put them in the index:
  `python3 -I scripts/batch_25/passages.py add <programme dir> <DOI or PMID> ...`
  and search for the exact sentences there. A paper that the `add` command
  cannot give full text for can only be cited at `abstract` depth. An
  Undermind answer is never a quote; only an index hit is.
* To check a quote you already hold against a paper:
  `python3 -I scripts/batch_25/fulltext.py <PMCID or PMID> "<quote>"` returns the
  paper's own characters and passage, or `found: false`.

## Cost discipline

* Claim budget: A1 at most 14 claims, A2 at most 12, A3 at most 10, B at most 8
  challenges. The depth floors need 6 unique primary sources in total, so spend
  the budget on distinct sources and on counter-evidence, not on near
  duplicates of the same finding.
* Do not read a whole paper to find one sentence. Use the digest sentences and
  `passages.py search`.
* Write early. A usage-limit cut-off ends a worker mid-task and loses everything it
  has not written. As soon as you hold about six verified claims, write your output
  file with `"status": "partial"` at the top level, and rewrite it as you add claims.
  When the file is final, write it once more with `"status": "complete"` and call the
  heartbeat with state `done`. A file left `partial` is never adjudicated.
* Report progress with one short call at each stage:
  `python3 -I scripts/batch_25/heartbeat.py <programme dir> <A1|A2|A3|B> <searching|reading|extracting|writing|done> <claims so far> "<a few words>"`.
  The dashboard shows it.

## Direction, scratch files and the audit record

* Every claim entry carries `"supports_mechanism"`, explicitly `true` or `false`. Set `false` on any claim
  whose own text reports opposite, null, negative or attribution-contradicting
  evidence for this programme. The runner counts every claim as support unless
  you say otherwise, so an unmarked adverse claim inflates the programme's
  independent-support and source counts. Keep adverse material you also want
  Phase B to see in a top-level `counter_evidence_for_phase_b` list as well.
* Put scratch scripts and downloads under `/tmp/<your conversation_id>`, never
  in the repository. Only your one output JSON is written there.
* `agent_audit_trail` is normalised by the assembler. Keep to the fields shown
  below; anything extra is preserved under notes, not lost.
* The Open Targets v4 schema no longer has `Target.knownDrugs`; use
  `drugAndClinicalCandidates`. Reactome's REST API and CPTAC/PDC and PaxDb are
  refused by the network policy: use the `sci-bio-pathways` skill for Reactome,
  and report CPTAC/PaxDb as a gap, not a negative result. The PubMed MCP
  rate-limits parallel calls, so Europe PMC and NCBI E-utilities by `curl` are
  more reliable for era-stratified passes.

## Your tools

`mcp__Undermind__*` (see above), `mcp__PubMed__*` for PubMed and PubMed Central full text, `mcp__bioRxiv__*`
for preprints, `mcp__Clinical_Trials__*` for ClinicalTrials.gov v2,
`mcp__ChEMBL__*` for mechanism and bioactivity, `WebSearch` and `WebFetch`.
Europe PMC is at `https://www.ebi.ac.uk/europepmc/webservices/rest/search`
and its full text at `.../{PMCID}/fullTextXML`; Open Targets GraphQL is at
`https://api.platform.opentargets.org/api/v4/graphql`; OmniPath is at
`https://omnipathdb.org` and every request carries `license=commercial`.
`curl` works for those four hosts.

## The four roles

### A1, Literature Researcher
Write `phase_a_literature.json`. Cover the whole sender to signal to receiver
axis, and every downstream gene the brief lists. Aim for at least 6 unique
primary sources (not reviews) and at least 1 read as `full_text_xml`. For each
claim give the genes and cell types it speaks to, so the adjudicator can match
it to the programme's members.

### A2, Causal and Tractability Researcher
Write `phase_a_causal.json`. Establish the directed causal path from
independent literature and, where relevant, matched registry trials, and say
plainly where the path only recovers the prior mask. The OmniPath edges, the
SIGNOR edges and the Open Targets tractability and clinical-candidate records
are already written for you as scripted claims in `registry_claims.json`
(flagged `PRIOR_RECOVERY` where they restate the prior). Do not retype them and
do not count them in your claim budget. Spend your budget on independent
evidence: perturbation or functional studies of the directed path, competing
ligands, cell-type attribution, and clinical or safety precedence.

### A3, Orthogonal Programme-as-Unit Researcher
Write `phase_a_orthogonal.json`. Judge the programme as a module, not gene by
gene: does it recur in published single-cell and spatial atlases of this
tissue and disease, and does protein-level evidence from the Human Protein
Atlas core data or CPTAC support it? Weighting is asymmetric for secreted
paracrine ligands: absent protein evidence for a secreted ligand in the sender
cell is not a veto, and you must say so rather than scoring it down.

### B, Adversarial Cross-Examiner
Write `phase_b_adversarial.json`. Start from `phase_a_claim_table.md`, a compact
table of every Phase A claim with its id, source, depth, direction and claim
text; open the Phase A JSON files only for the full passage of a claim you mean
to attack. Audit the claims. For each weak claim, name it in `targeted_weak_claims` with its claim id,
its source id, the weakness type and your critique. Weaknesses worth finding:
clinical safety blind spots, in vitro results carried to a clinical conclusion,
uncontrolled upstream collinearity, observational misattribution of the sender
cell, and evidence of the opposite functional direction. Separately sweep
ClinicalTrials.gov v2 for terminated and withdrawn trials of these targets in
this indication. Return at least 4 challenges spanning clinical safety or
efficacy, competing ligands, cellular attribution, and spatial or functional
contradiction. A `CRITICAL` challenge forces `REJECT`, so use it only for
evidence that genuinely refutes the hypothesis.

## Output format

Write one JSON file, UTF-8, at the path your prompt names. Its shape:

```json
{
  "literature_claims": [
    {
      "source_type": "pubmed",
      "source_id": "PMID:39123456",
      "title": "Paper title as published",
      "claim_text": "One sentence, in your own words, of what this source establishes.",
      "verbatim_quote": "an exact substring of source_passage",
      "source_passage": "The surrounding passage, copied exactly from the source.",
      "retrieval_depth": "full_text_xml",
      "confidence": 0.85,
      "target_genes": ["SPP1", "CD44"],
      "target_cell_types": ["Macrophage", "EMT"],
      "supports_mechanism": true
    }
  ],
  "status": "complete",
  "agent_audit_trail": {
    "agent_role": "literature_researcher",
    "conversation_id": "<programme id>_A1",
    "delegation_contract": "scripts/batch_25/WORKER_CONTRACT.md#a1-literature-researcher",
    "queries_executed": ["the queries you actually ran"],
    "era_strata": {"2024_2026": 4, "2019_2023": 3, "pre_2019": 1},
    "claims_returned": 8,
    "claims_rejected_by_self": 2,
    "notes": "What you could not find, and any shortfall against the depth floors."
  }
}
```

`phase_a_causal.json` uses the key `causal_claims` and each entry may add
`"circularity_flag": "PRIOR_RECOVERY"`. `phase_a_orthogonal.json` uses
`orthogonal_claims` and may add `"protein_asymmetric_boost": true` and
`"protein_corroboration_summary": "..."` at the top level.
`phase_b_adversarial.json` uses `adversarial_challenges`, each entry being:

```json
{
  "category": "clinical_failure_or_safety",
  "description": "What the weakness is.",
  "severity": "MAJOR",
  "source_id": "NCT01234567",
  "verbatim_quote": "an exact substring of source_passage",
  "source_passage": "The surrounding passage, copied exactly.",
  "suggested_revision": "The counter-experiment or reformulation you recommend.",
  "targeted_weak_claims": [
    {
      "target_claim_id": "deep_lit_003",
      "target_source_id": "PMID:39123456",
      "weakness_type": "in_vitro_to_clinical_gap",
      "critique_summary": "One or two sentences."
    }
  ]
}
```

`phase_b_adversarial.json` also carries a top-level `direction_corrections`
object, claim id to one-sentence reason, naming every Phase A claim whose own text
contradicts the specified sender, receiver, sign or direction but which its worker
left as support (or which one worker marked as support in one file and as against in
another). The assembler marks those claims as not supporting the mechanism. Add
`"status": "complete"` to the file as well.

Claim ids are assigned by the runner in file order: the nth entry of
`literature_claims` becomes `deep_lit_00n`, of `causal_claims`
`deep_causal_00n`, of `orthogonal_claims` `deep_orth_00n`. Use those ids when
you link a weak claim.

## When you finish

Reply with at most eight lines: the file you wrote, how many claims it holds,
how many had full text, the era split, and anything you could not establish.
Do not paste the JSON into your reply.
