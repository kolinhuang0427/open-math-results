# Polynomial-Time Translation from $\mathcal{N}$ to $\mathcal{S}$ (with Cuts) for $E = \emptyset$

**Resolves:** Conjecture in Alwen F. Tiu, Rajeev Goré, and Jeremy Dawson, *"A Proof Theoretic Analysis of Intruder Theories"*, `arXiv:1005.4508` (*Logical Methods in Computer Science* `6(3:12)2010`, `doi:10.2168/LMCS-6(3:12)2010`), `intruder.tex` lines 572–583:

> For the case where the equational theory is empty, we conjecture that the translation from natural deduction derivations to sequent calculus derivations (with cuts) can be done in polynomial time, as there are no duplication of derivation trees needed in the translation.

---

## 1. Setup for $E = \emptyset$

When $E = \emptyset$, the signature $\Sigma_E$ is empty (so the rule $f_I$ does not occur in $\mathcal{N}$), syntactic equality modulo $E$ ($\approx_E$) is literal syntactic identity ($\equiv$), every term is already in normal form ($\mathrm{norm}(M) = M$), and the only $E$-context is the empty hole $C[\,] = [\,]$ (so the rule `id` in $\mathcal{S}$ reduces to $M \in \Gamma$, matching `id` in $\mathcal{N}$, and the rule $\approx$ in $\mathcal{N}$ has identical premise and conclusion).

The rules of $\mathcal{N}$ (`intruder.tex` Fig. `\ref{fig:nat}`, L206–250) for $E = \emptyset$ are:
- `id`: from $M \in \Gamma$, derive $\Gamma \vdash M$.
- Constructors (`p_I`, `e_I`, `sign_I`, `blind_I`): from $\Gamma \vdash M$ and $\Gamma \vdash K$, derive $\Gamma \vdash \mathrm{op}(M, K)$ (for $\mathrm{op} \in \{\langle\cdot,\cdot\rangle, \mathrm{enc}, \mathrm{sign}, \mathrm{blind}\}$).
- `p_E` (left/right): from $\Gamma \vdash \langle M, N \rangle$, derive $\Gamma \vdash M$ (resp. $\Gamma \vdash N$).
- `e_E`: from $\Gamma \vdash \mathrm{enc}(M, K)$ and $\Gamma \vdash K$, derive $\Gamma \vdash M$.
- `sign_E`: from $\Gamma \vdash \mathrm{sign}(M, K)$ and $\Gamma \vdash \mathrm{pub}(K)$, derive $\Gamma \vdash M$.
- `blind_{E1}`: from $\Gamma \vdash \mathrm{blind}(M, K)$ and $\Gamma \vdash K$, derive $\Gamma \vdash M$.
- `blind_{E2}`: from $\Gamma \vdash \mathrm{sign}(\mathrm{blind}(M, R), K)$ and $\Gamma \vdash R$, derive $\Gamma \vdash \mathrm{sign}(M, K)$.
- `≈` (trivial when $E = \emptyset$): from $\Gamma \vdash M$, derive $\Gamma \vdash M$.

Note that in **every** rule of $\mathcal{N}$, the left-hand context $\Gamma$ is identical in all premises and in the conclusion.

For a term $M$, let $|M|$ denote its AST symbol count (names/variables have size $1$, $\mathrm{pub}(M)$ has size $1 + |M|$, binary constructors have size $1 + |M| + |N|$). For a sequent $\Gamma \vdash M$, let $|\Gamma \vdash M| = \sum_{A \in \Gamma} |A| + |M|$ (with $\Gamma$ stored as a finite list/multiset or set; the bound holds for both). For a derivation tree $\Pi$ with rule-application nodes $V(\Pi)$, write $n_r(\Pi) = |V(\Pi)|$, $|\Pi|$ for its height (max nodes along a root-to-leaf branch, matching `intruder.tex` L390), and
$$\|\Pi\| := \sum_{u \in V(\Pi)} |\Gamma_0 \vdash M_u|$$
for its total explicit symbol size (where $\Gamma_0$ is the common context and $M_u$ is the RHS of node $u$).

*(Note: in `sign_L`, `e_L`, `blind_{L1}`, `blind_{L2}`, `p_L` of `intruder.tex` Fig. `\ref{fig:msg}`, L271–297, the principal formula stays in the premise context, and in `sign_L` the side condition $K \equiv L$ holds automatically whenever $L = K$.)*

