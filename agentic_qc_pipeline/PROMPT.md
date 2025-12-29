# Agentic QC Pipeline - Development Prompt (v5.0 Diagnostic Focus)

This document contains the prompts and instructions used to develop this diagnostic-focused pipeline, enabling reproducibility and future improvements.

## Pipeline Philosophy (v5.0)

This is a **DIAGNOSTIC pipeline**, not a parameter optimization pipeline. The goal is to:
1. Comprehensively identify batch effect drivers
2. Evaluate ALL combinations of batch correction methods × covariates
3. Provide detailed scIB-metrics comparisons with visualizations
4. Use consistent parameters (fixed PCs) for fair comparison

## Core Requirements (v5.0)

### 1. Normalization Strategy
```
PRIMARY NORMALIZATION: sqrt transformation
- Compute: sqrt(counts * 10000 / total_counts_per_cell)
- Store in .layers['sqrt_norm']
- Use for PCA and downstream analysis
- PRESERVE raw counts in .X (final object must have raw counts, not log)

SECONDARY: log normalization (for compatibility)
- Compute: log1p(counts * 10000 / total_counts_per_cell)
- Store in .layers['log_normalized']
- Do NOT use as primary normalization
```

### 2. Fixed Parameters (No Optimization)
```
PCs: FIXED at 50
- No iterative testing
- Use 50 PCs for ALL analyses
- Ensures consistency across batch correction comparisons
- Rationale: This is diagnostic, not parameter tuning
```

### 3. HVG Optimization
```
Test multiple HVG counts: [1000, 2000, 3000, 5000, 8000]
- Calculate variance explained for each
- Consider biological variance vs technical variance
- Select optimal based on variance/complexity tradeoff
- Use variance explained as primary metric
```

### 4. Comprehensive Batch Correction Testing
```
Test ALL methods × ALL significant batch sources:
- Methods: BBKNN, Harmony
- Batch sources: ALL with >1% variance explained
- Create full matrix of combinations
- Example: 5 batch sources × 2 methods = 10 tests

Store ALL UMAPs:
- X_umap_uncorrected
- X_umap_bbknn_{batch_key1}
- X_umap_bbknn_{batch_key2}
- X_umap_harmony_{batch_key1}
- X_umap_harmony_{batch_key2}
- etc.
```

### 5. scIB-metrics Evaluation
```
For EACH method × covariate combination:
- silhouette_batch: batch mixing score
- pcr_batch: PC regression batch score  
- graph_conn: graph connectivity (optional)
- overall_score: composite metric

Create comprehensive visualizations:
- Heatmap: all methods × covariates × metrics
- Bar plots: individual metrics across methods
- UMAP grids: side-by-side visual comparison
```

### 6. Visualization Standards
```
UMAP Legends:
- Show legend for categorical variables with ≤20 categories
- For >20 categories: show text annotation "N categories (legend omitted)"
- Never show legend for 'sample' if >20 samples

Colormaps:
- Continuous variables: 'RdPu'
- Categorical variables: 'tab20'

UMAP Grids:
- Create one grid per batch covariate
- Show uncorrected + all correction methods
- Include titles indicating method used
```

## Original Development Request (v1.0-v3.0)

```
Update the existing agentic_qc_pipeline.py script to incorporate the new workflows
from these two notebooks:
- 230828_basic_QC_and_scrublet_merged_23-0092.ipynb (QC + scrublet)
- 230830_bbknn_23-0092_CB_diagnostic_manifold.ipynb (BBKNN batch diagnostics)

Input data: /home/cartalop/github/HCA_Heart/data/hca_heart_immune_download.h5ad

Use Single-Cell Best Practices for thresholds and parameters.
Run autonomously without asking for permission.
```

## User Feedback Incorporated (v3.0)

1. **No confirmation prompts**: Run autonomously without asking for permission
2. **Package management**: Install required packages at the start
3. **Small sample handling**: Remove samples with <N cells instead of switching to coarser batch key
4. **Visualization standards**:
   - RdPu colormap for continuous variables
   - tab20 colormap for categorical variables
   - Always include legends (when appropriate)
5. **Iterative optimization**: Automatically iterate instead of just suggesting
6. **HVG testing**: Test ranges 3000, 5000, 8000

## v4.0 Enhancement Request

```
I need the pipeline to be part of the main repo, not just part of S2, so the folder
should be put in /home/cartalop/github/HCA_Heart.

Also, I need it to produce timestamped objects. When you are running through
different steps, saving different objects, these should have information embedded
such as user, date, and timestamp. Like hca_heart_immune_timestamp_username_QCed.h5ad.

It would also be interesting if you identify more than one source of batch.
For instance, sample may be the first one, but cell_source may also be one.
The pipeline would be more powerful if it will identify more than one batch sources
and runs bbknn iteratively on more than one batch sources.

Since you are running bbknn, it would be good to also include Harmony in the pipeline.
That way, you could also compare among methods, not just batch keys.

Finally, we should also include the scib-metrics benchmark to evaluate success or
failure for batch correction based on the best metrics.

Please modify the pipeline with these additions and update the code and prompt.
```

