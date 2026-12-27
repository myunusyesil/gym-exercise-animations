"""Usage: GYMCHECK_API_KEY=your_key python examples/score.py"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

key = os.environ.get("GYMCHECK_API_KEY")
if not key:
    sys.exit("Set GYMCHECK_API_KEY first. Get a key at https://gymcheckapp.com/en/developers")

request = urllib.request.Request(
    "https://gymcheckapp.com/api/v1/score",
    data=Path(__file__).with_name("program.json").read_bytes(),
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": "gymcheck-example",
    },
)

try:
    with urllib.request.urlopen(request) as response:
        data = json.load(response)
except urllib.error.HTTPError as e:
    error = json.load(e).get("error", {})
    sys.exit(f"{e.code} {error.get('code')}: {error.get('message')}")

print(f"Score: {data['overall']}/100")
print(data["sub_scores"])
for r in data["recommendations"]:
    print("-", r["message"])
