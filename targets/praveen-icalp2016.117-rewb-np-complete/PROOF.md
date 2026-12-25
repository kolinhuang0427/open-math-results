# Proof: Query Evaluation for Bounded-Nesting REWBs ($E_i$ and $F_i$) is `NP`-complete for Every Fixed $i \ge 1$

Target: Open Problem in Section 4 (p. 117:10) and Section 5 (*Summary and Open Problems*, item 1) of M. Praveen and B. Srivathsan, *"Nesting Depth of Operators in Graph Database Queries: Expressiveness vs. Evaluation Complexity"*, *ICALP 2016*, *LIPIcs* **55**:117:1–117:14 (`doi:10.4230/LIPIcs.ICALP.2016.117`, `arXiv:1603.00658`).

**Theorem.** For every fixed integer $i \ge 1$, the query evaluation problem for expressions in $E_i$ — and likewise for expressions in $F_i$ — is **`NP`-complete**. (For $F_0$, the problem is in **`P`**.)

*Remark on the $\Sigma_i$ upper bound.* The paper proved $E_i \in \Sigma_i$ (Theorem 4.2 / `thm:complexityEvaluation`) by putting a nondeterministic guess over an oracle for $E_{i-1}$. However, REWB evaluation is purely existential (no negation or universal quantification over subexpressions; negations appear only in atomic data-value tests $a[c]$). Flattening the existential witnesses across all $i$ levels yields a single witness tree of size at most $(7 s^2 n)^i$, which is polynomial in $(s, n)$ for every fixed $i \ge 1$. (When $i$ is unbounded, $(7 s^2 n)^i$ becomes exponential, matching the known `PSPACE`-completeness of unrestricted REWBs.) Note also that in the paper's `appendix-query-evaluation.tex`, Lemma B.2 already bounds witness path length by $(k^2 n)^i$; below we give a completely self-contained proof (not relying on Proposition B.1 or Lemma B.2) that explicitly accounts for witness tree size, variable shadowing, $\varepsilon$-transitions, and deterministic verification in polynomial time.

---

## 1. Preliminaries & Size Measures

Let $G = (V, E)$ be a finite data graph with $n = |V| \ge 1$ (since an instance includes vertices $u, v \in V$) and $m = |E|$. Let $D_G \subseteq D$ be the finite set of data values occurring on edges of $G$ or in the range of the input valuation $\nu$.

For any REWB $r$, let $|r| \ge 1$ denote the number of nodes in its syntax tree:
- $|\varepsilon| = |a| = |a[c]| = 1$,
- $|r_1 + r_2| = |r_1 \cdot r_2| = |r_1| + |r_2| + 1$,
- $|r_1^*| = |a\downarrow_x(r_1)| = |r_1| + 1$.

Clearly $|r|$ is bounded by the input encoding length $|e_{\mathrm{in}}|$ of the query, and every subexpression $r'$ of $r$ satisfies $1 \le |r'| \le |r|$. Also, for any condition $c$ occurring in $r$ and any valuation $\nu$ whose domain contains $\mathrm{fv}(r)$ and whose values are drawn from $D_G$, testing $d, \nu \models c$ for $d \in D_G$ takes polynomial time in $|\mathrm{input}|$ (storing any value $d \in D_G$ takes at most $|\mathrm{input}|$ bits, and $|c| \le |\mathrm{input}|$).

Note on variable scoping and shadowing: in $a\downarrow_x(r_1)$, the binding $\nu[x \mapsto d]$ applies **only** inside $r_1$; outside $a\downarrow_x(r_1)$ (e.g., to the right of a concatenation $(a\downarrow_x(r_1))\cdot r_2$, or in other iterations of $(a\downarrow_x(r_1))^*$), the enclosing valuation $\nu$ is unchanged.

### Thompson $\varepsilon$-NFA Construction

For $f \in F_i$ ($i \ge 0$), define its *top-level atoms*:
- If $i = 0$, the atoms are the leaf subexpressions $\varepsilon, a, a[c]$ occurring in $f$.
- If $i \ge 1$, the atoms are the **maximal** $E_i$-subexpressions of $f$ (i.e., subexpressions belonging to $E_i$ that are not strictly contained in a larger $E_i$-subexpression of $f$; by the grammar $F_i ::= E_i \mid F_i+F_i \mid F_i\cdot F_i \mid F_i^*$, every occurrence of $+, \cdot, *$ outside these maximal $E_i$-subexpressions builds $F_i$ directly from them).

