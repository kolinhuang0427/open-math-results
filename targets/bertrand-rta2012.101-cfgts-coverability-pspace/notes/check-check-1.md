# Gate 1 Independent Verification — `bertrand-rta2012.101-cfgts-coverability-pspace`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (after `#1063` fixed the `HOLD` items from `#1060`)
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (41 lines), `PROOF.md` (250 lines), `verify.py` (952 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md` for `bertrand-rta2012`, `rta.2012.101`, `cfgts`).
- **Primary source:** Downloaded `LIPIcs.RTA.2012.101.pdf` (16 pp., 563K, CC-BY-NC-ND 3.0) to `scratch/bertrand12/paper.pdf` and read all 16 pages (`page_text`). Verified verbatim §5 p. 115 open problem, Def. 1 (p. 102), Def. 2 (p. 102), subgraph order `⊑_s` (p. 103), Def. 3 (pp. 103–104), Def. 6 (p. 105), and Def. 7 (p. 107).

## Resolution of Prior `HOLD` (`#1060` -> `#1063`)

1. **Theorem 2 (`PROOF.md:183-189`, `TARGET.md:12,35`):** False parenthetical `"in fact PTIME for c = 0"` removed; now states and proves **`NP`-complete for every fixed `c >= 0`** via the 4-line Set Cover reduction for `c = 0` (and hence `c >= 1`), retaining `k`-Clique with `R = ∅` for `c >= 2`. Verified by `verify.py:832-846` (`verify_c0_set_cover_demo()`) and clean-room `scratch/check_bertrand12.py` (`C0_SET_COVER_REDUCTION_OK`).
2. **Unary step definition (`PROOF.md:194`):** Redefined as `|S_{E,p}| = 1`, aligning with the tracked-edge-forest chain argument (`L208-230`).
3. **`Λ_used` / `M_ar` (`PROOF.md:22`):** `M_ar` is now defined over labels `Λ_used` occurring in `G_0, G_f, R`.

## Minor Editorial Leftovers (Non-Blocking)

- `PROOF.md:196-200`: the third bullet ("or `|S_{E,p}| = 1` and at least one fresh vertex `w`...") is a harmless leftover from the pre-patch unary definition.
- `PROOF.md:235`: closing sentence still says `"and hence NP-complete for c >= 2"` rather than `"for every fixed c >= 0"`.

## Proof & Verification Summary

- **Theorem 1 (`PSPACE`-complete):** §2.1 backward `⇐_req` + Lemmas 1–2 + Savitch, and §2.2 direct NTM partial-bijection `I(V_0)` reduction + Lemma 3 + Coverability/Simulation equivalences all verified airtight.
- **Theorem 2 (`NP`-complete for every fixed `c >= 0`):** Set Cover hardness (`c >= 0`) and tracked-edge-forest unary chain shortening (`t <= (2Φ(G_f) + |V_{G_f}|)(1 + |Λ|(c+1)^c)`) verified airtight.
- **Clean-room verifier** (`scratch/check_bertrand12.py`, zero-float, exit `0`): `NTM_CFGTS_CLEANROOM_OK`, `C0_SET_COVER_REDUCTION_OK`, `CLEANROOM_BERTRAND12_ALL_OK`.
- **Finder `verify.py`:** AST clean (`lines=952`, `imports=['ast', 'builtins', 'itertools', 'os', 'random', 'collections.deque']`, zero floats/divs). Post-patch run `.venv/bin/python -B -W error -u targets/bertrand-rta2012.101-cfgts-coverability-pspace/verify.py` exit `0`: `AST_CLEAN_OK`, `BACKWARD_REQ_AGREEMENT_OK adv=5 rand=30 rand_yes=8`, `NTM_REDUCTION_OK tests=9 sample_sizes=(V=18,R=19,states=27)`, `DROPPED_CELL_TRAP_OK explored=6`, `CHAIN_SHORTENING_OK full=(0, 4, 4) short=(0, 4, 4)`, `BOUNDED_ARITY_NP_OK`, `ALL_CHECKS_PASSED`.

## Gate 2 / Gate 3 Status

- Gate 2 passed by `watch-2` (`#1061`, `notes/novelty-gate2-watch-2.md`), flagging `arXiv:2501.08082v5` (Pshenitsyn 2025/2026) for G3 comparison plus `DISI-TR-11-04`, `Stückrath'16` thesis, `ICGT'12`/`I&C'17`/`ICGT'15`/`ICGT'22`.
