"""Preserve WeChat credentials and recent history in an encrypted Actions cache."""

import argparse
import base64
import json
import os
from pathlib import Path

from cryptography.fernet import Fernet


def allowed(relative):
    path = Path(relative)
    return relative in {"wechat_session.json", "seen.json"} or (
        len(path.parts) == 2
        and path.parts[0] == "summaries"
        and path.name.startswith("horizon-")
        and path.suffix == ".md"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["restore", "save"])
    parser.add_argument("--data-dir", default="data")
    parser.add_argument("--cache-file", default=".state/horizon.enc")
    args = parser.parse_args()
    cipher = Fernet(os.environ["HORIZON_STATE_KEY"].encode())
    root = Path(args.data_dir).resolve()
    root.mkdir(parents=True, exist_ok=True)
    cache = Path(args.cache_file)
    session_path = root / "wechat_session.json"

    if args.operation == "restore":
        if cache.exists():
            entries = json.loads(cipher.decrypt(cache.read_bytes()))
            for relative, encoded in entries.items():
                target = (root / relative).resolve()
                if not allowed(relative) or not target.is_relative_to(root):
                    raise ValueError("Unexpected path in saved state")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(base64.b64decode(encoded, validate=True))
                target.chmod(0o600)
        seed = os.environ.get("WECHAT_SESSION_JSON", "")
        if seed:
            initial = json.loads(seed)
            current = json.loads(session_path.read_text()) if session_path.exists() else {}
            if not current or initial.get("logged_in_at", "") > current.get("logged_in_at", ""):
                session_path.write_text(json.dumps(initial), encoding="utf-8")
                session_path.chmod(0o600)
        if not session_path.exists():
            raise RuntimeError("WeChat binding is missing")
        current = json.loads(session_path.read_text(encoding="utf-8"))
        if not all(current.get(key) for key in ("bot_token", "user_id", "context_token")):
            raise RuntimeError("Send the WeChat bot a message to complete binding")
        print("WeChat session and recent history restored.")
    else:
        if not session_path.exists():
            raise RuntimeError("No WeChat session to preserve")
        files = [session_path, root / "seen.json"]
        files.extend(sorted((root / "summaries").glob("horizon-*.md"))[-30:])
        entries = {
            path.relative_to(root).as_posix(): base64.b64encode(path.read_bytes()).decode()
            for path in files if path.is_file()
        }
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(cipher.encrypt(json.dumps(entries).encode()))
        print("WeChat session and recent history encrypted for the next run.")


if __name__ == "__main__":
    main()
