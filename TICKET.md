# OPS-88: orders-api must publish one image for x86 and ARM servers

**Service:** orders-api
**Priority:** High

## What's happening
Our servers are moving to a mix of x86 and ARM (Graviton) machines. Our GitHub Actions
pipeline (`build.yml`) only publishes an x86 image, so ARM servers can't run it.

We tried building both architectures in `build-multiarch-attempt.yml`. It works, but the
pipeline went from about 4 minutes to over 15, which blocks every merge.

## Requirements for the fix
- Total pipeline time **under 8 minutes**.
- **One tag** (`orders-api:latest`) that contains both linux/amd64 and linux/arm64.
- The tests must pass **before** anything is pushed.
- Each architecture's image must start and return 200 on `/health`.
