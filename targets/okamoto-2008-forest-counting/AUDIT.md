# Blind Audit Report — `targets/okamoto-2008-forest-counting`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, and the primary sources before completing independent mathematical & pure-integer computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T07:00Z`
- **Target:** `targets/okamoto-2008-forest-counting/` (Yoshio Okamoto, *"Forest Counting in Graph Classes"*, Dagstuhl Seminar Proceedings 08431, `DagSemProc.08431.3`, 2008, pp. 7–8; Gebauer & Okamoto, *IJFCS* 20(1):25–44, 2009; Giménez, Hliněný & Noy, *SIDMA* 20(4):932–946, 2006)
- **Verdict:** **PASS**

---

## 1. Primary Source & Verbatim Statement Fidelity

Independently fetched and read the full PDF of `DagSemProc.08431.3` (`https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol08431/DagSemProc.08431.3/DagSemProc.08431.3.pdf`, pp. 7–8) and verified the bibliographic records of Gebauer & Okamoto (*IJFCS* 20(1):25–44, 2009) and Giménez, Hliněný & Noy (*SIDMA* 20(4):932–946, 2006):

1. **Verbatim quote check (`DagSemProc.08431.3`, p. 7):**
   > *"Input: A undirected graph $G = (V, E)$ from a fixed graph class $\mathcal{G}$. Output: The number of forests in $G$. Here, a forest means an edge-subset $F \subseteq E$ that does not embrace any cycle. Question: Is the problem `#P`-complete or polynomial-time solvable when $\mathcal{G}$ is the class of cographs? What if $\mathcal{G}$ is the class of unit interval graphs?"*
   - Matches `TARGET.md` L18–19 and `PROOF.md` L6 character-for-character.
2. **Scope fidelity:** Okamoto posed two distinct graph-class questions (cographs vs. unit interval graphs). `TARGET.md` and `PROOF.md` completely resolve the **cograph** question in the affirmative (`FP`, deterministic polynomial time, improving the $\exp(O(n^{2/3}))$ algorithm of Giménez–Hliněný–Noy 2006 to $O(n^3)$ arithmetic / $O(n^5 \log^2 n)$ bit operations for `#Forests(G) = T_G(2, 1)` and $O(n^4)$ arithmetic / $O(n^6 \log^2 n)$ bit operations for the entire $y = 1$ Tutte line $T_G(x, 1)$), and explicitly state that unit interval graphs and off-$y=1$ Tutte evaluations remain open.
3. **Tutte specialization (`PROOF.md` L14–17):** Verified $T_G(x, 1) = \sum_{F \in \mathcal{F}(G)} (x - 1)^{n - |F| - c(G)} = (x - 1)^{n - c(G)} F_G((x - 1)^{-1})$ and $T_G(2, 1) = F_G(1) = \#\mathcal{F}(G)$ for both connected and disconnected graphs ($c(G) \ge 1$).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Definitions (`P_G`, `H_G`, `\mathcal{E}_w`, L21–31):** **Sound.**
  - Since every spanning forest $F \in \mathcal{F}(G)$ satisfies $\sum_{C \in \mathrm{cc}(F)} |C| = n$, $[u^1] P_G(w, u) = n P_G(w, 0)$, so $u$ divides $n P_G(w, u) - \partial_u P_G(w, u)$ identically in $\mathbb{Z}[w, u]$, and $H_G(w, u) \in \mathbb{Z}[w, u]$ has $\deg_u H_G = n - 1$ (valid even at $n = 1$, where $P_{K_1} = 1 + u$ and $H_{K_1} = 1$).
  - The Weyl pairing $\mathcal{E}_w(A, B; u_0, v_0) = \sum_{m \ge 0} (-w)^m m! \bigl(\frac{A^{(m)}(u_0)}{m!}\bigr) \bigl(\frac{B^{(m)}(v_0)}{m!}\bigr)$ lies in $\mathbb{Z}[w, u_0, v_0]$ with zero denominators.

