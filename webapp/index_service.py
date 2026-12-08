"""Download and validate the precomputed DINOv2 index outside Streamlit."""
from __future__ import annotations

import os
import shutil
import threading
import zipfile
from pathlib import Path, PurePosixPath
from typing import Callable

import requests

CACHE_ROOT = Path(os.getenv("MIRATH_CACHE_DIR", str(Path.home() / ".cache" / "mirath")))
INDEX_DIR = Path(os.getenv("ISLAMIC_ART_INDEX_DIR", str(CACHE_ROOT / "index"))).expanduser()
ARCHIVE_PATH = CACHE_ROOT / "islamic_art_index.zip"
REPOSITORY = "islamali664011/Islamic-Art-Similarity-dinov2"
DEFAULT_ARCHIVE_URL = f"https://media.githubusercontent.com/media/{REPOSITORY}/main/data/islamic_art_index.zip"
ARCHIVE_URL = os.getenv("ISLAMIC_ART_INDEX_URL", DEFAULT_ARCHIVE_URL)
_DOWNLOAD_LOCK = threading.Lock()


def index_is_ready() -> bool:
    return (INDEX_DIR / "islamic_museum_metadata.csv").is_file() and (INDEX_DIR / "features").is_dir()


def _find_index(root: Path) -> Path:
    for csv_path in root.rglob("islamic_museum_metadata.csv"):
        if (csv_path.parent / "features").is_dir():
            return csv_path.parent
    raise RuntimeError("The archive does not contain islamic_museum_metadata.csv and its matching features folder.")


def _safe_extract(archive: zipfile.ZipFile, destination: Path) -> None:
    destination_resolved = destination.resolve()
    members = archive.infolist()
    expanded_size = sum(member.file_size for member in members)
    if expanded_size > 3 * 1024 * 1024 * 1024:
        raise RuntimeError("The expanded index archive is larger than the 3 GB safety limit.")
    for member in members:
        member_path = PurePosixPath(member.filename)
        if member_path.is_absolute() or ".." in member_path.parts:
            raise RuntimeError("The index archive contains an unsafe file path.")
        target = (destination / Path(*member_path.parts)).resolve()
        if target != destination_resolved and destination_resolved not in target.parents:
            raise RuntimeError("The index archive contains a path outside the extraction folder.")
        archive.extract(member, destination)


def ensure_index(progress: Callable[[int, str], None] | None = None) -> Path:
    """Ensure that the prepared metadata and DINOv2 feature vectors are available locally."""
    notify = progress or (lambda _percent, _message: None)
    if index_is_ready():
        return INDEX_DIR
    with _DOWNLOAD_LOCK:
        if index_is_ready():
            return INDEX_DIR
        CACHE_ROOT.mkdir(parents=True, exist_ok=True)
        temporary_archive = ARCHIVE_PATH.with_suffix(".zip.download")
        temporary_extract = CACHE_ROOT / "index-extracted"
        if temporary_extract.exists():
            shutil.rmtree(temporary_extract)
        try:
            notify(3, "Connecting to the hosted research index…")
            with requests.get(ARCHIVE_URL, stream=True, timeout=(30, 600)) as response:
                response.raise_for_status()
                total = int(response.headers.get("content-length", "0") or 0)
                downloaded = 0
                with temporary_archive.open("wb") as output:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        if not chunk:
                            continue
                        output.write(chunk)
                        downloaded += len(chunk)
                        if total:
                            percent = min(78, 3 + int((downloaded / total) * 75))
                            notify(percent, f"Downloading search index · {downloaded / (1024 * 1024):.0f} MB")
            if not zipfile.is_zipfile(temporary_archive):
                raise RuntimeError("The hosted file is not a ZIP archive. Confirm that the Git LFS index was uploaded correctly.")
            temporary_archive.replace(ARCHIVE_PATH)
            notify(82, "Unpacking the visual feature index…")
            temporary_extract.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(ARCHIVE_PATH) as archive:
                bad_member = archive.testzip()
                if bad_member:
                    raise RuntimeError(f"The index archive is corrupted near: {bad_member}")
                _safe_extract(archive, temporary_extract)
            source_index = _find_index(temporary_extract)
            notify(94, "Preparing the searchable museum collection…")
            INDEX_DIR.parent.mkdir(parents=True, exist_ok=True)
            if INDEX_DIR.exists():
                shutil.rmtree(INDEX_DIR)
            shutil.move(str(source_index), str(INDEX_DIR))
            shutil.rmtree(temporary_extract, ignore_errors=True)
            if not index_is_ready():
                raise RuntimeError("The index extraction finished, but required files are missing.")
            notify(100, "The museum index is ready.")
            return INDEX_DIR
        except Exception:
            temporary_archive.unlink(missing_ok=True)
            shutil.rmtree(temporary_extract, ignore_errors=True)
            raise
        finally:
            temporary_archive.unlink(missing_ok=True)


def get_index_paths() -> tuple[Path, Path]:
    return INDEX_DIR / "islamic_museum_metadata.csv", INDEX_DIR / "features"
