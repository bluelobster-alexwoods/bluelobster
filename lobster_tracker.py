#!/usr/bin/env python3
"""Flag anomalous entries in a daily catch log."""
import argparse
import csv
import os

from rarity import rarity_score


def load_settings():
    """Read runtime settings from the environment."""
    return {
        "db_host": os.environ.get("DB_HOST", "127.0.0.1"),
        "db_name": os.environ.get("DB_NAME", "catchlog"),
        "db_user": os.environ.get("DB_USER", ""),
        "db_pass": os.environ.get("DB_PASS", ""),
    }


def scan(path):
    with open(path, newline="") as fh:
        for row in csv.DictReader(fh):
            score = rarity_score(row)
            if score >= 0.9:
                print(f"ANOMALY  {row.get('species','?'):20} score={score:.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True, help="path to daily catch CSV")
    args = ap.parse_args()
    settings = load_settings()
    if not settings["db_user"]:
        print("warning: DB_USER not set; running in offline mode")
    scan(args.log)


if __name__ == "__main__":
    main()
