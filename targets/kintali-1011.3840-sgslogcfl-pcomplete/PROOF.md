# Proof that $\mathbf{SGSLogCFL} = \mathbf{P}$ (`SGUSTREAL` is $\mathbf{P}$-Complete for $k = 2$)

**Target:** Shiva Kintali, *"Realizable Paths and the $\mathbf{NL}$ vs $\mathbf{L}$ Problem"*, `arXiv:1011.3840v1` (16 Nov 2010; `ECCC TR10-158`), §4.1 (`defn:symgapreal`), §6 (`cor:symmetric-square`, `thm:parallel-log2n`, §6.2–6.3), §7 (`thm:sgslogcfl-space-lognloglogn`), and §8 (Open Problems, Bullets 1 & 5).

## Main Theorem

**Theorem 1 ($\mathbf{P}$-completeness of `SGUSTREAL` at $k = 2$).**
The problem `SGUSTREAL` (§4.1 of `arXiv:1011.3840v1`, unbounded walks) is **$\mathbf{P}$-complete under deterministic logspace many-one reductions**, even when restricted to:
1. $k = 2$ vertex labels $\{\alpha_1, \alpha_2\}$,
2. no $\epsilon$-edges (all edges are symmetric `push`/`pop` pairs), and
3. simple bipartite undirected graphs (no self-loops, no parallel edges).

Consequently, **$\mathbf{SGSLogCFL} = \mathbf{P}$**.

*(Contrast with $k = 1$: in `targets/kintali-1011.3840-positive-balanced-nl/`, the walk semantics of `1SGUSTREAL` yields $\mathbf{1SGSLogCFL}_{\mathrm{walk}} = \mathbf{L}$. Thus there is a sharp phase transition from $\mathbf{L}$ at $k = 1$ to $\mathbf{P}$ at $k = 2$.)*

**Corollary 2 (Consequences for `arXiv:1011.3840v1` §6–§8).**
1. **Theorem 7.1 (`thm:sgslogcfl-space-lognloglogn`):** The claim $\mathbf{SGSLogCFL} \subseteq \mathrm{DSPACE}(\log n \log\log n)$ holds **if and only if** $\mathbf{P} \subseteq \mathrm{DSPACE}(\log n \log\log n)$ (which contradicts the standard space-time belief; moreover, the algorithm fails to compute $\mathcal{G}^*$, see §6 below).
2. **Corollary 6.3 (`cor:symmetric-square`), Theorem 6.1 (`thm:parallel-log2n`), and §6.2–6.3:** Computing $\mathcal{G}^* = \langle \Upsilon^*, \mathcal{E}^* \rangle$ in $O(\log n)$ rounds of `SymmetricSquare` (or in `CREW`/`EREW PRAM` time $O(\log^2 n)$, $O(\log^{3/2} n)$, or $O(\log n \log\log n)$ with $\mathrm{poly}(n)$ processors) implies $\mathbf{P} \subseteq \mathbf{NC}^2$ (resp. $\mathbf{P} \subseteq \mathbf{NC}$).
3. **§8 Bullet 1 (L853):** $\mathbf{SGSLogCFL} \in \mathbf{L} \iff \mathbf{P} = \mathbf{L}$, and $\mathbf{SGSLogCFL} \in \mathbf{SC}^2 \iff \mathbf{P} \subseteq \mathbf{SC}^2$.
4. **§8 Bullet 5 (L861):** Since $\mathbf{SGSLogCFL} = \mathbf{P}$, it is characterized by logspace-uniform polynomial-size Boolean circuits; $\mathbf{SGSLogCFL}$ equals $\mathbf{NL}$ (resp. $\mathbf{LogDCFL}$) iff $\mathbf{P} = \mathbf{NL}$ (resp. $\mathbf{P} = \mathbf{LogDCFL}$), and $\mathbf{SGSLogCFL} \subseteq \mathbf{DET} \iff \mathbf{P} \subseteq \mathbf{DET}$.

---

## Proof Overview

We give a completely self-contained chain of logspace many-one reductions (requiring no external black boxes, not even Avenhaus–Madlener 1984 — which we cite only as classical context for `FGMP`):
$$\mathrm{MCVP} \;\le_{\mathrm{L}}\; \mathrm{FGMP} \;\le_{\mathrm{L}}\; \mathrm{FGMP}(F_2) \;\le_{\mathrm{L}}\; \mathrm{SGUSTREAL}_{k=2,\text{no-}\epsilon,\text{bipartite}} \;\in\; \mathbf{P}.$$

Note on conventions: in `arXiv:1011.3840v1` §4.1 (L411), "path" denotes a walk (vertices may repeat), matching §4.4 (L490: *"The path $P$ may not be a simple path"*), §5 (transitive closure $\mathcal{G}^*$), and Appendix C. A `push`-edge from $u$ to $v$ means $L_E(u, v) = push$ and $L_E(v, u) = pop$.

---

## Step 1: Equivalence-Relation Characterization and $\mathbf{SGUSTREAL} \in \mathbf{P}$

Let $\mathcal{G} = (V, E, L_V, L_E)$ be an instance of `SGUSTREAL` with $n = |V|$ vertices, labels $L_V : V \to \{\alpha_1, \dots, \alpha_k\}$, and symmetric edge labels $L_E : E \to \{push, pop, \epsilon\}$. For $u, v \in V$, write $u \leftrightsquigarrow v$ if there is a walk from $u$ to $v$ whose alternating vertex-edge label string is realizable with symmetric gap (`defn:symgapreal`, L415–424).

Define $\equiv$ to be the **smallest equivalence relation** on $V$ such that every equivalence class is monochromatic under $L_V$ (i.e., $u \equiv v \implies L_V(u) = L_V(v)$) and the following closure rules hold:
- **(E0)** If $L_E(u, v) = \epsilon$ and $L_V(u) = L_V(v)$, then $u \equiv v$.
- **(P1)** If $L_E(u, c) = push$, $L_E(u', c') = push$, $u \equiv u'$, and $L_V(c) = L_V(c')$, then $c \equiv c'$.
- **(P2)** If $L_E(c, u) = pop$, $L_E(c', u') = pop$, $c \equiv c'$, and $L_V(u) = L_V(u')$, then $u \equiv u'$.