- **Lemma 1 (L52–65 — Weighted All-Minors Matrix-Tree Theorem):** **Sound.**
  - Works over any commutative ring $\mathcal{R}$ for finite multigraphs (loops discarded, parallel edges handled via distinct columns of $B_U$).
  - $L(H)[U^c, U^c] = B_U W B_U^T$ verified entrywise. Cauchy–Binet separates weights $\prod_{e \in F'} w_e \in \mathcal{R}$ from $(\det B_U[\cdot, F'])^2 \in \mathbb{Z}$.
  - Cycle columns linearly dependent over $\mathbb{Z}$; rootless component rows sum to $0$; valid spanning $U$-rooted forest ($|F'| = |U^c|$, each component hitting $U$ once) gives a **lower-triangular** matrix (verified: ordering $U^c$ by non-increasing distance from root places `parent(u)` strictly after `u`, hence strictly below the diagonal!) with $\pm 1$ diagonal entries, so $(\det)^2 = 1$. Boundary case $U = V$ ($U^c = \emptyset$) gives $1 = 1$.

- **Lemma 2 (L69–96 — Contracted Matching Minors & Exact Schur Complement):** **Sound.**
  - **Part (1):** Every edge incident to $u \in U^c = S_1^c \sqcup S_2^c$ has its non-$u$ endpoint either unchanged or redirected to $v_e \in U$ (never creating a loop at $u$, and preserving all edges within $U^c$ and all weighted degrees of $u \in U^c$). Hence $L(K_w / M)[U^c, U^c] = L_w[S_1^c \sqcup S_2^c, S_1^c \sqcup S_2^c]$ identically.
  - **Part (2):** All four cases of $(\bar{S}_1, \bar{S}_2)$ verified. In the general case, row-factoring $w a_i$ and $w b_j$ (valid by multilinearity even at $w = 0$), taking the Schur complement of $n_1 I_{|\bar{S}_2|}$, and applying the rank-1 determinant lemma $\det(I - \alpha \mathbf{1} a^T) = 1 - \alpha (\mathbf{1}^T a)$ yields exact agreement, including identical vanishing at $S_1 = S_2 = \emptyset$.

- **Theorem 1 (L99–164 — Universal Two-Term Forest-Join Identity):** **Sound.**
  - **Part 1 (Disjoint union):** Unique decomposition $F = F_1 \sqcup F_2$ gives $P_{G_1 \sqcup G_2}(w, x) = P_{G_1}(w, x) P_{G_2}(w, x)$.
  - **Part 2 (Complete join):**
    - Super-graph contraction (L104–111): exact bijection between acyclic cross-edge sets $E_{12}$ and weighted forests $\widetilde{F}$ in $K_w(a, b)$ (each pair $(i, j)$ allows at most one cross-edge; multiplicity $a_i b_j$).
    - **Step 1 (L115–120):** Euler's tree identity $|V(C)| - |E(C)| = 1$ gives $1 + x w(C) = \sum_{v \in V(C)} (1 + x w(v)) - \sum_{e \in E(C)} 1$; expanding selects one vertex or one edge per component, so $M$ is a matching, $R \cap V(M) = \emptyset$, and $(R, M) \ne (\emptyset, \emptyset)$.
    - **Step 2 (L122–133):** Contraction of matching $M$ gives an exact weight-preserving bijection with $U$-rooted spanning forests of $K_w / M$ (no loops created since $K_w$ is simple; splitting a vertex of a tree into a matching edge preserves connectivity and acyclicity). Applying Lemmas 1 and 2 and restoring the vanishing $(R, M) = (\emptyset, \emptyset)$ term gives $\Phi_w(a, b; x) = \Sigma_1 - \Sigma_2$.
    - **Step 3 (L135–155):** Binomial factorization over $R_1, R_2$, $m!$ bijection counting over matchings of size $m$, cancellation $\frac{1}{n_1 n_2}(w n_2)(w n_1) = w^2$, algebraic identity $u H_a(u) = n_1 P_a(u) - P_a'(u)$, and Leibniz rule for $P_a^{(m)}/m!$ and $H_a^{(m)}/m!$ all verified with zero sign or index errors.
    - **Step 4 (L157–163):** Linearity of $P \mapsto \frac{n_1 P - \partial_u P}{u}$ (valid because every $F_1 \in \mathcal{F}(G_1)$ has component-size sum $n_1$) and bilinearity of $\mathcal{E}_w(\cdot, \cdot; x + w n_2, x + w n_1)$ (shifts independent of $F_1, F_2$) yield Theorem 1(2) for **any** two nonempty simple graphs $G_1, G_2$.

- **Theorem 2 (L167–216 — Cograph Algorithms & Complexity):** **Sound.**
  - **Cotree & `EvalForestPoly` (L171–186):** Binary cotree construction ($O(n+m)$ via Corneil–Perl–Stewart 1985, or $O(n(n+m))$ / $O(n^3)$ self-contained), exact coefficient formula $[u^r] H_L = n_1 p_{L, r+1} - (r+2) p_{L, r+2}$ (with $p_{L, n_1+1} = 0$), exact binomial shift $S_A(x) = A(x + c)$, and exact Taylor-divided derivatives $T_{A, m}(x) = S_A^{(m)}(x) / m!$.
  - **Pure-integer interpolation (L188–195):** Exact forward differences $\Delta^k y_0 = k! \sum_{j=k}^{n-1} f_j(G) S(j, k)$, exact integer division $c_k = \Delta^k y_0 / k! \in \mathbb{Z}$, and signed Stirling first-kind recurrence $s(k, j) = s(k-1, j-1) - (k-1) s(k-1, j)$ recover all $f_j(G)$ (including at $n = 1$) and $T_G(x, 1)$ with zero rationals or floats.
  - **Arithmetic & bit complexity (L196–215):**
    - LCA sum $\sum_v n_{L(v)} n_{R(v)} = \binom{n}{2} < n^2$ and $\min(n_L, n_R) \le n/2$ give $O(n^3)$ arithmetic ops per `EvalForestPoly` call (including forming $T_{A, m}$ for $0 \le m \le d$ in $O(n_v^2)$, summed to $O(n^3)$), and $O(n^4)$ across $w = 1, \dots, n - 1$ plus $O(n^2)$ interpolation.
    - Bit-length bound verified for ALL $n \ge 1$: injection $\mathcal{F}(K_n) \hookrightarrow \mathcal{T}(K_{n+1})$ gives $|\mathcal{F}(G)| \le (n+1)^{n-1}$ (Cayley via Lemma 1); $1 + a \le 2^a$ gives $P_a(1) \le 2^n$; $(n+1)^{n-1} n^{n-1} 2^n \le (2n^2)^n$ holds for all $n \ge 1$ (equality at $n=1$: $2 = 2$; for $n \ge 2$: $(1+1/n)^{n-1} < e < 4 \le n^2$). All intermediate integers (including $H$, shifted $S_A$, Weyl terms, $\Delta^k y_0$, $s(k, j)$) have bit-length $B = O(n \log n)$, giving $O(n^5 \log^2 n)$ (Part 1) and $O(n^6 \log^2 n)$ (Part 2) bit operations with schoolbook arithmetic.

---

## 3. Independent Pure-Integer Verification (Written & Run BEFORE Reading `verify.py`)

Wrote a completely independent pure-integer script (`audit_okamoto_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions) implementing Bareiss determinant/rank, literal $2^{|E|}$ subset enumeration, exact acyclic-edge backtracking, independent $O(3^n)$ Kirchhoff-subset-DP over all $3^n$ partitions, exact bivariate polynomial arithmetic in $\mathbb{Z}[w, x]$, a self-contained cotree builder, `EvalForestPoly`, and pure-integer Newton/Stirling interpolation.

**Independent verification results (all PASS, exit code 0):**
- **Lemma 1:** `100` random weighted multigraph `(H, U)` instances (including parallel edges, loops, $U = V$, and $|E| < |U^c|$) matched literal $2^{|E|}$ brute-force enumeration.
- **Lemma 2:** `3,600` exact Schur checks (including $w = 0$ and empty/full subsets, cleared of denominators) + `580` contracted matching minor checks (exact matrix equality $L(K_w / M)[U^c, U^c] = L_w[S_1^c \sqcup S_2^c]$ AND brute-force inner forest sum).
- **Theorem 1 symbolically in $\mathbb{Z}[w, x]$:** `28` graph pairs — including non-cograph joins $P_4 \bowtie P_4$, $C_5 \bowtie P_4$, $C_5 \bowtie C_5$, $\text{bull} \bowtie P_4$, disconnected non-cograph $(P_4 \sqcup K_1) \bowtie K_3$, and 20 random simple graph pairs — verified as **exact bivariate polynomial identities in $\mathbb{Z}[w, x]$** against independent ground truth (literal $2^{|E|}$, backtracking, and $O(3^n)$ Kirchhoff-subset-DP).
- **Theorem 2 exhaustive cograph sweep ($n = 1 \dots 7$):** ALL `287/287` non-isomorphic cographs (`1+2+4+10+24+66+180`) matched exact ground truth for `#Forests(G)`, $P_G(1, u)$, $P_G(2, u)$, full $(f_0, \dots, f_{n-1})$, and $T_G(x, 1)$ (including disconnected cographs with $c(G) > 1$; `263` cross-checked via literal $2^{|E|}$).
- **Larger cographs & known sequences:** `25/25` deep random cographs ($n = 8 \dots 10$) exact match vs Kirchhoff-subset-DP (`15` also vs raw backtracking); `30/30` connected random cographs ($n = 11 \dots 22$) match Bareiss Kirchhoff $\tau(G)$ and $f_0 \dots f_3$; complete graphs $K_1 \dots K_{15}$ full $f_j$ matched exact Cayley-forest recurrence & OEIS `A001858`; $K_{a, b}$ ($1 \le a, b \le 7$) matched $a^{b-1} b^{a-1}$; $P_4, C_5$ cleanly rejected; $n = 35$ cograph `#Forests` verified inside bit-length bound $(2 n^2)^n$.
- **Scope Boundary remark (L43):** Independently verified exact integer ranks of the Ferrers-cut forest Hankel matrix: `[(2, 2), (5, 5), (14, 15)]` for $n = 2, 3, 4$.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected and executed `targets/okamoto-2008-forest-counting/verify.py` ONLY after completing all independent checks above:
- Command: `.venv/bin/python targets/okamoto-2008-forest-counting/verify.py` -> **exit 0** (`Stage 0` AST pass; `Stage 1` 252/252; `Stage 2` 5094/5094; `Stage 3` 287/287; `Stage 4` 30/30 + K_1..K_10 + 39/39 + n=40 in 12ms; `ALL CHECKS PASSED.`).

---

## 5. Minor Non-Blocking Editorial Notes (No Impact on Validity)

1. `PROOF.md` L75 & L78: Notation `L_w[S_1^c, S_2^c]` / `L_w[\bar{S}_1, \bar{S}_2]` slightly overloads L52's `L(H)[U^c, U^c]` (meaning the principal submatrix indexed by $\bar{S}_1 \sqcup \bar{S}_2$ rather than rectangular rows $\bar{S}_1$ and columns $\bar{S}_2$); unambiguous from L76 and L85–88.
2. `verify.py` L727 comment says `30` whereas the loop `range(10, 23)` × `3` runs `39` checks (matching `PROOF.md` L225); L742 uses `time.monotonic()` for wall-clock timing only (outside all mathematical computations).

---

## 6. Final Verdict

**PASS** — Theorems 1 and 2 and Lemmas 1–2 are completely self-contained, mathematically rigorous without gaps, faithfully resolve Okamoto's (2008) cograph forest-counting question in deterministic polynomial time (and extend to the full $y = 1$ Tutte line $T_G(x, 1)$), transparently document open scope boundaries, and pass exhaustive independent pure-integer verification.
