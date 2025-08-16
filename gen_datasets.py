# gen_datasets.py
# Generate text datasets: one integer per line, in [1, n].
# Usage: python gen_datasets.py --sizes 1e3 1e5 1e7 --outdir data --seed 42

import argparse, random, math
from pathlib import Path

def parse_sizes(items):
    out = []
    for tok in items:
        t = tok.lower()
        if t.endswith('e3'): out.append(10**3)
        elif t.endswith('e4'): out.append(10**4)
        elif t.endswith('e5'): out.append(10**5)
        elif t.endswith('e6'): out.append(10**6)
        elif t.endswith('e7'): out.append(10**7)
        elif t.endswith('e8'): out.append(10**8)
        elif t.endswith('e9'): out.append(10**9)
        else: out.append(int(float(tok)))
    return out

def write_dataset(n, outdir: Path, seed=None):
    if seed is not None:
        random.seed(seed)
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"n{n}.txt"
    with path.open("w") as f:
        for _ in range(n):
            f.write(str(random.randint(1, n)) + "\n")
    return path

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sizes", nargs="+", required=True)
    ap.add_argument("--outdir", default="data")
    ap.add_argument("--seed", type=int, default=None)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    for n in parse_sizes(args.sizes):
        p = write_dataset(int(n), outdir, args.seed)
        print(f"Wrote {p}")
