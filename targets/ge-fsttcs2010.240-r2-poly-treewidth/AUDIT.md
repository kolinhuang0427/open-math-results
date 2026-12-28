# Independent Blind Audit (R1): `ge-fsttcs2010.240-r2-poly-treewidth`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/ge-fsttcs2010.240-r2-poly-treewidth/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:22:20Z`
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking editorial nits documented below)
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `2e91efcfee17c7dd98acd0e489c813c59381b6d3fdbb36b19f252fbf400e9bbd`
  - `PROOF.md`: `6e287bb90d055c3a359ec5f567f0ffb9c8f7a587a8eef5d5029e51d39c4eb770`
  - `verify.py`: `a76036fdc60e3ffb633e0b73f2d716462bb36071c4a0ce782e6ea3d12edb1ba7`
- **Primary Sources Audited Directly:**
  - *FSTTCS 2010* LIPIcs VoR PDF: `https://drops.dagstuhl.de/storage/00lipics/lipics-vol008-fsttcs2010/LIPIcs.FSTTCS.2010.240/LIPIcs.FSTTCS.2010.240.pdf` (`11` pp., `494,527` B, SHA-256 `8dec72fe14719b9c3dce4b254bf226172797a240702571962cc04eede0273fe4`).
  - `arXiv:0911.4732v4` source tarball (`https://arxiv.org/e-print/0911.4732v4`, SHA-256 `26971054047b164564f9bdd1358f8512f90a17cca6dcde6cd084f605b513e98b`, `polynomialbis.tex`).

---

## 1. Primary-Source Statement & Definition Fidelity

Directly read all 11 pages of the *FSTTCS 2010* VoR PDF (pp. 240–250):
- **Question 4 (Section 6 *Conclusions*, p. 249, verbatim):**
  > *"Is the exact evaluation of the polynomial easy for bounded tree-width graphs?"*
- **Definitions (§1–§2, pp. 240–241; §4, p. 246):**
  - $R_2(G; q, \mu) = \sum_{S \subseteq E} q^{\operatorname{rk}_2(S)} \mu^{|S|}$ where $\operatorname{rk}_2(S)$ is the $\mathbb{F}_2$-rank of the adjacency matrix of $(V, S)$ (Definition 1, eq. (2), pp. 240–241).
  - For bipartite $G = (U \cup W, E)$, $R'_2(G; \lambda, \mu) = \sum_{S \subseteq E} \lambda^{\operatorname{rk}_2(S)} \mu^{|S|}$ where $\operatorname{rk}_2(S)$ is the $\mathbb{F}_2$-rank of the bipartite adjacency matrix of $(U \cup W, S)$, with $R_2(G; \lambda, \mu) = R'_2(G; \lambda^2, \mu)$ (eqs. (3)–(4), p. 241).
  - Tree-width $\operatorname{tw}(G)$ defined via tree decompositions $(T, \{U_h\}_{h \in V_T})$ of width $\max_{h \in V_T} |U_h| - 1$ (§4, p. 246).
