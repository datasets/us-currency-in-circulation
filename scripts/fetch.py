"""Download the Federal Reserve Board's currency-in-circulation tables into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.federalreserve.gov/paymentsystems/files/"
UA = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}


def main():
    for name, marker in (("coin_currcircvalue.txt", b"Value of currency"), ("coin_currcircvolume.txt", b"Volume of currency")):
        with urllib.request.urlopen(urllib.request.Request(BASE + name, headers=UA), timeout=60) as r:
            body = r.read()
        if not body.startswith(marker):
            raise SystemExit(f"{name}: not the currency table")
        (ROOT / "archive" / name).write_bytes(body)


if __name__ == "__main__":
    main()
