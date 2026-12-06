# Islamic Art Visual Similarity Search

An AI-assisted visual similarity research project for Islamic artworks. The current research notebook searches six museum collection sources and compares indexed images with DINOv2, with an auxiliary OpenCLIP stage for exploratory ornament-region labeling.

## Museum sources

- The Metropolitan Museum of Art
- Art Institute of Chicago
- Cleveland Museum of Art
- Smithsonian Open Access
- Harvard Art Museums
- Rijksmuseum

## Research pipeline

1. Collect Islamic-art object metadata and available image records from the six sources.
2. Cache accessible images and extract pretrained DINOv2 ViT-B/14 features.
3. Represent each image using a global feature and a set of pooled local patch features.
4. Rank query-image matches using the combined global/local similarity score.
5. Optionally analyze overlapping image regions: OpenCLIP suggests broad motif labels, while DINOv2 compares regions assigned to matching labels.

The similarity values are ranking scores, not probabilities or proof of common authorship, workshop, template, or historical origin. OpenCLIP motif labels are exploratory suggestions and require expert review.

## Research notebook

The original Kaggle notebook is preserved at:

`notebooks/MAC_DINOv2_Islamic_Only_6_Museums_Kaggle.ipynb`

It is the research baseline. The Streamlit interface and deployment configuration are the next development stage; the notebook is not itself the deployed web application.

## API credentials

The notebook uses Smithsonian and Harvard API credentials. Keep real keys private. Do not commit real keys, `.env` files, or `.streamlit/secrets.toml` to this public repository. The notebook currently contains placeholders only; supply credentials privately in your execution environment.

## Data and model files

Museum images, generated feature arrays, checkpoints, and other large runtime data are not committed to this repository. Keep them in an appropriate storage location and configure the application to read the prepared index.

## Scope and coverage

The system can compare records returned by the configured museum APIs and available under their access and image-rights conditions. This should not be interpreted as a complete inventory of every object physically held by each museum.
