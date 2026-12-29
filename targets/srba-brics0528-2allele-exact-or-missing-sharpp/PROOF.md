# `#P`-Completeness of Counting Consistent 2-Allele Genotype Assignments with Exact-or-Missing Data (`BRICS-RS-05-28`)

- **Target:** `targets/srba-brics0528-2allele-exact-or-missing-sharpp`
- **Source paper:** Jiří Srba, *"On Counting the Number of Consistent Genotype Assignments for Pedigrees"*, `BRICS-RS-05-28` (11 Sep 2005, `doi:10.7146/brics.v12i28.21895`, p. 16 / printed p. 14; *Proc. FSTTCS 2005*, LNCS 3821, `doi:10.1007/11590156_38`). Age: **21.3 years**.
- **Exact open problem (Section 5, printed p. 14 / PDF p. 16):**
  > *"In [1] it is shown that consistency checking for general pedigrees with 2 alleles only is in P, provided that for each individual we either know precisely his/her genotype information or we know nothing at all, i.e., for every individual $u$ we have either $|G(u)| = 1$ or $G(u) = \mathcal{A}^2$. It would be interesting to see whether the counting problem is in FP under this restriction."*
- **Answer:** **No (assuming $\mathrm{FP} \neq \#\mathrm{P}$): the counting problem is $\#\mathrm{P}$-complete** under polynomial-time Turing (Cook) reductions — even for **connected** pedigrees with **only $2$ alleles**, **exact-or-missing genotype information** ($|G(u)| = 1$ or $G(u) = \mathcal{G}_{\mathcal{A}}$), **$4$ generations**, **at most $1$ child per family**, **no inbreeding loops** (marriage loops only), and **promised consistent** instances. The same construction proves $\#\mathrm{P}$-completeness for every fixed allele count $k \ge 2$ and for arbitrary allele sets under the exact-or-missing restriction.

---

## 1. Definitions (from `BRICS-RS-05-28`, Section 2.1, printed pp. 3–5 / PDF pp. 5–7)

Let $\mathcal{A}$ be a finite nonempty set of alleles with $|\mathcal{A}| = k \ge 2$ (for the main case $k = 2$, $\mathcal{A} = \{A, B\}$). Let $\mathcal{G}_{\mathcal{A}} := \mathcal{A}^2 / {\equiv}$ be the set of unordered pairs of alleles (genotypes), where $xy \equiv yx$; for $\mathcal{A} = \{A, B\}$, $\mathcal{G}_{\mathcal{A}} = \{AA, AB, BB\}$.

- **Pedigree:** A triple $P = (M, F, \varphi)$ where $M$ and $F$ are finite disjoint sets of male and female individuals, and $\varphi : M \times F \to 2^{M \cup F}$ satisfies:
  1. $\varphi(f) \cap \varphi(f') = \emptyset$ for all distinct $f, f' \in M \times F$ (every non-founder belongs to a unique family);
  2. the transitive closure of the parental relation $\prec$ ($u \prec v$ iff $u$ is a child of a family containing $v$) is irreflexive (no individual is its own ancestor).
  Set $\mathcal{F}(\varphi) := \{f \in M \times F : \varphi(f) \neq \emptyset\}$ and $p((u, v)) := \{u, v\}$.
- **Connectedness, generations, and loops:** The *mating graph* $G(P)$ is the undirected bipartite graph $(M \cup F, \mathcal{F}(\varphi), \leftrightarrow)$ with $\{u, f\} \in {\leftrightarrow}$ iff $u \in p(f) \cup \varphi(f)$. The pedigree $P$ is *connected* if $G(P)$ is connected. Its *number of generations* is the number of nodes in a longest chain under $\prec$. A mating $(u, v) \in \mathcal{F}(\varphi)$ creates an *inbreeding loop* if $u$ and $v$ share a common ancestor (under the reflexive-transitive closure $\preceq$); loops without shared ancestors of mating partners are *marriage loops*.
- **Exact-or-missing genotype information:** A mapping $G : M \cup F \to 2^{\mathcal{G}_{\mathcal{A}}}$ such that for every $u \in M \cup F$, either $|G(u)| = 1$ (exact genotype known) or $G(u) = \mathcal{G}_{\mathcal{A}}$ (completely ungenotyped).
- **Complete consistent genotype assignment:** A function $g : M \cup F \to \mathcal{G}_{\mathcal{A}}$ such that:
  1. $g(u) \in G(u)$ for every $u \in M \cup F$;
  2. for every family $(u, v) \in \mathcal{F}(\varphi)$ and every child $w \in \varphi(u, v)$, $g(w)$ is a possible zygote of $(g(u), g(v))$, i.e., there exist $\alpha \in g(u)$ and $\beta \in g(v)$ such that $g(w) = \alpha\beta$ (where $xy \equiv yx$; for homozygous $xx$, both alleles available are $x$).
  Let $\#(P, G)$ denote the number of complete consistent genotype assignments for $(P, G)$ over $\mathcal{A}$.
- **Counting problem $\mathrm{\#2Cons-Exact}$:** Given a connected pedigree $P = (M, F, \varphi)$ and exact-or-missing genotype information $G$ over $\mathcal{A} = \{A, B\}$, compute $\#(P, G)$. (Define $\mathrm{\#kCons-Exact}$ analogously for $|\mathcal{A}| = k$.)

---

## 2. Main Theorem

**Theorem 1.** *$\mathrm{\#2Cons-Exact}$ is $\#\mathrm{P}$-complete under polynomial-time Turing reductions, even when restricted to connected pedigrees with at most $4$ generations, at most $1$ child per family, no inbreeding loops, and guaranteed $\#(P, G) \ge 1$.*

**Corollary 1.** *For every fixed $k \ge 2$ (and for variable allele set size $|\mathcal{A}|$), $\mathrm{\#kCons-Exact}$ is $\#\mathrm{P}$-complete under polynomial-time Turing reductions under the same structural restrictions.*

*(Note: For $k = 1$, $\#(P, G) = 1$ trivially, so the threshold $k = 2$ is sharp.)*

---

## 3. Proof

### Membership in $\#\mathrm{P}$
Given $(P, G)$ over $\mathcal{A}$ (with $|\mathcal{A}| = k$), a nondeterministic polynomial-time Turing machine guesses a complete assignment $g : M \cup F \to \mathcal{G}_{\mathcal{A}}$, verifies $g(u) \in G(u)$ for every $u \in M \cup F$, and checks the Mendelian zygote rule for every family child $w \in \varphi(u, v)$ in time $O(|M \cup F|)$. The number of accepting paths equals $\#(P, G)$, so $\mathrm{\#2Cons-Exact} \in \#\mathrm{P}$ (and likewise $\mathrm{\#kCons-Exact} \in \#\mathrm{P}$).

### $\#\mathrm{P}$-Hardness via Reduction from `#Monotone-2Sat` (`#IS`)
Recall that $\mathrm{\#Monotone-2Sat}$ — given a formula $\bigwedge_{\{x,y\} \in E} (x \vee y)$ on variables $V$ (equivalently, counting independent sets $\mathrm{IS}(H)$ in the simple graph $H = (V, E)$, via the bijection $I = \{x \in V : x = \mathrm{false}\}$) — is $\#\mathrm{P}$-complete (Valiant, *TCS* 8:189–201, 1979; Provan & Ball, *SIAM J. Comput.* 12(4):777–788, 1983, cited as `[4]` in `BRICS-RS-05-28`). It remains $\#\mathrm{P}$-complete on connected simple graphs $H = (V, E)$ with $|E| \ge 1$: for any disconnected graph $H_0$ with connected components $H_1, \dots, H_r$, we have $|\mathrm{IS}(H_0)| = \prod_{\ell=1}^r |\mathrm{IS}(H_\ell)|$ (with $|\mathrm{IS}(K_1)| = 2$ for each isolated vertex).

Let $H = (V, E)$ be a connected simple graph with $n = |V| \ge 2$ and $m = |E| \ge 1$. Fix an arbitrary orientation of each edge $e = \{x, y\} \in E$ as an ordered pair $(x, y)$ with $x \neq y$. For any integer $t \ge 1$, construct a pedigree $P_t = (M_t, F_t, \varphi_t)$ and exact-or-missing genotype information $G_t$ over $\mathcal{A} = \{A, B\}$ (or over any $\mathcal{A} \supseteq \{A, B\}$ for Corollary 1) as follows:

1. **Variable gadget (for each $x \in V$):**
   - Introduce a male founder $f_x \in M_t$ with $G_t(f_x) = \{AA\}$,
   - a female founder $m_x \in F_t$ with $G_t(m_x) = \{AB\}$,
   - and a male child $v_x \in M_t$ with $\varphi_t(f_x, m_x) = \{v_x\}$ and $G_t(v_x) = \mathcal{G}_{\mathcal{A}}$ (ungenotyped).
2. **Edge gadget (for each oriented edge $e = (x, y) \in E$ and each copy $j \in \{1, \dots, t\}$):**
   - Introduce a female founder $s_{e,j} \in F_t$ with $G_t(s_{e,j}) = \{AA\}$ and a male child $a_{e,j} \in M_t$ with $\varphi_t(v_x, s_{e,j}) = \{a_{e,j}\}$ and $G_t(a_{e,j}) = \mathcal{G}_{\mathcal{A}}$ (ungenotyped).
   - Introduce a female founder $s'_{e,j} \in F_t$ with $G_t(s'_{e,j}) = \{AA\}$ and a female child $b_{e,j} \in F_t$ with $\varphi_t(v_y, s'_{e,j}) = \{b_{e,j}\}$ and $G_t(b_{e,j}) = \mathcal{G}_{\mathcal{A}}$ (ungenotyped).
   - Introduce a female leaf $c_{e,j} \in F_t$ with $\varphi_t(a_{e,j}, b_{e,j}) = \{c_{e,j}\}$ and $G_t(c_{e,j}) = \{AB\}$.

All other pairs in $M_t \times F_t$ have $\varphi_t = \emptyset$. All introduced individuals are pairwise distinct.

#### Verification of Pedigree Axioms and Structural Properties
- **Disjoint sexes & valid families:** $M_t = \{f_x, v_x : x \in V\} \cup \{a_{e,j} : e \in E,\, 1 \le j \le t\}$ and $F_t = \{m_x : x \in V\} \cup \{s_{e,j}, s'_{e,j}, b_{e,j}, c_{e,j} : e \in E,\, 1 \le j \le t\}$ are disjoint. Every family has a male first parent and a female second parent, and contains exactly $1$ child. Each non-founder ($v_x$, $a_{e,j}$, $b_{e,j}$, $c_{e,j}$) appears in exactly one family.
- **Acyclicity and $4$ generations:** Partition individuals into level $0$ (founders $f_x, m_x, s_{e,j}, s'_{e,j}$), level $1$ ($v_x$), level $2$ ($a_{e,j}, b_{e,j}$), and level $3$ ($c_{e,j}$). Every child has strictly greater level than both parents, so $\prec^+$ is irreflexive and the longest chain has exactly $4$ nodes.
- **Connectedness:** For each edge $e = (x, y) \in E$, the mating graph $G(P_t)$ contains the path $v_x \leftrightarrow (v_x, s_{e,1}) \leftrightarrow a_{e,1} \leftrightarrow (a_{e,1}, b_{e,1}) \leftrightarrow b_{e,1} \leftrightarrow (v_y, s'_{e,1}) \leftrightarrow v_y$. Since $H$ is connected, all $v_x$ lie in one connected component of $G(P_t)$, and every founder, edge-gadget node, and leaf connects to some $v_x$ via a path of length $\le 4$. Thus $P_t$ is connected.
- **No inbreeding loops:** For every family of the form $(f_x, m_x)$, $(v_x, s_{e,j})$, or $(v_y, s'_{e,j})$, at least one parent is a founder distinct from the other parent, so the parents share no common ancestor. For $(a_{e,j}, b_{e,j})$, the ancestor sets (including self) are $\{a_{e,j}, v_x, f_x, m_x, s_{e,j}\}$ and $\{b_{e,j}, v_y, f_y, m_y, s'_{e,j}\}$, which are disjoint because $H$ is simple ($x \neq y$). Hence $P_t$ has zero inbreeding loops (only marriage loops).
- **Exact-or-missing data & size:** Every $u \in M_t \cup F_t$ has either $|G_t(u)| = 1$ ($f_x, m_x, s_{e,j}, s'_{e,j}, c_{e,j}$) or $G_t(u) = \mathcal{G}_{\mathcal{A}}$ ($v_x, a_{e,j}, b_{e,j}$). The instance has $|M_t \cup F_t| = 3n + 5mt$ individuals and $|\mathcal{F}(\varphi_t)| = n + 3mt$ families.

#### Exact Count Formula (Valid for Every Allele Set $\mathcal{A} \supseteq \{A, B\}$)
Let $g$ be any complete consistent genotype assignment for $(P_t, G_t)$ over $\mathcal{A} \supseteq \{A, B\}$.
1. **Variable values:** For every $x \in V$, $g(f_x) = AA$ and $g(m_x) = AB$. Hence the possible zygotes for $v_x$ are **precisely** $\{AA, AB\}$ (regardless of whether $|\mathcal{A}| = 2$ or $|\mathcal{A}| > 2$; no allele outside $\{A, B\}$ can be inherited). Associate to $g$ the vertex subset $I(g) := \{x \in V : g(v_x) = AA\} \subseteq V$ (so $x \notin I(g) \iff g(v_x) = AB$).
2. **Edge-gadget counts:** Fix an assignment to $\{v_x : x \in V\}$ corresponding to $I \subseteq V$. The edge gadgets for all pairs $(e, j) \in E \times \{1, \dots, t\}$ share no ungenotyped individuals with one another, so their valid extensions multiply independently. Fix one copy $(e, j)$ with $e = (x, y)$. Since $g(s_{e,j}) = g(s'_{e,j}) = AA$:
   - The set of valid genotypes for $a_{e,j}$ is $\{AA\}$ if $x \in I$ ($g(v_x) = AA$), and $\{AA, AB\}$ if $x \notin I$ ($g(v_x) = AB$).
   - The set of valid genotypes for $b_{e,j}$ is $\{AA\}$ if $y \in I$ ($g(v_y) = AA$), and $\{AA, AB\}$ if $y \notin I$ ($g(v_y) = AB$).
   - Checking which pairs $(g(a_{e,j}), g(b_{e,j}))$ yield $g(c_{e,j}) = AB$ as a possible zygote:
     - $(x \in I,\; y \in I)$: only $(AA, AA)$, which produces only $\{AA\} \not\ni AB$ $\implies \mathbf{0}$ valid pairs.
     - $(x \in I,\; y \notin I)$: $(AA, AA)$ fails; $(AA, AB)$ succeeds $\implies \mathbf{1}$ valid pair.
     - $(x \notin I,\; y \in I)$: $(AA, AA)$ fails; $(AB, AA)$ succeeds $\implies \mathbf{1}$ valid pair.
     - $(x \notin I,\; y \notin I)$: $(AA, AA)$ fails; $(AA, AB)$, $(AB, AA)$, and $(AB, AB)$ all succeed $\implies \mathbf{3}$ valid pairs.

For each subset $I \subseteq V$, let $e(V \setminus I) := |\{e \in E : e \subseteq V \setminus I\}|$ be the number of edges with both endpoints outside $I$. Summing over all $2^n$ assignments to $\{v_x : x \in V\}$ yields
$$\#(P_t, G_t) = \sum_{I \in \mathrm{IS}(H)} 3^{\,t \cdot e(V \setminus I)} = P(3^t),$$
where
$$P(X) := \sum_{j=0}^{m} c_j X^j \in \mathbb{Z}[X], \qquad c_j := \bigl|\{I \in \mathrm{IS}(H) : e(V \setminus I) = j\}\bigr|.$$
In particular, $\emptyset \in \mathrm{IS}(H)$ gives $\#(P_t, G_t) \ge 3^{mt} \ge 1$, so every constructed instance $(P_t, G_t)$ is guaranteed consistent. Moreover,
$$P(1) = \sum_{j=0}^{m} c_j = |\mathrm{IS}(H)|.$$

#### Polynomial-Time Recovery of $|\mathrm{IS}(H)|$ by Exact Lagrange Interpolation
Query the counting oracle on $(P_t, G_t)$ for each $t = 1, 2, \dots, m + 1$.
- The $m + 1$ evaluation points $x_t := 3^t$ ($t = 1, \dots, m + 1$) are pairwise distinct positive integers, and $\deg(P) \le m$.
- Each instance $(P_t, G_t)$ has $|M_t \cup F_t| = 3n + 5mt \le 3n + 5m(m+1) = O(n + m^2)$ individuals and is constructed in deterministic time $O(n + m^2)$.
- By exact Lagrange interpolation at $X = 1$,
  $$|\mathrm{IS}(H)| = P(1) = \sum_{t=1}^{m+1} \#(P_t, G_t) \prod_{\substack{1 \le s \le m+1 \\ s \neq t}} \frac{1 - 3^s}{3^t - 3^s}.$$
- Every factor $|1 - 3^s|$ and $|3^t - 3^s|$ is bounded by $3^{m+1}$ (at most $O(m)$ bits), so each product numerator and denominator has $O(m^2)$ bits, and each oracle value satisfies $\#(P_t, G_t) \le 2^n \cdot 3^{m(m+1)}$ ($O(n + m^2)$ bits). Evaluating the sum in exact rational arithmetic runs in deterministic $\mathrm{poly}(n, m)$ time and outputs the exact integer $|\mathrm{IS}(H)|$.

Since the same count $\#(P_t, G_t)$ holds for every finite allele set $\mathcal{A} \supseteq \{A, B\}$, this proves both Theorem 1 and Corollary 1. $\square$

---

## 4. Exact Mechanical Verification (`verify.py`)

[verify.py](verify.py) is a self-contained, pure-integer script with an AST auditor enforcing `imports == {'ast', 'sys'}`, zero floats/complex constants, only `Add`/`Sub`/`Mult` in binary and augmented-assignment ops, and no bitwise `Invert`. Using zero divisions and zero modular arithmetic, it verifies:
1. All structural pedigree axioms (`M ∩ F = ∅`, disjoint `φ(f)`, `|φ(f)| = 1`, irreflexive `≺^+`, exactly `4` generations, `G(P_t)` connected, zero inbreeding loops, exact-or-missing `|G_t(u)| ∈ {1, |G_A|}`) on every constructed `(P_t, G_t)`.
2. Exact 2-allele zygote-table checks (including all `4` cases `(v_x, v_y) ∈ {AA, AB}^2` yielding counts `0, 1, 1, 3`), plus exact 3-allele (`{A, B, C}`) zygote-table and pedigree checks confirming zero leakage of extra allele `C` — on pedigrees **only at `t = 1`** (not `t = 2` for `K_2`): `K_2` and `P_3` (axiom check + factorized count + full direct backtracking) and `K_3` (axiom check + factorized count only; no 3-allele backtracking since `m = 3 > 2`).
3. **Full direct backtracking** over all complete consistent genotype assignments of `(P_t, G_t)` (for `t ≤ bt_max_t`, not just the formula) and exact factorized counts (for all `t = 1, ..., m + 1`) compared against the independent-set polynomial `∑_{I ∈ IS(H)} 3^{t · e(V \ I)}`, PLUS the exact **division-free integer Lagrange interpolation identity**
   $$|\mathrm{IS}(H)| \cdot \prod_{t=1}^{m+1} |D_t| = \sum_{t=1}^{m+1} (-1)^{t-1}\, \#(P_t, G_t) \cdot N_t \cdot \prod_{\substack{1 \le r \le m+1 \\ r \neq t}} |D_r|$$
   (where $N_t = \prod_{s \neq t} (3^s - 1)$ and $|D_t| = \prod_{s \neq t} |3^t - 3^s|$) on connected simple graphs:
   - `K_2` (`n=2, m=1`, `|IS|=3`, `t=1,2`) — direct full pedigree backtracking (`t=1,2`, `bt_checks=2`) + factorized check (`t=1,2`) + Lagrange.
   - `P_3` (`n=3, m=2`, `|IS|=5`, `t=1,2,3`) — direct full pedigree backtracking (`t=1,2,3`, `bt_checks=3`) + factorized check (`t=1,2,3`) + Lagrange.
   - `K_3` (`n=3, m=3`, **non-bipartite!** `|IS|=4`, `t=1,2,3,4`) — direct full pedigree backtracking (`t=1`, `bt_checks=1`) + factorized check (`t=1..4`) + Lagrange.
   - `C_4` (`n=4, m=4`, `|IS|=7`, `t=1..5`) — direct full pedigree backtracking (`t=1`, `bt_checks=1`) + factorized check (`t=1..5`) + Lagrange.
   - `C_5` (`n=5, m=5`, **non-bipartite!** `|IS|=11`, `t=1..6`) — factorized check (`t=1..6`, `bt_checks=0`, no direct backtracking) + Lagrange.
   - `K_4_minus_e` (`n=4, m=5`, **non-bipartite!** `|IS|=6`, `t=1..6`) — factorized check (`t=1..6`, `bt_checks=0`, no direct backtracking) + Lagrange.
   - `K_3_pendant` (`n=4, m=4`, **non-bipartite!** `|IS|=7`, `t=1..5`) — direct full pedigree backtracking (`t=1`, `bt_checks=1`) + factorized check (`t=1..5`) + Lagrange.
   - `K_4` (`n=4, m=6`, **non-bipartite!** `|IS|=5`, `t=1..7`) — factorized check (`t=1..7`, `bt_checks=0`, no direct backtracking) + Lagrange.
   *(Note: for `K_3`, `C_4`, and `K_3_pendant` (`m ∈ {3, 4}`), direct full backtracking runs only at `t = 1` (`bt_max_t = 1`), and for `C_5`, `K_4_minus_e`, and `K_4` (`m ∈ {5, 6}`), `bt_max_t = 0` so direct backtracking is skipped for all `t ≥ 1` (including `t = 1`). For every `t ∈ {1, ..., m + 1}` on all eight graphs, `verify.py` runs the exact factorized count — enumerating all `2^n` valid assignments to `{v_x}` times the independent product over all `mt` edge copies of brute-force per-gadget valid-pair counts (filtering `G_A` to valid children of `(v_x, AA)` and `(v_y, AA)`), avoiding traversal of up to `3^{mt}` valid edge-gadget extensions per independent set (`3^{2mt}` raw `(a, b)` genotype pairs for `k = 2`).)*

---

## 5. Non-Claims and Scope Boundaries

- **Children per individual & monogamy:** Every *family* in $P_t$ has at most $1$ child, but each variable individual $v_x$ mates with $t \cdot \deg_H(x) = O(m \cdot \Delta(H))$ distinct founders $s_{e,j}, s'_{e,j}$ (non-monogamous, as permitted by `BRICS-RS-05-28` Definition 1) and therefore has unboundedly many children across distinct families. $\#\mathrm{P}$-hardness under a constant bound on *children per individual* (e.g., $\le 2$ or $\le 3$; note $\le 1$ is in $\mathrm{FP}$ by Srba's Corollary 1), under monogamy, or for pedigrees with $\le 2$ or $\le 3$ generations is **not** claimed.
- **Turing reduction, not parsimonious:** $\#\mathrm{P}$-hardness uses a polynomial-time Turing (Cook) reduction making $m + 1$ oracle queries followed by exact Lagrange interpolation, not a parsimonious or counting-many-one reduction. (Assuming $\mathrm{FP} \neq \#\mathrm{P}$, this still settles Srba's Section 5 question in the negative.)
- **Source & verification scope:** Verified directly against `BRICS-RS-05-28` (the paywalled *FSTTCS 2005*, LNCS 3821 conference VoR was not inspected). This is an internally audited written proof with finite-instance exact integer verification — not external peer review and not formalized in Lean.
