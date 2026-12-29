# Proof: Recognizing Explicit-Wave CCQ Queries Is `coNP`-Complete

This settles the open problem in Rada Chirkova, *"Combined-Semantics Equivalence Is Decidable for a Practical Class of Conjunctive Queries"*, `arXiv:1308.4027v2` (v1 2013-08-19, v2 2014-08-13), Section `\ref{necess-equiv-condition}`, L1409 (extended journal version: *J. Comput. System Sci.* **82**(3):395–465, May 2016, `doi:10.1016/j.jcss.2015.11.001`).

## Definitions (from `arXiv:1308.4027v2`, L498–530, L805–827, L1049, L1393–1407)

A **copy-sensitive conjunctive query (CCQ query)** is $Q(\bar{X}) \leftarrow L, M$, where $L$ is a nonempty conjunction (bag) of relational atoms $p(\bar{S})$ and copy-sensitive atoms $p(\bar{S}; i)$ (with every copy variable $i$ occurring in a single atom of $L$), $Q$ is safe ($\bar{X}$ appears in $L$), and $M$ is a set of nondistinguished variables containing all copy variables $M_{\mathrm{copy}}$ of $L$; write $M_{\mathrm{noncopy}} := M \setminus M_{\mathrm{copy}}$. The **relational template** of $p(\bar{S}; i)$ is $p(\bar{S})$, and of $p(\bar{S})$ is $p(\bar{S})$.

The **copy-enhanced version** $Q_{ce}$ adds a fresh distinct copy variable to each relational atom of $Q$ (so if $Q$ has no relational atoms, $Q_{ce} = Q$). A **generalized containment mapping (GCM)** from $Q_{ce}$ to itself is a mapping $\varphi : \mathrm{terms}(Q_{ce}) \to \mathrm{terms}(Q_{ce})$ satisfying:
1. $\varphi(\bar{X}) = \bar{X}$ (pointwise on head variables),
2. $\varphi(c) = c$ for every constant $c$,
3. the core-set of $\varphi(L_{ce})$ is a subset of the core-set of $L_{ce}$ (i.e., for every atom $p(\bar{S}; i)$ in $Q_{ce}$, $p(\varphi(\bar{S}); \varphi(i))$ appears in $Q_{ce}$).

A GCM $\varphi$ is **noncopy-permuting** if $\varphi|_{M_{\mathrm{noncopy}}}$ is a bijection $M_{\mathrm{noncopy}} \to M_{\mathrm{noncopy}}$ (vacuously all GCMs when $M_{\mathrm{noncopy}} = \emptyset$). Two noncopy-permuting GCMs $\mu_1, \mu_2$ **agree on $M_{\mathrm{noncopy}}$** if $\mu_1(Y) = \mu_2(Y)$ for all $Y \in M_{\mathrm{noncopy}}$.

Query $Q$ is **explicit-wave** if either (1) $Q$ has at most one copy-sensitive subgoal, or (2) for every pair $(\mu_1, \mu_2)$ of noncopy-permuting GCMs from $Q_{ce}$ to itself agreeing on $M_{\mathrm{noncopy}}$, and every original copy-sensitive subgoal $s$ of $Q$, the atoms $\mu_1(s)$ and $\mu_2(s)$ have the same relational template.

---

## Main Theorem

**Theorem.** Deciding whether a given CCQ query $Q$ is an explicit-wave query is **$\mathsf{coNP}$-complete**. Hardness already holds for connected, Boolean ($\bar{X} = \emptyset$), copy-sensitive-only ($Q_{ce} = Q$) CCQ queries with $M_{\mathrm{noncopy}} = \emptyset$ over a fixed 4-predicate schema $\{e/2, f/1, h/2, a/2\}$.

### Proof

**Membership in $\mathsf{coNP}$.** (Already noted at L1409; included for completeness.) Given $Q$, $Q$ is *not* explicit-wave iff $Q$ has at least two copy-sensitive subgoals and there exist two mappings $\mu_1, \mu_2 : \mathrm{terms}(Q_{ce}) \to \mathrm{terms}(Q_{ce})$ such that both satisfy conditions (1)–(3) above, restrict to the same bijection on $M_{\mathrm{noncopy}}$, and satisfy $\mathrm{tmpl}(\mu_1(s)) \ne \mathrm{tmpl}(\mu_2(s))$ for some original copy-sensitive subgoal $s$ of $Q$. Constructing $Q_{ce}$ and verifying all conditions takes polynomial time, placing the complement in $\mathsf{NP}$ and the problem in $\mathsf{coNP}$.

