# Search index files

The Streamlit app reads a prepared index from this directory, or from the folder configured by the environment variable ISLAMIC_ART_INDEX_DIR.

Required layout:

```text
data/index/
├── islamic_museum_metadata.csv
└── features/
    ├── <uid-1>.npz
    ├── <uid-2>.npz
    └── ...
```

Each feature file must contain global_vector and local_vectors. Its filename is the row's uid followed by .npz. Generated feature files are intentionally excluded from Git because the index may be large. The research notebook remains the reproducible source for building the index.
