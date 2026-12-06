"""Search a precomputed Islamic-art DINOv2 feature index."""
from __future__ import annotations
from pathlib import Path
from typing import Dict, Tuple
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = {"uid", "museum", "title", "category", "image_url", "object_url"}

def load_metadata(metadata_path: Path) -> pd.DataFrame:
    metadata_path = Path(metadata_path)
    if not metadata_path.is_file():
        raise FileNotFoundError(f"Metadata CSV was not found: {metadata_path}")
    frame = pd.read_csv(metadata_path).fillna("")
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError("Metadata CSV is missing required columns: " + ", ".join(sorted(missing)))
    frame = frame[frame["category"].astype(str).eq("Islamic")].copy()
    frame = frame.drop_duplicates(subset=["uid"], keep="last").reset_index(drop=True)
    if frame.empty:
        raise ValueError("The metadata file contains no Islamic-art records.")
    return frame

def _load_feature(feature_path: Path) -> Tuple[np.ndarray, np.ndarray] | None:
    if not feature_path.is_file():
        return None
    try:
        with np.load(feature_path, allow_pickle=False) as saved:
            global_vector = saved["global_vector"].astype(np.float32)
            local_vectors = saved["local_vectors"].astype(np.float32)
        if global_vector.ndim != 1 or local_vectors.ndim != 2:
            return None
        return global_vector, local_vectors
    except (OSError, KeyError, ValueError):
        return None

def search_similar_artworks(query_global: np.ndarray, query_local: np.ndarray, metadata: pd.DataFrame, feature_dir: Path, chunk_size: int = 64) -> Tuple[pd.DataFrame, Dict[str, int]]:
    """Compare every available indexed object using the notebook's scoring weights."""
    feature_dir = Path(feature_dir)
    if not feature_dir.is_dir():
        raise FileNotFoundError(f"DINOv2 feature directory was not found: {feature_dir}")
    if chunk_size < 1:
        raise ValueError("chunk_size must be at least 1")
    q_global = np.asarray(query_global, dtype=np.float32).reshape(-1)
    q_local = np.asarray(query_local, dtype=np.float32)
    if q_local.ndim != 2:
        raise ValueError("Query local features must be a two-dimensional array.")

    scored_batches = []
    missing_features = malformed_features = compared = 0
    for start in range(0, len(metadata), chunk_size):
        chunk = metadata.iloc[start : start + chunk_size]
        rows, global_vectors, local_vectors = [], [], []
        for row in chunk.to_dict(orient="records"):
            uid = str(row.get("uid", "")).strip()
            feature = _load_feature(feature_dir / f"{uid}.npz") if uid else None
            if feature is None:
                missing_features += 1
                continue
            global_vector, local = feature
            if global_vector.shape != q_global.shape or local.shape != q_local.shape:
                malformed_features += 1
                continue
            rows.append(row)
            global_vectors.append(global_vector)
            local_vectors.append(local)
        if not rows:
            continue

        G = np.stack(global_vectors).astype(np.float32, copy=False)
        L = np.stack(local_vectors).astype(np.float32, copy=False)
        global_scores = G @ q_global
        local_similarities = np.einsum("qd,nkd->nqk", q_local, L, optimize=True)
        query_to_candidate = local_similarities.max(axis=2).mean(axis=1)
        candidate_to_query = local_similarities.max(axis=1).mean(axis=1)
        local_scores = (query_to_candidate + candidate_to_query) / 2.0
        combined_scores = (0.60 * global_scores) + (0.40 * local_scores)
        batch = pd.DataFrame(rows)
        batch["global_similarity"] = global_scores
        batch["local_similarity"] = local_scores
        batch["combined_similarity"] = combined_scores
        scored_batches.append(batch)
        compared += len(batch)

    if not scored_batches:
        raise RuntimeError("No usable DINOv2 features were found. Check that each metadata uid has a matching <uid>.npz file.")
    results = pd.concat(scored_batches, ignore_index=True)
    results = results.sort_values("combined_similarity", ascending=False).reset_index(drop=True)
    stats = {"metadata_records": int(len(metadata)), "compared": int(compared), "missing_features": int(missing_features), "malformed_features": int(malformed_features)}
    return results, stats