**$\mathsf{coNP}$-hardness.** We give a deterministic log-space reduction from graph `3-COLORING` (complement: a graph $G$ is *not* 3-colorable iff $Q_G$ is explicit-wave). Let $G = (V, E)$ be a graph with $V = \{v_1, \dots, v_n\}$ ($n \ge 1$; if $V = \emptyset$, output a fixed non-explicit-wave query). Fix the 4-predicate schema $\{e/2, f/1, h/2, a/2\}$, constants $\{0, 1, 2, c_1, \dots, c_n\}$ (all distinct), and regular set variables $\{z, v_1, \dots, v_n\}$ (all distinct).

Define the Boolean CCQ query $Q_G() \leftarrow L_G, M_G$ where every atom below is copy-sensitive, each assigned its own fresh distinct copy variable collected in $M_G = M_{\mathrm{copy}}$ (so $M_{\mathrm{noncopy}} = \emptyset$, $\bar{X} = \emptyset$, and $Q_{G, ce} = Q_G$; for readability we suppress the unique copy variables):
1. **Color triangle ($K_3$):** $e(0, 1),\, e(1, 0),\, e(1, 2),\, e(2, 1),\, e(2, 0),\, e(0, 2)$.
2. **Input graph ($G$):** $e(v_j, v_k)$ and $e(v_k, v_j)$ for every edge $\{v_j, v_k\} \in E$ (including $e(v_k, v_k)$ if $G$ has a self-loop).
3. **Flag atoms:** $f(z)$ and $f(0)$.
4. **Link atoms:** $h(z, v_k)$ for all $1 \le k \le n$, and $h(0, 0),\, h(0, 1),\, h(0, 2)$.
5. **Pinning atoms:** $a(c_k, v_k),\, a(c_k, 0),\, a(c_k, 1),\, a(c_k, 2)$ for all $1 \le k \le n$.

Note that $Q_G$ is a valid, safe, connected CCQ query of size $O(|V| + |E|)$ constructed in deterministic log-space, has $5n + 2|E| - s + 11 \ge 16 \ge 2$ copy-sensitive subgoals (where $s$ is the number of self-loops in $E$, so condition (1) of explicit-wave fails), and has no duplicate relational templates. Thus every mapping $\mu$ on the regular variables and constants that preserves the set of relational templates extends uniquely to the copy variables (mapping each copy variable $i_s$ to the unique copy variable of the target atom matching $\mu(\mathrm{tmpl}(s))$); moreover, $\mu(M_G) \subseteq M_G$ holds automatically. Because $M_{\mathrm{noncopy}} = \emptyset$, every GCM from $Q_G$ to itself is noncopy-permuting and any two agree on $M_{\mathrm{noncopy}}$.

*(Remark: Condition (3) of GCM does not require injectivity on $M_{\mathrm{copy}}$; cf. `arXiv:1308.4027v2`, L825–826 and the witness at L4956–4958 mapping $Y_3, Y_4 \mapsto Y_3$.)*

We classify all GCMs $\mu : Q_G \to Q_G$:
- By condition (2), $\mu$ fixes every constant $0, 1, 2, c_1, \dots, c_n$.
- Since $f(z) \in L_G$ and the only $f$-atoms in $L_G$ are $f(z)$ and $f(0)$, we have $\mu(z) \in \{z, 0\}$.
- For every $1 \le k \le n$, since $a(c_k, v_k) \in L_G$ and the only $a$-atoms with first argument $c_k$ are $a(c_k, v_k), a(c_k, 0), a(c_k, 1), a(c_k, 2)$, we have $\mu(v_k) \in \{v_k, 0, 1, 2\}$.

