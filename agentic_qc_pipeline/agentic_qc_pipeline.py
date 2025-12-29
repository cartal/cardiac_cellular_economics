#!/usr/bin/env python3
"""
Agentic Single-Cell QC Diagnostic Pipeline v5.0
================================================

A fully autonomous diagnostic pipeline for single-cell RNA-seq data focusing on:
- Batch effect driver identification
- HVG optimization for biological variance
- Comprehensive batch correction evaluation (BBKNN vs Harmony)
- scIB-metrics benchmarking with detailed visualizations

Key Features:
-------------
1. MAD-based cell filtering with adaptive thresholds
2. Sample-wise doublet detection using scrublet
3. Cell cycle scoring (S and G2M phases)
4. sqrt normalization (preserves raw counts)
5. Iterative HVG selection optimization (1000, 2000, 3000, 5000, 8000)
6. Fixed PC count (50 PCs for diagnostic consistency)
7. Comprehensive batch source identification and ranking
8. Full matrix batch correction testing (all methods × all batch sources)
9. scib-metrics evaluation with visualization
10. Timestamped outputs with username and step descriptors

Usage:
------
    python agentic_qc_pipeline.py <input.h5ad> -o <output_dir>

Example:
--------
    python agentic_qc_pipeline.py /path/to/data.h5ad -o ./qc_output

Author: HCA Heart Project
Version: 5.0 (Diagnostic Focus)
Date: December 2025
"""

import os
import sys
import json
import logging
import warnings
import getpass
import time
import psutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any, Union
from dataclasses import dataclass, asdict, field

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from scipy.stats import median_abs_deviation
from scipy import sparse

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore', category=FutureWarning)
warnings.filterwarnings('ignore', category=UserWarning)
warnings.filterwarnings('ignore', category=DeprecationWarning)

# Configure logging (will be updated with file handler in setup_logging)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# =============================================================================
# Resource Tracking
# =============================================================================

class ResourceTracker:
    """Track computational resources and timing."""
    
    def __init__(self):
        self.start_time = time.time()
        self.step_times = {}
        self.step_memory = {}
        self.process = psutil.Process()
        
    def start_step(self, step_name: str):
        """Start timing a step."""
        self.step_times[step_name] = {'start': time.time()}
        self.step_memory[step_name] = {'start': self.process.memory_info().rss / 1024**3}  # GB
        
    def end_step(self, step_name: str):
        """End timing a step."""
        if step_name in self.step_times:
            self.step_times[step_name]['end'] = time.time()
            self.step_times[step_name]['duration'] = (
                self.step_times[step_name]['end'] - self.step_times[step_name]['start']
            )
        if step_name in self.step_memory:
            self.step_memory[step_name]['end'] = self.process.memory_info().rss / 1024**3
            self.step_memory[step_name]['delta'] = (
                self.step_memory[step_name]['end'] - self.step_memory[step_name]['start']
            )
            
    def get_total_time(self) -> float:
        """Get total elapsed time in seconds."""
        return time.time() - self.start_time
        
    def get_current_memory(self) -> float:
        """Get current memory usage in GB."""
        return self.process.memory_info().rss / 1024**3
        
    def get_report(self) -> Dict[str, Any]:
        """Generate resource usage report."""
        return {
            'total_time_seconds': self.get_total_time(),
            'total_time_formatted': f"{self.get_total_time()/60:.1f} minutes",
            'peak_memory_gb': max([m.get('end', 0) for m in self.step_memory.values()] + [0]),
            'current_memory_gb': self.get_current_memory(),
            'step_times': {k: v.get('duration', 0) for k, v in self.step_times.items()},
            'step_memory': {k: v.get('delta', 0) for k, v in self.step_memory.items()}
        }


def setup_logging(output_dir: str, base_name: str) -> str:
    """Setup file logging in addition to console logging."""
    os.makedirs(output_dir, exist_ok=True)
    
    log_filename = generate_output_filename(base_name, 'pipeline', 'log')
    log_path = os.path.join(output_dir, log_filename)
    
    # Create file handler
    file_handler = logging.FileHandler(log_path, mode='w')
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    
    # Add to logger
    logger.addHandler(file_handler)
    
    logger.info("=" * 80)
    logger.info("AGENTIC SINGLE-CELL QC DIAGNOSTIC PIPELINE v5.0")
    logger.info("=" * 80)
    logger.info(f"Log file: {log_path}")
    
    return log_path


# =============================================================================
# Utility Functions
# =============================================================================

def get_timestamp() -> str:
    """Get current timestamp in format YYYYMMDD_HHMMSS."""
    return datetime.now().strftime('%Y%m%d_%H%M%S')


def get_username() -> str:
    """Get current username."""
    return getpass.getuser()


def generate_output_filename(base_name: str, step: str, extension: str = 'h5ad') -> str:
    """
    Generate timestamped output filename.
    Format: {base_name}_{timestamp}_{username}_{step}.{extension}
    """
    timestamp = get_timestamp()
    username = get_username()
    return f"{base_name}_{timestamp}_{username}_{step}.{extension}"


# =============================================================================
# Data Classes for Structured Results
# =============================================================================

@dataclass
class BatchEffectSource:
    """Information about a batch effect source."""
    column: str
    n_batches: int
    variance_explained: float
    pc_contributions: Dict[str, float]
    rank: int
    is_significant: bool


@dataclass
class BatchCorrectionResult:
    """Result from a batch correction method."""
    method: str
    batch_key: str
    metrics: Dict[str, float]
    is_successful: bool
    umap_key: str


@dataclass
class HVGEvaluation:
    """Result from HVG testing."""
    n_hvg: int
    variance_explained: float
    biological_variance: float
    technical_variance: float
    is_optimal: bool


@dataclass
class EvaluationResult:
    """Structured result from evaluating a QC step."""
    step_name: str
    is_satisfactory: bool
    metrics: Dict[str, Any]
    issues: List[str]
    recommendations: List[str]
    parameters_used: Dict[str, Any]


@dataclass
class Decision:
    """Record of a decision made by the agent."""
    timestamp: str
    step: str
    action: str
    rationale: str
    parameters_before: Dict[str, Any]
    parameters_after: Dict[str, Any]
    metrics_before: Optional[Dict[str, Any]] = None
    metrics_after: Optional[Dict[str, Any]] = None


@dataclass
class AgentState:
    """Current state of the agentic pipeline."""
    input_file: str
    output_dir: str
    current_step: str
    iteration: int
    run_id: str
    username: str
    decisions: List[Decision] = field(default_factory=list)
    parameters: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    step_results: Dict[str, EvaluationResult] = field(default_factory=dict)
    batch_sources: List[BatchEffectSource] = field(default_factory=list)
    batch_corrections: List[BatchCorrectionResult] = field(default_factory=list)
    hvg_evaluations: List[HVGEvaluation] = field(default_factory=list)
    best_batch_correction: Optional[str] = None
    best_hvg: Optional[int] = None

    def add_decision(self, decision: Decision):
        self.decisions.append(decision)

    def to_dict(self) -> dict:
        return {
            'input_file': self.input_file,
            'output_dir': self.output_dir,
            'current_step': self.current_step,
            'iteration': self.iteration,
            'run_id': self.run_id,
            'username': self.username,
            'decisions': [asdict(d) for d in self.decisions],
            'parameters': self.parameters,
            'step_results': {k: asdict(v) for k, v in self.step_results.items()},
            'batch_sources': [asdict(b) for b in self.batch_sources],
            'batch_corrections': [asdict(b) for b in self.batch_corrections],
            'hvg_evaluations': [asdict(h) for h in self.hvg_evaluations],
            'best_batch_correction': self.best_batch_correction,
            'best_hvg': self.best_hvg
        }


# =============================================================================
# Single-Cell Best Practices Configuration - Diagnostic Focus
# =============================================================================

SCBP_GUIDELINES = {
    'filtering': {
        'min_genes': 200,
        'min_cells': 3,
        'nmads_counts': 5,
        'nmads_genes': 5,
        'nmads_mito': 3,
        'max_mito_pct': 20.0,
    },
    'doublet_detection': {
        'min_cells_per_sample': 50,
    },
    'hvg_candidates': [1000, 2000, 3000, 5000, 8000],  # More granular testing
    'embedding': {
        'n_pcs': 50,  # Fixed for diagnostic consistency
        'n_neighbors': 15,
        'min_dist': 0.3,
    },
    'batch_correction': {
        'neighbors_within_batch': 3,
        'min_cells_per_batch': 10,
        'methods': ['bbknn', 'harmony'],
        'significance_threshold': 0.01,  # 1% variance = significant batch effect
    },
    'evaluation': {
        'min_cells_retained_pct': 50,
        'max_cells_retained_pct': 95,
        'target_doublet_rate': (0.01, 0.15),
        'min_genes_median': 500,
        'max_mito_median': 5,
        'min_variance_explained': 0.5,
    },
    'scib_metrics': {
        'batch_metrics': ['silhouette_batch', 'pcr_batch', 'graph_conn'],
        'bio_metrics': ['silhouette_label', 'nmi', 'ari'],
    },
    'visualization': {
        'max_categories_for_legend': 20,  # Don't show legend if >20 categories
    }
}


# =============================================================================
# Core Functions
# =============================================================================

def setup_scanpy():
    """Configure scanpy settings."""
    import scanpy as sc
    sc.settings.verbosity = 1
    sc.settings.set_figure_params(dpi=150, facecolor='white', frameon=False)
    return sc


def detect_species(adata) -> str:
    """Detect species based on gene naming conventions."""
    gene_names = adata.var_names.str.upper()
    human_mt = gene_names.str.startswith('MT-').sum()
    mouse_mt = adata.var_names.str.startswith('mt-').sum()

    if human_mt > mouse_mt:
        return 'human'
    elif mouse_mt > human_mt:
        return 'mouse'
    return 'human'


def annotate_gene_groups(adata, species: str = 'auto'):
    """Annotate gene groups (mitochondrial, ribosomal, hemoglobin)."""
    if species == 'auto':
        species = detect_species(adata)

    logger.info(f"Detected species: {species}")

    if species == 'human':
        adata.var['mt'] = adata.var_names.str.startswith('MT-')
        adata.var['ribo'] = adata.var_names.str.startswith(('RPS', 'RPL'))
        adata.var['hb'] = adata.var_names.str.contains('^HB[^(P)]', regex=True)
    else:
        adata.var['mt'] = adata.var_names.str.startswith('mt-')
        adata.var['ribo'] = adata.var_names.str.startswith(('Rps', 'Rpl'))
        adata.var['hb'] = adata.var_names.str.contains('^Hb[^(p)]', regex=True, case=False)

    return species


