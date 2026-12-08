"""FastAPI backend for MIRATH — Islamic art visual discovery."""
from __future__ import annotations

import io
import os
import threading
from functools import lru_cache
from pathlib import Path
from typing import Any

import pandas as pd
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps, UnidentifiedImageError

from webapp.index_service import ensure_index, get_index_paths, index_is_ready

ROOT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT_DIR / "webapp" / "static"
MAX_UPLOAD_MB = int(os.getenv("MIRATH_MAX_UPLOAD_MB", "12"))
Image.MAX_IMAGE_PIXELS = 50_000_000

app = FastAPI(
    title="MIRATH — Islamic Art Visual Intelligence",
    description="Visual similarity search across six museum collections, powered by DINOv2.",
    version="1.0.0",
)
app.mount("/assets", StaticFiles(directory=STATIC_DIR), name="assets")

_STATE_LOCK = threading.Lock()
_MODEL_LOCK = threading.Lock()
_SEARCH_LOCK = threading.Lock()
_INDEX_STATE: dict[str, Any] = {
    "phase": "ready" if index_is_ready() else "missing",
    "progress": 100 if index_is_ready() else 0,
    "message": "Search index is ready." if index_is_ready() else "The search index has not been prepared on this server.",
    "error": None,
}
_MODEL: tuple[Any, Any] | None = None


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


def _load_metadata() -> pd.DataFrame:
    metadata_path, _feature_dir = get_index_paths()
    if not metadata_path.is_file():
        raise FileNotFoundError("The museum metadata index is not installed.")
    return _load_metadata_cached(str(metadata_path), metadata_path.stat().st_mtime_ns)


@lru_cache(maxsize=2)
def _load_metadata_cached(path_text: str, _modified_ns: int) -> pd.DataFrame:
    from src.similarity_search import load_metadata
    return load_metadata(Path(path_text))


def _get_model() -> tuple[Any, Any]:
    global _MODEL
    if _MODEL is None:
        with _MODEL_LOCK:
            if _MODEL is None:
                from src.dinov2_engine import load_dinov2_model
                _MODEL = load_dinov2_model()
    return _MODEL


def _index_summary() -> dict[str, Any]:
    ready = index_is_ready()
    with _STATE_LOCK:
        state = dict(_INDEX_STATE)
    count = 0
    museum_names: list[str] = []
    if ready:
        try:
            metadata = _load_metadata()
            count = int(len(metadata))
            museum_names = sorted(metadata["museum"].dropna().astype(str).unique().tolist())
        except Exception as exc:
            ready = False
            state.update({"phase": "error", "error": str(exc), "message": "The installed index could not be read."})
    return {
        "ready": ready,
        "phase": state["phase"],
        "progress": state["progress"],
        "message": state["message"],
        "error": state["error"],
        "records": count,
        "museums": len(museum_names),
        "museum_names": museum_names,
    }


def _set_index_state(phase: str, progress: int, message: str, error: str | None = None) -> None:
    with _STATE_LOCK:
        _INDEX_STATE.update({"phase": phase, "progress": max(0, min(100, int(progress))), "message": message, "error": error})


def _prepare_index_task() -> None:
    _set_index_state("downloading", 1, "Preparing the museum search index…")
    try:
        ensure_index(lambda percent, message: _set_index_state("downloading", percent, message))
        metadata = _load_metadata()
        _set_index_state("ready", 100, f"Search is ready across {len(metadata):,} indexed records.")
    except Exception as exc:
        _set_index_state("error", 0, "The search index could not be prepared.", f"{type(exc).__name__}: {exc}")


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "mirath-api"}


@app.get("/api/index/status")
def index_status() -> dict[str, Any]:
    return _index_summary()


@app.post("/api/index/prepare")
def prepare_index() -> dict[str, Any]:
    state = _index_summary()
    if state["ready"]:
        return state
    with _STATE_LOCK:
        if _INDEX_STATE["phase"] == "downloading":
            return dict(_INDEX_STATE)
        _INDEX_STATE.update({"phase": "downloading", "progress": 1, "message": "Starting the first-time index download…", "error": None})
    thread = threading.Thread(target=_prepare_index_task, name="mirath-index-setup", daemon=True)
    thread.start()
    return _index_summary()


