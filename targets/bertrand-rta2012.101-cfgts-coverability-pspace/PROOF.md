# Exact Complexity of Coverability for Context-Free GTS

This document proves **Theorem 1** (the coverability problem for context-free graph transformation systems, per Bertrand, Delzanno, König, Sangnier, and Stückrath, *RTA 2012*, *LIPIcs* 15:101–116, Definitions 1, 3, 6, 7, is **`PSPACE`-complete**) and **Theorem 2** (when the maximum hyperedge arity is bounded by a constant $c$, the uniform problem is **`NP`-complete**).

---

## 1. Setup and Notation

Following Definitions 1, 2, 3, 6, and 7 of *RTA 2012*:

- A finite signature consists of a finite set $\Lambda$ of edge labels and an arity map $\mathrm{ar} : \Lambda \to \mathbb{N}_0$.
- A $\Lambda$-hypergraph is $G = (V_G, E_G, c_G, l_G^E)$ where $V_G, E_G$ are finite sets, $c_G : E_G \to V_G^*$ satisfies $|c_G(e)| = \mathrm{ar}(l_G^E(e))$, and $l_G^E : E_G \to \Lambda$.
- Let $\mathrm{iso}(G) = \{v \in V_G : v \text{ does not occur in } c_G(e) \text{ for any } e \in E_G\}$ be the set of isolated vertices of $G$, and define the potential
  $$\Phi(G) := |E_G| + |\mathrm{iso}(G)|.$$
- Write $G \sqsubseteq_s H$ if there exists a total, injective, label-preserving morphism $\phi : G \to H$ (i.e., $\phi_V : V_G \hookrightarrow V_H$ and $\phi_E : E_G \hookrightarrow E_H$ with $\phi_V(c_G(e)) = c_H(\phi_E(e))$ and $l_G^E(e) = l_H^E(\phi_E(e))$ for all $e \in E_G$).
- A rule $r : L \rightharpoonup R$ is **context-free** if $L = (\{v_1,\dots,v_n\}, \{e_L\}, [e_L \mapsto v_1\cdots v_n], l_L^E)$ has a single hyperedge attached to $n = \mathrm{ar}(l_L^E(e_L))$ pairwise distinct vertices, $r_V : V_L \to V_R$ is total and injective, and $r_E$ is undefined on $e_L$.
- Note on SPO semantics (Def. 3): Since $r_V$ is total and injective, a step $G \Rightarrow^r H$ via an injective match $m : L \hookrightarrow G$ has empty dangling-edge set $E_D = \emptyset$. Writing $\widetilde{R}$ for the copy of $R$ in $H$ obtained by identifying $r_V(v_i)$ with $m(v_i)$ and keeping $V_R \setminus r_V(V_L)$ and $E_R$ fresh and disjoint from $G$, we have:
  $$V_H = V_G \sqcup (V_R \setminus r_V(V_L)), \qquad E_H = (E_G \setminus \{m(e_L)\}) \sqcup E_R,$$
  with all attachments and labels of $E_G \setminus \{m(e_L)\}$ preserved unchanged, and the natural map $\iota_R : R \to H$ is a total, injective, label-preserving morphism with $\iota_R(r_V(v_i)) = m(v_i)$.
- In particular, note that a context-free rule can only match a hyperedge whose attachment sequence is **duplicate-free**, even though edges in $E_R$ may contain repeated vertices.

Let $\Lambda_{\mathrm{used}} \subseteq \Lambda$ be the set of labels occurring in $G_0, G_f$, or any rule of $\mathcal{R}$, and let $M_{\mathrm{ar}} := \max(\{0\} \cup \{\mathrm{ar}(\ell) : \ell \in \Lambda_{\mathrm{used}}\})$ (unused labels in $\Lambda$ may be discarded without affecting coverability).

---

## 2. Theorem 1 (Main Result): `PSPACE`-Completeness

> **Theorem 1.** The coverability problem for context-free graph transformation systems (given $\Lambda, \mathrm{ar}, \mathcal{R}, G_0, G_f$, decide whether there exists $H$ with $G_0 \Rightarrow_{\mathcal{R}}^* H$ and $G_f \sqsubseteq_s H$) is **`PSPACE`-complete**.

### 2.1. Membership in `PSPACE`

Define the backward one-step relation $K \Longleftarrow_{\mathrm{req}} P$ between $\Lambda$-hypergraphs as follows: there exist a rule $r : L \rightharpoonup R$ in $\mathcal{R}$ (with $L = (\{v_1,\dots,v_n\}, \{e_L\}, [e_L \mapsto v_1\cdots v_n], l_L^E)$), subsets $S_E \subseteq E_K$ and $S_V \subseteq V_K$ such that every vertex occurring in $c_K(f)$ for $f \in S_E$ lies in $S_V$, and an injective label-preserving morphism $\psi : (S_V, S_E, c_K|_{S_E}, l_K^E|_{S_E}) \to R$ satisfying:
1. *(No dangling fresh vertices)* Every $v \in S_V$ with $\psi_V(v) \notin r_V(V_L)$ does not occur in $c_K(f)$ for any $f \in E_K \setminus S_E$.
2. *(Non-triviality)* $S_E \cup (\mathrm{iso}(K) \cap (S_V \setminus \psi_V^{-1}(r_V(V_L)))) \neq \emptyset$.

Then $P$ is obtained (up to isomorphism) by:
- deleting the edges $S_E$ and the vertices $S_V \setminus \psi_V^{-1}(r_V(V_L))$,
- adding one fresh edge $e_{\mathrm{new}}$ labeled $l_L^E(e_L)$, and
- setting $c_P(e_{\mathrm{new}}) = (u_1, \dots, u_n)$, where for each $i \in \{1,\dots,n\}$: if there is a (necessarily unique, by injectivity of $\psi_V$) vertex $v \in S_V$ with $\psi_V(v) = r_V(v_i)$, then $u_i = v$; otherwise $u_i$ is a fresh vertex added to $V_P$.

Note that $c_P(e_{\mathrm{new}})$ is duplicate-free because $r_V$ is injective and $\psi_V$ is injective, and all $f \in E_K \setminus S_E$ retain all their incident vertices because by condition (1) none of them lie in $S_V \setminus \psi_V^{-1}(r_V(V_L))$.

**Lemma 1 (Potential and size bound).** If $K \Longleftarrow_{\mathrm{req}} P$, then $\Phi(P) \le \Phi(K)$, and $|V_P| \le |E_P| \cdot M_{\mathrm{ar}} + |\mathrm{iso}(P)| \le \Phi(P) \cdot \max(1, M_{\mathrm{ar}})$.

