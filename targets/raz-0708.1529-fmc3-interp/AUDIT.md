# Adversarial Blind Audit Report: `targets/raz-0708.1529-fmc3-interp`

- **Target:** `targets/raz-0708.1529-fmc3-interp` (Raz & Tzameret, `arXiv:0708.1529v1` / *Ann. Pure Appl. Logic* 155(3):194–224, 2008, §1 L583–586)
- **Auditor:** `audit-55` (strictly blind Pro adversarial audit; `CHARTER.md` Rule 2 observed — ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, `tools/.arxiv_cache/eprint/0708.1529v1.src`, and published primary source `RT05`/`RT06` were consulted; `notes/` was never accessed)
- **Date (UTC):** `2026-12-07`
- **Verdict:** **PASS**

---

## 1. Executive Verdict

**PASS.** After an exhaustive adversarial audit against the verbatim TeX source of `arXiv:0708.1529v1` (`tools/.arxiv_cache/eprint/0708.1529v1.src`, `Rlin-20070810-arxiv.tex`), the published companion paper Raz–Tzameret (`RT05`/`RT06`, *The Strength of Multilinear Proofs*), line-by-line mathematical verification of Theorem 1, §4 complexity bounds, Corollary 1, and Corollary 2, execution of `verify.py` under `-W error`, and independent from-scratch adversarial Python checks (including characteristic-$2$ non-prime finite field $\mathbb{F}_4$ at the exact tight field-size boundary), **no mathematical gap, proof-system rule violation, or quantifier drift was found.**

The proof unconditionally settles the 2007 Raz–Tzameret open problem in the **negative**: over every field $\mathbb{F}$ of characteristic $0$ (and more generally any field family with $|\mathbb{F}_n| \ge n + 2$), neither `depth-3 fMC`, nor `depth-d fMC` ($d \ge 3$), nor unrestricted `fMC` possesses the feasible monotone interpolation property, and `depth-3 fMC` is exponentially stronger than $R^0(\mathrm{lin})$.

Four minor, strictly non-fatal editorial/citation imprecisions (section/definition numbering drift vs `0708.1529v1`, a trivial $\pm 1$ sign factor between `Definition 9.8`'s $x - 1$ and Encoding B's $1 - x$, and two parenthetical scratch-note undercounts in §4.1 that are strictly dominated by the stated bounds $B$ and $G_{\max}$) are catalogued in Section 5. None affects the validity of Theorem 1, Corollary 1, Corollary 2, or any claimed upper bound.

---

## 2. Verbatim Primary-Source & Proof-System Rule Audit (`arXiv:0708.1529v1` & `RT05`/`RT06`)

Every critical proof-system rule was audited verbatim against `tools/.arxiv_cache/eprint/0708.1529v1.src` (`Rlin-20070810-arxiv.tex`) and `RT05`/`RT06`:

1. **Exact Open Problem Statement (§1, L583–586):**
   - Verbatim in `0708.1529v1.src` L583–586: *"The possibility that multilinear proofs (possibly, operating with depth-$3$ multilinear formulas) possess the feasible monotone interpolation property (and hence, admit exponential-size lower bounds) remains open."*
   - Setting confirmed at §1.2 L842–843 and §9.2 L3664–3665: multilinear proofs over fields of characteristic $0$. Exact match.

2. **Arithmetic Formula Depth & Size Convention (`Definition 9.1`, L3479–3503):**
   - Rooted tree with unbounded finite fan-in; leaves labeled by input variables or field elements; edges may be labeled by field elements (multiplying the child polynomial); internal nodes labeled $+$ or $\times$; size $|\Phi|$ is total node count of the tree; depth is the maximal number of edges on a path from a leaf to the root.
   - Every line of the proof is a $\Sigma\Pi\Sigma$ formula (root `+` $\leftarrow$ middle `×` $\leftarrow$ bottom `+` $\leftarrow$ leaves, with scalar-labeled edges), so every leaf-to-root path has at most $3$ edges (depth $\le 3$ under both edge-count and gate-layer conventions). Size in `verify.py` unrolls tree counts (`1 + sum(child_size)`) rather than DAG node counts, matching tree size verbatim.