def get_cell_cycle_genes(species: str = 'human') -> Tuple[List[str], List[str]]:
    """Get cell cycle marker genes for the specified species."""
    s_genes_human = [
        'MCM5', 'PCNA', 'TYMS', 'FEN1', 'MCM2', 'MCM4', 'RRM1', 'UNG', 'GINS2',
        'MCM6', 'CDCA7', 'DTL', 'PRIM1', 'UHRF1', 'MLF1IP', 'HELLS', 'RFC2',
        'RPA2', 'NASP', 'RAD51AP1', 'GMNN', 'WDR76', 'SLBP', 'CCNE2', 'UBR7',
        'POLD3', 'MSH2', 'ATAD2', 'RAD51', 'RRM2', 'CDC45', 'CDC6', 'EXO1',
        'TIPIN', 'DSCC1', 'BLM', 'CASP8AP2', 'USP1', 'CLSPN', 'POLA1', 'CHAF1B',
        'BRIP1', 'E2F8'
    ]
    g2m_genes_human = [
        'HMGB2', 'CDK1', 'NUSAP1', 'UBE2C', 'BIRC5', 'TPX2', 'TOP2A', 'NDC80',
        'CKS2', 'NUF2', 'CKS1B', 'MKI67', 'TMPO', 'CENPF', 'TACC3', 'FAM64A',
        'SMC4', 'CCNB2', 'CKAP2L', 'CKAP2', 'AURKB', 'BUB1', 'KIF11', 'ANP32E',
        'TUBB4B', 'GTSE1', 'KIF20B', 'HJURP', 'CDCA3', 'HN1', 'CDC20', 'TTK',
        'CDC25C', 'KIF2C', 'RANGAP1', 'NCAPD2', 'DLGAP5', 'CDCA2', 'CDCA8',
        'ECT2', 'KIF23', 'HMMR', 'AURKA', 'PSRC1', 'ANLN', 'LBR', 'CKAP5',
        'CENPE', 'CTCF', 'NEK2', 'G2E3', 'GAS2L3', 'CBX5', 'CENPA'
    ]

    if species == 'mouse':
        s_genes = [g.capitalize() for g in s_genes_human]
        g2m_genes = [g.capitalize() for g in g2m_genes_human]
    else:
        s_genes = s_genes_human
        g2m_genes = g2m_genes_human

    return s_genes, g2m_genes


# =============================================================================
# Multi-Batch Source Identification
# =============================================================================

def identify_batch_sources(adata, candidate_columns: List[str] = None,
                          max_batches_for_bbknn: int = 150) -> List[BatchEffectSource]:
    """
    Identify and rank all significant batch effect sources in the data.
    Returns a list of BatchEffectSource objects sorted by variance explained.
    """
    logger.info("Identifying batch effect sources...")

    # Columns that are likely cell type annotations (biological, not technical)
    exclude_patterns = [
        'cell_type', 'celltype', 'cell_states', 'cell_state', 'cluster', 'leiden',
        'louvain', 'annotation', 'scnym', 'singler', 'celltypist', 'label',
        'predicted', 'phase', 's_score', 'g2m_score', 'doublet', 'qc_',
        'outlier', 'n_genes', 'n_counts', 'total_', 'pct_', 'is_'
    ]

    if candidate_columns is None:
        # Auto-detect potential batch columns
        candidate_columns = []
        for col in adata.obs.columns:
            # Skip columns that match exclusion patterns
            col_lower = col.lower()
            if any(pat in col_lower for pat in exclude_patterns):
                continue

            if adata.obs[col].dtype.name == 'category' or adata.obs[col].dtype == object:
                n_unique = adata.obs[col].nunique()
                # For BBKNN, limit to reasonable number of batches
                if 2 <= n_unique <= max_batches_for_bbknn:
                    candidate_columns.append(col)

        # Prioritize known batch-related names (technical variables)
        priority_names = ['sample', 'donor', 'batch', 'cell_source', 'source', 'library_id',
                         'pool', 'lane', 'chip', 'experiment', 'dataset', 'patient',
                         'subject', 'age_group', 'sex', 'region', 'tissue']
        candidate_columns = sorted(candidate_columns,
                                   key=lambda x: (x.lower() not in priority_names, x))

    if 'X_pca' not in adata.obsm:
        logger.warning("  No PCA found. Cannot identify batch sources.")
        return []

    batch_sources = []
    threshold = SCBP_GUIDELINES['batch_correction']['significance_threshold']

    for col in candidate_columns:
        if col not in adata.obs.columns:
            continue

        n_batches = adata.obs[col].nunique()
        if n_batches < 2:
            continue

        # Calculate variance explained by this batch variable in top PCs
        pc_contributions = {}
        total_contribution = 0

        for i in range(min(20, adata.obsm['X_pca'].shape[1])):  # Use more PCs for diagnostic
            pc_values = pd.Series(adata.obsm['X_pca'][:, i], index=adata.obs_names)
            batch_values = adata.obs[col]
            total_var = pc_values.var()

            if total_var > 0:
                group_means = pc_values.groupby(batch_values).mean()
                group_counts = batch_values.value_counts()
                between_var = sum(
                    (group_means[g] - pc_values.mean())**2 * group_counts[g]
                    for g in group_means.index
                ) / len(pc_values)
                contribution = between_var / total_var
                pc_contributions[f'PC{i+1}'] = float(contribution)
                total_contribution += contribution

        mean_variance = total_contribution / len(pc_contributions) if pc_contributions else 0

        batch_sources.append(BatchEffectSource(
            column=col,
            n_batches=n_batches,
            variance_explained=mean_variance,
            pc_contributions=pc_contributions,
            rank=0,  # Will be set after sorting
            is_significant=mean_variance >= threshold
        ))

    # Sort by variance explained and assign ranks
    batch_sources.sort(key=lambda x: x.variance_explained, reverse=True)
    for i, source in enumerate(batch_sources):
        source.rank = i + 1

    # Log findings
    significant_sources = [s for s in batch_sources if s.is_significant]
    logger.info(f"  Found {len(significant_sources)} significant batch sources:")
    for source in significant_sources[:10]:  # Show top 10
        logger.info(f"    {source.rank}. '{source.column}': {source.variance_explained:.1%} variance, {source.n_batches} batches")

    return batch_sources


# =============================================================================
# scib-metrics Evaluation (Comprehensive Benchmarking)
# =============================================================================

