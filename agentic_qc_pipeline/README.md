# Agentic QC Pipeline v5.0 - Diagnostic Focus

Autonomous diagnostic pipeline for single-cell RNA-seq batch effect evaluation, designed to comprehensively test batch correction methods and identify batch effect drivers.

## Philosophy

This is a **diagnostic pipeline**, not a parameter optimization pipeline. The goal is to:
- Comprehensively identify ALL batch effect drivers
- Test ALL combinations of methods × covariates
- Provide detailed scIB-metrics comparisons
- Use fixed parameters for fair comparison
- Generate extensive visualizations for interpretation

## Key Features

### Quality Control
- **MAD-based cell filtering**: Adaptive thresholds (5 MADs for counts/genes, 3 MADs for mitochondrial content)
- **Sample-wise doublet detection**: Per-sample scrublet, not per-dataset
- **Small sample removal**: Automatic removal of samples with <50 cells
- **Cell cycle scoring**: S-phase and G2M-phase gene scoring

### Normalization Strategy
- **PRIMARY**: sqrt transformation - `sqrt(counts * 1e4 / size_factors)`
  - Used for PCA and all downstream analysis
  - Stored in `.layers['sqrt_norm']`
- **SECONDARY**: log transformation (for compatibility only)
  - Stored in `.layers['log_normalized']`
- **RAW COUNTS**: Preserved in `.X` in final output
  - Also stored in `.raw` attribute
  - Critical for downstream reanalysis

### Feature Selection
- **HVG optimization**: Tests [1000, 2000, 3000, 5000, 8000] genes
- **Variance-based selection**: Chooses optimal variance/complexity tradeoff
- **Batch-aware**: Uses batch-corrected HVG selection when applicable

### Dimensionality Reduction
- **Fixed PCA**: Always 50 components (no optimization)
- **Rationale**: Ensures fair comparison across batch correction methods
- **Consistent embeddings**: All corrections use same PC space

### Batch Effect Identification (Diagnostic Focus)
- **Comprehensive detection**: Identifies ALL categorical variables
- **Variance quantification**: Calculates variance explained in PC space (using 20 PCs)
- **Sensitive threshold**: >1% variance = significant (diagnostic mode)
- **Intelligent ranking**: Prioritizes technical over biological variables
- **Exclusions**: Filters out cell type annotations automatically

### Batch Correction Testing (Comprehensive Matrix)
- **Full matrix evaluation**: ALL methods × ALL significant batch sources
- **Methods tested**: BBKNN, Harmony
- **scib-metrics evaluation**: Silhouette batch, PCR batch, composite score
- **All UMAPs preserved**: Every correction stored for visualization
- **Example**: 5 batch sources × 2 methods = 10 tests, 10 UMAPs generated

### Visualization Standards
- **UMAP legends**:
  - Shown for categorical variables with ≤20 categories
  - Omitted for >20 categories (with annotation)
  - Tab20 colormap for categories
- **Continuous variables**: RdPu colormap with colorbar
- **Comprehensive grids**: Side-by-side comparison of all methods
- **scIB-metrics plots**: Heatmap + individual bar plots

### Output
- **Timestamped filenames**: `{base}_{timestamp}_{username}_{step}.h5ad`
- **Raw counts in .X**: Final object ready for any downstream analysis
- **All UMAPs included**: Complete comparison set
- **Comprehensive report**: Markdown file with all results
- **State tracking**: JSON file with all decisions and parameters

## Installation

### Using conda/mamba (recommended)
```bash
mamba env create -f environment.yml
mamba activate agentic_qc
```

### Using pip
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage
```python
from agentic_qc_pipeline import run_full_pipeline

# Run with default settings
result = run_full_pipeline(
    input_path="/path/to/data.h5ad",
    output_dir="./diagnostic_output",
    base_name="my_dataset"
)
```

### Command Line
```bash
python agentic_qc_pipeline.py /path/to/data.h5ad -o ./output --name my_dataset
```

### Advanced Configuration
While the pipeline is designed to run autonomously, you can review the configuration in `SCBP_GUIDELINES` within the script if needed. Key defaults:
- **HVG candidates**: [1000, 2000, 3000, 5000, 8000]
- **PCs**: Fixed at 50
- **Batch significance threshold**: 1% variance
- **scIB-metrics threshold**: 0.3 overall score

## Output Structure

