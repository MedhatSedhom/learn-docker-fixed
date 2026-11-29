#!/usr/bin/env bash
# Build and run the notebook, mounting ./src from wherever the repo is cloned.
set -euo pipefail
cd "$(dirname "$0")"
docker build -t learn-docker-fixed .
docker run --rm -it -p 9999:9999 -v "$PWD/src:/src" learn-docker-fixed
