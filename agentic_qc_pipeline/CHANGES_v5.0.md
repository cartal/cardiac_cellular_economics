# Agentic QC Pipeline v5.0 - Modification Summary

## Overview
This is a diagnostic-focused version of your single-cell QC pipeline. The major changes shift the focus from parameter optimization to comprehensive batch effect evaluation.

## Key Changes from v4.0 → v5.0

### 1. **Normalization Strategy** (CRITICAL)
- **OLD**: Log normalization as primary
- **NEW**: sqrt normalization as primary
  - sqrt(counts * 1e4 / size_factors) stored in .X and .layers['sqrt_norm']
  - Log normalization still available in .layers['log_normalized']
  - **FINAL OUTPUT**: Raw counts restored to .X (not log-transformed!)

### 2. **PC Selection** (MAJOR SIMPLIFICATION)
- **OLD**: Iterative testing [30, 50, 75, 100], select best
- **NEW**: Fixed at 50 PCs (no optimization)
- **Rationale**: Diagnostic consistency - enables fair comparison across batch corrections

### 3. **HVG Selection** (EXPANDED)
- **OLD**: Test [3000, 5000, 8000]
- **NEW**: Test [1000, 2000, 3000, 5000, 8000]
- More granular optimization
- Selection based on variance/complexity tradeoff

### 4. **Batch Correction Testing** (COMPREHENSIVE)
- **OLD**: Top 3 batch sources only
- **NEW**: ALL significant batch sources (>1% variance)
- **OLD**: Limit testing for efficiency
- **NEW**: Full matrix - every method × every covariate
- **Example**: 5 sources × 2 methods = 10 tests, 10 UMAPs

### 5. **Batch Detection Sensitivity**
- **OLD**: 10% variance threshold
- **NEW**: 1% variance threshold (more sensitive for diagnostics)

### 6. **UMAP Visualizations** (ENHANCED)
- **NEW**: Intelligent legend handling
  - Show legend if ≤20 categories
  - Omit if >20 categories (show count instead)
  - Prevents cluttered visualizations
- **NEW**: Comprehensive UMAP grids
  - One grid per batch covariate
  - Shows ALL correction methods side-by-side

### 7. **scIB-metrics Visualizations** (NEW)
- **NEW**: Heatmap showing full method × covariate × metric matrix
- **NEW**: Individual bar plots for each metric
- **NEW**: Color-coded for easy interpretation

### 8. **Output Structure**
- More descriptive filenames: `_diagnostic.h5ad` instead of `_QCed.h5ad`
- Enhanced markdown report with diagnostic focus
- All intermediate steps preserved for inspection

## File Changes

### Modified Files:
1. **agentic_qc_pipeline.py** (MAJOR REWRITE)
   - New normalization functions (sqrt-based)
   - Removed PC optimization loop
   - Enhanced HVG testing
   - Comprehensive batch correction matrix
   - New visualization functions
   - Smart UMAP legend handling

2. **PROMPT.md** (COMPREHENSIVE UPDATE)
   - Added v5.0 section with diagnostic philosophy
   - Detailed normalization requirements
   - Fixed PC rationale
   - Comprehensive testing strategy
   - Visualization standards
   - Updated pipeline architecture diagram

3. **README.md** (MAJOR UPDATE)
   - New "Philosophy" section
   - Updated features list
   - Detailed output structure
   - scIB-metrics interpretation guide
   - Troubleshooting section
   - Advanced usage examples

### Unchanged Files:
4. **environment.yml** (NO CHANGES)
5. **requirements.txt** (NO CHANGES)

## Testing with Claude Code / Gemini Pro 2.5

The pipeline is designed to work autonomously with these AI coding assistants:

### For Claude Code:
```bash
claude code "Run the agentic QC pipeline on my dataset at /path/to/data.h5ad"
```

The agent will:
1. Read PROMPT.md to understand the workflow
2. Execute the pipeline autonomously
3. Make diagnostic decisions without asking
4. Generate comprehensive visualizations
5. Create detailed report

### For Gemini Pro 2.5:
```bash
# Similar autonomous execution
gemini "Execute the diagnostic QC pipeline on /path/to/data.h5ad with output to ./results"
```

## Key Advantages of v5.0

1. **Diagnostic Focus**: See ALL batch effects, not just the top few
2. **Fair Comparison**: Fixed PCs ensure methods compared on equal footing
3. **Comprehensive**: No combinations skipped for efficiency
4. **Visual**: Extensive plots for interpretation
5. **Reproducible**: All decisions logged with rationale
6. **Flexible**: Raw counts preserved for downstream reanalysis

## What to Expect in Output

### New Visualizations:
- `hvg_optimization.png` - Curve showing variance vs. HVG count
- `scib_metrics_heatmap.png` - Full matrix comparison
- `scib_metric_silhouette_batch.png` - Batch mixing scores
- `scib_metric_pcr_batch.png` - PC regression scores
- `scib_metric_overall_score.png` - Composite scores
- `umap_grid_{batch_key}.png` - Side-by-side method comparison

### Enhanced Report:
The markdown report now includes:
- HVG selection table with variance explained
- Comprehensive batch source ranking (top 10)
- Full batch correction results matrix
- Detailed decision log with timestamps and rationale

## Migration from v4.0

If you have existing v4.0 outputs:

### Data Compatibility:
- v5.0 outputs have raw counts in .X (different from v4.0)
- Use `.layers['log_normalized']` if you need log-normalized data
- Use `.layers['sqrt_norm']` for sqrt-normalized data (recommended)

### Workflow Changes:
- No need to specify n_pcs (always 50)
- More HVG values tested automatically
- More batch corrections tested (be prepared for longer runtime)

## Performance Considerations

### Runtime:
- v5.0 is slower than v4.0 (testing ALL combinations)
- Expect ~2-3x longer runtime for datasets with many batch sources
- Example: 5 batch sources = 10 tests vs. v4.0's 6 tests

### Memory:
- Similar to v4.0
- All UMAPs stored in memory (small overhead)
- Plan for 4-8GB RAM per 10k cells

## Recommended Workflow

1. **Initial run**: Full diagnostic with v5.0
   ```bash
   python agentic_qc_pipeline.py data.h5ad -o ./diagnostic_output
   ```

2. **Review outputs**: Check all visualizations
   - `scib_metrics_heatmap.png` for overall view
   - `umap_grid_*.png` for visual comparison
   - `diagnostic_report_*.md` for details

3. **Select best correction**: Based on metrics + visual inspection
   ```python
   import scanpy as sc
   adata = sc.read_h5ad("output/dataset_diagnostic.h5ad")
   # Use the UMAP from best method
   adata.obsm['X_umap'] = adata.obsm['X_umap_harmony_donor']
   ```

4. **Downstream analysis**: Use raw counts from .X
   ```python
   # adata.X already contains raw counts!
   # No need to convert back
   ```

## Summary

The v5.0 pipeline is optimized for **diagnostic evaluation** rather than **production processing**. It provides comprehensive insights into batch effects and correction methods, at the cost of longer runtime. This makes it ideal for:

- Exploring batch structure in new datasets
- Comparing batch correction methods
- Understanding batch effect drivers
- Making informed decisions about correction strategy

For production pipelines where you know the optimal parameters, you may want to create a streamlined version based on v5.0's diagnostic insights.