```
output_dir/
├── {base}_{timestamp}_{user}_diagnostic.h5ad     # Final processed object
│   ├── .X = raw counts (!)
│   ├── .raw = raw counts
│   ├── .layers['sqrt_norm'] = sqrt-normalized
│   ├── .layers['log_normalized'] = log-normalized  
│   ├── .layers['counts'] = raw counts backup
│   ├── .obsm['X_umap_uncorrected']
│   ├── .obsm['X_umap_bbknn_{batch_key1}']
│   ├── .obsm['X_umap_bbknn_{batch_key2}']
│   ├── .obsm['X_umap_harmony_{batch_key1}']
│   └── .obsm['X_umap_harmony_{batch_key2}']
│
├── diagnostic_report_{timestamp}_{user}_report.md  # Comprehensive report
├── {base}_{timestamp}_{user}_state.json            # Pipeline state
│
├── qc_metrics_violin.png                          # QC distributions
├── counts_vs_mito.png                             # QC scatter
├── hvg_optimization.png                           # HVG selection curve
├── batch_sources_ranking.png                      # Batch effect drivers
│
├── scib_metrics_heatmap.png                       # Full matrix view
├── scib_metric_silhouette_batch.png               # Individual metric
├── scib_metric_pcr_batch.png                      # Individual metric
├── scib_metric_overall_score.png                  # Individual metric
│
├── umap_grid_{batch_key1}.png                     # Comparison grid
├── umap_grid_{batch_key2}.png                     # Comparison grid
└── umap_grid_{batch_key3}.png                     # Comparison grid
```

## Batch Correction Evaluation

### scIB-metrics Used

| Metric | Description | Interpretation | Target |
|--------|-------------|----------------|---------|
| silhouette_batch | Batch mixing in embedding | Higher = better mixing | >0.5 |
| pcr_batch | PC regression batch score | Lower = less batch effect | <0.5 |
| overall_score | Composite (0.5×sil + 0.5×(1-pcr)) | Higher = better overall | >0.3 |

### Interpretation Guide

**Excellent correction** (overall_score > 0.7):
- Batches well-mixed in embedding space
- Minimal batch variance in PCs
- Biological signal preserved

**Good correction** (0.5 < overall_score ≤ 0.7):
- Reasonable batch mixing
- Some residual batch effects
- Usable for most analyses

**Moderate correction** (0.3 < overall_score ≤ 0.5):
- Partial batch correction
- Significant residual effects
- May need additional correction

**Poor correction** (overall_score ≤ 0.3):
- Limited batch mixing
- Strong residual batch effects
- Consider alternative approaches

## Autonomous Decision Making

The pipeline makes the following autonomous decisions:
1. **HVG selection**: Optimal number based on variance/complexity tradeoff
2. **Batch source identification**: All categorical variables ranked by variance
3. **Small sample removal**: Samples with <50 cells removed
4. **Batch correction selection**: Best method based on scIB-metrics
5. **Doublet removal**: Based on per-sample scrublet thresholds

All decisions are logged to `{base}_{timestamp}_{user}_state.json`.

## Understanding the Visualizations

### HVG Optimization Curve
- X-axis: Number of HVGs tested
- Y-axis: Variance explained
- Shows diminishing returns at higher HVG counts
- Selected point marked with vertical line

### Batch Sources Ranking
- Horizontal bar chart
- X-axis: Variance explained (%)
- Red bars: Significant sources (>1%)
- Gray bars: Non-significant sources
- Ordered by variance explained

### scIB-metrics Heatmap
- Rows: method_batchkey combinations (e.g., "bbknn_donor")
- Columns: Metrics (silhouette_batch, pcr_batch, overall_score)
- Colors: Green (good) → Yellow → Red (poor)
- Cell values: Actual metric scores

### UMAP Grids
- Shows all correction methods side-by-side for each batch covariate
- Colored by the batch covariate being evaluated
- Legends shown if ≤20 categories
- "Uncorrected" panel shows baseline

## Dependencies

### Core
- Python >= 3.9, <3.12
- scanpy >= 1.9
- anndata >= 0.8
- numpy >= 1.21
- pandas >= 1.3
- scipy >= 1.7

### Batch Correction
- bbknn >= 1.5
- harmonypy >= 0.0.9

### Evaluation
- scib-metrics >= 0.4
- scikit-learn >= 1.0

### QC & Visualization
- scrublet
- matplotlib >= 3.5
- seaborn >= 0.11
- umap-learn >= 0.5

## Citation

