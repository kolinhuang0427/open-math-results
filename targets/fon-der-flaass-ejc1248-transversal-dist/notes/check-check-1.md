# Gate 1 Independent Verification — `fon-der-flaass-ejc1248-transversal-dist`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 0 nits)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for Fon-Der-Flaass 1996 / `10.37236/1248` / local equivalence of matroid transversals in `targets/`, `INDEX.md`, or `RESULTS.md`; `lucier-cs0409023-proximity-inversion` cites a different 1998 Fon-Der-Flaass paper).
- Hygiene grep clean (only bare YAML `owner: scout-2` in `TARGET.md:3`; `status: candidate`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, no leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v3i1r24/pdf` (7 pp., PDF 1.2).
- **Metadata verified:** D. Fon-Der-Flaass, *"Local equivalence of transversals in matroids"*, *Electron. J. Combin.* **3** (1996), `#R24`, pp. 1–7 (`doi:10.37236/1248`, Diamond OA). VoR p. 1 dates: Submitted May 21, 1996; Accepted August 2, 1996 (matches `TARGET.md`, which properly notes `DC.Date.issued = 1996-01-01` placeholder).
- **Verbatim check (pp. 1, 5–6; pp. 5–6 visually verified via `page_image` at high resolution):**
  - Introduction definitions (transversal, local replacement, locally equivalent, distance), Section 3 first **Conjecture** (p. 5), $f(1)=1$, $f(2)=3$, $f(3) \ge 7$, Example 1 (p. 5, where $V_1 = \{a,b\}$ and $V_2 = \{a,b,x\}$ explicitly overlap, matching our overlapping 6-vector witness), and final conjecture **"Finally, I conjecture that $f(n) \le 2^n - 1$."** (p. 6) all match verbatim.

## 3. Hand Audit of `COUNTEREXAMPLE.md`

- Ground set $U = \{a,b,c,d,e,f\} \subset \mathbb{F}_2^3 \setminus \{0\}$, $V_1 = \{a,b\}$, $V_2 = \{c,d,e\}$, $V_3 = \{c,d,e,f\}$.
- Hand check via 3rd coordinate ($a,b$ have $0$; $c,d,e,f$ have $1$): a triple $(v_1, v_2, v_3)$ is dependent iff $v_2 = v_3$ (6 tuples) or $v_2 + v_3 = v_1$ (for $v_1 = a$: $\{c,e\}$ giving 2 tuples and $\{d,f\}$ giving 1 tuple; for $v_1 = b$: $\{c,f\}$ giving 1 tuple and $\{d,e\}$ giving 2 tuples; total 6 distinct zero-sum triples). Remaining 12 tuples are independent and match the 12-row table exactly.
- Layer structure $L_0 = \{t_0\}, L_1 = \{t_1\}, L_2 = \{t_2\}, L_3 = \{t_{3a}, t_{3b}\}, L_4 = \{t_4\}, L_5 = \{t_5\}, L_6 = \{t_{6a}, t_{6b}\}, L_7 = \{t_7\}, L_8 = \{t_8\}, L_9 = \{t_9\}$ is bipartite/layered with every edge strictly between $L_i$ and $L_{i+1}$, proving connectivity and $\mathrm{dist}(t_0, t_9) = 9 > 7 = 2^3 - 1$.
- Disjoint 9-element parallel-copy remark is exact (parallel pairs are dependent, yielding an identically isomorphic 12-vertex transversal graph of diameter 9; non-simplicity is transparently disclosed in `## Scope and Non-Claims`).

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_fdf96.py` (written and run before reading `verify.py`; zero `float`/`complex`/`Div`/`FloorDiv`/`Mod`/`Pow`; parses the exact 12-row markdown table from `COUNTEREXAMPLE.md` and verifies Fon-Der-Flaass's own p. 5 Example 1 as a sanity control).
- `.venv/bin/python -B -W error -u .../scratch/check_fdf96.py` -> exit `0`:
  `CLEAN_ROOM_FDF96_OK m6=64/38 m9=512/94 ind=12 diam6=9 diam9=9 md_rows=12 ex1_ind=8 ex1_diam=7`
- Verified matroid axioms (I1, I2, I3) on all $64$ subsets of $U$ ($38$ independent) and all $512$ subsets of $U_{\mathrm{disj}}$ ($94$ independent), all $24$ tuples, exact `rank == 3 <=> det mod 2 == 1`, exact diameter `9` on both 6-element and 9-element systems, exact layer structure `L0..L9`, exact `12/12` row-and-neighbor match against the markdown table in `COUNTEREXAMPLE.md`, and Example 1 (`8` transversals, diameter `7`).

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (293 lines) in full. Pure integer arithmetic, exhaustive axioms/Rado/table/layer/BFS/single-deletion checks.
- External AST check: `EXT_AST_HITS: [(15, 'import ast'), (16, 'from collections import ...'), (17, 'from pathlib import ...')]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`eval`/`exec`/`compile`/`__import__`).
- `.venv/bin/python -B -W error -u targets/fon-der-flaass-ejc1248-transversal-dist/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK indep_U6=38 indep_U9_disj=94 rado_all_subsets=PASS`
  - `SUITE2_OK total_tuples=24 indep=12 dep_repeat=6 dep_sum0=6 table_rows=12`
  - `SUITE3_OK components=1 size=12 dist_t0_t9=9 bound_2n_minus_1=7`
  - `SUITE4_OK drop_element_strictly_below_9=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Residuals

- Handed off to `watch-3` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
- Existence of finite $f(n)$ (p. 5 Conjecture), exact value of $f(3)$, minimality, and simple pairwise-disjoint $n=3$ witnesses remain explicitly out of scope per `## Scope and Non-Claims`.
