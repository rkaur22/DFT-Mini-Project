# LOG

## Day 1
- Cloned repo, set up uv environment (Python 3.11, locked in uv.lock).
- Core imports work: pymatgen, matminer, ase, scikit-learn, pandas.
- Issues: Homebrew has no Intel bottles; libomp build failed (compiler). 
- LightGBM now works (libomp available). Day 1 complete.

## Day 2
- Dunn et al. 2020 (Matbench) and Ramakrishnan et al. 2015 (delta-ML); notes in docs/notes.md.
- Materials Project API key stored in .env (gitignored).

## Day 2
- Read key ideas from Dunn et al. 2020 (Matbench) and Ramakrishnan et al. 2015 (delta-ML); notes in docs/notes.md.
- Materials Project API key stored in .env (gitignored, verified with git check-ignore).

## Day 3
- Hypothesis: skewed to small gaps, spike at 0, oxides most common. Result: partly supported
  (skew and spike yes; O is the most common element, but S/Se/Te together outnumber oxides).
- matbench_expt_gap: 4604 rows, 0 duplicate formulas, 0 missing, no negatives, max 11.7 eV.
- 2450 of 4604 (53%) are metals (gap = 0), median gap = 0. Consequence: report metrics
  separately for metals and non-metals; Delta is trivially 0 for compounds metallic in both PBE and experiment.
- Top 5 largest gaps: (fill in from the command above)
- Top 5 largest gaps: LiF 11.7, MgF2 11.1, NaF 10.5, RbF 10.4, BeO 10.39 eV. Real wide-gap insulators, not errors.
- Limitation noted: labels are heterogeneous literature values (optical vs fundamental gaps may be mixed).


## Day 6
- Hypotheses: (1) main set ~1008; (2) chalcogenide > oxide > halide > other; (3) ~15-25% of main set has best MP entry > 0.05 eV/atom above hull.
- Built scripts/08_build_dataset.py -> data/processed/main_set.parquet and all_compounds.parquet; provenance in reports/data_provenance.md (MP 2026.09.28).
- Results: (fill in status counts, main set size, family counts, % above hull).
- Family check (main set): median delta chalcogenide 0.61, halide 0.62, oxide 0.82, other 0.44 eV; MP above expt in 13-22% of each family; raw MAE 0.73 / 1.06 / 1.02 / 0.68. Oxide error is offset-driven; halide error is scatter-driven (hypothesis, untested).
- 'other' (n=90): P 20, Sb 21, As 17, N 15, B 10, H 4, Bi 2, C 1. Added pnictide family (N, P, As, Sb, Bi); hydrides too few (4) for own family. Label means 'contains a pnictogen', not strict anion chemistry.