3. **Syntactic Multilinearity & Distinctness of $x_i, \bar{x}_i$ (`Definition 9.2`, L3509–3516; `Definition 9.6`, L3613–3638):**
   - `Definition 9.6` explicitly defines `fMC` over $\mathbb{F}[x_1, \dots, x_n, \bar{x}_1, \dots, \bar{x}_n]$, stating verbatim: *"(the variables $\bar{x}_1, \dots, \bar{x}_n$ are treated as formal variables). Call the set of polynomials consisting of $x_i + \bar{x}_i - 1$ and $x_i \cdot \bar{x}_i$ for $1 \le i \le n$, the Boolean axioms of fMC."*
   - Because $x_i$ and $\bar{x}_i$ are explicitly distinct formal variables (indeed $x_i \cdot \bar{x}_i$ is itself a Boolean axiom of `fMC`!), placing $\{\bar{q}_{\ell, m}\}_{\ell=1}^k$ in one child ($\widetilde{Q}_m$ or $\widetilde{Q}_m - 1$) and $\{q_{\ell, m}\}_{\ell=1}^k$ in another child ($1 - Q_m$ or $Q_m$) of a $\times$ gate is **strictly syntactically multilinear** (pairwise disjoint variable sets in $X \cup \bar{X}$), which strictly implies semantic multilinearity (`Definition 9.2`).

4. **CRITICAL AUDIT — Barred Variables $\bar{q}_{\ell, m}$ under Encoding A vs Encoding B (No Smuggled Extension Variables!):**
   - Under **both** `0708.1529v1` (`Definition 9.6`, L3615–3619; `Definition 9.7`, L3644–3649) and `RT05`/`RT06` (`Definitions 2.6–2.7`), the formal variables $\bar{x}_1, \dots, \bar{x}_n$ and the Boolean axioms $x_i + \bar{x}_i - 1, x_i \cdot \bar{x}_i$ are **always** native to `fMC` and `depth-k fMC`, independent of whether the input clauses $Q$ are encoded via $\bar{x}$ (Encoding A, `RT06` Def. 2.5) or via $1 - x$ / $x - 1$ (Encoding B, PC / `0708.1529v1` `Definition 9.8`).
   - This is explicitly confirmed verbatim by the `Remark` in `0708.1529v1` L3768–3774: *"When translating R(lin) proofs into PCR proofs we actually do not make any use of the 'negative' variables $\bar{x}_1, \dots, \bar{x}_n$. Nevertheless, the multilinear proof systems make use of these variables in order to polynomially simulate PCR proofs."*
   - Verdict on barred variables: **100% legal** under both Encoding A and Encoding B; zero smuggled extension variables.

