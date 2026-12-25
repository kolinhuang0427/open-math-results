# Proof of Manyem (2008) Conjecture 2.6 (`φ_2` and `MAXFLOWPB` Are in `Π_1` but Not in `Σ_1`)

**Source:** Prabhu Manyem, *"Syntactic Characterizations of Polynomial Time Optimization Classes"*, *Chicago Journal of Theoretical Computer Science* **2008**, Art. 3, pp. 1–24 (`doi:10.4086/cjtcs.2008.003`; preprint `arXiv:cs/0606050`), Section 2.1.2, p. 14 (`cj08-03-1.pdf`, post-July-2011 final VoR; numbered Conjecture 7 in the pre-July-2011 PDF `cj08-03.pdf`).

> **Conjecture 2.6.** *The property, that an edge belongs at most one edge-disjoint $s-t$ path in a solution, (and hence the $\mathrm{MAXFLOWPB}$ problem) can be expressed with a $\Pi_1$ formula, but not with a $\Sigma_1$ formula.*

---

## 1. Setup and Definitions

Let $\sigma_{\mathrm{flow}} = \{G, s, t, <, \mathrm{succ}, \min, \max\}$ be the vocabulary of finite ordered unit-capacity directed $s$–$t$ networks $A = (V, G, s, t, <, \mathrm{succ}, \min, \max)$, where $V = \{0, 1, \dots, N-1\}$ is linearly ordered by $<$, $\mathrm{succ} = \{(i, i+1) : 0 \le i < N-1\}$, $\min = 0$, $\max = N-1$, $s, t \in V$ are distinct, and $G \subseteq V \times V$ is a directed graph of unit-capacity arcs (no self-loops or parallel arcs). Equality $=$ is included in first-order logic.

For the feasibility property $\varphi_2$ in §2.1.2 (Eq. (2.17), p. 13), the vocabulary is $\sigma_P = \sigma_{\mathrm{flow}} \cup \{P\}$ with a ternary relation symbol $P$:
$$\varphi_1 \equiv \forall x_1 \forall x_2 \forall w\,(P(x_1, x_2, w) \to G(s, w)),$$
$$\varphi_2 \equiv \forall i \forall j \forall w_1 \forall w_2\,(P(i, j, w_1) \wedge P(i, j, w_2) \wedge G(i, j) \to w_1 = w_2),$$
$$\varphi_3 \equiv \forall y_1 \forall y_2\,\neg P(y_1, y_1, y_2),$$
$$\varphi_4 \equiv \forall u_1 \forall u_2 \forall u_3 \forall w_3\,(P(u_1, u_2, w_3) \wedge P(u_2, u_3, w_3) \to P(u_1, u_3, w_3)),$$
$$\varphi_5 \equiv \forall z_1 \forall z_2 \forall w_4\,\bigl(P(z_1, z_2, w_4) \wedge \forall z_3\,\neg[P(z_1, z_3, w_4) \wedge P(z_3, z_2, w_4)] \to G(z_1, z_2)\bigr).$$

*(Editorial note: In `cj08-03-1.pdf` p. 13, Eq. (2.19) is $\varphi_4$ (transitivity), while Eq. (2.20) spans all four lines of $\varphi_5$. Line 1 is the intended formula above; lines 2–4 pull $\forall z_3$ out of the antecedent without flipping it to $\exists z_3$, writing $\forall z_1 \forall z_2 \forall z_3 \forall w_4\,[\neg P(z_1,z_2,w_4) \vee P(z_1,z_3,w_4) \vee G(z_1,z_2)] \wedge [\neg P(z_1,z_2,w_4) \vee P(z_3,z_2,w_4) \vee G(z_1,z_2)]$. Whenever every tuple $(z_1, z_2, w_4) \in P$ satisfies $(z_1, z_2) \in G$, both Eq. (2.20) line 1 and Eq. (2.20) lines 2–4 hold trivially; our construction in Theorem 1 satisfies this condition.)*

