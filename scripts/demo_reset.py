"""Demo prep: reset the downstream mock-shop state so every demo run starts clean.
Usage: python scripts/demo_reset.py   (dev stack must be running)"""
import pathlib
import sys

import httpx

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from packages.core import config  # noqa: E402

r = httpx.post(config.MOCK_SHOP_URL + "/admin/reset", timeout=15)
r.raise_for_status()
httpx.post(config.MOCK_SHOP_URL + "/admin/fault", json={"mode": "none"}, timeout=15).raise_for_status()
print("mock-shop reset: orders/refunds/invoices back to seed state")
