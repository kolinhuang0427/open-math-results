# Gate 1 Independent Verification — `cooper-jair3598-crossfree-size2-poly`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects, 0 nits)
- **Date:** 2026-12-25
- **Files present:** `TARGET.md` (59 lines), `PROOF.md` (257 lines), `verify.py` (1355 lines), `notes/novelty-audit-2.md` (42 lines). No `CONTESTED.md`, no `__pycache__`/`*.pyc`.

## Primary Source & Verbatim Check

- **Paper:** Martin C. Cooper and Stanislav Živný, *Tractable Triangles and Cross-Free Convexity in Discrete Optimisation*, *Journal of Artificial Intelligence Research* **44** (2012), pp. 455–490, `doi:10.1613/jair.3598`, diamond OA (`©2012 AI Access Foundation. All rights reserved.`).
- **Downloaded OA VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10771/25721` (`HTTP 200`, `329,624` bytes, 36 pages, SHA-256 `04152fe9ce1e42127d961fefb6168a17b39790171b26bf25870da941745a660d`, matching `TARGET.md` and `notes/novelty-audit-2.md`).
- **Pages visually/textually verified:**
  - Page 1 / p. 455 (`page_image`, `medium`): title, authors, venue/volume/pages, `Submitted 1/12; published 7/12`, copyright notice.
  - Pages 4–5 / pp. 458–459 (`page_text`): §§2.1–2.2 valuation structure $\overline{\mathbb{Q}}_+ = \mathbb{Q}_+ \cup \{\infty\}$ and VCSP definitions.
  - Pages 21–22 / pp. 475–476 (`page_text`): §4.1 cross-free definition, Definition 4.1 (`s_i` distinct variables), Theorem 4.5.
  - Pages 27–28 / pp. 481–482 (`page_image`, `medium`): §4.3 explicit input / recognition intractability, §4.4 Theorems 4.10 & 4.11, Proposition 4.12, verbatim open problem quote on p. 482.
  - Pages 31–32 / pp. 485–486 (`page_image`, `medium`): Theorem 4.21, Example 4.22 (exact sets $A_1,\dots,A_4$ on $\{x,y,z,w\}$ over $\{0,1,2\}$), §5 verbatim open problem quote on p. 486.
- **Drift:** None. Working restatement matches the verbatim primary source; extension from $\overline{\mathbb{Q}}_+$ to signed $\overline{\mathbb{Q}}$ is cleanly stated.

## Mathematical Hand-Audit

- **Lemma 1** (small-universe $N \le 3$ vs. pairwise-disjoint distinct size-$2$ sets for $N \ge 4$): exact; converse (laminar $\Rightarrow$ cross-free) exact.
- **Lemma 2** ($O(r + N)$ cross-free check, duplicate merging, same-variable $s_e = 1$ absorption, worklist propagation eliminating Cases 1–3 and leaving Cases 4, 5, 6, 7, 8a, 8b): all $2^3 = 8$ infinity patterns exhausted; every deletion triggers at most one re-enqueue; total work $O(r + N)$; exact objective equivalence preserved.
- **Lemma 3** (simple $U$-covering matching graph $H$): all 6 gadget truth tables verified algebraically for every $(y_u, y_v) \in \{0,1\}^2$ and arbitrary signed $(h_u, h_v)$, including non-monotone `OR` ($c_2 < c_1$, enforced by $w_e \in U_e$), `EQ` ($p_e, q_e \in U_e$), `Convex` ($\Delta_e \ge 0$), and `Strictly Concave` ($\Delta_e < 0$). Simplicity and size bounds $|V(H)| \le n + \lfloor 3N/2 \rfloor \le \lfloor 5N/2 \rfloor$, $|O| \le \lfloor 3N/2 \rfloor$, $|E(H)| \le 2N$ exact.
- **Lemma 4** (doubled graph $\widetilde{H}$ with $0$-weight cross-edges on $O$): simplicity, even $|V(\widetilde{H})| \le 5N$, $|E(\widetilde{H})| \le \lfloor 11N/2 \rfloor$, $\mathrm{OPT}_{\mathrm{PM}}(\widetilde{H}) = 2\,\mathrm{OPT}_U(H)$, exact restriction decoding, and non-negative weight shift remark all exact.
- **Theorems 1 & 2** (strongly polynomial $O(r + N^2 \log N)$ via Gabow 1990 / Edmonds 1965, polynomial bit-complexity via common denominator, complete dichotomy table): exact.
- **§7.1 Example 4.22 & §7.2 Petersen blossom certificate:** Example 4.22 arithmetic ($K' = 41$, $w(M^*) = -40$, $\mathrm{OPT} = 1$, $\mathbf{x}^* = (2,1,0,1)$) and Petersen pure-integer Edmonds primal-dual dual ($2$ odd-$15$ blossoms, $z = 4$, dual objective $-78 = w(\widetilde{M}^*)$, half-integral 2-matching objective $-86$, strict LP gap $8$) verified exact.

## Clean-Room Independent Verification (Zero-Float)

Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_cooper12.py` (derived fresh from `PROOF.md`, run with `.venv/bin/python -B -W error -u`, exit `0`):
- `LEMMA1_OK`
- `LEMMA3_GADGETS_OK states=504`
- `EX422_OK opt=1 K'=41 w(M*)=-40 x*=(2, 1, 0, 1)`
- `EDGE_CASES_OK`
- `RANDOM_STRESS_OK total=200 finite=113 inf=87 doubled_pm=61`
- `CLEAN_ROOM_COOPER12_OK`

