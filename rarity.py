"""Very small heuristic rarity estimator for catch-log rows."""

OFF_SEASON = {"cod", "haddock"}
ODD_COLORS = {"blue", "orange", "calico", "split"}


def rarity_score(row):
    """Return a 0..1 rarity score for a catch row (higher = rarer)."""
    score = 0.0
    color = (row.get("color") or "").strip().lower()
    species = (row.get("species") or "").strip().lower()
    if color in ODD_COLORS:
        score += 0.6
    if species in OFF_SEASON:
        score += 0.3
    try:
        weight = float(row.get("weight_kg", 0))
        if weight > 9.0 or weight < 0.2:
            score += 0.2
    except (TypeError, ValueError):
        pass
    return min(score, 1.0)