5. **Inference Rules & Formula Representation Rewriting (`Definition 9.6`, L3607, L3620–3634; `RT06` Remark after Def. 2.6):**
   - `fMC` is explicitly defined in `0708.1529v1` (L838–841, L3607–3634) as a *(semantic) algebraic proof system* operating on formal multilinear polynomials in $\mathbb{F}[X, \bar{X}]$ represented by multilinear formulas, with rules:
     - **Product:** from $p$ deduce $q \cdot p$ for any $q \in \mathbb{F}[X, \bar{X}]$ such that $p \cdot q$ is multilinear;
     - **Addition:** from $p, q$ deduce $\alpha p + \beta q$ ($\alpha, \beta \in \mathbb{F}$).
   - Representing the deduced formal polynomial by any depth-$\le 3$ multilinear formula computing the identical formal polynomial in $\mathbb{F}[X, \bar{X}]$ (such as canonical Lagrange $\Sigma\Pi\Sigma$ forms) is literally the definition of `depth-3 fMC`. Moreover, the proof restricts `Product` to single-variable multiplication $v \cdot p$ with $v \in X \cup \bar{X}$ syntactically absent from the premise formula, which is strictly stronger than `Definition 9.6` (matching `RT06`'s Remark after Def. 2.6).

6. **$\mathrm{CLIQUE}(n, k, k')$, Feasible Monotone Interpolation, Alon–Boppana, and $R^0(\mathrm{lin})$:**
   - All seven clause families (i)–(vii) match `Definition 6.3` (`\label{def-clique-color}`, L2606–2654) verbatim. The proof only accesses edge variables $p_{a, m}$ with $a < m$ (via clause (iv) for $(a, m)$ and clause (vii) for $(a, m)$), so it holds identically whether $p_{i, j}$ and $p_{j, i}$ denote the same unordered-pair variable or distinct ordered-pair variables.
   - Monotonicity of $A(\vec{p}, \vec{q})$ (increasing in $\vec{p}$) and $B(\vec{p}, \vec{r})$ (decreasing in $\vec{p}$) satisfies both Conditions 1 and 2 of `Definition A.1` (L4578–4606); $\mathcal{U}_A$ ($k$-cliques) and $\mathcal{V}_B$ ($k'$-colorable graphs $\supseteq$ complete $k'$-partite graphs) match `Theorem 26` (Alon–Boppana, L3350–3356).
   - `Corollary 29` (L3407–3413) and `Corollary 35` (L4091–4115) match Corollary 2's hypotheses and conclusion verbatim.

---

## 3. Line-by-Line Mathematical Audit

- **Field-Size Hypothesis & Characteristic Independence (§3):**
  - The proof chooses $n + 1$ distinct elements $z_0, \dots, z_n \in \mathbb{F}$ (requiring $|\mathbb{F}| \ge n + 1$) and $k + 1$ distinct nonzero elements $\mu_0, \dots, \mu_k \in \mathbb{F} \setminus \{0\}$ (requiring $|\mathbb{F}| \ge k + 2$), hence $|\mathbb{F}| \ge \max(n + 1, k + 2)$ (and $|\mathbb{F}| \ge n + 2$ uniformly for $k \le n$).
  - Every division in the proof is either a Lagrange denominator $\prod_{v \neq u}(t_u - t_v) \neq 0$ or $\mu_v^{-1}$ in Lemma 4 Part 1 ($\mu_v \neq 0$). Zero integer divisions occur anywhere; every polynomial identity (including Lemma 2(2d) with $\widetilde{Q}_m = k \cdot 1_{\mathbb{F}} - \sum_{\ell=1}^k \bar{q}_{\ell, m}$) holds over $\mathbb{Z}$, hence over **every** field $\mathbb{F}$ of arbitrary characteristic (verified explicitly over characteristic-$2$ $\mathbb{F}_4$).
  - Edge cases $\mu_v = 1$ (where $1 - \mu_v = 0$) and $\mu_v z_u = 1$ are handled cleanly without division by zero.
- **Lemma 1 (Primitives & Formal Lagrange Extraction):**
  - `prod_var`, `prod_lin` (at most $2t + 2$ steps), `mul_by_F_prod` (at most $2n(k + k' + 1)$ steps), balanced binary-tree `sum_lines` ($\le M$ steps, preserving $\Sigma\Pi\Sigma$ depth $\le 3$ and additive $\Pi$-gate count), and formal Lagrange extraction in $(\mathbb{F}[X, \bar{X}])[T]$ are all exact.
- **Lemma 2 (Preprocessing (2a)–(2e)):**
  - Verified all five derivations (2a)–(2e), including boundary cases $n = 2$, $k = 2$, $k' = 1$, Encoding A conversion from $\prod \bar{q}$ to $\prod (1 - q)$, and the exact $\mathbb{Z}$-identity for $\widetilde{Q}_m(1 - Q_m)$ and $(\widetilde{Q}_m - 1) Q_m$.
- **Lemma 3 (Low $z$-Degree Vanishing & Bonus Normalization):**
  - Verified induction on $\ell = 0, \dots, k$, Step 3.1 vertex-$j$ inner induction on $d$, Step 3.2 $m$-hybrid telescoping identity (noting the $m = 1$ base step vanishes identically), cancellation of $-A^{(\ell-1, R)}$ and simplification of the $q_{\ell, j} B_j$ coefficient to $-z(\mu + (1 - \mu) R_j)$, $z$-degree bound $\le n$, variable disjointness at every step, and bonus clause ($R = \mathbf{1}, \mu = 0$) deriving $[z^k] A^{(k, \mathbf{1})}(0, z) - 1 = 0$.
- **Lemma 4 (Vertex Splitting & Barred-Variable Projection):**
  - Verified all four depth-$2$ error families $E^{(1)}_u, \dots, E^{(4)}_u$ (all $z$-degrees $\le n$, all variable sets pairwise disjoint), Part 1 deriving $M_{k - 2} = 0$ (using $k \ge 2 \implies k - 2 \ge 0$ and $\mu \neq 0$) and $P_{k - 1} = 0$, and Part 2 deriving Projection Equation (B) $\widetilde{Q}_m r_{s, m}[z^k] A^{(k, R)}(\mu, z) - \mu M_{k - 1} = 0$.
- **Lemma 5 (Color-Count Induction) & Final Contradiction:**
  - Verified the crucial bivariate degree bound $\deg_\mu([z^d] A^{(k, R)}(\mu, z)) \le d$ and $\deg_\mu([z^d] B_m^{(k, R)}(\mu, z)) \le d$ (every $\mu$ carries a factor $z$), ensuring $\deg_\mu \le k$ for every $\mu$-interpolated line.
  - Verified base case $s = 0$ ($C_0(\mu) \propto \mu^k \implies [\mu^a] C_0 \equiv 0$ for $0 \le a \le k - 1$), outer hybrid telescope $W^{(m)}$, inner hybrid telescope $W^{(a - 1)}$ (where neither $r_{s, a}$ nor $r_{s, m}$ occurs for $a < m$), exact signs in $(1 - \mu) P_{k - 1} + (1 - \mu)^2 \sum_{a < m} D_{m, a}$, Step 5.2 $\mu$-Lagrange extraction for $a \in \{0, \dots, k - s - 1\}$ via $b = a + 1 \in \{1, \dots, k - s\}$, and final contradiction at $s = k', a = 0$ (valid since $k' < k \implies k - k' - 1 \ge 0$) telescoping $R_{m, k'} \to 1$ and subtracting Lemma 3's bonus clause to derive $1 = 0$.
- **Section 4 Explicit Bounds & Bit-Complexity Check:**
  - Independently verified every bound in §4.1–§4.2 analytically for all $1 \le k' < k \le n$ (proving in particular the Lemma 3 non-$T_F$ bound $\le \frac{153}{64} n^4(k+k'+1) < \frac{159}{64} n^4(k+k'+1)$ and the Lemma 2 subtotal $5nk'^2 \le n^2 k^2 k'$ for all $1 \le k' < k \le n$) and exhaustively via exact `Fraction` arithmetic for all $1 \le k' < k \le n \le 40$.
  - Bonus bit-size check: over $\mathbb{Q}$ with $z_u = u$ and $\mu_v = v + 1$, every rational coefficient in the entire proof has bit-length $O(n \log n)$, so even under bit-complexity the proof size is $O(n^{15} \log n) = \mathrm{poly}(n)$.
- **Corollaries 1 & 2 (§5):**
  - Verified Alon–Boppana parameter choice $k(n) = \lfloor (n / (16 \log_2 n))^{2/3} \rfloor, k'(n) = k(n) - 1$ for $n \ge 2^{16}$ (gives $k(2^{16}) = 40, k' = 39 \ge 3$, $k\sqrt{k'} < n / (16 \log_2 n) < n / (8 \ln n)$, base $\ge 4$, lower bound $\ge \frac{1}{4} 2^{\sqrt{k'}} = 2^{\Omega((n/\log n)^{1/3})}$ vs upper bound $4{,}080 n^{14}$). Scope caveat for constant-size finite fields $\mathbb{F}_q$ is stated accurately.
  - Verified Corollary 2 parameter range existence and exponential separation `depth-3 fMC` $\gg$ $R^0(\mathrm{lin})$ over every field of characteristic $0$.

