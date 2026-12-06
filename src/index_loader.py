"""Download and prepare the prebuilt DINOv2 index stored with Git LFS."""
from __future__ import annotations
import os
import zipfile
from pathlib import Path
import requests
import streamlit as st

REPO = "islamali664011/Islamic-Art-Similarity-dinov2"
ARCHIVE_URL = f"https://media.githubusercontent.com/media/{REPO}/main/data/islamic_art_index.zip"
CACHE_DIR = Path(os.getenv("STREAMLIT_CACHE_DIR", "/tmp/islamic_art_similarity"))
ARCHIVE_PATH = CACHE_DIR / "islamic_art_index.zip"
INDEX_DIR = Path(os.getenv("ISLAMIC_ART_INDEX_DIR", CACHE_DIR / "index"))

def _find_index(root: Path) -> Path:
    candidates = [root, *[p for p in root.rglob("*") if p.is_dir() and p.name.lower() in {"mac_dinov2_islamic_only", "index"}]]
    for folder in candidates:
        metadata = list(folder.rglob("islamic_museum_metadata.csv"))
        features = list(folder.rglob("features"))
        for csv in metadata:
            for feature_dir in features:
                if feature_dir.is_dir() and (csv.parent == feature_dir.parent):
                    return csv.parent
    raise RuntimeError("لم أجد islamic_museum_metadata.csv ومجلد features معًا داخل ملف الفهرس.")

def ensure_index() -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    marker = INDEX_DIR / "islamic_museum_metadata.csv"
    if marker.is_file() and (INDEX_DIR / "features").is_dir():
        return INDEX_DIR
    if not ARCHIVE_PATH.is_file() or not zipfile.is_zipfile(ARCHIVE_PATH):
        if ARCHIVE_PATH.exists():
            ARCHIVE_PATH.unlink()
        with st.spinner("تحميل فهرس القطع وخصائص DINOv2 (نحو 114 ميجابايت) من GitHub..."):
            response = requests.get(ARCHIVE_URL, stream=True, timeout=(30, 300))
            response.raise_for_status()
            with ARCHIVE_PATH.open("wb") as output:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        output.write(chunk)
        if not zipfile.is_zipfile(ARCHIVE_PATH):
            ARCHIVE_PATH.unlink(missing_ok=True)
            raise RuntimeError("GitHub لم يُرجع ملف ZIP الفعلي. تحقق من أن ملف LFS data/islamic_art_index.zip موجود على الفرع main.")
    extract_root = CACHE_DIR / "extracted"
    extract_root.mkdir(parents=True, exist_ok=True)
    with st.spinner("فك ضغط الفهرس وتجهيزه لأول مرة..."):
        with zipfile.ZipFile(ARCHIVE_PATH) as archive:
            archive.extractall(extract_root)
        found = _find_index(extract_root)
        INDEX_DIR.mkdir(parents=True, exist_ok=True)
        import shutil
        source_csv = found / "islamic_museum_metadata.csv"
        source_features = found / "features"
        shutil.copy2(source_csv, INDEX_DIR / source_csv.name)
        if (INDEX_DIR / "features").exists():
            shutil.rmtree(INDEX_DIR / "features")
        shutil.copytree(source_features, INDEX_DIR / "features")
    return INDEX_DIR
