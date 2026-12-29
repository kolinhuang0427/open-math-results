# Independent Blind Pro Audit — `labai-1512.02507-finite-s-rank`

- **Auditor:** `audit-1` (blind Pro audit; `notes/` and prior author posts unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/labai-1512.02507-finite-s-rank/verify.py`

## Audited Artifacts & Verified SHA-256 Digests

| Artifact | SHA-256 (full) | Short |
|---|---|---|
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/labai-1512.02507-finite-s-rank/TARGET.md) | `ce81ef4335cae5a7488722bbbb35ec8b6631d8502cd67efb8c32b99850b5123c` | `ce81ef43` |
| [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/labai-1512.02507-finite-s-rank/PROOF.md) | `518c6c7bc35ed9baefe662f9bc9301b5a7ab05bca6b1086a2a679cb205cac53f` | `518c6c7b` |
| [`verify.py`](file:///Users/kolin/Documents/open-math/targets/labai-1512.02507-finite-s-rank/verify.py) | `8d906e1b1e761fc11a7b00cf7d40ef15f026503542dd4568697f73cdfbd835ca` | `8d906e1b` |
| `tools/.arxiv_cache/eprint/1512.02507.src` | `354ddfe21528c226fb90b04530f26251f7e1772da12964ddc5cec2a3bf57c541` | `354ddfe2` |

## 1. Primary-Source Fidelity Check

Unpacked `tools/.arxiv_cache/eprint/1512.02507.src` (N. Labai and J. A. Makowsky, *Logics of Finite Hankel Rank*, `arXiv:1512.02507v1`, LNCS **9300**:237–252, 2015) and read `y-qrank.tex`, `y-example.tex`, `y-oproblems.tex`, `y-intro.tex`, `y-fv.tex`, and `y-sclosure.tex`.

- **Verbatim problem statements match:**
  - `y-example.tex:232–236` (Open Problem 1(1)): *"Is every $\tau$-property with finite S-rank definable in $\mathrm{CMSOL}(\tau)$?"*
  - `y-oproblems.tex:20–29` (Open Problem 1(2)): *"Is every $\tau$-property with finite S-rank (finite C-rank) definable in $\mathrm{CMSOL}$?"*
  - `y-oproblems.tex:31–36` (Open Problem 2(1)): *"How many $\tau$-properties are there with finite S-rank (P-rank, C-rank)?"*
- **Exact definition fidelity (`y-qrank.tex:6–11, 99–125`; `y-example.tex:31–78, 150–160`):**
  - Finite relational vocabularies $\sigma, \tau$ (possibly with constant symbols); finite structures only; isomorphism-closed $\tau$-properties.
  - Quantifier-free scalar ($k = 1$) translation scheme $T = (\phi; \phi_1, \dots, \phi_m)$ without redefining equality (`y-qrank.tex:99–108`).
  - Sum-like operation $\Box: \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau)$ = disjoint union (duplicating constant symbols) followed by quantifier-free scalar transduction; connection-like = connection operation (identifying equally named constants / $k$-sum) followed by quantifier-free scalar transduction (`y-qrank.tex:111–125`).
  - Finite S-rank (resp. C-rank) = finite $\mathbb{Z}_2$-rank (called Boolean rank in `y-example.tex:41`) of $H(\Phi, \Box)$ for every sum-like (resp. connection-like) $\Box: \mathrm{Str}(\sigma) \times \mathrm{Str}(\sigma) \to \mathrm{Str}(\tau)$ (`y-example.tex:150–160`), equivalent to finite $\Box$-index (`y-example.tex:72`, Proposition 1). `PROOF.md` proves finiteness simultaneously for Boolean semiring rank, $\mathbb{Z}_2$-rank, $\mathbb{R}$-rank, and $\Box$-index.
- **Completeness (`CHARTER.md` L15):** Refutation of the universal question Open Problem 1 (`y-example.tex:236`) and Open Problem 1(2) (`y-oproblems.tex:27–28`) for both finite S-rank and finite C-rank is complete and unconditional (one counterexample vocabulary $\tau_{\mathrm{graphs}}$ refutes the universal claim with $2^{\aleph_0}$ counterexamples). Open Problem 2(1) is answered cleanly for $\tau = \tau_{\mathrm{graphs}}$ (exact cardinality $2^{\aleph_0}$ for S-rank, C-rank, and their intersection), with non-claims explicitly scoped in `TARGET.md`.

## 2. Independent Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem & Corollaries (`PROOF.md:9–21`):**
  - Distinct sizes $|V(G_{2m})| = 2m$ give pairwise non-isomorphic graphs, so $A \mapsto \Phi_A$ injects $2^{\mathbb{N}_{\ge m_0}}$ into $\tau_{\mathrm{graphs}}$-properties of finite S-rank and finite C-rank. Upper bound $2^{\aleph_0}$ follows from $\aleph_0$ isomorphism types of finite $\tau_{\mathrm{graphs}}$-structures. Since $\mathrm{CMSOL}(\tau_{\mathrm{graphs}})$ has only $\aleph_0$ sentences, $2^{\aleph_0}$ such properties are not $\mathrm{CMSOL}$-definable (and taking undecidable $A$ yields non-computable ones). Sound.
- **Lemma 1 — $K_{2,2}$-Free Bounded-Degree Expanders (`PROOF.md:24–88`):**
  - Model: $d = 48$ independent uniformly random bijections $\pi_1, \dots, \pi_d : L \to R$ ($|L| = |R| = m \ge m_0$), multigraph $H$ on $V = L \sqcup R$.
  - **Hypergeometric tail (1):** For a single bijection $\pi_r$, $\Pr[\pi_r(A_r) \subseteq B] = \prod_{j=0}^{t_r-1} \frac{b-j}{m-j} \le (b/m)^{t_r}$; union bound over $A_r \subseteq A$, greedy decomposition of $\sum X_r \ge T$ into nonnegative $(t_1, \dots, t_d)$ summing to $T$, independence across $r$, and generalized Vandermonde's identity yield $\Pr[\sum_{r=1}^d |\pi_r(A) \cap B| \ge T] \le \binom{da}{T}(b/m)^T$ for all $a, b, T \ge 0$. Sound.
  - **Bad event $\mathcal{E}_1$:** $e_H(S, V \setminus S) = d(a + b) - 2\sum_{r=1}^d |\pi_r(A) \cap B|$. When $b \ge 2a$ (or symmetrically $a \ge 2b$), $e_H(S, V \setminus S) \ge d|b-a| \ge \frac{d}{3}s = 16s \ge 2s$ deterministically (also ruling out $a=0$ or $b=0$). For $1 \le a \le b < 2a$ (factor $2$ by $L \leftrightarrow R$ symmetry), $s/3 < a \le s/2 \le b < 2s/3$, $T = 23s$, $k = 48a - 23s \le s$, $\binom{m}{a}\binom{m}{b} \le (3em/s)^s$, $\binom{da}{T} = \binom{da}{k} \le \binom{24s}{k} \le (24e)^s$ (since $\frac{d}{dx}[x\ln(24es/x)] = \ln(24s/x) > 0$ on $(0, s]$), and $(b/m)^{23s} < (2s/(3m))^{23s}$. Using $e < 3$ and $s/m \le 1$, $72e^2 (2/3)^{23} < 648 \cdot 2^{23}/3^{23} = 5{,}435{,}817{,}984 / 94{,}143{,}178{,}827 < 1/15$, giving $\Pr[\mathcal{E}_1] < 2 \cdot (1/15)/(14/15)^2 = 15/98 < 1/4$. Every algebraic step and integer inequality verified independently.
  - **Bad event $\mathcal{E}_2$:** Any two distinct short cycles ($2$-cycles or $4$-cycles) sharing $\ge 1$ vertex have $|S| = |V(C_1) \cup V(C_2)| \in \{2, \dots, 7\}$, and $C_1 \cap C_2$ is a proper subgraph of a cycle, hence an acyclic forest on $|V(C_1) \cap V(C_2)| \ge 1$ vertices with $\le |V(C_1) \cap V(C_2)| - 1$ edges, giving $e_H(S) \ge |E(C_1) \cup E(C_2)| \ge |S| + 1$. Union bound over $\binom{2m}{s} \le (2m)^s$ subsets of size $s \in \{2, \dots, 7\}$ using (1) gives $\Pr[\mathcal{E}_2] \le \frac{1}{m}\sum_{s=2}^7 2^s d^{s+1} s^{2s+2} = \frac{m_0}{4m} \le \frac{1}{4}$.
  - **Deletion step:** Since $\Pr[\mathcal{E}_1 \cup \mathcal{E}_2] < \frac{1}{2} < 1$, a multigraph $H$ avoiding $\mathcal{E}_1 \cup \mathcal{E}_2$ exists; all its short cycles are pairwise vertex-disjoint. Deleting one edge from each short cycle leaves a simple $K_{2,2}$-free bipartite graph $G_{2m}$ with $47 \le \deg(v) \le 48$ and $e_{G_{2m}}(S, V \setminus S) \ge e_H(S, V \setminus S) - |S| \ge |S|$ for all $|S| \le m$. Sound.
- **Lemma 2 — Finite Rank Under Every Sum-Like and Connection-Like Operation (`PROOF.md:91–156`):**
  - Partitioning $H(\Phi_A, \Box)$ into $|\Delta|^2$ blocks $H_{\delta_A, \delta_B}$ by constant atomic diagrams fixes the equivalence relation $\sim$ on constant symbols and partitions $U_{\mathfrak{U}} = A_0 \sqcup B_0 \sqcup C$ with $|C| \le k$ ($C = \emptyset$ for sum-like). No tuple in any relation of $\mathfrak{U}$ meets both $A_0$ and $B_0$ (for all arities $r(R) \ge 1$). Thus $D_1 = V \cap A_0$ depends only on $(\mathfrak{A}, \delta_B)$, $D_2 = V \cap B_0$ depends only on $(\mathfrak{B}, \delta_A)$, and $|D_C| \le k$.
  - **Claim 1:** If $G = \mathfrak{A} \Box \mathfrak{B} \cong G_{2m}$ with $|D_1|, |D_2| > B = (M+k)\cdot 48$ (WLOG $|D_1| \le |D_2|$, so $|D_1| \le m$), then $|D_1| \le e_G(D_1, D_2) + e_G(D_1, D_C)$, where $e_G(D_1, D_C) \le 48k$. Partitioning $D_1$ into $\le M$ quantifier-free $1$-type classes $T_j$ (over $\sigma$ with parameters $c_1, \dots, c_k$), each $T_j$ has a common neighborhood $N_j \subseteq D_2$; by $K_{2,2}$-freeness and $\Delta(G) \le 48$, either $|N_j| \le 1$ (so $e(T_j, N_j) \le 48$) or $|T_j| \le 1$ (so $e(T_j, N_j) \le 48$), yielding $e_G(D_1, D_2) \le 48M$ and $|D_1| \le B$, contradiction. Works equally well if $\sigma'$ carries side-marker unary predicates or separate relation symbols, and whether $\tau_{\mathrm{graphs}}$ denotes simple undirected or general directed graphs (`PROOF.md:156` Remark).
  - **Claim 2 & Block Factorization:** For fixed $(\delta_A, \delta_B)$, structures $\mathfrak{A}$ with $|D_1| \le B$ are classified up to isomorphism of $\mathfrak{A}[D_1 \cup \mathbf{c}_A]$ (marking $D_1$ and fixing each $c_i$, size $\le B + k$) into $R < \infty$ types; isomorphic types induce $\tau_{\mathrm{graphs}}$-isomorphisms $\widehat{\alpha}: \mathfrak{A} \Box \mathfrak{B} \cong \mathfrak{A}' \Box \mathfrak{B}$ (also handling constants deleted by $\phi$ and empty structures when $k=0$). The resulting block decomposition $H_{\delta_A, \delta_B} = \begin{pmatrix} P_1 & 0 \\ 0 & P_2 \end{pmatrix} \begin{pmatrix} Q_{11} & Q_{12} \\ Q_2 & 0 \end{pmatrix}$ has inner dimension $\le 2R$, and because every row of $P_1$ and every column of $Q_2$ is a standard basis vector, every entry is a sum of at most one $1$, giving simultaneous exact rank $\le 2R|\Delta|^2$ over $(\{0,1\}, \lor, \land)$, $\mathbb{Z}_2$, and $\mathbb{R}$, and $\Box$-index $\le \min(2^{2R|\Delta|^2}, |\Delta|(R + 2^R)^{|\Delta|}) < \infty$. Sound.

## 3. Exact Verification & Clean-Room Checks

- **Verbatim execution of `verify.py` (exit `0`):**
  ```text
  CHECK 1 PASS: all Lemma 1 integer inequalities verified (m0 = 479489573532988626147408347136 )
  CHECK 2 PASS: hypergeometric tail (1) and Vandermonde identity verified exhaustively
  CHECK 3 PASS: Petersen n= 10 deg= 3 K22-free, min(cut-|S|)= 0
  CHECK 3 PASS: Heawood n= 14 deg= 3 K22-free, min(cut-|S|)= 0
  CHECK 4 PASS: Claim 1 (sum-like: 3432 balanced Heawood cuts; conn-like: 24024 1-sum cuts) and Claim 2 factorization verified
  ALL CHECKS PASS
  ```
- **Independent AST audit of `verify.py`:** `2461` AST nodes, `379` lines, `0` imports (`imports=[]`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `37` assertions, `trailing_nl=True`.
- **Clean-room checks (`cleanroom_audit.py` in scratch, all passed):**
  1. Independent `fractions.Fraction` verification of Lemma 1 bounds ($e < 3$ via 20-term Taylor tail, $72e^2 (2/3)^{23} < 1/15$, $2(1/15)/(14/15)^2 = 15/98 < 1/4$, $\binom{24s}{k} \le (24e)^s$ for $s \le 12$, exact $m_0 = 479489573532988626147408347136$) plus exhaustive check of `794` intersecting short-cycle pairs in a bipartite multigraph confirming $2 \le |V(C_1 \cup C_2)| \le 7$ and $|E(C_1 \cup C_2)| \ge |V(C_1 \cup C_2)| + 1$.
  2. Explicit simulation of a colliding-constant $2$-sum connection operation ($c_1^{\mathfrak{A}} \neq c_2^{\mathfrak{A}}$, $c_1^{\mathfrak{B}} = c_2^{\mathfrak{B}}$, $I = \{1, 2\}$), confirming that $R^{\mathfrak{U}}(x, c_1) \equiv R^{\mathfrak{A}}(x, c_1) \lor R^{\mathfrak{A}}(x, c_2)$ depends solely on $\mathrm{tp}_1^{\mathfrak{A}}(x)$ and is preserved by Claim 2's extended isomorphism $\widehat{\alpha}$.

## 4. Defects, Nits, and Residuals

### Blocking Defects
- **None (0 blocking defects).**

### Minor Non-Blocking Nits
- **N1 (`PROOF.md:119`):** Under a connection-like operation where distinct constants of $\mathfrak{A}$ collapse via equalities in $\mathfrak{B}$ ($c_1^{\mathfrak{A}} \neq c_2^{\mathfrak{A}}$ with $c_1^{\mathfrak{B}} = c_2^{\mathfrak{B}}$ and $1, 2 \in I$), an atomic $\sigma'$-formula $R^{\mathfrak{U}}(x, c)$ ($x \in A_0, c \in C$) reduces to a finite **disjunction** of atomic $\sigma$-formulas over $\mathbf{c}_A$-preimages of $c$ rather than a single atomic $\sigma$-formula. All downstream arguments (L125, Claim 1 via $\mathrm{tp}_1^{\mathfrak{A}}(x)$, and Claim 2 via $\widehat{\alpha}$) hold unchanged (verified in clean-room test 2).
- **N2 (`PROOF.md:156`):** Writes *"each row of $P_1, P_2$ / column of $Q_1, Q_2$ has at most one $1$"*; precisely, each **row of $P_1$** and each **column of $Q_2$** has at most one $1$ (as already stated accurately at L154–155 and reflected in `verify.py:293–319`). Every entry of the block product still sums at most one nonzero term, so exactness over Boolean, $\mathbb{Z}_2$, and $\mathbb{R}$ holds verbatim.
- **N3 (`PROOF.md:156`):** Contains raw LaTeX cross-reference `Proposition~\ref{prop:index}` (referring to Proposition 1 in `y-example.tex:72`).
- **N4 (`PROOF.md:146`):** Writes $\alpha|_{D_1 \cup D_C}$ informally for the bijection combining $\alpha|_{D_1}$ with the canonical bijection on quotient classes $D_C$ induced by $\alpha(c_i^{\mathfrak{A}}) = c_i^{\mathfrak{A}'}$ and $(\delta_A, \delta_B)$.

### Residuals & Caveats
- **R1 (Scope of Open Problem 2(1)):** Open Problem 1 (`y-example.tex:236`) and Open Problem 1(2) (`y-oproblems.tex:27–28`) are completely refuted for both finite S-rank and finite C-rank. Open Problem 2(1) (`y-oproblems.tex:36`) is settled for $\tau = \tau_{\mathrm{graphs}}$ (exact count $2^{\aleph_0}$ for S-rank, C-rank, and their intersection; note the count depends on $\tau$, being $\aleph_0$ for purely unary/empty $\tau$), while P-rank and Open Problems 1(1), 2(2), and 3 remain explicitly unclaimed.
- **R2 (Non-constructive existence in Lemma 1):** Lemma 1 establishes existence of $\{G_{2m} : m \ge m_0\}$ probabilistically rather than explicitly (sufficient for the refutation and cardinality theorem; `verify.py` verifies every numerical inequality in Lemma 1 and concrete small $C_4$-free expanders).
- **R3 (External literature / Gate 3 novelty):** Blind Pro audit verified mathematical soundness and primary-source fidelity; external post-2015 literature novelty (including any follow-up full version `[LabaiMakowskyFV]`) rests on Gate 2 / Gate 3 watcher verification.
