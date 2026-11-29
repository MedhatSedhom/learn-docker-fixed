# Jupyter environment for topic modelling (LDA with gensim + pyLDAvis)
FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive \
    TZ=Europe/Berlin \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends tzdata unzip default-jre-headless \
 && rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --uid 1000 app
WORKDIR /src
COPY requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt && python -m nltk.downloader -d /usr/share/nltk_data stopwords wordnet
COPY --chown=app:app src/ /src/

USER app
EXPOSE 9999
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:9999/api')" || exit 1
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=9999", "--no-browser"]
