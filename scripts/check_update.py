"""Check the public AP CSP FRQ Mastery release. No student input or installation writes."""

import argparse
import hashlib
from http.client import HTTPException
import io
import json
from pathlib import Path
import re
import tempfile
import time
import urllib.error
import urllib.request
import zipfile

SKILL = "ap-csp-frq-mastery"
BASE = "https://raw.githubusercontent.com/Legitao/AP-AI-Skills/main/"
PART = r"(?:0|[1-9][0-9]*)"
ARTIFACTS = {"text": "AP-CSP-FRQ-Mastery.txt", "zip": SKILL + ".zip"}


def numbers(value):
    if not isinstance(value, str) or not re.fullmatch(rf"{PART}\.{PART}\.{PART}", value):
        raise ValueError("Invalid version")
    return tuple(map(int, value.split(".")))


def version_of(source):
    header = source.split("---\n", 2)[1]
    match = re.search(r'^  version: "([^"]+)"$', header, re.M)
    if not match:
        raise ValueError("Missing version")
    value = match.group(1)
    numbers(value)
    return value


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def download(name):
    if name not in ("version.json", *ARTIFACTS.values()):
        raise ValueError("Unknown file")
    limit = 4096 if name == "version.json" else 2_000_000
    request = urllib.request.Request(BASE + name, headers={
        "Cache-Control": "no-cache", "User-Agent": "AP-CSP-FRQ-Mastery"
    })
    opener = urllib.request.build_opener(NoRedirect)
    for attempt in range(3):
        try:
            with opener.open(request, timeout=5) as response:
                data = response.read(limit + 1)
                if response.status != 200 or len(data) > limit:
                    raise ValueError("Unexpected response")
                return data
        except urllib.error.HTTPError as error:
            error.close()
            if (attempt == 2 or error.code not in (502, 503, 504)
                    or error.headers.get("Retry-After", "0") not in ("0", "1")):
                raise
            time.sleep(1)


def check(local, fetch=None):
    """Return status and optionally stage a newer artifact. Never activate a download."""
    result = {"active": local, "status": "unavailable"}
    try:
        manifest = json.loads(download("version.json"))
        if not isinstance(manifest, dict) or manifest.get("skill") != SKILL:
            return result
        if type(manifest.get("schema")) is not int or manifest["schema"] != 1:
            return result
        latest = manifest["version"]
        remote, current = numbers(latest), numbers(local)
        for name in ARTIFACTS.values():
            if not re.fullmatch("[a-f0-9]{64}", manifest["sha256"][name]):
                return result
        result["latest"] = latest
        if remote <= current:
            return dict(result, status="current" if remote == current else "ahead")
        result["status"] = "available"
        if fetch:
            name = ARTIFACTS[fetch]
            data = download(name)
            if hashlib.sha256(data).hexdigest() != manifest["sha256"][name]:
                return result
            if fetch == "text":
                text = data.decode("utf-8")
                if not (text.startswith("# AP CSP FRQ Mastery\n\nSkill version " + latest + "\n")
                        and text.endswith("End of AP CSP FRQ Mastery " + latest + "\n")):
                    return result
            else:
                with zipfile.ZipFile(io.BytesIO(data)) as archive:
                    info = archive.getinfo(SKILL + "/SKILL.md")
                    if info.file_size > 500_000 or version_of(archive.read(info).decode()) != latest:
                        return result
            path = Path(tempfile.mkdtemp(prefix="ap-csp-")) / name
            path.write_bytes(data)
            return dict(result, status="staged", path=str(path))
    except (OSError, ValueError, KeyError, TypeError, IndexError, RecursionError,
            EOFError, HTTPException, zipfile.BadZipFile, RuntimeError):
        pass
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", choices=ARTIFACTS, help="Stage a newer verified file only")
    parser.add_argument("--active", help="Version already loaded for this chat")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "SKILL.md"
    try:
        active = args.active or version_of(source.read_text(encoding="utf-8"))
        numbers(active)
        print(json.dumps(check(active, args.fetch)))
    except (OSError, ValueError, IndexError):
        print(json.dumps({"status": "unavailable"}))
