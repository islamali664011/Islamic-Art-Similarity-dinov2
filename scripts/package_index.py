"""Package the notebook's generated metadata and DINOv2 feature vectors for Streamlit.

Run from the repository root, or point --source to the Kaggle notebook project:
python scripts/package_index.py --source /kaggle/working/MAC_DINOv2_Islamic_Only --output /kaggle/working/islamic_art_index

The app needs the metadata CSV and the DINOv2 .npz feature files.
"""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path
import pandas as pd

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Notebook project directory")
    parser.add_argument("--output", type=Path, required=True, help="Portable index output directory")
    args = parser.parse_args()
    source = args.source.expanduser().resolve()
    output = args.output.expanduser().resolve()
    metadata_source = source / "islamic_museum_metadata.csv"
    feature_source = source / "features"
    if not metadata_source.is_file():
        raise FileNotFoundError(f"Notebook metadata CSV is missing: {metadata_source}")
    if not feature_source.is_dir():
        raise FileNotFoundError(f"DINOv2 feature directory is missing: {feature_source}")
    metadata = pd.read_csv(metadata_source).fillna("")
    required = {"uid", "category", "museum", "title", "image_url", "object_url"}
    missing = required.difference(metadata.columns)
    if missing:
        raise ValueError("Metadata is missing required columns: " + ", ".join(sorted(missing)))
    metadata = metadata[metadata["category"].astype(str).eq("Islamic")].copy()
    metadata = metadata.drop_duplicates(subset=["uid"], keep="last").reset_index(drop=True)
    output.mkdir(parents=True, exist_ok=True)
    feature_output = output / "features"
    feature_output.mkdir(parents=True, exist_ok=True)
    copied = 0
    missing_features = []
    for uid in metadata["uid"].astype(str):
        feature_file = feature_source / f"{uid}.npz"
        if not feature_file.is_file():
            missing_features.append(uid)
            continue
        with __import__("numpy").load(feature_file, allow_pickle=False) as saved:
            if not {"global_vector", "local_vectors"}.issubset(saved.files):
                missing_features.append(uid)
                continue
        shutil.copy2(feature_file, feature_output / feature_file.name)
        copied += 1
    # The notebook's image_path values point into Kaggle's temporary filesystem.
    # They are not needed for global/local DINOv2 similarity search in Streamlit.
    if "image_path" in metadata.columns:
        metadata["image_path"] = ""
    metadata.to_csv(output / "islamic_museum_metadata.csv", index=False, encoding="utf-8-sig")
    print(f"Islamic metadata records: {len(metadata)}")
    print(f"DINOv2 feature files copied: {copied}")
    print(f"Records without valid features: {len(missing_features)}")
    if missing_features:
        print("First missing UIDs:", ", ".join(missing_features[:20]))
    print(f"Portable index directory: {output}")

if __name__ == "__main__":
    main()
