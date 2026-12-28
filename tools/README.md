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

This check does not validate image appearance or ordinary hyperlinks.
