#!/usr/bin/env python3
"""Run the built image the way RUNNING.md says and check that it works.

    docker build -t impaginai .
    python tools/docker_smoke.py impaginai

No model is called and no real key is used.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "sk-docker-smoke-not-a-key"  # pragma: allowlist secret


def docker(*args: str) -> str:
    r = subprocess.run(["docker", *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"docker {' '.join(args)} failed:\n{r.stdout}{r.stderr}")
    return r.stdout.strip()


def call(base: str, path: str, method: str = "GET", data: bytes | None = None, headers=None):
    """(status, parsed JSON or None)."""
    req = urllib.request.Request(base + path, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as exc:
        return exc.code, None


def main(image: str) -> int:
    data = Path(tempfile.mkdtemp(prefix="impaginai-docker-"))
    for d in ("albums", "config", "photos"):
        (data / d).mkdir()
    name = f"impaginai-smoke-{os.getpid()}"
    docker("run", "-d", "--name", name, "--user", f"{os.getuid()}:{os.getgid()}",
           "-p", "127.0.0.1::8000", "-v", f"{data}:/data", image, "--published-on-loopback")
    try:
        base = "http://" + docker("port", name, "8000/tcp").splitlines()[0]
        end = time.monotonic() + 90
        while True:
            try:
                call(base, "/api/album")
                break
            except OSError:
                if time.monotonic() > end:
                    raise SystemExit("the editor never answered:\n" + docker("logs", name))
                time.sleep(1)
        print("editor answers: ok")

        assert call(base, "/api/album", headers={"Host": "evil.example"})[0] == 403
        print("a foreign Host is refused: ok")

        js = {"Content-Type": "application/json"}
        code, _ = call(base, "/api/albums", "POST",
                           json.dumps({"name": "Smoke"}).encode(), js)
        assert code == 200, f"new album: {code}"
        code, _ = call(base, "/api/keys", "PUT",
                       json.dumps({"slot": "openai", "key": KEY}).encode(), js)
        assert code == 200, f"saving a key: {code}"
        assert KEY in (data / "config" / "keys.json").read_text(encoding="utf-8")
        print("a key is saved in the data folder: ok")

        photo = sorted((ROOT / "phase1" / "demo_photos").glob("*.jpg"))[0]
        code, _ = call(base, "/api/upload?name=smoke.jpg", "PUT", photo.read_bytes())
        assert code == 200, f"upload: {code}"
        assert (data / "albums" / "Smoke" / "photos" / "smoke.jpg").is_file()
        print("an album is made and takes a photograph: ok")

        # The print chain: the browser, its libraries and the fonts are there.
        docker("exec", name, "sh", "-c",
               "cp -r /app/phase0 /tmp/p0 && cd /tmp/p0 && "
               "python tools/make_placeholder_photos.py && "
               "python render.py proof --layout examples/layout_test24.json "
               "--photos ./photos --allow-fold --out /data/albums/render")
        pdf = data / "albums" / "render" / "inner-proof.pdf"
        assert pdf.read_bytes().startswith(b"%PDF"), "no PDF"
        print("a PDF is rendered: ok")

        # The same two fonts as on any other machine, not the container's own.
        fonts = docker("exec", name, "python", "-c",
                       "from pypdf import PdfReader\n"
                       "r = PdfReader('/data/albums/render/inner-proof.pdf')\n"
                       "for p in r.pages:\n"
                       "    for f in p['/Resources'].get('/Font', {}).values():\n"
                       "        print(f.get_object()['/BaseFont'].split('+')[-1])").split()
        assert fonts and all(f.startswith(("SourceSerif4", "Carlito")) for f in fonts), set(fonts)
        print("the book is set in its own fonts: ok")

        assert docker("image", "inspect", "-f", "{{.Config.User}}", image) == "1000:1000"
        # Nothing of a developer's went into the image.
        docker("exec", name, "sh", "-c", "test ! -e /app/phase1/tests && test ! -e /app/.git")
        print("not root, nothing extra in the image: ok")
    finally:
        print(docker("logs", name)[-2000:])
        docker("rm", "-f", name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else "impaginai"))
