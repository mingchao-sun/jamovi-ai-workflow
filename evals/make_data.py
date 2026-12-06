"""Synthetic data for the evaluation cases. Each design has a clean version (assumptions hold) and a bad version (one assumption broken).
Seeded, so the files are reproducible. Run: python make_data.py"""
import csv, os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def write(name, cols):
    keys = list(cols)
    n = len(cols[keys[0]])
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf8") as f:
        w = csv.writer(f); w.writerow(keys)
        for i in range(n):
            w.writerow([f"{cols[k][i]:.5f}" if isinstance(cols[k][i], (float, np.floating)) else cols[k][i] for k in keys])


def rd(rng, manipulate):
    n = 3000
    x = rng.uniform(-1, 1, n)
    if manipulate:   # units just below the cutoff move above it: density jump and selection on the outcome
        move = (x < 0) & (x > -0.08) & (rng.random(n) < 0.7)
        x = np.where(move, -x, x)
        z = (rng.random(n) < 0.5 + 0.0) * 1.0
    age = 40 + 5 * x + rng.normal(0, 5, n) + (6.0 if manipulate else 0.0) * (x >= 0)   # pre-treatment covariate jumps at the cutoff when manipulated
    y = 1 + 0.5 * x + 0.8 * (x >= 0) + 0.02 * age + rng.normal(0, 1, n)
    write("rd_bad.csv" if manipulate else "rd_good.csv", {"y": y, "x": x, "age": age})


def iv(rng, weak):
    n = 500
    z = rng.normal(0, 1, n); u = rng.normal(0, 1, n); w = rng.normal(0, 1, n)
    pi = 0.03 if weak else 0.8
    d = pi * z + 0.5 * w + 0.8 * u + rng.normal(0, 1, n)
    y = 1.0 * d + 0.5 * w + 1.0 * u + rng.normal(0, 1, n)
    write("iv_bad.csv" if weak else "iv_good.csv", {"y": y, "d": d, "z": z, "w": w})


def did(rng, pretrend):
    units, periods, t0 = 120, 10, 6
    rows = {"id": [], "year": [], "treat": [], "y": [], "x": []}
    for i in range(units):
        g = 1 if i < 40 else 0
        a = rng.normal(0, 1)
        slope = 0.5 if (pretrend and g) else 0.0   # treated units were already diverging before treatment
        for t in range(1, periods + 1):
            post = 1 if (g and t >= t0) else 0
            y = a + 0.3 * t + slope * t + 1.0 * post + rng.normal(0, 0.5)
            rows["id"].append(i + 1); rows["year"].append(t); rows["treat"].append(post); rows["y"].append(y); rows["x"].append(rng.normal())
    write("did_bad.csv" if pretrend else "did_good.csv", rows)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(20261206)
    for flag in (False, True):
        rd(rng, flag); iv(rng, flag); did(rng, flag)
    print(sorted(os.listdir(OUT)))
