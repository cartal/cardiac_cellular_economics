# Running the skill on the 10x Xenium human breast cancer section

These three scripts turn the public Xenium Prime 5K FFPE human breast cancer
dataset into a `Cohort` the executor can run on. They are kept out of the
package because they are specific to one public dataset and its file layout.

```bash
B=https://cf.10xgenomics.com/samples/xenium/3.0.0/Xenium_Prime_Breast_Cancer_FFPE/Xenium_Prime_Breast_Cancer_FFPE
mkdir -p data/raw/xenium_prime5k && cd data/raw/xenium_prime5k
curl -L -o cell_feature_matrix.h5 "${B}_cell_feature_matrix.h5"
curl -L -o cells.csv.gz            "${B}_cells.csv.gz"
curl -L -o transcripts.parquet     "${B}_transcripts.parquet"   # 1.7 GB
```

Then, with the paths at the top of each script pointed at that folder:

```bash
python3 scripts/xenium/extract_wholecell.py   # counts for the marker subset
python3 scripts/xenium/extract_nucleus.py     # nucleus-assigned counts, FOV ids
python3 scripts/xenium/build_cohort.py        # cell types, niches, blocks
```

## What is derived rather than given

The dataset ships no cell-type labels and no niches, and NicheCompass's own
niche assignment needs a trained model and a GPU. So:

- **Cell types** are the argmax of z-scored marker-set means, over cells with at
  least 20 gene counts. About half the cells fall below that floor or match no
  set and stay `Unassigned`.
- **Niches** are k-means over each cell's neighbourhood composition, 30 nearest
  neighbours, 10 clusters, untyped neighbours excluded from the vector.
- **Replication blocks** are a 6 x 6 grid over the section, not donors. One
  section has no donors. The instrument's 353 fields of view are too small: the
  median one holds about twelve endothelial cells, below the pre-registered
  floor of fifty per block. Leave-one-block-out is weaker than
  leave-one-donor-out and should be read that way.
- **Progression** is not tested. One section has no progression axis, and
  deriving one from the data would turn that gate into a composition test in
  disguise, so the specification pre-registers `test_progression_association`
  as False.
- **Segmentation spillover** is not tested either, because the architecture's
  scope assumption is that it was corrected upstream. The nucleus-assigned
  counts are extracted anyway, so `--test-spillover` works on raw data.

## The run

```bash
python3 -m nichecompass_agent.main spatial-test \
    --fixture data/batch_25/05_hbc_vegfa_combined_gp.json \
    --cohort data/cohorts/xenium_cohort.npz \
    --output-dir output/vegfa_xenium \
    --niche "Myofibroblast CAF+Macrophage Myeloid" \
    --reference Myofibroblast_CAF --no-progression --permutations 199 --seed 7

python3 -m nichecompass_agent.main run \
    --fixture output/vegfa_xenium/fixture_with_computed_statistics.json \
    --output-dir output/vegfa_xenium --offline --thread-id vegfa_xenium
```