## Finder `verify.py` Audit & Run

- **Read in full:** lines 1–1355.
- **External AST audit:** `IMPORTS: ['__future__', 'ast', 'itertools', 'pathlib']`, `EXT_AST_HITS: []` (zero float/complex/Decimal/Fraction/Div/FloorDiv/Mod/Pow/eval/exec/compile/`__import__`/pow/round/divmod).
- **Execution:** `.venv/bin/python -B -W error -u targets/cooper-jair3598-crossfree-size2-poly/verify.py` (exit `0`):
  - `SUITE0 PASS: AST audit clean (imports allowlisted, zero float/div/mod/pow/eval)`
  - `SUITE1 PASS: all 6 gadget families verified across 22 cost triples x 7 unary pairs (616 truth-table states exact)`
  - `SUITE2 PASS: Cooper-Zivny Example 4.22 (6 profiles + full H_tilde DP) and 12 boundary/edge cases verified exactly`
  - `SUITE3 PASS: 300/300 random cross-free non-convex instances exact (finite=193, inf=107, full_H_tilde_DP=128, strictly_concave_pairs=194)`
  - `SUITE4 PASS: Petersen 3-regular domain-3 ALL-6 instance exact (bf=44 across 59049 assignments [feas=700], H_tilde MWPM=-78 == blossom dual=-78 with 2 odd-15 blossoms z=4, strict 2-matching LP gap=8)`
  - `SUITE5 PASS: all 4 negative/mutation controls caught expected failures`
  - `ALL VERIFICATION SUITES PASSED`

## Hygiene & Dedup

- Dedup clean across `targets/`, `INDEX.md`, `RESULTS.md` (matches on `cross-free` are unrelated Steiner Triple Systems `gyarfas-1509.05527-cross-free-sts`; `3598` hits are unrelated IDs/numbers).
- Hygiene grep clean (sole `owner:` hit is `TARGET.md:4:owner: audit-2`; no `429`/quota/rate-limit leaks or `## Literature Check`).
- `0` `__pycache__` / `*.pyc` files.

## Gate 2 Handoff

- Routed to `watch-2` for Gate 2 novelty check (no OpenAlex calls — daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; inspect closed-access citers noted in `notes/novelty-audit-2.md` §4 plus GitHub/preprint/LTS/Palomar/Hexagon deltas).
