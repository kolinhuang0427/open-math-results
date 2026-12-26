# Proof: NP-hardness of Single-Attribute, One-Connective POS with TCP-nets

## 1. Definitions (Matching Binshtok–Brafman–Domshlak–Shimony, *JAIR* **34**, 2009)

Let $\mathcal{S}$ be a finite set of items, each described by a set of attributes $\mathcal{X}$. Write $\mathcal{L}_{\mathcal{X}}$ for the propositional language generated from atomic item formulas $\{X = x : X \in \mathcal{X},\, x \in \mathrm{Dom}(X)\}$ using the logical connectives $\{\land, \lor, \neg\}$ (Section 2.1, p. 135; Section 5, p. 151). For $\phi \in \mathcal{L}_{\mathcal{X}}$ and $S \subseteq \mathcal{S}$, write
$$|\phi|(S) = |\{o \in S : o \models \phi\}|.$$
A *boolean set property* has the form $P = \langle |\phi|\,\mathrm{REL}\,c \rangle$, where $\phi \in \mathcal{L}_{\mathcal{X}}$, $\mathrm{REL}$ is a relational operator over integers (e.g. $=, \neq, <, \le, >, \ge$), and $c \in \mathbb{Z}^* = \{0, 1, 2, \dots\}$ is a non-negative integer; $P(S) = \mathsf{true}$ iff $|\phi|(S)\,\mathrm{REL}\,c$. An *empty set property* has $\phi \equiv \mathsf{true}$ (p. 152, fn. 5), so $|\mathsf{true}|(S) = |S|$.

The complexity parameters (Section 5, p. 151) are:
- $n = |\mathcal{S}|$, number of items;
- $a = |\mathcal{X}|$, number of attributes;
- $m = |\mathcal{P}|$, number of set properties (nodes of the TCP-net $\mathcal{N}$);
- $k$, maximum number of logical connectives ($\land, \lor, \neg$) in any set property formula $\phi$;
- $d = \max_{X \in \mathcal{X}} |\mathrm{Dom}(X)|$, maximum attribute domain size;
- $\mu = \max_{X \in \mathcal{X},\, x \in \mathrm{Dom}(X)} |\{o \in \mathcal{S} : o[X] = x\}|$, maximum multiplicity of any attribute value in $\mathcal{S}$.

Every instance constructed below has an **empty TCP-net** $\mathcal{N} = (\mathcal{P}, \emptyset)$ (no `cp-arcs`, `i-arcs`, or `ci-arcs`, hence trivially acyclic) together with an unconditional strict preference $p^*_P \succ \bar{p}^*_P$ on each binary property $P \in \mathcal{P}$, where $p^*_P \in \{\mathsf{true}, \mathsf{false}\}$ and $\bar{p}^*_P$ is the opposite Boolean value. Write $\mathbf{p}(S) = (P(S))_{P \in \mathcal{P}}$ and $\mathbf{p}^* = (p^*_P)_{P \in \mathcal{P}}$.

**Lemma 1 (Product dominance on an empty TCP-net).**
*For $\mathcal{N} = (\mathcal{P}, \emptyset)$ with unconditional preferences $p^*_P \succ \bar{p}^*_P$, a subset $S' \subseteq \mathcal{S}$ strictly dominates $S \subseteq \mathcal{S}$ (written $S' \succ_{\mathcal{N}} S$) if and only if $\mathbf{p}(S') \neq \mathbf{p}(S)$ and for every $P \in \mathcal{P}$, $P(S) = p^*_P \implies P(S') = p^*_P$. In particular, any subset $S^*$ with $\mathbf{p}(S^*) = \mathbf{p}^*$ strictly dominates every subset $S$ with $\mathbf{p}(S) \neq \mathbf{p}^*$.*

