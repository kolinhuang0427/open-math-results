# Proof: $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$ for All $n \ge 1$ in the Games $\mu$-Calculus

**Claim.** For every integer $n \ge 1$, the inclusion $\mathcal{L}_{n-1} \subseteq \mathcal{L}_n$ of levels of the variable hierarchy for the games $\mu$-calculus (`arXiv:0710.2419v2`, **Section 1**, eq. (1) p. 3 and *Perspectives and open questions* p. 3, `introduction.tex` L179 and L251–252; *APAL* **161**(5):690–707, 2010) is **strict**:
$$G_n \in \mathcal{L}_n \setminus \mathcal{L}_{n-1}, \qquad \text{hence} \qquad \mathcal{L}_{n-1} \subsetneq \mathcal{L}_n.$$
Moreover, for every integer $n \ge 1$ and every digraph $H$ admitting a $\star$-weak simulation $(R, \varsigma)$ of $G_n$, we have $\mathrm{Ent}(H) \ge n$ (with Thief winning even in the generalized entanglement game $\mathrm{ET}(H, n-1)$). In particular, $\mathrm{Ent}(G_n) = n$.

---

## 1. Preliminaries and Notation

Fix $n \ge 1$, and write $[n] := \{0, \dots, n-1\}$. Recall $G_n$ (`ourgames.tex`, L51–101):
- $I_n := \{(i, j, k) \in [n] \times [n] \times [6] \mid k = 0 \implies j = 0\}$.
- Write $v_i := v_{i,0,0}$ for each $i \in [n]$ (*hubs*).
- Non-draw positions: $Pos_A^{G_n} = \{v_{i,j,k} \mid (i,j,k) \in I_n,\; k \text{ even}\}$, $Pos_E^{G_n} = \{v_{i,j,k} \mid (i,j,k) \in I_n,\; k \text{ odd}\}$.
- Draw positions: $Pos_D^{G_n} = \{w_{i,j,k} \mid (i,j,k) \in I_n\}$, labelled by pairwise distinct variables $\lambda^{G_n}(w_{i,j,k}) = x_{i,j,k}$ (correcting the harmless typo `$k \in [n]$` for `$k \in [6]$` at `ourgames.tex`, L71).
- Moves $M^{G_n}$:
  - cycle moves: $v_i \to v_{i,j,1}$, $v_{i,j,k} \to v_{i,j,k+1}$ ($k \in \{1, 2, 3, 4\}$), and $v_{i,j,5} \to v_j$, for all $i, j \in [n]$;
  - draw moves: $v_{i,j,k} \to w_{i,j,k}$ for all $(i, j, k) \in I_n$.
- Priority function: constant odd value $\rho^{G_n}(v) = 1$ on all $v \in Pos_{E,A}^{G_n}$.
- Initial position: $p_\star^{G_n} := v_0$.

For each $(i, j) \in [n] \times [n]$, write
$$P_{i,j} := \{v_{i,j,1}, v_{i,j,2}, v_{i,j,3}, v_{i,j,4}, v_{i,j,5}\}.$$
Notice that the vertices of $G_n$ are partitioned into the pairwise disjoint sets $\{v_i\}$ ($i \in [n]$), $P_{i,j}$ ($i, j \in [n]$), and $Pos_D^{G_n}$.

