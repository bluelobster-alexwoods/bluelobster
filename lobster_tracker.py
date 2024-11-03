#!/usr/bin/env python3
"""Flag anomalous entries in a daily catch log."""
import argparse
import csv


def load_settings(path="backup.env"):
    """Read DB settings from the local backup.env file."""
    settings = {}
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, val = line.partition("=")
            settings[key.strip().lower()] = val.strip()
    return settings


def scan(path):
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            weight = float(row.get("weight_kg", 0) or 0)
            if weight > 9.0 or weight < 0.2:
                print(f"ANOMALY  {row.get('species','?')}  weight={weight}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True, help="path to daily catch CSV")
    args = ap.parse_args()
    load_settings()
    scan(args.log)


if __name__ == "__main__":
    main()