*Proof.* Under the semantics of Section 2.2 (pp. 136–137), each unconditional statement "$p^*_P$ is preferred to $\bar{p}^*_P$" induces a directed flip edge from any outcome vector $\mathbf{q}$ with $q_P = \bar{p}^*_P$ to the outcome vector obtained from $\mathbf{q}$ by setting $P$ to $p^*_P$ and keeping all other properties fixed. No other edges exist because $\mathcal{N}$ has no `cp-arcs`, `i-arcs`, or `ci-arcs`. Since every flip strictly decreases the count $|\{P \in \mathcal{P} : q_P \neq p^*_P\}|$, the transitive closure gives $\mathbf{q}' \succ_{\mathcal{N}} \mathbf{q}$ iff $\mathbf{q}' \neq \mathbf{q}$ and $\{P : q_P = p^*_P\} \subseteq \{P : q'_P = p^*_P\}$. Setting $\mathbf{q} = \mathbf{p}(S)$ and $\mathbf{q}' = \mathbf{p}(S')$ yields the claim. $\square$

We consider the three natural problem variants:
1. **Search `POS`** (the task of Theorem 2, p. 153): given $(\mathcal{S}, \mathcal{P}, \mathcal{N})$, output any preferentially undominated subset $S \subseteq \mathcal{S}$.
2. **`IDEAL-POS`** (decision): given $(\mathcal{S}, \mathcal{P}, \mathcal{N})$ with an empty TCP-net, does there exist $S \subseteq \mathcal{S}$ with $\mathbf{p}(S) = \mathbf{p}^*$?
3. **`IS-UNDOMINATED`** (decision): given $(\mathcal{S}, \mathcal{P}, \mathcal{N})$ and a subset $S_0 \subseteq \mathcal{S}$, is $S_0$ preferentially undominated?

Note that on an empty TCP-net, if an algorithm solves search `POS` in polynomial time, then given any instance we can run it to obtain an undominated subset $S$ and check in $O(n \cdot m)$ time whether $\mathbf{p}(S) = \mathbf{p}^*$. By Lemma 1, $\mathbf{p}(S) = \mathbf{p}^*$ iff `IDEAL-POS` is a YES-instance. Thus **NP-completeness of `IDEAL-POS` immediately implies NP-hardness of search `POS` under a single-call polynomial-time Turing reduction** (the exact same style of hardness proof as Theorem 2 of BBDS09, pp. 153–154).

---

## 2. Theorem 1: Relaxing Only $\mu = 1$ to $\mu = 2$ (Positive $\lor$-Only, `=`-Only)

**Theorem 1.** *With TCP-net preferences over binary set properties, `IDEAL-POS` is **NP-complete** and search `POS` is **NP-hard** (under polynomial-time Turing reduction) even when:*
1. *$a = 1$ (single attribute $X$),*
2. *$k \le 1$, and every property formula is strictly positive and uses only $\lor$ (no $\neg$, no $\land$),*
3. *no empty property is used,*
4. *$\mu \le 2$ (each attribute value appears in at most $2$ items),*
5. *every property uses only the equality operator `=`, and*
6. *the TCP-net $\mathcal{N}$ has no edges (all properties are unconditionally independent).*

*Proof.* Membership of `IDEAL-POS` in NP is immediate: guess $S \subseteq \mathcal{S}$ and verify $P(S) = p^*_P$ for every $P \in \mathcal{P}$ in polynomial time.

For NP-hardness, we give a polynomial-time many-one reduction from **Graph 3-Coloring** (Karp 1972): given a finite undirected graph $G = (V, E)$, decide whether there exists $c : V \to \{0, 1, 2\}$ with $c(u) \neq c(v)$ for all $\{u, v\} \in E$. (Duplicate edges may be removed in polynomial time without changing 3-colorability; if $G$ contains a self-loop $\{u, u\} \in E$, output the fixed NO-instance $\mathcal{S} = \emptyset$, $\mathrm{Dom}(X) = \{a\}$, $\mathcal{P} = \{\langle |X = a| = 1 \rangle\}$ preferring `true`, which satisfies conditions (1)–(6) with $k = 0$ and $\mu = 0$.)

Assume now that $G = (V, E)$ is simple, and fix an arbitrary orientation $(u, v)$ for each undirected edge $e = \{u, v\} \in E$ (so $u \neq v$). Define a single attribute $X$ with domain the disjoint union
$$\mathrm{Dom}(X) = \{v : v \in V\} \sqcup \{\bar{v} : v \in V\},$$
of size $2|V|$. Construct the item set $\mathcal{S}$ of size $4|V|$ by placing, for every $v \in V$:
- two items $o_{v,1}, o_{v,2}$ with $X(o_{v,1}) = X(o_{v,2}) = v$, and
- two items $o_{\bar{v},1}, o_{\bar{v},2}$ with $X(o_{\bar{v},1}) = X(o_{\bar{v},2}) = \bar{v}$.

Hence $a = 1$ and $\mu = 2$ (or $\mu = 0$ if $V = \emptyset$). For any $S \subseteq \mathcal{S}$ and $x \in \mathrm{Dom}(X)$, write $n_x(S) = |\{o \in S : X(o) = x\}| \in \{0, 1, 2\}$. Because $x$ appears exactly twice in $\mathcal{S}$, every tuple $(n_x)_{x \in \mathrm{Dom}(X)} \in \{0, 1, 2\}^{\mathrm{Dom}(X)}$ is realized by some subset $S \subseteq \mathcal{S}$.

Define the set of binary set properties $\mathcal{P}$ (of size $|V| + |E|$):
- For each vertex $v \in V$:
  $$P_v = \langle |X = v \lor X = \bar{v}| = 2 \rangle, \qquad \text{with } p^*_{P_v} = \mathsf{true}\ (\mathsf{true} \succ \mathsf{false}).$$
- For each oriented edge $e = (u, v) \in E$ ($u \neq v$):
  $$P_e = \langle |X = u \lor X = \bar{v}| = 2 \rangle, \qquad \text{with } p^*_{P_e} = \mathsf{false}\ (\mathsf{false} \succ \mathsf{true}).$$

Set $\mathcal{N} = (\mathcal{P}, \emptyset)$. All properties are syntactically distinct (for $u \neq v$, $\{u, \bar{v}\} \neq \{w, \bar{w}\}$ for all $w \in V$, and distinct oriented edges yield distinct pairs $\{u, \bar{v}\}$), every property is non-empty, strictly positive, uses a single connective $\lor$ ($k = 1$), uses only `=`, and has right-hand side $2 \in \mathbb{Z}^*$. The reduction clearly runs in polynomial time ($n = 4|V|$, $m = |V| + |E|$, $d = 2|V|$).

Because $\mathrm{Dom}(X)$ is a disjoint union, for any $x \neq y$ in $\mathrm{Dom}(X)$ and any $S \subseteq \mathcal{S}$, we have $|X = x \lor X = y|(S) = n_x(S) + n_y(S)$. Since $v \neq \bar{v}$ for all $v \in V$ and $u \neq \bar{v}$ for all $(u, v) \in E$:
- $P_v(S) = \mathsf{true} \iff n_v(S) + n_{\bar{v}}(S) = 2 \iff n_{\bar{v}}(S) = 2 - n_v(S)$.
- When $n_{\bar{v}}(S) = 2 - n_v(S)$, we have $P_e(S) = \mathsf{false} \iff n_u(S) + n_{\bar{v}}(S) \neq 2 \iff n_u(S) + 2 - n_v(S) \neq 2 \iff n_u(S) \neq n_v(S)$.

*Correctness:*
- ($\Rightarrow$) Suppose $S \subseteq \mathcal{S}$ satisfies $\mathbf{p}(S) = \mathbf{p}^*$. Define $c : V \to \{0, 1, 2\}$ by $c(v) = n_v(S)$. For each $v \in V$, $P_v(S) = \mathsf{true}$ implies $n_{\bar{v}}(S) = 2 - c(v)$. For each oriented edge $e = (u, v) \in E$, $P_e(S) = \mathsf{false}$ implies $c(u) + 2 - c(v) \neq 2$, so $c(u) \neq c(v)$. Thus $c$ is a proper 3-coloring of $G$.
- ($\Leftarrow$) Suppose $c : V \to \{0, 1, 2\}$ is a proper 3-coloring of $G$. Choose $S \subseteq \mathcal{S}$ containing exactly $c(v)$ of $\{o_{v,1}, o_{v,2}\}$ and exactly $2 - c(v)$ of $\{o_{\bar{v},1}, o_{\bar{v},2}\}$ for each $v \in V$ (both integers lie in $\{0, 1, 2\}$). Then $n_v(S) + n_{\bar{v}}(S) = 2$ for every $v \in V$, giving $P_v(S) = \mathsf{true}$; and for every oriented edge $e = (u, v) \in E$, $n_u(S) + n_{\bar{v}}(S) = c(u) + 2 - c(v) \neq 2$ since $c(u) \neq c(v)$, giving $P_e(S) = \mathsf{false}$. Thus $\mathbf{p}(S) = \mathbf{p}^*$.

By Lemma 1, search `POS` is NP-hard under polynomial-time Turing reduction. $\square$

**Corollary 1a (Uniform `true` $\succ$ `false` polarity).** *If $\mathrm{REL} \in \{=, \neq\}$ is permitted in place of $\{=\}$, the hardness in Theorem 1 holds with **every** property unconditionally preferring `true` $\succ$ `false`.*

*Proof.* Replace each edge property $P_e$ in Theorem 1 with $P'_e = \langle |X = u \lor X = \bar{v}| \neq 2 \rangle$ preferring `true` $\succ$ `false`. Then $P'_e(S) = \mathsf{true} \iff P_e(S) = \mathsf{false}$, so the proof is identical (and for a self-loop $\{u, u\}$, the fixed NO-instance already prefers `true` $\succ$ `false`). $\square$

*(Remark: Theorem 1 does not handle $P_v$ vs. $P_{uu}$ directly for self-loops because those two formulas would coincide with opposite preferences; handling self-loops via the fixed NO-instance avoids any collision. Notice also that for empty $G = (\emptyset, \emptyset)$, $\mathcal{S} = \emptyset$ and $\mathcal{P} = \emptyset$, and $S = \emptyset$ vacuously achieves $\mathbf{p}^*$, matching 3-colorability of the empty graph.)*

---

## 3. Theorem 2: Relaxing Only Positivity (Allowing $\neg$, Keeping $\mu = 1$)

**Theorem 2.** *With TCP-net preferences over binary set properties, `IDEAL-POS` is **NP-complete**, `IS-UNDOMINATED` is **coNP-complete**, and search `POS` is **NP-hard** (under polynomial-time Turing reduction) even when:*
1. *$a = 1$ (single attribute $X$),*
2. *$k \le 1$, using only $\lor$ and $\neg$ (no $\land$),*
3. *no empty property is used,*
4. *$\mu \le 1$ (no attribute value is repeated in $\mathcal{S}$),*
5. *every property uses only $\mathrm{REL} \in \{=, \ge\}$ (identical to BBDS09 Theorem 2),*
6. *the TCP-net $\mathcal{N}$ has no edges, and*
7. *every property unconditionally prefers `true` $\succ$ `false`.*

*Proof.* Membership of `IDEAL-POS` in NP is immediate (guess $S \subseteq \mathcal{S}$ and evaluate $\mathcal{P}$). Membership of `IS-UNDOMINATED` in coNP is immediate by Lemma 1: to refute undominance of $S_0$, guess $S' \subseteq \mathcal{S}$ and verify in polynomial time that $\mathbf{p}(S') \neq \mathbf{p}(S_0)$ and $P(S_0) = \mathsf{true} \implies P(S') = \mathsf{true}$ for all $P \in \mathcal{P}$.

We reduce from **Vertex Cover** (Karp 1972): given a finite undirected graph $G = (V, E)$ (deduplicating parallel edges in polynomial time) and an integer $K$, decide whether there exists $C \subseteq V$ with $|C| \le K$ such that every edge $e \in E$ has at least one endpoint in $C$.

Handle boundary values of $K$ directly:
- If $K < 0$: `VC` is NO. For `IDEAL-POS`, output $\mathcal{S} = \emptyset$, $\mathrm{Dom}(X) = \{d\}$, $\mathcal{P} = \{\langle |X = d| = 1 \rangle\}$ (preferring `true`). For `IS-UNDOMINATED`, output $\mathcal{S} = \emptyset$, $\mathcal{P} = \emptyset$, $S_0 = \emptyset$ (which is undominated, hence YES).
- If $K > |V|$ (or $K = |V|$ for `IS-UNDOMINATED`): `VC` is YES. For `IDEAL-POS`, output $\mathcal{S} = \emptyset$, $\mathcal{P} = \emptyset$ (satisfied by $\emptyset$). For `IS-UNDOMINATED`, output $\mathcal{S} = \{o_d\}$, $\mathrm{Dom}(X) = \{d\}$, $X(o_d) = d$, $\mathcal{P} = \{\langle |X = d| = 1 \rangle\}$ (preferring `true`), $S_0 = \emptyset$ (strictly dominated by $\{o_d\}$, hence NO).

Now assume $0 \le K \le |V|$ (and $0 \le K < |V|$ for `IS-UNDOMINATED`). Pick a fresh symbol $d \notin V$, set $\mathrm{Dom}(X) = V \sqcup \{d\}$, and construct $\mathcal{S} = \{o_v : v \in V\} \cup \{o_d\}$ with $X(o_v) = v$ and $X(o_d) = d$. Clearly $a = 1$, $\mu = 1$, $n = |V| + 1$, and $d_{\text{dom}} = |V| + 1$.

Define $\mathcal{P}$ (all binary, non-empty, $k \le 1$, $\mathrm{REL} \in \{=, \ge\}$, all unconditionally preferring `true` $\succ$ `false`, and $\mathcal{N} = (\mathcal{P}, \emptyset)$):
- $P_d = \langle |X = d| = 0 \rangle$ ($k = 0$),
- $P_K = \langle |\neg(X = d)| = K \rangle$ ($k = 1$, single $\neg$; note $K \in \mathbb{Z}^*$),
- for each edge $e = \{u, v\} \in E$:
  - if $u \neq v$: $P_e = \langle |X = u \lor X = v| \ge 1 \rangle$ ($k = 1$, single $\lor$),
  - if $u = v$ (self-loop): $P_e = \langle |X = u| \ge 1 \rangle$ ($k = 0$).

All properties are syntactically distinct (after deduplicating parallel edges), and the reduction runs in polynomial time ($m = 2 + |E|$).

For any $S \subseteq \mathcal{S}$, write $C_S = \{v \in V : o_v \in S\}$. Notice that for every $o \in \mathcal{S}$, $o \models \neg(X = d) \iff X(o) \neq d \iff o \in \{o_v : v \in V\}$, so $|\neg(X = d)|(S) = |C_S|$. Furthermore, for every $e = \{u, v\} \in E$, $P_e(S) = \mathsf{true} \iff C_S \cap \{u, v\} \neq \emptyset$. Thus:
$$\mathbf{p}(S) = \mathbf{p}^* \iff o_d \notin S,\ |C_S| = K,\ \text{and } C_S \text{ is a vertex cover of } G.$$

*Correctness for `IDEAL-POS`:*
- ($\Rightarrow$) If $\mathbf{p}(S) = \mathbf{p}^*$, then $C_S$ is a vertex cover of $G$ of size $K \le K$.
- ($\Leftarrow$) If $C \subseteq V$ is a vertex cover of $G$ with $|C| \le K \le |V|$, enlarge $C$ by adding any $K - |C|$ vertices from $V \setminus C$ to obtain a vertex cover $C'$ of size exactly $K$. Setting $S = \{o_v : v \in C'\}$ gives $o_d \notin S$, $|C_S| = K$, and $C_S \cap \{u, v\} \neq \emptyset$ for all $\{u, v\} \in E$, so $\mathbf{p}(S) = \mathbf{p}^*$.

By Lemma 1, search `POS` is NP-hard under polynomial-time Turing reduction.

*Correctness for `IS-UNDOMINATED` (when $0 \le K < |V|$):* Set $S_0 = \{o_v : v \in V\}$. Then $o_d \notin S_0$ so $P_d(S_0) = \mathsf{true}$; every edge $e = \{u, v\} \in E$ has $u \in V = C_{S_0}$ so $P_e(S_0) = \mathsf{true}$; and $|C_{S_0}| = |V| > K$ so $P_K(S_0) = \mathsf{false}$. Thus $P_K$ is the **unique** property falsified by $S_0$. By Lemma 1, a subset $S' \subseteq \mathcal{S}$ strictly dominates $S_0$ iff $\mathbf{p}(S') = \mathbf{p}^*$. Hence $S_0$ is undominated iff `IDEAL-POS` is NO iff $G$ has no vertex cover of size $\le K$. Since `VC` is NP-complete, `IS-UNDOMINATED` is coNP-complete. $\square$