Recall the entanglement game $\mathrm{Ent}(H, k)$ (**Section 3**, Definition 3.1, p. 9, `entanglement.tex`, L27–59) and its generalized variant $\mathrm{ET}(H, k)$ (**Proposition 3.2**, p. 9, `entanglement.tex`, L62–79):
- Initially Thief selects $u_0 \in V_H$ and moves to $(u_0, \emptyset, \mathrm{Cops})$.
- From $(u, C, \mathrm{Cops})$ (with $|C| \le k$), Cops moves to $(u, C', \mathrm{Thief})$ with $|C'| \le k$ and $C' \subseteq C \cup \{u\}$. (In $\mathrm{Ent}(H, k)$, $C'$ is $C$, $C \cup \{u\}$, or $(C \setminus \{x\}) \cup \{u\}$; in $\mathrm{ET}(H, k)$, $C'$ is $C_0$ or $C_0 \cup \{u\}$ for any $C_0 \subseteq C$. Both satisfy $C' \subseteq C \cup \{u\}$ and $|C'| \le k$.)
- From $(u, C, \mathrm{Thief})$, Thief moves to $(u', C, \mathrm{Cops})$ for any $u' \in V_H \setminus C$ with $(u, u') \in E_H$.
- Finite plays are won by Cops; infinite plays are won by Thief.

Notice that if Thief wins $\mathrm{ET}(H, n-1)$, then Thief immediately wins $\mathrm{Ent}(H, k)$ for every $0 \le k \le n - 1$ (since every legal Cops move in $\mathrm{Ent}(H, k)$ satisfies $C' \subseteq C \cup \{u\}$ and $|C'| \le k \le n-1$), so $\mathrm{Ent}(H) \ge n$.

Recall (**Section 3**, Definitions 3.3–3.4, p. 10, `weaksimul2.tex`, L35–113): a **$\star$-weak simulation** $(R, \varsigma)$ of a digraph $G$ (of girth at least $4$) by a digraph $H$ consists of a relation $R \subseteq V_G \times V_H$ that is surjective (for every $g \in V_G$, there exists $h \in V_H$ with $g R h$) and functional (if $g_1 R h$ and $g_2 R h$, then $g_1 = g_2$), together with a partial function $\varsigma : V_G \times V_G \times V_H \rightharpoonup \Pi^+(H)$ into nonempty finite paths of $H$ such that:
1. whenever $g R h$ and $(g, g') \in E_G$, $\varsigma(g, g', h)$ is defined, has source $h$, and its target $h'$ satisfies $g' R h'$;
2. whenever $(g, g'), (\tilde g, \tilde g') \in E_G$ are distinct edges and $h \in \varsigma(g, g', h_0) \cap \varsigma(\tilde g, \tilde g', \tilde h_0)$ (viewing paths as sets of visited vertices), $|\{g, g', \tilde g, \tilde g'\}| = 3$.

For each $h \in V_H$, let $C(h) := \{(g, g') \in E_G \mid \exists h_0 \in V_H \text{ s.t. } h \in \varsigma(g, g', h_0)\}$. By **Lemma 3.5** (`LEMMA:uniq:center`, p. 10, `weaksimul2.tex`, L76–81; proved as Lemma 6.3, p. 20, `appendix.tex`, L83–113), if $C(h) \neq \emptyset$, there exists $c(h) \in V_G$ incident to every edge in $C(h)$, and $c(h)$ is unique whenever $|C(h)| \ge 2$. Equation `(2)` (`eq:deff`, p. 10, `weaksimul2.tex`, L88–109) defines a partial function $f : V_H \rightharpoonup V_G$ on $\{h \in V_H \mid C(h) \neq \emptyset\}$ by setting $f(h) := c(h)$ when $|C(h)| \ge 2$, and $f(h) \in \{g, g'\}$ (specifically $g$ if $h$ has no predecessor in $H$, else $g'$) when $C(h) = \{(g, g')\}$. Consequently:
- **(F1)** For every $(g, g') \in E_G$, every $h_0 \in V_H$ with $g R h_0$, and every $h \in \varsigma(g, g', h_0)$, $f(h)$ is defined and **$f(h) \in \{g, g'\}$**.
- **(F2)** For $G = G_n$, every $i \in [n]$, and every $h \in V_H$ with $v_i R h$, we have **$f(h) = v_i$**. Indeed, $(v_i, v_{i,0,1})$ and $(v_i, w_{i,0,0})$ are two distinct outgoing edges of $v_i$ in $G_n$ (since $v_{i,0,1} \in Pos_E^{G_n}$ and $w_{i,0,0} \in Pos_D^{G_n}$), so both lie in $C(h)$ (as $h$ is the source of both $\varsigma(v_i, v_{i,0,1}, h)$ and $\varsigma(v_i, w_{i,0,0}, h)$); hence $|C(h)| \ge 2$ and the unique vertex belonging to $\{v_i, v_{i,0,1}\} \cap \{v_i, w_{i,0,0}\}$ is $c(h) = v_i$, giving $f(h) = v_i$.

---

## 2. Main Theorem: Zero-Loss Lower Bound for $G_n$

**Theorem 1.** *Let $n \ge 1$ and let $H = (V_H, E_H)$ be any digraph (finite or infinite) admitting a $\star$-weak simulation $(R, \varsigma)$ of $G_n$. Then Thief has a winning strategy in $\mathrm{ET}(H, n-1)$ (and hence in $\mathrm{Ent}(H, k)$ for all $0 \le k \le n-1$). Consequently, if $H$ is finite, $\mathrm{Ent}(H) \ge n$.*

*Proof.* Define the following subsets of $V_H$:
$$S_i := f^{-1}(\{v_i\}), \qquad Q_{i,j} := f^{-1}(P_{i,j}), \qquad L_i := S_i \cup Q_{i,i} \quad (i, j \in [n]),$$
and, for $i, j \in [n]$ with $i \neq j$,
$$B_{i,j} := Q_{i,j} \cup L_j = Q_{i,j} \cup Q_{j,j} \cup S_j.$$
Because $f$ is a partial function on $V_H$, preimages of pairwise disjoint subsets of $V_{G_n}$ are pairwise disjoint. Therefore, for every fixed $i \in [n]$, the $n$ subsets
$$L_i \quad \text{and} \quad B_{i,j} \;\;(j \in [n] \setminus \{i\})$$
are **pairwise disjoint** in $V_H$:
- $L_i = f^{-1}(\{v_i\} \cup P_{i,i})$ is disjoint from $B_{i,j} = f^{-1}(P_{i,j} \cup P_{j,j} \cup \{v_j\})$ because $i \neq j$ implies $v_i \neq v_j$ and the index pairs $(i, i), (i, j), (j, j)$ are pairwise distinct.
- For distinct $j_1, j_2 \in [n] \setminus \{i\}$, $B_{i,j_1}$ is disjoint from $B_{i,j_2}$ because $v_{j_1} \neq v_{j_2}$ and the four index pairs $(i, j_1), (j_1, j_1), (i, j_2), (j_2, j_2)$ are pairwise distinct (as $j_1 \neq j_2$, $j_1 \neq i$, and $j_2 \neq i$).

Likewise, $L_0, \dots, L_{n-1}$ are pairwise disjoint.

Next, for any $i, j \in [n]$ and any $h \in V_H$ with $v_i R h$, define a **macro-path** $\tau_{i,j}(h)$ in $H$ by following the $\star$-weak simulation along the 6-edge cycle path $v_i \to v_{i,j,1} \to v_{i,j,2} \to v_{i,j,3} \to v_{i,j,4} \to v_{i,j,5} \to v_j$:
$$\tau_{i,j}(h) := \varsigma(v_i, v_{i,j,1}, h) \cdot \varsigma(v_{i,j,1}, v_{i,j,2}, a_1) \cdot \varsigma(v_{i,j,2}, v_{i,j,3}, a_2) \cdot \varsigma(v_{i,j,3}, v_{i,j,4}, a_3) \cdot \varsigma(v_{i,j,4}, v_{i,j,5}, a_4) \cdot \varsigma(v_{i,j,5}, v_j, a_5),$$
where each $a_r$ ($1 \le r \le 5$) is the target of the preceding segment (so $v_{i,j,r} R a_r$), and the target $h'$ of $\varsigma(v_{i,j,5}, v_j, a_5)$ satisfies $v_j R h'$ (hence $h' \in S_j \subseteq L_j$ by (F2)). Because each segment lies in $\Pi^+(H)$, $\tau_{i,j}(h)$ is a finite path of length at least $6$ from $h$ to $h'$. By (F1), every vertex $x$ visited by $\tau_{i,j}(h)$ satisfies:
- if $i = j$: $f(x) \in \{v_i\} \cup P_{i,i}$, so **$x \in L_i$**;
- if $i \neq j$: $f(x) \in \{v_i\} \cup P_{i,j} \cup \{v_j\}$, so **$x \in S_i \cup Q_{i,j} \cup S_j \subseteq L_i \cup B_{i,j}$**.

Recall that any finite path $\pi$ in $H$ from $x$ to $y$ can be reduced (by repeatedly deleting cycles) to a **simple** path $\mathrm{simp}(\pi)$ from $x$ to $y$ whose vertex set is a subset of the vertices of $\pi$ (and if $x \neq y$, $\mathrm{simp}(\pi)$ has length at least $1$).

**Case $n = 1$.** In $\mathrm{ET}(H, 0)$, Cops always has $C = \emptyset$. By surjectivity of $R$, Thief chooses $h_0 \in V_H$ with $v_0 R h_0$, and thereafter repeatedly traverses the nonempty macro-paths $\tau_{0,0}(h_0), \tau_{0,0}(h_1), \dots$ (where $v_0 R h_t$ and $h_{t+1}$ is the target of $\tau_{0,0}(h_t)$). Every move is legal since $C = \emptyset$, yielding an infinite play won by Thief.

**Case $n \ge 2$.** We describe a strategy for Thief in $\mathrm{ET}(H, n-1)$ maintaining the following invariant at **every** Thief turn $(u, C, \mathrm{Thief})$:

> **Invariant.** There exist an index $j \in [n]$, a vertex $h_j \in V_H$ with $v_j R h_j$, and a **simple** path $\gamma = u_0 u_1 \dots u_m$ ($m \ge 0$) in $H$ such that:
> 1. $u_0 = u$ and $u_m = h_j$;
> 2. $\{u_1, \dots, u_m\} \cap C = \emptyset$ (vacuous if $m = 0$);
> 3. **either (Mode A)** $C \cap L_j = \emptyset$, **or (Mode B)** $u \in L_j$ and $C \cap L_j = \{u\}$.

Notice that $u_0 = u$ and $u_m = h_j \in S_j \subseteq L_j$ (by (F2)). Moreover, the invariant does not assume $H$ is simple (self-loops in $H$ are allowed) or that $u_0, \dots, u_{m-1}$ lie in any single region.

**Initialization.** Since $R$ is surjective, pick $h_0 \in V_H$ with $v_0 R h_0$. By (F2), $h_0 \in S_0 \subseteq L_0$. Thief opens at $(h_0, \emptyset, \mathrm{Cops})$. Cops replies with $(h_0, C, \mathrm{Thief})$ where $C \subseteq \{h_0\}$. Set $j := 0$, $h_j := h_0$, and $\gamma := (h_0)$ ($m = 0$). Conditions (1) and (2) hold trivially; if $C = \emptyset$ then Mode A holds, and if $C = \{h_0\}$ then Mode B holds (since $h_0 \in L_0$ and $C \cap L_0 = \{h_0\}$).

**Step.** Suppose it is Thief's turn at $(u, C, \mathrm{Thief})$ with $|C| \le n-1$, and the invariant holds for $(j, h_j, \gamma)$ where $\gamma = u_0 u_1 \dots u_m$. We specify a legal Thief move $(u, C, \mathrm{Thief}) \to (u', C, \mathrm{Cops})$ (i.e., $(u, u') \in E_H$ and $u' \notin C$) and show that after **any** legal Cops reply $(u', C, \mathrm{Cops}) \to (u', C', \mathrm{Thief})$ (so $C' \subseteq C \cup \{u'\}$ and $|C'| \le n-1$), the invariant is restored.

- **Case 1: Mode A holds ($C \cap L_j = \emptyset$) and $m \ge 1$.**
  Thief sets $u' := u_1$ and moves along $(u_0, u_1) \in E_H$. This is legal because $u_1 \notin C$ by (2). After Cops replies with $C' \subseteq C \cup \{u_1\}$, take $(j, h_j, \gamma')$ with $\gamma' := u_1 u_2 \dots u_m$.
  - $\gamma'$ is simple with source $u_1$ and target $h_j$, so (1) holds.
  - $\{u_2, \dots, u_m\} \cap C = \emptyset$ by (2), and $u_1 \notin \{u_2, \dots, u_m\}$ because $\gamma$ is simple; hence $\{u_2, \dots, u_m\} \cap C' = \emptyset$, proving (2).
  - Since $C \cap L_j = \emptyset$ and $C' \subseteq C \cup \{u_1\}$, we have $C' \cap L_j \subseteq \{u_1\} \cap L_j$. If $C' \cap L_j = \emptyset$, Mode A holds; otherwise $u_1 \in L_j$ and $C' \cap L_j = \{u_1\}$, so Mode B holds.

- **Case 2: Mode A holds ($C \cap L_j = \emptyset$) and $m = 0$ (so $u = h_j$ and $v_j R h_j$).**
  Consider the macro-path $\tau_{j,j}(h_j) = y_0 y_1 \dots y_r$ ($r \ge 6$, $y_0 = h_j$, $v_j R y_r$, and all $y_t \in L_j$). Set $u' := y_1$ and move along $(h_j, y_1) \in E_H$. This is legal because $y_1 \in L_j$ and $C \cap L_j = \emptyset$, so $y_1 \notin C$. After Cops replies with $C' \subseteq C \cup \{y_1\}$, let $\gamma' := \mathrm{simp}(y_1 y_2 \dots y_r)$ (a simple path from $y_1$ to $h_j' := y_r$, possibly of length $0$ if $y_1 = y_r$), and take $(j, h_j', \gamma')$.
  - $v_j R h_j'$, and $\gamma'$ is simple from $y_1$ to $h_j'$, so (1) holds.
  - Write $\gamma' = z_0 z_1 \dots z_q$ ($z_0 = y_1$, $z_q = h_j'$). Every vertex $z_t$ lies in $\{y_1, \dots, y_r\} \subseteq L_j$, so $\{z_1, \dots, z_q\} \cap C = \emptyset$ (as $C \cap L_j = \emptyset$). Moreover $y_1 \notin \{z_1, \dots, z_q\}$ because $\gamma'$ is simple. Hence $\{z_1, \dots, z_q\} \cap C' = \emptyset$, proving (2).
  - Since $y_1 \in L_j$, $C \cap L_j = \emptyset$, and $C' \subseteq C \cup \{y_1\}$, either $C' \cap L_j = \emptyset$ (Mode A) or $C' \cap L_j = \{y_1\}$ (Mode B).
  *(Note: this handles self-loops $y_1 = h_j$ without exception.)*

- **Case 3: Mode B holds ($u \in L_j$ and $C \cap L_j = \{u\}$).**
  Because $u \in C \cap L_j$ and $|C| \le n - 1$, we have $|C \setminus L_j| \le n - 2$. Since the $n - 1$ sets $B_{j, \ell}$ ($\ell \in [n] \setminus \{j\}$) are pairwise disjoint and disjoint from $L_j$, by the pigeonhole principle there exists $\ell \in [n] \setminus \{j\}$ such that
  $$C \cap B_{j, \ell} = \emptyset.$$
  Consider the macro-path $\tau_{j,\ell}(h_j)$ from $h_j$ to some $h_\ell \in V_H$ with $v_\ell R h_\ell$ (so $h_\ell \in S_\ell \subseteq L_\ell$ by (F2)). Every vertex of $\tau_{j,\ell}(h_j)$ lies in $L_j \cup B_{j,\ell}$. Form the concatenated path $\pi := \gamma \cdot \tau_{j,\ell}(h_j)$ from $u$ to $h_\ell$, and let $\delta := \mathrm{simp}(\pi) = w_0 w_1 \dots w_s$ be its simplification to a simple path from $w_0 = u$ to $w_s = h_\ell$.
  - Since $u \in L_j$, $h_\ell \in L_\ell$, and $L_j \cap L_\ell = \emptyset$ (as $\ell \neq j$), we have $u \neq h_\ell$, so **$s \ge 1$**.
  - Every vertex $w_t$ ($1 \le t \le s$) lies in $\{u_1, \dots, u_m\} \cup L_j \cup B_{j,\ell}$ and satisfies $w_t \neq u$ (as $\delta$ is simple), so $w_t \in \{u_1, \dots, u_m\} \cup (L_j \setminus \{u\}) \cup B_{j,\ell}$. All three sets are disjoint from $C$: $\{u_1, \dots, u_m\} \cap C = \emptyset$ by (2), $(L_j \setminus \{u\}) \cap C = \emptyset$ because $C \cap L_j = \{u\}$, and $B_{j,\ell} \cap C = \emptyset$ by the choice of $\ell$. Therefore
    $$\{w_1, \dots, w_s\} \cap C = \emptyset.$$
  Thief sets $u' := w_1$ and moves along $(u, w_1) \in E_H$, which is legal since $w_1 \notin C$. After Cops replies with $C' \subseteq C \cup \{w_1\}$, take $(\ell, h_\ell, \delta')$ with $\delta' := w_1 w_2 \dots w_s$.
  - $v_\ell R h_\ell$, and $\delta'$ is simple from $w_1$ to $h_\ell$, proving (1).
  - $\{w_2, \dots, w_s\} \cap C = \emptyset$ and $w_1 \notin \{w_2, \dots, w_s\}$ (as $\delta$ is simple), so $\{w_2, \dots, w_s\} \cap C' = \emptyset$, proving (2).
  - Since $L_\ell \subseteq B_{j,\ell}$ and $C \cap B_{j,\ell} = \emptyset$, we have $C \cap L_\ell = \emptyset$. As $C' \subseteq C \cup \{w_1\}$, we have $C' \cap L_\ell \subseteq \{w_1\} \cap L_\ell$. If $C' \cap L_\ell = \emptyset$, Mode A holds; otherwise $w_1 \in L_\ell$ and $C' \cap L_\ell = \{w_1\}$, so Mode B holds.

Because every Thief turn admits a legal move preserving the invariant (in Cases 1, 2, and 3, Thief never gets stuck), every play against this strategy is infinite and hence won by Thief. Therefore Cops has no winning strategy in $\mathrm{ET}(H, n-1)$ or in $\mathrm{Ent}(H, k)$ for any $0 \le k \le n-1$. If $H$ is finite, $\mathrm{Ent}(H) \ge n$. $\square$

---

## 3. Self-Contained Verification of $G_n \in \mathcal{L}_n$, Strong Synchronization, and Corollary

For completeness (since **Proposition 5.1**, p. 17, `ourgames.tex` L103–106 omits the proof of $\mathrm{Ent}(G_n) = n$ and **Section 6.5**, **Proposition 6.11**, p. 23, `appendix.tex` L433 has a typo $Pos_E^{G_n}$ for $Pos_A^{G_n}$), we verify the remaining ingredients explicitly.

**Lemma 2 ($G_n \in \mathcal{L}_n$ and $\mathrm{Ent}(G_n) = n$).** *For every $n \ge 1$, $\mathrm{Ent}(G_n) = n$, hence $G_n \in \mathcal{L}_n$.*

*Proof.* For $\mathrm{Ent}(G_n) \le n$, Cops plays in $\mathrm{Ent}(G_n, n)$ by placing a cop on each hub $v_i$ ($i \in [n]$) the first time Thief visits $v_i$, never moving or removing any cop, and skipping on all other moves. Since there are only $n$ hubs, $|C| \le n$ always holds, and Thief can visit each hub at most once. Between hub visits (as well as before the first hub visit and after the last), every move advances $k$ along $v_{i,j,1} \to \dots \to v_{i,j,5} \to v_j$ or ends at a dead-end draw position $w_{i,j,k}$, taking at most $6$ steps (at most $5$ before the first hub). Thus every play ends in at most $6n + 5$ Thief moves, so Cops wins $\mathrm{Ent}(G_n, n)$ and $\mathrm{Ent}(G_n) \le n$. Since $G_n \sim G_n$, **Section 1**, eq. (1) gives $G_n \in \mathcal{L}_n$.

For $\mathrm{Ent}(G_n) \ge n$, $G_n$ is bipartite (every move toggles the parity of $k$, or enters $Pos_D^{G_n}$), has girth $6 \ge 4$ (draw positions have degree $1$; deleting them leaves the complete directed graph with self-loops on $\{v_0, \dots, v_{n-1}\}$ with every edge and self-loop subdivided into a path of length $6$, so the shortest cycle in the undirected graph $S(G_n)$ has length $6$), and admits the identity $\star$-weak simulation ($R = \mathrm{id}_{V_{G_n}}$, $\varsigma(g, g', g) = gg'$: if two distinct edges share a vertex on their length-1 paths, that vertex is a shared endpoint, so $|\{g, g', \tilde g, \tilde g'\}| = 3$). Theorem 1 therefore yields $\mathrm{Ent}(G_n) \ge n$. $\square$

**Lemma 3 (Strong synchronization of $G_n$).** *For every $n \ge 1$, the game $G_n$ is strongly synchronizing (**Section 4**, **Definition 4.1**, p. 13, `hierarchyth.tex`, L19–36), and every position of $G_n$ is reachable from $p_\star^{G_n} = v_0$.*

*Proof.* Reachability: for every $i \in [n]$, $v_0 \to v_{0,i,1} \to \dots \to v_{0,i,5} \to v_i$ reaches $v_i$; from $v_i$ all $v_{i,j,k}$ ($k \in \{1,\dots,5\}$) are reachable; and from every $v_{i,j,k}$ the draw position $w_{i,j,k}$ is reachable. As noted in Lemma 2, $G_n$ is bipartite and has girth $6 > 4$. It remains to verify conditions (1) and (2) of **Definition 4.1** (following **Section 6.5**, Lemmas 6.8–6.10 and Proposition 6.11, pp. 22–23, `appendix.tex`, L282–440, fixing the typos `v_{i'',j''',k''}` at L311 and `Pos_E^{G_n}` at L433):

- **Claim A (Lemma 6.8, p. 22, `lemma:zerosigma`):** *If $(G_n, w_{i,j,k}) \le (G_n, g)$, then $g = w_{i,j,k}$ or ($g = v_{i,j,k}$ and $v_{i,j,k} \in Pos_E^{G_n}$).*
  Indeed, recall that the draw labels $x_{i,j,k}$ are pairwise distinct and draw positions have no outgoing moves.
  - If $g = w_{i',j',k'} \in Pos_D^{G_n}$, Mediator loses immediately unless $(i',j',k') = (i,j,k)$.
  - If $g = v_{i',j',k'} \in Pos_A^{G_n}$ with $(i',j',k') \neq (i,j,k)$, Opponents moves $(w_{i,j,k}, v_{i',j',k'}) \to (w_{i,j,k}, w_{i',j',k'})$, a losing position for Mediator.
  - If $g = v_{i,j,k} \in Pos_A^{G_n}$, Opponents moves to $(w_{i,j,k}, v_{i',j',k'})$ for a cycle successor $v_{i',j',k'} \in Pos_E^{G_n}$ of $v_{i,j,k}$ (distinct from $v_{i,j,k}$). Mediator must move on the right board: moving to $w_{i',j',k'}$ loses immediately, and moving to any cycle successor $v_{i'',j'',k''} \in Pos_A^{G_n}$ of $v_{i',j',k'}$ satisfies $(i'',j'',k'') \neq (i,j,k)$ (since $G_n$ has girth $6 > 2$, ruling out 2-cycles), reducing to the previous case.
  - If $g = v_{i',j',k'} \in Pos_E^{G_n}$ with $(i',j',k') \neq (i,j,k)$, Mediator must move on the right board: moving to $w_{i',j',k'}$ loses immediately, and moving to any cycle successor $v_{i'',j'',k''} \in Pos_A^{G_n}$ reduces to one of the two $Pos_A^{G_n}$ cases above.

- **Claim B (Lemma 6.9, p. 22, `lemma:pizero`, dual of Claim A):** *If $(G_n, g) \le (G_n, w_{i,j,k})$, then $g = w_{i,j,k}$ or ($g = v_{i,j,k}$ and $v_{i,j,k} \in Pos_A^{G_n}$).*
  Proof is the board-swapped dual of Claim A, exchanging left/right boards and $Pos_E^{G_n}$/$Pos_A^{G_n}$: Opponents controls $Pos_E^{G_n}$ on the left board, and at any draw pair $(w_{i',j',k'}, w_{i,j,k})$ with $(i',j',k') \neq (i,j,k)$ the position lies in $\mathcal{L}(M)$ (a loss for Mediator / win for Opponents, whereas Opponents loses at $\mathcal{L}(O)$ only when draw labels match). Explicitly:
  - if $g = w_{i',j',k'} \in Pos_D^{G_n}$ with $(i',j',k') \neq (i,j,k)$, then $(g, w_{i,j,k}) \in \mathcal{L}(M)$ (0 moves);
  - if $g = v_{i',j',k'} \in Pos_E^{G_n}$ with $(i',j',k') \neq (i,j,k)$, Opponents moves left to $(w_{i',j',k'}, w_{i,j,k}) \in \mathcal{L}(M)$ (1 move);
  - if $g = v_{i,j,k} \in Pos_E^{G_n}$, Opponents moves left to a cycle successor $v_{i',j',k'} \in Pos_A^{G_n}$, after which Mediator must move left either to $w_{i',j',k'}$ (entering $\mathcal{L}(M)$, 2 moves total) or to a cycle successor $v_{i'',j'',k''} \in Pos_E^{G_n}$ with $(i'',j'',k'') \neq (i,j,k)$ (since $G_n$ has girth $6 > 2$), reducing to the previous case (3 moves total);
  - if $g = v_{i',j',k'} \in Pos_A^{G_n}$ with $(i',j',k') \neq (i,j,k)$, Mediator must move left either to $w_{i',j',k'}$ (1 move) or to a cycle successor in $Pos_E^{G_n}$, reducing to one of the two $Pos_E^{G_n}$ cases (at most 4 moves total).
  *(Although $\rho^{G_n} \equiv 1$ is constant odd so $\langle G_n, G_n \rangle$ is not self-dual on infinite plays, Opponents' strategy here — and in Claim A — forces a **finite** win in at most $4$ moves at $\mathcal{L}(M)$, so no infinite play occurs and the odd priority never affects the outcome.)*

- **Claim C (Lemma 6.10, p. 22, `lemma:pisigma`):** *If $(G_n, v_{i,j,k}) \le (G_n, v_{i',j',k'})$ with $v_{i,j,k} \neq v_{i',j',k'}$, then either ($v_{i,j,k} \in Pos_A^{G_n}$ and $(v_{i,j,k}, v_{i',j',k'}) \in M^{G_n}$) or ($v_{i',j',k'} \in Pos_E^{G_n}$ and $(v_{i',j',k'}, v_{i,j,k}) \in M^{G_n}$).*
  Let $a := v_{i,j,k}$ and $b := v_{i',j',k'}$.
  - If $a \in Pos_A^{G_n}$ and $b \in Pos_A^{G_n}$: Opponents plays $(a, b) \to (a, w_{i',j',k'})$, losing for Mediator by Claim B (since $a \neq b$ and $a \neq w_{i',j',k'}$).
  - If $a \in Pos_E^{G_n}$ and $b \in Pos_E^{G_n}$: Opponents plays $(a, b) \to (w_{i,j,k}, b)$, losing for Mediator by Claim A.
  - If $a \in Pos_E^{G_n}$ and $b \in Pos_A^{G_n}$: Opponents plays $(a, b) \to (w_{i,j,k}, b)$, losing for Mediator by Claim A (since $b \notin Pos_E^{G_n}$ and $b \neq w_{i,j,k}$).
  - If $a \in Pos_A^{G_n}$ and $b \in Pos_E^{G_n}$: it is Mediator's turn. Moving to $w_{i,j,k}$ on the left loses by Claim A (since $b \neq v_{i,j,k}$), and moving to $w_{i',j',k'}$ on the right loses by Claim B (since $a \neq v_{i',j',k'}$). If Mediator moves left to $(a', b)$ with $a' \in Pos_E^{G_n}$, the $Pos_E / Pos_E$ case forces $a' = b$, hence $(a, b) \in M^{G_n}$. If Mediator moves right to $(a, b')$ with $b' \in Pos_A^{G_n}$, the $Pos_A / Pos_A$ case forces $b' = a$, hence $(b, a) \in M^{G_n}$.

Now verify `StrongSynch` (1) and (2):
1. Suppose $(G_n, g) \sim (G_n, \tilde g)$.
   - If $g = w_{i,j,k}$ and $g \neq \tilde g$, Claim A forces $\tilde g = v_{i,j,k} \in Pos_E^{G_n}$ while Claim B forces $\tilde g = v_{i,j,k} \in Pos_A^{G_n}$, contradiction.
   - If $g = v_{i,j,k} \in Pos_E^{G_n}$, note $(G_n, w_{i,j,k}) \le (G_n, g)$ (from $(w_{i,j,k}, g)$, Mediator immediately moves right to $(w_{i,j,k}, w_{i,j,k})$). Transitivity gives $(G_n, w_{i,j,k}) \le (G_n, \tilde g)$, so Claim A gives $\tilde g \in \{w_{i,j,k}, v_{i,j,k}\}$. We cannot have $\tilde g = w_{i,j,k}$, for then $(G_n, g) \le (G_n, w_{i,j,k})$ contradicts Claim B (as $g \in Pos_E^{G_n}$). Thus $\tilde g = g$.
   - If $g = v_{i,j,k} \in Pos_A^{G_n}$, dually $(G_n, \tilde g) \le (G_n, g) \le (G_n, w_{i,j,k})$, so Claim B gives $\tilde g \in \{w_{i,j,k}, v_{i,j,k}\}$ and Claim A rules out $\tilde g = w_{i,j,k}$. Thus $\tilde g = g$.
2. Suppose $(G_n, g) \le (G_n, \tilde g)$ and $(G_n, \tilde g) \not\le (G_n, g)$ (hence $g \neq \tilde g$). If $g = w_{i,j,k}$, Claim A gives $\tilde g = v_{i,j,k} \in Pos_E^{G_n}$ and $(\tilde g, g) \in M^{G_n}$. If $\tilde g = w_{i,j,k}$, Claim B gives $g = v_{i,j,k} \in Pos_A^{G_n}$ and $(g, \tilde g) \in M^{G_n}$. If both $g, \tilde g \in Pos_{E,A}^{G_n}$, Claim C gives the required alternative. $\square$

*(Remark on **Proposition 4.3**, p. 14, `weaksim:game:prop`, `hierarchyth.tex`, L100–256: if $H \in \mathcal{G}$ satisfies $G_n \sim H$, we may assume $p_\star^H \in Pos_A^H$ — matching $p_\star^{G_n} = v_0 \in Pos_A^{G_n}$ — by adjoining a fresh initial position $\tilde p_\star^H \in Pos_A^{\tilde H}$ with the single move $(\tilde p_\star^H, p_\star^H)$ and priority $\rho^{\tilde H}(\tilde p_\star^H) := Max^H + 1 \in \mathbb{N}$ (note $Max^H \ge -1$, so $Max^H + 1 \ge 0$). Then $Top^{\tilde H} = \{\tilde p_\star^H\}$ and the predecessor game $\tilde H^-$ (`parity-games.tex`, L136–189) is $H$ together with the isolated draw vertex $\tilde p_\star^H$ (having neither incoming nor outgoing edges in $\tilde H^-$). By straightforward induction on $|Pos_{E,A}^H|$, adding isolated draw vertices leaves the equations and interpretation on $Pos_{E,A}^H$ unchanged over every complete lattice $L$ (for every $g \in Pos_{E,A}^H$, $\mathtt{pr}_g \circ \llbracket \tilde H^- \rrbracket(X_{\{\tilde p_\star^H\}}, X_{Pos_D^H}) = \mathtt{pr}_g \circ \llbracket H \rrbracket(X_{Pos_D^H})$, independent of $X_{\tilde p_\star^H}$), while the top-level equation at $\tilde p_\star^H \in Pos_A^{\tilde H} \cap Top^{\tilde H}$ is $x_{\tilde p_\star^H} = \bigwedge \{x_{p_\star^H}\} = x_{p_\star^H}$ (whether $p_\star^H \in Pos_{E,A}^H$ or $p_\star^H \in Pos_D^H$). Hence (whether $Max^{\tilde H}$ is odd or even) the pointed semantics $\llbracket \tilde H \rrbracket$ and $\llbracket H \rrbracket$ coincide identically in every complete lattice $L$, so $\tilde H \sim H$ by **Theorem 2.3** (p. 7). Moreover, $\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H)$: for $\le$, since $\tilde p_\star^H$ has in-degree $0$, Cops simply skips if Thief starts there, after which play enters $H$ and never returns; for $\ge$, since $H \subseteq \tilde H$ has no edges back to $\tilde p_\star^H$, any Thief winning strategy in $\mathrm{Ent}(H, k)$ remains winning in $\mathrm{Ent}(\tilde H, k)$. Then **Proposition 4.3** produces a $\star$-weak simulation $(R, \varsigma)$ of $G_n$ by $\tilde H$.)*

*(Quick double-check of **Proposition 4.3** for all edge cases: (i) in **Lemma 6.5**, p. 20, `appendix.tex` L152–170, copycat uniqueness holds in $\langle G_n, G_n \rangle$ including when $g' \in Pos_D^{G_n}$, because if $(G_n, g') \le (G_n, \tilde g)$ with $g' \in Pos_D^{G_n}$ and $\tilde g \in Pos_{A,D}^{G_n} \setminus \{g'\}$, this directly contradicts Claim A (and dually Claim B when $g \in Pos_A^{G_n}$ and $(G_n, \tilde g) \le (G_n, g')$ with $\tilde g \in Pos_{E,D}^{G_n} \setminus \{g'\}$); (ii) in `hierarchyth.tex` L153–164, when $g' \in Pos_D^{G_n}$ and $h^* \in \varsigma(g, g', h_0)$ satisfies $h^* \in Pos_D^{\tilde H}$, $h^*$ is the target of the path and $(g', h^*, g')$ gives $(G_n, g') \sim (\tilde H, h^*)$, so functionality of $R$ handles the $\star$-property immediately; (iii) no infinite play solely on the central board $\tilde H$ can occur in $T = S \parallel S'$ because $\pi_{G_n}$ being finite would force $\pi_{\tilde H}$ to be simultaneously winning for Eva (in $S$) and for Adam (in $S'$), impossible.)*

**Corollary 4.** *For every integer $n \ge 1$, the inclusion $\mathcal{L}_{n-1} \subseteq \mathcal{L}_n$ is strict: $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$.*

*Proof.* The inclusion $\mathcal{L}_{n-1} \subseteq \mathcal{L}_n$ is immediate from **Section 1**, eq. (1). By Lemma 2, $G_n \in \mathcal{L}_n$. Suppose for contradiction that $G_n \in \mathcal{L}_{n-1}$. Then there exists a finite game $H \in \mathcal{G}$ such that $G_n \sim H$ and $\mathrm{Ent}(H) \le n - 1$. Adjoining a fresh $Pos_A$-initial position if needed yields a finite game $\tilde H \in \mathcal{G}$ with $G_n \sim \tilde H$, $p_\star^{\tilde H} \in Pos_A^{\tilde H}$, and $\mathrm{Ent}(\tilde H) = \mathrm{Ent}(H) \le n - 1$. By Lemma 3 and **Proposition 4.3**, there exists a $\star$-weak simulation of $G_n$ by $\tilde H$. By Theorem 1, $\mathrm{Ent}(\tilde H) \ge n$, contradicting $\mathrm{Ent}(\tilde H) \le n - 1$. Hence $G_n \notin \mathcal{L}_{n-1}$, and therefore $\mathcal{L}_{n-1} \subsetneq \mathcal{L}_n$. $\square$

---

## 4. Exact Computational Verification

[verify.py](verify.py) (zero floats, zero `/` operators, AST-checked, executed with `.venv/bin/python -B -W error -u`) verifies:
1. Structural axioms of $G_n$ ($n = 1, 2, 3, 4$): bipartiteness, exact undirected girth $= 6 > 4$, reachability from $p_\star^{G_n} = v_0$, and pairwise disjointness of $L_i$ and $B_{i,j}$ ($j \neq i$).
2. Exact 1-priority parity-game verification of `StrongSynch` (1) and (2) for $G_1$ (all $12^2 = 144$ position pairs) and $G_2$ (all $44^2 = 1936$ position pairs) — solving $\langle G_n, G_n \rangle$ exactly!
3. Exact entanglement game solver (least fixed-point attractor): $\mathrm{Ent}(G_1) = 1$ (full 12-vertex $G_1$), $\mathrm{Ent}(G_2) = 2$ (hub-and-cycle core, plus contracted $G_1, G_2, G_3$), and exact Cops hub-blocking strategy check for $\mathrm{Ent}(G_n) \le n$.
4. Exhaustive reachable-state verification of the **exact deterministic Mode A / Mode B Thief strategy** from Theorem 1 against **all legal Cops moves in $\mathrm{ET}(H, n-1)$** (including generalized retire/replace moves!) across an adversarial suite of verified $\star$-weak simulations $(H, R, \varsigma)$ of $G_1$ ($k=0$), $G_2$ ($k=1$), and $G_3$ ($k=2$):
   - identity simulation $H = G_n$;
   - split hubs ($|R^{-1}(v_i)| \ge 2$ plus internal non-$R$ hub vertices);
   - shared entry/exit vertices inside $S_i$;
   - self-loops $(h, h) \in E_H$ on hub vertices;
   - explicit alternation between $S_j$ and $f^{-1}(v_{i,j,5})$ inside $\varsigma(v_{i,j,5}, v_j, a_5)$ (stress-testing Case 3 when $w_1 \in L_j \cap C'$ or when entering $S_j$ before visiting $Q_{i,j}$);
   - randomized $\star$-weak simulations.
   For every test graph $H$, `verify.py` independently checks all axioms of Definition `def:starwek`, computes `f(h)` from `(eq:deff)`, verifies `(F1)` and `(F2)`, and performs a complete BFS over all reachable Thief states under our strategy confirming (i) invariant holds, (ii) move is legal, and (iii) zero dead ends (every play is infinite).
