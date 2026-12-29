# Gate 1 Independent Check — `targets/bredereck-1604.06302-nddcc-npc/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, `isitsolved`, independent proof audit, clean-room exact verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:1604.06302v3` (Bredereck, Froese, Koseler, Millani, Nichterlein, Niedermeier, *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs*; *IPEC 2016*, *LIPIcs* 63:10:1–10:14; *Algorithmica* 81(4):1584–1614, 2019, `doi:10.1007/s00453-018-0494-6`). *Algorithmica* DOI returned HTTP `200` on `doi.org` CSL-JSON check (*IPEC* DOI timed out after 8s).
- **Cached eprint:** `tools/.arxiv_cache/eprint/1604.06302.src` (SHA-256 `27c21e395668fb074fb5f7ae9d767bdc58dff4f27eda67763a6c86d6208a53b5`).
- **Verbatim match:** `TARGET.md:24–60` matches `directed-degree-completion-arxiv.tex:190–191, 203, 205–206, 1138–1154, 1615–1619` verbatim.
- **`CHARTER.md` L15:** Completely proves the Section 4.1 conjecture (`L1150`): `#DDCC` is weakly NP-complete (under standard binary encoding). Distinct from sibling `targets/bredereck-1604.06302-da-fpt-delta/` (`L1809`). Explicit non-claims (`#DA`, `DA` FPT, weighted variants) are properly disclosed.
- **`isitsolved_watch.py query --no-fail`:** Queried `1604.06302`, `DDCC`, `Bredereck`, `Froese`, `Koseler`, `Millani`, `Nichterlein`, `Niedermeier` — all `counts={}`.

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Audited `PROOF.md` (117 lines) line by line; **zero soundness errors found**:

- **Section 1 (`NP` & pseudo-poly):** Explicit witness $\sigma'$ verified in poly time; `lem:nDDCC-poly` gives $O(n(sr)^2)$ pseudo-polynomial DP (noting the implicit nonnegativity guards on `j - (c'_i - c_i), l - (d'_i - d_i)` at `L1166`).
- **Section 2 (Primary reduction from `Partition`):** $s = B \ge 1$, $r = \max_i a_i$, $(c_i, d_i) = (0,0)$, $\tau(i) = \{(a_i, 0), (0, a_i)\}$. Bit-length $O(n \log(B+1))$, both directions exact including $n=1$ and $a_i > B$.
- **Section 3 (Strengthened reduction):** Case 1 ($a_i > B$ incl. $n=1$) outputs trivial NO-instance satisfying (1)–(3). Case 2 ($1 \le a_i \le B$) puts $(c_i, d_i) = (2Bi, 2Bi)$, $s = B$, $r = 2Bn + B$, constant $\tau(i) = T$; boxes $[2Bi, 2Bi+B]^2$ are strictly disjoint ($2Bi+B < 2B(i+1) \le 2Bj$), all $2n$ target tuples are distinct and reachable within budget $s$, explicit listing has $2n^2$ entries of bit-length $O(\log(nB))$, and both directions are exact (for sets or multisets).

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_bredereck.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_BREDERECK_PASS cases=33 yes=23
```

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/bredereck-1604.06302-nddcc-npc/verify.py` (426 lines) in full and ran `.venv/bin/python -B -W error -u targets/bredereck-1604.06302-nddcc-npc/verify.py`:

```
Command exited with code 0.
PASS Suite 1 (exhaustive+edge): 147 instances (YES=83, NO=64, BF_cross_checked=71)
PASS Suite 2 (general #DDCC DP vs BF): 80 instances (YES=11, NO=69)
PASS Suite 3 (corrupted certificates & box-separation/edge gadgets)
ALL SUITES PASS
```

External AST audit:
- `IMPORTS`: `itertools`
- `FLOATS`: `[]`
- `AST_BAD_NAMES`: `[]`
- `AST_BAD_OPS`: exact integer `// 2` and `%` only.
- Zero cheating, zero tautologies. (Trivial comment nit: `verify.py:259` `# NO? ... -> YES`.)