## v5.0 Diagnostic Focus Request

```
I need to engineer a prompt that executes the following pipeline in an agentic manner.
My goal with this pipeline is not just to run the workflow for single cell QC, 
batch effect driver identification, and scIB-metrics evaluation, but to ask the agent 
to optimise the steps that need optimisation.

This is a diagnostic pipeline, so there is no need to optimise the number of PCs to 
be used. Rather I would like to optimise the selection of HVGs, identification of the 
covariates that are most likely driving batch effect, and an evaluation of the batch 
correction with bbknn and harmony.

At the end I want a report that includes the scIB-metrics plots for each method and 
covariate corrected (bbknn_donor, harmony_donor, etc etc).

The pipeline needs to be modified accordingly to do this, and remove the unnecessary 
PC optimisation (just go with 50 pcs). The UMAPs need to show a legend with colours 
corresponding to each category inside the covariate (maybe with exception of samples 
because there are too many).

Additionally, please use sqrt_norm whenever you need to normalise the data, and make 
sure that the final object contains raw counts, not log-transformed.
```

## Key Implementation Decisions (v5.0)

### 1. Timestamped Output Filenames
Format: `{base_name}_{YYYYMMDD_HHMMSS}_{username}_{step}.h5ad`

```python
def generate_output_filename(base_name: str, step: str, extension: str = 'h5ad') -> str:
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    username = os.environ.get('USER', 'unknown')
    return f"{base_name}_{timestamp}_{username}_{step}.{extension}"
```

### 2. Sqrt Normalization (Primary)
- PRIMARY: sqrt(counts * 1e4 / size_factors) → stored in .X and .layers['sqrt_norm']
- SECONDARY: log1p(counts * 1e4 / size_factors) → stored in .layers['log_normalized']
- RAW: unchanged counts → stored in .layers['counts'] and restored to .X at end
- FINAL: .X contains raw counts, .raw contains raw counts, sqrt_norm in layer

### 3. Fixed PCA for Diagnostic Consistency
- n_pcs = 50 (FIXED)
- No optimization loop
- Rationale: Enables fair comparison across batch correction methods

### 4. HVG Optimization Strategy
```python
hvg_candidates = [1000, 2000, 3000, 5000, 8000]
for n_hvg in hvg_candidates:
    # Test each
    variance_explained = calculate_variance(n_hvg)
    
# Select based on variance/complexity tradeoff
best_hvg = select_optimal(hvg_evaluations)
```

### 5. Multi-Batch Source Identification
- Identify ALL categorical columns with 2-150 unique values
- Exclude biological annotations (cell_type, cluster, etc.)
- Calculate variance explained by each in PC space (using 20 PCs for diagnostic)
- Rank by variance explained
- Consider significant if variance explained > 1% (more sensitive threshold)

```python
def identify_batch_sources(adata, candidate_columns=None) -> List[BatchEffectSource]:
    # Uses ANOVA on PC embeddings to rank batch sources
    # Threshold: 1% variance = significant (diagnostic sensitivity)
```

### 6. Comprehensive Batch Correction Matrix
- Test EVERY method on EVERY significant batch source
- Methods: BBKNN, Harmony
- No limits on number of sources (test ALL)
- Store ALL UMAPs for visualization

```python
for source in significant_sources:  # ALL sources, not just top 3
    for method in ['bbknn', 'harmony']:
        result = run_correction(method, source)
        results.append(result)
        store_umap(result)
```

### 7. scib-metrics Evaluation
Metrics used:
- `silhouette_batch`: Measures batch mixing (higher = better mixing)
- `pcr_batch`: PC regression score for batch effects (lower = better)
- `overall_score`: Composite (0.5 * sil_batch + 0.5 * (1 - pcr_batch))

Success threshold: overall_score > 0.3 (diagnostic, not production)

### 8. Comprehensive Visualization Output

```
Output files:
- qc_metrics_violin.png: QC metric distributions
- counts_vs_mito.png: Scatter plot
- hvg_optimization.png: HVG variance explained curve
- batch_sources_ranking.png: Bar plot of variance explained
- scib_metrics_heatmap.png: Full matrix of method × covariate × metric
- scib_metric_silhouette_batch.png: Bar plot for silhouette scores
- scib_metric_pcr_batch.png: Bar plot for PCR scores
- scib_metric_overall_score.png: Bar plot for overall scores
- umap_grid_{batch_key}.png: Grid showing all methods for each batch key
- diagnostic_report_*.md: Comprehensive markdown report
```

