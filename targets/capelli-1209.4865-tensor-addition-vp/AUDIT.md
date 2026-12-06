# Adversarial Audit Report: `capelli-1209.4865-tensor-addition-vp`

- **Auditor:** `audit-33` (strictly blind Pro adversarial audit, Gate 2/3)
- **Date (UTC):** `2026-12-06`
- **Inspected files only:** `CHARTER.md`, [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py), and primary source `arXiv:1209.4865v1` (`tools/.arxiv_cache/eprint/1209.4865/article.tex`). No files in `notes/` and no prior board messages or author summaries were accessed.
- **Verdict:** **PASS**

---

## 1. Executive Summary

The proof in [`PROOF.md`](PROOF.md) validly and completely settles the open question of Capelli, Durand, and Mengel (`arXiv:1209.4865v1`, §7, l. 853): adding entrywise tensor addition $+$ (and/or generalized contraction $*_{i,j}$, and/or tensor product $\otimes$) to polynomial-size $\{*\}$-tensor formulas does **not** increase expressive power beyond Valiant's class $\mathrm{VP}$ over any field $\mathbb{K}$ (with the upper bound valid over every commutative semiring).

All hostile attacks on the central DAG-sharing mechanism (Invariant $\mathcal{I}_3$, multiplicative disjointness under vector distribution across $+$-gates, potential/allocation bounds, high-dimension leaves including unit-length degenerate modes, $0$-dimensional scalars, $*_{i,j}$ index arithmetic, $\otimes$-elimination, and scalar arithmetic circuit compilation) failed to break the proof. Both the provided [`verify.py`](verify.py) suite and an independent from-scratch adversarial test suite passed with zero errors, zero floats, and zero true-division operations.

A small number of **non-fatal editorial / citation-numbering errata** were identified and are documented in Section 5; none affects the mathematical soundness of any lemma, proposition, or the main theorem.

---

## 2. Primary-Source Verification (`arXiv:1209.4865v1` / `article.tex`)

1. **Verbatim open question (`article.tex` §7, l. 853):** Confirmed exact word-for-word match with [`PROOF.md`](PROOF.md) §1.1 and [`TARGET.md`](TARGET.md).
2. **Core definitions:**
   - **$\mathrm{VP}$ & multiplicatively disjoint circuits (`article.tex` §2.1, ll. 163–201, Remark 1):** Exact match. Under Malod–Portier's characterization (adopted as the primary definition in `article.tex` ll. 185–201), a polynomial family is in $\mathrm{VP}$ iff it is computed by polynomial-size multiplicatively disjoint arithmetic circuits. By a direct induction on topological order of any multiplicatively disjoint circuit $\Phi$, every gate $z$ computes a polynomial of formal degree $\le |V(\Phi_z)| \le |\Phi|$ (and for the input formula tree $F$ directly, $\deg(F) \le \ell_0 \le (s+1)/2 \le s$), automatically enforcing Valiant's polynomial degree bound.
   - **Tensors, operations, and formula size (`article.tex` §2.2 & §6, ll. 229–327, 813–827):** Exact match for $k$-dimensional tensors, order $(n_1, \dots, n_k)$, size $\|T\| = \prod_{i=1}^k n_i$, binary contraction $*$ (Definition 2, l. 243), generalized contraction $*_{i,j}$ (l. 813), and formula size $|F| = |\{\text{internal gates}\}| + \sum_{\text{leaves}} \|T\|$ (Definition 7, l. 317). Handling both $d_0 = 0$ (order $()$, as produced by $E * F_s * E$ in `article.tex` l. 406) and $d_0 = 1$ (order $(1)$, as described in `article.tex` l. 690) faithfully covers both scalar conventions present in the source paper.
   - **Lower bound (`article.tex` §3, Theorem 8, l. 344):** Confirmed $(1) \implies (2)$ is Theorem 8 of `article.tex`.
