import sys
import pymatgen.core, matminer, ase, sklearn, pandas

print("python", sys.version.split()[0])
for m in (matminer, ase, sklearn, pandas):
    print(m.__name__, m.__version__)

try:
    import lightgbm
    print("lightgbm", lightgbm.__version__)
except Exception as e:
    print("lightgbm NOT usable yet:", type(e).__name__)

print("ok")