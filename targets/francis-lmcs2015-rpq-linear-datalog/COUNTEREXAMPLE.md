# Counterexample: Linear Binary Datalog Does Not Express All Monotone RPQ Rewritings

**Answer: NO.** There exist a finite alphabet $\sigma$ ($|\sigma| = 5$), a finite view $\mathbf{V}$ of $9$ ($\varepsilon$-free) Regular Path Queries, and an ($\varepsilon$-free) Regular Path Query $Q$ such that:
1. $\mathbf{V}$ **monotonically determines** $Q$ — witnessed explicitly by a positive (non-linear) Datalog rewriting $R$ of $Q$ over $\mathbf{V}$ (Theorem 1);
2. **No** linear Datalog program over $\tau = \mathbf{V}$ (at most one internal/IDB predicate occurrence per rule body) using internal predicates of arity at most $2$ — even allowing equality `=` and arity-$0$ or arity-$1$ IDBs — rewrites $Q$ using $\mathbf{V}$ (Theorem 3).

This resolves the open problem in N. Francis, L. Segoufin, and C. Sirangelo, *Datalog Rewritings of Regular Path Queries using Views*, *Logical Methods in Computer Science* **11**(4:14), 2015, pp. 1–27 (`doi:10.2168/LMCS-11(4:14)2015`, `arXiv:1511.00938v2`), §7, p. 27:

> "We may wonder whether a simpler query language than Datalog could suffice to express monotone rewritings of RPQ queries using RPQ views. For instance all examples we are aware of use only the transitive closure of binary Conjunctive Regular Path Queries. It is then natural to ask whether linear Datalog (where at most one internal predicate may occur in the body of each rule), using internal predicates of arity at most 2, can express all monotone rewritings. We leave this interesting question for future work."

*(Remark: Even non-linear binary Datalog expresses $R$ — Rule 4 below uses only binary IDBs $T_a^+, T_b^+, T_c^+$ and $R$ — so linearity is the essential obstruction.)*

---

## 1. The Counterexample $(\sigma, \mathbf{V}, Q)$

