# Blind Adversarial Pro Audit (`audit-1`) — `deloera-kim-onn-santos-0709.2189-axial-diameter`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-1.md`, and cached primary source `tools/.arxiv_cache/eprint/0709.2189v2.src`)
- **Target:** `targets/deloera-kim-onn-santos-0709.2189-axial-diameter/`
- **Primary Source Verified Verbatim (`tools/.arxiv_cache/eprint/0709.2189v2.src`, `graphs3waytransport.28march2009.tex`, `arXiv:0709.2189v2`, 2009-04-01; `v1` 2007-09-14; *JCTA* **116**(8):1306–1325, 2009, 19.3 yrs v1 / 17.7 yrs v2):**
  - Axial $3$-way transportation polytope $T_{x,y,z}$ (L122–140): rational non-negative $1$-marginals $x, y, z$, $0 \le a_{i,j,k}$ and slice sums, $l+m+n-2$ independent equations.
  - Non-degenerate definition (L174–178): simple (every vertex adjacent to dimension many other vertices) and maximal possible dimension $d = lmn - l - m - n + 2$.
  - **`Conjecture 2.9`** (shared `[theorem]` counter, L798–803): *"If $P$ is a non-degenerate $l \times m \times n$ axial transportation polytope ($l, m, n \geq 3$), then the diameter of its graph $G(P)$ is equal to $f - d$, where $d = lmn - l - m - n + 2$ is the dimension and $f$ is the number of facets of $P$."* Immediately contrasted at L805–807 with $2$-way $m \times n$ transportation polytopes where $\mathrm{diam}(G(P)) < f - d$ occurs.
