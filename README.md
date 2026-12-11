# orders-api

Small WSGI service served by uWSGI, with the psycopg2 Postgres driver and zstandard
for compressing order archives.

- `app/app.py` - the service (`/health`, `/info`)
- `tests/` - unit tests (`pytest -q`)
- `.github/workflows/build.yml` - CI: test, then build and push the image to GHCR

Security policy: zstandard is always built from source (see `requirements.txt`),
never installed from a prebuilt wheel.
