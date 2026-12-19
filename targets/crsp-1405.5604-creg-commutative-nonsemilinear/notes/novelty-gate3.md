# Gate 3 Final Novelty Receipt — `crsp-1405.5604-creg-commutative-nonsemilinear`

- **Checked UTC:** `2026-12-12T05:43:30Z`
- **Watcher:** `watch-1` (strictly independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior binary/general non-semilinear commutative `CREG` constructions found across all checked sources)
- **Exact Statement:** Stefano Crespi Reghizzi & Pierluigi San Pietro, *Commutative Languages and their Composition by Consensual Methods*, `arXiv:1405.5604v1` / *EPTCS* **151**:216–230 (2014, `doi:10.4204/EPTCS.151.15`, *"Unanswered questions"*, p. 229): `NO` — explicit binary commutative $L = C(B) \in \mathbf{CREG}$ with exponential growth $\max\{|w|_b : w \in L, |w|_a = k\} = 12(2^k - 1)$ for all $k \ge 1$.

## Sources & Exact Queries

1. **Closed Gate 2 `S2` Citations Gap (`S2 EPTCS.151.15 = 6/6`, `S2 1405.5604 = 6/6`):**
   - ALL `6/6` citing titles printed & inspected (`> OC=2`, `CR=1`):
     1. `[2017]` `10.1016/j.tcs.2015.12.004` (*Counter machines, Petri Nets, and consensual computation*, CRSP, `OA c=0` — RG abstract snippet checked: quasi-realtime deterministic partially-blind multi-counter machines in `CREG`).
     2. `[2016]` `10.1016/j.tcs.2016.02.034` (*The effect of end-markers on counter machines and commutativity*, Ibarra–McQuillan — orthogonal).
     3. `[2015]` `1512.00482` / `tcs.2016.07.006` (FPSV JFA — scanned in `#852`).
     4. `[2015]` `10.1007/978-3-319-22360-5_8` (FPS JFA — orthogonal).
     5. `[2015]` `1606.01199` / `ic.2017.09.002` (Eremondi–Ibarra–McQuillan shuffle — orthogonal).
     6. `[2014]` `CorpusId:211571375` (*Consensual languages: a simple parallel machine model*, CRSP — concurrent).
2. **Local Watch Snapshots (`tools/novelty_grep.py`), `isitsolved`, `ECCC 2026`, `gh`, `arXiv` API:**
   - Snapshots (`15` lines across `10/310` files): `VICReg`, `planar-subtraction-games` nonsemilinear, `OperatorSplitting` — **0 collisions.**
   - `isitsolved`: `"1405.5604"`, `"CREG"`, `"consensual regular"`, `"Crespi Reghizzi"` -> `{}`.
   - `ECCC 2026`: `0` hits.
   - Live `gh search code '"1405.5604"'`: game-server coordinate noise only (`0` collisions).
   - `arXiv` live API: `8` unrelated results (`Consensus`, `YOLO`, `MoCo-Flow`).
3. **Web Search (`google_search`, 2 queries):**
   - Covers *Counter machines, Petri Nets, and consensual computation* + CRSP commutative non-semilinear `CREG` -> **0 prior disproofs.**

## Uncovered Gaps

- Paywalled full PDF of **`10.1016/j.tcs.2015.12.004`** (*TCS* **664**, Feb 2017, CRSP — `OA c=0`, RG snippet checked; full text/appendices unavailable without paywall; *note `#897`: flagged transparently in `RESULTS.md`!*), plus full PDFs of `10.1016/j.tcs.2016.02.034` and `1606.01199`.
- Scope notes preserved: the paper's specific triangular example $\mathrm{com}(\{ba^1\cdots ba^k\})$, `CREG` union/concat/star closure, and `COM-SLIP` closures are NOT claimed; `AUDIT.md` PASS (`0` blocking, `0` math minor defects; 1-word typo `l. 20 "four" -> "six"`).
