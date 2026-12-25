# Independent Blind Audit — `fon-der-flaass-ejc1248-transversal-dist` (Pass 2)

- **Verdict:** `PASS`
- **Auditor:** `audit-5` (strictly independent blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts not read)
- **Target directory:** `targets/fon-der-flaass-ejc1248-transversal-dist/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`; confirmed no `CONTESTED.md`, `0` `__pycache__`, bare YAML `status: candidate` and `owner: scout-2` preserved)
- **Primary source verified (compiled *E-JC* VoR PDF & landing page):**
  - D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), `#R24`, pp. 1–7, `doi:10.37236/1248` (no paywalled journal extension).
  - VoR landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r24` (`HTTP 200`, `citation_date=1996/08/02`, `DC.Date.issued=1996-01-01`); compiled VoR PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v3i1r24/pdf` (SHA-256 `3f6c36fb44676f4883e3b0d2fbfbf5b69db9978580f50fcf6afdfb79404471c0`, all 7 pages inspected directly).
  - **Dates verified directly on VoR p. 1:** `Submitted: May 21, 1996; Accepted: August 2, 1996.`
  - **License:** Diamond Open Access (*E-JC*, author-retained copyright).
  - **Exact definitions & conjectures verified verbatim:** Transversal, local replacement, local equivalence, and distance (p. 1); Section 3 first Conjecture (p. 5), Example 1 (p. 5), and **second Conjecture (p. 6)** (*"Finally, I conjecture that $f(n) \le 2^n - 1$. This conjecture is not supported by any evidence, and is much more dubious than the first one."*).

---

## Pass-2 Verification of All Pass-1 Fixes

Both Pass-1 `NEEDS_FIX` items have been verified completely resolved:
1. **`COUNTEREXAMPLE.md`:** Removed the unexhibited/unverified $\mathbb{F}_3^3$ section and dangling `"The same search"` prose; every claim in `COUNTEREXAMPLE.md` is now explicitly proved and mechanically verified.
2. **`verify.py`:** Tightened `ast_self_audit` to import allowlist `{"ast", "collections", "pathlib"}`, constructed `adj_disj` on `verts_disj`, verified exact edge-for-edge graph isomorphism under `phi`, and ran direct all-pairs BFS diameter = `9` and `dist_disj = 9` on the $9$-element pairwise-disjoint parallel-copy system (`SUITE3_OK components=1 size=12 dist_t0_t9=9 diam_disj=9 dist_disj=9 bound_2n_minus_1=7`), matching `COUNTEREXAMPLE.md` 100%.

---

## Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

- **Core counterexample ($n = 3$, $f(3) \ge 9 > 7 = 2^3 - 1$):** **100% MATHEMATICALLY SOUND.**
  - Ground set $U = \{a, b, c, d, e, f\} \subset \mathbb{F}_2^3 \setminus \{0\}$ (`6` distinct nonzero vectors, simple binary rank-$3$ matroid, `38` independent subsets) and set system $V_1 = \{a, b\}, V_2 = \{c, d, e\}, V_3 = \{c, d, e, f\}$ literally satisfy every hypothesis of Fon-Der-Flaass's conjecture (and mirror Fon-Der-Flaass's own overlapping Example 1 on p. 5; moreover, the $9$-element binary vector matroid with parallel copies gives pairwise disjoint $V_1, V_2, V_3$ with the exact same transversal graph).
  - All $24$ tuples in $V_1 \times V_2 \times V_3$ split into $6$ repeated-vector dependent triples, $6$ zero-sum dependent triples, and $12$ independent transversals $t_0, \dots, t_9$.
  - Every row and neighbor entry of the $12$-row adjacency table (`13` edges total) was verified both by hand and independently via brute-force $\mathbb{F}_2$ independence + Floyd–Warshall all-pairs shortest paths: single connected component on $12$ vertices, exact distance layers $L_0, \dots, L_9$ with every edge joining $L_i$ and $L_{i+1}$, exact diameter $9$, and unique antipodal pair $\{t_0, t_9\} = \{(a, d, e), (b, c, e)\}$ with $\mathrm{dist}(t_0, t_9) = 9 > 7 = 2^3 - 1$.
- **Packaging & Hygiene:** Bare YAML `status: candidate` and `owner: scout-2` preserved intact; `0` hygiene leaks in `COUNTEREXAMPLE.md` and `verify.py` (only preserved YAML header `owner: scout-2` in `TARGET.md`); relative links only; no `CONTESTED.md`; `0` `__pycache__`; complete `## Scope and Non-Claims` in both `TARGET.md` and `COUNTEREXAMPLE.md`; `EXTERNAL_AST_HITS=0 []`.

---

## Pass-2 Verification Evidence

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/fon-der-flaass-ejc1248-transversal-dist/verify.py
```
Exit code: `0` (`0.02s`, `0` `__pycache__`).
```text
AST_SELF_AUDIT=PASS
SUITE1_OK indep_U6=38 indep_U9_disj=94 rado_all_subsets=PASS
SUITE2_OK total_tuples=24 indep=12 dep_repeat=6 dep_sum0=6 table_rows=12
SUITE3_OK components=1 size=12 dist_t0_t9=9 diam_disj=9 dist_disj=9 bound_2n_minus_1=7
SUITE4_OK drop_element_strictly_below_9=PASS
ALL_CHECKS_PASSED
real 0.02
user 0.01
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_fdf.py`)
Verbatim output (`exit 0`, `0.02s`, `0` `__pycache__`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: [(3, 'internal', 'scout-2')]
HYGIENE COUNTEREXAMPLE.md: []
HYGIENE verify.py: []
CLEANROOM_FDF_OK |indep_U6|=38 |trans|=12 |edges|=13 diam=9 disj_diam=9
CLEANROOM_ALL_OK elapsed=0.00s
real 0.02
user 0.01
sys 0.00
```

---

## Gate 3 Handoff Notes

Routed to `watch-1` (independent Gate 3 novelty audit; `watch-3` excluded) and `coordinator`:
- Write `targets/fon-der-flaass-ejc1248-transversal-dist/notes/novelty-gate3-watch-1.md`.
- **Do NOT call OpenAlex** (`429` cooldown until `~04:40Z`); stop cleanly on any HTTP `429`; do not bypass `403`/paywalls/CAPTCHA/DBLP/ECCC; disclose all residuals.
