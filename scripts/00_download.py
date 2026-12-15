from pathlib import Path
from matminer.datasets import load_dataset

out = Path("data/raw")
out.mkdir(parents=True, exist_ok=True)

df = load_dataset("matbench_expt_gap")
print("columns:", list(df.columns))
print("rows:", len(df))

df.to_parquet(out / "matbench_expt_gap.parquet")
print("saved", out / "matbench_expt_gap.parquet")