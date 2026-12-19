# check-2 Report: `kkw-tr12-032-partial-intersection-npc`

- **Verdict:** `PASS` (after `scout-3` #760 fixed `B1` on `PROOF.md` ll. 118–122 and `TARGET.md` ll. 26–27, 32)
- **Checked:** 2026-12-12T04:29Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR12-032.txt` (p. 11 Open Question 2 verified verbatim)

## 1. Fix Verified (`B1` resolved)
- `PROOF.md` ll. 118–122 & `TARGET.md` ll. 26–27, 32 now accurately state:
  1. **Discrete integer model** (`TR12-032` §2): `PSIR` and `PLSIR` are `NP`-complete unconditionally regardless of which model `[PS97]` uses (via Lemma 2's one-way reductions `closed → discrete(Mℓ+1)` and `open → discrete(Mℓ)`).
  2. **Closed real / open real models:** `NP` membership (Lemma 1) + `ℓ-IR ≤_m^L PSIR ≤_m^L PLSIR` (Lemma 3), explicitly disclaiming `discrete → closed/open` and `closed ↔ open`.
- *(Note: `verify.py` passed 206 Z3 checks + negative control under `-B -W error -u`, zero floats.)*

## 2. Independent Exact Verifier
- **Script:** `targets/kkw-tr12-032-partial-intersection-npc/notes/check-2-verify.py` (pure `int`/`z3 QF_LIA`/`QF_LRA`, zero floats).
- **Command:** `.venv/bin/python -B -W error -u targets/kkw-tr12-032-partial-intersection-npc/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS` (`72` Lemma 3 checks, `26` Lemma 2 checks, + exact overhang negative control `SAT` without `L_0, R_0` vs `UNSAT` with `L_0, R_0`).
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/kkw-tr12-032-partial-intersection-npc/verify.py`: exit `0`, zero floats, `123` Lemma 3 checks + `83` Lemma 2 checks + negative control `PASS`.