---

## 2. Theorem 1: Polynomial-Time Inductive Translation on Proof Trees

**Theorem 1.** Let $\Pi$ be any $\mathcal{N}$-derivation tree of $\Gamma_0 \vdash M_0$ with $E = \emptyset$. The single-pass top-down translation $\mathcal{T}(\Pi, \emptyset)$ produces a valid $\mathcal{S}$-derivation tree $\Pi'$ (with cuts, without `acut`) of $\Gamma_0 \vdash M_0$ satisfying:
1. $n_r(\Pi') \le 5\, n_r(\Pi)$ (no subderivation duplication);
2. $|\Pi'| \le 3\, |\Pi|$;
3. Every sequent $\Gamma' \vdash N$ occurring in $\Pi'$ satisfies $|\Gamma' \vdash N| \le |\Gamma_0| + 3 \sum_{u \in V(\Pi)} |M_u| \le 3\, \|\Pi\|$;
4. Total explicit symbol size $\|\Pi'\| \le 15\, n_r(\Pi)\, \|\Pi\| = O(\|\Pi\|^2)$;
5. $\Pi'$ is constructed in deterministic time $O(\|\Pi\|^2)$ on a RAM (and $O(\|\Pi\|^3)$ on a multi-tape Turing machine).

*(Remark: if one writes `e_L(\Pi_2'', id)` and `blind_{L1}(\Pi_2'', id)` directly instead of cutting with `e_L(id, id)` and `blind_{L1}(id, id)`, the rule bound sharpens to $n_r(\Pi') \le 3\, n_r(\Pi)$ and height to $|\Pi'| \le 2\,|\Pi|$; the theorem holds under Tiu's exact cut-based translation from `lm:nd-to-seq` L410–569, which we prove verbatim below!)*

### Definition of $\mathcal{T}(u, \Delta)$

Given a node $u \in V(\Pi)$ (with conclusion $\Gamma_0 \vdash M_u$) and a finite extra context list $\Delta$ of messages, write $\Gamma := \Gamma_0, \Delta$. We define $\mathcal{T}(u, \Delta)$ recursively as an $\mathcal{S}$-derivation of $\Gamma \vdash M_u$ (note: we pass $\Delta$ directly top-down instead of post-hoc weakening, eliminating repeated traversals!):

1. **`id` ($M_u \in \Gamma_0$):** Emit `id` deriving $\Gamma \vdash M_u$. (1 rule, height 1.)
2. **`≈` (premise $u_1$, $M_{u_1} \equiv M_u$):** Return $\mathcal{T}(u_1, \Delta)$. (0 new rules, +0 height.)
3. **Right constructors `op_I` ($u_1 : M, u_2 : K \Rightarrow \mathrm{op}(M, K)$):**
   Return $\mathrm{op}_R(\mathcal{T}(u_1, \Delta),\ \mathcal{T}(u_2, \Delta))$ deriving $\Gamma \vdash \mathrm{op}(M, K)$. (1 new rule, +1 height.)
4. **`p_E` ($u_1 : \langle M, N \rangle \Rightarrow M$; symmetrically for $N$):**
   Let $\Pi_1' = \mathcal{T}(u_1, \Delta)$ of $\Gamma \vdash \langle M, N \rangle$. Build
   $$\Pi_3 = \dfrac{\dfrac{}{\Gamma, \langle M, N \rangle, M, N \vdash M}\,\mathrm{id}}{\Gamma, \langle M, N \rangle \vdash M}\,p_L.$$
   Return $\mathrm{cut}(\Pi_1', \Pi_3)$ deriving $\Gamma \vdash M$. (2 new rules, height $\max(|\Pi_1'|, 2) + 1 \le |\Pi_1'| + 2$ since $|\Pi_1'| \ge 1$.)
5. **`e_E` ($u_1 : \mathrm{enc}(M, K),\ u_2 : K \Rightarrow M$):**
   Let $\Pi_1' = \mathcal{T}(u_1, \Delta)$ of $\Gamma \vdash \mathrm{enc}(M, K)$, and $\Pi_2'' = \mathcal{T}(u_2, \Delta, \mathrm{enc}(M, K))$ of $\Gamma, \mathrm{enc}(M, K) \vdash K$. Build
   $$\Pi_3 = \dfrac{\dfrac{}{\Gamma, \mathrm{enc}(M, K), K \vdash K}\,\mathrm{id} \qquad \dfrac{}{\Gamma, \mathrm{enc}(M, K), K, M, K \vdash M}\,\mathrm{id}}{\Gamma, \mathrm{enc}(M, K), K \vdash M}\,e_L.$$
   Return $\mathrm{cut}(\Pi_1',\ \mathrm{cut}(\Pi_2'', \Pi_3))$ deriving $\Gamma \vdash M$. (5 new rules, height $\max(|\Pi_1'| + 1,\ \max(|\Pi_2''|, 2) + 2) \le \max(|\Pi_1'|, |\Pi_2''|) + 3$ since $|\Pi_2''| \ge 1$.)
   *(Wait: check `e_L` exact syntax in `intruder.tex:276-278`: $\frac{\Gamma', \mathrm{enc}\,M\,K \vdash K \quad \Gamma', \mathrm{enc}\,M\,K, M, K \vdash N}{\Gamma', \mathrm{enc}\,M\,K \vdash N}$. Setting $\Gamma' = \Gamma, K$ matches identically!)*
6. **`sign_E` ($u_1 : \mathrm{sign}(M, K),\ u_2 : \mathrm{pub}(K) \Rightarrow M$):**
   Let $\Pi_1' = \mathcal{T}(u_1, \Delta)$ of $\Gamma \vdash \mathrm{sign}(M, K)$, and $\Pi_2'' = \mathcal{T}(u_2, \Delta, \mathrm{sign}(M, K))$ of $\Gamma, \mathrm{sign}(M, K) \vdash \mathrm{pub}(K)$. Build
   $$\Pi_3 = \dfrac{\dfrac{}{\Gamma, \mathrm{sign}(M, K), \mathrm{pub}(K), M \vdash M}\,\mathrm{id}}{\Gamma, \mathrm{sign}(M, K), \mathrm{pub}(K) \vdash M}\,\mathrm{sign}_L$$
   (valid since $K \equiv K$). Return $\mathrm{cut}(\Pi_1',\ \mathrm{cut}(\Pi_2'', \Pi_3))$. (4 new rules, height $\max(|\Pi_1'| + 1,\ \max(|\Pi_2''|, 2) + 2) \le \max(|\Pi_1'|, |\Pi_2''|) + 3$.)
7. **`blind_{E1}` ($u_1 : \mathrm{blind}(M, K),\ u_2 : K \Rightarrow M$):**
   Exact analog of `e_E` using `blind_{L1}` (5 new rules, height $\le \max(|\Pi_1'|, |\Pi_2''|) + 3$).
8. **`blind_{E2}` ($u_1 : \mathrm{sign}(\mathrm{blind}(M, R), K),\ u_2 : R \Rightarrow \mathrm{sign}(M, K)$):**
   Let $\Pi_1' = \mathcal{T}(u_1, \Delta)$ of $\Gamma \vdash \mathrm{sign}(\mathrm{blind}(M, R), K)$, and $\Pi_2'' = \mathcal{T}(u_2, \Delta, \mathrm{sign}(\mathrm{blind}(M, R), K))$ of $\Gamma, \mathrm{sign}(\mathrm{blind}(M, R), K) \vdash R$. Build
   $$\Pi_3 = \dfrac{\Pi_2'' \qquad \dfrac{}{\Gamma, \mathrm{sign}(\mathrm{blind}(M, R), K), \mathrm{sign}(M, K), R \vdash \mathrm{sign}(M, K)}\,\mathrm{id}}{\Gamma, \mathrm{sign}(\mathrm{blind}(M, R), K) \vdash \mathrm{sign}(M, K)}\,\mathrm{blind}_{L2}.$$
   Return $\mathrm{cut}(\Pi_1', \Pi_3)$. (3 new rules, height $\max(|\Pi_1'|, |\Pi_2''| + 2) + 1 \le \max(|\Pi_1'|, |\Pi_2''|) + 3$.)

### Proof of Bounds (1)–(5)

- **Soundness:** By structural induction on $u$, every case emits a valid $\mathcal{S}$-derivation of $\Gamma_0, \Delta \vdash M_u$. (In particular, `id` stays valid since $\Gamma_0 \subseteq \Gamma_0, \Delta$, and `sign_L` satisfies $K \equiv K$.) Setting $\Delta = \emptyset$ yields a valid $\mathcal{S}$-derivation $\Pi' = \mathcal{T}(\mathrm{root}(\Pi), \emptyset)$ of $\Gamma_0 \vdash M_0$.
- **(1) Rule count:** We show $n_r(\mathcal{T}(u, \Delta)) \le 5\, n_r(u)$ for every $u$ and $\Delta$ by structural induction. Note each recursive call is made on a **distinct** child premise of $u$ (zero duplication!), and the local rule overhead is $1$ (`id`), $0$ (`≈`), $1$ (`op_I`), $2$ (`p_E`), $5$ (`e_E`), $4$ (`sign_E`), $5$ (`blind_{E1}`), or $3$ (`blind_{E2}`), all $\le 5$. Summing over children gives $n_r(\mathcal{T}(u, \Delta)) \le 5 + \sum_i 5\, n_r(u_i) = 5\, n_r(u)$.
- **(2) Height:** By structural induction, $|\mathcal{T}(u, \Delta)| \le 3\, |u|$: base case `id` gives $1 \le 3$; each inductive case adds at most $3$ to the maximum child height (for `e_E`, `blind_{E1}`, `blind_{E2}`: check `e_E` height carefully! If $|\Pi_2''| = 1$, then $\max(1, 2) + 2 = 4 \le 3 \cdot 1 + 1 \le 3|u|$ since $|u| \ge 2$! In general, $\max(|\Pi_1'| + 1, \max(|\Pi_2''|, 2) + 2) \le \max(3|u_1| + 1, 3|u_2| + 2, 4) \le 3\max(|u_1|, |u_2|) + 3 = 3|u|$!).
- **(3) Added-context invariant & sequent size:** Let $A(u) := \sum_{v \in V(\Pi) \setminus V(u)} |M_v|$ be the sum of RHS sizes of all nodes strictly outside the subtree rooted at $u$. We prove by top-down induction on $u$ that when $\mathcal{T}(u, \Delta)$ is called,
  $$\sum_{F \in \Delta} |F| \;\le\; A(u).$$
  - At the root, $\Delta = \emptyset$ and $A(\mathrm{root}) = 0$.
  - For any recursive call on child $u_i$ of $u$, note $V(\Pi) \setminus V(u_i) \supseteq (V(\Pi) \setminus V(u)) \sqcup (V(u) \setminus V(u_i))$:
    - If $\Delta$ is unchanged (`≈`, `op_I`, `p_E`, or left premise $u_1$ of binary eliminations), then $\sum_{F \in \Delta} |F| \le A(u) \le A(u_i)$.
    - If $u_2$ is the right premise of `e_E`, `sign_E`, `blind_{E1}`, or `blind_{E2}`, the single added formula is $M_{u_1}$ (the conclusion of sibling premise $u_1 \in V(u) \setminus V(u_2)$!), so
      $$\sum_{F \in \Delta, M_{u_1}} |F| \;\le\; A(u) + |M_{u_1}| \;\le\; A(u_2).$$
  Now consider **any** sequent $\Gamma' \vdash N$ created locally at node $u$ (including all `id`, `p_L`, `e_L`, `sign_L`, `blind_{L1}`, `blind_{L2}`, `cut`, and `op_R` sequents):
  - Its context $\Gamma'$ equals $\Gamma_0, \Delta$ plus at most $4$ local formulas drawn from subterms of $M_{u_1}$ (and its RHS $N$ is either $M_u$ or a subterm of $M_{u_1}$).
  - Direct rule-by-rule check shows the sum of the local extra context and $|N|$ is always at most $3|M_{u_1}|$ (for eliminations) or $|M_u|$ (for `op_I`, `id`): in `e_E`, `enc(M,K), K, M, K` plus RHS `M` has size $1 + 3|M| + 3|K| \le 3(1 + |M| + |K|) = 3|M_{u_1}|$ (likewise for `blind_{E1}`); in `sign_E`, `sign(M,K), pub(K), M` plus RHS `M` has size $2 + 3|M| + 2|K| \le 3(1 + |M| + |K|) = 3|M_{u_1}|$; in `blind_{E2}`, `sign(blind(M,R),K), sign(M,K), R` plus RHS `sign(M,K)` has size $4 + 3|M| + 2|R| + 3|K| \le 3(2 + |M| + |R| + |K|) = 3|M_{u_1}|$; in `p_E`, `⟨M,N⟩, M, N` plus RHS `M` has size $1 + 3|M| + 2|N| \le 3(1 + |M| + |N|) = 3|M_{u_1}|$; and in `op_I`, `0` extra local formulas plus RHS `M_u` has size $|M_u| \le 3|M_u|$.
  - Since $u$ and $u_1$ lie in $V(u)$, which is disjoint from $V(\Pi) \setminus V(u)$, we get
    $$|\Gamma' \vdash N| \;\le\; |\Gamma_0| + A(u) + 3|M_{u_1}| + |M_u| \;\le\; |\Gamma_0| + 3 \sum_{v \in V(\Pi)} |M_v| \;\le\; 3\,\|\Pi\|.$$
- **(4) Total symbol size:** By (1) and (3), $\|\Pi'\| \le 5\, n_r(\Pi) \cdot 3\|\Pi\| = 15\, n_r(\Pi)\, \|\Pi\| = O(\|\Pi\|^2)$.
- **(5) Running time:** The algorithm visits each node $u \in V(\Pi)$ once, appending at most one pointer/term $M_{u_1}$ to $\Delta$ before recursing on $u_2$ (and popping on return), and emits at most $5$ sequents of size $\le 3\|\Pi\|$ in time $O(\|\Pi\|)$ per node — total deterministic time $O(n_r(\Pi)\,\|\Pi\|) = O(\|\Pi\|^2)$ on a RAM (and at most $O(\|\Pi\|^3)$ on a multi-tape Turing machine). $\square$

*(Remark on `intruder.tex` L572–583's informal phrasing: in fact, our bound holds both when $\Pi$ is a proof tree, Theorem 1, AND when $\Pi$ is a proof DAG with shared derivation nodes and shared subterms, Theorem 2 below!)*

---

## 3. Theorem 2: Proof DAGs and Shared Term DAGs (Zero Duplication)

**Theorem 2.** Let $\Pi$ be any $\mathcal{N}$-derivation **DAG** of $\Gamma_0 \vdash M_N$ with $E = \emptyset$, consisting of $N$ distinct nodes ordered topologically as $u_1, \dots, u_N$ (so every premise of $u_i$ has index $< i$, and $u_N$ has conclusion $M_N$). Define $\Gamma_i := \Gamma_0, M_1, \dots, M_{i-1}$ for $1 \le i \le N$. Then:
1. Each sequent $\Gamma_i \vdash M_i$ has a direct $\mathcal{S}$-derivation $\Sigma_i$ of at most $3$ rules and height at most $2$ (with zero recursion and zero weakening!).
2. Chaining $\Sigma_1, \dots, \Sigma_N$ with $N - 1$ `cut`s yields a valid $\mathcal{S}$-derivation **tree** $\Pi'$ of $\Gamma_0 \vdash M_N$ with:
   - rule count $n_r(\Pi') \le 4N - 1$;
   - total explicit symbol size $O(N \cdot (|\Gamma_0| + \sum_{i=1}^N |M_i|)) = O(\|\Pi\|^2)$;
   - if terms are stored as shared DAG pointers of total DAG size $d$ (with deduplicated conclusions so $N \le d$, or simply in terms of $N$ and $|\Gamma_0|$), then every sequent uses at most $|\Gamma_0| + N + 2$ term pointers, giving total pointer-symbol size $O(N(|\Gamma_0| + N))$ (and $O(d^2)$ when $N \le d$) and deterministic polynomial construction time!

*Proof.* For each $i \in \{1, \dots, N\}$, every premise conclusion of $u_i$ appears in $\Gamma_i$:
- **`id` ($M_i \in \Gamma_0$):** `id` ($\Gamma_i \vdash M_i$). (1 rule, height 1.)
- **`≈` (premise $M_a = M_i$, $a < i$):** `id` ($\Gamma_i \vdash M_i$, since $M_i \in \Gamma_i$). (1 rule, height 1.)
- **`op_I` (premises $M_a = M, M_b = K \in \Gamma_i$):** $\mathrm{op}_R(\mathrm{id}, \mathrm{id})$. (3 rules, height 2.)
- **`p_E` (premise $M_a = \langle M, N \rangle \in \Gamma_i$):** $p_L(\mathrm{id})$ ($\Gamma_i, M, N \vdash M$). (2 rules, height 2.)
- **`e_E` (premises $M_a = \mathrm{enc}(M, K), M_b = K \in \Gamma_i$):** $e_L(\mathrm{id}, \mathrm{id})$ ($\Gamma_i \vdash K$ and $\Gamma_i, M, K \vdash M$). (3 rules, height 2.)
- **`sign_E` (premises $M_a = \mathrm{sign}(M, K), M_b = \mathrm{pub}(K) \in \Gamma_i$):** $\mathrm{sign}_L(\mathrm{id})$ ($\Gamma_i, M \vdash M$). (2 rules, height 2.)
- **`blind_{E1}` (premises $M_a = \mathrm{blind}(M, K), M_b = K \in \Gamma_i$):** $\mathrm{blind}_{L1}(\mathrm{id}, \mathrm{id})$. (3 rules, height 2.)
- **`blind_{E2}` (premises $M_a = \mathrm{sign}(\mathrm{blind}(M, R), K), M_b = R \in \Gamma_i$):** $\mathrm{blind}_{L2}(\mathrm{id}, \mathrm{id})$. (3 rules, height 2.)

Now define $\Pi'_N := \Sigma_N$ (deriving $\Gamma_N \vdash M_N$), and for $i = N-1, N-2, \dots, 1$, define
$$\Pi'_i := \mathrm{cut}(\Sigma_i,\ \Pi'_{i+1})$$
(since $\Sigma_i$ derives $\Gamma_i \vdash M_i$ and $\Pi'_{i+1}$ derives $\Gamma_i, M_i \vdash M_N$, the cut derives $\Gamma_i \vdash M_N$). Then $\Pi'_1$ derives $\Gamma_1 = \Gamma_0 \vdash M_N$, uses at most $3N + (N-1) = 4N - 1$ rules, and every sequent has context $\Gamma_i$ plus at most $2$ local subterms (from `p_L`, `e_L`, `sign_L`, `blind_{L1}`, `blind_{L2}` — each obtained in $O(1)$ time as a child pointer of $M_a$ in the term DAG!). $\square$

---

## 4. Verification Summary

[verify.py](verify.py) (zero floats, zero `/`, pure stdlib, `.venv/bin/python -B -W error -u verify.py`) implements:
1. Full AST representation of intruder messages (`name`, `pub`, `pair`, `enc`, `sign`, `blind`).
2. Independent rule-by-rule soundness checkers for **both** $\mathcal{N}$ (`check_N`) and $\mathcal{S}$ (`check_S`, enforcing exact `intruder.tex` Fig. `\ref{fig:msg}` rules including `sign_L`'s $K \equiv L$ proviso and keeping principal formulas in premises).
3. Both translators: `translate_inductive` (Theorem 1) and `translate_dag_cut` (Theorem 2).
4. Exhaustive stress tests on:
   - a deep hand-crafted proof tree exercising **every single rule** (`id`, `p_I`, `p_E`, `e_I`, `e_E`, `sign_I`, `sign_E`, `blind_I`, `blind_{E1}`, `blind_{E2}`, `≈`),
   - a nested **exponentiation-prone** `e_E` / `sign_E` / `blind_{E2}` ladder of depth `10` (checking that rule count stays strictly $\le 5n_r$, height $\le 3h$, and every sequent size $\le 3\|\Pi\|$),
   - `200` randomly generated valid $\mathcal{N}$-derivations (`random.Random(2026)`) covering all rules, asserting `check_S`, exact conclusion match, rule/height/sequent/symbol bounds of **both** Theorems 1 and 2,
   - a **proof DAG** with exponential tree unfolding (`depth=8`, $2^8 = 256$ tree paths, only `9` DAG nodes!), confirming Theorem 2 compiles it into a valid $\mathcal{S}$-derivation tree with $\le 4 \cdot 9 - 1 = 35$ rules!