def evaluate_batch_correction_scib(adata, batch_key: str, label_key: str = None,
                                    embedding_key: str = 'X_pca', 
                                    use_rep: str = None) -> Dict[str, float]:
    """
    Comprehensive scib-metrics evaluation following the scIB benchmarking paper.
    Calculates both bio conservation and batch correction metrics.
    
    Returns dictionary with all metrics in the format:
    {
        # Bio conservation
        'isolated_labels': float,
        'nmi': float,
        'ari': float, 
        'silhouette_label': float,
        'clisi': float,
        
        # Batch correction
        'silhouette_batch': float,
        'ilisi': float,
        'kbet': float,
        'graph_connectivity': float,
        'pcr': float,
        
        # Aggregate scores
        'batch_correction_score': float,
        'bio_conservation_score': float,
        'total_score': float
    }
    """
    try:
        import scib_metrics
    except ImportError:
        logger.warning("  scib-metrics not installed. Using simplified metrics.")
        return evaluate_batch_correction_simple(adata, batch_key, embedding_key)

    logger.info(f"  Running comprehensive scib-metrics evaluation (batch_key='{batch_key}')...")

    metrics = {}
    
    # Get embedding
    if use_rep and use_rep in adata.obsm:
        X_emb = adata.obsm[use_rep]
    elif embedding_key in adata.obsm:
        X_emb = adata.obsm[embedding_key]
    else:
        X_emb = adata.obsm['X_pca']

    batch_labels = adata.obs[batch_key].astype('category').cat.codes.values
    
    # Try to find label_key (cell type annotations)
    if label_key is None:
        # Search for common cell type column names
        for col in ['cell_type', 'celltype', 'cell_states', 'leiden', 'louvain']:
            if col in adata.obs.columns:
                label_key = col
                break
    
    if label_key and label_key in adata.obs.columns:
        bio_labels = adata.obs[label_key].astype('category').cat.codes.values
        has_labels = True
    else:
        logger.warning(f"  No cell type labels found. Bio conservation metrics will be limited.")
        has_labels = False

    try:
        # =================================================================
        # BATCH CORRECTION METRICS
        # =================================================================
        
        # 1. Silhouette batch (batch mixing)
        try:
            from scib_metrics import silhouette_batch
            sil_batch = silhouette_batch(X_emb, batch_labels, rescale=True)
            metrics['silhouette_batch'] = float(sil_batch) if not np.isnan(sil_batch) else 0.0
        except Exception as e:
            logger.warning(f"    silhouette_batch failed: {e}")
            metrics['silhouette_batch'] = 0.0

        # 2. iLISI (integration LISI - batch mixing)
        try:
            from scib_metrics import ilisi_knn
            ilisi = ilisi_knn(X_emb, adata.obs[batch_key].values, perplexity=30)
            metrics['ilisi'] = float(np.nanmean(ilisi)) if ilisi is not None else 0.0
        except Exception as e:
            logger.warning(f"    iLISI failed: {e}")
            metrics['ilisi'] = 0.0

        # 3. KBET (batch effect test)
        try:
            from scib_metrics import kbet
            kbet_score = kbet(X_emb, adata.obs[batch_key].values)
            metrics['kbet'] = float(kbet_score) if not np.isnan(kbet_score) else 0.0
        except Exception as e:
            logger.warning(f"    KBET failed: {e}")
            metrics['kbet'] = 0.0

        # 4. Graph connectivity (batch mixing in kNN graph)
        try:
            from scib_metrics import graph_connectivity
            gc_score = graph_connectivity(X_emb, adata.obs[batch_key].values)
            metrics['graph_connectivity'] = float(gc_score) if not np.isnan(gc_score) else 0.0
        except Exception as e:
            logger.warning(f"    Graph connectivity failed: {e}")
            metrics['graph_connectivity'] = 0.0

        # 5. PCR comparison (principal component regression)
        try:
            from scib_metrics import pcr_comparison
            pcr = pcr_comparison(X_emb, adata.obs, covariate=batch_key, n_comps=min(50, X_emb.shape[1]))
            metrics['pcr'] = float(pcr) if not np.isnan(pcr) else 1.0
        except Exception as e:
            logger.warning(f"    PCR failed: {e}")
            metrics['pcr'] = 1.0

        # =================================================================
        # BIO CONSERVATION METRICS (if labels available)
        # =================================================================
        
        if has_labels:
            # 1. Isolated labels (ASW)
            try:
                from scib_metrics import isolated_labels
                iso_labels = isolated_labels(X_emb, bio_labels, batch_labels, 
                                            iso_threshold=None, verbose=False)
                metrics['isolated_labels'] = float(iso_labels) if not np.isnan(iso_labels) else 0.0
            except Exception as e:
                logger.warning(f"    Isolated labels failed: {e}")
                metrics['isolated_labels'] = 0.0

            # 2. NMI (Normalized Mutual Information - clustering)
            try:
                from scib_metrics import nmi
                from sklearn.cluster import KMeans
                
                n_clusters = min(len(np.unique(bio_labels)), 20)
                if X_emb.shape[0] > n_clusters:
                    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
                    cluster_labels = kmeans.fit_predict(X_emb)
                    nmi_score = nmi(bio_labels, cluster_labels)
                    metrics['nmi'] = float(nmi_score) if not np.isnan(nmi_score) else 0.0
                else:
                    metrics['nmi'] = 0.0
            except Exception as e:
                logger.warning(f"    NMI failed: {e}")
                metrics['nmi'] = 0.0

            # 3. ARI (Adjusted Rand Index - clustering)
            try:
                from scib_metrics import ari
                from sklearn.cluster import KMeans
                
                n_clusters = min(len(np.unique(bio_labels)), 20)
                if X_emb.shape[0] > n_clusters:
                    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
                    cluster_labels = kmeans.fit_predict(X_emb)
                    ari_score = ari(bio_labels, cluster_labels)
                    metrics['ari'] = float(ari_score) if not np.isnan(ari_score) else 0.0
                else:
                    metrics['ari'] = 0.0
            except Exception as e:
                logger.warning(f"    ARI failed: {e}")
                metrics['ari'] = 0.0

            # 4. Silhouette label (cell type separation)
            try:
                from scib_metrics import silhouette_label
                sil_label = silhouette_label(X_emb, bio_labels, rescale=True)
                metrics['silhouette_label'] = float(sil_label) if not np.isnan(sil_label) else 0.0
            except Exception as e:
                logger.warning(f"    Silhouette label failed: {e}")
                metrics['silhouette_label'] = 0.0

            # 5. cLISI (cell type LISI - label preservation)
            try:
                from scib_metrics import clisi_knn
                clisi = clisi_knn(X_emb, adata.obs[label_key].values, perplexity=30)
                metrics['clisi'] = float(np.nanmean(clisi)) if clisi is not None else 0.0
            except Exception as e:
                logger.warning(f"    cLISI failed: {e}")
                metrics['clisi'] = 0.0
        else:
            # Set bio conservation metrics to 0 if no labels
            metrics['isolated_labels'] = 0.0
            metrics['nmi'] = 0.0
            metrics['ari'] = 0.0
            metrics['silhouette_label'] = 0.0
            metrics['clisi'] = 0.0

        # =================================================================
        # AGGREGATE SCORES (following scIB paper)
        # =================================================================
        
        # Batch correction aggregate (higher is better)
        # Scale metrics so higher is better for all
        batch_metrics = [
            metrics.get('silhouette_batch', 0),
            metrics.get('ilisi', 0),
            metrics.get('kbet', 0),
            metrics.get('graph_connectivity', 0),
            1 - metrics.get('pcr', 1),  # Invert PCR (lower is better → higher is better)
        ]
        metrics['batch_correction_score'] = float(np.mean([m for m in batch_metrics if not np.isnan(m)]))

        # Bio conservation aggregate (higher is better)
        if has_labels:
            bio_metrics = [
                metrics.get('isolated_labels', 0),
                metrics.get('nmi', 0),
                metrics.get('ari', 0),
                metrics.get('silhouette_label', 0),
                metrics.get('clisi', 0),
            ]
            metrics['bio_conservation_score'] = float(np.mean([m for m in bio_metrics if not np.isnan(m)]))
        else:
            metrics['bio_conservation_score'] = 0.0

        # Total score (weighted average of batch correction and bio conservation)
        # Standard scIB weighting: 0.6 * batch + 0.4 * bio
        metrics['total_score'] = (
            0.6 * metrics['batch_correction_score'] + 
            0.4 * metrics['bio_conservation_score']
        )

        logger.info(f"    Batch correction score: {metrics['batch_correction_score']:.3f}")
        logger.info(f"    Bio conservation score: {metrics['bio_conservation_score']:.3f}")
        logger.info(f"    Total score: {metrics['total_score']:.3f}")

    except Exception as e:
        logger.error(f"  Comprehensive scib-metrics failed: {e}")
        import traceback
        logger.error(traceback.format_exc())
        metrics = {
            'silhouette_batch': 0.0,
            'batch_correction_score': 0.0,
            'bio_conservation_score': 0.0,
            'total_score': 0.0,
            'error': str(e)
        }

    return metrics


def evaluate_batch_correction_simple(adata, batch_key: str, embedding_key: str = 'X_pca') -> Dict[str, float]:
    """Simplified batch correction evaluation if scib-metrics unavailable."""
    from sklearn.metrics import silhouette_score

    try:
        X = adata.obsm[embedding_key]
        batch_labels = adata.obs[batch_key].astype('category').cat.codes.values

        # Calculate silhouette score (want it close to 0 for good mixing)
        sil_score = silhouette_score(X, batch_labels)

        # Invert so higher is better (good mixing = low silhouette)
        batch_mixing_score = 1 - abs(sil_score)

        return {
            'silhouette_batch': float(batch_mixing_score),
            'overall_score': float(batch_mixing_score)
        }
    except Exception as e:
        logger.warning(f"  Simple evaluation failed: {e}")
        return {'overall_score': 0, 'error': str(e)}


# =============================================================================
# Scrublet for Doublet Detection
# =============================================================================

def run_samplewise_scrublet(adata, batch_key: str = 'sample',
                           min_cells: int = 50) -> Tuple[np.ndarray, np.ndarray, dict]:
    """Run scrublet per sample."""
    import scrublet as scr

    logger.info(f"  Running sample-wise scrublet (batch_key='{batch_key}')...")

    scores = np.zeros(adata.n_obs)
    predictions = np.zeros(adata.n_obs, dtype=bool)
    sample_thresholds = {}

    samples = adata.obs[batch_key].unique()
    for sample in samples:
        mask = adata.obs[batch_key] == sample
        n_cells = mask.sum()

        if n_cells < min_cells:
            logger.info(f"    {sample}: {n_cells} cells (skipping, too few)")
            continue

        adata_sample = adata[mask]
        if sparse.issparse(adata_sample.X):
            counts = adata_sample.X.toarray()
        else:
            counts = adata_sample.X

        scrub = scr.Scrublet(counts, expected_doublet_rate=0.06)
        doublet_scores, predicted_doublets = scrub.scrub_doublets(min_counts=2, min_cells=3, min_gene_variability_pctl=85)

        scores[mask] = doublet_scores
        predictions[mask] = predicted_doublets

        if scrub.threshold_ is not None:
            sample_thresholds[sample] = scrub.threshold_
            logger.info(f"    {sample}: {n_cells} cells, {predicted_doublets.sum()} doublets ({predicted_doublets.sum()/n_cells:.1%})")

    return scores, predictions, sample_thresholds


# =============================================================================
# QC Steps
# =============================================================================

def step_filter_cells(adata, params: dict, sc) -> Tuple[Any, EvaluationResult]:
    """Filter cells based on QC metrics."""
    logger.info("Running cell filtering step...")

    n_cells_before = adata.n_obs
    adata_filtered = adata.copy()

    # Ensure QC metrics are calculated
    if 'total_counts' not in adata_filtered.obs.columns:
        sc.pp.calculate_qc_metrics(adata_filtered, inplace=True)

    if 'n_genes_by_counts' not in adata_filtered.obs.columns:
        if 'n_genes' in adata_filtered.obs.columns:
            adata_filtered.obs['n_genes_by_counts'] = adata_filtered.obs['n_genes']

    if 'pct_counts_mt' not in adata_filtered.obs.columns:
        if 'percent_mito' in adata_filtered.obs.columns:
            mito = adata_filtered.obs['percent_mito']
            adata_filtered.obs['pct_counts_mt'] = mito * 100 if mito.max() <= 1 else mito
        else:
            adata_filtered.obs['pct_counts_mt'] = 0

    # MAD-based outlier detection
    def is_outlier(data, metric, nmads, direction='both'):
        M = data.obs[metric]
        median = np.median(M)
        mad = median_abs_deviation(M)
        if direction == 'both':
            return (M < median - nmads * mad) | (M > median + nmads * mad)
        elif direction == 'upper':
            return M > median + nmads * mad
        return M < median - nmads * mad

    adata_filtered.obs['outlier_counts'] = is_outlier(adata_filtered, 'total_counts', params['nmads_counts'])
    adata_filtered.obs['outlier_genes'] = is_outlier(adata_filtered, 'n_genes_by_counts', params['nmads_genes'])
    adata_filtered.obs['outlier_mito'] = is_outlier(adata_filtered, 'pct_counts_mt', params['nmads_mito'], direction='upper')
    adata_filtered.obs['high_mito'] = adata_filtered.obs['pct_counts_mt'] > params['max_mito_pct']

    adata_filtered.obs['outlier'] = (
        adata_filtered.obs['outlier_counts'] |
        adata_filtered.obs['outlier_genes'] |
        adata_filtered.obs['outlier_mito'] |
        adata_filtered.obs['high_mito']
    )

    logger.info(f"  Outliers: counts={adata_filtered.obs['outlier_counts'].sum()}, "
                f"genes={adata_filtered.obs['outlier_genes'].sum()}, "
                f"mito_mad={adata_filtered.obs['outlier_mito'].sum()}, "
                f"mito_hard={adata_filtered.obs['high_mito'].sum()}")

    sc.pp.filter_cells(adata_filtered, min_genes=params['min_genes'])
    adata_filtered = adata_filtered[~adata_filtered.obs['outlier']].copy()
    sc.pp.filter_genes(adata_filtered, min_cells=params['min_cells'])

    n_cells_after = adata_filtered.n_obs
    cells_retained_pct = 100 * n_cells_after / n_cells_before

    metrics = {
        'n_cells_before': n_cells_before,
        'n_cells_after': n_cells_after,
        'cells_retained_pct': cells_retained_pct,
        'n_genes_after': adata_filtered.n_vars,
        'median_genes_after': float(adata_filtered.obs['n_genes_by_counts'].median()),
        'median_counts_after': float(adata_filtered.obs['total_counts'].median()),
        'median_mito_after': float(adata_filtered.obs['pct_counts_mt'].median()),
    }

    issues = []
    is_satisfactory = True
    if cells_retained_pct < SCBP_GUIDELINES['evaluation']['min_cells_retained_pct']:
        issues.append(f"Low cell retention ({cells_retained_pct:.1f}%)")
        is_satisfactory = False

    logger.info(f"  Filtering: {n_cells_after}/{n_cells_before} cells retained ({cells_retained_pct:.1f}%)")

    return adata_filtered, EvaluationResult(
        step_name='cell_filtering',
        is_satisfactory=is_satisfactory,
        metrics=metrics,
        issues=issues,
        recommendations=[],
        parameters_used=params
    )