*Proof.* Every newly added vertex of $P$ occurs in $c_P(e_{\mathrm{new}})$, so it is not isolated in $P$. Every vertex $v \in S_V \cap \psi_V^{-1}(r_V(V_L))$ also occurs in $c_P(e_{\mathrm{new}})$, so it is not isolated in $P$. Every vertex of $S_V \setminus \psi_V^{-1}(r_V(V_L))$ is deleted. Every remaining vertex of $V_P$ lies in $V_K \setminus S_V$ and has the exact same set of incident edges in $E_K \setminus S_E$ as in $E_K$. Hence
$$\mathrm{iso}(P) \subseteq \mathrm{iso}(K) \setminus (S_V \setminus \psi_V^{-1}(r_V(V_L))).$$
- If $S_E \neq \emptyset$, then $|E_P| = |E_K| - |S_E| + 1 \le |E_K|$ and $|\mathrm{iso}(P)| \le |\mathrm{iso}(K)|$, so $\Phi(P) \le \Phi(K)$.
- If $S_E = \emptyset$, then by condition (2) there exists $v \in \mathrm{iso}(K) \cap (S_V \setminus \psi_V^{-1}(r_V(V_L)))$, so $|\mathrm{iso}(P)| \le |\mathrm{iso}(K)| - 1$ while $|E_P| = |E_K| + 1$, giving $\Phi(P) \le \Phi(K)$.

Finally, every non-isolated vertex of $P$ occurs in at least one edge's attachment tuple (of length at most $M_{\mathrm{ar}}$), so $|V_P| \le |E_P| \cdot M_{\mathrm{ar}} + |\mathrm{iso}(P)| \le \Phi(P) \cdot \max(1, M_{\mathrm{ar}})$. $\square$

**Lemma 2 (Soundness and completeness of $\Longleftarrow_{\mathrm{req}}$).** For any context-free GTS $(\Lambda, \mathrm{ar}, \mathcal{R})$, initial graph $G_0$, and target graph $G_f$, there exists $H$ with $G_0 \Rightarrow_{\mathcal{R}}^* H$ and $G_f \sqsubseteq_s H$ if and only if there exists a finite sequence $G_f = K_t \Longleftarrow_{\mathrm{req}} K_{t-1} \Longleftarrow_{\mathrm{req}} \cdots \Longleftarrow_{\mathrm{req}} K_0$ with $K_0 \sqsubseteq_s G_0$ ($t \ge 0$).

*Proof.*
($\Leftarrow$) By induction on $t$. For $t = 0$, $G_f = K_0 \sqsubseteq_s G_0$ holds with 0 steps. Suppose $K \Longleftarrow_{\mathrm{req}} P$ (witnessed by $r, S_E, S_V, \psi$) and $P \sqsubseteq_s G$ via an injective label-preserving morphism $\alpha : P \to G$. Because $c_P(e_{\mathrm{new}})$ is duplicate-free, $m(v_i) := \alpha_V(u_i)$ and $m(e_L) := \alpha_E(e_{\mathrm{new}})$ define a total, injective, label-preserving match $m : L \hookrightarrow G$. Let $G \Rightarrow^r H$ be the resulting step, with copy morphism $\iota_R : R \hookrightarrow H$ satisfying $\iota_R(r_V(v_i)) = m(v_i)$. Define $\beta : K \to H$ by:
- on $V_K$: $\beta_V(v) = \iota_R(\psi_V(v))$ for $v \in S_V$, and $\beta_V(v) = \alpha_V(v)$ for $v \in V_K \setminus S_V$;
- on $E_K$: $\beta_E(f) = \iota_R(\psi_E(f))$ for $f \in S_E$, and $\beta_E(f) = \alpha_E(f)$ for $f \in E_K \setminus S_E$.