Now split on the two possible values of $\mu(z)$:
- **Case 1: $\mu(z) = z$.** For every $1 \le k \le n$, $h(z, v_k)$ must map to an $h$-atom with first argument $z$. The only such atoms in $L_G$ are $\{h(z, v_j) : 1 \le j \le n\}$, so $\mu(v_k) \in V$. Since $V \cap \{v_k, 0, 1, 2\} = \{v_k\}$, we get $\mu(v_k) = v_k$ for all $k$. Hence the **unique** GCM with $\mu(z) = z$ is the identity $\mu = \mathrm{id}$.
- **Case 2: $\mu(z) = 0$.** For every $1 \le k \le n$, $h(z, v_k)$ must map to an $h$-atom with first argument $0$. The only such atoms in $L_G$ are $h(0, 0), h(0, 1), h(0, 2)$, so $\mu(v_k) \in \{0, 1, 2\}$ for all $k$. For every edge $\{v_j, v_k\} \in E$, $e(v_j, v_k)$ maps to $e(\mu(v_j), \mu(v_k))$; since the only $e$-atoms with both arguments in $\{0, 1, 2\}$ are the 6 pairs of distinct elements of $\{0, 1, 2\}$, we must have $\mu(v_j) \ne \mu(v_k)$. Thus $\mu|_V : V \to \{0, 1, 2\}$ is a proper 3-coloring of $G$.

Conversely, every proper 3-coloring $\chi : V \to \{0, 1, 2\}$ yields a valid GCM $\mu_\chi : Q_G \to Q_G$ defined by $\mu_\chi(z) = 0$, $\mu_\chi(v_k) = \chi(v_k)$ for $1 \le k \le n$, and identity on all constants (sending $K_3$-atoms to themselves, $G$-edge atoms to $K_3$-atoms since $\chi(v_j) \ne \chi(v_k)$, $f(z) \mapsto f(0)$, $f(0) \mapsto f(0)$, $h(z, v_k) \mapsto h(0, \chi(v_k))$, $h(0, x) \mapsto h(0, x)$, $a(c_k, v_k) \mapsto a(c_k, \chi(v_k))$, and $a(c_k, x) \mapsto a(c_k, x)$ for $x \in \{0, 1, 2\}$; copy variables map to the unique copy variables of the corresponding target atoms).

**Equivalence.**
- If $G$ is **not** 3-colorable, Case 2 is empty, so $\mathrm{id}$ is the sole GCM from $Q_G$ to itself. Every pair $(\mu_1, \mu_2)$ satisfies $\mu_1 = \mu_2 = \mathrm{id}$, so $\mu_1(s)$ and $\mu_2(s)$ have identical relational templates for all $s$; thus $Q_G$ is explicit-wave.
- If $G$ **is** 3-colorable via $\chi$, then $\mu_1 := \mathrm{id}$ and $\mu_2 := \mu_\chi$ are two noncopy-permuting GCMs agreeing on $M_{\mathrm{noncopy}} = \emptyset$, and on the original copy-sensitive subgoal $s = f(z; i_f)$ we have $\mathrm{tmpl}(\mu_1(s)) = f(z) \ne f(0) = \mathrm{tmpl}(\mu_2(s))$; thus $Q_G$ is **not** explicit-wave.

Therefore, $G$ is not 3-colorable $\iff$ $Q_G$ is explicit-wave, proving $\mathsf{coNP}$-hardness. $\blacksquare$

---

## Constant-Free Variants

**Corollary 1 (Constant-free, $M_{\mathrm{noncopy}} = \emptyset$).** Replacing the constants $0, 1, 2, c_1, \dots, c_n$ in $Q_G$ by head variables $\bar{X} = (r, g, b, c_1, \dots, c_n)$ leaves all arguments unchanged (GCM condition (1) fixes $\bar{X}$ pointwise in place of condition (2)), proving $\mathsf{coNP}$-completeness for constant-free, connected, copy-sensitive-only CCQ queries with $M_{\mathrm{noncopy}} = \emptyset$ over $\{e/2, f/1, h/2, a/2\}$.

