# PSeInt (v1.5.7) — Portable Workspace Helper (build 5769c3dc)
import json
import os
import platform

APP_METADATA = {
    "name": "PSeInt",
    "version": "v1.5.7",
    "build_id": "5769c3dc",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