def step_remove_small_samples(adata, batch_key: str, min_cells: int = 10) -> Tuple[Any, List[str]]:
    """Remove samples with fewer than min_cells."""
    sample_counts = adata.obs[batch_key].value_counts()
    small_samples = sample_counts[sample_counts < min_cells].index.tolist()

    if small_samples:
        logger.info(f"  Removing {len(small_samples)} samples with <{min_cells} cells: {small_samples}")
        mask = ~adata.obs[batch_key].isin(small_samples)
        adata = adata[mask].copy()

    return adata, small_samples


def step_doublet_detection(adata, batch_key: str, sc) -> Tuple[Any, EvaluationResult]:
    """Run sample-wise doublet detection."""
    logger.info("Running doublet detection step...")

    adata_result = adata.copy()
    n_cells = adata_result.n_obs

    existing_col = None
    for col in ['scrublet_score', 'doublet_score', 'doublet_scores']:
        if col in adata_result.obs.columns:
            existing_col = col
            break

    if existing_col:
        logger.info(f"  Using existing scores from '{existing_col}'")
        adata_result.obs['doublet_score'] = adata_result.obs[existing_col]
        expected_rate = min(0.15, 0.004 * n_cells / 1000)
        threshold = np.percentile(adata_result.obs['doublet_score'], 100 * (1 - expected_rate))
        adata_result.obs['predicted_doublet'] = adata_result.obs['doublet_score'] > threshold
    else:
        scores, predictions, _ = run_samplewise_scrublet(
            adata_result, batch_key=batch_key,
            min_cells=SCBP_GUIDELINES['doublet_detection']['min_cells_per_sample']
        )
        adata_result.obs['doublet_score'] = scores
        adata_result.obs['predicted_doublet'] = predictions

    n_doublets = adata_result.obs['predicted_doublet'].sum()
    doublet_rate = n_doublets / n_cells

    metrics = {
        'n_cells': n_cells,
        'n_doublets_detected': int(n_doublets),
        'doublet_rate': float(doublet_rate),
        'doublet_score_median': float(adata_result.obs['doublet_score'].median()),
    }

    issues = []
    min_rate, max_rate = SCBP_GUIDELINES['evaluation']['target_doublet_rate']
    if doublet_rate < min_rate:
        issues.append(f"Low doublet rate ({doublet_rate:.2%})")
    if doublet_rate > max_rate:
        issues.append(f"High doublet rate ({doublet_rate:.2%})")

    logger.info(f"  Doublets: {n_doublets} ({doublet_rate:.1%})")

    return adata_result, EvaluationResult(
        step_name='doublet_detection',
        is_satisfactory=True,
        metrics=metrics,
        issues=issues,
        recommendations=[],
        parameters_used={'batch_key': batch_key}
    )


def step_normalize_and_hvg(adata, n_top_genes: int, batch_key: str, sc) -> Tuple[Any, EvaluationResult, HVGEvaluation]:
    """
    Normalize data using sqrt transformation and select HVGs.
    PRIMARY NORMALIZATION: sqrt_norm (preserves raw counts in .raw)
    """
    logger.info(f"Running normalization and HVG selection (n_top_genes={n_top_genes})...")

    adata_result = adata.copy()

    # Store raw counts
    if 'counts' not in adata_result.layers:
        adata_result.layers['counts'] = adata_result.X.copy()

    # PRIMARY: sqrt normalization
    if sparse.issparse(adata_result.X):
        X_norm = adata_result.X.copy().tocsr()
        # Calculate size factors (sum per row)
        size_factors = np.array(X_norm.sum(axis=1)).flatten()
        size_factors[size_factors == 0] = 1  # Avoid division by zero
        # Use sparse diagonal matrix for efficient row-wise division
        D_inv = sparse.diags(1e4 / size_factors)
        X_normalized = D_inv.dot(X_norm)
        # Apply sqrt to the data values (maintains sparsity)
        X_normalized.data = np.sqrt(X_normalized.data)
        adata_result.X = X_normalized
    else:
        size_factors = adata_result.X.sum(axis=1, keepdims=True)
        size_factors[size_factors == 0] = 1  # Avoid division by zero
        adata_result.X = np.sqrt(adata_result.X * 1e4 / size_factors)

    adata_result.layers['sqrt_norm'] = adata_result.X.copy()

    # Also create log-normalized layer for compatibility (but don't use as primary)
    adata_temp = adata_result.copy()
    adata_temp.X = adata_temp.layers['counts'].copy()
    sc.pp.normalize_total(adata_temp, target_sum=1e4)
    sc.pp.log1p(adata_temp)
    adata_result.layers['log_normalized'] = adata_temp.X.copy()

    # HVG selection on counts layer
    try:
        if batch_key and batch_key in adata_result.obs.columns:
            sc.pp.highly_variable_genes(
                adata_result, n_top_genes=n_top_genes, flavor='seurat_v3',
                layer='counts', batch_key=batch_key, subset=False
            )
        else:
            sc.pp.highly_variable_genes(
                adata_result, n_top_genes=n_top_genes, flavor='seurat_v3',
                layer='counts', subset=False
            )
    except Exception as e:
        logger.warning(f"  seurat_v3 failed: {e}. Trying seurat flavor...")
        sc.pp.highly_variable_genes(
            adata_result, n_top_genes=n_top_genes, flavor='seurat', subset=False
        )

    n_hvg = adata_result.var['highly_variable'].sum()

    # Calculate variance metrics for HVG evaluation
    hvg_variance = adata_result.var.loc[adata_result.var['highly_variable'], 'dispersions_norm'].sum() if 'dispersions_norm' in adata_result.var.columns else 0
    total_variance = adata_result.var['dispersions_norm'].sum() if 'dispersions_norm' in adata_result.var.columns else 1
    variance_captured = hvg_variance / total_variance if total_variance > 0 else 0

    hvg_eval = HVGEvaluation(
        n_hvg=n_hvg,
        variance_explained=variance_captured,
        biological_variance=hvg_variance,
        technical_variance=total_variance - hvg_variance,
        is_optimal=False  # Will be set during comparison
    )

    logger.info(f"  HVGs selected: {n_hvg}, Variance captured: {variance_captured:.2%}")

    return adata_result, EvaluationResult(
        step_name='normalization_hvg',
        is_satisfactory=True,
        metrics={'n_hvg': int(n_hvg), 'n_top_genes_requested': n_top_genes, 'variance_captured': variance_captured},
        issues=[],
        recommendations=[],
        parameters_used={'n_top_genes': n_top_genes, 'batch_key': batch_key}
    ), hvg_eval


def step_cell_cycle_scoring(adata, species: str, sc) -> Tuple[Any, EvaluationResult]:
    """Score cells for cell cycle phases."""
    logger.info("Running cell cycle scoring...")

    adata_result = adata.copy()
    s_genes, g2m_genes = get_cell_cycle_genes(species)

    s_genes_present = [g for g in s_genes if g in adata_result.var_names]
    g2m_genes_present = [g for g in g2m_genes if g in adata_result.var_names]

    logger.info(f"  S-phase genes: {len(s_genes_present)}/{len(s_genes)}, G2M: {len(g2m_genes_present)}/{len(g2m_genes)}")

    if len(s_genes_present) < 10 or len(g2m_genes_present) < 10:
        logger.warning("  Too few cell cycle genes. Skipping.")
        adata_result.obs['S_score'] = 0.0
        adata_result.obs['G2M_score'] = 0.0
        adata_result.obs['phase'] = 'Unknown'
    else:
        # Use raw counts for cell cycle scoring
        adata_cc = adata_result.copy()
        if 'counts' in adata_cc.layers:
            adata_cc.X = adata_cc.layers['counts'].copy()
        sc.pp.normalize_total(adata_cc, target_sum=1e4)
        sc.pp.log1p(adata_cc)
        sc.tl.score_genes_cell_cycle(adata_cc, s_genes=s_genes_present, g2m_genes=g2m_genes_present)

        adata_result.obs['S_score'] = adata_cc.obs['S_score'].values
        adata_result.obs['G2M_score'] = adata_cc.obs['G2M_score'].values
        adata_result.obs['phase'] = adata_cc.obs['phase'].values

    phase_counts = adata_result.obs['phase'].value_counts().to_dict()
    cycling = phase_counts.get('S', 0) + phase_counts.get('G2M', 0)
    cycling_frac = cycling / adata_result.n_obs

    logger.info(f"  Cell cycle: {cycling_frac:.1%} cycling cells")

    return adata_result, EvaluationResult(
        step_name='cell_cycle_scoring',
        is_satisfactory=True,
        metrics={'phase_counts': phase_counts, 'cycling_fraction': cycling_frac},
        issues=[f"High cycling fraction ({cycling_frac:.1%})"] if cycling_frac > 0.5 else [],
        recommendations=[],
        parameters_used={'species': species}
    )


def step_compute_embedding_fixed(adata, sc, n_pcs: int = 50) -> Tuple[Any, EvaluationResult]:
    """
    Compute embedding with FIXED number of PCs for diagnostic consistency.
    No optimization - just use 50 PCs.
    """
    logger.info(f"Computing embedding with fixed n_pcs={n_pcs}...")

    adata_result = adata.copy()

    # Scale on HVGs using sqrt_norm layer
    if 'highly_variable' in adata_result.var.columns:
        adata_hvg = adata_result[:, adata_result.var['highly_variable']].copy()
    else:
        adata_hvg = adata_result.copy()

    # Use sqrt_norm for scaling
    if 'sqrt_norm' in adata_result.layers:
        adata_hvg.X = adata_result[:, adata_hvg.var_names].layers['sqrt_norm'].copy()

    sc.pp.scale(adata_hvg, max_value=10)

    # Fixed PCA
    n_pcs_actual = min(n_pcs, adata_hvg.n_vars - 1, adata_hvg.n_obs - 1)
    sc.tl.pca(adata_hvg, n_comps=n_pcs_actual, svd_solver='arpack', random_state=42)
    variance = adata_hvg.uns['pca']['variance_ratio'][:n_pcs_actual].sum()

    logger.info(f"  Using n_pcs={n_pcs_actual}: variance explained = {variance:.1%}")

    adata_result.obsm['X_pca'] = adata_hvg.obsm['X_pca']
    adata_result.uns['pca'] = adata_hvg.uns['pca']
    adata_result.varm['PCs'] = np.zeros((adata_result.n_vars, n_pcs_actual))
    if 'highly_variable' in adata_result.var.columns:
        adata_result.varm['PCs'][adata_result.var['highly_variable']] = adata_hvg.varm['PCs']

    n_neighbors = SCBP_GUIDELINES['embedding']['n_neighbors']
    sc.pp.neighbors(adata_result, n_neighbors=n_neighbors, n_pcs=n_pcs_actual, random_state=42)
    sc.tl.umap(adata_result, min_dist=SCBP_GUIDELINES['embedding']['min_dist'], random_state=42)

    # Store uncorrected UMAP
    adata_result.obsm['X_umap_uncorrected'] = adata_result.obsm['X_umap'].copy()

    metrics = {
        'n_pcs_used': n_pcs_actual,
        'variance_explained': float(variance),
        'n_neighbors': n_neighbors,
    }

    is_satisfactory = variance >= SCBP_GUIDELINES['evaluation']['min_variance_explained']
    issues = [] if is_satisfactory else [f"Could not reach 50% variance (got: {variance:.1%})"]

    return adata_result, EvaluationResult(
        step_name='embedding',
        is_satisfactory=is_satisfactory,
        metrics=metrics,
        issues=issues,
        recommendations=[],
        parameters_used={'n_pcs': n_pcs_actual, 'n_neighbors': n_neighbors}
    )