---

## 4. Mechanical & Independent Adversarial Verification Results

1. **Candidate verifier run (`.venv/bin/python -W error -u targets/raz-0708.1529-fmc3-interp/verify.py`):**
   - Exited with code `0`, zero warnings, output `ALL 7 SUITES PASSED: PASS`.
   - Exact symbolic verification passed on `CLIQUE(2,2,1)`, `(3,2,1)`, `(3,3,1)`, `(3,3,2)`, `(4,2,1)` over $\mathbb{Q}$ (Encoding A `bar`), `CLIQUE(2,2,1)`, `(3,2,1)`, `(3,3,2)` over $\mathbb{Q}$ (Encoding B `1-x`), and `CLIQUE(2,2,1)`, `(3,2,1)`, `(3,3,1)`, `(3,3,2)`, `(4,3,2)` over tight finite field $\mathbb{F}_5$; structural + exact axiom + multi-point + closed-form bounds passed on `CLIQUE(4,3,2)/Q`, `(4,4,2)/F_7`, `(5,3,2)/F_7`; exact integer Alon–Boppana separation passed for $n = 2^{24}, 2^{36}, 2^{48}, 2^{60}$; all 7 negative/satisfiability tests passed.
2. **Independent AST audit of `verify.py`:**
   - Confirmed pure stdlib imports (`ast`, `fractions`, `math`, `pathlib`, `sys`), `0` floats, `0` complex numbers, `0` `ast.Div`, `0` dynamic execution calls (`eval`/`exec`/`compile`).
