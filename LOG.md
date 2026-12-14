# LOG

## Day 1
- Cloned repo, set up uv environment (Python 3.11, locked in uv.lock).
- Core imports work: pymatgen, matminer, ase, scikit-learn, pandas.
- Issues: Homebrew has no Intel bottles; libomp build failed (compiler). LightGBM: (works / not yet).
- LightGBM now works (libomp available). Day 1 complete.

## Day 2
- Dunn et al. 2020 (Matbench) and Ramakrishnan et al. 2015 (delta-ML); notes in docs/notes.md.
- Materials Project API key stored in .env (gitignored).
