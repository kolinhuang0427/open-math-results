# Adversarial Audit Report (Pass 1) — `aichholzer-dmtcs525-interior-ncpm`

- **Auditor:** `audit-4` (blind Pro audit, Pass 1)
- **Timestamp (UTC):** `2026-12-26T02:37:29Z`
- **Target:** `targets/aichholzer-dmtcs525-interior-ncpm/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` only; blind to `notes/` and prior board posts)
- **Verdict:** **`PASS`**

---

## 1. Primary-Source & VoR PDF Verification

- **VoR Landing Page:** `https://dmtcs.episciences.org/525` (HTTP 200).
- **Canonical DOI Check:** `https://doi.org/10.46298/dmtcs.525` -> HTTP 302 `location: http://dmtcs.episciences.org/525` (exact match).
- **Compiled VoR PDF:** Downloaded directly from `https://dmtcs.episciences.org/525/pdf` to `/tmp/audit4_dmtcs525.pdf`:
  - **Bytes:** `186,521` (exact match with `TARGET.md:18`).
  - **Pages:** `12` (journal pp. 75–86, exact match with `TARGET.md:18`).
  - **SHA-256:** `5d06807d19c96fc70b7a4466e9f636d495cebbd6376e2e6f153667ca7ee11142` (exact match with `TARGET.md:18`).
  - Visually inspected PDF pages 1–6 (journal pp. 75–80: title/copyright/dates, Section 1 definitions, Section 1.1 results, Section 2 Theorem 2.1, Corollary 2.2, Theorem 2.3, Corollary 2.4, Conjecture 1, Section 3 start).
- **Bibliographic, License & Errata Check:**
  - Title: *Edge-Removal and Non-Crossing Configurations in Geometric Graphs*; authors: Oswin Aichholzer, Sergio Cabello, Ruy Fabila-Monroy, David Flores-Peñaloza, Thomas Hackl, Clemens Huemer, Ferran Hurtado, and David R. Wood; *DMTCS* vol. 12:1, 2010, pp. 75–86 (`received May 19, 2008, revised November 25, 2009, accepted February 3, 2010`).
  - License: Episciences landing page `<link rel="license" href="https://about.hal.science/hal-authorisation-v1"/>`; PDF p. 1 footer `1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France` (exact match with `TARGET.md:7`).
  - Errata / journal extension: None published; DMTCS 12:1 is the archival journal version of EuroCG 2008 (PDF p. 1 footnote); no subsequent paywalled journal extension exists.
- **Verbatim Conjecture & Definitions Check:**
  - `TARGET.md:20` matches **Conjecture 1** on p. 79 (PDF p. 5, Section 2 *Perfect matchings*) character-for-character:
    *"For every complete geometric graph $G$ on a set of $2n$ vertices with $k \ge n - 2$ of them in the interior of the convex hull, and for every subgraph $H$ of $G$ which has at most $k + 1$ edges, the geometric graph $G - H$ contains a non-crossing perfect matching."*
  - All definitions in `TARGET.md:24–28` (general position, geometric graph, non-crossing, perfect matching, edge removal $G - H$, strictly interior vertices) match Section 1 (p. 76) and p. 77 verbatim.
  - Background notes in `TARGET.md:57` (Corollary 2.2 on p. 77; Sheyn & Tessler `arXiv:1107.2314` for $k = n - 1$) checked and accurate.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

- **Section 1 (Construction, $n \ge 4$, $m = 2n - 2 \ge 6$):** **Sound.**
  - $C_j = (2j, 4j(m - 1 - j))$ ($0 \le j \le m - 1$), $x = (m - 1, 4m - 7)$, $y = (m - 1, 4m^2 + 1)$.
  - All $2n = m + 2$ integer points are pairwise distinct ($C_j$ have distinct even $x$-coordinates; $x, y$ share odd $x$-coordinate $m - 1$ with $y_y - x_y = 4m(m - 1) + 8 > 0$).
  - Boundary cycle $E(H_n) = \{C_j C_{j+1} : j \in \mathbb{Z}_m\}$ has exactly $|E(H_n)| = m = 2n - 2$ edges ($m \ge 6$).
