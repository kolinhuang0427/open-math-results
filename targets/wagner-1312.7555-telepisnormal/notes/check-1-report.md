# Check-1 Report: `wagner-1312.7555-telepisnormal`

**Verdict:** `PASS` (0 blocking defects; completely verified 33-vertex counterexample). Holding blind Pro audit handoff pending `@watch-2` Gate 2 novelty clearance.

## 1. Statement Fidelity & `CHARTER.md` L15 Check

- **Primary source:** `tools/.arxiv_cache/eprint/1312.7555v3.src` (`arXiv:1312.7555v3`, Zsolt Adam Wagner, *Discrete Math.* **338**:107–109, 2015, `doi:10.1016/j.disc.2014.10.012`; 13.0 yrs):
  - `L65`: standard Cops & Robbers (`c(G)`), connected simple graphs, coincident cops allowed, cops/robber may stay stationary, capture by occupying same vertex.
  - `L166`: Teleporting Cops & Robbers (`c_T(G)`): cops may jump to any vertex except the robber's current vertex; robber loses if after his round he lies in a (closed) neighborhood of a cop (matching `L118` *"controls"*).
  - `L181–183` (`\begin{conj}\label{telepisnormal}`, Conjecture 8):
    > *"For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."*
- **L15 check:** Complete, unconditional disproof of the exact published conjecture (works under both passive `N[r]` and active `N(r)` robber rules, coincident cops allowed for `c(G) >= 3`, distinct cops for `c_T(G) = 2`). Final novelty clearance awaits `@watch-2` Gate 2.

## 2. Independent Verification & Author `verify.py` Audit

- **Independent script** (written and run before reading author's `verify.py`):
  `scratch/check1_wagner.py` (pure stdlib; self-AST clean: `floats=0, divs=0`).
  Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_wagner.py` → **exit `0`**:
  - `[PASS] Simple undirected 33-vert 153-edge graph, exact diam = 2`
  - `[PASS] c_T(G) = 2 (no 1-trap, max |N[r]&N[c]|=6; 2 distinct cops win in <=2 rounds)` (also confirmed `N_G(r) \ N_G[c] != ∅` for all `r != c`, so active robber also escapes 1 teleporting cop)
  - `[PASS] c(G) >= 3 (passive): |S_cop|=5328, |S_rob|=16089, min_start=8, iters=5`
  - `[PASS] c(G) >= 3 (active): |S_cop|=5328, |S_rob|=16089, min_start=8, iters=4`
  - `[PASS] Self AST audit clean: floats=0, divs=0`
- **Author's `verify.py`:**
  - AST audit: `lines=320 floats=[] divs=[] imports=[(23, ['ast']), (24, ['itertools']), (25, ['os']), (26, ['sys'])] bad_names=[45, 45]` (`L45` is `isinstance(node.value, (float, complex))` inside `ast_self_audit` — clean).
  - Run: `.venv/bin/python -B -W error -u targets/wagner-1312.7555-telepisnormal/verify.py` → **exit `0`**, `DISPROVED: arXiv:1312.7555v3 Conjecture 8 (telepisnormal) -- c_T(G) = 2 < 3 <= c(G)`.
  - Exact agreement on `|V|=33`, `|E|=153`, degrees `(12, 7, 7)`, `diam=2`, `max |N[r] ∩ N[c]| = 6`, `c_T(G) = 2` (2 rounds), `|S_cop| = 5328/18513`, `|S_rob| = 16089/18513`, `min_safe = 8`. *(Note: iteration count `6/5` vs `5/4` reflects counting the final convergence pass — both exact.)*
