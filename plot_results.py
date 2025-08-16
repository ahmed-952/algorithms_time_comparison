# plot_results.py
# Build performance.png from results.csv
# Usage: python plot_results.py --csv results.csv --out performance.png
import argparse, csv
from collections import defaultdict
import matplotlib.pyplot as plt

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="results.csv")
    ap.add_argument("--out", default="performance.png")
    args = ap.parse_args()

    data = defaultdict(list)

    # Open with newline='' and filter out blank lines
    with open(args.csv, newline="") as f:
        rdr = csv.reader(f)
        rows = [r for r in rdr if any(cell.strip() for cell in r)]  # drop empty lines

    if not rows:
        raise SystemExit(f"No rows found in {args.csv}")

    # Normalize header (strip whitespace and BOM)
    header = [h.strip().lstrip("\ufeff") for h in rows[0]]
    try:
        i_algo = header.index("algorithm")
        i_n = header.index("n")
        i_time = header.index("time_seconds")
    except ValueError as e:
        raise SystemExit(f"CSV is missing expected columns: {e}. Header={header}")

    for r in rows[1:]:
        if len(r) <= max(i_algo, i_n, i_time):
            continue  # short/invalid row
        algo = r[i_algo].strip()
        try:
            n = int(r[i_n])
            t = float(r[i_time])
        except ValueError:
            continue
        data[algo].append((n, t))

    # sort by n
    for algo in data:
        data[algo].sort(key=lambda x: x[0])

    plt.figure()
    for algo, pts in data.items():
        xs = [n for n, _ in pts]
        ys = [t for _, t in pts]
        plt.plot(xs, ys, marker="o", label=algo)
    plt.xscale("log", base=10)
    plt.xlabel("Array size (n)")
    plt.ylabel("Execution time (seconds)")
    plt.title("Sorting Performance (Python implementations)")
    plt.grid(True, which="both")
    plt.legend()
    plt.tight_layout()
    plt.savefig(args.out, dpi=160)
    print(f"Saved {args.out}")

if __name__ == "__main__":
    main()