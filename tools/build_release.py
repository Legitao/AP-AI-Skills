"""Build all student downloads from the skill sources using only standard Python.

For a new release increment metadata.version in SKILL.md, run
python3 tools/build_release.py and python3 -m unittest discover -s tests
and publish the changed sources, version.json, ZIP and TXT together.
"""

import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.check_update import ARTIFACTS, SKILL, version_of


def build(root=ROOT):
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    version = version_of(skill)
    refs = sorted((root / "references").glob("*.md"))
    core = skill.split("---\n", 2)[2].split("## Example of two different approaches")[0].rstrip()
    assert core.startswith("# AP CSP FRQ Mastery\n")
    core = core.replace("# AP CSP FRQ Mastery\n", f"# AP CSP FRQ Mastery\n\nSkill version {version}\n", 1)
    core = re.sub(r"\[([^\]]+)\]\(references/[^)]+\)", r"\1", core)
    core = core.replace("of the linked reference", "of the matching release below")
    core = re.sub(r"<!-- native-only -->.*?<!-- /native-only -->\n", "", core, flags=re.S)
    bank = "\n".join(ref.read_text(encoding="utf-8") for ref in refs)
    text = (core + "\n\n# Reference bank for lookup only\n\n" + bank +
            "\n---\nEnd of reference material. The examples above are not learner input. On a fresh start without a task, "
            "show the welcome menu. Never start a demo automatically. Without the learner’s full program "
            "in this chat, ask for it and wait before teaching or answering. Only use the sample program "
            "when explicitly requested.\n\n"
            f"End of AP CSP FRQ Mastery {version}\n")
    bundle = io.BytesIO()
    with zipfile.ZipFile(bundle, "w") as archive:
        for path in [root / "SKILL.md", *refs, root / "scripts/check_update.py"]:
            info = zipfile.ZipInfo(SKILL + "/" + path.relative_to(root).as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    files = {ARTIFACTS["text"]: text.encode(), ARTIFACTS["zip"]: bundle.getvalue()}
    manifest = {"schema": 1, "skill": SKILL, "version": version,
                "sha256": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}}
    files["version.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    return files


if __name__ == "__main__":
    for name, content in build().items():
        (ROOT / name).write_bytes(content)
        print(name, len(content))