We verify $\beta$ is well-defined, label-preserving, and injective:
- For $f \in S_E$, all vertices in $c_K(f)$ lie in $S_V$, so $\beta_V(c_K(f)) = \iota_R(\psi_V(c_K(f))) = \iota_R(c_R(\psi_E(f))) = c_H(\iota_R(\psi_E(f))) = c_H(\beta_E(f))$, and labels match since $\psi, \iota_R$ are label-preserving.
- For $f \in E_K \setminus S_E$, by condition (1), every vertex $v$ in $c_K(f)$ lies in either $V_K \setminus S_V$ or $S_V \cap \psi_V^{-1}(r_V(V_L))$. For the former, $\beta_V(v) = \alpha_V(v)$; for the latter, $\psi_V(v) = r_V(v_i)$ so $u_i = v$ and $\beta_V(v) = \iota_R(r_V(v_i)) = m(v_i) = \alpha_V(u_i) = \alpha_V(v)$. Also $f \in E_P \setminus \{e_{\mathrm{new}}\}$, so $\alpha_E(f) \in E_G \setminus \{m(e_L)\} \subseteq E_H$, and $\beta_V(c_K(f)) = \alpha_V(c_P(f)) = c_G(\alpha_E(f)) = c_H(\beta_E(f))$, with labels preserved.
- Injectivity on $V_K$: $\iota_R \circ \psi_V$ is injective on $S_V$ and $\alpha_V$ is injective on $V_K \setminus S_V$. Could $\iota_R(\psi_V(v)) = \alpha_V(v')$ for $v \in S_V$ and $v' \in V_K \setminus S_V$? Since $\alpha_V(v') \in V_G$ and $\iota_R(V_R \setminus r_V(V_L)) \cap V_G = \emptyset$, we must have $\psi_V(v) = r_V(v_i)$ for some $i$, giving $\alpha_V(v') = \iota_R(r_V(v_i)) = m(v_i) = \alpha_V(u_i) = \alpha_V(v)$, contradicting injectivity of $\alpha_V$ since $v \neq v'$.
- Injectivity on $E_K$: $\iota_R(\psi_E(S_E)) \subseteq \iota_R(E_R)$ is disjoint from $\alpha_E(E_K \setminus S_E) \subseteq E_G \setminus \{m(e_L)\}$, and both restrictions are injective.

Hence $K \sqsubseteq_s H$. By induction on $t$, $G_0 \Rightarrow_{\mathcal{R}}^* H$ with $G_f \sqsubseteq_s H$.

($\Rightarrow$) By induction on the length $L$ of a derivation $G_0 = H_0 \Rightarrow^{r_1} \cdots \Rightarrow^{r_L} H_L$ with $\phi : G_f \hookrightarrow H_L$. For $L = 0$, take $t = 0$. For $L \ge 1$, consider the last step $H_{L-1} \Rightarrow^r H_L$ via match $m : L \hookrightarrow H_{L-1}$ and copy map $\iota_R : R \hookrightarrow H_L$. Put
$$S_E := \phi_E^{-1}(\iota_R(E_R)), \qquad S_V := \phi_V^{-1}(\iota_R(V_R)),$$
and define $\psi := \iota_R^{-1} \circ \phi|_{(S_V, S_E)} : (S_V, S_E) \hookrightarrow R$. Because $\phi$ and $\iota_R$ are injective and label-preserving, $\psi$ is an injective, label-preserving morphism, and for any $f \in S_E$, all vertices of $c_{G_f}(f)$ map into $\iota_R(V_R)$ so lie in $S_V$. Moreover, if $v \in S_V$ has $\psi_V(v) \notin r_V(V_L)$, then $\phi_V(v) \in \iota_R(V_R \setminus r_V(V_L))$, which has no incident edges in $E_{H_{L-1}} \setminus \{m(e_L)\}$, so $v$ cannot occur in $c_{G_f}(f)$ for any $f \in E_{G_f} \setminus S_E$; thus condition (1) holds.
- If $S_E = \emptyset$ and $\mathrm{iso}(G_f) \cap (S_V \setminus \psi_V^{-1}(r_V(V_L))) = \emptyset$, then every $v \in S_V \setminus \psi_V^{-1}(r_V(V_L))$ would be non-isolated in $G_f$, hence incident to some $f \in E_{G_f} = E_{G_f} \setminus S_E$, contradicting condition (1). Thus $S_V \subseteq \psi_V^{-1}(r_V(V_L))$, which means $\phi(V_{G_f}) \subseteq V_{H_{L-1}}$ and $\phi(E_{G_f}) \subseteq E_{H_{L-1}} \setminus \{m(e_L)\} \subseteq E_{H_{L-1}}$, so $G_f \sqsubseteq_s H_{L-1}$ directly, and we apply the induction hypothesis to $H_0 \Rightarrow^{L-1} H_{L-1}$ without adding a backward step.
- Otherwise condition (2) holds! Form $P$ from $(G_f, r, S_E, S_V, \psi)$ as above, giving $G_f \Longleftarrow_{\mathrm{req}} P$. Define $\alpha : P \to H_{L-1}$ by $\alpha_V(v) = \phi_V(v)$ on $V_P \cap V_{G_f}$, $\alpha_V(u_i) = m(v_i)$ on fresh $u_i$ (note for non-fresh $u_i = v$ with $\psi_V(v) = r_V(v_i)$, $\phi_V(v) = \iota_R(r_V(v_i)) = m(v_i)$ automatically), $\alpha_E(f) = \phi_E(f)$ on $E_{G_f} \setminus S_E$, and $\alpha_E(e_{\mathrm{new}}) = m(e_L)$. Injectivity holds because $\phi_V(V_{G_f} \setminus S_V) \subseteq V_{H_{L-1}} \setminus m(V_L)$ is disjoint from $m(V_L)$, and $\phi_E(E_{G_f} \setminus S_E) \subseteq E_{H_{L-1}} \setminus \{m(e_L)\}$. Thus $P \sqsubseteq_s H_{L-1}$, and the induction hypothesis applied to $H_0 \Rightarrow^{L-1} H_{L-1}$ with target $P$ yields $P = K_{t-1} \Longleftarrow_{\mathrm{req}} \cdots \Longleftarrow_{\mathrm{req}} K_0 \sqsubseteq_s G_0$. $\square$

**`NPSPACE` algorithm (hence `PSPACE` by Savitch's theorem).** Maintain a current graph $K$ initialized to $G_f$, with vertices and edges canonically indexed in $\{1,\dots,|V_K|\}$ and $\{1,\dots,|E_K|\}$. At each step:
1. Nondeterministically either check whether $K \sqsubseteq_s G_0$ (guessing an injective label-preserving morphism $K \hookrightarrow G_0$ and accepting if valid), or
2. Nondeterministically guess a rule $r \in \mathcal{R}$, subsets $S_E \subseteq E_K$, $S_V \subseteq V_K$, and an injective label-preserving morphism $\psi : (S_V, S_E) \hookrightarrow R$ satisfying conditions (1)–(2), replace $K$ by the resulting $P$ (canonically re-indexed), and continue.

By Lemma 1, $|E_K| \le \Phi(G_f)$ and $|V_K| \le \Phi(G_f)\cdot\max(1, M_{\mathrm{ar}})$ throughout. Thus $K$ and every nondeterministic guess occupy $O(\Phi(G_f)\cdot\max(1, M_{\mathrm{ar}})\cdot\log(|V_{G_0}| + |V_{G_f}| + |\mathcal{R}| + |\Lambda| + 2))$ bits, which is polynomial in the input size. By Lemma 2, this `NPSPACE` machine accepts iff $G_f$ is coverable from $G_0$. (One may also maintain a step counter in polynomial space up to the total number of canonical graphs within the size bound to ensure halting on all branches.) By Savitch's theorem, `NPSPACE = PSPACE`.

---

### 2.2. `PSPACE`-Hardness

We give a direct polynomial-time reduction from the bounded-space halting problem for nondeterministic Turing machines:

> **Instance:** A single-tape nondeterministic Turing machine $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}}, \sqcup)$ (with $\delta \subseteq Q \times \Gamma \times Q \times \Gamma \times \{-1, +1\}$), an input word $w = w_1\cdots w_n \in \Gamma^*$, and a space bound $1^m$ with $m \ge \max(1, n)$.
> **Question:** Does $M$ have an accepting computation starting from $(q_0, 1, w_1\cdots w_n \sqcup^{m-n})$ and reaching some configuration with state $q_{\mathrm{acc}}$ while keeping the head within cells $\{1, \dots, m\}$?