# =============================================================================
# Batch Correction Methods
# =============================================================================

def run_bbknn_correction(adata, batch_key: str, n_pcs: int, sc) -> Tuple[Any, BatchCorrectionResult]:
    """Apply BBKNN batch correction."""
    import bbknn

    logger.info(f"  Running BBKNN on '{batch_key}'...")

    adata_result = adata.copy()
    neighbors_within_batch = SCBP_GUIDELINES['batch_correction']['neighbors_within_batch']

    # Remove small samples
    sample_counts = adata_result.obs[batch_key].value_counts()
    small_samples = sample_counts[sample_counts < neighbors_within_batch].index.tolist()

    if small_samples:
        logger.info(f"    Removing {len(small_samples)} samples with <{neighbors_within_batch} cells")
        mask = ~adata_result.obs[batch_key].isin(small_samples)
        adata_result = adata_result[mask].copy()

        # Recompute PCA on sqrt_norm
        if 'highly_variable' in adata_result.var.columns:
            adata_hvg = adata_result[:, adata_result.var['highly_variable']].copy()
        else:
            adata_hvg = adata_result.copy()

        if 'sqrt_norm' in adata_result.layers:
            adata_hvg.X = adata_result[:, adata_hvg.var_names].layers['sqrt_norm'].copy()

        sc.pp.scale(adata_hvg, max_value=10)
        n_pcs_actual = min(n_pcs, adata_hvg.n_vars - 1, adata_hvg.n_obs - 1)
        sc.tl.pca(adata_hvg, n_comps=n_pcs_actual, svd_solver='arpack', random_state=42)
        adata_result.obsm['X_pca'] = adata_hvg.obsm['X_pca']

    try:
        bbknn.bbknn(
            adata_result,
            batch_key=batch_key,
            neighbors_within_batch=neighbors_within_batch,
            n_pcs=min(n_pcs, adata_result.obsm['X_pca'].shape[1]),
            copy=False
        )

        sc.tl.umap(adata_result, min_dist=0.3, random_state=42)
        umap_key = f'X_umap_bbknn_{batch_key}'
        adata_result.obsm[umap_key] = adata_result.obsm['X_umap'].copy()

        # Evaluate
        metrics = evaluate_batch_correction_scib(adata_result, batch_key, embedding_key='X_pca')
        is_successful = metrics.get('overall_score', 0) > 0.3

        logger.info(f"    BBKNN score: {metrics.get('overall_score', 0):.3f}")

        return adata_result, BatchCorrectionResult(
            method='bbknn',
            batch_key=batch_key,
            metrics=metrics,
            is_successful=is_successful,
            umap_key=umap_key
        )

    except Exception as e:
        logger.warning(f"    BBKNN failed: {e}")
        return adata_result, BatchCorrectionResult(
            method='bbknn',
            batch_key=batch_key,
            metrics={'overall_score': 0, 'error': str(e)},
            is_successful=False,
            umap_key='X_umap'
        )


def run_harmony_correction(adata, batch_key: str, n_pcs: int, sc) -> Tuple[Any, BatchCorrectionResult]:
    """Apply Harmony batch correction."""
    try:
        import harmonypy as hm
    except ImportError:
        logger.warning("  harmonypy not available. Install with: pip install harmonypy")
        return adata, BatchCorrectionResult(
            method='harmony',
            batch_key=batch_key,
            metrics={'overall_score': 0, 'error': 'harmonypy not installed'},
            is_successful=False,
            umap_key='X_umap'
        )

    logger.info(f"  Running Harmony on '{batch_key}'...")

    adata_result = adata.copy()

    try:
        # Prepare data for Harmony
        ho = hm.run_harmony(
            adata_result.obsm['X_pca'],
            adata_result.obs,
            batch_key,
            max_iter_harmony=20,
            random_state=42
        )

        adata_result.obsm['X_pca_harmony'] = ho.Z_corr.T

        # Compute neighbors and UMAP on corrected space
        sc.pp.neighbors(adata_result, use_rep='X_pca_harmony', n_pcs=n_pcs, random_state=42)
        sc.tl.umap(adata_result, min_dist=0.3, random_state=42)
        umap_key = f'X_umap_harmony_{batch_key}'
        adata_result.obsm[umap_key] = adata_result.obsm['X_umap'].copy()

        # Evaluate
        metrics = evaluate_batch_correction_scib(adata_result, batch_key, embedding_key='X_pca_harmony')
        is_successful = metrics.get('overall_score', 0) > 0.3

        logger.info(f"    Harmony score: {metrics.get('overall_score', 0):.3f}")

        return adata_result, BatchCorrectionResult(
            method='harmony',
            batch_key=batch_key,
            metrics=metrics,
            is_successful=is_successful,
            umap_key=umap_key
        )

    except Exception as e:
        logger.warning(f"    Harmony failed: {e}")
        return adata_result, BatchCorrectionResult(
            method='harmony',
            batch_key=batch_key,
            metrics={'overall_score': 0, 'error': str(e)},
            is_successful=False,
            umap_key='X_umap'
        )


def step_batch_correction_comprehensive(adata, batch_sources: List[BatchEffectSource],
                                        n_pcs: int, sc) -> Tuple[Any, List[BatchCorrectionResult], str]:
    """
    Run comprehensive batch correction testing: ALL methods × ALL significant batch sources.
    This is a DIAGNOSTIC pipeline - we want to see all combinations.
    """
    logger.info("Running comprehensive batch correction testing...")

    # Select ALL significant batch sources (not just top 3)
    significant_sources = [s for s in batch_sources if s.is_significant]

    if not significant_sources:
        logger.info("  No significant batch effects detected. Skipping correction.")
        return adata, [], None

    logger.info(f"  Testing {len(significant_sources)} batch sources with 2 methods = {len(significant_sources) * 2} total combinations")

    results = []
    corrected_adatas_map = {}

    # Test EVERY method on EVERY significant batch source
    for source in significant_sources:
        logger.info(f"\n  Testing batch correction for '{source.column}' ({source.variance_explained:.1%} variance)")

        # BBKNN
        adata_for_bbknn = adata.copy()
        adata_bbknn_corrected, bbknn_result = run_bbknn_correction(adata_for_bbknn, source.column, n_pcs, sc)
        results.append(bbknn_result)
        if bbknn_result.is_successful:
            corrected_adatas_map[f"bbknn_{source.column}"] = adata_bbknn_corrected

        # Harmony
        adata_for_harmony = adata.copy()
        adata_harmony_corrected, harmony_result = run_harmony_correction(adata_for_harmony, source.column, n_pcs, sc)
        results.append(harmony_result)
        if harmony_result.is_successful:
            corrected_adatas_map[f"harmony_{source.column}"] = adata_harmony_corrected

    # Find best result
    successful_results = [r for r in results if r.is_successful]
    if successful_results:
        best_result = max(successful_results, key=lambda r: r.metrics.get('overall_score', 0))
        best_method_id = f"{best_result.method}_{best_result.batch_key}"
        logger.info(f"\n  Best correction: {best_method_id} (score: {best_result.metrics.get('overall_score', 0):.3f})")

        # Use best correction as base
        adata_final_corrected = corrected_adatas_map[best_method_id].copy()

        # Copy ALL other UMAPs to final object for visualization
        for method_id, corrected_adata_obj in corrected_adatas_map.items():
            for umap_key in corrected_adata_obj.obsm.keys():
                if umap_key.startswith('X_umap_') and umap_key not in adata_final_corrected.obsm:
                    adata_final_corrected.obsm[umap_key] = corrected_adata_obj.obsm[umap_key].copy()
                # Also copy corrected PCA if available
                if 'X_pca_harmony' in corrected_adata_obj.obsm and 'X_pca_harmony' not in adata_final_corrected.obsm:
                    adata_final_corrected.obsm['X_pca_harmony'] = corrected_adata_obj.obsm['X_pca_harmony'].copy()

    else:
        best_method_id = None
        adata_final_corrected = adata.copy()
        logger.warning("  No successful batch correction found.")

    return adata_final_corrected, results, best_method_id


# =============================================================================
# Visualization Functions
# =============================================================================

