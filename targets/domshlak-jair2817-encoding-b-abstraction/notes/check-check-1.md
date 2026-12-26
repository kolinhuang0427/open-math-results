# Gate 1 Independent Check — `domshlak-jair2817-encoding-b-abstraction` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; spotless zero-float AST; 1 tiny harmless notation slip noted)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (64 lines), `COUNTEREXAMPLE.md` (188 lines), `verify.py` (510 lines), `notes/novelty-scout-1.md` (25 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'domshlak|2817|10632|encoding-b'` and `grep -nE "domshlak|jair\.2817|10632|encoding-b" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-1`, `outcome: disproved`, flat string `source:`, `identifiers:`, `doi:`, `vor_url:`, `vor_pdf_url:`, `license:`, `submitted:`, `published:`, `updated:`; relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)` and `[verify.py](verify.py)`; `## Scope and Non-Claims` present (discloses it does not refute Theorem 4.3 for `(D)` or establish an exponential gap); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://www.jair.org/index.php/jair/article/download/10632/25422` (`409,986` bytes, `55` pp., SHA-256 `7a529159d7ca52f0886782a3561b1f88fac600d6ac5d576a0edc76f2245d4a31`) to `scratch/domshlak09/paper.pdf`.
- **Verified PDF pp. 1, 11–16, 34, 37 (`page_image` on pp. 1, 34, 37; `page_text` on pp. 1, 11–16, 34, 37):**
  - p. 1 (= p. 415): *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*, Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, *JAIR* **36** (2009) 415–469, `Submitted 03/09; published 12/09`, `©2009 AI Access Foundation. All rights reserved.` Matches `TARGET.md`.
  - pp. 425–427: exact definitions of encodings `(A)`, `(B)`, `(C)`, `(D)` and `RC(φ)` (minimum number of resolution steps).
  - p. 430 (`Definition 2.2`): exact definition of variable domain abstraction (`p, p'` persistently mutex, `({p, p'} ∩ del(a)) ⊆ pre(a)`).
  - pp. 448, 451 (`Section 4.1`): verbatim quotes match `TARGET.md:27, 31–33` word-for-word.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **§1 Construction (`P_k`, `σ_k`, `k ≥ 3`):** `8 + 6k` facts, `6k + 7` actions, `add(a) ∩ del(a) = ∅`, `del(a) ⊆ {h_1, h_2}`. Distinct `w_{u,i}` preconditions ensure zero duplicate actions, unchanged delete lists, and unchanged direct action interferences across all `3(k - 1)` sequential single-pair steps `ξ_{u,i}`. Exact.
- **Lemma 1 (Planning graph fixpoint & Def. 2.2 validity):** Fixpoint reached by layer `3`, `(p_{u,0}, p_{u,i})` persistently mutex for all `t ≥ 1` at every intermediate task, `U_1 × U_2` non-mutex for all `t ≥ 1`, and goals pairwise non-mutex for all `t ≥ 2`. *(Tiny notation slip: `COUNTEREXAMPLE.md:45` defines `U_1(t)` and then writes `U_1`, harmless since the set is independent of `t ≥ 1`.)* Exact.
- **Lemma 2 (`n = 3 > b = 2`):** Valid 3-step parallel plan `⟨{a_{1,0}^σ, b_2}, {c_{1,0}^σ, d_2}, {win}⟩` (sequential length `5`); no length-`≤ 2` plan follows from Proposition 2's refutation of `φ_B^{σ_k}` at `b = 2`. Exact.
- **Lemma 3 (DAG counting):** `2R = ∑in(v) = ∑out(v) ≥ s + R - 1 ⇒ R ≥ s - 1`, and `S` pairwise-disjoint essential bundles force `s ≥ S`, so `RC(φ) ≥ S - 1`. Exact.
- **Proposition 1 (`RC(φ_B), RC(φ_D) ≥ 3k^2 + 2`):** All `3` goal singletons and `3k^2` branch-pair bundles (`6` clauses in `φ_B`, `5` in `φ_D`) are exact falsified sets and pairwise disjoint. Exact.
- **Proposition 2 (`RC(φ_B^{σ_k}), RC(φ_D^{σ_k}) ≤ 3k + 18`):** All Phase 1 (`3k + 6` steps) and Phase 2 (`12` steps) input clauses belong to both `φ_B^{σ_k}` and `φ_D^{σ_k}` (zero action mutexes used), ending in `□`. Tree-like unfolding has exact size `10k + 38 = O(k)`. At `k = 3`: `29 > 27`. Exact.
- **Corollary (Refutation of `(**)`):** Same `3k^2 + 3` assignments restricted to action variables yield pairwise-disjoint `1`-clause and `2`-clause bundles in `φ_A^{σ_k}`, proving `RC(φ_A^{σ_k}) ≥ 3k^2 + 2 > 3k + 18 ≥ RC(φ_B^{σ_k})`. Exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_domshlak09.py`, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  CLEAN_ROOM_DOMSHLAK09_OK k=3,4,5,6,8
  ```
  *(Rebuilds `P_k`, verifies every single Definition 2.2 abstraction step at the layer-3 fixpoint, builds exact `φ_A^{σ_k}, φ_B, φ_D, φ_B^{σ_k}, φ_D^{σ_k}`, checks all `3k^2 + 3` exact falsified bundles and pairwise disjointness, and executes every step of the `(3k + 18)`-step resolution refutation.)*
- **External strict AST audit** on `targets/domshlak-jair2817-encoding-b-abstraction/verify.py` (510 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`LShift`/`RShift`/`divmod`/`pow`/`round`):
  ```
  EXT_AST_HITS: [('Import', 36, ['ast']), ('Import', 37, ['sys'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  K_2_OK LB=14 DAG_ABS=24 TREE_ABS=58 |cl_B|=601 |cl_Bs|=457 |cl_As|=323
  K_3_OK LB=29 DAG_ABS=27 TREE_ABS=68 |cl_B|=1192 |cl_Bs|=787 |cl_As|=584
  K_4_OK LB=50 DAG_ABS=30 TREE_ABS=78 |cl_B|=2008 |cl_Bs|=1225 |cl_As|=935
  K_5_OK LB=77 DAG_ABS=33 TREE_ABS=88 |cl_B|=3049 |cl_Bs|=1771 |cl_As|=1376
  K_7_OK LB=149 DAG_ABS=39 TREE_ABS=108 |cl_B|=5806 |cl_Bs|=3187 |cl_As|=2528
  K_10_OK LB=302 DAG_ABS=48 TREE_ABS=138 |cl_B|=11629 |cl_Bs|=6121 |cl_As|=4931
  ALL_CHECKS_PASSED
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/domshlak-jair2817-encoding-b-abstraction/`.

## 5. Notes for Gate 2
- `watch-2` is already assigned G2 (`#3382`). Check `S2`/non-OA citers for `jair.2817` and the ICAPS 2006 precursor, plus SATPLAN / planning-as-SAT encoding resolution-complexity literature (no `OpenAlex` during cooldown).