This problem is `PSPACE`-complete (by definition of `NPSPACE` and Savitch's theorem, or equivalently from linear-bounded automaton acceptance).

#### Construction

Let $c_j^0 := w_j$ for $1 \le j \le n$ and $c_j^0 := \sqcup$ for $n < j \le m$. Define the disjoint vertex sets
$$V_Q := \{v_{q, i} : q \in Q,\; 1 \le i \le m\}, \qquad V_j := \{v_{j, a} : a \in \Gamma\} \quad (1 \le j \le m),$$
and set
$$V_0 := V_Q \sqcup V_1 \sqcup \cdots \sqcup V_m, \qquad N := |V_0| = |Q|m + m|\Gamma|.$$
Fix an arbitrary ordering $x_1, \dots, x_N$ of $V_0$ (so we write $N$-tuples indexed directly by $x \in V_0$). Define the initial and target tuples of length $m + 1$:
$$(s_0, s_1, \dots, s_m) := (v_{q_0, 1}, v_{1, c_1^0}, \dots, v_{m, c_m^0}), \qquad (t_0, t_1, \dots, t_m) := (v_{q_{\mathrm{acc}}, 1}, v_{1, \sqcup}, \dots, v_{m, \sqcup}).$$
Notice that $s_0, \dots, s_m$ are pairwise distinct (one from each disjoint block $V_Q, V_1, \dots, V_m$), and likewise $t_0, \dots, t_m$ are pairwise distinct.

- **Signature $\Lambda$:**
  - unary anchor labels $m_x$ ($\mathrm{ar}(m_x) = 1$) for every $x \in V_0$,
  - one active label $E$ with $\mathrm{ar}(E) = N$,
  - one final label $F$ with $\mathrm{ar}(F) = m + 1$.
  Thus $|\Lambda| = N + 2$.

- **Initial hypergraph $G_0$:**
  - $V_{G_0} = V_0$.
  - Edges: one unary edge $m_x(x)$ for each $x \in V_0$, and one $N$-ary edge $e_0$ labeled $E$ with $c_{G_0}(e_0) = (x)_{x \in V_0}$ (duplicate-free).

- **Target hypergraph $G_f$:**
  - $V_{G_f} = \{s_0, s_1, \dots, s_m\}$ ($m + 1$ distinct vertices).
  - Edges: one unary edge $m_{s_r}(s_r)$ for each $r \in \{0, \dots, m\}$, and one $(m+1)$-ary edge labeled $F$ attached to $(s_0, s_1, \dots, s_m)$.

- **Partial-bijection rule template:** For any partial bijection $f : V_0 \rightharpoonup V_0$ (i.e., an element of the symmetric inverse monoid $\mathcal{I}(V_0)$: an injective partial function), define a context-free rule $r_f : L \rightharpoonup R_f$ by:
  - $L = (V_0, \{e_L\}, [e_L \mapsto (x)_{x \in V_0}], E)$ (duplicate-free).
  - $V_{R_f} = V_0 \sqcup \{w_y : y \in V_0 \setminus \mathrm{im}(f)\}$ (fresh distinct vertices), with $r_f$ the identity on $V_0$ (total and injective) and undefined on $e_L$.
  - $E_{R_f} = \{e'\}$ with $l^E(e') = E$ and attachment tuple $c_{R_f}(e') = (u_y)_{y \in V_0}$, where
    $$u_y := \begin{cases} f^{-1}(y) & \text{if } y \in \mathrm{im}(f), \\ w_y & \text{if } y \notin \mathrm{im}(f). \end{cases}$$
  Since $f$ is injective and the vertices $w_y$ are fresh and pairwise distinct, $(u_y)_{y \in V_0}$ is **duplicate-free**.

- **Rules $\mathcal{R}$:**
  1. *(Transition rules)* For each transition $\tau = (q, a, q', b, d) \in \delta$ with $q \neq q_{\mathrm{acc}}$ and each head position $i \in \{1, \dots, m\}$ with $1 \le i + d \le m$, include $r_{f_{\tau, i}}$, where $f_{\tau, i} \in \mathcal{I}(V_0)$ is defined by:
     - $f_{\tau, i}(v_{q, i}) = v_{q', i+d}$ (undefined on $V_Q \setminus \{v_{q, i}\}$),
     - $f_{\tau, i}(v_{i, a}) = v_{i, b}$ (undefined on $V_i \setminus \{v_{i, a}\}$),
     - $f_{\tau, i}(v_{j, c}) = v_{j, c}$ for all $j \in \{1, \dots, m\} \setminus \{i\}$ and all $c \in \Gamma$.
  2. *(Accept-cleanup erase rules)* For each $i \in \{1, \dots, m\}$ and each $c \in \Gamma \setminus \{\sqcup\}$, include $r_{f_{\mathrm{er}, i, c}}$, where:
     - $f_{\mathrm{er}, i, c}(v_{q_{\mathrm{acc}}, i}) = v_{q_{\mathrm{acc}}, i}$ (undefined on $V_Q \setminus \{v_{q_{\mathrm{acc}}, i}\}$),
     - $f_{\mathrm{er}, i, c}(v_{i, c}) = v_{i, \sqcup}$ (undefined on $V_i \setminus \{v_{i, c}\}$),
     - $f_{\mathrm{er}, i, c}(v_{j, c'}) = v_{j, c'}$ for all $j \in \{1, \dots, m\} \setminus \{i\}$ and all $c' \in \Gamma$.
  3. *(Accept-cleanup move rules)* For each $i \in \{1, \dots, m\}$ and each $d \in \{-1, +1\}$ with $1 \le i + d \le m$, include $r_{f_{\mathrm{mv}, i, d}}$, where:
     - $f_{\mathrm{mv}, i, d}(v_{q_{\mathrm{acc}}, i}) = v_{q_{\mathrm{acc}}, i+d}$ (undefined on $V_Q \setminus \{v_{q_{\mathrm{acc}}, i}\}$),
     - $f_{\mathrm{mv}, i, d}(v_{j, c'}) = v_{j, c'}$ for all $j \in \{1, \dots, m\}$ and all $c' \in \Gamma$.
  4. *(Final projection rule)* One rule $r_{\mathrm{fin}} : L \rightharpoonup R_{\mathrm{fin}}$ with $L = (V_0, \{e_L\}, [e_L \mapsto (x)_{x \in V_0}], E)$, $V_{R_{\mathrm{fin}}} = V_0$, $r_{\mathrm{fin}}$ the identity on $V_0$ and undefined on $e_L$, and a single $(m+1)$-ary edge $e_F$ labeled $F$ attached to $(t_0, t_1, \dots, t_m)$.

Every map $f_{\tau, i}, f_{\mathrm{er}, i, c}, f_{\mathrm{mv}, i, d}$ is manifestly injective on its domain (in particular, it preserves the disjoint partition $V_Q \sqcup V_1 \sqcup \cdots \sqcup V_m$ and is injective on each block). Every rule in $\mathcal{R}$ satisfies Definition 7 of *RTA 2012*. The total size is:
- $N = |Q|m + m|\Gamma| = O((|Q|+|\Gamma|)m)$,
- $|\mathcal{R}| \le |\delta|m + m(|\Gamma|-1) + 2(m-1) + 1 = O((|\delta|+|\Gamma|)m)$,
- each rule has $O(N)$ vertices and $1$ edge on each side.

Hence $(\Lambda, \mathrm{ar}, \mathcal{R}, G_0, G_f)$ is constructible in polynomial time (even logarithmic space).

#### Correctness

Let $\mathcal{F} \subseteq \mathcal{I}(V_0)$ be the set of all partial bijections used in rules (1)–(3).

**Lemma 3 (Execution invariant).** Every derivation $G_0 = H_0 \Rightarrow H_1 \Rightarrow \cdots \Rightarrow H_\ell$ using rules from (1)–(3) with partial bijections $f_1, \dots, f_\ell \in \mathcal{F}$ satisfies (writing $h_\ell := f_\ell \circ \cdots \circ f_1 \in \mathcal{I}(V_0)$, with $h_0 = \mathrm{id}_{V_0}$):
1. $H_\ell$ contains exactly the unary anchor edges $\{m_x(x) : x \in V_0\}$ (each unique for its label $m_x$), exactly one $E$-labeled edge $e_\ell$, and no $F$-labeled edges.
2. Writing $c_{H_\ell}(e_\ell) = (u_\ell(y))_{y \in V_0}$, the tuple $u_\ell$ is duplicate-free and satisfies, for every $y \in V_0$:
   $$u_\ell(y) = \begin{cases} h_\ell^{-1}(y) & \text{if } y \in \mathrm{im}(h_\ell), \\ \text{a vertex in } V_{H_\ell} \setminus V_0 & \text{if } y \notin \mathrm{im}(h_\ell). \end{cases}$$

*Proof.* By induction on $\ell$. For $\ell = 0$, $h_0 = \mathrm{id}_{V_0}$ and $u_0(y) = y = h_0^{-1}(y)$ for all $y \in V_0$, which is duplicate-free. For the inductive step, suppose the claim holds for $H_\ell$ and apply $r_f$ ($f \in \mathcal{F}$). Since $H_\ell$ has a unique $E$-edge $e_\ell$ and $u_\ell$ is duplicate-free, there is a unique match $m : L \hookrightarrow H_\ell$, given by $m(x) = u_\ell(x)$ for all $x \in V_0$. Since $r_f$ is total and injective on $V_0$, no vertex is deleted and no anchor edge is affected, preserving (1). The new $E$-edge $e_{\ell+1}$ has slot $y \in V_0$ attached to:
- if $y \notin \mathrm{im}(f)$: a fresh vertex in $V_{H_{\ell+1}} \setminus V_{H_\ell} \subseteq V_{H_{\ell+1}} \setminus V_0$. Note $y \notin \mathrm{im}(f \circ h_\ell) = \mathrm{im}(h_{\ell+1})$.
- if $y \in \mathrm{im}(f)$: $m(f^{-1}(y)) = u_\ell(f^{-1}(y))$. By the induction hypothesis:
  - if $f^{-1}(y) \in \mathrm{im}(h_\ell)$ — which holds iff $y \in \mathrm{im}(f \circ h_\ell) = \mathrm{im}(h_{\ell+1})$ — then $u_\ell(f^{-1}(y)) = h_\ell^{-1}(f^{-1}(y)) = (f \circ h_\ell)^{-1}(y) = h_{\ell+1}^{-1}(y)$;
  - if $f^{-1}(y) \notin \mathrm{im}(h_\ell)$ — i.e., $y \notin \mathrm{im}(h_{\ell+1})$ — then $u_\ell(f^{-1}(y)) \in V_{H_\ell} \setminus V_0 \subseteq V_{H_{\ell+1}} \setminus V_0$.

Duplicate-freeness of $u_{\ell+1}$ follows immediately from injectivity of $u_\ell$, injectivity of $f^{-1}$, and freshness of the newly added vertices. $\square$

Moreover, note that $r_{\mathrm{fin}}$ replaces the unique $E$-edge by a unique $F$-edge attached to $(u_\ell(t_0), u_\ell(t_1), \dots, u_\ell(t_m))$, leaves all anchor edges $\{m_x(x) : x \in V_0\}$ intact, and terminates rewriting (no rule has $F$ on its LHS and no $E$-edge remains).

**Claim (Coverability equivalence).** $G_f$ is coverable from $G_0$ in $\mathcal{R}$ if and only if there exist $\ell \ge 0$ and $f_1, \dots, f_\ell \in \mathcal{F}$ such that $h_\ell := f_\ell \circ \cdots \circ f_1$ satisfies $h_\ell(s_r) = t_r$ for all $r \in \{0, 1, \dots, m\}$.

*Proof.*
($\Leftarrow$) Apply $r_{f_1}, \dots, r_{f_\ell}$ followed by $r_{\mathrm{fin}}$ to obtain $H_{\ell+1}$. By Lemma 3, $t_r = h_\ell(s_r) \in \mathrm{im}(h_\ell)$ and $u_\ell(t_r) = h_\ell^{-1}(t_r) = s_r$ for all $r \in \{0, \dots, m\}$. Thus the $F$-edge of $H_{\ell+1}$ is attached to $(s_0, \dots, s_m)$, and every $m_{s_r}(s_r)$ is present in $H_{\ell+1}$. The identity map on $\{s_0, \dots, s_m\}$ (sending the $F$-edge to the $F$-edge and each $m_{s_r}$-edge to itself) is an injective, label-preserving morphism $G_f \hookrightarrow H_{\ell+1}$.

($\Rightarrow$) Suppose $G_0 = H_0 \Rightarrow \cdots \Rightarrow H_K$ with $\phi : G_f \hookrightarrow H_K$. Because $G_f$ contains an $F$-edge, $r_{\mathrm{fin}}$ must be applied at some step; since $r_{\mathrm{fin}}$ eliminates the unique $E$-edge and no rule rewrites $F$, we must have $K = \ell + 1$, with the first $\ell$ steps using $f_1, \dots, f_\ell \in \mathcal{F}$ and the final step using $r_{\mathrm{fin}}$. In $H_{\ell+1}$, for each $r \in \{0, \dots, m\}$ the label $m_{s_r}$ occurs on a unique edge, attached to vertex $s_r$; hence $\phi_V(s_r) = s_r$ for all $r \in \{0, \dots, m\}$. Since $H_{\ell+1}$ has a unique $F$-edge attached to $(u_\ell(t_0), \dots, u_\ell(t_m))$ and $G_f$ has its $F$-edge attached to $(s_0, \dots, s_m)$, we obtain $u_\ell(t_r) = s_r \in V_0$ for all $r \in \{0, \dots, m\}$. By Lemma 3(2), this forces $t_r \in \mathrm{im}(h_\ell)$ and $h_\ell^{-1}(t_r) = s_r$, i.e., $h_\ell(s_r) = t_r$ for all $r \in \{0, \dots, m\}$. $\square$

**Claim (Simulation equivalence).** There exist $\ell \ge 0$ and $f_1, \dots, f_\ell \in \mathcal{F}$ with $h_\ell(s_r) = t_r$ for all $r \in \{0, \dots, m\}$ if and only if $M$ accepts $w$ within tape cells $\{1, \dots, m\}$.

*Proof.* Note that every $f \in \mathcal{F}$ maps $V_Q$ into $V_Q$ and $V_j$ into $V_j$ for each $j \in \{1, \dots, m\}$. Also, if $h_p(s_r)$ is undefined for some $p$ and $r$, then $h_\ell(s_r)$ remains undefined for all $\ell \ge p$.

($\Leftarrow$) Suppose $M$ has a valid computation $C_0 \vdash C_1 \vdash \cdots \vdash C_T$ on cells $\{1, \dots, m\}$ with $C_0 = (q_0, 1, c_1^0\cdots c_m^0)$ and $C_T$ having state $q_{\mathrm{acc}}$; take $T$ minimal so $C_0, \dots, C_{T-1}$ have states distinct from $q_{\mathrm{acc}}$. Applying the corresponding $f_{\tau_p, i_p}$ for $p = 0, \dots, T-1$ maintains the invariant that $h_p(s_0) = v_{q_p, i_p}$ and $h_p(s_j) = v_{j, c_{p, j}}$ for all $j \in \{1, \dots, m\}$, reaching $h_T(s_0) = v_{q_{\mathrm{acc}}, i_T}$ and $h_T(s_j) = v_{j, c_{T, j}}$. Then apply cleanup moves $f_{\mathrm{mv}}$ to walk from $i_T$ down to $1$, sweep $1 \to m$ applying $f_{\mathrm{er}, j, c_{T, j}}$ wherever $c_{T, j} \neq \sqcup$ (and $f_{\mathrm{mv}}$ between cells), and walk back from $m$ down to $1$ using $f_{\mathrm{mv}}$. The final composition satisfies $h_\ell(s_0) = v_{q_{\mathrm{acc}}, 1} = t_0$ and $h_\ell(s_j) = v_{j, \sqcup} = t_j$ for all $j \in \{1, \dots, m\}$.

($\Rightarrow$) Suppose $h_\ell(s_r) = t_r$ for all $r \in \{0, \dots, m\}$. Then $h_p(s_r)$ is defined for every $0 \le p \le \ell$ and every $0 \le r \le m$. Because each $f \in \mathcal{F}$ preserves the partition $V_Q \sqcup V_1 \sqcup \cdots \sqcup V_m$, there is a unique configuration $C_p = (q_p, i_p, c_{p, 1}\cdots c_{p, m})$ with $h_p(s_0) = v_{q_p, i_p}$ and $h_p(s_j) = v_{j, c_{p, j}}$ for all $1 \le j \le m$. Clearly $C_0 = (q_0, 1, c_1^0\cdots c_m^0)$ and $q_\ell = q_{\mathrm{acc}}$. At each step $p \to p+1$ applying $f_{p+1}$:
- If $f_{p+1} = f_{\tau, i}$ with $\tau = (q, a, q', b, d) \in \delta$, $q \neq q_{\mathrm{acc}}$, $1 \le i + d \le m$: definedness of $f_{\tau, i}(v_{q_p, i_p})$ forces $(q_p, i_p) = (q, i)$ and gives $(q_{p+1}, i_{p+1}) = (q', i + d)$; definedness of $f_{\tau, i}(v_{i, c_{p, i}})$ forces $c_{p, i} = a$ and gives $c_{p+1, i} = b$; for $j \neq i$, $c_{p+1, j} = c_{p, j}$. Thus $C_p \vdash_M C_{p+1}$ within cells $\{1, \dots, m\}$.
- If $f_{p+1} = f_{\mathrm{er}, i, c}$ or $f_{\mathrm{mv}, i, d}$: definedness on $V_Q$ forces $q_p = q_{\mathrm{acc}}$ (and $q_{p+1} = q_{\mathrm{acc}}$).

Let $p^*$ be the smallest index with $q_{p^*} = q_{\mathrm{acc}}$. Then no step $p < p^*$ can be an erase or move rule, so $C_0 \vdash_M C_1 \vdash_M \cdots \vdash_M C_{p^*}$ is a valid accepting computation of $M$ on $w$ using only tape cells $\{1, \dots, m\}$. $\square$

Combining the two claims with §2.1 completes the proof of Theorem 1. $\square$

---

## 3. Theorem 2 (Bounded-Arity Dichotomy): `NP`-Completeness

> **Theorem 2.** For every fixed constant $c \in \mathbb{N}_0$, the uniform coverability problem for context-free GTS with $\max_{\ell \in \Lambda_{\mathrm{used}}} \mathrm{ar}(\ell) \le c$ is **`NP`-complete**.

*Proof.*
**`NP`-hardness (for every fixed $c \ge 0$):**
- For $c = 0$ (and hence every $c \ge 0$, since all labels may have arity $0 \le c$), reduce from **Set Cover**: given a finite universe $U = \{1, \dots, m\}$, subsets $C_1, \dots, C_k \subseteq U$, and a budget $b \ge 1$, take $\Lambda = \{S, a_1, \dots, a_m\}$ all of arity $0$, empty vertex sets, $G_0$ consisting of $b$ hyperedges labeled $S$, $G_f$ consisting of one hyperedge labeled $a_u$ for each $u \in U$, and one context-free rule $r_j : S \rightharpoonup \{a_u : u \in C_j\}$ per $j \in \{1, \dots, k\}$. (Each $r_j$ satisfies Def. 7 with $L$ having empty vertex set and single $0$-ary edge $S$.) Then $G_f$ is coverable from $G_0$ iff at most $b$ subsets from $\{C_1, \dots, C_k\}$ cover $U$.
- *(Note: for $c \ge 2$, `NP`-hardness also holds even with $\mathcal{R} = \emptyset$ by reducing from $k$-Clique: $\Lambda = \{\mathrm{edge}\}$ of arity $2$, $G_0$ a bidirected graph $G$, and $G_f$ a bidirected $K_k$.)*

**Membership in `NP` (for any fixed $c$):** Let $G_f = K_t \Longleftarrow_{\mathrm{req}} K_{t-1} \Longleftarrow_{\mathrm{req}} \cdots \Longleftarrow_{\mathrm{req}} K_0 \sqsubseteq_s G_0$ be a shortest backward derivation (from Lemma 2), with associated forward derivation $K_0 = P_0 \Rightarrow^{r_1} P_1 \Rightarrow^{r_2} \cdots \Rightarrow^{r_t} P_t$ containing $G_f$ via $\phi : G_f \hookrightarrow P_t$ and the exact matched subsets $(S_{E, p}, S_{V, p}, \psi_p)$ at each step $p \in \{1, \dots, t\}$ (so $K_p$ is derived from $K_{p-1}$ by rewriting the single edge $e_p^{\mathrm{new}} \in E_{K_{p-1}}$).

Call a step $p \in \{1, \dots, t\}$ **unary** if $|S_{E, p}| = 1$ (say $S_{E, p} = \{f_p\}$); note that the remaining steps satisfy either $|S_{E, p}| \ge 2$ (branching, strictly decreasing $|E_K|$ and $\Phi(K)$ by at least $1$) or $|S_{E, p}| = 0$ (which by condition (2) eliminates at least one isolated vertex of $\mathrm{iso}(K_p)$ as a fresh vertex of $\phi_V(V_{G_f})$).

View the derivation backwards as a forest of hyperedge-rewriting steps. Measure forward **events** relative to the fixed final embedding $\phi : G_f \hookrightarrow P_t$: for each vertex $v \in V_{G_f}$, there is a **unique** birth index $b(v) \in \{0, 1, \dots, t\}$ where $\phi_V(v)$ first enters $V_{P_{b(v)}}$ (either $b(v) = 0$ if $\phi_V(v) \in V_{K_0}$, or $b(v) = p$ if $\phi_V(v) \in \iota_{R_p}(V_{R_p} \setminus r_{p, V}(V_{L_p}))$).

Define the **tracked edge forest** $T$ directly in backward order starting from the leaves $E_{G_f} \cup \mathrm{iso}(G_f)$ (at most $\Phi(G_f)$ leaves):
  - At each step $p$ (going $t \to 1$), replace the node(s) in $S_{E, p} \cup (\mathrm{iso}(K_p) \cap (S_{V, p} \setminus \psi_{p, V}^{-1}(r_{p, V}(V_{L_p}))))$ by a single new parent node $e_p^{\mathrm{new}}$.
  - Thus $T$ is a rooted forest with at most $\Phi(G_f)$ leaves and at most $|E_{K_0}| \le \Phi(G_f)$ roots.
  - Every node of $T$ with $\ge 2$ children is a **branching node**; there are at most $\Phi(G_f) - 1$ branching nodes.
  - Mark any unary node $e_p^{\mathrm{new}}$ of $T$ where step $p$ eliminates at least one vertex $w \in S_{V, p} \setminus \psi_{p, V}^{-1}(r_{p, V}(V_{L_p}))$ that belongs to $\phi_V(V_{G_f})$ (i.e., $b(v) = p$). Since each $v \in V_{G_f}$ has a unique birth step $b(v)$, there are at most $|V_{G_f}|$ such marked unary nodes.

Consider any maximal unmarked unary chain in $T$:
$$e_a \Longrightarrow^{r_{a+1}} e_{a+1} \Longrightarrow \cdots \Longrightarrow^{r_b} e_b,$$
indexed in forward order along the chain (with $e_a$ at the top and $e_b$ at the bottom). For every step $p \in \{a+1, \dots, b\}$, the rule $r_p$ replaces $e_{p-1}$ by $R_p$ containing the single tracked child edge $e_p$, creates no vertex of $\phi_V(V_{G_f})$, and by condition (1) no vertex of $V(R_p) \setminus r_{p, V}(V_{L_p})$ touches any edge outside $\{e_p\}$. Consequently, every vertex of $V(K_p)$ outside $V(e_p)$ already belongs to $V(K_a)$, and no fresh vertex created strictly inside $(a, b)$ can escape $e_b$ into $V(K_b \setminus \{e_b\}) \cup \phi_V(V_{G_f})$. Any vertex of $V(e_{p-1})$ dropped by $e_p$ that still appears in $K_p$ outside $e_p$ stays untouched in $K_a$ and never interacts with $e_p, \dots, e_b$ again.
    Therefore, at every intermediate step $i \in \{a, a+1, \dots, b-1\}$ along the chain, define the **summary state** $(l(e_i), \pi_i)$, where:
    - $l(e_i) \in \Lambda$ is the label of $e_i$ (arity $n_i = \mathrm{ar}(l(e_i)) \le c$),
    - $\pi_i : \{1, \dots, \mathrm{ar}(l(e_a))\} \rightharpoonup \{1, \dots, n_i\}$ is the partial injection mapping slot $q$ of $e_a$ to slot $q'$ of $e_i$ iff $c(e_a)[q] = c(e_i)[q']$.
    (Because every intermediate edge $e_i$, $i < b$, is rewritten by a rule, its attachment tuple is duplicate-free, so $\pi_i$ is indeed a well-defined partial injection!)
    Suppose two distinct indices $a \le i < j < b$ share the same summary state $(l(e_i), \pi_i) = (l(e_j), \pi_j)$!
    Then $e_i$ and $e_j$ have the exact same label, the exact same duplicate-free arity $n \le c$, and for every $q \in \mathrm{dom}(\pi_i)$, $c(e_i)[\pi_i(q)] = c(e_a)[q] = c(e_j)[\pi_j(q)]$, while for every $q' \notin \mathrm{im}(\pi_i)$, both $c(e_i)[q']$ and $c(e_j)[q']$ are vertices disjoint from $V(K_a)$ (and from all edges of $K_b \setminus \{e_b\}$)!
    Hence the bijection $\sigma : V(e_j) \to V(e_i)$ sending $c(e_j)[q'] \mapsto c(e_i)[q']$ fixes every vertex of $V(e_a)$ (in fact every vertex of $V(K_a)$) appearing in $e_j$, and allows us to delete steps $i+1, \dots, j$ and execute the rule sequence $r_{j+1}, \dots, r_b$ directly on $e_i$ (via $\sigma$)!
    This strictly shortens the derivation while keeping $K_0 \sqsubseteq_s G_0$ and producing a hyperedge $e'_b$ that:
    - agrees with $e_b$ on every slot holding a vertex of $V(K_a)$ (hence on every vertex shared with $K_b \setminus \{e_b\}$ and every vertex of $\phi_V(V_{G_f})$), and
    - preserves the exact equality pattern among all remaining slots of $e_b$ (since $\sigma$ is a bijection and fresh vertices stay fresh and disjoint from $V(K_b \setminus \{e_b\})$)!
    Note also the subtlety of a chain whose **bottom** edge $e_b$ feeds a **branching** node: at $e_b$, we preserve every vertex of $V(K_a)$ AND the exact slot equality pattern of $e_b$, so replacing $e_b$ by $e'_b$ still allows the exact same branching rule $r_{b+1}$ to apply (with fresh vertices renamed bijectively)!
    *(Check one tiny detail: what if a vertex $w \notin V(K_a)$ created at step $k \in (a, i]$ was used in $K_b$ as a **non-$\phi_V(V_{G_f})$** vertex? Impossible, because in a chain no edge outside $\{e_i\}$ is created, so $w$ can only appear in $e_b$ — and our bijection $\sigma$ sends $w = c(e_j)[q']$ to the slot vertex $c(e_i)[q']$, which is also fresh and outside $V(K_a)$! What if $w$ was created at step $k \in (a, i]$ and survived to the **branching node** $r_{b+1}$ where $r_{b+1}$ copied $w$ into **two** branches of $K_{b+1}$? Again $\sigma$ maps $w$ in slot $q'$ of $e_j$ to $c(e_i)[q']$ in slot $q'$ of $e_i$, which is then copied into both branches of $K_{b+1}$ identically!)*

    Since there are at most $|\Lambda| \cdot (c + 1)^c$ possible summary states $(l, \pi)$ (at most $c$ slots in $e_a$, each mapped to $\{1, \dots, c\} \cup \{\bot\}$), every maximal unmarked unary chain in a shortest derivation has length at most $1 + |\Lambda| \cdot (c + 1)^c$.

    Calling leaves, branching nodes, and marked unary nodes *special nodes* of $T$, there are at most $\Phi(G_f)$ leaves, at most $\Phi(G_f) - 1$ branching nodes, and at most $|V_{G_f}|$ marked unary nodes, hence at most $2\Phi(G_f) + |V_{G_f}|$ non-root special nodes. Since every maximal unmarked unary chain terminates at a distinct non-root special node, the total derivation length satisfies
      $$t \le (2\Phi(G_f) + |V_{G_f}|) \cdot \bigl(1 + |\Lambda|(c + 1)^c\bigr),$$
      which is polynomial in the input size for any fixed $c$. (Any step where a vertex $v \in V_{G_f}$ is newly created as an isolated vertex terminates a leaf of $T$ directly and is counted in $\Phi(G_f)$.)

    *(Note: for every $p$, condition (1) guarantees no vertex $w \in S_{V,p} \setminus \psi_{p,V}^{-1}(r_{p,V}(V_{L_p}))$ touches any edge outside $S_{E,p}$.)*
    Observe that in a shortest derivation $T$, no fresh vertex $w \notin \phi_V(V_{G_f})$ created at step $p \in (a, b)$ can also appear in $K_b$ outside $e_b$: in backward order ($t \to 1$), $w$ would have to belong to some edge of $K_b \setminus \{e_b\}$ or to $\mathrm{iso}(K_b) \subseteq \phi_V(V_{G_f})$. The former is impossible because no edge outside the chain is created in $(a, b]$ and condition (1) forbids $w$ from touching edges of $K_p \setminus \{e_p\}$; the latter is impossible because step $p$ would then be marked. Moreover, any step $p$ inside the chain replaces only $e_{p-1}$, whose vertices in $K_a$ are already contained in $V(e_a)$, so it cannot touch any other vertex of $K_a$. Finally, a vertex $v \in \phi_V(V_{G_f})$ that is newly created at a branching node is counted among branching nodes, and one created at a unary node is counted among marked unary nodes (at most $|V_{G_f}|$ total).

    Hence a nondeterministic polynomial-time algorithm simply guesses $t \le (2\Phi(G_f) + |V_{G_f}|)(1 + |\Lambda|(c+1)^c)$, the backward sequence $G_f = K_t \Longleftarrow_{\mathrm{req}} \cdots \Longleftarrow_{\mathrm{req}} K_0$, each step witness $(r_p, S_{E,p}, S_{V,p}, \psi_p)$, and the embedding $K_0 \sqsubseteq_s G_0$, and verifies every step in polynomial time (each $K_p$ has size $O(\Phi(G_f)\cdot\max(1, c))$ by Lemma 1). Therefore the bounded-arity problem is in `NP`, and hence `NP`-complete for every fixed $c \ge 0$. $\square$

---

## 4. Verification (`verify.py`)

`verify.py` (Python 3.9+, pure integer/tuple/frozenset/dict/str arithmetic, AST-audited for zero floats, zero complex, zero `ast.Div`, zero `ast.FloorDiv`) checks:
1. **Exact hypergraph/SPO/morphism primitives** implementing Definitions 1–3, 6–7 of *RTA 2012* (including duplicate-free LHS check, injective $r_V$, undefined $r_E$, dangling edge deletion).
2. **Exact backward $\Longleftarrow_{\mathrm{req}}$ solver** implementing Lemma 1 & Lemma 2, tested exhaustively against forward BFS on small random and adversarial context-free GTS instances (covering erasing rules $|E_R| = 0$, isolated vertices, 0-ary edges, duplicate vertices in $R$, branching rules $|E_R| \ge 2$, and non-trivial boundary re-attachments), checking both exact coverability agreement and $\Phi(P) \le \Phi(K)$ / $|V_P| \le \Phi(P)\max(1, M_{\mathrm{ar}})$.
3. **`PSPACE`-hardness reduction** from bounded-space NTMs on:
   - a nondeterministic tape-checking NTM ($m=2, 3$), accepting and rejecting inputs;
   - an NTM with $q_0 = q_{\mathrm{acc}}$ (0-step accept);
   - an NTM with unreachable $q_{\mathrm{acc}}$ (reject);
   - an NTM where a transition would drop a tape cell $s_j$ (verifying $G_f$ is unreachable once $s_j$ is dropped, even when $q_{\mathrm{acc}}$ is reached!);
   - full forward BFS verification of Lemma 3 (unique anchor edges, unique $E$-edge, duplicate-freeness, exact $h_\ell^{-1}$ / fresh-vertex invariant) and exact match between coverability and NTM acceptance.
4. **Bounded-arity chain-shortening lemma (Theorem 2)** verified on random unary chains containing repeated $(l(e_i), \pi_i)$ states, confirming exact preservation of surviving boundary vertices and fresh-slot equality patterns (including duplicate attachments in $e_b$).