**Corollary 2 (Constant-free and Boolean).** Over the fixed 6-predicate schema $\{e/2, f/1, h/2, a/2, t/1, p/2\}$ (for $n \ge 1$), take $\bar{X} = \emptyset$, set variables $\{z, v_1, \dots, v_n\}$, and $M_{\mathrm{noncopy}} = \{r, g, b, c_1, \dots, c_n\}$. Define $Q^{\mathrm{cf}}_G() \leftarrow L^{\mathrm{cf}}_G, M^{\mathrm{cf}}_G$ (all atoms copy-sensitive with fresh unique copy variables in $M_{\mathrm{copy}}$, $M^{\mathrm{cf}}_G = M_{\mathrm{noncopy}} \cup M_{\mathrm{copy}}$):
1. $K_3$ on $\{r, g, b\}$ and $G$ on $V$ via $e$;
2. $f(z)$ and $f(x)$ for all $x \in \{r, g, b\}$;
3. $h(z, v_k)$ for all $1 \le k \le n$, and $h(x, y)$ for all $x, y \in \{r, g, b\}$;
4. $a(c_k, v_k)$ and $a(c_k, x)$ for all $1 \le k \le n$ and $x \in \{r, g, b\}$;
5. $t(r), t(g), t(b)$ (unary color tags);
6. $p(c_1, c_2), p(c_2, c_3), \dots, p(c_{n-1}, c_n)$ (directed path on $\{c_1, \dots, c_n\}$; empty if $n = 1$).

*Proof.* Every noncopy-permuting GCM $\mu$ restricts to a bijection $\pi$ on $M_{\mathrm{noncopy}}$. By (5), $\pi$ maps $\{r, g, b\}$ bijectively onto $\{r, g, b\}$ (the only $t$-atoms), and hence also maps $\{c_1, \dots, c_n\}$ bijectively onto $\{c_1, \dots, c_n\}$. By (6), $\pi$ is an automorphism of the directed path $c_1 \to \cdots \to c_n$, forcing $\pi(c_k) = c_k$ for all $1 \le k \le n$ (and trivially for $n = 1$).

By (2), $\mu(z) \in \{z, r, g, b\}$. By (4) and $\mu(c_k) = c_k$, $\mu(v_k) \in \{v_k, r, g, b\}$ for all $k$.
- If $\mu(z) = z$, then (3) forces $\mu(v_k) \in V$, so $\mu(v_k) \in V \cap \{v_k, r, g, b\} = \{v_k\}$ for all $k$.
- If $\mu(z) \in \{r, g, b\}$, then (3) forces $\mu(v_k) \in \{r, g, b\}$ for all $k$, and (1) forces $\mu|_V : V \to \{r, g, b\}$ to be a proper 3-coloring of $G$.

Thus if $G$ is not 3-colorable, every pair $(\mu_1, \mu_2)$ of noncopy-permuting GCMs agreeing on $M_{\mathrm{noncopy}}$ satisfies $\mu_1(z) = \mu_2(z) = z$, $\mu_1(v_k) = \mu_2(v_k) = v_k$ for all $k$, and $\mu_1|_{M_{\mathrm{noncopy}}} = \mu_2|_{M_{\mathrm{noncopy}}}$, so $\mu_1 = \mu_2$ on all regular variables and $Q^{\mathrm{cf}}_G$ is explicit-wave. Conversely, if $\chi : V \to \{r, g, b\}$ is a proper 3-coloring, $\mu_1 = \mathrm{id}$ and $\mu_2$ defined by $\mu_2(z) = r$, $\mu_2(v_k) = \chi(v_k)$, and $\mu_2|_{M_{\mathrm{noncopy}}} = \mathrm{id}$ are noncopy-permuting GCMs agreeing on $M_{\mathrm{noncopy}}$ with $\mathrm{tmpl}(\mu_1(f(z; i_f))) = f(z) \ne f(r) = \mathrm{tmpl}(\mu_2(f(z; i_f)))$, so $Q^{\mathrm{cf}}_G$ is not explicit-wave. $\square$

---

## References

1. R. Chirkova, *Combined-Semantics Equivalence Is Decidable for a Practical Class of Conjunctive Queries*, `arXiv:1308.4027v2` (2013).
2. R. Chirkova, *Combined-semantics equivalence of conjunctive queries: Decidability and tractability results*, *J. Comput. System Sci.* **82**(3):395–465 (May 2016), `doi:10.1016/j.jcss.2015.11.001`.
3. R. Chirkova, *Combined-Semantics Equivalence and Minimization of Conjunctive Queries*, *The Computer Journal* **57**(5):775–795 (2013), `doi:10.1093/comjnl/bxt032`.