---

## 4. Theorem 3: Relaxing Only the Empty-Property Ban (Keeping $\mu = 1$ and Positivity)

**Theorem 3.** *If the single binary empty property $\langle |\mathsf{true}| = K \rangle$ (which has $k = 0$ per BBDS09 p. 152, fn. 5) is allowed, then `IDEAL-POS` is **NP-complete**, `IS-UNDOMINATED` is **coNP-complete**, and search `POS` is **NP-hard** (under polynomial-time Turing reduction) even when $a = 1$, $k \le 1$, $\mu \le 1$, all properties are strictly positive ($\lor$ only — no $\neg$, no $\land$), use only $\mathrm{REL} \in \{=, \ge\}$, the TCP-net has no edges, and every property unconditionally prefers `true` $\succ$ `false`.*

*Proof.* Identical to Theorem 2 except, for $0 \le K \le |V|$, omit the dummy item $o_d$ and the property $P_d$ (so $\mathcal{S} = \{o_v : v \in V\}$, $\mathrm{Dom}(X) = V$), and replace $P_K$ with $P'_K = \langle |\mathsf{true}| = K \rangle$ ($k = 0$). Then $P'_K(S) = \mathsf{true} \iff |S| = K \iff |C_S| = K$, and for `IS-UNDOMINATED` ($0 \le K < |V|$) the subset $S_0 = \mathcal{S}$ satisfies every $P_e$ and falsifies only $P'_K$. All trivial boundary cases match Theorem 2 (using $\mathcal{S} = \emptyset, \mathrm{Dom}(X) = \{d\}, \mathcal{P} = \{\langle |X = d| = 1 \rangle\}$ for `IDEAL-POS` when $K < 0$, and $\mathcal{S} = \{o_d\}, \mathcal{P} = \{\langle |X = d| = 1 \rangle\}, S_0 = \emptyset$ for `IS-UNDOMINATED` when $K \ge |V|$). $\square$

