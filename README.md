# learn-docker-fixed

![CI](https://github.com/MedhatSedhom/learn-docker-fixed/actions/workflows/ci.yml/badge.svg)

A reproducible Docker + Jupyter environment for topic modelling (LDA, vagueness analysis). It's an upgraded version of my 2021 [learn-docker](https://github.com/MedhatSedhom/learn-docker) repo.

## What changed

| Original (2021) | Fixed |
|---|---|
| `ubuntu:focal`, many `RUN` layers, `apt upgrade` | `python:3.12-slim`, one cached dependency layer |
| `pyLDAvis==2.1.2` installed twice, unpinned versions | one `requirements.txt` with modern minimum versions |
| `export TZ=...` in a `RUN` (no effect) | `ENV TZ=Europe/Berlin` |
| Jupyter runs as root (`--allow-root`) | runs as an unprivileged `app` user |
| `run.sh` mounts `/home/medhat/PycharmProjects/...` | mounts `./src` from wherever you clone it |
| OpenJDK 8 | default headless JRE (for MALLET) |
| no tests or CI | `src/topics.py` helpers with pytest, CI builds the image |

## Run

```sh
./run.sh                # or: docker compose up --build
```

Open http://localhost:9999 and use the token printed in the terminal.

## Tests

```sh
pip install -r requirements-dev.txt
pytest -q
```

## License

MIT, see [LICENSE](LICENSE).