*(Note that (P1) and (P2) are equivalent to the standard Stallings folding rules on the quotient graph $\mathcal{G} / {\equiv}$: for each class $[u]$ and target label $\alpha_j$, all $push$-neighbors of $[u]$ with label $\alpha_j$ collapse into one class, and all $pop$-neighbors of $[u]$ with label $\alpha_j$ collapse into one class.)*

**Lemma 1.** *For all $u, v \in V$, we have $u \leftrightsquigarrow v \iff u \equiv v$. Consequently, `SGUSTREAL` $\in \mathbf{P}$.*

*Proof.*
First, note that the intersection of any family of monochromatic equivalence relations satisfying (E0), (P1), (P2) also satisfies them, and the monochromatic partition induced by $L_V$ satisfies them, so $\equiv$ is well-defined and unique.

- **($\Rightarrow$)** We show by structural induction on `defn:symgapreal` that whenever a walk $P$ from $u$ to $v$ spells a realizable string $S$ with symmetric gap, $u \equiv v$ holds:
  1. $S = \alpha_i$: then $u = v$, so $u \equiv v$ by reflexivity.
  2. $S = \alpha_i\,\epsilon\,\alpha_i$: then $L_E(u, v) = \epsilon$ and $L_V(u) = L_V(v) = \alpha_i$, so $u \equiv v$ by (E0).
  3. $S = \alpha_i\,push\,S'\,pop\,\alpha_i$: then $P$ consists of an edge $(u, c)$ with $L_E(u, c) = push$, a walk $P'$ from $c$ to $d$ spelling $S'$, and an edge $(d, v)$ with $L_E(d, v) = pop$, with $L_V(u) = L_V(v) = \alpha_i$. By IH, $c \equiv d$ (so $L_V(c) = L_V(d)$). By symmetry of $L_E$, $L_E(c, u) = pop$; together with $L_E(d, v) = pop$, $c \equiv d$, and $L_V(u) = L_V(v) = \alpha_i$, rule (P2) gives $u \equiv v$.
  4. $S = \alpha_i\,pop\,S'\,push\,\alpha_i$: then $L_E(u, c) = pop$, $c \stackrel{S'}{\longrightarrow} d$, $L_E(d, v) = push$, with $L_V(u) = L_V(v) = \alpha_i$. By IH, $c \equiv d$. By symmetry, $L_E(c, u) = push$ and $L_E(d, v) = push$, so (P1) gives $u \equiv v$.
  5. $S = \alpha_i\,S_1\,\alpha_i\,S_2\,\alpha_i$: splitting $P$ at the middle vertex $w$ (with $L_V(w) = \alpha_i$) gives $u \equiv w$ and $w \equiv v$ by IH, hence $u \equiv v$ by transitivity.

