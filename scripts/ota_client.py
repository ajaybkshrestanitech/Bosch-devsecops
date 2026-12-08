"""OTA client helper - CONTAINS PLANTED SECURITY DEFECTS FOR THE DEVSECOPS DEMO.
Defects: D1 hard-coded credential, D2 shell injection, D3 unsafe YAML load, D4 TLS verification disabled.
"""
import subprocess
import requests
import yaml

FLEET_API_KEY = "AKIAIOSFODNN7EXAMPLE"          # D1 - hard-coded credential (AWS example key format)
FLEET_URL = "https://fleet.example.com/api/v1/updates"


def flash_device(device_path: str, image: str) -> None:
    # D2 - user input passed to a shell
    subprocess.call(f"dd if={image} of={device_path} bs=4k", shell=True)


def load_campaign(path: str) -> dict:
    with open(path) as f:
        return yaml.load(f, Loader=yaml.Loader)       # D3 - unsafe loader


def notify_fleet(version: str) -> int:
    r = requests.post(FLEET_URL, json={"version": version},
                      headers={"x-api-key": FLEET_API_KEY}, verify=False, timeout=10)   # D4 - TLS off
    return r.status_code