- **Exact match:** `TARGET.md` and `PROOF.md` match the primary source verbatim.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md` §§1–4)

### §1. Bordered Block-Matrix Rank Normal Form
- **Definition 1 & Lemma 1 (Unique canonical representative):** Independently verified both existence/algorithm ($M_1 = M - B_C M[P_C, :]$ zeroes rows $P_C$, then $M_0 = M_1 - M_1[:, P_R] B_R$ zeroes cols $P_R$ while preserving $M_0[P_C, :] = 0$ since $M_1[P_C, P_R] = 0$, with $M_0 - M \in \mathcal{N}(V_R, V_C)$) and uniqueness (the 4-block elimination over $(P_C, \bar{P}_C) \times (P_R, \bar{P}_R)$ forces $X[\bar{P}_C, \bar{P}_R] = B'_C Y_1[P_C, :] B'_R - B'_C Y_1[P_C, :] B'_R = 0$ over any field $\mathbb{F}$). Runtime $O(|B_1||B_2|(|B_1| + |B_2|))$ is exact.
- **Lemma 2 (Signature count bound over $\mathbb{F}_2$):** Independently verified $\binom{m}{d}_2 \le 2^{d(m-d)} / \prod_{j=1}^d (1 - 2^{-j}) \le 4 \cdot 2^{d(m-d)}$ (inductively $\prod_{j=2}^t (1 - 2^{-j}) \ge 1 - \sum_{j=2}^t 2^{-j} > 1/2$, hence $\prod_{j=1}^d (1 - 2^{-j}) > 1/4$ for all $d \ge 0$), and checked the exact algebraic identity $\frac{(a+b)^2}{4} - [x(a-x) + y(b-y) + (a-x)(b-y)] = (y - x - \frac{b-a}{2})^2 + xy \ge 0$ for all $x, y \ge 0$. Yields $|\mathcal{S}(B_1, B_2)| \le 16(a+1)(b+1) 2^{(a+b)^2/4}$, giving $16(k+2)^2 2^{(k+1)^2}$ for $R_2$ ($a = b \le k+1$) and $16(k+2)^2 2^{(k+1)^2/4}$ for bipartite $R'_2$ ($a + b \le k+1$, $(a+1)(b+1) \le (k+2)^2$). Airtight.
- **Definition 2 & Absorption Remark:** Explicitly verified block multiplication showing $L' K R'$ adds $Y_1 B_R + B_C Y_2$ into the boundary block while preserving the block-triangular form ($I_{B_1}, I_{B_2}$ on boundary diagonal, $L_{II}, R_{II}$ unchanged).
- **Lemma 3 (Gauss–Jordan reduction helper):** Independently checked block multiplication for Schur-complement elimination of $(I_{\Delta r}, U; L, H_{22}) \mapsto (I_{\Delta r}, 0; 0, H_{22} - L U)$ followed by RREF/RCE basis reduction of $(R, C)$ and Lemma 1 absorption. Airtight.

### §2–§3. Nice Tree Decomposition & DP Correctness (Invariant $\star$)
- **Nice TD with edge introduction:** Placing each edge $e = \{u, v\}$ at exactly one `IntroduceEdge` node guarantees $E_{t_1} \cap E_{t_2} = \emptyset$ and $E_t = E_{t_1} \sqcup E_{t_2}$ at every Join node, so $A_{BB}^{(1)} + A_{BB}^{(2)}$ adds disjoint edge sets without cancellation (and handles self-loops / parallel edges toggled mod 2 as remarked).
- **All 5 transitions verified by structural induction:**
  1. `Leaf`: trivial base case.
  2. `IntroduceVertex(v)`: zero-padding $V'_R, V'_C, M'_0$ at coordinate $v$ preserves RREF/RCE canonicality, is injective on $\mathcal{S}_{t'}$, and extends $(L, R)$ cleanly.
  3. `IntroduceEdge(e)`: $L \begin{pmatrix} 0 & 0 \\ 0 & \Delta_e \end{pmatrix} R = \begin{pmatrix} 0 & 0 \\ 0 & \Delta_e \end{pmatrix}$ by block-triangularity with $I_{B_1}, I_{B_2}$, so Lemma 1 absorption yields a valid reduction; disjointness of $S_0$ and $S_0 \sqcup \{e\}$ preserves the partition even if $\sigma'' = \sigma'$.
  4. `ForgetVertex(v)`: checked all three cases ($R_2$, $R'_2$ with $v \in U$, $R'_2$ with $v \in W$), block-triangularity of $(L', R')$ when $\{v\}$ moves from boundary into $I_t$ (top-left $2 \times 2$ block has invertible diagonal blocks $L'_{II}, I_{\{v\}}$), zero-block $s_R, s_C$ invariance, and $\Delta r \in \{0, 1, 2\}$ (resp. $\{0, 1\}$).
  5. `Join`: checked all 9 blocks of $L A_t(S_1 \sqcup S_2) R$ explicitly; the $(3,3)$ block sums to $M_{0,1} + M_{0,2}$ identically, permuting the two $I_{r_j}$ blocks gives $I_{r_1 + r_2}$, row/column reduction merges $V_{R,1} + V_{R,2}$ and $V_{C,1} + V_{C,2}$, Lemma 1 canonicalizes $M_{0,1} + M_{0,2}$, and $T_{t_1}[\sigma_1] \cdot T_{t_2}[\sigma_2]$ matches $(r_1 + r_2, |S_1| + |S_2|)$ bijectively.
- **Root conclusion:** $B_{1, r_{\mathcal{T}}} = B_{2, r_{\mathcal{T}}} = \emptyset$ forces $r_{r_{\mathcal{T}}}(S) = \operatorname{rk}_2(A(S))$, yielding exact $R_2(G; q, \mu)$ and $R'_2(G; \lambda, \mu)$.

### §4. Complexity & Rational Evaluation
- Confirmed $N = O(k n + m)$ nodes, $m \le (k+1)n$ for simple graphs of treewidth $\le k$, coefficient bound $0 \le c_{r,s} \le \binom{m}{s} \le 2^m$ ($\le m+1$ bits), Kronecker + fast integer multiplication $\tilde{O}(n m^2)$ bit-ops per bivariate product, overall FPT bounds $2^{2(k+1)^2 + o(k^2)} \operatorname{poly}(n, m)$ for $R_2$ and $2^{(k+1)^2/2 + o(k^2)} \operatorname{poly}(n, m)$ for $R'_2$ (plus Bodlaender's $2^{O(k^3)} n$ when TD is not given), and polynomial-time exact rational evaluation via $b_1^n b_2^m R_2(G; a_1/b_1, a_2/b_2) \in \mathbb{Z}$.

---

## 3. Exact Computational Verification (`verify.py` & Independent Stress Test)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:22:20Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/ge-fsttcs2010.240-r2-poly-treewidth/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  LEMMA1_CANON_OK
  LEMMA2_COUNTS_OK S(2,2)=67
  LEMMA3_AND_JOIN_OK trials=250
  END_TO_END_OK named=17 random=20 max_tw=3
  AST_CLEAN_OK
  ALL_CHECKS_PASSED
  ```