Let $\mathrm{size}_{\mathrm{top}}(f) \ge 1$ be the number of syntax-tree nodes of $f$ when each top-level atom is treated as a single leaf of size $1$. Clearly $1 \le \mathrm{size}_{\mathrm{top}}(f) \le |f|$.

Construct a standard Thompson $\varepsilon$-NFA $A(f) = (Q, \Sigma_{\mathrm{top}}, q_0, q_{\mathrm{acc}}, \Delta)$ (with $q_0 \neq q_{\mathrm{acc}}$) by induction on the top-level structure of $f$:
1. **Atom $e'$:** $Q = \{q_0, q_{\mathrm{acc}}\}$, $\Delta = \{(q_0, e', q_{\mathrm{acc}})\}$. (For $i = 0$ and atom $\varepsilon$, treat $\varepsilon$ as an $\varepsilon$-transition $(q_0, \varepsilon, q_{\mathrm{acc}})$.) Here $|Q| = 2 = 2\,\mathrm{size}_{\mathrm{top}}(e')$.
2. **$f_1 + f_2$:** Take disjoint $A(f_1), A(f_2)$, add fresh $q_0, q_{\mathrm{acc}}$, and add $\varepsilon$-transitions $q_0 \to q_{0,1}$, $q_0 \to q_{0,2}$, $q_{\mathrm{acc},1} \to q_{\mathrm{acc}}$, $q_{\mathrm{acc},2} \to q_{\mathrm{acc}}$. Here $|Q| = |Q_1| + |Q_2| + 2 \le 2(\mathrm{size}_{\mathrm{top}}(f_1) + \mathrm{size}_{\mathrm{top}}(f_2) + 1) = 2\,\mathrm{size}_{\mathrm{top}}(f_1+f_2)$.
3. **$f_1 \cdot f_2$:** Take disjoint $A(f_1), A(f_2)$, set $q_0 = q_{0,1}$, $q_{\mathrm{acc}} = q_{\mathrm{acc},2}$, and add $\varepsilon$-transition $q_{\mathrm{acc},1} \to q_{0,2}$. Here $|Q| = |Q_1| + |Q_2| \le 2\,\mathrm{size}_{\mathrm{top}}(f_1\cdot f_2)$.
4. **$f_1^*$:** Add fresh $q_0, q_{\mathrm{acc}}$ to $A(f_1)$, and add $\varepsilon$-transitions $q_0 \to q_{0,1}$, $q_0 \to q_{\mathrm{acc}}$, $q_{\mathrm{acc},1} \to q_{0,1}$, $q_{\mathrm{acc},1} \to q_{\mathrm{acc}}$. Here $|Q| = |Q_1| + 2 \le 2(\mathrm{size}_{\mathrm{top}}(f_1) + 1) = 2\,\mathrm{size}_{\mathrm{top}}(f_1^*)$.

In all cases, $|Q| \le 2\,\mathrm{size}_{\mathrm{top}}(f) \le 2|f|$, and $|\Delta| \le 4\,\mathrm{size}_{\mathrm{top}}(f) \le 4|f|$ (each node introduces at most $4$ new transitions).

**Lemma 1 (Product-graph characterization of $F_i$).** Fix $i \ge 0$, $f \in F_i$, a data graph $G = (V, E)$, and a valuation $\nu$ compatible with $f$. Define the directed graph $H(f, G, \nu)$ on vertex set $Q \times V$ with transitions:
- $((q, p), \varepsilon, (q', p))$ for every $(q, \varepsilon, q') \in \Delta$ and $p \in V$;
- $((q, p), e', (q', p'))$ for every $(q, e', q') \in \Delta$ and $p, p' \in V$ such that $\langle p, p' \rangle \in e'[\nu](G)$ (where for $i=0$, $e' = a$ means $\exists d \in D:\, (p, a, d, p') \in E$, and $e' = a[c]$ means $\exists d \in D:\, (p, a, d, p') \in E \land d, \nu \models c$).

Then for all $u, v \in V$,
$$\langle u, v \rangle \in f[\nu](G) \iff \text{there is a simple directed path from } (q_0, u) \text{ to } (q_{\mathrm{acc}}, v) \text{ in } H(f, G, \nu).$$
Any such simple path has length $\ell$ satisfying $1 \le \ell \le |Q|\cdot n - 1 < 2|f|n$.

*Proof.* First observe that because every top-level atom $e'$ is evaluated under the **same** fixed valuation $\nu$ (no binding inside $e'$ leaks into $f$), the semantics of $f$ under $\nu$ satisfies:
- $L(f_1+f_2, \nu) = L(f_1, \nu) \cup L(f_2, \nu)$,
- $L(f_1\cdot f_2, \nu) = L(f_1, \nu) \cdot L(f_2, \nu)$,
- $L(f_1^*, \nu) = \bigcup_{k \ge 0} (L(f_1, \nu))^k$.

