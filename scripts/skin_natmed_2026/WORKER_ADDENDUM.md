# Skin run addendum to the Tier 2 worker contract

Read `scripts/batch_25/WORKER_CONTRACT.md` in full first. Everything in it holds.
This file states only what differs for the Steele 2026 human skin niches, and it
wins where the two disagree.

## What this run is

Source: Steele et al., "Single-cell and spatial transcriptomic atlas of skin
pathological niches", Nature Medicine 2026, doi 10.1038/s41591-026-04738-3,
PMID 43167388, PMC13863472, CC BY 4.0. The article decodes 26 niches in roughly
3.7 million human skin cells. Four disease-enriched niches are under full Tier 2
examination, one isolated set of four workers each. You work on one niche and
must not read or ask about any other.

Diseases: atopic dermatitis (MONDO:0004979, EFO:0000274) and, for the
`T zone-like` niche only, also psoriasis (MONDO:0005083, EFO:0000676). Where the
batch contract says "breast cancer trials", read "atopic dermatitis or psoriasis
trials".

## Gene symbol reconciliation

The article writes the protein names PD-L1 and PD-L2. The HGNC symbols are
CD274 and PDCD1LG2, and the sealed specification uses the symbols. A quote that
says PD-L1 supports a claim about CD274; say so in the claim text rather than
altering the quote. The same holds for pIgR and PIGR.

## The three healthy safety comparators

`data/skin_natmed_2026/safety_comparators.json` holds the article's healthy
`small_blood_vessel`, `large_blood_vessel` and `perineural` niches and the genes
it names in each. The Phase B worker must use them. On-target, off-disease
liability in homeostatic skin is a first-class falsification dimension here, not
an afterthought. The clearest instance is already computed for you: CCL19 is
named both in the disease niches `sebaceous_immune` and `T zone-like` and in the
healthy `small_blood_vessel` niche, so any CCL19-directed hypothesis must answer
what blocking it does to normal perivascular skin. `sebaceous_duct` is a healthy
and disease niche that holds the highest epidermal T_RM_IL13+ prevalence in
long-term remission, so it is the homeostatic comparator for `sebaceous_immune`.

## De novo unmasked members

Three of the four niches carry genuine de novo add-on members, and the de novo
coverage floor of 75 per cent is enforced, not waived. A de novo member is
covered only when a verified claim names it in `target_genes`, so spend claims
on them:

* `sebaceous_immune`: ALDH1A1, FADS2, PNPLA3. All three must be covered.
* `T zone-like`: CCL19, CCL17, CCL22. All three must be covered. These are
  tagged de novo because the article attributes them to a MintFlow
  microenvironment-induced gene programme, not to a NicheCompass prior mask,
  although all three are also OmniPath ligands. Evidence that merely restates
  OmniPath or NicheNet for them is still `PRIOR_RECOVERY`.
* `plasma_cell_rich`: PIGR. It must be covered.
* `epidermal_APChi`: none. The article names only ITGAM and ITGAX, both
  prior-mask receptors, so this niche cannot satisfy the floor. Report that as a
  shortfall. Do not invent a de novo member to close it.

## The replication caveat on epidermal_APChi

The article states, of the validation dataset: "Although we did not identify the
epidermal_APC hi niche, overall this suggests robustness of our identified niches
across both different datasets and niche identification methodologies." The
fixture encodes that failure as a failed leave-one-donor-out sign-consistency
gate, so the niche is expected to be rejected on the spatial gates. The Phase B
worker for this niche must treat non-replication as one of its four required
falsification dimensions and must find out whether any independent human skin
dataset recovers an equivalent focal epidermal myeloid niche.

## The four required Phase B falsification dimensions

Every Phase B worker returns challenges spanning all four, with
`targeted_weak_claims` linked to Phase A claim ids:

1. Clinical trial failure or safety in atopic dermatitis or psoriasis, screened
   live against ClinicalTrials.gov API v2 for TERMINATED, WITHDRAWN and
   SUSPENDED studies.
2. Competing niche drivers: IL-13, IL-4, IL-17, IL-23 and TSLP. These are the
   established axes in these two diseases, with approved drugs against each, so
   the burden is to show the niche axis is not simply their downstream readout.
3. Cellular or homeostatic overlap with the healthy comparators above.
4. Replication failure, which is mandatory for `epidermal_APChi` and should be
   checked for the rest.

`prefetch.json` already holds the live trial sweep for the sealed genes. One
terminated trial is already on file for `T zone-like`: NCT05399368, RPT193, an
oral CCR4 antagonist in atopic dermatitis. Judge it, do not merely count it.
Where a gene returned no stopped trial, that is a true zero for that gene as an
intervention term; widen the sweep to the drug class yourself and say what you
searched.

## Spatial statistics are declared, not computed

The published niche assignments were not released as an AnnData object carrying
the NicheCompass latent space, so no spatial statistic was computed for this
atlas. Every value under `aggregate_statistics` is a declared input field and
carries no evidential weight. Do not cite one as a finding, and do not treat a
passed spatial gate as evidence. The single exception is the failed gate on
`epidermal_APChi`, which encodes the article's own replication statement.

## Undermind

Deep searches for three of the four niches were launched in the workspace
`e833e44f-9619-44c6-9f1c-13254befbe64`:

* `sebaceous_immune`: "sebaceous duct IL15 CCL19 resident memory T cells atopic dermatitis"
* `t_zone_like`: "FRC-like fibroblast CCL19 CCL17 CCL22 perivascular T zone atopic dermatitis psoriasis"
* `plasma_cell_rich`: "eccrine sweat gland CCL28 CCL20 pIgR plasma cell humoral niche skin"

The account reached its free usage limit before a fourth could be launched, so
`epidermal_apchi` has no deep search; use the local index and the digest, and
report the absence as a gap. Treat Undermind output as leads only: add the DOIs
to the local index with `passages.py add` and quote from the index, never from
an Undermind answer.

## Paths for this run

Programme directory: `output/skin_natmed_2026/<niche>/`, where `<niche>` is one
of `sebaceous_immune`, `t_zone_like`, `plasma_cell_rich`, `epidermal_apchi`.
The scripts are shared with the batch run, so they are still called as
`python3 -I scripts/batch_25/passages.py <command> output/skin_natmed_2026/<niche> ...`.