We recall that a first-order **$\Pi_1$** (resp. **$\Sigma_1$**) formula in prenex normal form has the shape $\forall x_1 \cdots \forall x_k\,\eta$ (resp. $\exists x_1 \cdots \exists x_k\,\eta$) where $\eta$ is quantifier-free and $k \ge 0$. An **$\mathrm{ESO}\text{-}\Sigma_1$** sentence has the form $\exists Q_1 \cdots \exists Q_p\,\exists x_1 \cdots \exists x_k\,\eta(\vec{x})$ where $Q_1, \dots, Q_p$ are fresh relation symbols of arbitrary finite arities ($p \ge 0$). Note that plain $\Sigma_1$ is the special case $p = 0$.

For $\mathrm{MAXFLOWPB}$, a formula in $\mathrm{MAXNP}\Sigma_1$ (generalizing $\mathrm{MAXP}\Sigma_1$ by dropping the Horn restriction and allowing arbitrary quantifier-free $\eta$, arbitrary auxiliary second-order relation symbols $\vec{Q} = (Q_1, \dots, Q_p)$ of any finite arities, arbitrary objective tuple arity $a \ge 1$, and arbitrary existential width $k \ge 0$) expresses $\mathrm{MAXFLOWPB}$ if for every finite ordered unit-capacity directed $s$–$t$ network $A$:
$$\mathrm{maxflow}(A) = \max_{\vec{Q}} \bigl|\{\vec{w} \in V^a : (A, \vec{Q}) \models \exists x_1 \cdots \exists x_k\,\eta(\vec{w}, x_1, \dots, x_k)\}\bigr|. \tag{1}$$
*(Any global $\Sigma_1$ feasibility conjunct $\exists \vec{y}\,\gamma(\vec{y})$ and any local quantifier-free objective conjunct such as $P(w,t,w)$ or $G(s,w)$ can be absorbed into $\exists \vec{x}\,\eta(\vec{w}, \vec{x})$ by renaming $\vec{y}$ to fresh existential variables and conjoining.)*

---

## 2. Locality Lemma for Quantifier-Free Formulas

**Lemma 1 (Substructure Agreement).** *Let $\sigma$ be a relational vocabulary (possibly with constants), let $\mathcal{M}_1, \mathcal{M}_2$ be $\sigma$-structures sharing the same universe $V$ and the same interpretations of all constants and all relation symbols except possibly one relation symbol $R$ of arity $d$. Let $U \subseteq V$ contain the interpretation of every constant of $\sigma$. If $R^{\mathcal{M}_1} \cap U^d = R^{\mathcal{M}_2} \cap U^d$, then for every quantifier-free $\sigma$-formula $\eta(v_1, \dots, v_m)$ (allowing equality) and every tuple $\vec{u} \in U^m$,*
$$\mathcal{M}_1 \models \eta(\vec{u}) \iff \mathcal{M}_2 \models \eta(\vec{u}).$$

*Proof.* Since $\sigma$ has no function symbols, every term evaluates to either a constant (in $U$, identically interpreted in $\mathcal{M}_1, \mathcal{M}_2$) or a variable assigned an element of $U$. Thus every atomic formula evaluates identically in $\mathcal{M}_1$ and $\mathcal{M}_2$: equality and all symbols other than $R$ agree identically on $V$, while $R(t_1, \dots, t_d)$ evaluates a tuple in $U^d$ on which $R^{\mathcal{M}_1}$ and $R^{\mathcal{M}_2}$ coincide. Structural induction over Boolean connectives completes the proof. $\square$

---

## 3. Theorem 1 — Property $\varphi_2$ Is in $\Pi_1$ but Not in $\mathrm{ESO}\text{-}\Sigma_1$ (Hence Not in $\Sigma_1$)

