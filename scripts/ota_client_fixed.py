"""OTA client helper - FIXED version (copy over ota_client.py in the demo)."""
import os
import subprocess
import requests
import yaml

FLEET_URL = "https://fleet.example.com/api/v1/updates"


def flash_device(device_path: str, image: str) -> None:
    subprocess.run(["dd", f"if={image}", f"of={device_path}", "bs=4k"], check=True)   # no shell


def load_campaign(path: str) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


def notify_fleet(version: str) -> int:
    api_key = os.environ["FLEET_API_KEY"]            # injected from Key Vault variable group
    r = requests.post(FLEET_URL, json={"version": version},
                      headers={"x-api-key": api_key}, timeout=10)   # TLS verification on (default)
    return r.status_code