@app.get("/api/museums")
def museums() -> dict[str, Any]:
    if not index_is_ready():
        raise HTTPException(status_code=409, detail="The search index is not ready yet.")
    metadata = _load_metadata()
    counts = metadata.groupby("museum").size().sort_values(ascending=False)
    return {"museums": [{"name": str(name), "records": int(count)} for name, count in counts.items()]}


def _safe_text(value: Any) -> str:
    if value is None:
        return ""
    try:
        if pd.isna(value):
            return ""
    except (TypeError, ValueError):
        pass
    return str(value).strip()


def _run_visual_search(image_bytes: bytes, selected_museums: list[str], top_k: int) -> dict[str, Any]:
    if not index_is_ready():
        raise HTTPException(status_code=409, detail="The search index is not ready. Prepare it first.")
    with _SEARCH_LOCK:
        try:
            with Image.open(io.BytesIO(image_bytes)) as source:
                source.verify()
            with Image.open(io.BytesIO(image_bytes)) as source:
                query_image = ImageOps.exif_transpose(source).convert("RGB")
                query_image.load()
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
            raise HTTPException(status_code=400, detail="This image could not be opened safely. Try a JPG, PNG or WebP image.") from exc

        try:
            from src.dinov2_engine import embed_query_image
            from src.similarity_search import search_similar_artworks
            model, device = _get_model()
            query_global, query_local = embed_query_image(query_image, model, device)
            metadata = _load_metadata()
            _metadata_path, feature_dir = get_index_paths()
            results, stats = search_similar_artworks(
                query_global=query_global, query_local=query_local, metadata=metadata,
                feature_dir=feature_dir, chunk_size=64,
            )
        except HTTPException:
            raise
        except Exception as exc:
            raise HTTPException(status_code=500, detail=f"The visual search could not be completed: {type(exc).__name__}: {exc}") from exc

        if selected_museums:
            results = results[results["museum"].astype(str).isin(selected_museums)].copy()
        results = results.head(top_k)
        items = []
        for rank, row in enumerate(results.to_dict(orient="records"), start=1):
            items.append({
                "rank": rank,
                "uid": _safe_text(row.get("uid")),
                "museum": _safe_text(row.get("museum")),
                "title": _safe_text(row.get("title")) or "Untitled artwork",
                "category": _safe_text(row.get("category")),
                "date": _safe_text(row.get("date")),
                "place_of_origin": _safe_text(row.get("place_of_origin")),
                "image_url": _safe_text(row.get("image_url")),
                "object_url": _safe_text(row.get("object_url")),
                "combined_similarity": float(row.get("combined_similarity", 0.0)),
                "global_similarity": float(row.get("global_similarity", 0.0)),
                "local_similarity": float(row.get("local_similarity", 0.0)),
            })
        return {
            "results": items,
            "stats": {
                "metadata_records": int(stats["metadata_records"]),
                "compared": int(stats["compared"]),
                "missing_features": int(stats["missing_features"]),
                "malformed_features": int(stats["malformed_features"]),
                "returned": len(items),
            },
            "method": {"global_weight": 0.60, "local_weight": 0.40},
            "notice": "Similarity scores rank visual resemblance. They are not probabilities and do not establish shared authorship, workshop or historical origin.",
        }


@app.post("/api/search")
async def search_artworks(
    image: UploadFile = File(...),
    top_k: int = Form(24),
    museums_filter: str = Form(""),
) -> dict[str, Any]:
    if not index_is_ready():
        raise HTTPException(status_code=409, detail="The search index is not ready. Prepare it first.")
    if top_k < 1 or top_k > 60:
        raise HTTPException(status_code=422, detail="Choose between 1 and 60 results.")
    content_type = (image.content_type or "").lower()
    if content_type not in {"image/jpeg", "image/png", "image/webp"}:
        raise HTTPException(status_code=415, detail="Upload a JPG, PNG or WebP image.")
    image_bytes = await image.read((MAX_UPLOAD_MB * 1024 * 1024) + 1)
    if not image_bytes:
        raise HTTPException(status_code=400, detail="The uploaded image is empty.")
    if len(image_bytes) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"The image is larger than the {MAX_UPLOAD_MB} MB upload limit.")
    chosen = [name.strip() for name in museums_filter.split("||") if name.strip()]
    return await run_in_threadpool(_run_visual_search, image_bytes, chosen, top_k)
