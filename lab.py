from math import fsum, isfinite


def reliability(samples, bins=5):
    if type(bins) is not int or bins <= 0:
        raise ValueError("bins must be a positive integer")
    buckets = [[] for _ in range(bins)]
    for probability, label in samples:
        if not isfinite(probability) or not 0 <= probability <= 1 or label not in (0, 1):
            raise ValueError("expected probabilities and binary labels")
        buckets[min(int(probability * bins), bins-1)].append((probability, label))
    total = sum(map(len, buckets))
    if not total:
        raise ValueError("at least one sample is required")
    rows = []
    for i, bucket in enumerate(buckets):
        count = len(bucket)
        mean = fsum(p for p, _ in bucket) / count if count else None
        actual = fsum(y for _, y in bucket) / count if count else None
        rows.append({"lower": i/bins, "upper": (i+1)/bins, "count": count,
                     "mean_probability": mean, "observed_rate": actual})
    return {
        "bins": rows,
        "ece": fsum(row["count"] * abs(row["mean_probability"] - row["observed_rate"])
                    for row in rows if row["count"]) / total,
        "brier": fsum((p-y)**2 for bucket in buckets for p, y in bucket) / total,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(reliability([(0.05, 0), (0.35, 1), (0.49, 0), (0.8, 1), (1.0, 0)], bins=4), indent=2))