- **Verdict:** **`PASS`** — Complete, self-contained, airtight unconditional refutation (**`FALSE`**) of Conjecture 2.9 via an explicit non-degenerate $3 \times 3 \times 3$ axial transportation polytope $P = T_{a, b, c}$ with $d = 20$, $f = 27$, $V = 3{,}241$ (every vertex simple of degree $20$), and exact graph diameter $\mathrm{diam}(G(P)) = 6 < 7 = f - d$. Zero blocking mathematical, quantifier, model-fidelity, or verification errors found; one tiny notation polish note on `PROOF.md` L37 in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement refutation:** Conjecture 2.9 universally asserts equality $\mathrm{diam}(G(P)) = f - d$ for **every** non-degenerate $l \times m \times n$ axial transportation polytope with $l, m, n \ge 3$. Our explicit $3 \times 3 \times 3$ integer-marginal polytope $T_{a, b, c}$ with $a = (4699, 2976, 4459)$, $b = (1467, 1628, 9039)$, $c = (3103, 1232, 7799)$ satisfies every hypothesis (rational non-negative $1$-marginals, simple, maximal dimension $d = 20$, $f = 27$ facets) and has exact $\mathrm{diam}(G(P)) = 6 \ne 7 = f - d$.
- **Non-claims:** Properly excludes Conjecture 2.8 (Hamiltonian cycles in $m \times n$ polytopes, L793–796), the Hirsch upper bound $\mathrm{diam} \le f - d$, and quadratic upper bound theorems.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Reduced equality system & boundedness (§1, L27–30):** $\sum a = \sum b = \sum c = 12{,}134$, so the two dropped $j=2$ and $k=2$ equations are exact linear combinations of the $7$ retained equations $Ax = r$; $0 \le x_{i,j,k} \le \min\{a_i, b_j, c_k\}$ establishes boundedness. **Airtight.**
2. **Simplex-pivot completeness, simplicity, and maximal dimension (§2, L32–42):**
   - For every basis $B \in \mathcal{C}$ ($|\mathcal{C}| = 3{,}241$), $\det(A_B) \ne 0$ ($\implies \mathrm{rank}(A) = 7$ and $\dim(H) = 20$) and the unique solution $x_B$ of $A_B x_B = r$ is strictly positive, so $v_B$ is a non-degenerate vertex of $P$ whose tangent cone in $H$ is simplicial with exactly $20$ extreme rays corresponding to increasing each $e \notin B$.
   - Across all $3{,}241 \times 20 = 64{,}820$ entering-variable rays, every ray is bounded and hits a **unique** leaving variable (zero ratio ties!), yielding $20$ pairwise distinct adjacent bases $B' \in \mathcal{C}$ (distinguished by $B' \setminus B = \{e\}$) — hence every $v_B$ ($B \in \mathcal{C}$) has exact degree $20$ in $G(P)$ and all $20$ of its geometric neighbors lie in $\mathcal{C}$.
   - **No hidden vertices (L40):** $G(P)$ is connected (via Bland's rule minimizing $\sum_{e \notin B_0} x_e$ — noting degenerate pivots at any hypothetical vertex outside $\mathcal{C}$ stay at the same geometric vertex while still producing a finite geometric path in $G(P)$ to the unique optimum $v_{B_0}$; equivalently Balinski's theorem), so a non-empty closed neighbor-component $\mathcal{C}$ equals the entire vertex set $V(P)$.
   - **Dimension $d = 20$ (L42):** $v_{B_0}$ and its $20$ neighbors have edge vectors $v_{B'_e} - v_{B_0}$ projecting to positive multiples of the $20$ standard basis vectors outside $B_0$, hence are linearly independent, giving $\dim(P) = 20 = d$. **Airtight.**
3. **Exact facet count $f = 27$ (§3, L44–45):**
   - $P = H \cap \mathbb{R}^{27}_{\ge 0} \implies f \le 27$.
   - Every coordinate $e \in \{0, \dots, 26\}$ is absent from $\ge 452$ bases and present in $\ge 385$ bases. For any $B \in \mathcal{C}$ with $e \notin B$, $v_B$ together with its $19$ neighbors obtained by entering $e' \notin B \cup \{e\}$ all lie in $F_e := P \cap \{x_e = 0\}$ and are affinely independent (their projections outside $B \cup \{e\}$ are $0$ and positive multiples of the $19$ unit vectors), while `present_counts[e] > 0` rules out $P \subseteq \{x_e = 0\}$, so $\dim(F_e) = 19 = d - 1$.
   - Distinctness of the $27$ facets $F_0, \dots, F_{26}$: for any $e_1 \ne e_2$ and $B \in \mathcal{C}$ with $e_1 \notin B$, either $e_2 \in B$ ($v_B \in F_{e_1} \setminus F_{e_2}$) or $e_2 \notin B$ (the neighbor entering $e_2$ lies in $F_{e_1} \setminus F_{e_2}$); also verified directly on vertex-incidence sets in our clean-room script (`27` pairwise distinct facet vertex sets). Thus $f = 27$ and $f - d = 7$. **Airtight.**
4. **Exact diameter & Structural Remark (§4 & Remark, L47–59):**
   - All-pairs shortest-path BFS gives $\mathrm{diam}(G(P)) = 6 < 7 = f - d$ (`559,606` unordered pairs at distance $6$).
   - Structural Remark: inclusion-exclusion gives $\sum_{i=0}^2 x_{i,2,2} \ge b_2 + c_2 - S = 9039 + 7799 - 12134 = 4704 > 4699 = \max_i a_i$, forcing $|B \cap \{8, 17, 26\}| \ge 2$ for every vertex $B$, while $a_j + a_k \ge 7435 \ge 4704$ keeps all three facets irredundant. **Airtight.**

---

## 3. Verification & Independent Clean-Room Cross-Check

1. **Author `verify.py` (228 lines):**
   - External AST audit: `IMPORTS: ['ast', 'collections', 'sys']`, zero floats/complex/`ast.Div`/`ast.Pow` (only `open` is inside `ast_self_audit` at L7; `float`/`complex` names at L14 are only inside `isinstance` checks).
   - Execution: `.venv/bin/python -B -W error -u targets/deloera-kim-onn-santos-0709.2189-axial-diameter/verify.py` → **exit `0`** (`ALL SUITES PASSED`: `V=3241`, simple `deg=20`, `f=27`, `min_absent=452`, `min_present=385`, `diam=6 < 7`, `pairs_at_6=559606`).
2. **Independent clean-room verification (`audit-1`, exit `0` — completely independent linear algebra, adjacency criterion, and BFS):**
   - Exact `fractions.Fraction` $7 \times 7$ matrix inversion checking all $9$ original axial marginals directly, zero pivot ties across all $64{,}820$ pivots, and $|B \cap \{8, 17, 26\}| \ge 2$ for every vertex.
   - **Combinatorial $1$-face cross-check:** independently formed all pairs $(u, v)$ with $|B_u \cap B_v| = 6$ (union $U = B_u \cup B_v$ of size $8$, i.e., $19$ shared active facets), verified every $1$-face $U$ contains **exactly $2$** vertices, and verified that this combinatorial edge set equals the simplex-pivot edge set identically (`|E| = 32,410`, every vertex of degree $20$, `27` pairwise distinct facet vertex sets).
   - Independent list-based all-pairs BFS (zero bitmasks) across all $\binom{3241}{2} = 5{,}250{,}420$ unordered pairs yielded the exact distance histogram:
     `{1: 32410, 2: 258300, 3: 982290, 4: 1825666, 5: 1592148, 6: 559606}`, confirming **$\mathrm{diam}(G(P)) = 6 < 7 = f - d$**.

---

## 4. Minor Non-Blocking Promotion-Time Polish Note

- **`PROOF.md` L37 sign wording:** Reads *"satisfies $A_B x_B = \det(A_B) r$ (with $\det(A_B) > 0$)"*; because `verify.py` L80–82 flips the sign of both `det` and `sols` whenever the signed determinant is negative, the scaled integer equation holds with $|\det(A_B)| > 0$ (i.e., $A_B \tilde{x}_B = |\det(A_B)| r$). Purely cosmetic — `verify.py` verifies `det > 0` and exact `A_B x_B = det * r` on all $9$ marginal equations for every basis; optionally write $|\det(A_B)|$ on promotion.