By structural induction on the top-level syntax tree of $f$ (using the fact that $q_0$ has no incoming transitions and $q_{\mathrm{acc}}$ has no outgoing transitions in the sub-automata constructed by rules 1–4, except when a sub-automaton is embedded inside rule 4, which adds the back-edge $q_{\mathrm{acc},1} \to q_{0,1}$), a data word $w \in L(f, \nu)$ labels a path from $u$ to $v$ in $G$ iff there is a walk in $H(f, G, \nu)$ from $(q_0, u)$ to $(q_{\mathrm{acc}}, v)$ whose sequence of atom labels $e'_1, \dots, e'_t$ admits a decomposition $w = w_1 \cdots w_t$ with each $w_j \in L(e'_j, \nu)$ labeling the corresponding segment $p_{j-1} \leadsto p_j$ in $G$. In particular, $\langle u, v \rangle \in f[\nu](G)$ iff $(q_{\mathrm{acc}}, v)$ is reachable from $(q_0, u)$ in $H(f, G, \nu)$. (Check the $k=0$ case of $f_1^*$: the empty word $\varepsilon$ maps $u$ to $u$, matching the 1-step $\varepsilon$-transition $(q_0, u) \to (q_{\mathrm{acc}}, u)$.) Deleting any cycle from a walk preserves start, end, and validity of every remaining edge, yielding a simple path. Since $|Q \times V| \le 2|f|n$ and $q_0 \neq q_{\mathrm{acc}}$, any simple path from $(q_0, u)$ to $(q_{\mathrm{acc}}, v)$ has length $\ell$ with $1 \le \ell \le |Q|n - 1 < 2|f|n$. $\square$

**Corollary ($F_0 \in \mathrm{P}$).** For $f \in F_0$, $H(f, G, \nu)$ has at most $2|f|n$ vertices and at most $4|f|(n + m)$ edges (each atom $a$ or $a[c]$ tests edges $(p, a, d, p') \in E$ in time $O(|\mathrm{input}|)$). Running BFS from $(q_0, u)$ checks reachability of $(q_{\mathrm{acc}}, v)$ in deterministic polynomial time. $\square$

---

## 2. `NP` Membership for Every Fixed $i \ge 1$

For any tuple $(r, \nu, u, v)$ with $r \in E_i$ or $r \in F_i$ ($i \ge 0$), $\nu : \mathrm{fv}(r) \to D_G$, and $u, v \in V$, we recursively define a **valid witness tree** $W$ certifying $\langle u, v \rangle \in r[\nu](G)$:

- **Type `F0` ($r \in F_0$):** A single leaf node labeled `("F0", u, v)`. It is valid iff $(q_{\mathrm{acc}}, v)$ is reachable from $(q_0, u)$ in $H(r, G, \nu)$ (checked deterministically in polynomial time by the Corollary above).
- **Type `E` ($r \in E_i$, $i \ge 1$):**
  - If $r \in F_{i-1}$: a node labeled `("wrap", u, v)` with one child $W_1$, valid iff $W_1$ is a valid witness tree for $(r, \nu, u, v)$ (Type `F0` if $i=1$, Type `F` if $i \ge 2$).
  - If $r = r_1 + r_2$: a node labeled `("or", b, u, v)` ($b \in \{1, 2\}$) with one child $W_1$, valid iff $W_1$ is a valid Type `E` witness tree for $(r_b, \nu, u, v)$.
  - If $r = r_1 \cdot r_2$: a node labeled `("cat", w, u, v)` ($w \in V$) with two children $W_1, W_2$, valid iff $W_1$ is valid for $(r_1, \nu, u, w)$ and $W_2$ is valid for $(r_2, \nu, w, v)$.
  - If $r = a\downarrow_x(r_1)$: a node labeled `("bind", e_idx, u, v)` where $e_{\mathrm{idx}}$ identifies an edge $(u, a, d, w) \in E$, with one child $W_1$, valid iff $W_1$ is a valid Type `E` witness tree for $(r_1, \nu[x \mapsto d], w, v)$.
- **Type `F` ($r \in F_i$, $i \ge 1$):** A node labeled `("F", seq, u, v)` where `seq` is a sequence of $\ell$ transitions
  $$(q_0, p_0) \xrightarrow{\alpha_1} (q_1, p_1) \xrightarrow{\alpha_2} \cdots \xrightarrow{\alpha_\ell} (q_\ell, p_\ell)$$
  with $1 \le \ell \le 2|r|n - 1$, $(q_0, p_0) = (q_0(A(r)), u)$, $(q_\ell, p_\ell) = (q_{\mathrm{acc}}(A(r)), v)$, and for each $t \in [\ell]$:
  - either $(q_{t-1}, \varepsilon, q_t) \in \Delta(A(r))$ and $\alpha_t = \varepsilon$ and $p_t = p_{t-1}$,
  - or $(q_{t-1}, e'_t, q_t) \in \Delta(A(r))$ for a top-level atom $e'_t \in E_i$ of $r$, $\alpha_t = e'_t$, and the node carries a child $W_t$ which is a valid Type `E` witness tree for $(e'_t, \nu, p_{t-1}, p_t)$.

*(Note: in verifying the witness tree, each node does not even need to store $\nu$; the deterministic verifier reconstructs the current valuation $\nu$ on the fly by starting from the input $\nu$ and applying $\nu[x \mapsto d]$ only while recursing into a `bind` child, restoring $\nu$ upon return. At every node, $\mathrm{dom}(\nu) \subseteq \mathrm{dom}(\nu_{\mathrm{in}}) \cup \mathrm{vars}(e_{\mathrm{in}})$ and all values lie in $D_G$.)*

**Soundness & Completeness.** By immediate induction on $(i, \text{syntax tree of } r)$ using Definition 2.2 (for `E`) and Lemma 1 (for `F`), there exists a valid witness tree for $(r, \nu, u, v)$ if and only if $\langle u, v \rangle \in r[\nu](G)$.

**Polynomial witness-size bound (Lemma 2).** Define the total node count $|W|$ of a witness tree as $1$ for each node (including the root of each `F`, `F0`, `wrap`, `or`, `cat`, `bind` node) plus the sum of node counts of its children. For all $i \ge 0$, $s \ge 1$, and $n \ge 1$:
- If $r \in F_i$ with $|r| \le s$ has a valid witness tree, then it has one with $|W| \le (7 s^2 n)^i$.
- If $i \ge 1$ and $r \in E_i$ with $|r| \le s$ has a valid witness tree, then it has one with $|W| \le 2s\,(7 s^2 n)^{i-1}$.

*Proof by induction on $i$.*
- **Base ($i = 0$):** Every `F0` witness tree is a single leaf, so $|W| = 1 = (7 s^2 n)^0$.
- **Inductive step ($i \ge 1$), assuming the $F_{i-1}$ bound $|W_f| \le (7 |f|^2 n)^{i-1}$:**
  1. **Bound for $E_i$:** Let $r \in E_i$ with $|r| \le s$, and let $W$ be a valid witness tree obtained by choosing minimal-size valid witness trees at every `wrap` leaf (i.e., maximal $F_{i-1}$-subexpressions of $r$). Let $k_{\mathrm{int}}$ be the number of internal (`or`, `cat`, `bind`) nodes of $W$, and let $f_1, \dots, f_p$ be the $F_{i-1}$-subexpressions at the `wrap` nodes of $W$, with corresponding child witness trees $W_1, \dots, W_p$. Since each internal node and each `wrap` leaf corresponds to disjoint nodes of the syntax tree of $r$ (the `or` rule descends into only one child, `cat` into disjoint subtrees, `bind` into its unique child), we have:
     $$k_{\mathrm{int}} + \sum_{j=1}^p |f_j| \le |r| \le s.$$
     In particular, since $|f_j| \ge 1$, we also have $k_{\mathrm{int}} + p \le s$. Therefore:
     $$|W| = k_{\mathrm{int}} + p + \sum_{j=1}^p |W_j| \le s + \sum_{j=1}^p (7 |f_j|^2 n)^{i-1}.$$
     - If $i = 1$: $\sum_{j=1}^p (7 |f_j|^2 n)^0 = p \le s$, so $|W| \le 2s = 2s\,(7 s^2 n)^0$.
     - If $i \ge 2$: let $d = 2(i-1) \ge 2$. Since $|f_j| \ge 1$, $\sum_{j=1}^p |f_j|^d \le \bigl(\sum_{j=1}^p |f_j|\bigr)^d \le s^d$, so
       $$\sum_{j=1}^p (7 |f_j|^2 n)^{i-1} \le (7 s^2 n)^{i-1}.$$
       Since $s \ge 1$ and $n \ge 1$, we have $(7 s^2 n)^{i-1} \ge 1$, so $s \le s(7 s^2 n)^{i-1}$ and $(7 s^2 n)^{i-1} \le s(7 s^2 n)^{i-1}$, giving
       $$|W| \le s + (7 s^2 n)^{i-1} \le 2s\,(7 s^2 n)^{i-1}.$$
  2. **Bound for $F_i$:** Let $r \in F_i$ with $|r| \le s$. By Lemma 1, if $\langle u, v \rangle \in r[\nu](G)$, there is a simple path in $H(r, G, \nu)$ of length $\ell \le 2|r|n - 1 < 2sn$. Every non-$\varepsilon$ transition along this path is labeled by some top-level atom $e'_t \in E_i$ with $|e'_t| \le |r| \le s$, which by part (1) admits a valid witness tree $W_t$ of size $|W_t| \le 2s(7 s^2 n)^{i-1}$. Hence the resulting `F` witness tree $W$ satisfies:
     $$|W| \le 1 + \ell \cdot \bigl(1 + 2s(7 s^2 n)^{i-1}\bigr) \le 1 + 2sn + 4s^2 n\,(7 s^2 n)^{i-1}.$$
     *(Note: we counted $1$ per step for the edge metadata even though edges are stored inside the `F` node's `seq` field, so the bound holds even if each transition record counts as a separate node.)*
     Since $s \ge 1$, $n \ge 1$, and $(7 s^2 n)^{i-1} \ge 1$, we have $1 + 2sn \le 3s^2 n \le 3s^2 n(7 s^2 n)^{i-1}$, and thus
     $$|W| \le (3 + 4)\,s^2 n\,(7 s^2 n)^{i-1} = (7 s^2 n)^i.$$
This completes the induction. $\square$

**Verification time.** Fix $i \ge 1$. On an input $(G, e, \nu, \langle u, v \rangle)$ of bit-length $L$ (with $n \le L$, $m \le L$, $s = |e| \le L$), a valid witness tree $W$ has at most $(7 s^2 n)^i \le 7^i L^{3i}$ nodes, each storing $O(\log L)$ bits (a tag, branch bit, vertex id, edge id, or transition index in $A(r)$). The deterministic verifier checks the root label, validates every transition in `seq` against the Thompson automaton $A(r)$ (constructed in $O(s)$ time), verifies edge labels/data values at `bind` nodes, and runs polynomial-time BFS on $H(f_0, G, \nu)$ at each `F0` leaf. Total witness length and verification time are both bounded by $\mathrm{poly}(L)$ (with degree depending only on the fixed constant $i$). Hence query evaluation for both $E_i$ and $F_i$ belongs to **`NP`** for every fixed $i \ge 1$. $\square$

*(Remark: This immediately also places $E_i$ and $F_i$, parameterized by query size $k = |e|$, inside `para-NP` for every fixed $i \ge 1$.)*

---

## 3. `NP`-hardness for Every Fixed $i \ge 1$

By the paper's Theorem 4.6 (`ICALP 2016`, p. 117:9), evaluating $E_1$ queries is already `NP`-hard (even over a fixed 4-letter alphabet). For complete self-containment (over general finite alphabets $\Sigma$), we also record a 5-line direct reduction from `3-SAT` to $E_1$:

Given a `3-SAT` formula $\varphi = \bigwedge_{r=1}^M C_r$ over variables $x_1, \dots, x_N$:
- If any clause $C_r$ is empty, output a trivial NO-instance ($V = \{u, v\}$, $u \neq v$, $E = \emptyset$, $e = \varepsilon$, $\nu = \emptyset$).
- If $N = 0$ and $M = 0$, output a trivial YES-instance ($V = \{u\}$, $E = \emptyset$, $e = \varepsilon$, $\nu = \emptyset$, pair $\langle u, u \rangle$).
- Otherwise ($N \ge 1$), set $\Sigma = \{t, c_1, \dots, c_N\}$ and use data values $\{0, 1\} \subset D$. Construct the acyclic data graph $G_\varphi$ with vertices $v_0, v_1, \dots, v_N = w_0, w_1, \dots, w_M$:
  - For each $a \in [N]$, add two edges $(v_{a-1}, t, 0, v_a)$ and $(v_{a-1}, t, 1, v_a)$.
  - For each $r \in [M]$ and each literal $\ell \in C_r$, add edge $(w_{r-1}, c_a, 1, w_r)$ if $\ell = x_a$, or $(w_{r-1}, c_a, 0, w_r)$ if $\ell = \neg x_a$ (deduplicating parallel identical edges).
- Set $\nu = \emptyset$ and define $e_\varphi \in E_1$ (in fact star-free!) by:
  $$e_\varphi = t\downarrow_{x_1}\!\Big(t\downarrow_{x_2}\!\Big(\cdots\, t\downarrow_{x_N}\!\big(f_1 \cdot f_2 \cdots f_M\big)\cdots\Big)\Big),$$
  where $f_r = \sum_{a : x_a \in C_r \text{ or } \neg x_a \in C_r} c_a[x_a^=]$ (and $f_1\cdots f_M := \varepsilon$ if $M = 0$).

Clearly $|V(G_\varphi)| = N + M + 1$, $|E(G_\varphi)| \le 2N + 3M$, $|e_\varphi| = O(N + M)$, and $\langle v_0, w_M \rangle \in e_\varphi[\emptyset](G_\varphi)$ iff there exists an assignment $\alpha : \{x_1, \dots, x_N\} \to \{0, 1\}$ (chosen along $v_0 \to \dots \to v_N$) such that for every clause $r \in [M]$, some edge $(w_{r-1}, c_a, b, w_r)$ satisfies $b = \alpha(x_a)$, i.e., $\alpha$ satisfies $C_r$.

Finally, by the inductive grammar in Section 3 of the paper,
$$E_1 \subseteq F_1 \subseteq E_2 \subseteq F_2 \subseteq \cdots \subseteq E_i \subseteq F_i \subseteq \cdots$$
syntactically. Hence every $E_i$ and every $F_i$ ($i \ge 1$) is `NP`-hard. Combining with Section 2, both $E_i$ and $F_i$ are **`NP`-complete** for every fixed integer $i \ge 1$. $\square$

---

## Verification

[verify.py](verify.py) (zero-float, AST-clean, exit `0` under `.venv/bin/python -B -W error -u`) verifies:
1. Exact REWB semantics evaluator (direct memoized recursion, handling variable shadowing, nested stars, $\varepsilon$-loops, and Boolean conditions) agrees with our Thompson product-graph `F0`/`F_i` evaluator and with our recursive witness-tree builder + independent deterministic witness-tree verifier across $E_1, F_1, E_2, F_2, E_3, F_3$ (including Def. 3.1 expressions $r_1, r_2, r_3$, variable shadowing, nested stars, Boolean conditions $x^= \land y^{\neq}$, and the paper's universal quantifier gadget $G_1, e_1$ from Lemma 4.9!).
2. Every constructed witness tree strictly satisfies the exact bounds $|W| \le 2s(7 s^2 n)^{i-1}$ (for $E_i$) and $|W| \le (7 s^2 n)^i$ (for $F_i$), and the inductive algebraic inequalities themselves are checked over a grid of $(i, s, n)$.
3. The `3-SAT` $\to E_1$ reduction matches brute-force `3-SAT` satisfiability on corner cases (empty formula, $M=0$, empty clause, tautology, duplicate literals, UNSAT/SAT 3-CNF) and 120 random `3-SAT` instances, confirming syntactic membership in $E_1$.
