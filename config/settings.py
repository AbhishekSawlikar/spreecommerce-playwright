"""Environment-backed settings shared by pages and tests."""

import os


BASE_URL = os.getenv(
    "BASE_URL",
    "https://demo.spreecommerce.org/us/en?vyral_affid=9f240261e218&affid=9f240261e218",
).rstrip("/")
DEFAULT_TIMEOUT_MS = int(os.getenv("PLAYWRIGHT_TIMEOUT_MS", "10000"))
