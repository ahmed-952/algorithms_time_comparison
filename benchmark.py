# benchmark.py
# Run the three algorithms on each input file, measure time, and collect counts.
# Usage:
#   python benchmark.py --inputs data/n1000.txt data/n100000.txt --csv results.csv --repeats 3
import argparse, time, csv
from pathlib import Path
from sorts import mergesort, quicksort, heapsort

def read_ints(path: Path):
    with path.open() as f:
        return [int(line) for line in f]

def is_sorted(a):
    return all(a[i] <= a[i+1] for i in range(len(a)-1))

ALGOS = {
    "merge": mergesort,
    "quick": quicksort,
    "heap": heapsort,
}

def run_once(algo_name, data):
    a = list(data)
    fn = ALGOS[algo_name]
    t0 = time.perf_counter()
    counters = fn(a)
    t1 = time.perf_counter()
    ok = is_sorted(a)
    return (t1 - t0), counters, ok

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", nargs="+", required=True)
    ap.add_argument("--csv", default="results.csv")
    ap.add_argument("--repeats", type=int, default=1)
    args = ap.parse_args()

    out_exists = Path(args.csv).exists()
    with open(args.csv, "a", newline="") as f:
        wr = csv.writer(f)
        if not out_exists:
            wr.writerow(["algorithm","n","time_seconds","comparisons","moves"])
        for inp in args.inputs:
            path = Path(inp)
            data = read_ints(path)
            n = len(data)
            for algo in ("merge","quick","heap"):
                best_t = float("inf")
                best_cmp = 0
                best_mov = 0
                for _ in range(max(1, args.repeats)):
                    t, c, ok = run_once(algo, data)
                    if not ok:
                        raise RuntimeError(f"{algo} failed to sort {path}")
                    if t < best_t:
                        best_t = t
                        best_cmp = c.comparisons
                        best_mov = c.moves
                wr.writerow([algo, n, f"{best_t:.6f}", best_cmp, best_mov])
                print(f"{algo} n={n} time={best_t:.6f}s comps={best_cmp} moves={best_mov}")

if __name__ == "__main__":
    main()
