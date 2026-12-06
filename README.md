# Islamic Art Visual Similarity Search

An AI-assisted visual-similarity research application for Islamic artworks from six museum collection sources. The original research notebook is preserved in notebooks/MAC_DINOv2_Islamic_Only_6_Museums_Kaggle.ipynb.

## Application foundation

- Streamlit interface for uploading a query artwork image.
- Pretrained DINOv2 ViT-B/14 feature extraction.
- Global and 4×4 pooled-local visual representations.
- Notebook ranking formula: 60% global cosine similarity + 40% symmetric local similarity.
- Ranked results table, museum filter, museum-record links, and CSV export.

The interface searches a prebuilt feature index. It does not re-download museum images or rebuild all feature vectors each time a visitor opens the app.

## Museum sources in the research notebook

1. The Metropolitan Museum of Art
2. Art Institute of Chicago
3. Cleveland Museum of Art
4. Smithsonian Open Access
5. Harvard Art Museums
6. Rijksmuseum

## Required search index

Prepare the index using the Kaggle research notebook, then package it with:

```bash
python scripts/package_index.py --source /kaggle/working/MAC_DINOv2_Islamic_Only --output ./data/index
```

The output must have this layout:

```text
data/index/
├── islamic_museum_metadata.csv
└── features/
    ├── <uid>.npz
    └── ...
```

Each feature file contains global_vector and local_vectors, matching the arrays generated in the notebook. The metadata CSV must include uid, museum, title, category, image_url, and object_url. The exporter clears Kaggle-only image_path values because the app does not need the original cached images for DINOv2 global/local search.

Large generated feature files and museum image caches are not committed to this repository. A public deployment will need the prepared index in storage accessible to the app before searches can run for visitors. The Streamlit interface currently implements the DINOv2 visual-search stage; the notebook's separate OpenCLIP-assisted ornament analysis is retained in the research notebook and is not yet part of the web interface.

## Run locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

On first search, the app downloads the pretrained DINOv2 model through PyTorch Hub. CPU execution is supported but may be slower than GPU execution.

## Interpretation and coverage

Similarity scores are ranking scores, not probabilities. They do not establish shared authorship, workshop, template, or historical origin. OpenCLIP ornament labels in the notebook are zero-shot suggestions requiring expert review. Search coverage is limited to records returned by the configured museum APIs and images available under their access and rights conditions.

## Credentials

Real Smithsonian and Harvard API keys must never be committed to this public repository. Use private environment variables or the execution platform's secrets manager when running the collection notebook. The deployed DINOv2 search interface reads the prepared index and does not require those museum API keys.
