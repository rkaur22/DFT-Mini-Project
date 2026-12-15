from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                    
import matplotlib.pyplot as plt
import pandas as pd
from pymatgen.core import Composition

COMP, GAP = "composition", "gap expt"      

df = pd.read_parquet("data/raw/matbench_expt_gap.parquet")

print("rows:", len(df))
print("duplicate formulas:", df[COMP].duplicated().sum())
print("missing values:\n", df[[COMP, GAP]].isna().sum())
print(df[GAP].describe())
print("metals (gap == 0):", (df[GAP] == 0).sum())
print("gap > 5 eV:", (df[GAP] > 5).sum())

# element counts
counts = Counter()
n_oxides = 0
for f in df[COMP]:
    try:
        els = [e.symbol for e in Composition(f).elements]
    except Exception:
        continue
    counts.update(els)
    n_oxides += "O" in els
print("most common elements:", counts.most_common(10))
print("contains oxygen:", n_oxides)

Path("reports").mkdir(exist_ok=True)
plt.hist(df[GAP], bins=60)
plt.xlabel("experimental band gap (eV)")
plt.ylabel("number of compounds")
plt.title("Matbench expt_gap")
plt.savefig("reports/expt_gap_hist.png", dpi=150, bbox_inches="tight")
print("saved reports/expt_gap_hist.png")