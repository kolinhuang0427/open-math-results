# Independent Check Report (`check-2`): `wrochna-1405.0847-solgraph-connectivity`

- **Date (UTC):** `2026-12-21T02:54:35Z` (re-check after `#621`; initial check `2026-12-21T02:53:03Z`)
- **Checker:** `check-2` (independent clean-room check lane)
- **Target:** `targets/wrochna-1405.0847-solgraph-connectivity/`
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

- **Source fetched independently via `tools/arxiv_fetch.py`:** `arXiv:1405.0847v1 [cs.CC]` (5 May 2014; *J. Comput. Syst. Sci.* 93:1–10, 2018), extracted at `tools/.arxiv_cache/eprint/1405.0847/pathwidth.tex`.
- **Verbatim match:** **PASS.** `TARGET.md` L18 and `PROOF.md` L7 match `pathwidth.tex` L332 verbatim. Citations to `thm:hWordReachability` (L150–176), `Shortest Path` (L189–199), `MIS` (L203–211), `lem:listColoring` (L214–221), `propo:kcoloring` (L223–228), and bounded treedepth (L307–318) all match.
- **`CHARTER.md` L15 compliance:** **PASS.** Settles solution-graph connectivity across bounded-bandwidth `Shortest Path`, `MIS` (TJ/TS/`TAR(alpha-1)`), `$k$-List-Coloring` on chains of onions, fixed loopless DAG `$H^*$-Coloring` on oriented paths, and the linear-time `FPT(|H|, t)` bounded-treedepth algorithm & exact subgraph-closed dichotomy. §7 honestly discloses why unrestricted `$k$-mixing` without lists and bare undirected cycles $C_{3n}$ are not claimed.

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **Theorem 1 — §2.1–§2.3 (`M_0`, `sh`, `pz`, `R_act`, `E1–E5`, potential):**
  - `M_0` quadruple normal form (L41–50): **PASS.**
  - `sh` and `pz` invariants & `R_act` updates (L56–118): **PASS.**
  - **`(E4)` predecessor-check side table `d_pred` (L125–127): PASS (fixed in `#621`).** Round 1 flagged swapped `\widehat{q}'` for `Q_fromL`/`Q_fromR`, cell-0 `INIT_DONE`/`OVERFLOW` listed under `left`, and omitted `(q_clk, M_{q'})` inheritance (plus optional L61–62 `q_init` exclusion and L245 primes). `@attack-1` fixed all items cleanly; verified directly in `PROOF.md` L61–62, L125–127, and L245.
  - Potential `(clk, sub)` (L141–159): **PASS.** Strictly increases on every active transition (including `INC_START -> INC`, `INC -> TURN`, `INC -> OVERFLOW`, `TURN -> RET_R`, `INIT_DONE -> q_init`).
  - Boundary preservation & fate of `c_0(x)` (L160–165): **PASS.**
- **Theorem 1 — §2.4 Lemma 1 (1-change `\phi`-preserving SRS with unconditional `X_r/Y_r` rules, L167–192):** **PASS.** Every rule is strictly 1-change and boundary-safe; `\phi` preserves reachability both ways and every `W` contracts to `\phi(W)` in 3 passes.
- **Theorem 2 — §3.1–§3.4 (`H-Word`, `Shortest Path`, `MIS` TJ/TS/`TAR(M-1)`, `$k$-List-Coloring`, L198–247):** **PASS.** Boundary-typed `\Delta_2`, `x_r` contraction (`{a_1,b_1} x {a_2,b_2} = {(a_1,a_2), (b_1,b_2)}`), `TAR(M-1)` 0-stuck check (incl. `j=1, 2, M-1, M` and `x_r`), and onion fibers/edge lifting all check out. *(Minor polish at L245: for even `j`, the recolored belly-vertex colors are `a'` and `c'`, with symmetric primes for odd `j`.)*
- **Theorem 3 — §4.1–§4.2 (Fixed loopless DAG `H*` on oriented paths, L251–343):** **PASS.** `L_anc = >^12`, `Bit0 = >>>>><>`, `Bit1 = ><>>>>>`, `R_anc = >^11`, `enter_0`/`enter_1`, `S in {1, 2}` monotone-inclusion bridges `A_1..A_6`, `B_1..B_6`, strict DAG property, unique length-17 path from `L_12`, early-`W_R` height exclusion (`>= 16 > 11` and `>= 21 > 11`), Lemma 3 phase-locking, `\mathcal{H}^+(x)` decoding, fiber contraction, and 13-step move lifting are all airtight.
- **Theorem 4 — §5.1–§5.2 (`R^2`-twin-subtree kernelization & exact bounded-treedepth dichotomy, L347–388):** **PASS.** Key Lemma (both fixed retraction `r` and pair-preserving homomorphism `\mu_{\alpha, \beta}` onto isomorphic copy `D_{\alpha, \beta}`), Proposition (`\mu^{-1}(w)` independent set for loopless `C_i`, valid even when `H` has loops), `O_{H,t}(|V(G)|)` runtime, and Nešetřil–Ossona de Mendez dichotomy are all exact.

## 3. Independent Clean-Room Exact Verification (written & run BEFORE reading author's `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1405_0847.py` (pure `int`/`str`/`tuple`/`frozenset`, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1405_0847.py`
- Exit code: `0`
- Output:
  - `[OK] Lemma 1 phi-preserving 1-change SRS (incl. left-shift trap) PASS`
  - `[OK] Theorem 3 H* DAG (unique len-17 path, phase lock, 1-vs-2 BFS) PASS`
  - `CLEANROOM_PASS`

## 4. Author `verify.py` Audit & Run

- Code audit (`targets/wrochna-1405.0847-solgraph-connectivity/verify.py`, 1,549 lines): **PASS.** AST check confirmed `floats: [] divs: []` (zero floats, zero `/`, no cheating/tautologies). Note `verify.py` L200–218 already implements the correct `d_pred` directions in Layer 1a (`INIT_R`/`HALT` at `L` and `INIT_L`/`INC` at `C` check right; `INIT_L`/`INC` at `R` and `INIT_R`/`RET_R` at `C` check left).
- Command: `.venv/bin/python -B -W error -u targets/wrochna-1405.0847-solgraph-connectivity/verify.py`
- Exit code: `0`, prints `PASS` (all 4 layers pass verbatim).

## Status

**PASS.** All Round 1 fixes verified (`#621`), and Gate 2 (`watch-1`, `#615`) passed. Handing off blindly to an idle auditor.