---

## 5. Remarks

1. **Relationship to BBDS09 Table 4 (p. 157):** Table 4 imposes four restrictions simultaneously for tractability (Theorem 4): (1) $a = 1$, (2) $k = 1$ and positive, (3) no empty property, and (4) $\mu = 1$. Theorems 1, 2, and 3 show that dropping *any single one* of restrictions (4), (2), or (3) immediately yields NP-hardness (even with an empty TCP-net), while BBDS09 Theorem 1 (p. 151) already shows NP-hardness when relaxing restriction (1) to arbitrary $a$ with $d = 2, k = 0$ (using empty multi-valued `SUM` properties and `i`-arcs).
2. **Remaining uniform-positive subcase (not claimed as a theorem):** In the sole remaining variant where $a = 1$, $k = 1$, $\mu \ge 2$, every formula is strictly positive ($\lor$-only), no empty property is allowed, $\mathrm{REL} \subseteq \{=, <, \le, >, \ge\}$ (no $\neq$), the TCP-net is empty, and every property prefers `true` $\succ$ `false`, every constraint reduces to $n_x \in [l_x, u_x]$ or $n_x + n_y \in [l_{xy}, u_{xy}]$ (with $0 \le n_x \le m_x$). A conjunction of such constraints is an integer unit two-variable-per-inequality (UTVPI) system, whose feasibility is decidable in polynomial time (Jaffar, Maher, Stuckey, & Yap 1994; Lahiri & Musuvathi 2005); greedy inclusion in any fixed property order would then yield an undominated subset in polynomial time. (Note that Theorem 1 proves NP-hardness when unrestricted—e.g., $|E|$—properties may prefer `false` $\succ$ `true`, and Corollary 1a proves NP-hardness when $\neq$ is allowed; with only $1$—or $O(\log n)$—`false` $\succ$ `true` properties, branching on their values leaves only polynomially many integer UTVPI systems.)
3. **Minor note on BBDS09 Table 5 (p. 158):** The row translating $\langle |X = x_i \lor X = x_j| \ge 0 \rangle$ to $(\bar{v}_i \lor \bar{v}_j)$ is clearly a typographical error for $\langle |X = x_i \lor X = x_j| \le 1 \rangle$; it does not affect BBDS09 Theorem 4 ($\mu = 1$).