3. **Verification of the two claimed off-by-one typos in `article.tex` Appendix B (ll. 931, 933):**
   - Directly inspected `article.tex` ll. 925–938 (`\label{prop:ijidentities}`):
     - **Line 931** states $F_1 *_{i,j} (F_2 *_{k - k_1 + 1, 1} E)$ for $k_1 + j - 1 \le k$. This is indeed off by one: mode $j$ of $F_2$ was removed by $*_{i,j}$, so position $k \ge k_1 + j - 1$ in $F_1 *_{i,j} F_2$ corresponds to mode $(k - (k_1 - 1)) + 1 = k - k_1 + 2$ of $F_2$ (at $k = k_1 + j - 1$, `article.tex` contracts mode $j$ instead of $j+1$).
     - **Line 933** states $(F_1 *_{k, 1} E) *_{i, j} F_2$ for $i \le k < k_1$. This is indeed off by one: mode $i$ of $F_1$ was removed by $*_{i,j}$, so position $k \in [i, k_1 - 1]$ corresponds to mode $k + 1$ of $F_1$ (at $k = i$, `article.tex` contracts mode $i$ instead of $i+1$).
   - Lemma 3 of [`PROOF.md`](PROOF.md) gives the exact corrected formulas for all four cases.
   - Also confirmed `article.tex` Proposition 18 (ll. 715, 913) omitted the factor of $r$ in $L^2 \sum_{q=1}^r n_q \le r L^3$, which [`PROOF.md`](PROOF.md) Lemma 2 accounts for accurately.

---

## 3. Hostile Mathematical Audit of [`PROOF.md`](PROOF.md)

### 3.1 Dimension Bound, Input-Dimension Reduction, and $\otimes$-Elimination (Lemmas 1, 2, 2b, Remark 2.1)
- **Lemma 1 ($\dim(v) \le d_0 + g_0$):** Sound. Crucially, this closes a potential loophole in Definition 7 where a unit-mode-length leaf of shape $(1, 1, \dots, 1)$ has $\|T\| = 1$ regardless of dimension: because every contraction gate reduces dimension by at most $1$ and $+$ / $\otimes$ never decrease dimension, any formula with scalar output $d_0 \in \{0, 1\}$ has $\dim(T) \le 1 + g_0 \le (s+1)/2$ for every leaf $T$. Remark 2 (l. 305) likewise correctly includes the explicit hypothesis $d_0 \le \mathrm{poly}(s)$ when extracting an entry of a higher-dimensional output.
- **Lemma 2 (Reduction to input dimension $\le 3$):** Sound. Induction on $P_q = P_{q-1} * T_q$ is exact; every leaf of $F_T$ has dimension $\le 3$ and maximal order $L = \|T\| \le L_{\max} \le s$. Gate count check: for $g_0 \le 2$, Lemma 1 forces $\dim(T_u) \le 3$, so $m = g_0 \le s^2$; for $g_0 \ge 3$, $s \ge 2g_0 + 1 \ge 7$ and $4m \le s^2 + 6s + 1 < 4s^2$ (since $3s(s-2) - 1 \ge 104 > 0$). Also valid for $0$-dimensional leaves ($N = 1 \le s$, $m = 0 \le 1$).
- **Lemma 2b ($\otimes$-elimination for $\dim \ge 1$):** Sound. Using $I_{n_k}$ of order $(n_k, n_k, 1)$ and $J_{m_1}$ of order $(1, m_1, m_1)$ (entries in $\{0, 1\}$), $(A * I_{n_k}) * (J_{m_1} * B) = A \otimes B$ holds identically for all $k, l \ge 1$. Every intermediate mode length already occurs in some leaf, hence is $\le L_{\max} \le s$, giving $|\widetilde{F}| \le s + g_0(2s^2 + 2) \le s^3 - s^2 + 2s - 1 < 2s^3$ for all $s \ge 1$.
- **Remark 2.1 (Dimension-$0$ scalar products in $\otimes$):** Mathematically sound. Extending Lemma 4, Proposition 5, and Proposition 6 to retain dim-$0$ scalar multiplication gates $c \cdot A$ / $A \cdot c$ (after eliminating dim-$\ge 1$ $\otimes$-gates via Lemma 2b) preserves all three clauses of $\mathcal{I}_p$, satisfies $|V_{\mathrm{new}}| \le 2 L(\mathcal{D}_{c \cdot A}) \le 2 L(\mathcal{D}_{c \cdot A}) + 1$, and uses $|D(u)| \le N^p$ arithmetic $\times$-gates in Proposition 6 while preserving multiplicative disjointness. (See Section 5 for a minor phrasing note regarding `(5) => (4)` vs `(5) => (1)` on l. 293.)

### 3.2 Vector-Contraction Identities (Lemma 3)
- Verified all four cases of $(A *_{i,j} B) *_{l,1} E$ for $k_1, k_2 \ge 2$, vector symmetry $E *_{1,j} B = B *_{j,1} E$, specialization to standard $*$ (left and right), and distributivity over $+$.
- Commutative-semiring validity (Remark 1, l. 304) confirmed: Cases 1, 2 and Part (2) rely on commutativity and associativity of $\times$, distributivity of $\times$ over $+$, and identities $0, 1$, with zero subtraction or division.