### 9. Intelligent Legend Handling

```python
def create_umap_with_legend(ax, adata, umap_key, color_key, title, max_categories=20):
    # Show legend only if ≤ max_categories
    # Otherwise show text: "N categories (legend omitted)"
    # Special handling for 'sample' (often >20)
```

## Pipeline Architecture (v5.0)

```
┌─────────────────────┐
│   Load Data         │
│   Store raw counts  │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   QC Filtering      │
│   - MAD-based       │
│   - Remove small    │
│     samples         │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Doublet Detection │
│   - Per-sample      │
│   - Scrublet        │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   HVG Optimization  │
│   Test: 1k, 2k,     │
│   3k, 5k, 8k        │
│   Select: best      │
│   variance/         │
│   complexity        │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Normalization     │
│   PRIMARY: sqrt     │
│   SECONDARY: log    │
│   PRESERVE: counts  │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Cell Cycle Score  │
│   (on raw counts)   │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   PCA (FIXED 50)    │
│   - On sqrt_norm    │
│   - No optimization │
│   - Store uncorrect │
│     UMAP            │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Batch Source ID   │
│   - Identify ALL    │
│   - Rank by var     │
│   - >1% = signif.   │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Batch Correction  │
│   COMPREHENSIVE:    │
│   ALL methods ×     │
│   ALL sources       │
│   - BBKNN           │
│   - Harmony         │
│   Store ALL UMAPs   │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   scIB Evaluation   │
│   For EACH combo:   │
│   - silhouette      │
│   - pcr_batch       │
│   - overall         │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Visualizations    │
│   - Heatmaps        │
│   - UMAP grids      │
│   - Bar plots       │
│   - Legends         │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│   Final Output      │
│   - Restore raw     │
│     counts to .X    │
│   - Remove doublets │
│   - Save with ALL   │
│     UMAPs           │
│   - Generate report │
└─────────────────────┘
```

## Testing the Pipeline

```python
# Test run with HCA Heart data
python agentic_qc_pipeline.py \
    /home/cartalop/github/HCA_Heart/data/hca_heart_immune_download.h5ad \
    -o /home/cartalop/github/HCA_Heart/agentic_qc_pipeline/test_output \
    --name hca_heart_immune
```

## Expected Outputs

1. **Data file**: `hca_heart_immune_{timestamp}_{user}_diagnostic.h5ad`
   - .X contains raw counts
   - .raw contains raw counts
   - .layers['sqrt_norm'] contains sqrt-normalized data
   - .layers['log_normalized'] contains log-normalized data
   - .obsm contains ALL UMAP embeddings (uncorrected + all corrections)

2. **Visualizations**:
   - QC metrics plots
   - HVG optimization curve
   - Batch source ranking
   - scIB-metrics heatmap (methods × covariates × metrics)
   - Individual metric bar plots
   - UMAP grids for each batch covariate

3. **Report**: `diagnostic_report_{timestamp}_{user}_report.md`
   - Summary of all steps
   - HVG selection table
   - Batch sources table
   - Batch correction results table
   - Autonomous decisions log

4. **State**: `hca_heart_immune_{timestamp}_{user}_state.json`
   - Full pipeline state
   - All parameters
   - All metrics
   - All decisions

## Dependencies

Core:
- scanpy >= 1.9
- anndata >= 0.8
- numpy, pandas, scipy
- matplotlib, seaborn

Batch correction:
- bbknn >= 1.5
- harmonypy >= 0.0.9

Evaluation:
- scib-metrics >= 0.4
- scikit-learn >= 1.0

QC:
- scrublet

## Critical Reminders for AI Agents

1. **NEVER optimize PCs** - always use 50
2. **ALWAYS use sqrt_norm** for PCA and analysis
3. **ALWAYS restore raw counts** to .X before saving
4. **TEST ALL combinations** - this is diagnostic, not selective
5. **CREATE ALL visualizations** - comprehensive reporting
6. **LEGEND handling** - smart based on number of categories
7. **PRESERVE raw counts** - critical for downstream analysis

## Future Improvements

1. Add scVI/scANVI integration methods
2. Add more scIB-metrics (biological conservation)
3. Add interactive HTML reports
4. Support for multi-modal data
5. Add trajectory analysis metrics
6. GPU acceleration for large datasets

## Version History

- **v5.0** (Current): Diagnostic focus, fixed PCs, sqrt normalization, comprehensive testing
- **v4.0**: Multi-batch detection, Harmony integration, scib-metrics, timestamped outputs
- **v3.0**: Iterative optimization, autonomous execution, improved visualizations
- **v2.0**: BBKNN integration, cell cycle scoring
- **v1.0**: Basic QC and scrublet
