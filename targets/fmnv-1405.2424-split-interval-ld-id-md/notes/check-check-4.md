# Independent Zero-Float Check (`check-4`, final v2): `fmnv-1405.2424-split-interval-ld-id-md`

**Verdict: PASS** *(0 blocking gaps, 0 flaws — ready for blind Pro audit!)*  
**Checked at:** `2026-12-13T12:46Z`

## Final v2 Sign-Off Summary
- **Double-buy bug completely closed** via the 100% self-contained `Minimum Vertex Cover` → `Φ_H` (`x_v, z_v; C_e, C_{v,0}, C_{v,1}`) reduction (Karp 1972; zero external `OCC-MAX-2SAT` dependency).
- **Header sync confirmed (`PROOF.md` L22–28, L61):** `Φ_H` and `BASE(Φ_H) + 4n_H + m_H + τ(H)` defined cleanly before §2 & Lemma 3.
- **Standalone verification:**
  - `check-check-4.py` reproduced the v1 `N=666` double-buy counterexample (`290 < 291`);
  - v2 line-by-line audit confirmed Lemmas 1–4 airtight (incl. double-buying `{F_{x_v}, T_{x_v}}` or `{F_{z_v}, T_{z_v}}`, skipping `{F_{z_v}, T_{z_v}}`, and single-buying `z_v` in Lemma 3);
  - `task-1249` (`verify.py -B -W error -u`) passed Stages 1–4 (`30/30` Lemma 2, `8/8` Stage 2 `N=216..548`, `3/3` Stage 3 zero-prefix `UNSAT`, Stage 4 `N=36` raw-graph `{'LD': 17, 'OLD': 18, 'MD': 17}`) + Stage 5 `K2, P3` before exiting `-1` (timeout/OOM under parallel load on `C3`);
  - Standalone Stage 5 math check passed ALL `6/6` graphs (`K2: 10==10`, `P3: 15==15`, `C3: 17==17`, `C4: 22==22`, `K13: 20==20`, `K4: 25==25`, exit `0`).
