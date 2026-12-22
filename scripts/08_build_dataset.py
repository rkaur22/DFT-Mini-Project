"""Build the clean datasets from raw files. Deterministic: same input, same output."""
import hashlib
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from pymatgen.core import Composition

warnings.filterwarnings("ignore", message="No Pauling electronegativity")

RAW, OUT, REP = Path("data/raw"), Path("data/processed"), Path("reports")
OUT.mkdir(parents=True, exist_ok=True)
MP_VERSION = "2026.09.28"   # from the printout of scripts/03_download_mp.py
PBE_METAL_MAX = 0.01        # eV; MP gaps at or below this count as metals
HALOGENS = {"F", "Cl", "Br", "I"}
ALKALI = {"Li", "Na", "K", "Rb", "Cs"}

def reduce(f):
    try:
        return Composition(str(f)).reduced_formula
    except Exception:
        return None

def elements(key):
    return sorted(e.symbol for e in Composition(key).elements)

def family(els):
    s = set(els)
    if s & HALOGENS:
        return "halide"
    if "O" in s:
        return "oxide"
    if s & {"S", "Se", "Te"}:
        return "chalcogenide"
    if s & {"N", "P", "As", "Sb", "Bi"}:
        return "pnictide"
    return "other"

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]

# 1. experiment
ex = pd.read_parquet(RAW / "matbench_expt_gap.parquet")
ex["key"] = ex["composition"].map(reduce)
ex["is_fractional"] = ex["composition"].astype(str).str.contains(r"\.")
ex = ex.rename(columns={"gap expt": "expt"})[["key", "composition", "expt", "is_fractional"]]
assert ex.key.notna().all() and not ex.key.duplicated().any()

# 2. Materials Project: one entry per formula (most stable, deterministic tie-break)
mp = pd.read_parquet(RAW / "mp_summary_for_expt.parquet")
mp["key"] = mp["formula_pretty"].map(reduce)
mp = mp.sort_values(["key", "energy_above_hull", "nsites", "material_id"])
n_poly = mp.groupby("key").size().rename("n_polymorphs")
best = (mp.drop_duplicates("key")
          .rename(columns={"band_gap": "pbe_gap", "energy_above_hull": "ehull"})
          [["key", "material_id", "pbe_gap", "ehull", "nsites"]]
          .merge(n_poly, left_on="key", right_index=True))

# 3. merge and label every compound
df = ex.merge(best, on="key", how="left")
df["status"] = np.select(
    [df.pbe_gap.isna(), df.expt == 0, df.pbe_gap <= PBE_METAL_MAX],
    ["no_mp", "expt_zero", "pbe_metal"], default="main")
print(df.status.value_counts().to_string())

# 4. main regression set and flags
main = df[df.status == "main"].copy()
els = main.key.map(elements)
main["delta"] = main.expt - main.pbe_gap
main["system"] = els.map("-".join)
main["family"] = els.map(family)
main["has_alkali"] = els.map(lambda e: bool(ALKALI & set(e)))
main["has_Li"] = els.map(lambda e: "Li" in e)
main["multi_polymorph"] = main.n_polymorphs > 1
main["ehull_gt_0p05"] = main.ehull > 0.05

# 5. checks
assert not main.key.duplicated().any()
assert main[["expt", "pbe_gap", "delta", "ehull"]].notna().all().all()
assert (main.expt > 0).all() and (main.pbe_gap > PBE_METAL_MAX).all()
assert main.expt.max() < 15 and main.pbe_gap.max() < 15
print("\nmain set:", len(main), "| systems:", main.system.nunique())
print("\nanion family:\n", main.family.value_counts().to_string())
print("\nshare with several MP entries:", f"{main.multi_polymorph.mean():.1%}")
print("share with best entry > 0.05 eV/atom above hull:", f"{main.ehull_gt_0p05.mean():.1%}")
print("delta (eV): median", round(main.delta.median(), 3),
      "| MAE of raw MP gap", round(main.delta.abs().mean(), 3))
print("fractional formulas in main set:", int(main.is_fractional.sum()))

# 6. save and document provenance
df.to_parquet(OUT / "all_compounds.parquet")
main.to_parquet(OUT / "main_set.parquet")
keyhash = hashlib.sha256("\n".join(sorted(main.key)).encode()).hexdigest()[:16]
REP.mkdir(exist_ok=True)
(REP / "data_provenance.md").write_text(f"""# Data provenance

- Experimental gaps: Matbench `expt_gap`, {len(ex)} compounds (matminer download, script 00). File hash: {sha(RAW / 'matbench_expt_gap.parquet')}
- Materials Project: database version {MP_VERSION}, {len(mp)} summary entries for {mp.key.nunique()} formulas (script 03). File hash: {sha(RAW / 'mp_summary_for_expt.parquet')}
- Matching: pymatgen reduced formula. One MP entry per formula: lowest energy above hull, ties by number of sites, then material_id.
- Status counts: {df.status.value_counts().to_dict()}
- Main set: experimental gap > 0 and MP gap > {PBE_METAL_MAX} eV; n = {len(main)}; fingerprint of sorted formulas: {keyhash}
- Anion family rule (first match wins): halide > oxide > chalcogenide > pnictide (N, P, As, Sb, Bi) > other.
- JARVIS-DFT: downloaded but not used.
""")
print("\nsaved main_set.parquet, all_compounds.parquet, reports/data_provenance.md")