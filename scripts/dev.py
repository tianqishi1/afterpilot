"""One-command local dev stack: mock-shop(8001) + api/web(8000) + worker. Logs/pids in var/."""
import json
import os
import pathlib
import subprocess
import sys
import time

import httpx

ROOT = pathlib.Path(__file__).resolve().parents[1]
VAR = ROOT / "var"
VAR.mkdir(exist_ok=True)
env = {**os.environ, "PYTHONPATH": str(ROOT)}
env.setdefault("DATABASE_URL", "sqlite:///" + (VAR / "dev.db").as_posix())
env.setdefault("MODEL_PROVIDER", "mock")
API_PORT = os.environ.get("API_PORT", "8000")
SHOP_PORT = os.environ.get("SHOP_PORT", "8001")
# Pre-flight: refuse to start if the API port already answers (e.g. another repo's
# dev server sharing the default port). A 404 still means "someone is home".
try:
    _r = httpx.get(f"http://127.0.0.1:{API_PORT}/health", timeout=1)
    sys.exit(f"port {API_PORT} already in use (HTTP {_r.status_code}); "
             f"stop the other app or set API_PORT/SHOP_PORT")
except httpx.HTTPError:
    pass
SERVICES = [
    ("shop", ["-m", "uvicorn", "services.mock_shop.main:app", "--host", "127.0.0.1", "--port", SHOP_PORT]),
    ("api", ["-m", "uvicorn", "apps.api.main:app", "--host", "127.0.0.1", "--port", API_PORT]),
    ("worker", ["-m", "apps.worker.main", "--workers", "2"]),
]
pids = {}
for name, args in SERVICES:
    out = open(VAR / f"{name}.log", "ab")
    err = open(VAR / f"{name}.err.log", "ab")
    p = subprocess.Popen([sys.executable, *args], cwd=ROOT, env=env, stdout=out, stderr=err)
    pids[name] = p.pid
    print(f"started {name} pid={p.pid}")
(VAR / "pids.json").write_text(json.dumps(pids), encoding="utf-8")
ready = False
for _ in range(60):
    try:
        r = httpx.get(f"http://127.0.0.1:{API_PORT}/health", timeout=1)
        # identity check: AfterPilot /health carries "provider"; a foreign app
        # answering 200/404 on this port must not count as readiness.
        if r.status_code == 200 and "provider" in r.json():
            ready = True
            break
    except Exception:  # noqa: BLE001
        pass
    time.sleep(0.5)
if not ready:
    sys.exit(f"api not ready on {API_PORT}; see var/api.err.log")
print(f"console:  http://127.0.0.1:{API_PORT}/")
print(f"metrics:  http://127.0.0.1:{API_PORT}/metrics")
print(f"shop:     http://127.0.0.1:{SHOP_PORT}/health")
print("stop:     python scripts/stop.py")