import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.json"
PACKAGE_DIR = ROOT / "packages"
ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
HASH_PATTERN = re.compile(r"^[a-fA-F0-9]{64}$")


def fail(message: str) -> None:
    raise SystemExit(f"Validation error: {message}")


def main() -> None:
    try:
        index = json.loads(INDEX.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot read index.json: {exc}")

    entries = index.get("packages")
    if not isinstance(entries, list):
        fail("index.json must contain a packages array")

    seen = set()
    for entry in entries:
        if not isinstance(entry, dict):
            fail("every index entry must be an object")
        package_id = entry.get("id")
        name = entry.get("name")
        if not isinstance(package_id, str) or not ID_PATTERN.fullmatch(package_id):
            fail(f"invalid package ID: {package_id!r}")
        if package_id in seen:
            fail(f"duplicate package ID: {package_id}")
        seen.add(package_id)
        if not isinstance(name, str) or not name.strip():
            fail(f"{package_id}: index name is missing")

        path = PACKAGE_DIR / f"{package_id}.json"
        if not path.is_file():
            fail(f"{package_id}: missing {path.relative_to(ROOT)}")
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"{package_id}: invalid JSON: {exc}")

        for field in ("id", "name", "version", "description", "homepage", "architecture", "installer"):
            if field not in manifest:
                fail(f"{package_id}: missing field {field}")
        if manifest["id"] != package_id:
            fail(f"{package_id}: manifest ID does not match index")
        if manifest["architecture"] not in ("x64", "arm64", "any"):
            fail(f"{package_id}: unsupported architecture")

        installer = manifest["installer"]
        if not isinstance(installer, dict):
            fail(f"{package_id}: installer must be an object")
        if installer.get("type") not in ("zip", "exe"):
            fail(f"{package_id}: installer type must be zip or exe")
        parsed = urlparse(installer.get("url", ""))
        if parsed.scheme != "https" or not parsed.netloc:
            fail(f"{package_id}: installer URL must use HTTPS")
        if not isinstance(installer.get("sha256"), str) or not HASH_PATTERN.fullmatch(installer["sha256"]):
            fail(f"{package_id}: invalid SHA-256 checksum")
        if installer["type"] == "exe" and not manifest.get("uninstaller", {}).get("executable"):
            fail(f"{package_id}: EXE packages must define an uninstaller")

    print(f"Validated {len(entries)} package(s).")


if __name__ == "__main__":
    main()