def create_umap_with_legend(ax, adata, umap_key, color_key, title, max_categories=20):
    """
    Create UMAP plot with intelligent legend handling.
    Shows legend for categorical variables with <= max_categories.
    """
    umap_coords = adata.obsm[umap_key]
    color_values = adata.obs[color_key]

    # Check if categorical
    if color_values.dtype.name == 'category' or isinstance(color_values.dtype, pd.CategoricalDtype):
        categories = color_values.cat.categories if hasattr(color_values, 'cat') else color_values.unique()
        n_cats = len(categories)

        # Color mapping
        cmap = plt.cm.get_cmap('tab20')
        colors = [cmap(i % 20) for i in range(n_cats)]
        color_map = {cat: colors[i] for i, cat in enumerate(categories)}
        cell_colors = [color_map[cat] for cat in color_values]

        ax.scatter(umap_coords[:, 0], umap_coords[:, 1], c=cell_colors, s=1, alpha=0.6)

        # Add legend only if not too many categories
        if n_cats <= max_categories:
            patches = [mpatches.Patch(color=color_map[cat], label=str(cat)) for cat in categories]
            ax.legend(handles=patches, bbox_to_anchor=(1.05, 1), loc='upper left',
                     fontsize=8, frameon=False, ncol=1 if n_cats <= 10 else 2)
        else:
            ax.text(0.02, 0.98, f'{n_cats} categories\n(legend omitted)',
                   transform=ax.transAxes, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    else:
        # Continuous variable
        scatter = ax.scatter(umap_coords[:, 0], umap_coords[:, 1],
                           c=color_values, cmap='RdPu', s=1, alpha=0.6)
        plt.colorbar(scatter, ax=ax, label=color_key)

    ax.set_xlabel('UMAP1')
    ax.set_ylabel('UMAP2')
    ax.set_title(title)
    ax.set_aspect('equal')


def create_scib_metrics_benchmark_table(batch_corrections: List[BatchCorrectionResult], output_dir: str):
    """
    Create comprehensive scIB-metrics benchmark table following the scIB paper format.
    Shows all methods with bio conservation and batch correction metrics.
    """
    logger.info("Creating scIB-metrics benchmark table...")

    if not batch_corrections:
        logger.warning("  No batch corrections to visualize")
        return

    # Organize data
    methods = []
    data_rows = []
    
    # Add uncorrected baseline
    methods.append("Unintegrated")
    uncorrected_row = {
        'isolated_labels': 0.0,
        'nmi': 0.0,
        'ari': 0.0,
        'silhouette_label': 0.0,
        'clisi': 0.0,
        'silhouette_batch': 0.0,
        'ilisi': 0.0,
        'kbet': 0.0,
        'graph_connectivity': 0.0,
        'pcr': 1.0,  # Worst possible
        'batch_correction_score': 0.0,
        'bio_conservation_score': 0.0,
        'total_score': 0.0
    }
    data_rows.append(uncorrected_row)
    
    # Add each correction method
    for result in batch_corrections:
        if result.is_successful:
            method_name = f"{result.method}_{result.batch_key}"
            methods.append(method_name)
            data_rows.append(result.metrics)
    
    if len(data_rows) == 0:
        logger.warning("  No successful corrections to display")
        return
    
    # Define column groups and metrics
    bio_metrics = ['isolated_labels', 'nmi', 'ari', 'silhouette_label', 'clisi']
    batch_metrics = ['silhouette_batch', 'ilisi', 'kbet', 'graph_connectivity', 'pcr']
    aggregate_metrics = ['batch_correction_score', 'bio_conservation_score', 'total_score']
    
    # Build DataFrame
    df_data = []
    for method, row in zip(methods, data_rows):
        row_data = {'Method': method}
        for metric in bio_metrics + batch_metrics + aggregate_metrics:
            row_data[metric] = row.get(metric, 0.0)
        df_data.append(row_data)
    
    df = pd.DataFrame(df_data)
    
    # Create the table visualization (similar to scIB paper)
    fig, ax = plt.subplots(figsize=(20, max(8, len(methods) * 0.6)))
    ax.axis('tight')
    ax.axis('off')
    
    # Prepare data for table
    col_labels = ['Method'] + bio_metrics + batch_metrics + aggregate_metrics
    col_labels_display = [
        'Method',
        'Isolated\nlabels', 'NMI', 'ARI', 'Silhouette\nlabel', 'cLISI',  # Bio
        'Silhouette\nbatch', 'iLISI', 'KBET', 'Graph\nconn', 'PCR',  # Batch
        'Batch\ncorrection', 'Bio\nconservation', 'Total'  # Aggregate
    ]
    
    table_data = []
    for idx, row in df.iterrows():
        row_values = [row['Method']]
        for metric in bio_metrics + batch_metrics + aggregate_metrics:
            val = row[metric]
            row_values.append(f'{val:.2f}')
        table_data.append(row_values)
    
    table = ax.table(cellText=table_data, colLabels=col_labels_display,
                     cellLoc='center', loc='center',
                     bbox=[0, 0, 1, 1])
    
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 2)
    
    # Color code cells
    def get_color(value, metric):
        """Get color based on metric value (green=good, purple=poor)."""
        try:
            val = float(value)
        except:
            return 'white'
        
        # PCR: lower is better (invert)
        if metric == 'pcr':
            val = 1 - val
        
        # Color scale: green (good) -> yellow -> red/purple (poor)
        if val >= 0.8:
            return '#2ecc71'  # Green
        elif val >= 0.6:
            return '#a8e6cf'  # Light green
        elif val >= 0.4:
            return '#ffd3b6'  # Light orange
        elif val >= 0.2:
            return '#ffaaa5'  # Light red
        else:
            return '#9b59b6'  # Purple
    
    # Apply colors
    for i in range(len(methods)):
        for j, metric in enumerate(col_labels[1:], 1):
            cell_value = table_data[i][j]
            metric_name = col_labels[j]
            color = get_color(cell_value, metric_name)
            table[(i+1, j)].set_facecolor(color)
            
            # White text for dark backgrounds
            if color in ['#9b59b6', '#2ecc71']:
                table[(i+1, j)].get_text().set_color('white')
    
    # Style header
    for j in range(len(col_labels)):
        table[(0, j)].set_facecolor('#34495e')
        table[(0, j)].get_text().set_color('white')
        table[(0, j)].get_text().set_weight('bold')
    
    # Add section dividers
    # Between Bio and Batch metrics
    for i in range(len(methods) + 1):
        table[(i, 5)].set_edgecolor('black')
        table[(i, 5)].set_linewidth(2)
    
    # Before aggregate scores
    for i in range(len(methods) + 1):
        table[(i, 10)].set_edgecolor('black')
        table[(i, 10)].set_linewidth(2)
    
    plt.title('scIB-metrics Benchmark: Integration Method Comparison\n' +
              'Bio Conservation (left) | Batch Correction (middle) | Aggregate Scores (right)',
              fontsize=14, fontweight='bold', pad=20)
    
    plt.savefig(os.path.join(output_dir, 'scib_metrics_benchmark_table.png'), 
                dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Also save as CSV
    df.to_csv(os.path.join(output_dir, 'scib_metrics_benchmark.csv'), index=False)
    logger.info(f"  Saved benchmark table and CSV")
    
    # Create individual metric heatmaps for detail
    create_detailed_metric_heatmaps(batch_corrections, output_dir)


def create_detailed_metric_heatmaps(batch_corrections: List[BatchCorrectionResult], output_dir: str):
    """Create detailed heatmaps for individual metrics."""
    logger.info("  Creating detailed metric heatmaps...")
    
    if not batch_corrections:
        return
    
    methods_keys = sorted(set(f"{r.method}_{r.batch_key}" for r in batch_corrections if r.is_successful))
    
    # Group metrics
    batch_metrics = ['silhouette_batch', 'ilisi', 'kbet', 'graph_connectivity', 'pcr']
    bio_metrics = ['isolated_labels', 'nmi', 'ari', 'silhouette_label', 'clisi']
    
    for metric_group, metrics_list in [('batch_correction', batch_metrics), ('bio_conservation', bio_metrics)]:
        # Build data matrix
        data = []
        for method_key in methods_keys:
            result = next((r for r in batch_corrections if f"{r.method}_{r.batch_key}" == method_key and r.is_successful), None)
            if result:
                row = [result.metrics.get(m, 0) for m in metrics_list]
                data.append(row)
        
        if not data:
            continue
        
        data_array = np.array(data)
        
        # Create heatmap
        fig, ax = plt.subplots(figsize=(12, max(6, len(methods_keys) * 0.4)))
        
        # Color map: green for good values
        im = ax.imshow(data_array, cmap='RdYlGn', aspect='auto', vmin=0, vmax=1)
        
        # Labels
        ax.set_xticks(np.arange(len(metrics_list)))
        ax.set_yticks(np.arange(len(methods_keys)))
        ax.set_xticklabels(metrics_list, rotation=45, ha='right')
        ax.set_yticklabels(methods_keys)
        
        # Annotate with values
        for i in range(len(methods_keys)):
            for j in range(len(metrics_list)):
                val = data_array[i, j]
                text_color = "white" if val < 0.5 else "black"
                ax.text(j, i, f'{val:.2f}', ha="center", va="center", 
                       color=text_color, fontsize=9, fontweight='bold')
        
        ax.set_title(f'scIB-metrics: {metric_group.replace("_", " ").title()}')
        plt.colorbar(im, ax=ax, label='Score')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f'scib_metrics_{metric_group}_heatmap.png'), 
                   dpi=150, bbox_inches='tight')
        plt.close()


def create_comprehensive_umap_grid(adata, batch_corrections: List[BatchCorrectionResult],
                                  batch_sources: List[BatchEffectSource], output_dir: str):
    """
    Create comprehensive UMAP grid showing ALL batch correction results.
    """
    logger.info("Creating comprehensive UMAP visualization grid...")

    # Collect all UMAP keys
    umap_keys = [k for k in adata.obsm.keys() if k.startswith('X_umap_')]
    umap_keys = ['X_umap_uncorrected'] + [k for k in umap_keys if k != 'X_umap_uncorrected' and k != 'X_umap']

    if not umap_keys:
        logger.warning("  No UMAPs to visualize")
        return

    significant_batch_cols = [s.column for s in batch_sources if s.is_significant]

    # Create grid for each batch covariate
    for batch_col in significant_batch_cols[:5]:  # Limit to top 5 batch sources
        if batch_col not in adata.obs.columns:
            continue

        n_umaps = len(umap_keys)
        n_cols = min(3, n_umaps)
        n_rows = (n_umaps + n_cols - 1) // n_cols

        fig, axes = plt.subplots(n_rows, n_cols, figsize=(6 * n_cols, 5 * n_rows))
        if n_rows == 1 and n_cols == 1:
            axes = np.array([[axes]])
        elif n_rows == 1:
            axes = axes.reshape(1, -1)
        elif n_cols == 1:
            axes = axes.reshape(-1, 1)

        axes = axes.flatten()

        for idx, umap_key in enumerate(umap_keys):
            ax = axes[idx]
            title = umap_key.replace('X_umap_', '').replace('_', ' ').title()
            create_umap_with_legend(ax, adata, umap_key, batch_col, title,
                                   max_categories=SCBP_GUIDELINES['visualization']['max_categories_for_legend'])

        # Hide extra subplots
        for idx in range(len(umap_keys), len(axes)):
            axes[idx].axis('off')

        plt.suptitle(f'Batch Correction Comparison: {batch_col}', fontsize=16, y=1.00)
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f'umap_grid_{batch_col}.png'), dpi=150, bbox_inches='tight')
        plt.close()


