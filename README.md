# bluelobster

Small logging helper I threw together for tracking unusual catches on the
New Bedford scallop boats I crew on. Named after the one blue lobster we hauled
up back in 2019 — somewhere around a 1-in-2-million catch, and nobody believed
us until the photo went around the dock.

It reads a boat's daily catch CSV and flags anything statistically anomalous
(odd coloration, out-of-season species, weights outside the expected band) so
the deck log stays honest and the numbers hold up at inspection.

## Usage

```bash
python3 lobster_tracker.py --log catch_2025.csv
```

## Config

Runtime settings (database URL, notify webhook, credentials) are read from
environment variables at startup. Keep local secret files out of the repo —
see `.gitignore`.

## Author

Alex Woods — deckhand out of New Bedford, MA. Reach me if you crew a scalloper
and want the anomaly rules tuned for your grounds.
