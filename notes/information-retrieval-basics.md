# Information retrieval basics

- An inverted index maps each term to the documents containing it, so search does not scan every document.
- TF-IDF scores a term higher when it appears often in one document but rarely across the collection.
- BM25 improves on TF-IDF with term frequency saturation and document length normalisation.
- Recommenders use similar ideas: match a user profile against item features, then rank.
- Evaluation matters: precision asks how many returned results were relevant, recall asks how many relevant ones were found.