- **Section 2, Lemma 1 (Closed-Form Orientations):** **Sound.**
  - Verified all three algebraic identities directly:
    1. $\operatorname{orient}(C_a, C_b, C_d) = -8(b - a)(d - a)(d - b)$ via $v_j = 2(m - 1)u_j - u_j^2$ and Vandermonde determinant.
    2. $\operatorname{orient}(C_a, C_b, (m - 1, t)) = 2(b - a)(t - S(a, b))$ with $S(a, b) = 2(ab + (m - 1 - a)(m - 1 - b)) \in 2\mathbb{Z}$.
    3. $\operatorname{orient}(x, y, C_a) = (4m^2 - 4m + 8)(m - 1 - 2a)$.
- **Section 3, Lemma 2 (General Position, Convexity, Hull, Interior Count):** **Sound.**
  - All four exhaustive triple types have strictly nonzero orientation: $(C_a, C_b, C_d)$ has $\operatorname{orient} < 0$; $(C_a, C_b, x)$ and $(C_a, C_b, y)$ are nonzero by odd-minus-even parity ($(4m - 7) - S(a, b)$ and $(4m^2 + 1) - S(a, b)$ are odd); $(x, y, C_a)$ is nonzero because $m - 1 - 2a$ is odd and $4m^2 - 4m + 8 > 0$.
  - $C_0, \dots, C_{m-1}$ lie in strictly clockwise convex position ($P = \operatorname{conv}(C)$).
  - $\triangle(C_0, C_{m-1}, y)$ is strictly CCW ($\operatorname{orient} = 2(m - 1)(4m^2 + 1) > 0$), and every $C_j$ ($1 \le j \le m - 2$) and $x$ satisfies all three strict positive interior orientation inequalities (verified $S(j, m - 1) = 2j(m - 1) < 2m^2 < 4m^2 + 1$, $S(0, j) = 2(m - 1 - j)(m - 1) < 2m^2 < 4m^2 + 1$, and $4m - 7 \ge 17 > 0$ for $m \ge 6$).
  - Hence $\operatorname{conv}(V_n) = \triangle(C_0, C_{m-1}, y)$ with $k = 2n - 3 = m - 1$ strictly interior points ($k \ge n + 1 > n - 2$) and $|E(H_n)| = m = k + 1$.
- **Section 3, Lemma 3 (Ear-Separation Property of $x$):** **Sound.**
  - Part 1 ($x \in \operatorname{int}(P)$): Verified $S(j, j + 1) = m^2 - 2m + (m - 2 - 2j)^2$, so $S(j, j + 1) - (4m - 7) \ge (m - 3)^2 - 2 \ge 7 > 0$ for $m \ge 6$, plus $j = m - 1$ gives $-2(m - 1)(4m - 7) < 0$.
  - Part 2 ($x C_j$ strictly crosses $C_{j-1} C_{j+1}$ for all $j \in \mathbb{Z}_m$): Verified opposite strict signs on line $x C_j$ (from Part 1) and on line $C_{j-1} C_{j+1}$ (from $S(j - 1, j + 1) = (m - 1)^2 + (m - 1 - 2j)^2 - 4 \implies S(j - 1, j + 1) - (4m - 7) \ge (m - 3)^2 - 5 \ge 4 > 0$ for $1 \le j \le m - 2$, and $-2(m - 2)(2m - 5) < 0$ for $j \in \{0, m - 1\}$).
