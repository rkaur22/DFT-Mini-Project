import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from mp_api.client import MPRester
from pymatgen.core import Composition

load_dotenv()
key = os.environ["MP_API_KEY"]

ex = pd.read_parquet("data/raw/matbench_expt_gap.parquet")

def reduce(f):
    try:
        return Composition(f).reduced_formula
    except Exception:
        return None

formulas = sorted({r for r in (reduce(f) for f in ex["composition"]) if r})
print("unique reduced formulas:", len(formulas))

fields = ["material_id", "formula_pretty", "band_gap", "energy_above_hull",
          "is_stable", "nsites"]
rows = []
with MPRester(key) as mpr:
    print("MP database version:", mpr.get_database_version())
    for i in range(0, len(formulas), 50):
        chunk = formulas[i:i + 50]
        docs = mpr.materials.summary.search(formula=chunk, fields=fields)
        rows += [{k: getattr(d, k, None) for k in fields} for d in docs]
        print(i + len(chunk), "/", len(formulas), "| entries so far:", len(rows))

Path("data/raw").mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_parquet("data/raw/mp_summary_for_expt.parquet")
print("saved")