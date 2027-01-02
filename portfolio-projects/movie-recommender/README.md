# Movie Recommendation Engine

AI-assisted educational prototype.

## Setup
`python -m pip install -r requirements.txt`

Run `python app.py`. Uses a small fictional catalog to demonstrate content-based cosine similarity; replace it with a real catalog for evaluation.

## Expected output
Running the bundled example prints `['Mars', 'Garden']`. The selected title (`Orbit`) is excluded, and the remaining titles are ranked by genre similarity.

## Limitations
- Titles must match the catalog exactly; an unknown title raises `ValueError`.
- The `k` parameter limits the number of recommendations; use a non-negative integer.
- The example ranks even zero-similarity items when fewer than `k` similar items exist.
- This prototype does not use viewing history or measure recommendation quality on real users.