**Theorem 1.** *The property $\varphi_2$ is expressible by a $\Pi_1$ sentence (namely Eq. (2.17) itself), but no $\mathrm{ESO}\text{-}\Sigma_1$ sentence (and in particular no $\Sigma_1$ sentence, Horn or arbitrary) over $\sigma_P$ is equivalent to $\varphi_2$, even restricted to finite ordered simple unit-capacity $s$–$t$ DAGs $G$ in which every vertex lies on a directed $s$–$t$ path, with $P$ nonempty, $\exists w\,P(w,t,w)$, and $\varphi_1 \wedge \varphi_3 \wedge \varphi_4 \wedge \varphi_5$ (both Eq. (2.20) line 1 and Eq. (2.20) lines 2–4) holding.*

*Proof.* **Upper bound ($\Pi_1$).** Eq. (2.17) is $\forall i \forall j \forall w_1 \forall w_2\,[\neg P(i,j,w_1) \vee \neg P(i,j,w_2) \vee \neg G(i,j) \vee (w_1 = w_2)]$, which is a prenex $\Pi_1$ Horn formula of fixed length (4 universal variables, 1 Horn clause with single positive literal $w_1 = w_2$).

**Lower bound (not $\mathrm{ESO}\text{-}\Sigma_1$).** Suppose for contradiction that
$$\psi \equiv \exists Q_1 \cdots \exists Q_p\,\exists x_1 \cdots \exists x_k\,\eta(x_1, \dots, x_k)$$
(with $p \ge 0$, $k \ge 0$, and quantifier-free $\eta$ over $\sigma_P \cup \{Q_1, \dots, Q_p\}$) agrees with $\varphi_2$ on all networks satisfying the stated conditions.