### 3.3 Core Attack: Invariant $\mathcal{I}_p$, `ContractVec` (Lemma 4), and `Build` (Proposition 5)
We specifically attempted to break multiplicative disjointness, the tree-of-large-vertices invariant, and the quadratic DAG size bound under adversarial interleavings of nested $+$-trees, $*_{i,j}$ contractions, dim-$2$ matrices, and compound vectors:

1. **Why sharing $e$ across a large $+$-gate NEVER violates multiplicative disjointness downstream:**
   - In `Build` (Proposition 5), every recursive call `Build(H)` allocates all vertices of $\mathcal{D}_{r(H)}$ strictly within its own time-slice $V_{\mathrm{alloc}}(H)$ of the append-only pool $\mathcal{D}$. Because the input $F'$ is a **tree** (formula), disjoint subformulas $H_1, H_2$ always satisfy $V(\mathcal{D}_{r(H_1)}) \cap V(\mathcal{D}_{r(H_2)}) = \emptyset$.
   - Inside `ContractVec(x, l, e)` (Lemma 4), every recursive call maintains $V(\mathcal{D}_x) \cap V(\mathcal{D}_e) = \emptyset$:
     - In **Case 1** ($x = a *_{i,j} b$, $\dim(x) > p \ge 3$): total tameness forces $k_1, k_2 \ge 2$; multiplicative disjointness of $\mathcal{D}_x$ plus $V(\mathcal{D}_x) \cap V(\mathcal{D}_e) = \emptyset$ makes $V(\mathcal{D}_a), V(\mathcal{D}_b), V(\mathcal{D}_e)$ **pairwise disjoint**. Pushing $e$ into one factor (either forming small $e' = b *_{l',1} e$ and recursing on $a$, or computing $b' = \mathsf{ContractVec}(b, l', e)$ and forming $a *_{i,j'} b'$, and symmetrically for $l < k_1$) keeps the untouched factor's sub-DAG disjoint from the modified factor's sub-DAG because $V(\mathcal{D}_{b'}) \subseteq V(\mathcal{D}_b) \cup V(\mathcal{D}_e) \cup V_{\mathrm{new}}(b)$ is disjoint from $V(\mathcal{D}_a)$.
     - In **Case 2** ($x = a + b$, $\dim(x) > p \ge 3$): sharing the single pointer $e$ across $a' = \mathsf{ContractVec}(a, l, e)$ and $b' = \mathsf{ContractVec}(b, l, e)$ places $e$ inside both $\mathcal{D}_{a'}$ and $\mathcal{D}_{b'}$, which are joined ONLY at the fresh $+$-gate $y = a' + b'$. Because multiplicative disjointness is a downward-local property of each contraction gate $w = u *_{i,j} v$, every contraction gate in $\mathcal{D}_y$ lies strictly inside $\mathcal{D}_{a'}$ or $\mathcal{D}_{b'}$ and inherits disjointness from $\mathcal{I}_p(\mathcal{D}_{a'})$ / $\mathcal{I}_p(\mathcal{D}_{b'})$. Any subsequent contraction gate placed above $y$ in `Build` combines $\mathcal{D}_y$ with a vertex-disjoint sibling subformula's sub-DAG.
2. **Tree of large vertices & non-duplication across nested $+$-gates:**
   - Because total tameness forbids any small vertex ($\dim \le p$) from reaching a large vertex ($\dim > p$), every parent of a large vertex inside $\mathcal{D}_u$ is itself large, and $\dim(e) = 1 \le p \implies L(\mathcal{D}_e) = 0$.
   - In Case 2, $\mathrm{Large}(\mathcal{D}_{a'}) \subseteq \mathrm{Large}(\mathcal{D}_a) \cup V_{\mathrm{new}}(a)$ and $\mathrm{Large}(\mathcal{D}_{b'}) \subseteq \mathrm{Large}(\mathcal{D}_b) \cup V_{\mathrm{new}}(b)$ are disjoint (using $\mathrm{Large}(\mathcal{D}_a) \cap \mathrm{Large}(\mathcal{D}_b) = \emptyset$ and freshness of $V_{\mathrm{new}}(a), V_{\mathrm{new}}(b)$), which also guarantees $a' \neq b'$ and exact wire-multiplicity out-degree $1$ for every non-root large vertex in $\mathcal{D}_y$.
   - Every branch strictly decreases $L(\mathcal{D}_x)$ on recursion (terminating at $L = 0 \iff \dim(x) \le p$, Case 0), never increases live large vertices ($L(\mathcal{D}_y) \le L(\mathcal{D}_x)$, as replaced large nodes become unreachable from $y$), and satisfies:
     - Case 0: $1 = 2 \cdot 0 + 1$;
     - Subcases 1.1a / 1.2a: $1 + (2(L(\mathcal{D}_x) - 1) + 1) = 2 L(\mathcal{D}_x) < 2 L(\mathcal{D}_x) + 1$;
     - Subcases 1.1b / 1.2b: $1 + (2 L(\mathcal{D}_b) + 1) \le 2 L(\mathcal{D}_x) < 2 L(\mathcal{D}_x) + 1$;
     - Case 2: $1 + (2 L(\mathcal{D}_a) + 1) + (2 L(\mathcal{D}_b) + 1) = 2(L(\mathcal{D}_a) + L(\mathcal{D}_b) + 1) + 1 = 2 L(\mathcal{D}_x) + 1$.
3. **Pure $\{*, +\}$-specialization:** Verified every branch (Case 0 with $l = \dim(x)$ vs $l = 1$ including $\dim(x) = 1$; Subcases 1.1a/1.1b where $l = \dim(x) \ge k_1$ forces $l' = k_2, j' = 1$; Subcases 1.2a/1.2b where $l = 1 < k_1$ forces $l' = 1, i' = k_1 - 1$, using $e' = e * a$ in Subcase 1.2a via Lemma 3(2); Case 2 preserving $l \in \{1, \dim(x)\}$). Every generated contraction gate is indeed standard $*$.
4. **Total DAG size bound (`Proposition 5`):** For $m = 0$, $|V(C)| = 1 = 2 \cdot 0^2 + 1$. For $m \ge 1$, each of the $m$ internal gates allocates at most $\max(1, 2(m-1) + 1) = 2m - 1$ fresh nodes, plus $\ell = m + 1$ leaves, totaling $\le (m+1) + m(2m-1) = 2m^2 + 1$.

### 3.4 Scalar Arithmetic Circuit Compilation & Quantitative Bounds (Proposition 6, Theorem 1)
- Every mode length of every vertex $u \in V(C)$ is at most $N \le s$, so $|D(u)| \le N^p$ (including $\dim(u) = 0$ where $|D(u)| = 1 = N^0$).
- Per-vertex gate counts $|B_u|$: $|D(u)| \le N^p$ for leaves and $+$-gates; $|D(u)|(2n_c - 1) \le N^p(2N - 1) < 2N^{p+1}$ for contraction gates (including $n_c = 1$, where $2n_c - 1 = 1$). Summing over $V(C)$ gives $|\Phi| \le 2 N^{p+1} |V(C)|$.
- **Projection proof of multiplicative disjointness of $\Phi$:** Sound. Because the blocks $B_u$ partition $V(\Phi)$ and every child-to-parent edge in $\Phi$ either stays within a block $B_u$ or projects to a child-to-parent edge in $C$, $\pi(V(\Phi_z)) \subseteq V(C_{\pi(z)})$ holds for every $z \in V(\Phi)$. Every $\times$-gate $p_{\mathbf{e}, r} \in B_u$ ($u = a *_{i,j} b$) has children in $B_a$ and $B_b$, so $V(C_a) \cap V(C_b) = \emptyset$ forces $V(\Phi_{z_L}) \cap V(\Phi_{z_R}) = \emptyset$.
- **Theorem 1 inequalities:**
  - General input dimension: $|\Phi| \le 2 s^4 (2 s^4 + 1) = 4 s^8 + 2 s^4 \le 6 s^8$ for all $s \ge 1$.
  - Constant input dimension $\le p$ ($p \ge 3$): since $g_0 \le (s-1)/2$, $2 g_0^2 + 1 \le (s^2 - 2s + 3)/2 \le s^2$ for all $s \ge 1$ (difference $(s+3)(s-1)/2 \ge 0$), giving $|\Phi| \le 2 N^{p+1}(2g_0^2 + 1) \le 2 s^{p+3}$.

---

## 4. Mechanical & AST Verification

1. **Execution of [`verify.py`](verify.py):**
   - Command: `.venv/bin/python -W error -u targets/capelli-1209.4865-tensor-addition-vp/verify.py`
   - Result: Exit code `0`, printed `PASS` across all 5 suites (360 four-case $*_{i,j}$ identities + 10 vector-symmetry + 10 distributivity + 2 CDM typo witnesses; 14 high-dim decompositions for $r = 4..6$; adversarial exponential naive-tree-blowup $d = 1..4$, dim-8 chained $+$/matrix, dim-1/dim-0/high-dim-leaf, symbolic $*_{i,j}$, and $\otimes$-elimination; 120 stress formulas up to dim 7; self-AST audit).
2. **Independent AST audit of [`verify.py`](verify.py):**
   - Imports: exclusively `['ast', 'itertools', 'pathlib']` (pure stdlib).
   - `ast.Div` (`/`): `0`.
   - `float` / `complex` literals or name references: `0`.
3. **Independent from-scratch adversarial stress testing (in-memory, zero scratch files created):**
   - Implemented the entire pipeline independently directly from [`PROOF.md`](PROOF.md) (including Remark 2.1 dim-$0$ scalar products) and verified:
     - **Test A:** 126 symbolic non-uniform-shape Lemma 3 identities across shapes `(1,2), (2,1,3), (1,2,1,3)` $\times$ `(3,1), (2,3,1), (3,1,2,1)`.
     - **Test B:** Adversarial nested formula combining Lemma 2b ($\dim \ge 1$ $\otimes$), Remark 2.1 (dim-$0$ scalar products on left/right of high-dim $+$-trees and dim-$0 \otimes$ dim-$0$), compound vectors themselves compiled from dim-$4$ $+$-trees, dim-$2$ matrix sums, and arbitrary $*_{i,j}$ contractions ($s = 490$, $m = 75$, $|V(C)| = 166 \le 11251$, $|\Phi| = 1655$, exact integer match and bitmask-verified $\mathcal{I}_3$ and scalar MD at every node).
     - **Test C:** Full symbolic $\mathbb{Z}[X]$ end-to-end verification of Remark 2.1 on $(c \cdot (A + B))$ contracted down from dim $4$ to dim $0$ (64 symbolic terms, exact match, scalar MD verified).
     - **Test D:** Boundary $s = 1$, $g_0 = 0$ single-leaf formulas for both $\dim = 0$ (shape `()`) and $\dim = 1$ (shape `(1,)`).
     - **Test E:** Deep balanced $+$-tree saturation tests up to depth 6 ($L(x) = 127$, allocated $191 \le 255 = 2L(x) + 1$).

---

## 5. Minor Non-Fatal Editorial / Citation Errata

None of the following affects the validity of any theorem or proof, and all are recorded solely for precision:

1. **`arXiv:1209.4865v1` theorem numbering off-by-2 after Proposition 20:** Because `article.tex` uses a single shared counter `theorem` (ll. 51–58), the $*_{i,j}$ definition at l. 813 is **Definition 21** (referred to as "Definition 19" in [`PROOF.md`](PROOF.md) ll. 21, 75, 138) and `prop:ijidentities` at l. 925 is **Proposition 23** (referred to as "Proposition 21" in [`PROOF.md`](PROOF.md) ll. 136, 314, [`TARGET.md`](TARGET.md) l. 42, and [`verify.py`](verify.py) ll. 18, 1082, 1104). The cited `article.tex` line numbers (931 and 933) are exact.
2. **Proof-flow phrasing for Remark 2.1 in §8 ([`PROOF.md`](PROOF.md) l. 293):** Line 293 cites Remark 2.1 under `(5) => (4)`; strictly speaking, Remark 2.1 extends Lemmas 4 / Proposition 5 / Proposition 6 directly to prove `(5) => (1)` for dim-$0$ scalar products (from which `(5) => (4)` follows via `(1) => (2) => (3) => (4)`), rather than translating dim-$0$ scalar products directly into a $\{*_{i,j}, +\}$-formula without passing through $\mathrm{VP}$.
3. **Wire-multiplicity convention in $\mathcal{I}_p$ Condition 2 ([`PROOF.md`](PROOF.md) l. 172):** "out-degree at most $1$" means fanout counting ordered child-slot multiplicity (as clarified immediately in the same sentence by the induced-tree equivalence and implemented in [`verify.py`](verify.py) ll. 593–594; moreover $a = b$ never arises in the construction).
4. **Minor docstring mismatches in [`verify.py`](verify.py):** Docstring l. 26 states `d = 1..5` whereas Suite 3A code (l. 1181), output (l. 1326), and [`PROOF.md`](PROOF.md) (l. 316) run `d = 1..4`; docstring l. 22 / header comment l. 480 refer to "Lemmas 4–6" / "Lemmas 4 & 5" instead of Lemma 4 and Propositions 5–6; line 399 contains a dead ternary branch `if False`.

---

## 6. Final Verdict

**PASS** — The proof in [`PROOF.md`](PROOF.md) is mathematically sound and complete, faithfully matches the primary-source open question in `arXiv:1209.4865v1` §7 l. 853, and passes all exact mechanical and adversarial checks.