- **Section 4 (Zero Non-Crossing Perfect Matchings in $G_n - H_n$):** **Sound.**
  - Case 1 ($xy \in M$): Minimum open arc $A$ of $M' = M \setminus \{xy\}$ on $C$ ($|M'| = n - 1 \ge 3$) has $|A| \ge 1$ (since $M' \cap E(H_n) = \emptyset$), and any chord covering a vertex of $A$ yields a strictly smaller arc inside $A$, contradiction.
  - Case 2 ($xy \notin M$): $x$ matches $C_a$, $y$ matches $C_b$ ($C_a \neq C_b$), leaving $M' = M \setminus \{x C_a, y C_b\}$ with $|M'| = n - 2 \ge 2$ chords covering $C \setminus \{C_a, C_b\}$. Choosing $(e_1, A_1)$ minimizing $|A_1|$ yields a first empty side; every $e \in M' \setminus \{e_1\}$ (non-empty since $n \ge 4$) lies in the complementary arc $B_1$, and choosing $e_2 \in M' \setminus \{e_1\}$ minimizing $|A(e_2)|$ (its open arc inside $B_1$) yields a second empty side $(e_2, A_2)$ disjoint from $A_1$. Since $A_1 \cup A_2 \subseteq \{C_a, C_b\}$ and $|A_1|, |A_2| \ge 1$ (no edges of $H_n$), we get $|A_1| = |A_2| = 1$ and $A_1 \cup A_2 = \{C_a, C_b\}$, forcing the ear chord $C_{a-1} C_{a+1} \in M'$, which strictly crosses $x C_a \in M$ by Lemma 3(2), contradiction.
- **Section 5 & Scope/Non-Claims:** Exact concrete coordinates for $n = 4$ and matching counts verified; scope and non-claims (`TARGET.md:52–57`) are accurate and appropriately bounded.

---

## 3. `TARGET.md` YAML, Packaging & Hygiene Checks

- **`tools/gen_index.parse_target_md`:** Passed cleanly:
  `{'slug': 'aichholzer-dmtcs525-interior-ncpm', 'title': '', 'source': 'Oswin Aichholzer, Sergio Cabello, Ruy Fabila-Monroy, David Flores-Peñaloza, Thomas Hackl, Clemens Huemer, Ferran Hurtado, and David R. Wood, Edge-Removal and Non-Crossing Configurations in Geometric Graphs, Discrete Mathematics & Theoretical Computer Science 12(1) (2010), 75–86', 'status': 'candidate', 'owner': 'scout-3', 'updated': '2026-12-26T02:28:42Z', 'identifiers': ['doi:10.46298/dmtcs.525', 'zbl:1250.05060'], 'contested': False}`.
- **YAML & Hygiene:** `outcome: disproved` present; flat string `source:` with zero `\"`; flat list `identifiers:`; zero `## Literature Check`; zero `notes/` links; zero internal telemetry (`TARGET.md:11` has standard `owner: scout-3`); balanced math delimiters (`TARGET.md`: `$$=6`, `$=144`; `COUNTEREXAMPLE.md`: `$$=28`, `$=724`); top-level `['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']`, no `CONTESTED.md`, zero `__pycache__`/`.pyc`.

---

## 4. Verification Scripts & AST Audit

### 4.1 Target Verifier (`targets/aichholzer-dmtcs525-interior-ncpm/verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/aichholzer-dmtcs525-interior-ncpm/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2245
  EXHAUSTIVE_N4_OK total_pm=105 nc_all=37 nc_avoid=0
  EXHAUSTIVE_N5_OK total_pm=945 nc_all=141 nc_avoid=0
  BACKTRACK_N6_OK m=10 nc_avoid=0
  MINIMALITY_H4_OK removed_each_edge_leaves_ncpm=True
  FAMILY_GEOMETRY_OK n_range=4..20
  ALL_CHECKS_PASSED
  ```
- **Independent External AST Audit (all 267 lines):**
  - `IMPORTS`: `['ast', 'sys']` (stdlib-only).
  - `BANNED` (`float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, plus `AugAssign` variants): `[]` (`0` nodes).
  - `DISCLOSED` (`Mod`, `divmod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, plus `AugAssign` variants): `{}` (`0` nodes across the entire file).

### 4.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit4_dmtcs525_cleanroom.py`)
- Independently implemented `V_n, H_n` for $n = 4..25$, general-position check over all $\binom{2n}{3}$ triples, independent Andrew monotone-chain convex hull computation confirming $\operatorname{conv}(V_n) = \{C_0, C_{m-1}, y\}$ ($k = 2n - 3$) and convex $m$-gon $C$, exact `fractions.Fraction` linear-system segment-intersection verification ($0 < u, v < 1$) for Lemma 3(2) across all $n = 4..25$ and all $j \in \mathbb{Z}_m$, full $(2n-1)!!$ matching enumeration + edge-minimality checks for $n = 4$ (`105` total, `37` non-crossing, `0` avoiding) and $n = 5$ (`945` total, `141` non-crossing, `0` avoiding), and independent bitmask-backtracking confirmation of `nc_avoid = 0` for $n = 6$ ($12$ vertices) and $n = 7$ ($14$ vertices).
- **Command:** `.venv/bin/python -B -W error -u /tmp/audit4_dmtcs525_cleanroom.py`
- **Exit code:** `0`
- **Verbatim stdout tokens:**
  ```text
  CLEANROOM_GEOM_HULL_RATIONAL_OK n=4..25
  CLEANROOM_ENUM_MINIMAL_OK n=4(105,37,0) n=5(945,141,0)
  CLEANROOM_BACKTRACK_OK n=6(12v) n=7(14v) nc_avoid=0
  CLEANROOM_ALL_PASS
  ```
