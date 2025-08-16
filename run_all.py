# run_all.py
# End-to-end helper: generate data, run benchmarks, plot, and make PDF.
# Usage:
#   python run_all.py --sizes 1e3 1e5 1e7 --seed 42
import argparse, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sizes", nargs="+", default=["1e3","1e5","1e7"])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--outdir", default="data")
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--csv", default="results.csv")
    ap.add_argument("--plot", default="performance.png")
    ap.add_argument("--pdf", default="report.pdf")
    args = ap.parse_args()

    # 1) Generate datasets
    cmd = [sys.executable, "gen_datasets.py", "--sizes", *args.sizes, "--outdir", args.outdir, "--seed", str(args.seed)]
    subprocess.check_call(cmd)

    # 2) Collect input paths
    from gen_datasets import parse_sizes
    ns = [int(n) for n in parse_sizes(args.sizes)]
    inputs = [str(Path(args.outdir)/f"n{n}.txt") for n in ns]

    # 3) Benchmark
    cmd = [sys.executable, "benchmark.py", "--inputs", *inputs, "--csv", args.csv, "--repeats", str(args.repeats)]
    subprocess.check_call(cmd)

    # 4) Plot
    cmd = [sys.executable, "plot_results.py", "--csv", args.csv, "--out", args.plot]
    subprocess.check_call(cmd)

    # 5) Report
    cmd = [sys.executable, "make_report.py", "--csv", args.csv, "--plot", args.plot, "--out", args.pdf]
    subprocess.check_call(cmd)

    print("All done. See:", args.csv, args.plot, args.pdf)

if __name__ == "__main__":
    main()
