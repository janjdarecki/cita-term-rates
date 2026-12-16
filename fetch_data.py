"""Download the public inputs of the notebook into data/raw/ and record what was downloaded.

Public sources, no key needed:
- Danmarks Nationalbank tables on Statistics Denmark's StatBank API (table DNRENTD):
  certificate-of-deposit rate, current-account rate, lending rate, DESTR, preDESTR.

Not downloaded here: the CITA, CIBOR and tom/next fixings. They come from the Danish Financial
Benchmark Facility (DFBF) on request and are not public. Put the three files DFBF sends into
data/dfbf/ (see README.md).

One request at a time, with a pause between requests. Re-running overwrites the files and the manifest.
Usage: python fetch_data.py
"""
import hashlib
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAW = Path(__file__).resolve().parent / "data" / "raw"
UA = {"User-Agent": "research-script"}
STATBANK_URL = "https://api.statbank.dk/v1/data"

# one daily series per file: {file: (table, variables)}
STATBANK = {
    "cd_rate": ("DNRENTD", {"INSTRUMENT": ["OIBNAA"], "LAND": ["DK"], "OPGOER": ["E"], "Tid": ["*"]}),       # certificates of deposit
    "current_account": ("DNRENTD", {"INSTRUMENT": ["OFONAA"], "LAND": ["DK"], "OPGOER": ["E"], "Tid": ["*"]}),  # current-account rate
    "lending_rate": ("DNRENTD", {"INSTRUMENT": ["OIRNAA"], "LAND": ["DK"], "OPGOER": ["E"], "Tid": ["*"]}),  # lending rate
    "destr": ("DNRENTD", {"INSTRUMENT": ["DESNAA"], "LAND": ["DK"], "OPGOER": ["E"], "Tid": ["*"]}),         # DESTR, published rate
    "predestr": ("DNRENTD", {"INSTRUMENT": ["PDRNAA"], "LAND": ["DK"], "OPGOER": ["E"], "Tid": ["*"]}),      # preDESTR (Apr 2022 - Mar 2023)
}


def get(url, timeout=180, data=None, tries=3):
    req = urllib.request.Request(url, data=data, headers={**UA, **({"Content-Type": "application/json"} if data else {})})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                out = r.read()
            time.sleep(1.0)
            return out
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(5.0)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = {"downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "files": {}}
    for name, (table, variables) in STATBANK.items():
        body = json.dumps({"table": table, "format": "BULK", "lang": "en",
                           "variables": [{"code": k, "values": v} for k, v in variables.items()]}).encode()
        b = get(STATBANK_URL, data=body)
        fname = f"{name}.csv"
        (RAW / fname).write_bytes(b)
        manifest["files"][fname] = {"url": STATBANK_URL, "post": body.decode(), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
        print(f"{fname:22s} {len(b):>10,} bytes")
    (RAW / "MANIFEST.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