3. **Independent from-scratch adversarial Python checks (in-memory, zero files left on disk):**
   - **Exhaustive Section 4 inequality check:** All §4.1–§4.2 inequalities verified in exact `Fraction`/integer arithmetic for all $1 \le k' < k \le n \le 40$.
   - **Ultra-strict from-scratch symbolic verifier:** Independently checked every variable ID $0 \le \text{vid} < N$, non-empty gate fan-in, strict alternating $\Sigma\Pi\Sigma$ depth $\le 3$ (no nested `+` or `×`, every `×` child depth $\le 1$), syntactic multilinearity, **strict syntactic variable disjointness** on single-variable `Product` (not just monomial disjointness), rational coefficient bit-lengths (`max_bits <= 8` on `CLIQUE(3,3,2)/Q`), and exact symbolic equality on:
     - `CLIQUE(2,2,1)`, `(3,2,1)`, `(3,3,1)`, `(3,3,2)` over $\mathbb{Q}$ (Encoding A `bar` and Encoding B `1-x`),
     - `CLIQUE(4,3,2)` over tight $\mathbb{F}_5$ (both Encoding A `bar` and Encoding B `1-x`: `83,358` and `82,890` lines respectively, `max_depth = 3`).
   - **Characteristic-$2$ non-prime finite field check ($\mathbb{F}_4$):** Verified full end-to-end exact symbolic refutations in $\mathbb{F}_4[X, \bar{X}]$ at the exact tight boundary $|\mathbb{F}_4| = 4 = \max(3+1, 2+2)$ for `CLIQUE(2,2,1)` and `CLIQUE(3,2,1)` under both Encoding A (`1,125` and `4,416` lines) and Encoding B (`1,101` and `4,353` lines), confirming characteristic independence of Theorem 1.
   - **Corollary 2 range existence check:** Verified integer $k$ satisfying $\frac{1}{2} \cdot \frac{n}{8\log_2 n} \le k\sqrt{k} \le \frac{n}{8\log_2 n}$ with $3 \le k' = k - 1 < k \le n$ for $n = 2^e$, $e \in \{16, 20, 24, 36, 48, 60\}$.

---

## 5. Minor Non-Fatal Editorial / Citation Notes

None of the following affects mathematical correctness, proof-system legality, or any stated theorem/bound, but they are noted for full audit precision:

1. **Section/definition numbering vs `arXiv:0708.1529v1`:** All `main.tex` line ranges in `PROOF.md` (`L583–586`, `L2606–2654`, `L3350–3436`, `L3479–3649`, `L4091–4115`, `L4510–4606`) match `0708.1529v1.src` verbatim, but several displayed label numbers are shifted relative to `0708.1529v1.src`: `Definition 6.3` (`def-clique-color`) is cited as `Definition 6.12`; Section 8's `Theorem 26` (`thm-Alon-Boppana87`) and `Corollary 29` are cited as `§7 Theorem 7.2` and `Corollary 7.6`; Section 9's `Definitions 9.1, 9.2, 9.6, 9.7, 9.8` and `Corollary 35` (`cor-3fMC-simulates-RZ0`) are cited as `§8 Definitions 8.1–8.5` and `Corollary 8.9`.
2. **Global sign in `Definition 9.8` (`x - 1`) vs Encoding B (`1 - x`):** In `0708.1529v1` `Definition 9.8` (L3671–3683), positive literal $(x_i = 1)$ translates to $(x_i - 1)$ rather than PC's $(1 - x_i)$, differing from Encoding B by $(-1)^{|I|} \in \{\pm 1\}$ on clauses (i), (iv), (v). Converting each such clause to Encoding B requires one `Addition` line (multiply by $\pm 1$), adding at most $n^2 k^2 + n + k$ lines (negligible inside the $23 \to 40$ slack of Theorem 1).
3. **Two parenthetical scratch-note undercounts in §4.1:** In §4.1(1), Lemma 2's `diff` (2a) and `QQrr_f`/`f_qt_1mq` (2c/2d) have sizes $\le 3n + 2$ and $2k + 5$ (vs parenthetical `max(3n+1, 2k+2, 9)`), and in §4.1(2), root-`+` flattening of depth-1 linear-form axioms in Lemma 2d / Lemma 3 bonus adds $2k$ / $n$ leaf children of size $1$. Both remain strictly dominated by the stated uniform bounds $B = n(k + k' + 3) + 2k + 3$ and $G_{\max} = 3(k + 1)(n + 1)^2$, so $S_{\max}$ and $|\pi|$ hold strictly.
4. **Non-prime finite fields in `verify.py`:** `verify.py` implements `QField` and prime fields `FpField(p)` (not general $\mathbb{F}_{p^m}$), whereas Theorem 1 holds for all fields $|\mathbb{F}| \ge \max(n+1, k+2)$ (independently confirmed above over $\mathbb{F}_4$).