def create_visualizations(adata, batch_sources: List[BatchEffectSource],
                          batch_corrections: List[BatchCorrectionResult],
                          hvg_evaluations: List[HVGEvaluation],
                          output_dir: str, sc):
    """Create comprehensive diagnostic visualizations."""
    os.makedirs(output_dir, exist_ok=True)
    logger.info("Creating visualizations...")

    continuous_cmap = 'RdPu'

    # QC metrics violin
    fig, axes = plt.subplots(1, 4, figsize=(16, 4))
    metrics_to_plot = ['n_genes_by_counts', 'total_counts', 'pct_counts_mt', 'pct_counts_ribo']
    titles = ['Genes per Cell', 'UMI Counts per Cell', 'Mitochondrial %', 'Ribosomal %']

    for ax, metric, title in zip(axes, metrics_to_plot, titles):
        if metric in adata.obs.columns:
            sns.violinplot(y=adata.obs[metric], ax=ax, color='#d73b4a')
            ax.set_title(title, fontsize=12)
            ax.set_ylabel(metric)

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'qc_metrics_violin.png'), dpi=150, bbox_inches='tight')
    plt.close()

    # Counts vs Mito
    if 'total_counts' in adata.obs.columns and 'pct_counts_mt' in adata.obs.columns:
        fig, ax = plt.subplots(figsize=(8, 6))
        scatter = ax.scatter(
            adata.obs['total_counts'], adata.obs['pct_counts_mt'],
            c=adata.obs['pct_counts_mt'], cmap=continuous_cmap, alpha=0.5, s=1
        )
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Mito %')
        ax.set_xlabel('Total Counts')
        ax.set_ylabel('Mitochondrial %')
        ax.set_title('Total Counts vs Mitochondrial Content')
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, 'counts_vs_mito.png'), dpi=150, bbox_inches='tight')
        plt.close()

    # HVG optimization plot
    if hvg_evaluations:
        fig, ax = plt.subplots(figsize=(10, 6))
        n_hvgs = [h.n_hvg for h in hvg_evaluations]
        variances = [h.variance_explained for h in hvg_evaluations]

        ax.plot(n_hvgs, variances, 'o-', linewidth=2, markersize=8, color='#2ecc71')
        ax.set_xlabel('Number of HVGs')
        ax.set_ylabel('Variance Explained')
        ax.set_title('HVG Selection: Variance Captured')
        ax.grid(True, alpha=0.3)

        # Mark the optimal choice
        if any(h.is_optimal for h in hvg_evaluations):
            optimal = next(h for h in hvg_evaluations if h.is_optimal)
            ax.axvline(x=optimal.n_hvg, color='red', linestyle='--', alpha=0.7, label='Selected')
            ax.legend()

        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, 'hvg_optimization.png'), dpi=150, bbox_inches='tight')
        plt.close()

    # Batch source ranking plot
    if batch_sources:
        fig, ax = plt.subplots(figsize=(10, max(6, len(batch_sources[:15]) * 0.4)))
        sources = [s.column for s in batch_sources[:15]]
        variances = [s.variance_explained * 100 for s in batch_sources[:15]]
        colors = ['#d73b4a' if s.is_significant else '#888888' for s in batch_sources[:15]]

        bars = ax.barh(sources[::-1], variances[::-1], color=colors[::-1])
        ax.axvline(x=SCBP_GUIDELINES['batch_correction']['significance_threshold'] * 100,
                   color='black', linestyle='--', label='Significance threshold')
        ax.set_xlabel('Variance Explained (%)')
        ax.set_title('Batch Effect Sources (ranked by variance explained)')
        ax.legend()

        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, 'batch_sources_ranking.png'), dpi=150, bbox_inches='tight')
        plt.close()

    # scIB-metrics visualizations
    create_scib_metrics_benchmark_table(batch_corrections, output_dir)

    # Comprehensive UMAP grids
    create_comprehensive_umap_grid(adata, batch_corrections, batch_sources, output_dir)


def generate_report(state: AgentState, output_dir: str) -> str:
    """Generate a comprehensive diagnostic report."""
    logger.info("Generating diagnostic report...")

    report_filename = generate_output_filename('diagnostic_report', 'report', 'md')
    report_path = os.path.join(output_dir, report_filename)

    with open(report_path, 'w') as f:
        f.write("# Single-Cell QC Diagnostic Report\n\n")
        f.write(f"**Run ID:** {state.run_id}\n")
        f.write(f"**User:** {state.username}\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Input:** {state.input_file}\n\n")

        f.write("## Pipeline Configuration\n\n")
        f.write("- **Focus:** Diagnostic batch effect evaluation\n")
        f.write("- **PCs:** Fixed at 50 (for consistency)\n")
        f.write("- **Normalization:** sqrt transformation (preserves raw counts)\n")
        f.write("- **HVG optimization:** Tested multiple values\n")
        f.write("- **Batch correction:** Comprehensive testing (all methods × all sources)\n\n")

        f.write("## Quality Control Summary\n\n")
        for step_name, result in state.step_results.items():
            f.write(f"### {step_name}\n")
            f.write(f"- **Status:** {'✓ Pass' if result.is_satisfactory else '✗ Fail'}\n")
            f.write(f"- **Metrics:**\n")
            for k, v in result.metrics.items():
                f.write(f"  - {k}: {v}\n")
            if result.issues:
                f.write(f"- **Issues:** {', '.join(result.issues)}\n")
            f.write("\n")

        if state.hvg_evaluations:
            f.write("## HVG Selection\n\n")
            f.write("| n_HVGs | Variance Explained | Selected |\n")
            f.write("|--------|-------------------|----------|\n")
            for hvg_eval in state.hvg_evaluations:
                marker = "✓" if hvg_eval.is_optimal else ""
                f.write(f"| {hvg_eval.n_hvg} | {hvg_eval.variance_explained:.2%} | {marker} |\n")
            f.write("\n")

        if state.batch_sources:
            f.write("## Batch Effect Sources\n\n")
            f.write("| Rank | Source | n_Batches | Variance Explained | Significant |\n")
            f.write("|------|--------|-----------|-------------------|-------------|\n")
            for source in state.batch_sources[:10]:
                sig = "✓" if source.is_significant else ""
                f.write(f"| {source.rank} | {source.column} | {source.n_batches} | {source.variance_explained:.1%} | {sig} |\n")
            f.write("\n")

        if state.batch_corrections:
            f.write("## Batch Correction Results\n\n")
            f.write("| Method | Batch Key | Silhouette | PCR | Overall Score | Success |\n")
            f.write("|--------|-----------|------------|-----|---------------|----------|\n")
            for result in state.batch_corrections:
                sil = result.metrics.get('silhouette_batch', 0)
                pcr = result.metrics.get('pcr_batch', 0)
                overall = result.metrics.get('overall_score', 0)
                success = "✓" if result.is_successful else "✗"
                f.write(f"| {result.method} | {result.batch_key} | {sil:.3f} | {pcr:.3f} | {overall:.3f} | {success} |\n")
            f.write("\n")
            if state.best_batch_correction:
                f.write(f"**Best correction:** {state.best_batch_correction}\n\n")

        f.write("## Autonomous Decisions\n\n")
        for i, decision in enumerate(state.decisions, 1):
            f.write(f"### Decision {i}: {decision.step}\n")
            f.write(f"- **Action:** {decision.action}\n")
            f.write(f"- **Rationale:** {decision.rationale}\n")
            f.write(f"- **Timestamp:** {decision.timestamp}\n\n")

    logger.info(f"  Report saved to: {report_path}")
    return report_path


# =============================================================================
# Main Pipeline
# =============================================================================