### Independent AST, Logic, and Additional Stress Audit
- **Independent AST audit:** `nodes=10222`, `imports=['ast', 'itertools', 'math', 'random']`, `binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Pow', 'RShift', 'Sub']`, `augops=['Add', 'BitOr', 'BitXor', 'Mult']`, `unops=['Not', 'USub']`, `floats=[]`, zero `/` or `//`, zero `eval`/`exec`/`compile`/`__import__`/`float`/`complex`; exact integer `math.comb` and `divmod` with `assert rem == 0`.
- **Code logic audit:** Verified `gauss_jordan_reduce_f2` (including pivot-column invariance argument), `canon_matrix_f2`, `dp_r2` across all 5 node types, and all 17 named + 20 random graphs against brute-force $2^{|E|}$ evaluation (including FSTTCS p. 241 tables, Lemma 2 matchings, Lemma 3 perfect matchings, eq. (4), Theorem 4 `#BIS`, Remark `R_2(-1, 1) = 2^{|E|}`, and exact rational points).
- **Independent stress test:** Tested `dp_r2` vs `brute_r2`/`brute_r2_prime` on 3 extra structures: (1) 3-way branching width-3 Join of glued $K_4$'s (`7` vertices, `13` edges, non-bipartite), (2) disconnected bipartite graph with two $K_{2,3}$ components + an isolated vertex via Join (`11` vertices, `12` edges, `tw=2`, incl. `#BIS` & eq. (4)), and (3) multigraph with parallel edges toggled mod 2 (`4` vertices, `7` edges). All 3 matched brute force identically (`INDEP_STRESS_OK`).

---

## 4. Non-Blocking Minor Editorial Nits

1. **N1 (Local symbol reuse — `PROOF.md` L109):** Inside Lemma 3's proof, $P_R \in \mathrm{GL}_{p-\Delta r}(\mathbb{F})$ and $P_C \in \mathrm{GL}_{q-\Delta r}(\mathbb{F})$ denote invertible change-of-basis matrices, locally reusing the symbols $P_R, P_C$ from Definition 1 (pivot index sets). Unambiguous in context.
2. **N2 (Parenthetical schoolbook complexity — `PROOF.md` L198):** The main Kronecker + fast integer multiplication bound $\tilde{O}(n m^2)$ bit-operations (and Theorem 1's bound) is exact; pure schoolbook multiplication of $O(n^2 m^2)$ pairs of $O(m)$-bit coefficients is $O(n^2 m^4)$ bit-ops (or $\tilde{O}(n^2 m^3)$ using schoolbook polynomial multiplication with fast integer multiplication) rather than $O(n^2 m^3)$.
3. **N3 (Parenthetical alternative rational DP scaling — `PROOF.md` L202):** The main rational evaluation $b_1^n b_2^m R_2(G; a_1/b_1, a_2/b_2)$ is exact; in the parenthetical alternative DP remark, scaling by $b_1^{|I_t|} b_2^{|E_t|}$ (forgotten vertices $|I_t| = |I_{t_1}| + |I_{t_2}|$ with $r_t(S) \le |I_t|$) avoids dividing out an extra $b_1^{|X_t|}$ factor at Join nodes relative to $b_1^{|V_t|}$.

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Theorem 1 and its proof in `PROOF.md` settle Question 4 of Ge & Štefankovič (*FSTTCS 2010*, p. 249) affirmatively: both $R_2(G; q, \mu)$ and bipartite $R'_2(G; \lambda, \mu)$ are exactly computable in FPT time parameterized by tree-width (hence polynomial time for bounded tree-width). Ready for fresh Gate 3 novelty audit (`@watch-2`, disjoint from G2 `watch-3`).
