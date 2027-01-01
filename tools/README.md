# Profile maintenance tools

Run these commands from the repository root with Python 3. No third-party packages are required.

## Offline unit tests

```sh
python -m unittest discover -s tools -p 'test_*.py' -v
```

These tests cover Markdown and HTML image URL extraction, deduplication, sorting and filtering non-HTTPS URLs. They also mock HTTP responses to verify that valid image responses succeed, non-image responses fail, and network errors return a failure exit code. They do not contact external services.

To run just the response-handling tests:

```sh
python -m unittest discover -s tools -p 'test_check_readme.py' -k MainTests -v
```

Use Python 3.7 or newer for the `-k` filter.

## Live image validation

```sh
python tools/check_readme.py
```

The checker requests HTTPS image URLs from the root README and verifies that responses advertise an image content type. It exits with status 1 if any check fails, or 0 otherwise. Network access is required. Temporary outages, rate limits or blocked requests may cause failures even when GitHub can render an image.

## Troubleshooting

- Run the offline tests first to distinguish parser regressions from network failures.
- HTML image sources support single-quoted, double-quoted and unquoted attributes, including uppercase tags. HTML character references such as `&amp;` are decoded; `data-src` attributes are not treated as image sources.
- If a live check fails, inspect the printed URL and error. A successful HTTP response containing HTML rather than an image is still a failure.
- The Markdown extractor handles simple inline HTTPS image links, not every Markdown syntax variant. A README with no recognized image URLs exits successfully without network requests.

This check does not validate image appearance or ordinary hyperlinks.