Define $A_0 = (V, G, P_0, s, t, <, \mathrm{succ}, \min, \max)$ with $N = 3(k+1) + 3 = 3k + 6$ vertices:
- $V = \{0, 1, \dots, 3k+5\}$, with standard $<$, $\mathrm{succ}$, $\min = s = 0$, $\max = t = 3k+5$;
- vertex $w_0 = 1$, forming a baseline gadget $H_0 = \{w_0\}$ with arc $(s, w_0)$ and $(w_0, t)$;
- for each $r \in \{1, \dots, k+1\}$, a disjoint 3-vertex gadget $H_r = \{w_r, w_r', v_r\}$ where $w_r = 3r-1$, $w_r' = 3r$, $v_r = 3r+1$, with arcs
  $$(s, w_r),\quad (s, w_r'),\quad (w_r, v_r),\quad (w_r', v_r),\quad (v_r, t);$$
- $P_0 = \{(w_0, t, w_0)\}$.

Check every hypothesis on $A_0$:
1. Every arc $(x, y) \in G$ satisfies $x < y$, so $G$ is a simple directed $s$–$t$ DAG (no self-loops, no parallel arcs, no $(s, t)$ arc).
2. Every vertex lies on a directed $s$–$t$ path ($s \to w_0 \to t$, $s \to w_r \to v_r \to t$, $s \to w_r' \to v_r \to t$).
3. $P_0 \neq \emptyset$ and $P_0(w_0, t, w_0)$ holds.
4. $\varphi_1$ holds since $(s, w_0) \in G$; $\varphi_3$ holds since $w_0 \neq t$; $\varphi_4$ holds vacuously (only one triple in $P_0$); $\varphi_5$ (both Eq. (2.20) line 1 and Eq. (2.20) lines 2–4) holds since $(w_0, t) \in G$; and $\varphi_2$ holds since for each $(i, j)$ at most one $w$ satisfies $P_0(i, j, w)$.

Because $A_0 \models \varphi_2$, we have $A_0 \models \psi$. Hence there exist relations $\vec{Q}$ on $V$ and a tuple $\vec{a} = (a_1, \dots, a_k) \in V^k$ such that $(A_0, \vec{Q}) \models \eta(\vec{a})$. Set $U = \{s, t, \min, \max, a_1, \dots, a_k\} = \{0, 3k+5, a_1, \dots, a_k\}$.

Since $H_1, \dots, H_{k+1}$ are $k+1$ pairwise disjoint subsets of $V \setminus \{0, 3k+5\}$ and $|\{a_1, \dots, a_k\}| \le k$, by the pigeonhole principle there exists $r_0 \in \{1, \dots, k+1\}$ such that $H_{r_0} \cap U = \emptyset$. In particular, $v_{r_0} \notin U$ and $w_{r_0}, w_{r_0}' \notin U$.

Define $A_1$ from $A_0$ by leaving $V, G, s, t, <, \mathrm{succ}, \min, \max$ unchanged and setting
$$P_1 = P_0 \cup \{(w_{r_0}, v_{r_0}, w_{r_0}),\ (w_{r_0}, v_{r_0}, w_{r_0}')\}.$$

Verify:
1. $A_1$ satisfies $\varphi_1$ (since $(s, w_{r_0}), (s, w_{r_0}') \in G$), $\varphi_3$ (since $w_{r_0} \neq v_{r_0}$), $\varphi_4$ (the three triples in $P_1$ have distinct third coordinates $w_0, w_{r_0}, w_{r_0}'$, so no two share a $w_3$), and $\varphi_5$ in both Eq. (2.20) line 1 and Eq. (2.20) lines 2–4 (since every triple $(z_1, z_2, w) \in P_1$ satisfies $(z_1, z_2) \in G$). Also $P_1 \neq \emptyset$ and $P_1(w_0, t, w_0)$ holds.
2. $A_1 \not\models \varphi_2$: setting $(i, j, w_1, w_2) = (w_{r_0}, v_{r_0}, w_{r_0}, w_{r_0}')$, we have $P_1(i,j,w_1)$, $P_1(i,j,w_2)$, and $G(i,j)$ all true, yet $w_{r_0} \neq w_{r_0}'$.
3. Every triple in $P_1 \setminus P_0$ has all three coordinates in $H_{r_0}$, which is disjoint from $U$. Thus $P_0 \cap U^3 = P_1 \cap U^3$.

By Lemma 1 applied to $(A_0, \vec{Q})$ and $(A_1, \vec{Q})$ with $R = P$ and $U$, we get $(A_1, \vec{Q}) \models \eta(\vec{a})$, hence $A_1 \models \psi$, contradicting $A_1 \not\models \varphi_2$. $\square$

*(Remark: If one additionally requires the violating paths for $w_{r_0}$ and $w_{r_0}'$ to extend all the way to $t$ with $P_1'(w_{r_0}, t, w_{r_0})$ and $P_1'(w_{r_0}', t, w_{r_0}')$, replace $P_1$ with $P_1' = P_0 \cup \{(w_{r_0}, v_{r_0}, w_{r_0}), (v_{r_0}, t, w_{r_0}), (w_{r_0}, t, w_{r_0}), (w_{r_0}', v_{r_0}, w_{r_0}'), (v_{r_0}, t, w_{r_0}'), (w_{r_0}', t, w_{r_0}')\}$ (note that $(w_{r_0}, v_{r_0}, w_{r_0}')$ is omitted so that transitivity $\varphi_4$ holds). Every added triple has its first and third coordinates in $H_{r_0}$, which is disjoint from $U$, so $P_0 \cap U^3 = P_1' \cap U^3$ still holds; meanwhile $\varphi_1, \varphi_3, \varphi_4$, and Eq. (2.20) line 1 of $\varphi_5$ all hold while $\varphi_2$ fails on the arc $(v_{r_0}, t)$.)*

---

## 4. Theorem 2 — $\mathrm{MAXFLOWPB}$ Is in $\mathrm{MAXP}\Pi_1$ but Not in $\mathrm{MAXNP}\Sigma_1$ (Hence Not in $\mathrm{MAXP}\Sigma_1$)

**Theorem 2.** *$\mathrm{MAXFLOWPB}$ is in $\mathrm{MAXP}\Pi_1$ (Eq. (2.21), p. 13), but cannot be expressed in the form (1) for any $a \ge 1$, $k \ge 0$, $p \ge 0$, any finite tuple of second-order relation symbols $\vec{Q} = (Q_1, \dots, Q_p)$ of arbitrary finite arities, and any quantifier-free formula $\eta(\vec{w}, x_1, \dots, x_k)$ over $\sigma_{\mathrm{flow}} \cup \{Q_1, \dots, Q_p\}$ (Horn or arbitrary), even restricted to finite ordered simple unit-capacity directed $s$–$t$ DAGs in which every vertex lies on a directed $s$–$t$ path and there is no arc $(s, t)$. In particular, $\mathrm{MAXFLOWPB} \notin \mathrm{MAXP}\Sigma_1$ (and $\mathrm{MAXFLOWPB} \notin \mathrm{MAXP}\Sigma_0$).*

*Proof.* **Upper bound ($\mathrm{MAXP}\Pi_1$).** Note first that Eq. (2.20) lines 2–4 in Manyem (2008) contain the quantifier-pulling typo flagged in §1; to make the $\mathrm{MAXP}\Pi_1$ upper bound completely self-contained and independent of Eq. (2.20), recall that $\mathrm{maxflow}(G) \in \{0, \dots, N-1\}$ (since $G$ has no self-loops or parallel arcs, $\deg^+(s) \le N-1$) is computable by a deterministic polynomial-time Turing machine $M$ (e.g., Edmonds–Karp). By the standard Grädel (1991) tableau construction (Manyem Theorem 1.12 / Theorem 2.2), encode the computation tableau of $M$ on $(V, G, s, t, <, \mathrm{succ}, \min, \max)$ over time and tape tuples $\vec{r}, \vec{p} \in V^c$ ($c \ge 2$ fixed) using finite-alphabet relations $T_\sigma(\vec{r}, \vec{p})$: universal Horn clauses enforce the deterministic initial row from $(G, \neg G, s, t)$, the deterministic local transition from row $\vec{r}$ to row $\vec{r}'$ — expanding the $c$-digit base-$N$ successor relation $\mathrm{Succ}_c(\vec{r}, \vec{r}')$ directly into $c$ carry-position Horn clauses (for each $m \in \{1, \dots, c\}$, replacing $\mathrm{Succ}_c(\vec{r}, \vec{r}')$ in the antecedent with $\bigwedge_{i=1}^{m-1} (r_i = r_i') \wedge \mathrm{succ}(r_m, r_m') \wedge \bigwedge_{i=m+1}^{c} (r_i = \max \wedge r_i' = \min)$, and analogously for $\mathrm{Succ}_c(\vec{p}, \vec{p}')$, using only $\{=, \mathrm{succ}, \min, \max\}$ and no un-negated auxiliary predicate in antecedents) — mutual exclusion $\neg T_{\sigma_1}(\vec{r}, \vec{p}) \vee \neg T_{\sigma_2}(\vec{r}, \vec{p})$ for $\sigma_1 \neq \sigma_2$, and halting with symbol `1` at cell $(\min, \dots, \min, w)$ of the final row $\vec{\max}$ iff $w < \mathrm{maxflow}(G)$. Let $\Phi_{\mathrm{tab}}(\vec{x}, \vec{T})$ be the quantifier-free conjunction of these Horn clauses (with $\forall \vec{x}\,\Phi_{\mathrm{tab}}(\vec{x}, \vec{T})$ independent of $w$). Because deterministic initialization fixes row $\vec{\min}$, deterministic transitions plus mutual exclusion determine every subsequent row $\vec{r} \in V^c$ uniquely by induction on the base-$N$ rank of $\vec{r}$ (with total tableau size $O(N^{2c})$), there is a **unique** valid computation tableau $\vec{T}^*$ satisfying $\forall \vec{x}\,\Phi_{\mathrm{tab}}(\vec{x}, \vec{T}^*)$:
- for $\vec{T} = \vec{T}^*$, $\forall \vec{x}\,\Phi_{\mathrm{tab}}(\vec{x}, \vec{T}^*)$ holds and $T_1^*(\vec{\max}, \min, \dots, \min, w)$ holds for exactly $\mathrm{maxflow}(G)$ elements $w \in V$;
- for any $\vec{T} \neq \vec{T}^*$, some clause of $\Phi_{\mathrm{tab}}$ fails, so $\{w \in V : (A, \vec{T}) \models \forall \vec{x}\,\Phi_{\mathrm{tab}}(\vec{x}, \vec{T}) \wedge T_1(\vec{\max}, \min, \dots, \min, w)\} = \emptyset$ (size $0 \le \mathrm{maxflow}(G)$).

*(For the initial row encoding `G(i, j)` at tape cell `(i, j)` and checking `s, t`, each input-cell clause uses only positive/negative literals of $G, s, t, =, <, \mathrm{succ}, \min, \max$ and one positive literal $T_\sigma$, hence is Horn.)* Thus $\mathrm{maxflow}(A) = \max_{\vec{T}} |\{w \in V : (A, \vec{T}) \models \forall \vec{x}\,[\Phi_{\mathrm{tab}}(\vec{x}, \vec{T}) \wedge T_1(\vec{\max}, \min, \dots, \min, w)]\}|$, establishing $\mathrm{MAXFLOWPB} \in \mathrm{MAXP}\Pi_1$.

**Lower bound (not $\mathrm{MAXNP}\Sigma_1$, hence not $\mathrm{MAXP}\Sigma_1$).**
Assume for contradiction that Eq. (1) holds for some $a \ge 1$, $k \ge 0$, $p \ge 0$, relation symbols $\vec{Q} = (Q_1, \dots, Q_p)$ of finite arities, and quantifier-free formula $\eta(\vec{w}, x_1, \dots, x_k)$ over $\sigma_{\mathrm{flow}} \cup \{Q_1, \dots, Q_p\}$.

Set $L = 4(a + k) + 2$, and consider the ordered unit-capacity directed $s$–$t$ network $G_2$ on $N = 2L + 2$ vertices $V = \{0, 1, \dots, 2L + 1\}$ with standard $<$, $\mathrm{succ}$, $\min = s = 0$, $\max = t = 2L + 1$:
- **Path $P_1$:** $v_{1, i} = i$ for $1 \le i \le L$, with arcs $(s, v_{1, 1})$, $(v_{1, i}, v_{1, i+1})$ for $1 \le i < L$, and $(v_{1, L}, t)$.
- **Path $P_2$:** $v_{2, i} = L + i$ for $1 \le i \le L$, with arcs $(s, v_{2, 1})$, $(v_{2, i}, v_{2, i+1})$ for $1 \le i < L$, and $(v_{2, L}, t)$.

Check:
1. $G_2$ is a simple directed $s$–$t$ DAG (every arc $(x, y)$ satisfies $x < y$), with no arc $(s, t)$, and every vertex lies on a directed $s$–$t$ path.
2. $\mathrm{maxflow}(G_2) = 2$: $P_1$ and $P_2$ are two edge-disjoint (even internally vertex-disjoint) $s$–$t$ paths, and $\delta^+(\{s\}) = \{(s, v_{1,1}), (s, v_{2,1})\}$ is an $s$–$t$ cut of capacity $2$.

By (1), there exist relations $\vec{Q}$ on $V$ and a set $W^* \subseteq V^a$ with $|W^*| = 2$ such that for each $\vec{w} \in W^*$, there exists a witness tuple $\vec{x}(\vec{w}) \in V^k$ satisfying
$$(G_2, \vec{Q}) \models \eta(\vec{w}, \vec{x}(\vec{w})).$$
Define
$$U = \{s, t, \min, \max\} \cup \bigcup_{\vec{w} \in W^*} \bigl(\mathrm{set}(\vec{w}) \cup \mathrm{set}(\vec{x}(\vec{w}))\bigr).$$
Since $|W^*| = 2$, the union over $W^*$ has cardinality at most $2(a + k)$. Because $s, t, \min, \max \in \{0, 2L+1\}$, we have
$$|U \cap \{1, \dots, 2L\}| \le 2(a + k).$$

For each path $j \in \{1, 2\}$, partition its $L = 4(a + k) + 2$ internal vertices into $2(a + k) + 1$ pairwise disjoint consecutive pairs:
$$e_{j, q} = (v_{j, 2q-1},\, v_{j, 2q}), \qquad q = 1, 2, \dots, 2(a + k) + 1.$$
Since $2(a + k) + 1 > 2(a + k) \ge |U \cap \{1, \dots, 2L\}|$, by the pigeonhole principle there exist indices $q_1, q_2 \in \{1, \dots, 2(a + k) + 1\}$ such that, writing
$$u_1 = v_{1, 2q_1 - 1},\quad w_1 = v_{1, 2q_1},\quad u_2 = v_{2, 2q_2 - 1},\quad w_2 = v_{2, 2q_2},$$
all four distinct vertices $u_1, w_1, u_2, w_2$ lie in $V \setminus U$.

Form the network $G'$ on the **same** vertex set $V$ with the **same** $s, t, <, \mathrm{succ}, \min, \max$ by replacing the single arc $(u_1, w_1)$ with the two arcs $(u_1, u_2)$ and $(w_2, w_1)$:
$$G' = \bigl(G_2 \setminus \{(u_1, w_1)\}\bigr) \cup \{(u_1, u_2),\ (w_2, w_1)\}.$$

Check all properties of $G'$:
1. **Simple directed graph, no $(s, t)$ arc:** Neither $(u_1, u_2)$ nor $(w_2, w_1)$ belongs to $G_2$ (they cross between distinct paths $P_1$ and $P_2$), and $u_1, u_2, w_1, w_2$ are four distinct internal vertices.
2. **Acyclic (DAG):** Define the linear ordering of $V$:
   $$s,\ v_{1,1}, \dots, v_{1,2q_1-1},\ v_{2,1}, \dots, v_{2,2q_2-1},\ v_{2,2q_2},\ v_{1,2q_1}, \dots, v_{1,L},\ v_{2,2q_2+1}, \dots, v_{2,L},\ t.$$
   Every arc of $G'$ goes strictly forward in this ordering:
   - the unchanged arcs of $P_1$ before $u_1$ stay inside $s, v_{1,1}, \dots, u_1$;
   - the unchanged arcs of $P_2$ before $u_2$ stay inside $s, v_{2,1}, \dots, u_2$;
   - $(u_1, u_2)$ goes from $u_1 = v_{1,2q_1-1}$ to $u_2 = v_{2,2q_2-1}$;
   - $(u_2, w_2)$ goes from $v_{2,2q_2-1}$ to $v_{2,2q_2}$;
   - $(w_2, w_1)$ goes from $v_{2,2q_2}$ to $v_{1,2q_1}$;
   - the unchanged arcs of $P_1$ after $w_1$ go through $v_{1,2q_1}, \dots, v_{1,L}, t$;
   - the unchanged arcs of $P_2$ after $w_2$ go through $v_{2,2q_2}, v_{2,2q_2+1}, \dots, v_{2,L}, t$.
   Hence $G'$ is a DAG.
3. **Every vertex lies on a directed $s$–$t$ path:**
   - $s \to v_{1,1} \to \dots \to u_1 \to u_2 \to w_2 \to w_1 \to \dots \to v_{1,L} \to t$ visits all of $P_1$ (plus $u_2, w_2$);
   - $s \to v_{2,1} \to \dots \to u_2 \to w_2 \to v_{2,2q_2+1} \to \dots \to v_{2,L} \to t$ visits all of $P_2$.
4. **Exact maximum flow $\mathrm{maxflow}(G') = 1$ (both directed and undirected):**
   Path 2 above gives a valid unit $s$–$t$ flow, so $\mathrm{maxflow}(G') \ge 1$. Conversely, consider the $s$–$t$ cut
   $$S = \{s\} \cup \{v_{1,1}, \dots, v_{1,2q_1-1}\} \cup \{v_{2,1}, \dots, v_{2,2q_2-1}\}, \qquad T = V \setminus S.$$
   Every arc of $G'$ with one endpoint in $S$ and the other in $T$ is examined:
   - $(s, v_{1,1}), (s, v_{2,1})$ have both endpoints in $S$ (since $2q_1 - 1 \ge 1$ and $2q_2 - 1 \ge 1$);
   - $(u_1, u_2)$ has both endpoints in $S$;
   - $(w_2, w_1)$ has both endpoints in $T$;
   - $(u_1, w_1)$ was deleted;
   - all remaining arcs within $P_1$ and $P_2$ lie wholly in $S$ or wholly in $T$, except the single arc $(u_2, w_2) \in S \times T$.
   Hence the cut $(S, T)$ has capacity exactly $1$ (both directed $\delta^+(S)$ and undirected $\delta(S)$). By max-flow min-cut, $\mathrm{maxflow}(G') = 1$.
5. **Contradiction:** Because every modified arc $(u_1, w_1), (u_1, u_2), (w_2, w_1)$ has both endpoints in $V \setminus U$, we have $G' \cap U^2 = G_2 \cap U^2$. All other relations ($<, \mathrm{succ}, Q_1, \dots, Q_p$) and all constants ($s, t, \min, \max \in U$) are identical in $(G_2, \vec{Q})$ and $(G', \vec{Q})$. By Lemma 1, for every $\vec{w} \in W^*$,
   $$(G', \vec{Q}) \models \eta(\vec{w}, \vec{x}(\vec{w})),$$
   so $(G', \vec{Q}) \models \exists \vec{x}\,\eta(\vec{w}, \vec{x})$. Therefore
   $$\max_{\vec{Q}'} \bigl|\{\vec{w} \in V^a : (G', \vec{Q}') \models \exists \vec{x}\,\eta(\vec{w}, \vec{x})\}\bigr| \ge |W^*| = 2 > 1 = \mathrm{maxflow}(G'),$$
   contradicting (1). $\square$

*(Remark: The same proof works verbatim for **undirected** unit-capacity $s$–$t$ graphs, since the cut $\delta(S)$ in step 4 still equals $\{(u_2, w_2)\}$.)*

---

## 5. Immediate Corollary (§2.1.5, p. 15)

**Corollary 3.** $\mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$ *(and in fact $\mathrm{MAXP}\Sigma_0 \subseteq \mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$).*

*Proof.* Every $\Sigma_1$ problem in $\mathrm{MAXP}\Sigma_1$ lies in $\mathsf{P}^{\mathrm{pb}}_{\mathrm{opt}} = \mathrm{MAXP}\Pi_1$ by definition (and Manyem Theorem 2.2), while Theorem 2 shows $\mathrm{MAXFLOWPB} \in \mathrm{MAXP}\Pi_1 \setminus \mathrm{MAXP}\Sigma_1$. $\square$

*(Scope note: This resolves Conjecture 2.6 and the strict inclusion $\mathrm{MAXP}\Sigma_1 \subsetneq \mathrm{MAXP}\Pi_1$ from §2.1.5. It does not touch Conjecture 2.7 [$\mathrm{MAXP}\Sigma_0$ with order/successor] or Conjecture 2.11 [$\mathrm{SHORTEST\ PATH}_{\mathrm{PB}}$, numbered Conjecture 12 in the pre-July-2011 PDF].)*
