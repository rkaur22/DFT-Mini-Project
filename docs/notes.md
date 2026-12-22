# Notes

## Delta-learning (Ramakrishnan et al. 2015)
- Predict (expensive - cheap), then add the prediction back onto the cheap value.
- The correction is smoother than the full property, so it needs less data.

## Matbench (Dunn et al. 2020)
- Matbench: 13 tasks with fixed splits; Automatminer is the reference pipeline.
- expt_gap: experimental band gap from formula only. Best reported MAE: 0.416

## My project
- Delta = gap_expt - gap_PBE; model learns the correction per chemical family.
- Risk: matching formulas (experiment) to structures (PBE) adds noise.
