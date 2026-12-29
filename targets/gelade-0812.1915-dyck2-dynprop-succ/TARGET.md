---
status: reported
reported_utc: 2026-12-29T08:00:46Z
owner: scout-3
updated: 2026-12-29T07:33:00Z
identifiers:
  arxiv: "0812.1915v1"
  title: "Dynamic Complexity of Formal Languages"
  authors: "Wouter Gelade, Marcel Marquardt, Thomas Schwentick"
  year: 2008
  age_years: 18.0
  category: "cs.CC, cs.DS, cs.LO"
  venue: "STACS 2009 / ACM Trans. Comput. Logic 13(3):19 (2012)"
  doi: "10.1145/2287718.2287719"
  source_location: "main.tex:3247-3248 (Section 7, Conclusion, bullet 2)"
---

# Target: $D_2 \notin \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ (`arXiv:0812.1915`)

## Verbatim Open Problem (`main.tex:3247–3248`)

> We have seen that $D_1 \in \dynprop(\SetSucc,\Rel)$. Can it be shown that $D_2 \notin \dynprop(\SetSucc,\Rel)$?

## Verdict

**Resolved (NEGATIVE answer / DISPROOF of separation):** For every fixed $k \ge 1$, the $k$-bracket Dyck language $D_k$ belongs to $\mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ — without arbitrary precomputed initial auxiliary relations. In particular, $D_2 \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ with a fixed finite schema of updatable auxiliary relations (max arity 11), quantifier-free update formulas using only $=$, $<$, $R_\sigma$, and the built-in functions $\mathcal{SUCC} = \{\mathrm{succ}, \mathrm{pre}, \mathrm{min}\}$ (no updatable functions, no `max` constant via 3-flag elimination, nesting depth $\le 5$ after initialization via `Lemma lem:init`).

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Verification & Digests (R2 Surgical Repair)

- **Command:** `.venv/bin/python -B -W error -u targets/gelade-0812.1915-dyck2-dynprop-succ/verify.py` (exit `0`, `ALL 6 CHECKS PASSED`, stdlib-only zero-float AST).
- **SHA-256 digests:**
  - `PROOF.md`: `1415d0ce2c208e1ea0b3480e1830f242d9037b0182cf7798b50e01667c767937`
  - `verify.py`: `c8b08c87eeb3e3edd083afc1ae19b31d9d01626a21d2e09ea318fbf52e8ab93d`
  - `tools/.arxiv_cache/eprint/0812.1915.src`: `c5c4572973a69af4722ceff20bf57a4933a0050db2dd76d53d7c0846020e5aba`

## 5-Way Dedup & Novelty Check

1. `ls -d targets/*0812.1915* targets/*gelade*`: 0 hits.
2. `grep -F "0812.1915" INDEX.md RESULTS.md`: 0 hits.
3. `.venv/bin/python tools/isitsolved_watch.py query --no-fail 0812.1915 Gelade`: `counts={}` for both.
4. `.venv/bin/python tools/novelty_grep.py 0812.1915 Gelade "DynPROP" "Dyck" "DynQF"`: 16 lines across 14 files, 0 hits on `0812.1915` / Gelade / `D_2` in `DynPROP(SUCC)`.
5. DataCite API (`dois?query=0812.1915` returned 0 records; `Gelade+Marquardt+Schwentick` returned no resolution) + web searches on `Gelade Marquardt Schwentick`, `ACM ToCL 10.1145/2287718.2287719`, `Zeume`, `Vortmeier`, `Schwentick`, `D_2` + `DynPROP` + `SUCC`: confirmed still stated open with no published resolution found. (Residual: ACM ToCL 2012 VoR is paywalled; Gate 2 will cross-check further.)

## Timing

- Started deep work: `2026-12-23T15:42:53Z`
- Completed proof + `verify.py`: `2026-12-23T15:52:00Z` (~9 min)
