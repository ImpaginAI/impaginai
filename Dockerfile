# The editor in a container. How to run it is in RUNNING.md: the port must be
# published to 127.0.0.1, because the editor has no login.
FROM python:3.15-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PLAYWRIGHT_BROWSERS_PATH=/ms-playwright

WORKDIR /app
COPY requirements.lock.txt requirements-geo.lock.txt ./
# The browser and its system libraries, matched to the locked Playwright.
# libatomic1 first: the Node inside Playwright needs it to run at all, and the
# slim base does not have it.
RUN apt-get update && apt-get install -y --no-install-recommends libatomic1 \
    && pip install -r requirements.lock.txt \
    && playwright install --with-deps chromium \
    && rm -rf /var/lib/apt/lists/*
RUN pip install -r requirements-geo.lock.txt \
    && python -c "import reverse_geocoder as rg; rg.search([(47.4, 8.6)])"

COPY . .

# Everything a person owns lives under /data, never in the image. HOME is
# writable for any uid, so `--user $(id -u):$(id -g)` works.
ENV HOME=/tmp \
    ALBUM_CONFIG_DIR=/data/config \
    ALBUM_LIBRARY=/data/albums
RUN mkdir -p /data/albums /data/config /data/photos && chown -R 1000:1000 /data
USER 1000:1000
VOLUME /data
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/album', timeout=4)"]
# Arguments given to `docker run` are added after these.
ENTRYPOINT ["python", "phase2/server.py", "--host", "0.0.0.0", "--port", "8000", "--browse-root", "/data"]
