# Data provenance

- Experimental gaps: Matbench `expt_gap`, 4604 compounds (matminer download, script 00). File hash: cf5169b8074166a2
- Materials Project: database version 2026.09.28, 6701 summary entries for 3604 formulas (script 03). File hash: 409ce67ad026e441
- Matching: pymatgen reduced formula. One MP entry per formula: lowest energy above hull, ties by number of sites, then material_id.
- Status counts: {'expt_zero': 2415, 'main': 1008, 'no_mp': 1000, 'pbe_metal': 181}
- Main set: experimental gap > 0 and MP gap > 0.01 eV; n = 1008; fingerprint of sorted formulas: 129a0deeea702dae
- Anion family rule (first match wins): halide > oxide > chalcogenide > pnictide (N, P, As, Sb, Bi) > other.
- JARVIS-DFT: downloaded but not used.
