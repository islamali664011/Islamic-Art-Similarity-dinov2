# MIRATH — Islamic Art Visual Intelligence

MIRATH is a visual-discovery platform for Islamic art. It helps researchers explore visual relationships between objects represented in six museum collections.

The repository keeps the original Kaggle research notebook and Streamlit application, and adds a separate production-oriented web application with a custom responsive interface and a FastAPI backend.

## What the web application does

- Accepts a reference artwork image (JPG, PNG or WebP).
- Uses the existing DINOv2 ViT-B/14 visual engine.
- Compares global image representation (60%) with symmetric local-region similarity (40%).
- Ranks usable indexed Islamic-art records from six museum sources.
- Filters results by museum and exports the displayed matches to CSV.
- Links each result to its original museum record when a record URL is available.
- Supports English and Arabic interface layouts.

The similarity scores are ranking values, not probabilities. They do not establish shared authorship, workshop, template, provenance or historical influence.

## Museum sources

1. The Metropolitan Museum of Art
2. Art Institute of Chicago
3. Cleveland Museum of Art
4. Smithsonian Open Access
5. Harvard Art Museums
6. Rijksmuseum

Coverage depends on records, classifications and images made available by each institution and by the collection APIs used in the research notebook.

## Architecture

```text
webapp/
  main.py                 FastAPI routes and DINOv2 search orchestration
  index_service.py        Index download, validation and extraction
  static/
    index.html            Responsive bilingual interface
    styles.css            Visual design system and responsive layouts
    app.js                Upload, filters, search and result interactions
src/
  dinov2_engine.py        Existing DINOv2 feature extraction
  similarity_search.py   Existing 60/40 similarity ranking
  index_loader.py         Original Streamlit index loader
app.py                     Original Streamlit application
notebooks/                 Original Kaggle research notebook
```

The frontend is served by FastAPI from the same application, so the browser communicates with the Python backend through same-origin API endpoints. The DINOv2 model is loaded lazily on the first search and then kept in memory.

## The prepared search index

The web application searches a precomputed index. It does not collect museum records or re-create all image embeddings every time someone visits.

The expected index layout is:

```text
data/index/
  islamic_museum_metadata.csv
  features/
    <uid>.npz
    ...
```

Each feature file contains `global_vector` and `local_vectors`. The original research notebook generates these vectors, and `scripts/package_index.py` packages them into the required layout.

The repository's `data/islamic_art_index.zip` is tracked through Git LFS. The web index service downloads the actual archive from the Git LFS media URL on the first request to prepare the index. The archive is approximately 114 MiB. For deployment, use persistent storage for both the prepared index and the PyTorch model cache so they do not need to be downloaded again after each restart.

You can override the index archive URL with `ISLAMIC_ART_INDEX_URL`, and set the final index directory with `ISLAMIC_ART_INDEX_DIR`.

## Run the web application locally

Python 3.12 is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r web_requirements.txt
uvicorn webapp.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. In the search workspace, choose **Prepare the search collection** once if the index is not already installed. The first search also downloads the pretrained DINOv2 model through PyTorch Hub.

Useful environment variables:

| Variable | Purpose | Default |
|---|---|---|
| `ISLAMIC_ART_INDEX_DIR` | Prepared metadata and feature index directory | `~/.cache/mirath/index` |
| `ISLAMIC_ART_INDEX_URL` | ZIP archive URL | Git LFS media URL for this repository |
| `MIRATH_CACHE_DIR` | Download and extraction cache | `~/.cache/mirath` |
| `TORCH_HOME` | PyTorch Hub model cache | PyTorch default |
| `MIRATH_MAX_UPLOAD_MB` | Maximum uploaded image size | `12` |

The backend health endpoint is `/api/health`. Interactive API documentation is available at `/docs`.

## Docker

```bash
docker build -t mirath .
docker run --rm -p 8000:8000 -e PORT=8000 -v mirath-data:/var/data mirath
```

The included `render.yaml` is a starting point for a Render Docker deployment. It configures a persistent disk for the prepared index and PyTorch model cache. Review the deployment provider's current plan, disk and memory limits before creating the service: DINOv2 inference is computationally heavier than serving a static website.

## Original Streamlit application

The original application remains available and unchanged:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Research and interpretation

DINOv2 represents images using a pretrained vision transformer. The ranking combines global cosine similarity and symmetric local-region similarity. This can help surface candidate visual parallels, but interpretation must account for object function, material, date, provenance, workshop context, image quality and the limitations of museum catalogues.

The research notebook also contains a separate OpenCLIP-assisted ornament-analysis stage. That stage remains in the notebook and is not represented as an active feature of the web search interface.

## Credentials and data handling

Museum API keys used by the collection notebook must remain in private environment variables or a secrets manager. Never commit live keys to this public repository.

Uploaded query images are processed in memory for the current search and are not added to the precomputed museum index.
