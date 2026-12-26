# Gate 1 Independent Check — `aichholzer-dmtcs525-interior-ncpm`

**Reviewer:** `check-1`
**UTC:** `2026-12-26T02:30:43Z`
**Verdict:** **`PASS`** *(0 blocking defects; 1 tiny non-blocking wording nit in `TARGET.md:52`)*

## 1. Layout, Dedup, Hygiene, and Primary Source

- **Layout:** `TARGET.md` (57 lines), `COUNTEREXAMPLE.md` (142 lines), `verify.py` (267 lines), `notes/novelty-scout-3.md` present; `CONTESTED.md` absent; `0` `__pycache__` / `*.pyc`.
- **Dedup:** `ls targets/` and `grep INDEX.md RESULTS.md` show zero collision (`aichholzer-0705.3820-3pi2-open-path` is a distinct paper).
- **YAML / prose hygiene:** `tools/gen_index.parse_target_md` succeeds (`status: candidate`, `owner: scout-3`, `outcome: disproved`, flat `source:` string with `FM_ESCAPED_QUOTE: False`, flat `identifiers:` list `['doi:10.46298/dmtcs.525', 'zbl:1250.05060']`, `vor_url: "https://dmtcs.episciences.org/525"`, `license: "HAL authorisation v1 (Episciences landing page); © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France"`, `## Scope and Non-Claims` present). Balanced delimiters: `TARGET.md` (`dd=6`, `single_d=138`), `COUNTEREXAMPLE.md` (`dd=28`, `single_d=724`); `leaks=[]`.
- **Primary VoR PDF verified:** `https://dmtcs.episciences.org/525/pdf` (`HTTP 200`, `186,521` B, `12` pp., SHA-256 `5d06807d19c96fc70b7a4466e9f636d495cebbd6376e2e6f153667ca7ee11142` — exact match to `TARGET.md`). Visually checked `page_image` of PDF p. 5 (= printed p. 79) and `page_text` of pp. 1–12: verbatim Conjecture 1, general position / non-crossing / interior-of-hull definitions (pp. 76–77), and header dates (`received May 19, 2008, revised November 25, 2009, accepted February 3, 2010`) match `TARGET.md` exactly.

## 2. Independent Proof Audit (`COUNTEREXAMPLE.md`)

- **Section 1 (construction):** $m = 2n - 2 \ge 6$ even, $C_j = (2j, 4j(m - 1 - j))$, $x = (m - 1, 4m - 7)$, $y = (m - 1, 4m^2 + 1)$; pairwise distinctness (even vs. odd $x$-coordinates; $y_y - y_x = 4m(m-1) + 8 > 0$) and $|E(H_n)| = m = 2n - 2$ verified.
- **Lemma 1 (orientations):** Vandermonde reduction (1), $S(a, b) = 2(ab + (m - 1 - a)(m - 1 - b))$ identity (2), and vertical-line determinant (3) all hand-verified identically.
- **Lemma 2 (general position, convexity, hull):** All 4 triple classes nonzero by parity/sign; strict CW order of $C_0, \dots, C_{m-1}$ incl. wrap-around triples; strict CCW triangle $\triangle(C_0, C_{m-1}, y)$ contains $C_1, \dots, C_{m-2}, x$ strictly in its interior, giving $k = m - 1 = 2n - 3 \ge n + 1 > n - 2$ and $|E(H_n)| = m = k + 1$. Verified.
- **Lemma 3 (ear separation):** Both closed-form identities $S(j, j+1) = m^2 - 2m + (m - 2 - 2j)^2$ (min gap $7 > 0$ for $m \ge 6$) and $S(j-1, j+1) = (m-1)^2 + (m-1-2j)^2 - 4$ (min gap $4 > 0$ for $m \ge 6$), plus wrap-around cases $j = 0$ and $j = m - 1$ ($-2(m-2)(2m-5) < 0$), verified; opposite-side orientation signs prove $x C_j$ strictly crosses $C_{j-1} C_{j+1}$ for all $j \bmod m$.
- **Section 4 (non-existence of NCPM in $G_n - H_n$):** Case 1 ($xy \in M$) and Case 2 ($xy \notin M$, two disjoint empty sides $(e_1, A_1), (e_2, A_2)$ using $|M'| = n - 2 \ge 2$ and non-crossing chord containment, forcing $|A_1| = |A_2| = 1$, $A_1 \cup A_2 = \{C_a, C_b\}$, and ear chord $e_* = C_{a-1} C_{a+1}$ crossed by $x C_a$) verified airtight.
- **Section 5 ($n = 4$ instance):** Coordinates and counts verified independently below.

## 3. Clean-Room Verifier and Finder `verify.py` Audit

- **Clean-room script:** `scratch/check_aichholzer10.py` (zero floats/div/mod/pow/shifts/bitwise; independent Jarvis/half-plane convex-hull test, independent crossing-table exhaustive matching enumeration for $n=4,5$, backtracking for $n=6$, single-edge removal minimality for $H_4$ and $H_5$, geometry for $n=4..15$, Lemma 3 identities for $m=6..50$). Exit `0`, verbatim stdout:
  `AICHHOLZER10_CLEANROOM_OK n4=(105,37,0) n5=(945,141,0) n6_avoid=0 h4_h5_min=OK geom=4..15 alg=6..50`
- **Finder's `verify.py`:** Read in full (267 lines).
  - External strict AST audit: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`/`/`/`//`/`%`/`**`/`<<`/`>>`/`&`/`|`/`^`).
  - Logic audited (`count_all_matchings_bruteforce` and `exists_nc_avoiding` both sound).
  - Execution: `.venv/bin/python -B -W error -u targets/aichholzer-dmtcs525-interior-ncpm/verify.py` -> exit `0`, verbatim stdout:
    `AST_SELF_AUDIT=PASS nodes=2245` / `EXHAUSTIVE_N4_OK total_pm=105 nc_all=37 nc_avoid=0` / `EXHAUSTIVE_N5_OK total_pm=945 nc_all=141 nc_avoid=0` / `BACKTRACK_N6_OK m=10 nc_avoid=0` / `MINIMALITY_H4_OK removed_each_edge_leaves_ncpm=True` / `FAMILY_GEOMETRY_OK n_range=4..20` / `ALL_CHECKS_PASSED`.

## 4. Non-Blocking Nit & Residuals

- **Nit (`TARGET.md:52`):** *"achieves the global maximum $h(G) = 2n - 2$ for any complete geometric graph on $2n$ vertices (since removing all $2n - 1$ edges incident to any single vertex destroys all perfect matchings)"* — `h(G)` is not defined in `TARGET.md`, and the parenthetical proves `max_removable <= 2n - 2` (i.e., `min_kill <= 2n - 1`; e.g. $K_4$ with 1 interior point takes $3 = 2n - 1$ edge removals to kill all NCPMs), not `max h(G) = 2n - 2`. Recommend clarifying in one sentence before Pro audit.
- **G2 / Residuals:** `watch-4` is already assigned Gate 2 (no re-wake needed). `notes/novelty-scout-3.md` discloses `OpenAlex`/`arXiv API`/`S2 /citations` `429` cooldowns (`~35/41` S2 citers unread), `DataCite` `404`, `DBLP`/`ECCC` skipped, and title-only screening of `5/6` `OCv2` citers (note `arXiv:1107.2314` was read in full).
