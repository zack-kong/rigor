"""Verify the local Codex skill registry. No model call or project writes."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from threading import Timer


def request(proc, method, params, request_id=None):
    message = {"method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()
    if request_id is None:
        return
    for line in proc.stdout:
        reply = json.loads(line)
        if reply.get("id") == request_id and "method" not in reply:
            if "error" in reply:
                raise RuntimeError(reply["error"])
            return reply["result"]
    raise RuntimeError(f"Codex exited or timed out during {method}")


def check(entry, source):
    for name, path in source.items():
        # Linked skills can be exposed as rigor:name even in the user scope.
        matches = [skill for skill in entry["skills"]
                   if skill["name"] in (name, f"rigor:{name}") and skill["enabled"]]
        if len(matches) != 1 or Path(matches[0]["path"]).resolve() != path:
            raise RuntimeError(f"{entry['cwd']}: expected one enabled link to {path}, found "
                               f"{[s['path'] for s in matches]}")
        print(entry["cwd"], matches[0]["name"], matches[0]["scope"])


def main():
    cli = shutil.which("codex")
    if not cli:
        raise SystemExit("Install the Codex CLI before checking discovery.")
    root = Path(__file__).resolve().parents[1] / "plugins" / "rigor" / "skills"
    source = {p.parent.name: p.resolve() for p in root.glob("*/SKILL.md")}
    if not source:
        raise SystemExit(f"No skills in {root}")
    roots = {Path(x).resolve() for x in sys.argv[1:] or ["."]}
    with subprocess.Popen([cli, "app-server", "--listen", "stdio://"], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, encoding="utf-8") as proc:
        timer = Timer(35, proc.kill)
        timer.start()
        try:
            client = {"name": "rigor_check", "title": "Rigor check", "version": "0.1"}
            request(proc, "initialize", {"clientInfo": client}, 1)
            request(proc, "initialized", {})
            params = {"cwds": sorted(map(str, roots)), "forceReload": True}
            entries = request(proc, "skills/list", params, 2)["data"]
            if {Path(item["cwd"]).resolve() for item in entries} != roots:
                raise RuntimeError("Missing project scope in skills/list")
            for entry in entries:
                check(entry, source)
        finally:
            timer.cancel()
            if proc.poll() is None:
                proc.terminate()


if __name__ == "__main__":
    main()