- **($\Leftarrow$)** We check that $\leftrightsquigarrow$ is a monochromatic equivalence relation satisfying (E0), (P1), (P2); by minimality of $\equiv$, $u \equiv v \implies u \leftrightsquigarrow v$.
  - *Monochromaticity:* Every rule of `defn:symgapreal` produces a string whose first and last symbols are the same $\alpha_i$.
  - *Reflexivity:* The empty walk at $u$ spells $\alpha_i$, realizable by Rule 1.
  - *Symmetry:* Reversing a walk $P$ from $u$ to $v$ swaps $push \leftrightarrow pop$, leaves $\epsilon$ fixed, and reverses the string; by structural induction on `defn:symgapreal` (Rules 3 and 4 are reverses of each other, and Rule 5 reverses the order of $S_1, S_2$), the reversal of any realizable string is realizable.
  - *Transitivity:* If $u \leftrightsquigarrow w$ via $\alpha_i S_1 \alpha_i$ and $w \leftrightsquigarrow v$ via $\alpha_i S_2 \alpha_i$, concatenating the walks spells $\alpha_i S_1 \alpha_i S_2 \alpha_i$, realizable by Rule 5.
  - *(E0):* An $\epsilon$-edge between $u, v$ with $L_V(u) = L_V(v) = \alpha_i$ spells $\alpha_i \epsilon \alpha_i$ (Rule 2).
  - *(P1):* Given $L_E(u, c) = push$, $L_E(u', c') = push$, $L_V(c) = L_V(c') = \alpha_j$, and a walk $P$ from $u$ to $u'$ spelling a realizable string $S$: by symmetry $L_E(c, u) = pop$, so the walk $c \to u \xrightarrow{P} u' \to c'$ spells $\alpha_j\,pop\,S\,push\,\alpha_j$, realizable by Rule 4.
  - *(P2):* Given $L_E(c, u) = pop$, $L_E(c', u') = pop$, $L_V(u) = L_V(u') = \alpha_i$, and a walk $P$ from $c$ to $c'$ spelling a realizable string $S$: by symmetry $L_E(u, c) = push$, so the walk $u \to c \xrightarrow{P} c' \to u'$ spells $\alpha_i\,push\,S\,pop\,\alpha_i$, realizable by Rule 3.

- **Membership in $\mathbf{P}$:** Initialize the equivalence relation to the identity on $V$ (each vertex in its own class, which is monochromatic). Repeatedly apply (E0), (P1), and (P2) using union-find until a pass performs no merges. There are at most $n - 1$ merges, and each pass inspects at most $|E|^2 \le n^4$ pairs of edges (in fact $O(|E| \cdot k)$ by bucketing each vertex's $push$- and $pop$-neighbors by $(\mathrm{rep}(u), L_V(v))$). Thus `SGUSTREAL` is decidable in polynomial time. $\square$

*(Remark: Even for the case where $s = t$, Lemma 1 holds identically since $s \equiv s$.)*

---

## Step 2: Self-Contained Reduction $\mathrm{MCVP} \le_{\mathrm{L}} \mathrm{FGMP}$

Let $\mathrm{FGMP}$ (the free group subgroup membership problem) take as input a finite alphabet $\Sigma = \{a_1, \dots, a_r\}$, words $w_1, \dots, w_m \in (\Sigma \cup \Sigma^{-1})^*$, and a target word $w_0 \in (\Sigma \cup \Sigma^{-1})^*$, and ask whether $w_0 \in \langle w_1, \dots, w_m \rangle \le F(\Sigma)$ (the free group freely generated by $\Sigma$).

Let $\mathrm{MCVP}$ be the topologically ordered **Monotone Circuit Value Problem** (standard $\mathbf{P}$-complete problem under $\le_{\mathrm{L}}$; Goldschlager 1977): input is a sequence of $N \ge 2$ gates numbered $1, \dots, N$, where each gate $i$ is one of:
- `INPUT 0` or `INPUT 1`,
- `AND(u, v)` with $1 \le u < v < i$,
- `OR(u, v)` with $1 \le u < v < i$.
(If a circuit instance contains repeated inputs $u = v$, replace `AND(u, u)` by `AND(u, g_1)` and `OR(u, u)` by `OR(u, g_0)` using two fixed constant gates $g_0 = 0, g_1 = 1$, and order $(u, v)$ ascending — a trivial logspace preprocessing step.) The question is whether gate $N$ evaluates to $1$.

### Construction

Given $C = (g_1, \dots, g_N)$, define the generator alphabet:
$$\Sigma \;=\; \{x_1, \dots, x_N\} \;\cup\; \{c_{i, 1}, c_{i, 2} : g_i = \mathrm{OR}(u, v)\} \;\cup\; \{d_{i, 1}, d_{i, 2} : g_i = \mathrm{AND}(u, v)\}.$$
Thus $r = |\Sigma| \le 3N$. Define the finite set $S \subset (\Sigma \cup \Sigma^{-1})^*$ of subgroup generators as follows:
- If $g_i = \mathrm{INPUT\ } 0$: add no generator.
- If $g_i = \mathrm{INPUT\ } 1$: add $x_i$.
- If $g_i = \mathrm{OR}(u, v)$: add
  $$c_{i, 1}, \quad c_{i, 2}, \quad x_u c_{i, 1} x_u^{-1} x_i^{-1}, \quad x_v c_{i, 2} x_v^{-1} x_i^{-1}.$$
- If $g_i = \mathrm{AND}(u, v)$: writing $U_i := x_u d_{i, 1} x_u^{-1}$ and $V_i := x_v d_{i, 2} x_v^{-1}$, add
  $$d_{i, 1}, \quad d_{i, 2}, \quad U_i V_i U_i^{-1} V_i^{-1} x_i^{-1}.$$
  *(Note explicitly that $U_i^{-1} = x_u d_{i, 1}^{-1} x_u^{-1}$ and $V_i^{-1} = x_v d_{i, 2}^{-1} x_v^{-1}$, so this word has length $13$.)*

Set $H := \langle S \rangle \le F(\Sigma)$ and target $w_0 := x_N$. Clearly this reduction runs in deterministic logspace: it emits at most $3N$ words, each of length at most $13$.

**Lemma 2.** *$\mathrm{val}(N) = 1 \iff x_N \in H$.*

*Proof.*
Let $T := \{i \in [N] : \mathrm{val}(i) = 1\}$ and $F := \{i \in [N] : \mathrm{val}(i) = 0\}$.

- **Completeness ($\Rightarrow$):** We prove by induction on $i = 1, \dots, N$ that $i \in T \implies x_i \in H$.
  - $g_i = \mathrm{INPUT\ } 1$: $x_i \in S \subseteq H$.
  - $g_i = \mathrm{OR}(u, v)$ with $i \in T$: either $u \in T$ or $v \in T$. If $u \in T$, then by IH $x_u \in H$; since $c_{i, 1} \in S \subseteq H$ and $x_u c_{i, 1} x_u^{-1} x_i^{-1} \in S \subseteq H$, we obtain $x_i = (x_u c_{i, 1} x_u^{-1} x_i^{-1})^{-1} (x_u c_{i, 1} x_u^{-1}) \in H$. The case $v \in T$ is symmetric using $c_{i, 2}$.
  - $g_i = \mathrm{AND}(u, v)$ with $i \in T$: then $u, v \in T$, so by IH $x_u, x_v \in H$. Since $d_{i, 1}, d_{i, 2} \in S \subseteq H$, we have $U_i, V_i \in H$. Since $U_i V_i U_i^{-1} V_i^{-1} x_i^{-1} \in S \subseteq H$, we obtain $x_i = (U_i V_i U_i^{-1} V_i^{-1} x_i^{-1})^{-1} U_i V_i U_i^{-1} V_i^{-1} \in H$.

- **Soundness ($\Leftarrow$):** Assume $N \in F$. We construct an explicit finite set $\Omega$ containing a basepoint $0$ and, for every letter $a \in \Sigma$, a **partial injection** $\sigma_a : \Omega \rightharpoonup \Omega$ such that:
  1. every word $w \in S$ is defined starting at $0$ and satisfies $0 \cdot w = 0$ (acting left-to-right: $q \cdot (ab) = (q \cdot a) \cdot b$, where $q \cdot a = \sigma_a(q)$ and $q \cdot a^{-1} = \sigma_a^{-1}(q)$);
  2. for every $i \in F$, $\sigma_{x_i}(0) = p_i$ for distinct elements $p_i \in \Omega \setminus \{0\}$.

  Since $\Omega$ is finite, each partial injection $\sigma_a$ satisfies $|\mathrm{dom}(\sigma_a)| = |\mathrm{cod}(\sigma_a)|$, so it extends to a bijection $\bar{\sigma}_a \in \mathrm{Sym}(\Omega)$ (pairing $\Omega \setminus \mathrm{dom}(\sigma_a)$ bijectively with $\Omega \setminus \mathrm{cod}(\sigma_a)$). By the universal property of the free group, $a \mapsto \bar{\sigma}_a$ defines a group action of $F(\Sigma)$ on $\Omega$. By (1), every $w \in S$ fixes $0$, and hence every element $h \in H = \langle S \rangle$ satisfies $0 \cdot h = 0$. By (2), since $N \in F$, $0 \cdot x_N = p_N \neq 0$, so $x_N \notin H$.

  **Definition of $\Omega$ and partial injections $\sigma_a$:**
  Start with base elements $\{0\} \cup \{p_i : i \in F\}$ (all distinct), and add the following fresh, pairwise distinct auxiliary elements per gate $i \in F$:
  - if $g_i = \mathrm{OR}(u, v)$ (so $u, v \in F$): add $s_{i, 1}, s_{i, 2}$;
  - if $g_i = \mathrm{AND}(u, v)$ with $u \in T, v \in F$: add $b_{i, 1}, r_{i, 1}, c_{i, 1}', c_{i, 2}', r_{i, 2}, e_{i, 1}, e_{i, 2}$;
  - if $g_i = \mathrm{AND}(u, v)$ with $u \in F$ (any $v$): add $a_{i, 1}, r_{i, 1}, b_{i, 1}, b_{i, 2}, r_{i, 2}, c_{i, 1}', c_{i, 2}', r_{i, 3}, e_{i, 1}, e_{i, 2}$.

  Define the arcs $q \xrightarrow{a} q'$ (meaning $\sigma_a(q) = q'$, equivalently $q' \xrightarrow{a^{-1}} q$):
  1. **Base arcs (for every $k \in [N]$):** if $k \in T$, add $0 \xrightarrow{x_k} 0$; if $k \in F$, add $0 \xrightarrow{x_k} p_k$.
  2. **For each $g_i = \mathrm{OR}(u, v)$:** always add $0 \xrightarrow{c_{i, 1}} 0$ and $0 \xrightarrow{c_{i, 2}} 0$.
     - If $i \in T$: if $u \in F$, add $p_u \xrightarrow{c_{i, 1}} p_u$; if $v \in F$, add $p_v \xrightarrow{c_{i, 2}} p_v$.
     - If $i \in F$ (so $u, v \in F$): add
       $$p_u \xrightarrow{c_{i, 1}} s_{i, 1}, \quad p_i \xrightarrow{x_u} s_{i, 1}, \qquad p_v \xrightarrow{c_{i, 2}} s_{i, 2}, \quad p_i \xrightarrow{x_v} s_{i, 2}.$$
  3. **For each $g_i = \mathrm{AND}(u, v)$:** always add $0 \xrightarrow{d_{i, 1}} 0$ and $0 \xrightarrow{d_{i, 2}} 0$.
     - If $i \in T$: add no further arcs.
     - If $u \in T, v \in F$: add
       $$p_v \xrightarrow{d_{i, 2}} b_{i, 1}, \quad r_{i, 1} \xrightarrow{x_v} b_{i, 1}; \qquad r_{i, 1} \xrightarrow{x_u} c_{i, 1}', \quad c_{i, 2}' \xrightarrow{d_{i, 1}} c_{i, 1}', \quad r_{i, 2} \xrightarrow{x_u} c_{i, 2}';$$
       $$r_{i, 2} \xrightarrow{x_v} e_{i, 1}, \quad e_{i, 2} \xrightarrow{d_{i, 2}} e_{i, 1}, \quad p_i \xrightarrow{x_v} e_{i, 2}.$$
     - If $u \in F$ (any $v$): add
       $$p_u \xrightarrow{d_{i, 1}} a_{i, 1}, \quad r_{i, 1} \xrightarrow{x_u} a_{i, 1}; \qquad r_{i, 1} \xrightarrow{x_v} b_{i, 1}, \quad b_{i, 1} \xrightarrow{d_{i, 2}} b_{i, 2}, \quad r_{i, 2} \xrightarrow{x_v} b_{i, 2};$$
       $$r_{i, 2} \xrightarrow{x_u} c_{i, 1}', \quad c_{i, 2}' \xrightarrow{d_{i, 1}} c_{i, 1}', \quad r_{i, 3} \xrightarrow{x_u} c_{i, 2}'; \qquad r_{i, 3} \xrightarrow{x_v} e_{i, 1}, \quad e_{i, 2} \xrightarrow{d_{i, 2}} e_{i, 1}, \quad p_i \xrightarrow{x_v} e_{i, 2}.$$

  **Verification of injectivity (no domain or codomain collisions):**
  - *Letters $c_{i, 1}, c_{i, 2}$:* each appears only in rule (2) for its own gate $i$. For $i \in T$, its arcs are among $0 \to 0$ and $p_u \to p_u$ (or $p_v \to p_v$), with $p_u, p_v \neq 0$. For $i \in F$, its arcs are $0 \to 0$ and $p_u \to s_{i, 1}$ (or $p_v \to s_{i, 2}$), with $0, p_u, s_{i, 1}$ (resp. $0, p_v, s_{i, 2}$) pairwise distinct.
  - *Letters $d_{i, 1}, d_{i, 2}$:* each appears only in rule (3) for its own gate $i$. The arcs of $d_{i, 1}$ are $0 \to 0$, optionally $p_u \to a_{i, 1}$, and (when $i \in F$) $c_{i, 2}' \to c_{i, 1}'$; their sources $\{0, p_u, c_{i, 2}'\}$ are pairwise distinct and their targets $\{0, a_{i, 1}, c_{i, 1}'\}$ are pairwise distinct. The arcs of $d_{i, 2}$ are $0 \to 0$, either $p_v \to b_{i, 1}$ (when $u \in T, v \in F$) or $b_{i, 1} \to b_{i, 2}$ (when $u \in F$), and (when $i \in F$) $e_{i, 2} \to e_{i, 1}$; again all sources and all targets are pairwise distinct (note $p_v \neq 0$, and $b_{i, 1}, b_{i, 2}, e_{i, 1}, e_{i, 2}$ are fresh for gate $i$).
  - *Letters $x_k$ ($k \in [N]$):*
    - *Sources:* the base arc (1) uses source $0$. Any non-base arc for $x_k$ introduced by a gate $i \in F$ has source either $p_i$ (at most **one** such arc per pair $(i, k)$ because $g_i$ has distinct inputs $u < v$!) or one of the fresh vertices $r_{i, 1}, r_{i, 2}, r_{i, 3}$ owned exclusively by gate $i$ (and in each gate $i$, the arcs leaving $r_{i, 1}, r_{i, 2}, r_{i, 3}$ use pairwise distinct vertices). Since $0$, $\{p_i : i \in F\}$, and the fresh sets $\{r_{i, *}\}$ are all pairwise disjoint, no two arcs of $x_k$ share a source!
    - *Targets:* the base arc (1) uses target $0$ (if $k \in T$) or $p_k$ (if $k \in F$). Every non-base arc for $x_k$ introduced by a gate $i \in F$ has target in $\{s_{i, 1}, s_{i, 2}, a_{i, 1}, b_{i, 1}, b_{i, 2}, c_{i, 1}', c_{i, 2}', e_{i, 1}, e_{i, 2}\}$, which are fresh to gate $i$, disjoint from $\{0\} \cup \{p_j : j \in F\}$, and pairwise distinct within gate $i$! Hence no two arcs of $x_k$ share a target!

  **Verification that every $w \in S$ fixes $0$:**
  - $g_i = \mathrm{INPUT\ } 1$: $i \in T \implies 0 \xrightarrow{x_i} 0$.
  - $g_i = \mathrm{OR}(u, v)$: $0 \xrightarrow{c_{i, 1}} 0$ and $0 \xrightarrow{c_{i, 2}} 0$.
    - If $i \in T$: for $u \in T$, $0 \xrightarrow{x_u} 0 \xrightarrow{c_{i, 1}} 0 \xrightarrow{x_u^{-1}} 0 \xrightarrow{x_i^{-1}} 0$; for $u \in F$, $0 \xrightarrow{x_u} p_u \xrightarrow{c_{i, 1}} p_u \xrightarrow{x_u^{-1}} 0 \xrightarrow{x_i^{-1}} 0$. Symmetrically for $v, c_{i, 2}$.
    - If $i \in F$ ($u, v \in F$): $0 \xrightarrow{x_u} p_u \xrightarrow{c_{i, 1}} s_{i, 1} \xrightarrow{x_u^{-1}} p_i \xrightarrow{x_i^{-1}} 0$, and symmetrically for $v, c_{i, 2}$.
  - $g_i = \mathrm{AND}(u, v)$: $0 \xrightarrow{d_{i, 1}} 0$ and $0 \xrightarrow{d_{i, 2}} 0$.
    - If $i \in T$ ($u, v \in T$): $x_u, x_v, d_{i, 1}, d_{i, 2}, x_i$ all fix $0$, so $U_i V_i U_i^{-1} V_i^{-1} x_i^{-1}$ fixes $0$.
    - If $u \in T, v \in F$ ($i \in F$):
      $$0 \xrightarrow{U_i} 0 \xrightarrow{x_v} p_v \xrightarrow{d_{i, 2}} b_{i, 1} \xrightarrow{x_v^{-1}} r_{i, 1} \xrightarrow{x_u} c_{i, 1}' \xrightarrow{d_{i, 1}^{-1}} c_{i, 2}' \xrightarrow{x_u^{-1}} r_{i, 2} \xrightarrow{x_v} e_{i, 1} \xrightarrow{d_{i, 2}^{-1}} e_{i, 2} \xrightarrow{x_v^{-1}} p_i \xrightarrow{x_i^{-1}} 0.$$
    - If $u \in F$ ($i \in F$, any $v$):
      $$0 \xrightarrow{x_u} p_u \xrightarrow{d_{i, 1}} a_{i, 1} \xrightarrow{x_u^{-1}} r_{i, 1} \xrightarrow{x_v} b_{i, 1} \xrightarrow{d_{i, 2}} b_{i, 2} \xrightarrow{x_v^{-1}} r_{i, 2} \xrightarrow{x_u} c_{i, 1}' \xrightarrow{d_{i, 1}^{-1}} c_{i, 2}' \xrightarrow{x_u^{-1}} r_{i, 3} \xrightarrow{x_v} e_{i, 1} \xrightarrow{d_{i, 2}^{-1}} e_{i, 2} \xrightarrow{x_v^{-1}} p_i \xrightarrow{x_i^{-1}} 0.$$

  Every arc used above exists directly by rules (1)–(3) (noting $0 \xrightarrow{x_u} 0 \xrightarrow{d_{i,1}} 0 \xrightarrow{x_u^{-1}} 0$ when $u \in T$, and $0 \xrightarrow{x_i} p_i$ gives $p_i \xrightarrow{x_i^{-1}} 0$). Since $N \in F$, $0 \cdot x_N = p_N \neq 0$, hence $x_N \notin H$. $\square$

---

## Step 3: Embedding $\mathrm{FGMP} \le_{\mathrm{L}} \mathrm{FGMP}(F_2)$

Fix the rank-$2$ free group $F_2 = \langle a, b \rangle$. Given an $\mathrm{FGMP}$ instance over $\Sigma = \{a_1, \dots, a_r\}$, define the group homomorphism $\psi : F(\Sigma) \to F_2$ by
$$\psi(a_j) \;=\; a^j b a^{-j} \qquad (1 \le j \le r),$$
so $\psi(a_j^{-1}) = a^j b^{-1} a^{-j}$.

**Lemma 3.** *$\psi$ is injective. Hence $w_0 \in \langle w_1, \dots, w_m \rangle \iff \psi(w_0) \in \langle \psi(w_1), \dots, \psi(w_m) \rangle$ in $F_2$.*

*Proof.*
Let $w = a_{j_1}^{\varepsilon_1} a_{j_2}^{\varepsilon_2} \cdots a_{j_\ell}^{\varepsilon_\ell}$ ($\varepsilon_q \in \{+1, -1\}$, $\ell \ge 1$) be any nonempty freely reduced word in $F(\Sigma)$. After cancelling only the adjacent powers of $a$ between consecutive images,
$$\psi(w) \;=\; a^{j_1} b^{\varepsilon_1} a^{j_2 - j_1} b^{\varepsilon_2} a^{j_3 - j_2} \cdots a^{j_\ell - j_{\ell-1}} b^{\varepsilon_\ell} a^{-j_\ell}.$$
For every $1 \le q < \ell$: if $j_{q+1} \neq j_q$, then $a^{j_{q+1} - j_q}$ is a nonempty reduced power of $a$ separating $b^{\varepsilon_q}$ and $b^{\varepsilon_{q+1}}$; if $j_{q+1} = j_q$, then $a^0$ vanishes and $\varepsilon_{q+1} = \varepsilon_q$ (because $w$ is freely reduced), so $b^{\varepsilon_q} b^{\varepsilon_{q+1}} = b^{2\varepsilon_q}$ does not cancel. Moreover, $j_1 \ge 1$ and $-j_\ell \le -1$. Thus the displayed word is freely reduced in $F_2$ and contains $\ell \ge 1$ occurrences of $b^{\pm 1}$, so $\psi(w) \neq 1$. Therefore $\ker \psi = \{1\}$.

Since $\psi$ is an injective group homomorphism, $w_0 \in \langle w_1, \dots, w_m \rangle \iff \psi(w_0) \in \psi(\langle w_1, \dots, w_m \rangle) = \langle \psi(w_1), \dots, \psi(w_m) \rangle$. The map clearly runs in deterministic logspace (each letter $a_j^{\pm 1}$ expands to $2j + 1 \le 2r + 1$ letters; note also that every resulting word $\psi(w_q)$ for $w_q \in S \cup \{x_N\}$ is nonempty and freely reduced of length at least $3$, because every $w \in S \cup \{x_N\}$ is already nonempty and freely reduced — in `U_i V_i U_i^{-1} V_i^{-1} x_i^{-1}`, adjacent letters are $x_u, d_{i,1}, x_u^{-1}, x_v, d_{i,2}, x_v^{-1}, x_u, d_{i,1}^{-1}, x_u^{-1}, x_v, d_{i,2}^{-1}, x_v^{-1}, x_i^{-1}$, no two adjacent inverses since $u \neq v$ and $d_{i,1}, d_{i,2}, x_i$ are distinct!). $\square$

---

## Step 4: Logspace Reduction $\mathrm{FGMP}(F_2) \le_{\mathrm{L}} \mathrm{SGUSTREAL}_{k=2,\text{no-}\epsilon,\text{bipartite}}$

Given a nonempty freely reduced instance $(g_1, \dots, g_M; g_0)$ of $\mathrm{FGMP}(F_2)$ where every word $g_q \in \{a, a^{-1}, b, b^{-1}\}^*$ has length $|g_q| \ge 2$ (which holds for every word produced by Step 3, since each generator has length $\ge 3$!), construct an undirected graph $\mathcal{G} = (V, E, L_V, L_E)$ with **$k = 2$ vertex labels** $\{\alpha_1, \alpha_2\}$ and **no $\epsilon$-edges**:

- Create two distinguished base vertices $s, t \in V_{\mathrm{base}}$, both labeled $\alpha_1$.
- **Letter gadget $\mathrm{gad}(u, v; \ell)$** between base vertices $u, v \in V_{\mathrm{base}}$ for a letter $\ell \in \{a, a^{-1}, b, b^{-1}\}$: introduce a fresh midpoint vertex $m \in V_{\mathrm{mid}}$ with
  $$L_V(m) = \begin{cases} \alpha_1 & \text{if } \ell \in \{a, a^{-1}\}, \\ \alpha_2 & \text{if } \ell \in \{b, b^{-1}\}, \end{cases}$$
  and add two symmetric `push`/`pop` edges:
  - if $\ell \in \{a, b\}$: $u \xrightarrow{push} m \xrightarrow{push} v$ (so $v \xrightarrow{pop} m \xrightarrow{pop} u$);
  - if $\ell \in \{a^{-1}, b^{-1}\}$: $u \xrightarrow{pop} m \xrightarrow{pop} v$ (so $v \xrightarrow{push} m \xrightarrow{push} u$).
- **Word gadget:** for a word $w = \ell_1 \cdots \ell_L$ ($L \ge 2$) and endpoints $u, v \in V_{\mathrm{base}}$, introduce $L - 1$ fresh internal vertices $z_1, \dots, z_{L-1} \in V_{\mathrm{base}}$ (all labeled $\alpha_1$), set $z_0 = u, z_L = v$, and attach $\mathrm{gad}(z_{j-1}, z_j; \ell_j)$ for each $j = 1, \dots, L$.
- Attach a **word gadget for $g_q$ from $s$ to $s$** for each $q = 1, \dots, M$, and a **word gadget for $g_0$ from $t$ to $s$**.

**Graph properties & logspace:**
- $V = V_{\mathrm{base}} \sqcup V_{\mathrm{mid}}$ is **bipartite** (every edge joins a vertex in $V_{\mathrm{base}}$ to a vertex in $V_{\mathrm{mid}}$).
- Because every $g_q$ has length $L \ge 2$, the two base endpoints $z_{j-1}, z_j$ of every letter gadget are distinct, and every midpoint $m$ is fresh (degree $2$), so $\mathcal{G}$ is **simple** (no self-loops, no parallel edges).
- Every vertex has label in $\{\alpha_1, \alpha_2\}$ ($k = 2$), and there are **no $\epsilon$-edges**.
- Construction is trivially deterministic logspace (a single pass over the words emits vertices and edges with fresh indices).

**Lemma 4.** *$s \leftrightsquigarrow t$ in $\mathcal{G}$ $\iff$ $g_0 \in H := \langle g_1, \dots, g_M \rangle \le F_2$.*

*Proof.*
By Lemma 1, $s \leftrightsquigarrow t \iff s \equiv t$, where $\equiv$ is the smallest monochromatic equivalence relation on $V$ closed under (P1) and (P2) (since there are no $\epsilon$-edges).

- **($\Leftarrow$) Completeness:** On the quotient vertex set $Q := V / {\equiv}$ with base classes $Q_{\mathrm{base}} := \{[v] : v \in V_{\mathrm{base}}\}$, define two partial maps $\tau_a, \tau_b$ on $Q_{\mathrm{base}}$ by setting $\tau_a([u]) = [v]$ iff there exists a midpoint $m \in V_{\mathrm{mid}}$ with $L_V(m) = \alpha_1$ and $u' \xrightarrow{push} m \xrightarrow{push} v'$ for some $u' \equiv u, v' \equiv v$ (and define $\tau_b$ identically with $L_V(m) = \alpha_2$).

  We verify that $\tau_a$ and $\tau_b$ are **partial bijections** on $Q_{\mathrm{base}}$:
  - *Single-valued:* If $u_1 \xrightarrow{push} m_1 \xrightarrow{push} v_1$ and $u_2 \xrightarrow{push} m_2 \xrightarrow{push} v_2$ with $u_1 \equiv u_2$, $L_V(m_1) = L_V(m_2) = \alpha_c$, and $L_V(v_1) = L_V(v_2) = \alpha_1$, then (P1) gives $m_1 \equiv m_2$, and a second application of (P1) gives $v_1 \equiv v_2$, i.e., $[v_1] = [v_2]$.
  - *Injective:* Symmetrically, if $v_1 \equiv v_2$, then by edge symmetry $v_1 \xrightarrow{pop} m_1 \xrightarrow{pop} u_1$ and $v_2 \xrightarrow{pop} m_2 \xrightarrow{pop} u_2$; applying (P2) twice gives $m_1 \equiv m_2$ and then $u_1 \equiv u_2$, i.e., $[u_1] = [u_2]$.

  Write $\tau_{a^{-1}} := \tau_a^{-1}$ and $\tau_{b^{-1}} := \tau_b^{-1}$ (also partial bijections on $Q_{\mathrm{base}}$), and for a word $w = \ell_1 \cdots \ell_L \in \{a, a^{-1}, b, b^{-1}\}^*$, write $[u] \cdot w = [v]$ if applying $\tau_{\ell_1}, \dots, \tau_{\ell_L}$ in order starting from $[u]$ is defined at every step and ends at $[v]$. Notice that every letter gadget $\mathrm{gad}(z_{j-1}, z_j; \ell_j)$ enforces $[z_{j-1}] \cdot \ell_j = [z_j]$ (for $\ell_j \in \{a, b\}$ by definition of $\tau_{\ell_j}$; for $\ell_j \in \{a^{-1}, b^{-1}\}$ because $z_j \xrightarrow{push} m \xrightarrow{push} z_{j-1}$ gives $[z_j] \cdot \ell_j^{-1} = [z_{j-1}]$, hence $[z_{j-1}] \cdot \ell_j = [z_j]$). Therefore:
  - each generator gadget enforces $[s] \cdot g_q = [s]$ (and hence $[s] \cdot g_q^{-1} = [s]$) for all $q = 1, \dots, M$;
  - the target gadget enforces $[t] \cdot g_0 = [s]$.

  Now suppose $g_0 \in H = \langle g_1, \dots, g_M \rangle$, so $g_0 = \mathrm{red}(g_{q_1}^{\varepsilon_1} \cdots g_{q_p}^{\varepsilon_p})$ for some $q_j \in [M]$ and $\varepsilon_j \in \{+1, -1\}$. Concatenating the defined loops yields $[s] \cdot (g_{q_1}^{\varepsilon_1} \cdots g_{q_p}^{\varepsilon_p}) = [s]$. Whenever a word $x \ell \ell^{-1} y$ has $[s] \cdot (x \ell \ell^{-1} y) = [s]$, the intermediate state $q = [s] \cdot x$ and $q' = q \cdot \ell$ satisfy $q' \cdot \ell^{-1} = q$, so deleting the adjacent inverse pair $\ell \ell^{-1}$ preserves the definedness and endpoints, giving $[s] \cdot (xy) = [s]$. By induction on the number of free cancellations, $[s] \cdot g_0 = [s]$. Comparing with $[t] \cdot g_0 = [s]$ and applying $\tau_{g_0^{-1}}$ (which is defined at $[s]$ since $[s] \cdot g_0 = [s]$ and $[t] \cdot g_0 = [s]$, and single-valued since every $\tau_\ell$ is injective) yields $[t] = [s]$, i.e., $s \equiv t$.

- **($\Rightarrow$) Soundness:** Let $\mathcal{K}$ be the bipartite $\{\alpha_1, \alpha_2\}$-labeled graph with vertex set
  $$V_{\mathcal{K}} = (H \backslash F_2) \times \{0, a, b\}$$
  (where $H \backslash F_2 = \{Hg : g \in F_2\}$ is the set of right cosets of $H$ in $F_2$), vertex labels $L_V(Hg, 0) = L_V(Hg, a) = \alpha_1$ and $L_V(Hg, b) = \alpha_2$, and symmetric `push`/`pop` edges
  $$(Hg, 0) \xrightarrow{push} (Hg, a) \xrightarrow{push} (Hga, 0), \qquad (Hg, 0) \xrightarrow{push} (Hg, b) \xrightarrow{push} (Hgb, 0)$$
  for all $Hg \in H \backslash F_2$.

  First verify that $\mathcal{K}$ is **deterministic (folded)** with respect to `(direction, target_label)`:
  - At $(Hg, 0)$ (label $\alpha_1$): unique $push$-neighbor of label $\alpha_1$ is $(Hg, a)$; unique $push$-neighbor of label $\alpha_2$ is $(Hg, b)$; unique $pop$-neighbor of label $\alpha_1$ is $(Hga^{-1}, a)$; unique $pop$-neighbor of label $\alpha_2$ is $(Hgb^{-1}, b)$.
  - At $(Hg, a)$ (label $\alpha_1$): unique $push$-neighbor is $(Hga, 0)$ (label $\alpha_1$); unique $pop$-neighbor is $(Hg, 0)$ (label $\alpha_1$).
  - At $(Hg, b)$ (label $\alpha_2$): unique $push$-neighbor is $(Hgb, 0)$ (label $\alpha_1$); unique $pop$-neighbor is $(Hg, 0)$ (label $\alpha_1$).

  Define a label- and edge-preserving graph homomorphism $\varphi : V(\mathcal{G}) \to V(\mathcal{K})$:
  - Set $\varphi(s) := (H, 0)$ and $\varphi(t) := (H g_0^{-1}, 0)$.
  - For each generator gadget $g_q = \ell_1 \cdots \ell_L$ from $z_0 = s$ to $z_L = s$, set $\varphi(z_j) := (H \ell_1 \cdots \ell_j, 0)$ for $0 \le j \le L$ (consistent at $j = L$ because $g_q \in H \implies H g_q = H$), and map the midpoint $m_j$ of $\mathrm{gad}(z_{j-1}, z_j; \ell_j)$ (writing $p := \ell_1 \cdots \ell_{j-1}$) to:
    - $(Hp, a)$ if $\ell_j = a$ (label $\alpha_1$; $(Hp, 0) \xrightarrow{push} (Hp, a) \xrightarrow{push} (Hpa, 0)$);
    - $(Hpa^{-1}, a)$ if $\ell_j = a^{-1}$ (label $\alpha_1$; $(Hp, 0) \xrightarrow{pop} (Hpa^{-1}, a) \xrightarrow{pop} (Hpa^{-1}, 0)$);
    - $(Hp, b)$ if $\ell_j = b$ (label $\alpha_2$; $(Hp, 0) \xrightarrow{push} (Hp, b) \xrightarrow{push} (Hpb, 0)$);
    - $(Hpb^{-1}, b)$ if $\ell_j = b^{-1}$ (label $\alpha_2$; $(Hp, 0) \xrightarrow{pop} (Hpb^{-1}, b) \xrightarrow{pop} (Hpb^{-1}, 0)$).
  - For the target gadget $g_0 = \ell_1 \cdots \ell_L$ from $z_0 = t$ to $z_L = s$, set $\varphi(z_j) := (H g_0^{-1} \ell_1 \cdots \ell_j, 0)$ for $0 \le j \le L$ (consistent at $j = 0$ since $\varphi(t) = (H g_0^{-1}, 0)$, and at $j = L$ since $H g_0^{-1} g_0 = H$), and map each midpoint identically with $p := g_0^{-1} \ell_1 \cdots \ell_{j-1}$.

  Because all internal vertices $z_j$ ($1 \le j < L$) and all midpoints $m_j$ belong to a single gadget, $\varphi$ is well-defined, preserves all vertex labels $L_V$, and preserves all directed edge labels $push$/$pop$.

  Now consider the kernel equivalence relation $u \sim v \iff \varphi(u) = \varphi(v)$ on $V(\mathcal{G})$. It is monochromatic under $L_V$ (since $\varphi$ preserves $L_V$). For (P1), if $L_E(u, c) = L_E(u', c') = push$, $u \sim u'$ (so $\varphi(u) = \varphi(u')$), and $L_V(c) = L_V(c')$, then $\varphi(c)$ and $\varphi(c')$ are both $push$-neighbors of $\varphi(u)$ with the same label $L_V(c)$ in $\mathcal{K}$; by determinism of $\mathcal{K}$, $\varphi(c) = \varphi(c')$, i.e., $c \sim c'$. Condition (P2) follows identically.

  Since $\equiv$ is the smallest monochromatic equivalence relation closed under (P1) and (P2), we have $s \equiv t \implies s \sim t \implies \varphi(s) = \varphi(t) \implies (H, 0) = (H g_0^{-1}, 0) \implies H g_0^{-1} = H \implies g_0 \in H$. $\square$

---

## Step 5: Putting Everything Together

Combining Lemmas 1, 2, 3, and 4:
$$\mathrm{MCVP} \;\le_{\mathrm{L}}\; \mathrm{FGMP} \;\le_{\mathrm{L}}\; \mathrm{FGMP}(F_2) \;\le_{\mathrm{L}}\; \mathrm{SGUSTREAL}_{k=2,\text{no-}\epsilon,\text{bipartite}} \;\in\; \mathbf{P}.$$
Since $\mathrm{MCVP}$ is $\mathbf{P}$-complete under deterministic logspace many-one reductions and logspace reductions compose, `SGUSTREAL` is $\mathbf{P}$-complete even for $k = 2$, no $\epsilon$-edges, and simple bipartite undirected graphs. Hence $\mathbf{SGSLogCFL} = \mathbf{P}$, establishing Theorem 1 and Corollary 2. $\blacksquare$

---

## Step 6: Exact Diagnosis of the Errors in `arXiv:1011.3840v1` §6–§7 (and Note on `TR10-158` Rev. 2)

1. **Core algorithmic failure in §6 (`Connect`, L683–755), `cor:symmetric-square` (L677–679), and §7 (`thm:sgslogcfl-space-lognloglogn`, L837–839):**
   - *Local defects in `Connect`:* `StandardHook` (L733) inspects only diagonal gap entries $\Upsilon^*[i, (k, k), j] = 1$, missing off-diagonal closures $\Upsilon^*[i, (k, l), j] \wedge \mathcal{E}^*[k, l]$ (tensor product $\otimes_2$; cf. the commented-out line L734). In `GapHook`, L746 contains a typo $X_{\mathcal{E}}(i, j)$ for $X_{\Upsilon}(i, j)$, and L747 handles only left-endpoint merges $\mathcal{E}^*[i, k]$ (omitting right-endpoint merges $\mathcal{E}^*[j, l]$).
   - *Structural complexity obstruction:* Because Theorem 1 establishes that computing the unbounded closure $\mathcal{G}^* = \langle \Upsilon^*, \mathcal{E}^* \rangle$ is already $\mathbf{P}$-complete at $k = 2$ (with no $\epsilon$-edges), **no** algorithm can compute $\mathcal{G}^*$ in $O(\log n)$ rounds of `SymmetricSquare` (L669–674) unless $\mathbf{P} \subseteq \mathbf{NC}^2$, in $O(\log^2 n)$ CREW / $O(\log^{3/2} n)$ / $O(\log n \log\log n)$ EREW PRAM time with $\mathrm{poly}(n)$ processors unless $\mathbf{P} \subseteq \mathbf{NC}^2$ (resp. $\mathbf{NC}$), or in deterministic $O(\log n \log\log n)$ space unless $\mathbf{P} \subseteq \mathrm{DSPACE}(\log n \log\log n)$. Indeed, each iteration of `SymmetricSquare` alternates closure steps between $\mathcal{E}$ ($\otimes_1, \otimes_2$) and $\Upsilon$ ($\otimes_3, \otimes_5$), mirroring alternating rounds of Stallings folding (Lemma 1). (In `verify.py`, Suite 4 checks the literal `SymmetricSquare` routine on the $n = 14$ commutator instance $\langle x_1, x_2, [x_1, x_2] x_3^{-1} \rangle$ with target $x_3$, which already requires $4 = \lceil \log_2 14 \rceil$ rounds, and on the $n = 23$ folding chain, which also requires $4$ rounds.)
2. **Note on `ECCC TR10-158` Revision 2 (`SGUSTREAL(POLY)`):**
   - In `arXiv:1011.3840v1` (which we prove against verbatim), `SGSLogCFL` is defined via **unbounded** `SGUSTREAL` (L429–433).
   - In `TR10-158` Rev. 2, Kintali added a polynomial-length variant `SGUSTREAL(POLY)` (walks of length $\le n = |V|$) to redefine `SGSLogCFL`, while retaining the unbounded transitive-closure algorithms of §6–§7 (`Theorem 9.1` in Rev. 2) and claiming $\mathrm{DSPACE}(\log n \log\log n)$. As shown in `targets/kintali-1011.3840-positive-balanced-nl/`, even the $k = 1$ restriction of `SGUSTREAL(POLY)` (with length bound $\le n$) is $\mathbf{NL}$-complete, while Theorem 1 above proves that the unbounded `SGUSTREAL` computed by $\mathcal{G}^*$ in §5–§7 is $\mathbf{P}$-complete already at $k = 2$.