If using this pipeline, please cite:
- **Scanpy**: Wolf et al., Genome Biology (2018)
- **Single-Cell Best Practices**: Heumos et al., Nature Reviews Genetics (2023)
- **BBKNN**: Polański et al., Bioinformatics (2020)
- **Harmony**: Korsunsky et al., Nature Methods (2019)
- **scib-metrics**: Luecken et al., Nature Methods (2022)
- **Scrublet**: Wolock et al., Cell Systems (2019)

## Troubleshooting

### "harmonypy not installed"
```bash
pip install harmonypy
```

### "scib-metrics not installed"
```bash
pip install scib-metrics
```

### Out of memory errors
- Reduce HVG candidates to [2000, 3000, 5000]
- Process smaller batches
- Use a machine with more RAM

### Too many batch sources identified
- Increase significance threshold in SCBP_GUIDELINES
- Manually specify batch sources to test

### No batch effects detected
- Check if categorical variables are present in `.obs`
- Reduce significance threshold (currently 1%)
- Verify PCA ran successfully

## Differences from Previous Versions

### v5.0 (Current - Diagnostic Focus)
- **Fixed PCs**: No optimization, always 50
- **sqrt normalization**: Primary normalization method
- **Raw counts preserved**: .X contains raw counts in final output
- **Comprehensive testing**: ALL methods × ALL batch sources
- **Enhanced visualization**: UMAP grids with legends
- **HVG optimization**: More granular testing [1k, 2k, 3k, 5k, 8k]
- **Sensitive batch detection**: 1% threshold (was 10%)

### v4.0
- Multi-batch detection
- Harmony integration
- scib-metrics
- Timestamped outputs
- Limited to top 3 batch sources

### v3.0
- Iterative HVG optimization
- Iterative PC optimization
- Autonomous execution

## Best Practices

1. **Input data**: Provide raw counts in .X
2. **Sample metadata**: Ensure batch variables are categorical
3. **Resource allocation**: Allow 4-8GB RAM per 10k cells
4. **Review outputs**: Always check diagnostic report
5. **Interpretation**: Compare multiple metrics, not just overall score
6. **Downstream analysis**: Use raw counts from .X, not normalized data

## Advanced Usage

### Accessing Results Programmatically
```python
import scanpy as sc
import json

# Load results
adata = sc.read_h5ad("output/dataset_timestamp_user_diagnostic.h5ad")

# Access different normalizations
raw_counts = adata.X  # Raw counts
sqrt_norm = adata.layers['sqrt_norm']  # sqrt-normalized
log_norm = adata.layers['log_normalized']  # log-normalized

# Access UMAPs
uncorrected_umap = adata.obsm['X_umap_uncorrected']
bbknn_donor_umap = adata.obsm['X_umap_bbknn_donor']
harmony_donor_umap = adata.obsm['X_umap_harmony_donor']

# Load state
with open("output/dataset_timestamp_user_state.json") as f:
    state = json.load(f)
    
batch_sources = state['batch_sources']
corrections = state['batch_corrections']
decisions = state['decisions']
```

### Custom Visualization
```python
import matplotlib.pyplot as plt

# Compare two correction methods
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sc.pl.umap(adata, color='donor', use_raw=False, 
           basis='umap_bbknn_donor', ax=axes[0], show=False)
axes[0].set_title('BBKNN')

sc.pl.umap(adata, color='donor', use_raw=False,
           basis='umap_harmony_donor', ax=axes[1], show=False)
axes[1].set_title('Harmony')

plt.tight_layout()
plt.savefig('custom_comparison.png', dpi=150)
```

## Version History

- **v5.0** (December 2025): Diagnostic focus, fixed PCs, sqrt normalization, comprehensive testing
- **v4.0** (December 2025): Multi-batch detection, Harmony, scib-metrics, timestamped outputs
- **v3.0** (November 2025): Iterative optimization, autonomous execution
- **v2.0** (October 2025): BBKNN integration, cell cycle scoring
- **v1.0** (September 2025): Basic QC and scrublet

## Contributing

Suggestions for improvements:
1. Additional batch correction methods (scVI, scANVI)
2. More scIB-metrics (biological conservation metrics)
3. Interactive HTML reports
4. GPU acceleration
5. Multi-modal support

## License

This pipeline follows the licenses of its dependencies. See individual package documentation for details.

## Support

For issues, questions, or suggestions:
1. Check the troubleshooting section
2. Review the diagnostic report for specific errors
3. Examine the state JSON for decision rationale
4. Consult PROMPT.md for implementation details