def run_full_pipeline(input_file: str, output_dir: str = './agentic_qc_output',
                     base_name: str = None) -> str:
    """
    Run the full autonomous QC pipeline with diagnostic focus.

    Parameters:
    -----------
    input_file : str
        Path to input h5ad file
    output_dir : str
        Directory for output files
    base_name : str, optional
        Base name for output files (default: input filename)

    Returns:
    --------
    str : JSON string with run results
    """
    sc = setup_scanpy()

    # Setup
    os.makedirs(output_dir, exist_ok=True)
    run_id = get_timestamp()
    username = get_username()

    if base_name is None:
        base_name = Path(input_file).stem
    
    # Setup logging to file
    log_path = setup_logging(output_dir, base_name)
    
    # Initialize resource tracker
    resource_tracker = ResourceTracker()

    logger.info("\n" + "=" * 60)
    logger.info("AGENTIC SINGLE-CELL QC DIAGNOSTIC PIPELINE v5.0")
    logger.info("=" * 60)
    logger.info(f"Input: {input_file}")
    logger.info(f"Output: {output_dir}")
    logger.info(f"Run ID: {run_id}")
    logger.info(f"User: {username}")
    logger.info(f"Log file: {log_path}")

    # Initialize state
    state = AgentState(
        input_file=input_file,
        output_dir=output_dir,
        current_step='initialization',
        iteration=0,
        run_id=run_id,
        username=username
    )

    # Load data
    logger.info("\n" + "=" * 40)
    logger.info("Loading Data")
    logger.info("=" * 40)

    adata = sc.read_h5ad(input_file)
    logger.info(f"Loaded: {adata.n_obs} cells x {adata.n_vars} genes")

    # Store raw counts
    if 'counts' not in adata.layers and sparse.issparse(adata.X):
        adata.layers['counts'] = adata.X.copy()
    elif 'counts' not in adata.layers:
        adata.layers['counts'] = adata.X.copy()

    # Set raw
    adata.raw = adata.copy()

    species = annotate_gene_groups(adata)
    logger.info(f"Dataset: {adata.n_obs} cells x {adata.n_vars} genes")

    # Find primary batch key (for doublet detection)
    batch_cols = ['sample', 'donor', 'batch', 'cell_source', 'source', 'library_id']
    primary_batch_key = None
    for col in batch_cols:
        if col in adata.obs.columns:
            primary_batch_key = col
            break

    if primary_batch_key:
        logger.info(f"Primary batch key: '{primary_batch_key}' ({adata.obs[primary_batch_key].nunique()} unique values)")

    # Calculate QC metrics
    qc_vars = [v for v in ['mt', 'ribo', 'hb'] if v in adata.var.columns]
    if 'pct_counts_mt' not in adata.obs.columns:
        sc.pp.calculate_qc_metrics(adata, qc_vars=qc_vars, percent_top=None, log1p=False, inplace=True)

    # Step 1: Cell Filtering
    logger.info("\n" + "=" * 40)
    logger.info("STEP 1: Cell Filtering")
    logger.info("=" * 40)
    
    resource_tracker.start_step('cell_filtering')
    filter_params = SCBP_GUIDELINES['filtering'].copy()
    adata, filter_result = step_filter_cells(adata, filter_params, sc)
    state.step_results['cell_filtering'] = filter_result
    state.parameters['filtering'] = filter_params
    state.iteration += 1
    resource_tracker.end_step('cell_filtering')
    logger.info(f"  Resource: {resource_tracker.step_times['cell_filtering']['duration']:.1f}s, "
                f"Memory: {resource_tracker.get_current_memory():.2f}GB")

    # Step 2: Remove small samples
    if primary_batch_key:
        logger.info("\n" + "=" * 40)
        logger.info("STEP 2: Remove Small Samples")
        logger.info("=" * 40)

        min_cells = SCBP_GUIDELINES['batch_correction']['min_cells_per_batch']
        adata, removed_samples = step_remove_small_samples(adata, primary_batch_key, min_cells)
        if removed_samples:
            state.decisions.append(Decision(
                timestamp=datetime.now().isoformat(),
                step='remove_small_samples',
                action=f"Removed {len(removed_samples)} samples with <{min_cells} cells",
                rationale="Samples with too few cells cannot be used for sample-wise analysis",
                parameters_before={'samples': 'all'},
                parameters_after={'samples_removed': removed_samples}
            ))

    # Step 3: Doublet Detection
    logger.info("\n" + "=" * 40)
    logger.info("STEP 3: Doublet Detection")
    logger.info("=" * 40)

    adata, doublet_result = step_doublet_detection(adata, primary_batch_key, sc)
    state.step_results['doublet_detection'] = doublet_result
    state.iteration += 1

    # Step 4: HVG Optimization
    logger.info("\n" + "=" * 40)
    logger.info("STEP 4: Normalization and HVG Optimization")
    logger.info("=" * 40)

    hvg_candidates = SCBP_GUIDELINES['hvg_candidates']
    hvg_results = {}
    hvg_evaluations = []

    for n_hvg in hvg_candidates:
        adata_test, hvg_result, hvg_eval = step_normalize_and_hvg(adata.copy(), n_hvg, primary_batch_key, sc)
        hvg_results[n_hvg] = {'adata': adata_test, 'result': hvg_result, 'evaluation': hvg_eval}
        hvg_evaluations.append(hvg_eval)

    # Select best HVG based on variance explained with diminishing returns consideration
    best_hvg_idx = 0
    best_score = 0
    for i, hvg_eval in enumerate(hvg_evaluations):
        # Score balances variance explained with parsimony (penalize very high HVG counts)
        score = hvg_eval.variance_explained - (0.00001 * hvg_eval.n_hvg)
        if score > best_score:
            best_score = score
            best_hvg_idx = i

    hvg_evaluations[best_hvg_idx].is_optimal = True
    best_hvg = hvg_candidates[best_hvg_idx]

    adata = hvg_results[best_hvg]['adata']
    state.step_results['normalization_hvg'] = hvg_results[best_hvg]['result']
    state.hvg_evaluations = hvg_evaluations
    state.best_hvg = best_hvg
    state.parameters['hvg_selection'] = {'n_top_genes': best_hvg, 'tested_values': hvg_candidates}
    state.iteration += 1

    state.decisions.append(Decision(
        timestamp=datetime.now().isoformat(),
        step='hvg_selection',
        action=f"Selected {best_hvg} HVGs after testing {hvg_candidates}",
        rationale=f"Optimal variance/complexity tradeoff (variance: {hvg_evaluations[best_hvg_idx].variance_explained:.2%})",
        parameters_before={'n_top_genes': 'default'},
        parameters_after={'n_top_genes': best_hvg},
        metrics_before={'variance': 0},
        metrics_after={'variance': hvg_evaluations[best_hvg_idx].variance_explained}
    ))

    # Step 5: Cell Cycle Scoring
    logger.info("\n" + "=" * 40)
    logger.info("STEP 5: Cell Cycle Scoring")
    logger.info("=" * 40)

    adata, cc_result = step_cell_cycle_scoring(adata, species, sc)
    state.step_results['cell_cycle_scoring'] = cc_result
    state.iteration += 1

    # Step 6: Embedding (Fixed PCs)
    logger.info("\n" + "=" * 40)
    logger.info("STEP 6: Embedding (Fixed 50 PCs)")
    logger.info("=" * 40)

    n_pcs = SCBP_GUIDELINES['embedding']['n_pcs']
    adata, embed_result = step_compute_embedding_fixed(adata, sc, n_pcs=n_pcs)
    state.step_results['embedding'] = embed_result
    state.parameters['embedding'] = {'n_pcs': n_pcs}
    state.iteration += 1

    # Step 7: Identify Batch Sources
    logger.info("\n" + "=" * 40)
    logger.info("STEP 7: Comprehensive Batch Effect Identification")
    logger.info("=" * 40)

    batch_sources = identify_batch_sources(adata)
    state.batch_sources = batch_sources

    # Step 8: Comprehensive Batch Correction Testing
    logger.info("\n" + "=" * 40)
    logger.info("STEP 8: Comprehensive Batch Correction Testing")
    logger.info("=" * 40)

    adata, batch_corrections, best_correction = step_batch_correction_comprehensive(
        adata, batch_sources, n_pcs, sc
    )
    state.batch_corrections = batch_corrections
    state.best_batch_correction = best_correction

    if best_correction:
        state.decisions.append(Decision(
            timestamp=datetime.now().isoformat(),
            step='batch_correction',
            action=f"Selected {best_correction} as best batch correction",
            rationale="Highest overall scIB-metrics score across all method×covariate combinations",
            parameters_before={'method': 'none'},
            parameters_after={'method': best_correction}
        ))

    # Restore raw counts to .X and save sqrt_norm in layer
    if 'counts' in adata.layers:
        # Keep sqrt_norm in layer
        if adata.X is not None and 'sqrt_norm' not in adata.layers:
            adata.layers['sqrt_norm'] = adata.X.copy()
        # Restore raw counts to .X
        adata.X = adata.layers['counts'].copy()
        logger.info("  Restored raw counts to .X (sqrt_norm preserved in layer)")

    # Set .raw to contain raw counts
    adata.raw = adata.copy()

    # Remove doublets
    if 'predicted_doublet' in adata.obs.columns:
        n_before = adata.n_obs
        adata = adata[~adata.obs['predicted_doublet']].copy()
        n_removed = n_before - adata.n_obs
        logger.info(f"\nRemoved {n_removed} doublets. Final: {adata.n_obs} cells")

    # Visualizations
    logger.info("\n" + "=" * 40)
    logger.info("Creating Comprehensive Visualizations")
    logger.info("=" * 40)

    create_visualizations(adata, batch_sources, batch_corrections, hvg_evaluations, output_dir, sc)

    # Save output with timestamped filename
    output_filename = generate_output_filename(base_name, 'diagnostic', 'h5ad')
    output_path = os.path.join(output_dir, output_filename)
    adata.write_h5ad(output_path)
    logger.info(f"\nOutput saved to: {output_path}")

    # Generate report
    report_path = generate_report(state, output_dir)

    # Save state
    state_filename = generate_output_filename(base_name, 'state', 'json')
    state_path = os.path.join(output_dir, state_filename)
    with open(state_path, 'w') as f:
        json.dump(state.to_dict(), f, indent=2, default=str)
    
    # Generate and save resource usage report
    resource_report = resource_tracker.get_report()
    resource_filename = generate_output_filename(base_name, 'resources', 'json')
    resource_path = os.path.join(output_dir, resource_filename)
    with open(resource_path, 'w') as f:
        json.dump(resource_report, f, indent=2, default=str)
    
    logger.info("\n" + "=" * 60)
    logger.info("RESOURCE USAGE REPORT")
    logger.info("=" * 60)
    logger.info(f"Total time: {resource_report['total_time_formatted']}")
    logger.info(f"Peak memory: {resource_report['peak_memory_gb']:.2f} GB")
    logger.info(f"Current memory: {resource_report['current_memory_gb']:.2f} GB")
    logger.info(f"Detailed timing saved to: {resource_path}")
    
    # Log top 5 slowest steps
    sorted_steps = sorted(resource_report['step_times'].items(), key=lambda x: x[1], reverse=True)[:5]
    if sorted_steps:
        logger.info("\nTop 5 slowest steps:")
        for step_name, duration in sorted_steps:
            logger.info(f"  {step_name}: {duration:.1f}s")

    # Summary
    logger.info("\n" + "=" * 60)
    logger.info("DIAGNOSTIC PIPELINE COMPLETE")
    logger.info("=" * 60)
    logger.info(f"Final dataset: {adata.n_obs} cells x {adata.n_vars} genes")
    logger.info(f"HVGs: {best_hvg} (variance: {hvg_evaluations[best_hvg_idx].variance_explained:.2%})")
    logger.info(f"PCs: {n_pcs} (fixed)")
    logger.info(f"Batch sources identified: {len([s for s in batch_sources if s.is_significant])}")
    logger.info(f"Batch corrections tested: {len(batch_corrections)}")
    logger.info(f"Best correction: {best_correction}")
    logger.info(f"Decisions made: {len(state.decisions)}")
    logger.info(f"Output: {output_path}")
    logger.info(f"Report: {report_path}")
    logger.info(f"Log file: {log_path}")
    logger.info(f"Normalization: sqrt (raw counts in .X)")

    result = {
        'status': 'completed',
        'run_id': run_id,
        'username': username,
        'output_file': output_path,
        'report_file': report_path,
        'state_file': state_path,
        'log_file': log_path,
        'resource_report': resource_path,
        'final_shape': {'n_cells': adata.n_obs, 'n_genes': adata.n_vars},
        'parameters': {
            'hvg': best_hvg,
            'n_pcs': n_pcs,
            'best_batch_correction': best_correction,
            'normalization': 'sqrt'
        },
        'batch_sources': [s.column for s in batch_sources if s.is_significant],
        'batch_corrections_tested': len(batch_corrections),
        'decisions': len(state.decisions),
        'resources': {
            'total_time': resource_report['total_time_formatted'],
            'peak_memory_gb': resource_report['peak_memory_gb']
        }
    }

    return json.dumps(result, indent=2)


# =============================================================================
# CLI Entry Point
# =============================================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Agentic Single-Cell QC Diagnostic Pipeline v5.0",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python agentic_qc_pipeline.py data.h5ad -o ./output
  python agentic_qc_pipeline.py input.h5ad -o ./qc_results --name my_project

Key Features:
  - Diagnostic focus: comprehensive batch effect testing
  - Fixed 50 PCs for consistency
  - sqrt normalization (preserves raw counts)
  - Full method × covariate matrix testing
  - scIB-metrics evaluation with visualizations
        """
    )
    parser.add_argument('input_file', help='Input h5ad file path')
    parser.add_argument('--output-dir', '-o', default='./agentic_qc_output',
                       help='Output directory (default: ./agentic_qc_output)')
    parser.add_argument('--name', '-n', default=None,
                       help='Base name for output files (default: input filename)')

    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"Error: Input file not found: {args.input_file}")
        sys.exit(1)

    print(run_full_pipeline(args.input_file, args.output_dir, args.name))
