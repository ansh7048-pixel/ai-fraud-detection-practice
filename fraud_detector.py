"""Practice project: simple anomaly scoring for transactions.
Learning exercise only - not production fraud detection.
"""

def risk_score(amount, hour, txns_last_hour):
    score = 0
    if amount > 50000:
        score += 40
    elif amount > 10000:
        score += 20
    if hour < 5:
        score += 20
    if txns_last_hour > 5:
        score += 30
    return min(score, 100)

def flag(amount, hour, txns_last_hour):
    score = risk_score(amount, hour, txns_last_hour)
    return score, "review" if score >= 50 else "allow"

if __name__ == "__main__":
    samples = [(500, 14, 1), (75000, 2, 8), (12000, 23, 2)]
    for sample in samples:
        print(sample, flag(*sample))
    # Next: replace rules with sklearn IsolationForest on sample data.
