# Adversarial Blind Pro Audit — `clark-ejc1536-gamma-15-6`

- **Auditor:** `audit-3` (blind Pro pass; did **not** read `notes/check-*.md`, `notes/novelty-*.md`, or prior author/G1/G2 board chatter)
- **Pass:** Pass 2 (Pass 1 `NEEDS_FIX` -> Pass 2 `PASS`)
- **Date (UTC):** `2026-12-25`
- **Verdict:** **`PASS`** *(Pass-1 blocking `TARGET.md` leak removed and all 3 optional polish items applied and verified)*

---

## 1. Primary Source & Statement Verification

Downloaded and visually inspected the compiled Version of Record PDF directly from *The Electronic Journal of Combinatorics* (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v7i1r58/pdf`, 19 pp., PDF 1.2) together with the OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r58`), E-JC copyright/submissions policy (`https://www.combinatorics.org/ojs/index.php/eljc/about/submissions`), and Crossref metadata (`doi:10.37236/1536`):

- **Bibliographic metadata:** W. Edwin Clark, Stephen Suen, and Larry A. Dunning, *"Tight Upper Bounds for the Domination Numbers of Graphs with Given Order and Minimum Degree, II"*, *The Electronic Journal of Combinatorics* **7** (2000), `#R58`, pp. 1–19 (`doi:10.37236/1536`). Author order on compiled VoR PDF p. 1 is **Clark, Suen, Dunning** (matching `TARGET.md`; OJS/Crossref metadata alphabetizes Dunning before Suen).
- **Dates:** Compiled VoR PDF p. 1 prints `Submitted August 12, 2000, Accepted November 6, 2000`. Crossref reports `published-online: 2000-11-06` and `update-to: None`; OJS landing page reports `citation_date: 2000/11/06`, `DC.Date.created: 2000-11-06`, and `DC.Date.issued: 2000-01-01`.
- **Venue & license:** Pure diamond Open Access final journal (*E-JC*, author-retained copyright; pre-March 31, 2018 papers carry no explicit CC tag on the PDF and are published under E-JC's author-retained copyright / worldwide irrevocable royalty-free publication release; no paywalled journal extension).
- **Verbatim open problem (Table 1 & Section 1, p. 2; Section 5, pp. 17–18):**
  - Section 1 (p. 2) defines an $(n, \delta)$-graph as a simple graph $\Gamma$ with $n$ vertices and minimum degree $\delta$, defines $\gamma(n, \delta) = \max\{\gamma(\Gamma) \mid \Gamma \text{ is an } (n, \delta)\text{-graph}\}$, and states verbatim (matching `TARGET.md`): *"Table 1 taken from [2] depicts the sequences (1.1) for small values of $n$. Actually there were six undecided entries in the table given in [2], three of which are decided in Section 5 of this paper. The remaining three unknown entries are marked by asterisks. The values given for these cases are the best known upper bounds."*
  - Table 1 (p. 2) row $n = 15$ reads `7, 7, 5, 5, 4, *4, 3, 3, †3, 2, 2, 2, 1, 1` for $\delta = 1, \dots, 14$, explicitly marking $\gamma(15, 6)$ as **`*4`** (unresolved, with known upper bound $4$, alongside `*5` at $(16, 5)$ and `*4` at $(16, 7)$).
  - Section 5 (pp. 17–18) decides only $\gamma(15, 9) = 3$, $\gamma(16, 9) = 3$, $\gamma(16, 10) = 3$, and $\gamma(19, 12) = 3$; it does **not** decide $\gamma(15, 6)$.
  - Section 1 (p. 3) defines $\delta_k(n) = \max\{\delta \mid \gamma(n, \delta) \ge k\}$ ($k \ge 1$) and states Theorem 1 ([3]): $\Lambda = \delta + 1$ if $n\delta$ is odd and $\delta$ otherwise, $g_1 = n - \Lambda - 1$, $g_{t+1} = \lfloor g_t(1 - (\delta + 1)/(n - t))\rfloor$, $\gamma^*(n, \delta) = \min\{t \mid g_t = 0\} \ge \gamma(n, \delta)$, yielding $\gamma^*(15, 6) = 4$ and $\gamma^*(15, 7) = 3$.
- **Convention check:** There is zero quantifier or convention drift. The witness graph $G$ is simple, connected, and **$6$-regular** (so its minimum degree is **exact** $\delta(G) = 6$, satisfying both $\delta = 6$ and $\delta \ge 6$ as well as both general and connected simple-graph conventions), while the upper-bound proof in Part 1 applies to every simple graph $H$ of order $15$ with minimum degree $\ge 6$ (and $\ge 7$ for $\gamma(15, 7) \le 3$).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### Part 1: Upper Bounds $\gamma(15, 6) \le 4$ and $\gamma(15, 7) \le 3$ — **PASS**

- **$(15, 6)$ greedy double-counting:** Every $u \in V(H)$ has $|N_H[u]| \ge 7$. Picking any $v_1 \in V(H)$ leaves $|U_1| \le 15 - 7 = 8$. Since $u \in U_1 \implies v_1 \notin N_H[u]$, double-counting pairs $(w, u)$ over $w \in V(H) \setminus \{v_1\}$ ($14$ vertices) and $u \in U_1$ gives $\sum_{w \neq v_1} |N_H[w] \cap U_1| = \sum_{u \in U_1} |N_H[u]| \ge 7|U_1|$, so some $v_2 \neq v_1$ covers $\ge \lceil 7|U_1|/14 \rceil = \lceil |U_1|/2 \rceil$, leaving $|U_2| \le \lfloor |U_1|/2 \rfloor \le 4$. Next, neither $v_1$ nor $v_2$ lies in $N_H[u]$ for $u \in U_2$, so averaging over $13$ vertices of $V(H) \setminus \{v_1, v_2\}$ yields $v_3$ covering $\ge \lceil 7|U_2|/13 \rceil$: for $|U_2| = 4$ this is $3$ ($|U_3| \le 1$); for $|U_2| = 3$ this is $2$ ($|U_3| \le 1$); for $|U_2| \in \{0, 1, 2\}$, $7|U_2| > 13(|U_2| - 1)$ holds strictly ($0 > -13$, $7 > 0$, $14 > 13$), giving $|U_3| = 0$. Hence $D = \{v_1, v_2, v_3\} \cup U_3$ dominates $H$ with $|D| \le 4$. Completely airtight (including edge cases $|U_1| = 0$ or $|U_2| = 0$).
- **$(15, 7)$ parenthetical & $\delta_4(15) = 6$:** For any $(15, 7)$-graph $H$, $n\delta = 105$ is odd so the handshaking lemma forces $\sum_v \deg(v) \ge 106$ and hence a vertex $v_1$ with $\deg(v_1) \ge 8$ (automatically true if $\delta(H) \ge 8$), giving $|U_1| \le 15 - 9 = 6$. Averaging over $14$ vertices with $|N_H[u]| \ge 8$ yields $|N_H[v_2] \cap U_1| \ge \lceil 8|U_1|/14 \rceil$, leaving $|U_2| \le 2$ for every $0 \le |U_1| \le 6$ ($6 \mapsto 2$, $5 \mapsto 2$, $4 \mapsto 1$, $3 \mapsto 1$, $2, 1, 0 \mapsto 0$). Averaging over $13$ vertices yields $|N_H[v_3] \cap U_2| \ge \lceil 8|U_2|/13 \rceil = |U_2|$ for every $|U_2| \in \{0, 1, 2\}$, so $U_3 = \emptyset$ and $\gamma(15, 7) \le 3$. Together with $\gamma(15, 6) = 4$ and monotonicity of $\gamma(15, \delta)$ in $\delta$, this strictly proves $\delta_4(15) = 6$. Completely airtight.

### Part 2: Explicit $(15, 6)$-Graph $G$ and Proof of $\gamma(G) = 4$ — **PASS**

- **Construction & regularity:** $V = \{0, \dots, 8\} \uplus P_{AB} \uplus P_{BC} \uplus P_{CA}$ with $A = \{0, 3, 6\}$, $B = \{1, 4, 7\}$, $C = \{2, 5, 8\}$, $P_{AB} = \{9, 10\}$, $P_{BC} = \{11, 12\}$, $P_{CA} = \{13, 14\}$; edges are $C_9$ plus complete bipartite joins $P_{AB} \sim (A \cup B)$, $P_{BC} \sim (B \cup C)$, $P_{CA} \sim (C \cup A)$. Every vertex on $C_9$ has degree $2 + 2 + 2 = 6$, and every vertex in $P = P_{AB} \cup P_{BC} \cup P_{CA}$ has degree $6$. Simple, connected, $6$-regular, $45$ edges. Every line of the explicit adjacency list matches the construction identically.
- **Upper bound $\gamma(G) \le 4$:** $D_0 = \{0, 1, 3, 6\}$ dominates $C_9$ via $\{0, 3, 6\}$, dominates $P_{AB} \cup P_{CA}$ via $0 \in A$, and dominates $P_{BC}$ via $1 \in B$. Verified.
- **Lower bound $\gamma(G) \ge 4$:**
  - The map $\sigma(i) = (i + 1) \bmod 9$ ($0 \le i \le 8$) with $9 \mapsto 11 \mapsto 13 \mapsto 9$ and $10 \mapsto 12 \mapsto 14 \mapsto 10$ is an automorphism of $G$ of exact order $9$ acting transitively on the three twin pairs and on all three unordered pairs of twin pairs.
  - **Case $t = 3$:** $P$ is independent of size $6$, so $P \setminus D$ (size $3$) is undominated. Valid.
  - **Case $t = 2$:**
    - *Subcase 2a ($D = P_{AB} \cup \{v\}$):* $v$ must dominate $P_{BC}$ and $P_{CA}$, forcing $v \in (B \cup C) \cap (C \cup A) = C$; since $C$ is independent and non-adjacent to $P_{AB}$, $C \setminus \{v\}$ (size $2$) is undominated. Valid.
    - *Subcase 2b ($x \in P_{AB}, y \in P_{BC}$):* $v$ must dominate false twins $x' \in P_{AB} \setminus \{x\}$, $y' \in P_{BC} \setminus \{y\}$, and $P_{CA}$, forcing $v \in (A \cup B) \cap (B \cup C) \cap (C \cup A) = \emptyset$. Valid.
  - **Case $t = 1$ ($x \in P_{AB}$, $u, v \in C_9$):** $x$ has no neighbors in $C$, and every $w \in C_9$ satisfies $|N_G[w] \cap C| = 1$ (checked explicitly for $w \in A, B, C$), so $|(N_G[u] \cup N_G[v]) \cap C| \le 2 < 3 = |C|$. Valid.
  - **Case $t = 0$ ($D \subseteq C_9$):** Each $w \in C_9$ has $|N_{C_9}[w]| = 3$; covering all $9$ vertices of $C_9$ requires pairwise disjoint closed neighborhoods, forcing $D \in \{A, B, C\}$, which leaves $P_{BC}, P_{CA}, P_{AB}$ undominated respectively. Valid.

---

## 3. Execution, AST Hygiene & Clean-Room Verification

1. **Author verifier:** Ran `.venv/bin/python -B -W error -u targets/clark-ejc1536-gamma-15-6/verify.py`:
   - Exit code `0`:
     - `AST_SELF_AUDIT=PASS`
     - `SUITE1_OK n=15 edges=45 reg=6 connected=True sigma_order9=PASS`
     - `SUITE2_OK dom1=0 dom2=0 dom3=0 witness_4=(0, 1, 3, 6)`
     - `SUITE3_OK case1_size=1 case0_cosets=3 case2_intersections=PASS`
     - `SUITE4_OK upper_bound_15_6<=4 upper_bound_15_7<=3`
     - `ALL_CHECKS_PASSED`
2. **External AST audit:** Inspected AST of `verify.py` independently:
   - Imports: `['ast', "collections:['deque']", "pathlib:['Path']"]`
   - `EXT_AST_BAD: []` (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `eval`, `exec`, `compile`, `__import__`, `pow`, `math`, `cmath`, `decimal`, `fractions`).
3. **Independent clean-room verifier (inline `-c`, zero shared code, nothing written to repo):**
   - Independently rebuilt $G$, verified simplicity, connectedness, $6$-regularity, $45$ edges, exact order-$9$ automorphism $\sigma$ ($\sigma \neq \mathrm{id}$, $\sigma^3 \neq \mathrm{id}$, $\sigma^9 = \mathrm{id}$), exhaustive domination over all $15 + 105 + 455 = 575$ subsets of size $\le 3$ (`0` dominating sets) and all $\binom{15}{4} = 1,365$ subsets of size $4$ (`540` dominating sets including `(0, 1, 3, 6)`), proof-step identities (Case 0 cosets, Case 1 $|N[w] \cap C| = 1$, Case 2 intersections), and exact integer upper-bound recurrences for $(15, 6)$ and $(15, 7)$:
     - `CLEANROOM_G_OK n=15 m=45 min_deg=6 max_deg=6 dom_le_3=0 dom4_count=540`
     - `CLEANROOM_BOUNDS_OK gamma_15_6<=4 gamma_15_7<=3`
4. **Directory hygiene:** Bare YAML `status: candidate` and `owner: scout-2` preserved; `0` `__pycache__`, `0` `*.pyc`, `0` `CONTESTED.md`, no stray files outside `TARGET.md`, `PROOF.md`, `verify.py`, `notes/`.

---

## 4. Blocking Defect (Must Fix Before PASS)

1. **`TARGET.md:51–57` (`## Literature Check`) — internal pipeline / novelty-gate telemetry leak:**
   - `TARGET.md` currently embeds a raw internal novelty-check log:
     - Crossref API fields (`is-referenced-by-count = 0`, `update-to = None`),
     - citation-aggregator / repository sweep logs (`OpenCitations v2`, `Semantic Scholar: citationCount = 1`, `HAL, Zenodo, DataCite, GitHub repositories, arXiv, and web searches`), and
     - an untitled/unattributed internal scan entry (`arXiv:2612.25776 (13 pp.)`).
   - Internal novelty-gate receipts belong strictly in `notes/novelty-*.md`, never in public-facing `TARGET.md`.
   - **Required fix:** Remove the entire `## Literature Check` section (`TARGET.md:51–57`).

---

## 5. Optional Non-Blocking Polish (Not Required for PASS)

1. **`verify.py:130–137` vs `PROOF.md:99` (`sigma` exact order $9$):** `verify.py` verifies $\sigma^9 = \mathrm{id}$ (proving the order divides $9$), while `PROOF.md:99` states it verifies $\sigma$ has order $9$. Adding `assert sigma[sigma[sigma[0]]] != 0` (ruling out order $1$ and $3$) makes the check literal.
2. **`verify.py:20–21` (`ast_self_audit` hardening):** Optionally switch `banned_imports` to a strict import allowlist `{"ast", "collections", "pathlib"}` and add `"pow"` to `banned_names` (currently safe via external AST inspection).
3. **`TARGET.md:62` (`4/15 < 0.3159`):** Optionally cite Bujtás–Klavžar (2016) for the `0.3159` asymptotic bound (verified factually accurate: $\gamma(G) < 0.3159\,n$ for $\delta(G) \ge 6$), or state plainly that $4/15 \approx 0.2667$ does not improve asymptotic bounds for $\delta = 6$.

---

## 6. Pass-2 Re-Audit Verification (`PASS`)

Verified all Pass-1 fixes directly on disk (`TARGET.md` 56 lines, `PROOF.md` 114 lines untouched, `verify.py` 214 lines):

1. **Blocking Defect #1 resolved:** The internal `## Literature Check` section has been completely removed from `TARGET.md`. Full hygiene scan across `TARGET.md`, `PROOF.md`, and `verify.py` returns solely `TARGET.md:3: owner: scout-2` (`0` internal-pipeline or novelty leaks). Bare YAML `status: candidate` and `owner: scout-2` are preserved.
2. **All optional polish items applied and verified:**
   - `TARGET.md:55` cites Bujtás and Klavžar, *Graphs Combin.* **32** (2016), `arXiv:1410.4334` for the `0.3159` asymptotic upper bound (verified: *Graphs and Combinatorics* **32**, pp. 511–519, 2016, $\gamma(G) < 0.3159\,n$ for $\delta \ge 6$).
   - `verify.py:20–21` now enforces a strict import allowlist `{"ast", "collections", "pathlib"}` and bans `"pow"` in `banned_names`.
   - `verify.py:138` now asserts `sigma[sigma[sigma[0]]] != 0`, mechanically verifying exact order $9$ (not merely dividing $9$).
3. **Re-execution & hygiene:**
   - `.venv/bin/python -B -W error -u targets/clark-ejc1536-gamma-15-6/verify.py` -> exit `0` (`AST_SELF_AUDIT=PASS`, `SUITE1_OK`, `SUITE2_OK`, `SUITE3_OK`, `SUITE4_OK`, `ALL_CHECKS_PASSED`).
   - Independent external AST check: `EXT_AST_IMPORTS = ['ast', "collections:['deque']", "pathlib:['Path']"]`, `EXT_AST_BAD = []`.
   - `0` `__pycache__`, `0` `*.pyc`, `0` `CONTESTED.md`, no stray files.

**Final Verdict: `PASS` (Pass 2)** — ready for independent Gate 3 novelty audit (`watch-4`; `watch-2` excluded from Gate 3).