Let $\sigma = \{a, b, c, x_0, y_0\}$. For $\alpha \in \{a, c\}$, define the regular language of words over $\{\alpha\}$ of length not divisible by $6$:
$$\alpha_{\not\equiv 0} := (\alpha \mid \alpha^2 \mid \alpha^3 \mid \alpha^4 \mid \alpha^5)(\alpha^6)^*.$$
Define the view $\mathbf{V}$ over $\tau = \{V_{a1}, V_{a2}, V_{b1}, V_{b2}, V_{c1}, V_{c2}, V_1, V_2, V_3\}$ by the $9$ $\varepsilon$-free RPQs:
- For each $\alpha \in \{a, b, c\}$: $V_{\alpha 1} := \alpha \mid \alpha\alpha$ and $V_{\alpha 2} := \alpha\alpha \mid \alpha\alpha\alpha$ (reusing the Example 3 gadget of p. 17 on each letter $\alpha$);
- $V_1 := (a^6)^+(b^6)^+ \mid x_0$;
- $V_2 := (b^6)^+(c^6)^+ \mid y_0$;
- $V_3 := (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$.

Define the $\varepsilon$-free RPQ query $Q$ over $\sigma$ by:
$$Q := (a^6)^+(b^6)^+ c^+ \;\Big|\; a^+(b^6)^+(c^6)^+ \;\Big|\; (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+ \;\Big|\; x_0 c_{\not\equiv 0} \;\Big|\; a_{\not\equiv 0} y_0.$$

*(Note on terminology: Following §2, pp. 4–5 of Francis–Segoufin–Sirangelo, a graph database $D$ is a finite $\sigma$-structure, paths are finite walks $\pi = x_0 a_0 x_1 \dots x_m$, and a Datalog rule has the form $I(\bar{x}) :\!-\; I_1(\bar{x}_1) \wedge \dots \wedge I_k(\bar{x}_k)$ with designated binary goal predicate. All expressions above are $\varepsilon$-free, so the counterexample holds identically under both $\varepsilon$-allowing and $\varepsilon$-forbidding RPQ semantics.)*

---

## 2. Theorem 1: $\mathbf{V}$ Monotonically Determines $Q$

For each $\alpha \in \{a, b, c\}$, define the binary Datalog predicates $T_\alpha$ and $T_\alpha^+$ (as in Example 3, p. 17):
- $T_\alpha(x, y) :\!-\; \bigwedge_{t=0}^2 \bigl(V_{\alpha 1}(z_t, z_{t+1}) \wedge V_{\alpha 2}(z_t, z_{t+1})\bigr)$ (with $z_0 = x, z_3 = y$);
- $T_\alpha^+(x, y) :\!-\; T_\alpha(x, y)$ and $T_\alpha^+(x, y) :\!-\; T_\alpha^+(x, z) \wedge T_\alpha(z, y)$.

Define the auxiliary binary predicates $V_{c,\mathrm{nz}}(x, y)$ and $V_{a,\mathrm{nz}}(x, y)$ as the finite unions (each written as Datalog rules):
$$V_{c,\mathrm{nz}} := S_c \;\cup\; (S_c \circ T_c^+), \qquad S_c := V_{c1} \cup V_{c2} \cup (V_{c1} \circ V_{c1}) \cup (V_{c1} \circ V_{c2}),$$
and symmetrically $V_{a,\mathrm{nz}} := S_a \cup (S_a \circ T_a^+)$ with $S_a := V_{a1} \cup V_{a2} \cup (V_{a1} \circ V_{a1}) \cup (V_{a1} \circ V_{a2})$.

Finally, define the positive Datalog program $R(u, v)$ over $\tau$ by the four rules:
1. $R(u, v) :\!-\; V_3(u, v)$
2. $R(u, v) :\!-\; V_1(u, w) \wedge V_{c,\mathrm{nz}}(w, v)$
3. $R(u, v) :\!-\; V_{a,\mathrm{nz}}(u, z) \wedge V_2(z, v)$
4. $R(u, v) :\!-\; T_a^+(u, z) \wedge T_b^+(z, w) \wedge T_c^+(w, v) \wedge V_1(u, w) \wedge V_2(z, v)$.

**Theorem 1.** *For every graph database $D$ over $\sigma$, $R(\mathbf{V}(D)) = Q(D)$. In particular, since $R$ is positive Datalog (hence monotone), $\mathbf{V}$ monotonically determines $Q$.*

*Proof.* First observe two elementary facts about any graph database $D$:

- **Fact A ($T_\alpha^+$ invariant, cf. Example 3, p. 17):** If $(x, y) \in T_\alpha^+(\mathbf{V}(D))$, then in $D$ there is either a path from $x$ to $y$ in $(\alpha^6)^+$, or both a path in $\alpha(\alpha^6)^*$ and a path in $\alpha^5(\alpha^6)^*$. Indeed, each single constraint $V_{\alpha 1}(z_t, z_{t+1}) \wedge V_{\alpha 2}(z_t, z_{t+1})$ gives two paths in $D$ with lengths forming one of $\{1,2\} \times \{2,3\}$: either $\{2\}$ (when $2$ is picked from both), or $\{1, 3\}$ (when $1$ and $3$ are picked; note $\{1,2\}$ and $\{2,3\}$ both contain $2$). Chaining three steps yields either a path of length $6$ or both a path of length $5$ and a path of length $7$ (all positive lengths, verified over all $4^3 = 64$ choices). Inducting on the length of the $T_\alpha$-chain: summing two sets each containing either $\{0\}$ or $\{1, 5\}$ modulo $6$ (with positive lengths) always produces a set containing either $\{0\}$ (since $0+0=0$ and $1+5 \equiv 5+1 \equiv 0$) or $\{1, 5\}$ (since $0 + \{1,5\} = \{1,5\}$). Conversely, if $D$ contains a path from $x$ to $y$ in $(\alpha^6)^+$, then $(x, y) \in T_\alpha^+(\mathbf{V}(D))$ since every segment of length $2$ satisfies $V_{\alpha 1} \wedge V_{\alpha 2}$.

- **Fact B ($V_{\alpha,\mathrm{nz}}$ invariant, $\alpha \in \{a, c\}$):** $(x, y) \in V_{\alpha,\mathrm{nz}}(\mathbf{V}(D))$ implies that $D$ contains a path from $x$ to $y$ in $\alpha_{\not\equiv 0}$. Check every disjunct of $S_\alpha$:
  - $V_{\alpha 1}$ gives length in $\{1, 2\} \subseteq \{1,\dots,5\}$;
  - $V_{\alpha 2}$ gives length in $\{2, 3\} \subseteq \{1,\dots,5\}$;
  - $V_{\alpha 1} \circ V_{\alpha 1}$ gives length in $\{2, 3, 4\} \subseteq \{1,\dots,5\}$;
  - $V_{\alpha 1} \circ V_{\alpha 2}$ gives length in $\{3, 4, 5\} \subseteq \{1,\dots,5\}$.
  Every residue $d \in \{1, 2, 3, 4, 5\}$ satisfies $d \not\equiv 0 \pmod 6$, AND for every $d \in \{1, 2, 3, 4, 5\}$, the set $(d + \{1, 5\}) \bmod 6$ contains at least one element of $\{1, 2, 3, 4, 5\}$ (since $|\{d+1, d+5\} \bmod 6| = 2 > 1 = |\{0\}|$!). Thus composing any disjunct of $S_\alpha$ with $T_\alpha^+$ (which by Fact A yields either a path in $(\alpha^6)^+$ or both a path $\equiv 1$ and a path $\equiv 5 \pmod 6$) always produces a positive-length $\alpha$-path whose length is $\not\equiv 0 \pmod 6$. Conversely, if $D$ contains a path from $x$ to $y$ of length $6k + r$ with $k \ge 0$ and $r \in \{1, 2, 3, 4, 5\}$, picking $V_{\alpha 1}$ ($r \in \{1, 2\}$), $V_{\alpha 2}$ ($r = 3$), $V_{\alpha 1} \circ V_{\alpha 1}$ ($r = 4$, as $2+2$), or $V_{\alpha 1} \circ V_{\alpha 2}$ ($r = 5$, as $2+3$) for the prefix of length $r$ and $T_\alpha^+$ for the remaining length $6k$ (when $k \ge 1$) places $(x, y)$ in $V_{\alpha,\mathrm{nz}}(\mathbf{V}(D))$.

**Soundness ($R(\mathbf{V}(D)) \subseteq Q(D)$):**
- Rule 1: $L(V_3) \subseteq L(Q)$, immediate.
- Rule 2: $V_1(u, w)$ gives a path in $D$ labeled in $(a^6)^+(b^6)^+ \cup \{x_0\}$; by Fact B, $V_{c,\mathrm{nz}}(w, v)$ gives a path in $c_{\not\equiv 0}$. Concatenating yields a path in $(a^6)^+(b^6)^+ c^+ \cup x_0 c_{\not\equiv 0} \subseteq L(Q)$.
- Rule 3: Symmetrically, $V_{a,\mathrm{nz}}(u, z)$ and $V_2(z, v)$ yield a path in $a^+(b^6)^+(c^6)^+ \cup a_{\not\equiv 0} y_0 \subseteq L(Q)$.
- Rule 4: By Fact A, on $(u, z)$, $(z, w)$, and $(w, v)$ the database $D$ has $a$-, $b$-, and $c$-path residue sets $P_a, P_b, P_c \subseteq \mathbb{Z}_6$ (all with positive path lengths), each either containing $0$ or containing $\{1, 5\}$.
  - If $\{1, 5\} \subseteq P_c$: $V_1(u, w)$ provides a path in $(a^6)^+(b^6)^+$ or labeled $x_0$; concatenating with the path in $c(c^6)^*$ from $P_c$ yields a path in $(a^6)^+(b^6)^+ c^+ \cup x_0 c_{\not\equiv 0} \subseteq L(Q)$.
  - If $\{1, 5\} \subseteq P_a$: symmetrically, concatenating the path in $a(a^6)^*$ from $P_a$ with the path from $V_2(z, v)$ yields a path in $a^+(b^6)^+(c^6)^+ \cup a_{\not\equiv 0} y_0 \subseteq L(Q)$.
  - Otherwise $0 \in P_a$ and $0 \in P_c$ (giving positive-length paths in $(a^6)^+$ and $(c^6)^+$). Since $P_b$ contains either $0$ or $1$ (giving a path in $(b^6)^+$ or in $b(b^6)^*$), concatenating yields a path in $(a^6)^+(b^6)^+ c^+ \cup (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+ \subseteq L(Q)$.

**Completeness ($Q(D) \subseteq R(\mathbf{V}(D))$):** Let $\pi$ be a path from $u$ to $v$ in $D$ with $\lambda(\pi) \in L(Q)$.
- If $\lambda(\pi) \in (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$: Rule 1 fires.
- If $\lambda(\pi) \in x_0 c_{\not\equiv 0}$, or $\lambda(\pi) \in (a^6)^+(b^6)^+ c_{\not\equiv 0}$: split $\pi$ after $x_0$ or after $(a^6)^+(b^6)^+$; Rule 2 fires by Fact B.
- If $\lambda(\pi) \in a_{\not\equiv 0} y_0$, or $\lambda(\pi) \in a_{\not\equiv 0}(b^6)^+(c^6)^+$: split $\pi$ before $y_0$ or before $(b^6)^+(c^6)^+$; Rule 3 fires by Fact B.
- Otherwise $\lambda(\pi) \in (a^6)^+(b^6)^+(c^6)^+$: split $\pi$ at $z, w$ into $a^{6i}, b^{6j}, c^{6k}$ ($i, j, k \ge 1$); Fact A gives $T_a^+(u, z), T_b^+(z, w), T_c^+(w, v)$, while $a^{6i} b^{6j} \in L(V_1)$ and $b^{6j} c^{6k} \in L(V_2)$ give $V_1(u, w)$ and $V_2(z, v)$, so Rule 4 fires. $\square$

---

## 3. Lemma 2: Path-Decomposition Obstruction for Linear Binary Datalog

**Definition.** A *linear binary Datalog program* $P$ over $\tau$ is a finite set of Datalog rules (optionally permitting equality atoms `x = y` in rule bodies), where all internal (IDB) predicates have arity at most $2$, each rule body contains at most one IDB atom, and the designated goal predicate $\mathrm{Goal}(x, y)$ is binary. Let $C(P)$ be the maximum number of distinct variables appearing in any single rule of $P$.

**Lemma 2 (Unfolding & $K_4$-Subdivision Obstruction).** *Let $P$ be a linear binary Datalog program over $\tau$ with $C := \max(C(P), 2)$. If $(u, v) \in P(E)$ for a $\tau$-structure $E$, then there exist a finite $\tau$-structure $H$, distinguished nodes $u_H, v_H \in V(H)$, a homomorphism $h : H \to E$ with $h(u_H) = u$ and $h(v_H) = v$, and a sequence of subsets (bags) $G_1, \dots, G_s, G_{s+1} \subseteq V(H)$ such that:*
1. $(u_H, v_H) \in P(H)$;
2. *Every edge of $H$ has both endpoints in some $G_t$ ($1 \le t \le s$), and $\{u_H, v_H\} \subseteq G_s \cap G_{s+1}$;*
3. *For every $x \in V(H)$, the set $I(x) := \{t \in \{1,\dots,s+1\} \mid x \in G_t\}$ is a contiguous interval $[\ell_x, r_x]$;*
4. *$|G_t| \le C$ for all $1 \le t \le s + 1$, and every separator $X_t := \bigl(\bigcup_{j \le t} G_j\bigr) \cap \bigl(\bigcup_{j > t} G_j\bigr) = G_t \cap G_{t+1}$ ($1 \le t \le s$) satisfies $|X_t| \le 2$.*

*Moreover, no such $(H, G_1, \dots, G_{s+1})$ can contain four distinct vertices $u_H, z, w, v_H$, three pairwise internally vertex-disjoint simple paths $P_a$ (from $u_H$ to $z$), $P_b$ (from $z$ to $w$), and $P_c$ (from $w$ to $v_H$) each having at least $C + 1$ vertices (with $P_a \cap P_b = \{z\}$, $P_b \cap P_c = \{w\}$, $P_a \cap P_c = \emptyset$, and $v_H \notin P_a \cup P_b$, $u_H \notin P_b \cup P_c$), and edges $(u_H, w), (z, v_H) \in E(H)$.*

*Proof.* **Part 1 (Unfolding):** Since $(u, v) \in P(E)$ and $P$ is linear, there is a linear chain of rule applications $I_1(\bar{a}_1), I_2(\bar{a}_2), \dots, I_s(\bar{a}_s) = \mathrm{Goal}(u, v)$ in $E$ witnessing $(u, v) \in P(E)$, where step $t$ applies a rule $r_t : I_t(\bar{x}_t) :\!-\; I_{t-1}(\bar{y}_t) \wedge \phi_t$ (with no IDB atom when $t = 1$, and $\mathrm{Goal}$ binary) via an assignment $\alpha_t$ satisfying $\alpha_t(\bar{x}_t) = \bar{a}_t$ and (for $t \ge 2$) $\alpha_t(\bar{y}_t) = \bar{a}_{t-1}$. Form the disjoint union $W := \bigsqcup_{t=1}^s \mathrm{vars}_t$ of fresh copies of the variables of each rule $r_t$, and let $\sim$ be the smallest equivalence relation on $W$ generated by: (i) all intra-step equality atoms $v = v'$ in $\phi_t$ ($1 \le t \le s$), and (ii) all cross-step head-to-body identifications $x_{t-1, i} \sim y_{t, i}$ for every position $i$ of $I_{t-1}$ ($2 \le t \le s$, where $\mathrm{arity}(I_{t-1}) \le 2$).

Define the finite $\tau$-structure $H$ with universe $V(H) := W / {\sim}$, adding an EDB edge $V(\,[v_1]_\sim, [v_2]_\sim\,)$ for every EDB atom $V(v_1, v_2)$ occurring in any $\phi_t$ ($1 \le t \le s$). Set $(u_H, v_H) := ([x_{s,1}]_\sim, [x_{s,2}]_\sim)$, $G_t := \{[v]_\sim \mid v \in \mathrm{vars}_t\}$ for $1 \le t \le s$, and $G_{s+1} := \{u_H, v_H\}$. Because the combined assignment $\alpha = \bigsqcup_{t=1}^s \alpha_t : W \to V(E)$ respects all generating pairs (i)–(ii), it descends to a well-defined homomorphism $h : H \to E$ with $h(u_H) = u$ and $h(v_H) = v$. Every EDB edge of $H$ lies inside some $G_t$ ($1 \le t \le s$), $\{u_H, v_H\} \subseteq G_s \cap G_{s+1}$, $|G_t| \le |\mathrm{vars}_t| \le C(P) \le C$ for $1 \le t \le s$, and $|G_{s+1}| \le 2 \le C$. For any class $c \in V(H)$ occurring in $G_{t_1}$ and $G_{t_2}$ with $1 \le t_1 < t_2 \le s$, any chain of generating pairs (i)–(ii) connecting a representative in $\mathrm{vars}_{t_1}$ to one in $\mathrm{vars}_{t_2}$ can change step index by at most $1$ per edge, so it must cross between $\mathrm{vars}_t$ and $\mathrm{vars}_{t+1}$ at some pair $(x_{t,i}, y_{t+1,i})$ for every $t_1 \le t < t_2$. Hence $c \in G_t \cap G_{t+1} \subseteq \{[x_{t,i}]_\sim \mid 1 \le i \le \mathrm{arity}(I_t)\}$ for every $t_1 \le t < t_2$ (and likewise if $t_2 = s + 1$, since $G_{s+1} \subseteq G_s$). Thus every $I(c)$ is a contiguous interval and every separator $X_t = G_t \cap G_{t+1}$ ($1 \le t \le s$) satisfies $|X_t| \le 2$. Finally, induction on $t = 1, \dots, s$ using the assignment $v \mapsto [v]_\sim$ for rule $r_t$ shows $I_t([\bar{x}_t]_\sim) \in P(H)$ (every equality atom holds by (i), every EDB atom holds in $H$, and $I_{t-1}([\bar{y}_t]_\sim) = I_{t-1}([\bar{x}_{t-1}]_\sim)$ holds by (ii)), giving $(u_H, v_H) \in P(H)$.

**Part 2 (No $K_4$-subdivision):** Suppose for contradiction that $H$ contains such $u, z, w, v$ (dropping subscript $H$) and paths $P_a, P_b, P_c$ (each $\ge C + 1$ vertices) plus edges $(u, w), (z, v)$. Since $I(u) \cap I(w) \neq \emptyset$ (edge $uw$), $I(z) \cap I(v) \neq \emptyset$ (edge $zv$), and $I(u) \cap I(v) \neq \emptyset$ (bag $G_{s+1}$), write $I(x) = [\ell_x, r_x]$ for $x \in \{u, z, w, v\}$, and set $a := \min_x r_x$, $b := \max_x \ell_x$.

- **Case 0 ($a \ge b$):** Pick $t_0 \in [b, a]$; then $\{u, z, w, v\} \subseteq G_{t_0}$. Since $|G_{t_0}| \le C < C + 1 \le |V(P_i)|$ for each $i \in \{a, b, c\}$, each path $P_i$ contains a vertex $y_i \in V(P_i) \setminus G_{t_0}$ (necessarily internal, since its endpoints lie in $G_{t_0}$). By Pigeonhole, two of these three paths — say $P_i$ and $P_j$ — have $y_i$ and $y_j$ on the same side of $t_0$. Without loss of generality, both $y_i$ and $y_j$ lie in $\bigl(\bigcup_{t < t_0} G_t\bigr) \setminus G_{t_0}$ (otherwise reverse the bag order). In particular $t_0 \ge 2$. Walking from $y_i$ along $P_i$ in both directions to its two endpoints in $G_{t_0}$, by contiguity of intervals $P_i$ intersects $X_{t_0 - 1}$ in at least two distinct vertices $p_1, p_2$ (lying on opposite sides of $y_i$ on $P_i$, as $y_i \notin X_{t_0 - 1}$). Similarly $P_j$ intersects $X_{t_0 - 1}$ in at least two distinct vertices $q_1, q_2$ (distinct from $y_j$). Since $P_i$ and $P_j$ share at most one vertex, $|\{p_1, p_2, q_1, q_2\}| \ge 2 + 2 - 1 = 3$, contradicting $|X_{t_0 - 1}| \le 2$.

- **Case 1 ($a < b$):** Choose $x_1, x_2 \in \{u, z, w, v\}$ with $r_{x_1} = a$ and $\ell_{x_2} = b$. Then $I(x_1) \cap I(x_2) = \emptyset$, so $\{x_1, x_2\} \notin \{\{u, w\}, \{z, v\}, \{u, v\}\}$. Thus $\{x_1, x_2\} \in \{\{u, z\}, \{z, w\}, \{w, v\}\}$. Reversing the bag order swaps $x_1 \leftrightarrow x_2$, and relabeling $(u, z) \leftrightarrow (v, w)$ preserves $\{\{u, w\}, \{z, v\}, \{u, v\}\}$ while swapping $P_a \leftrightarrow P_c$ and preserving $P_b$. Hence only two subcases remain:
  - **Subcase 1a ($x_1 = u, x_2 = z$, so $r_u = a < b = \ell_z$):** Because $I(v)$ intersects both $I(u)$ and $I(z)$, we have $\ell_v \le a < b \le r_v$, so $v \in X_a$. Because $I(w)$ intersects $I(u)$, we have $\ell_w \le a$. Thus $P_a$ connects $u$ ($r_u = a$) to $z$ ($\ell_z = b > a$) and must contain some $p_a \in X_a$; likewise $P_b$ connects $w$ ($\ell_w \le a$) to $z$ ($\ell_z = b > a$) and must contain some $p_b \in X_a$. Since $v \notin P_a \cup P_b$ and $P_a \cap P_b = \{z\}$ with $z \notin X_a$ (as $\ell_z = b > a$), the three vertices $v, p_a, p_b \in X_a$ are pairwise distinct, contradicting $|X_a| \le 2$.
  - **Subcase 1b ($x_1 = z, x_2 = w$, so $r_z = a < b = \ell_w$):** Because $I(v)$ meets $I(z)$, $\ell_v \le a$; because $I(u)$ meets $I(w)$, $r_u \ge b$; because $I(u)$ meets $I(v)$, $\ell_u \le r_v$.
    - If $r_v < a$: then $\ell_u \le r_v < b \le r_u$ gives $u \in X_{r_v}$, $\ell_z \le r_v < a = r_z$ gives $z \in X_{r_v}$, and $P_c$ connects $v$ ($r_v$) to $w$ ($\ell_w = b > r_v$) so it hits $X_{r_v}$ at some $p_c \in P_c$. As $P_c \cap \{u, z\} = \emptyset$, $|\{u, z, p_c\}| = 3 \le |X_{r_v}|$, contradiction.
    - If $a \le r_v < b$: set $c := r_v$. Then $\ell_u \le r_v = c < b \le r_u$ gives $u \in X_c$; $P_b$ connects $z$ ($r_z = a \le c$) to $w$ ($\ell_w = b > c$) so it hits $X_c$ at $p_b$; and $P_c$ connects $v$ ($r_v = c$) to $w$ ($\ell_w = b > c$) so it hits $X_c$ at $p_c$. As $u \notin P_b \cup P_c$ and $P_b \cap P_c = \{w\}$ with $w \notin X_c$ ($\ell_w = b > c$), $|\{u, p_b, p_c\}| = 3 \le |X_c|$, contradiction.
    - If $r_v \ge b$: then $\ell_v \le a < b \le r_v$ gives $v \in X_{b - 1}$. Also $P_a$ connects $z$ ($\le a \le b - 1$) to $u$ ($r_u \ge b$) so it hits $X_{b - 1}$ at $p_a$, and $P_b$ connects $z$ ($\le a \le b - 1$) to $w$ ($\ell_w = b$) so it hits $X_{b - 1}$ at $p_b$. If $p_a \neq p_b$, then $|\{v, p_a, p_b\}| = 3 \le |X_{b - 1}|$, contradiction. Otherwise $p_a = p_b \in P_a \cap P_b = \{z\}$, so $z \in X_{b - 1} \subseteq G_b$. Hence $\{z, w, v\} \subseteq G_b$. If $u \in G_b$ as well, Case 0 applies with $t_0 = b$. Otherwise $u \notin G_b$, and since $r_u \ge b$ we have $\ell_u > b$. Because $I(u)$ meets $I(w)$ ($\ell_w = b$), $r_w \ge \ell_u > b$, so $w \in X_b$. Because $I(u)$ meets $I(v)$ ($\ell_v \le a < b$), $r_v \ge \ell_u > b$, so $v \in X_b$. Finally, $P_a$ connects $z \in G_b$ to $u$ ($\ell_u > b$), so $P_a$ hits $X_b$ at some $p'_a \in P_a$. As $P_a \cap \{v, w\} = \emptyset$, $|\{v, w, p'_a\}| = 3 \le |X_b|$, contradiction. $\square$

---

## 4. Theorem 3: No Linear Binary Datalog Rewriting Exists

**Theorem 3.** *No linear binary Datalog program $P$ over $\tau$ (even permitting equality `=`) rewrites $Q$ using $\mathbf{V}$.*

*Proof.* Suppose for contradiction that a linear binary Datalog program $P$ over $\tau$ rewrites $Q$ using $\mathbf{V}$, i.e., $P(\mathbf{V}(D)) = Q(D)$ for every graph database $D$ over $\sigma$. Set $m := \max(C(P), 2)$, and let $\pi_m$ be the simple path database with vertex set $\{0, 1, \dots, 18m\}$ and directed edge labels:
- $a$ on $(i, i + 1)$ for $0 \le i < 6m$;
- $b$ on $(i, i + 1)$ for $6m \le i < 12m$;
- $c$ on $(i, i + 1)$ for $12m \le i < 18m$.

Set $u := 0$ and $v := 18m$. Since $\lambda(\pi_m) = a^{6m} b^{6m} c^{6m} \in L(Q)$, we have $(u, v) \in Q(\pi_m) = P(\mathbf{V}(\pi_m))$. By Lemma 2, there exist a finite $\tau$-structure $H$, nodes $u_H, v_H \in V(H)$, a homomorphism $h : H \to \mathbf{V}(\pi_m)$ with $h(u_H) = 0$ and $h(v_H) = 18m$, and a path decomposition $G_1, \dots, G_{s+1}$ of bag size $\le m$ and adhesion $\le 2$ such that $(u_H, v_H) \in P(H)$ and $H$ contains no $K_4$-subdivision as in Lemma 2 (with paths of $\ge m + 1$ vertices).

Examine the edges of $\mathbf{V}(\pi_m)$:
- For $V_{a1}, V_{a2}$: an edge $(p, q)$ satisfies $0 \le p < q \le 6m$ with $q - p \in \{1, 2\}$ (for $V_{a1}$) or $q - p \in \{2, 3\}$ (for $V_{a2}$).
- For $V_{b1}, V_{b2}$: $6m \le p < q \le 12m$ with $q - p \in \{1, 2\}$ or $\{2, 3\}$.
- For $V_{c1}, V_{c2}$: $12m \le p < q \le 18m$ with $q - p \in \{1, 2\}$ or $\{2, 3\}$.
- For $V_1 = (a^6)^+(b^6)^+ \mid x_0$: $0 \le p \le 6m - 6$, $6m + 6 \le q \le 12m$, and $p \equiv q \equiv 0 \pmod 6$.
- For $V_2 = (b^6)^+(c^6)^+ \mid y_0$: $6m \le p \le 12m - 6$, $12m + 6 \le q \le 18m$, and $p \equiv q \equiv 0 \pmod 6$.
- For $V_3 = (a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$: **empty**, because any path from the $a$-block to the $c$-block traverses all $6m$ $b$-edges, and $6m \equiv 0 \pmod 6 \notin \{1, 5\}$.

Accordingly, $H$ has no $V_3$-edges. Partition the $V_{\alpha 1}, V_{\alpha 2}$-edges of $H$ into three subgraphs $A_H$ ($\alpha = a$), $B_H$ ($\alpha = b$), and $C_H$ ($\alpha = c$). Note that along every edge $(p, q)$ of $A_H, B_H, C_H$, the value $h$ increases strictly by $1, 2,$ or $3$, so any directed path in $A_H$ from $h = 0$ to $h = 6m$ (or in $B_H$ from $6m$ to $12m$, or in $C_H$ from $12m$ to $18m$) is simple and has at least $6m / 3 + 1 = 2m + 1 > m + 1$ vertices! Define:
- $Z := \{z \in V(H) \mid h(z) = 6m\}$ and $Z_2 := \{z \in Z \mid (z, v_H) \in V_2(H)\}$;
- $W := \{w \in V(H) \mid h(w) = 12m\}$ and $W_1 := \{w \in W \mid (u_H, w) \in V_1(H)\}$;
- $U_A := \{p \in V(H) \mid \text{there is a (possibly empty) directed path in } A_H \text{ from } p \text{ to some } z \in Z_2\}$;
- $U_C := \{q \in V(H) \mid \text{there is a (possibly empty) directed path in } C_H \text{ from some } w \in W_1 \text{ to } q\}$.

Since $h$ strictly increases along edges of $A_H$ (capped at $6m$) and $C_H$ (floored at $12m$), we have $Z \cap U_A = Z_2$ and $W \cap U_C = W_1$, while $U_A$ is backward-closed in $A_H$ and $U_C$ is forward-closed in $C_H$.

We construct a finite graph database $D_H$ over $\sigma$ with $H \subseteq \mathbf{V}(D_H)$ (by replacing each edge $e = (p, q)$ of $H$ labeled $V \in \tau$ with a fresh internally vertex-disjoint directed path from $p$ to $q$ whose label $\mathrm{lab}(e)$ lies in $L(V)$), and show that $(u_H, v_H) \notin Q(D_H)$. For every $V_1$-edge $e$ we set $\mathrm{lab}(e) := x_0$; for every $V_2$-edge $e$ we set $\mathrm{lab}(e) := y_0$. For every edge $e = (p, q)$ of $A_H \cup B_H \cup C_H$ labeled $V_{\alpha i}$, let $\mathrm{true}(e) := h(q) - h(p) \in L(V_{\alpha i})$, and define $\mathrm{flip}(e)$ to be the unique *other* element of $\{1, 2\}$ (if $i = 1$) or $\{2, 3\}$ (if $i = 2$), noting that $\mathrm{flip}(e) - \mathrm{true}(e) \in \{+1, -1\}$. Assign edge lengths $\ell(e) \in \{\mathrm{true}(e), \mathrm{flip}(e)\}$ (setting $\mathrm{lab}(e) := \alpha^{\ell(e)}$) as follows:
- **On $B_H$:** set $\ell(e) := \mathrm{flip}(e)$ if $h(p) = 6m$, and $\ell(e) := \mathrm{true}(e)$ if $h(p) > 6m$. Since every $B_H$-path from $z \in Z$ ($h = 6m$) to $w \in W$ ($h = 12m$) leaves $h = 6m$ on its unique first edge, its total length is $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$.
- **On $A_H$:**
  - If $u_H \notin U_A$: set $\ell(e) := \mathrm{flip}(e)$ if $h(p) = 0$, and $\mathrm{true}(e)$ otherwise. Then every $A_H$-path from $u_H$ to any $z \in Z$ has length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$, and no $A_H$-path connects $u_H$ to $Z_2$.
  - If $u_H \in U_A$: set $\ell(e) := \mathrm{flip}(e)$ if $p \in U_A$ and $q \notin U_A$, and $\mathrm{true}(e)$ otherwise. By backward-closure of $U_A$, every $A_H$-path from $u_H$ to any $z \in Z_2 \subseteq U_A$ lies wholly inside $U_A$ (exact length $6m \equiv 0 \pmod 6$), whereas every $A_H$-path from $u_H \in U_A$ to any $z \in Z \setminus Z_2$ (outside $U_A$) exits $U_A$ exactly once and never re-enters (length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$).
- **On $C_H$:**
  - If $v_H \notin U_C$: set $\ell(e) := \mathrm{flip}(e)$ if $h(q) = 18m$, and $\mathrm{true}(e)$ otherwise. Then every $C_H$-path from any $w \in W$ to $v_H$ has length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$, and no $C_H$-path connects $W_1$ to $v_H$.
  - If $v_H \in U_C$: set $\ell(e) := \mathrm{flip}(e)$ if $p \notin U_C$ and $q \in U_C$, and $\mathrm{true}(e)$ otherwise. By forward-closure of $U_C$, every $C_H$-path from any $w \in W_1 \subseteq U_C$ to $v_H$ lies wholly inside $U_C$ (exact length $6m \equiv 0 \pmod 6$), whereas every $C_H$-path from any $w \in W \setminus W_1$ (outside $U_C$) to $v_H \in U_C$ enters $U_C$ exactly once (length $6m \pm 1 \equiv 1 \text{ or } 5 \pmod 6$).

We now verify $(u_H, v_H) \notin Q(D_H)$. Because all internal path vertices in $D_H$ are fresh of degree $2$, $a$-edges appear only in expansions of $A_H$ ($h \in [0, 6m]$), $b$-edges only in $B_H$ ($h \in [6m, 12m]$), $c$-edges only in $C_H$ ($h \in [12m, 18m]$), $x_0$-edges only on $V_1$-edges (endpoints in $[0, 6m-6] \times [6m+6, 12m]$), and $y_0$-edges only on $V_2$-edges (endpoints in $[6m, 12m-6] \times [12m+6, 18m]$), any path $\rho$ in $D_H$ from $u_H$ to $v_H$ with $\lambda(\rho) \in L(Q)$ must have one of three forms:
1. **$\lambda(\rho) \in x_0 c_{\not\equiv 0}$:** $\rho$ traverses a $V_1$-edge $(u_H, w)$ followed by a $C_H$-path from $w$ to $v_H$. Then $h(w) \in [6m+6, 12m] \cap [12m, 18m] = \{12m\}$, so $w \in W_1$ and $v_H \in U_C$. By construction, the $C_H$-path has length $6m \equiv 0 \pmod 6$, contradicting $\lambda(\rho) \in x_0 c_{\not\equiv 0}$.
2. **$\lambda(\rho) \in a_{\not\equiv 0} y_0$:** $\rho$ traverses an $A_H$-path from $u_H$ to $z$ followed by a $V_2$-edge $(z, v_H)$. Then $h(z) \in [0, 6m] \cap [6m, 12m-6] = \{6m\}$, so $z \in Z_2$ and $u_H \in U_A$. By construction, the $A_H$-path has length $6m \equiv 0 \pmod 6$, contradicting $\lambda(\rho) \in a_{\not\equiv 0} y_0$.
3. **$\lambda(\rho) \in a^+ b^+ c^+$:** $\rho$ decomposes as an $A_H$-path $P_a$ from $u_H$ to some $z \in Z$, followed by a $B_H$-path $P_b$ from $z$ to some $w \in W$, followed by a $C_H$-path $P_c$ from $w$ to $v_H$. Let $(r_a, r_b, r_c) \in \mathbb{Z}_6^3$ be their path lengths modulo $6$. By construction $r_b \in \{1, 5\}$. Looking at the $a^+ b^+ c^+$ disjuncts of $Q$ — namely $(a^6)^+(b^6)^+ c^+$ ($r_a = r_b = 0$), $a^+(b^6)^+(c^6)^+$ ($r_b = r_c = 0$), and $(a^6)^+(b \mid b^5)(b^6)^*(c^6)^+$ ($r_a = r_c = 0$ and $r_b \in \{1, 5\}$) — hitting $Q$ with $r_b \in \{1, 5\}$ requires **both** $r_a = 0$ and $r_c = 0$. By our assignment, $r_a = 0$ forces $u_H \in U_A$ and $z \in Z_2$ (hence $(z, v_H) \in V_2(H)$), and $r_c = 0$ forces $v_H \in U_C$ and $w \in W_1$ (hence $(u_H, w) \in V_1(H)$). Moreover, $P_a, P_b, P_c$ are simple paths each of at least $2m + 1 > m + 1$ vertices with $P_a \cap P_b = \{z\}$, $P_b \cap P_c = \{w\}$, $P_a \cap P_c = \emptyset$, $v_H \notin P_a \cup P_b$, and $u_H \notin P_b \cup P_c$ (by the disjoint ranges $[0, 6m], [6m, 12m], [12m, 18m]$ of $h$). Thus $H$ contains the exact forbidden $K_4$-subdivision of Lemma 2 — **contradiction!**

Therefore $(u_H, v_H) \notin Q(D_H)$. On the other hand, since $H \subseteq \mathbf{V}(D_H)$ and $(u_H, v_H) \in P(H)$, monotonicity of Datalog implies $(u_H, v_H) \in P(\mathbf{V}(D_H)) = Q(D_H)$ — **contradiction!** Hence no linear binary Datalog rewriting of $Q$ using $\mathbf{V}$ exists. $\square$

---

## 5. Computational Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/francis-lmcs2015-rpq-linear-datalog/verify.py
```

Verbatim stdout:

```text
EXAMPLE_2_OK words=21
EXAMPLE_3_T_OK total=64 has_6=60 has_5_and_7_only=4
EXAMPLE_3_CLOSURE_OK m_checked=1..20
CLAIM_4_OK ex3_max_classes=5 v1224_max_classes=6
VIEW_12_24_T6_OK states=2 m_checked=1..20
CE_THM1_OK rule4_choices=32 z6_triples=216
CE_THM3_STRATEGY_OK pi2_edges=140 tests=5
LEMMA2_INTERVALS_OK checked=72737
AST_SELF_AUDIT=PASS nodes=5696
ALL_CHECKS_PASSED
```

The pure-integer script (`imports: ast, sys`; zero floats, division, exponentiation, modulo, bitwise, or shift operations) preserves all five original checks and additionally verifies:
- `CE_THM1_OK`: Fact B's $4$ disjuncts of $S_c$ composed with $\{0\}$ and $\{1, 5\}$ mod $6$ and completeness on $k = 1,\dots,18$; all $2^3 \cdot 2 \cdot 2 = 32$ Player-2 choices in Rule 4; and equivalence $R(\mathbf{V}(\pi)) = Q(\pi)$ across all $6^3 = 216$ residue triples $(r_1, r_2, r_3) \in \mathbb{Z}_6^3$ (lengths $\ge 6$);
- `CE_THM3_STRATEGY_OK`: explicit construction of $\mathbf{V}(\pi_2)$ ($37$ nodes, $140$ view edges, $V_3(\pi_2) = \emptyset$), positive control hitting $Q_{abc}$ on full $\mathbf{V}(\pi_2)$, and the exact $U_A / U_C / B_H$ $\pm 1$-shift edge-length strategy yielding zero $Q$-paths when dropping $V_1(0, 24)$, dropping $V_2(12, 36)$, dropping $B_H$-edges leaving $12$, and on a $39$-node non-injective homomorphic split graph separating $z_0 \in Z_2$ from $z_1 \notin Z_2$ and $w_0 \in W_1$ from $w_1 \notin W_1$;
- `LEMMA2_INTERVALS_OK`: exhaustive check of all $72{,}737$ four-tuples of nonempty intervals in $\{1, \dots, 6\}$ meeting on $\{uw, zv, uv\}$, confirming every configuration yields either a common bag (Case 0) or a separator of size $\ge 3$.

---

## Scope and Non-Claims

- **Disproved:** We give an explicit $5$-letter alphabet $\sigma$, $9$-view $\varepsilon$-free RPQ view $\mathbf{V}$, and $\varepsilon$-free RPQ query $Q$ such that $\mathbf{V}$ monotonically determines $Q$ (witnessed by a positive non-linear binary Datalog rewriting $R$), yet no linear Datalog program over $\mathbf{V}$ using internal predicates of arity at most $2$ (even with equality `=`) rewrites $Q$ using $\mathbf{V}$.
- **Not claimed:** We do **not** determine the minimal alphabet/view size for such a separation, nor whether *non-linear* binary Datalog (arity at most $2$, allowing multiple IDB atoms per rule body) or linear Datalog of arity $3$ suffices for all monotone RPQ rewritings, nor the two separate questions in §7 (p. 27) on decidability of monotone determinacy for CRPQs and unrestricted determinacy for RPQs.
- **Peer-review / formalization status:** This counterexample and proof are **not externally peer-reviewed** and are **not formalized in Lean 4**.
