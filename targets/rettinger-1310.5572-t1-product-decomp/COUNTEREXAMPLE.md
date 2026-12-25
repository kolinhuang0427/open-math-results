# Counterexample: Product Decomposition Fails on $\mathcal{T}_1$ (Theorem 4.6(1)–(4))

Recall from Rettinger and Weihrauch (2013; *LMCS* **9**(4:14):1–21, `doi:10.2168/LMCS-9(4:14)2013`, `arXiv:1310.5572`, `CC-BY-ND 2.0`):
- **Definition 3.1:** An effective topological space is a 4-tuple $\mathbf{X} = (X, \tau, \beta, \nu)$ where $(X, \tau)$ is a $T_0$ topological space and $\nu : \subseteq \Sigma^* \to \beta$ is a notation (surjective partial function) of a base $\beta$ of $\tau$. $\mathcal{T}$ is the class of all effective topological spaces.
- **Definition 3.2:** $\mathbf{X} = (X, \tau, \beta, \nu) \in \Delta\langle r, s \rangle$ iff $r \in \Sigma^\omega$ enumerates the graph of the characteristic function of $\mathrm{dom}(\nu)$ and $s \in \Sigma^\omega$ enumerates a subset $S \subseteq (\mathrm{dom}(\nu))^3$ such that
  $$\nu(u) \cap \nu(v) = \bigcup\{\nu(w) : (u, v, w) \in S\} \qquad \text{for all } u, v \in \mathrm{dom}(\nu). \tag{3.1}$$
  *(By standard convention, the empty union is $\emptyset$; in particular $\emptyset$ need not belong to $\beta$ — otherwise $\mathcal{T}_2$ below would be empty.)*
- **§2 (Realizability):** A partial function $g : \subseteq \Sigma^\omega \to \Sigma^\omega$ realizes $f : \subseteq M \to M'$ w.r.t. $(\gamma, \gamma')$ iff $f(x) \in \gamma'(g(p))$ whenever $x \in \mathrm{dom}(f) \cap \gamma(p)$.
- **Definition 4.3:**
  - $\mathbf{X}_1 \times \mathbf{X}_2 = (X_1 \times X_2, \tau, \beta, \nu)$ with $\mathrm{dom}(\nu) = \{\langle u_1, u_2 \rangle : u_1 \in \mathrm{dom}(\nu_1),\, u_2 \in \mathrm{dom}(\nu_2)\}$ and $\nu\langle u_1, u_2 \rangle = \nu_1(u_1) \times \nu_2(u_2)$.
  - $\mathbf{X}_1 \times \mathbf{X}_2 \times \cdots = (Y, \tau_Y, \beta_Y, \nu_Y)$ with $\mathrm{dom}(\nu_Y) = \{\langle u_1, \dots, u_k \rangle : k \ge 1,\, u_j \in \mathrm{dom}(\nu_j)\}$ and $\nu_Y\langle u_1, \dots, u_k \rangle = \nu_1(u_1) \times \cdots \times \nu_k(u_k) \times X_{k+1} \times \cdots$.
- **§4 (VoR p. 11):** $\mathcal{T}_1 := \{\mathbf{X} \in \mathcal{T} : X \neq \emptyset\}$ and $\mathcal{T}_2 := \{\mathbf{X} \in \mathcal{T} : X \neq \emptyset \land (\forall U \in \beta)\, U \neq \emptyset\}$.

**Theorem.** None of the four decomposition maps in Theorem 4.6:
1. $(\mathbf{X}_1 \times \mathbf{X}_2) \to \mathbf{X}_i$ ($i = 1, 2$),
2. $(i, (n, \mathbf{X}_1 \times \cdots \times \mathbf{X}_n)) \to \mathbf{X}_i$,
3. $\mathbf{X}_1 \times \mathbf{X}_2 \times \cdots \to \mathbf{X}_1$,
4. $\mathbf{X}_1 \times \mathbf{X}_2 \times \cdots \to \mathbf{X}_2 \times \mathbf{X}_3 \times \cdots$,

is $(\Delta, \Delta)$-realizable (not even by an arbitrary non-computable, discontinuous function $g : \subseteq \Sigma^\omega \to \Sigma^\omega$) when the factors are drawn from $\mathcal{T}_1$. In fact, every counterexample below uses **all factors except one in $\mathcal{T}_2$**, only **one** factor in $\mathcal{T}_1 \setminus \mathcal{T}_2$ (with a single empty base element $\emptyset$), and **bijective** notations $\nu_i$ on every factor.

*(Remark: Even if one insists on explicitly including a code $c \mapsto \emptyset$ in $\beta_1$ so that every empty intersection is witnessed by a non-empty triple $(u, v, c) \in S$ rather than an empty union, adding $c$ preserves the counterexample — see Remark at the end.)*

---

## 1. Building-Block Spaces

Fix distinct words $a := 0, b := 1 \in \Sigma^*$ and distinct words $t_0 := 0, t_1 := 1 \in \Sigma^*$. Define:
- **$\mathbf{A}_0$ (Sierpiński space, $\in \mathcal{T}_2$):**
  $$A_0 := \{0, 1\}, \quad \tau_{\mathbf{A}_0} := \{\emptyset, \{0\}, \{0, 1\}\}, \quad \beta_{\mathbf{A}_0} := \{\{0, 1\}, \{0\}\}, \quad \nu_{\mathbf{A}_0}(a) := \{0, 1\},\; \nu_{\mathbf{A}_0}(b) := \{0\},$$
  with $\mathrm{dom}(\nu_{\mathbf{A}_0}) = \{a, b\}$. It is non-empty, $T_0$ ($0 \in \{0\}$ while $1 \notin \{0\}$), $\beta_{\mathbf{A}_0}$ is a base of $\tau_{\mathbf{A}_0}$ with all elements non-empty, and $\nu_{\mathbf{A}_0}$ is a bijection. Let
  $$S_{\mathbf{A}_0} := \{(a, a, a),\, (b, b, b),\, (a, b, b),\, (b, a, b)\}.$$
- **$\mathbf{A}_1$ (discrete 2-point space, $\in \mathcal{T}_2$):**
  $$A_1 := \{0, 1\}, \quad \tau_{\mathbf{A}_1} := 2^{\{0,1\}}, \quad \beta_{\mathbf{A}_1} := \{\{0\}, \{1\}\}, \quad \nu_{\mathbf{A}_1}(a) := \{0\},\; \nu_{\mathbf{A}_1}(b) := \{1\},$$
  with $\mathrm{dom}(\nu_{\mathbf{A}_1}) = \{a, b\}$. It is non-empty, $T_0$ (discrete), $\beta_{\mathbf{A}_1}$ is a base of $\tau_{\mathbf{A}_1}$ with all elements non-empty, and $\nu_{\mathbf{A}_1}$ is a bijection. Let
  $$S_{\mathbf{A}_1} := \{(a, a, a),\, (b, b, b)\}.$$
- **$\mathbf{B}_0, \mathbf{B}_1$ (one-point spaces with $\emptyset \in \beta$, $\in \mathcal{T}_1 \setminus \mathcal{T}_2$):**
  For $j \in \{0, 1\}$, set $B_j := \{0\}$, $\tau_{\mathbf{B}_j} = \beta_{\mathbf{B}_j} := \{\emptyset, \{0\}\}$, $\mathrm{dom}(\nu_{\mathbf{B}_j}) := \{t_0, t_1\}$, with
  $$\nu_{\mathbf{B}_0}(t_0) := \{0\},\; \nu_{\mathbf{B}_0}(t_1) := \emptyset, \qquad \nu_{\mathbf{B}_1}(t_0) := \emptyset,\; \nu_{\mathbf{B}_1}(t_1) := \{0\}.$$
  Both are non-empty, $T_0$ (vacuously), $\beta_{\mathbf{B}_j}$ is a base of $\tau_{\mathbf{B}_j}$, and each $\nu_{\mathbf{B}_j}$ is a bijection.
- **$\mathbf{1}$ (one-point space, $\in \mathcal{T}_2$):**
  $X_{\mathbf{1}} := \{0\}$, $\tau_{\mathbf{1}} := \{\emptyset, \{0\}\}$, $\beta_{\mathbf{1}} := \{\{0\}\}$, $\mathrm{dom}(\nu_{\mathbf{1}}) := \{0\}$, $\nu_{\mathbf{1}}(0) := \{0\}$.

Notice the key separation lemma:

**Lemma.** *There is no sequence $p_1 = \langle r_1, s_1 \rangle \in \Sigma^\omega$ such that both $\mathbf{A}_0 \in \Delta(p_1)$ and $\mathbf{A}_1 \in \Delta(p_1)$.*

*Proof.* Suppose for contradiction $\mathbf{A}_0, \mathbf{A}_1 \in \Delta\langle r_1, s_1 \rangle$, and let $S_1 \subseteq \{a, b\}^3$ be the set enumerated by $s_1$.
- From $\mathbf{A}_0 \in \Delta\langle r_1, s_1 \rangle$: $\{0\} = \nu_{\mathbf{A}_0}(a) \cap \nu_{\mathbf{A}_0}(b) = \bigcup\{\nu_{\mathbf{A}_0}(w) : (a, b, w) \in S_1\}$. Since the union is non-empty, there exists $w^* \in \{a, b\}$ such that $(a, b, w^*) \in S_1$.
- From $\mathbf{A}_1 \in \Delta\langle r_1, s_1 \rangle$: $\emptyset = \nu_{\mathbf{A}_1}(a) \cap \nu_{\mathbf{A}_1}(b) = \bigcup\{\nu_{\mathbf{A}_1}(w) : (a, b, w) \in S_1\} \supseteq \nu_{\mathbf{A}_1}(w^*)$.

This contradicts $\nu_{\mathbf{A}_1}(a) = \{0\} \neq \emptyset$ and $\nu_{\mathbf{A}_1}(b) = \{1\} \neq \emptyset$. $\square$

---

## 2. Refutation of Theorem 4.6(1) and (2)

Set $\mathbf{X}_1^{(j)} := \mathbf{A}_j \in \mathcal{T}_2$ and $\mathbf{X}_2^{(j)} := \mathbf{B}_j \in \mathcal{T}_1$ for $j \in \{0, 1\}$.
Both products $\mathbf{P}^{(j)} := \mathbf{X}_1^{(j)} \times \mathbf{X}_2^{(j)}$ ($j = 0, 1$) have the exact same notation domain
$$D := \{\langle a, t_0 \rangle,\, \langle b, t_0 \rangle,\, \langle a, t_1 \rangle,\, \langle b, t_1 \rangle\},$$
and are distinct elements of $\mathcal{T}$ (indeed $\mathbf{P}^{(0)}$ is Sierpiński while $\mathbf{P}^{(1)}$ is discrete, so they are not even homeomorphic). Define the $6$-triple set $S \subseteq D^3$:
$$S := \{(\langle u, t_0 \rangle, \langle v, t_0 \rangle, \langle w, t_0 \rangle) : (u, v, w) \in S_{\mathbf{A}_0}\} \;\cup\; \{(\langle u, t_1 \rangle, \langle v, t_1 \rangle, \langle w, t_1 \rangle) : (u, v, w) \in S_{\mathbf{A}_1}\}.$$
Let $r \in \Sigma^\omega$ enumerate the characteristic function of $D$ and $s \in \Sigma^\omega$ enumerate $S$ (both computable), and set $p := \langle r, s \rangle$.

We verify (3.1) for all $16$ pairs $(\langle u, t_i \rangle, \langle v, t_{i'} \rangle) \in D^2$ in **both** $\mathbf{P}^{(0)}$ and $\mathbf{P}^{(1)}$:
- **$i = i' = j$:** Here $\nu_{\mathbf{B}_j}(t_j) = \{0\}$, and the triples in $S$ with first two components $(\langle u, t_j \rangle, \langle v, t_j \rangle)$ are exactly $\{(\langle u, t_j \rangle, \langle v, t_j \rangle, \langle w, t_j \rangle) : (u, v, w) \in S_{\mathbf{A}_j}\}$. Hence
  $$\bigcup\{\nu^{(j)}(z) : (\langle u, t_j \rangle, \langle v, t_j \rangle, z) \in S\} = \Big(\bigcup_{(u,v,w) \in S_{\mathbf{A}_j}} \nu_{\mathbf{A}_j}(w)\Big) \times \{0\} = (\nu_{\mathbf{A}_j}(u) \cap \nu_{\mathbf{A}_j}(v)) \times \{0\} = \nu^{(j)}\langle u, t_j \rangle \cap \nu^{(j)}\langle v, t_j \rangle.$$
  (Checking $S_{\mathbf{A}_0}$: $(a,a)\mapsto\{0,1\}$, $(b,b)\mapsto\{0\}$, $(a,b)\mapsto\{0\}$, $(b,a)\mapsto\{0\}$. Checking $S_{\mathbf{A}_1}$: $(a,a)\mapsto\{0\}$, $(b,b)\mapsto\{1\}$, $(a,b)\mapsto\emptyset$, $(b,a)\mapsto\emptyset$.)
- **$i = i' = 1 - j$:** Here $\nu_{\mathbf{B}_j}(t_{1-j}) = \emptyset$, so $\nu^{(j)}\langle u, t_{1-j} \rangle = \emptyset$ for all $u \in \{a, b\}$. Every triple in $S$ with first two components $(\langle u, t_{1-j} \rangle, \langle v, t_{1-j} \rangle)$ has third component of the form $\langle w, t_{1-j} \rangle$, whose image under $\nu^{(j)}$ is $\emptyset$. Thus LHS $= \emptyset =$ RHS.
- **$i \neq i'$:** At least one of $\nu_{\mathbf{B}_j}(t_i), \nu_{\mathbf{B}_j}(t_{i'})$ is $\emptyset$, so LHS $= \emptyset$; and $S$ contains no triple for mixed $i \neq i'$, so RHS $= \bigcup \emptyset = \emptyset$.

Therefore $\mathbf{P}^{(0)} \in \Delta(p)$ and $\mathbf{P}^{(1)} \in \Delta(p)$. Notice that product decomposition $(\mathbf{X}_1 \times \mathbf{X}_2) \to \mathbf{X}_1$ is well-defined on $\mathcal{T}_1 \times \mathcal{T}_1$ (as noted in Rettinger–Weihrauch, VoR pp. 10–11), mapping $\mathbf{P}^{(0)} \mapsto \mathbf{A}_0$ and $\mathbf{P}^{(1)} \mapsto \mathbf{A}_1$. If any function $g : \subseteq \Sigma^\omega \to \Sigma^\omega$ realized this map, then we would have both $\mathbf{A}_0 \in \Delta(g(p))$ and $\mathbf{A}_1 \in \Delta(g(p))$, contradicting the Lemma.

- **Theorem 4.6(1), $i = 2$:** Swap factors ($\mathbf{X}_1^{(j)} := \mathbf{B}_j \in \mathcal{T}_1$, $\mathbf{X}_2^{(j)} := \mathbf{A}_j \in \mathcal{T}_2$) and swap coordinates in $D$ and $S$; the exact same contradiction holds.
- **Theorem 4.6(2):** Specialize to $n = 2$ and $i = 1$ (input $i = 1$ encoded by $0 \in \mathrm{dom}(\nu_{\mathbb{N}})$, and $(2, \mathbf{P}^{(j)})$ encoded via $110p$ — i.e., $1^n 0 p$ under the representation $(\Delta \vee \Delta \vee \dots)$ of $\bigsqcup_{n \ge 1} \mathcal{T}$ from Def. 4.1(2) intended in Theorem 4.6(2)'s statement and proof, where VoR p. 11 writes $[\Delta]^+$ by slight notational abuse); any realizer yields a realizer of Theorem 4.6(1), contradiction.

---

## 3. Refutation of Theorem 4.6(3) and (4)

### Part (3): $\mathbf{X}_1 \times \mathbf{X}_2 \times \cdots \to \mathbf{X}_1$

For $j \in \{0, 1\}$, set $\mathbf{X}_1^{(j)} := \mathbf{A}_j \in \mathcal{T}_2$, $\mathbf{X}_2^{(j)} := \mathbf{B}_j \in \mathcal{T}_1$, and $\mathbf{X}_k := \mathbf{1} \in \mathcal{T}_2$ for all $k \ge 3$. Both countable products $\mathbf{Y}^{(j)}$ share the recursive notation domain
$$D_\omega := \{\langle u \rangle : u \in \{a, b\}\} \cup \{\langle u, t, \underbrace{0, \dots, 0}_{l-2} \rangle : l \ge 2,\, u \in \{a, b\},\, t \in \{t_0, t_1\}\}.$$
*(Notation: below, $0^{l-2}$ — and $0^{l-1}$ in Part (4) — inside $\langle \dots \rangle$ denotes $l - 2$ (resp. $l - 1$) separate copies of the coordinate $0 \in \mathrm{dom}(\nu_{\mathbf{1}})$, omitted when $l = 2$ (resp. $l = 1$), not a single word of repeated zeros.)*
Define the r.e. (in fact recursive) set $S_\omega \subseteq D_\omega^3$ specifying the third coordinates for each pair $(x, y) \in D_\omega^2$:
1. $x = \langle u \rangle$, $y = \langle u \rangle$ ($u \in \{a, b\}$): triple $(x, y, \langle u \rangle)$.
2. $(x, y) \in \{(\langle a \rangle, \langle b \rangle), (\langle b \rangle, \langle a \rangle)\}$: triple $(x, y, \langle b, t_0 \rangle)$.
3. $x = \langle u \rangle$ and $y = \langle v, t_i, 0^{l-2} \rangle$ (or symmetrically $x, y$ swapped), $l \ge 2$: triples $(x, y, \langle w, t_i, 0^{l-2} \rangle)$ for all $(u, v, w) \in S_{\mathbf{A}_i}$.
4. $x = \langle u, t_i, 0^{l-2} \rangle$ and $y = \langle v, t_{i'}, 0^{l'-2} \rangle$, $l, l' \ge 2$: if $i = i'$, triples $(x, y, \langle w, t_i, 0^{\max(l,l')-2} \rangle)$ for all $(u, v, w) \in S_{\mathbf{A}_i}$; if $i \neq i'$, no triples.

Verify (3.1) in both $\mathbf{Y}^{(0)}$ and $\mathbf{Y}^{(1)}$ (writing $Z := \prod_{k \ge 3} \{0\}$):
- Case 1: $\nu^{(j)}\langle u \rangle \cap \nu^{(j)}\langle u \rangle = \nu^{(j)}\langle u \rangle$. Exact.
- Case 2: In $\mathbf{Y}^{(0)}$, LHS $= (\{0,1\} \cap \{0\}) \times \{0\} \times Z = \{0\} \times \{0\} \times Z = \nu^{(0)}\langle b, t_0 \rangle =$ RHS. In $\mathbf{Y}^{(1)}$, LHS $= (\{0\} \cap \{1\}) \times \{0\} \times Z = \emptyset$, and RHS $= \nu^{(1)}\langle b, t_0 \rangle = \{1\} \times \emptyset \times Z = \emptyset$. Exact.
- Case 3: If $i = j$, $\nu_{\mathbf{B}_j}(t_j) = \{0\}$ and $S_{\mathbf{A}_j}$ gives $(\nu_{\mathbf{A}_j}(u) \cap \nu_{\mathbf{A}_j}(v)) \times \{0\} \times Z =$ LHS. If $i = 1 - j$, $\nu_{\mathbf{B}_j}(t_i) = \emptyset$, so LHS $= \emptyset$ and every output triple carries $t_i$, giving RHS $= \emptyset$. Exact.
- Case 4: If $i = i' = j$, exact by $S_{\mathbf{A}_j}$; if $i = i' = 1 - j$, LHS $= \emptyset =$ RHS (all outputs carry $t_{1-j}$); if $i \neq i'$, LHS $= \emptyset = \bigcup\emptyset =$ RHS. Exact.

Thus $\mathbf{Y}^{(0)}, \mathbf{Y}^{(1)} \in \Delta\langle r_\omega, s_\omega \rangle$. Any realizer $g$ of Theorem 4.6(3) would yield $\mathbf{A}_0, \mathbf{A}_1 \in \Delta(g\langle r_\omega, s_\omega \rangle)$, contradicting the Lemma.

### Part (4): $\mathbf{X}_1 \times \mathbf{X}_2 \times \cdots \to \mathbf{X}_2 \times \mathbf{X}_3 \times \cdots$

Swap the first two factors: $\mathbf{X}_1^{(j)} := \mathbf{B}_j \in \mathcal{T}_1$, $\mathbf{X}_2^{(j)} := \mathbf{A}_j \in \mathcal{T}_2$, $\mathbf{X}_k := \mathbf{1} \in \mathcal{T}_2$ for $k \ge 3$. Both products $\tilde{\mathbf{Y}}^{(j)}$ share
$$\tilde{D}_\omega := \{\langle t \rangle : t \in \{t_0, t_1\}\} \cup \{\langle t, u, 0^{l-2} \rangle : l \ge 2,\, t \in \{t_0, t_1\},\, u \in \{a, b\}\}.$$
Define the recursive set $\tilde{S}_\omega \subseteq \tilde{D}_\omega^3$:
1. $x = \langle t_i \rangle, y = \langle t_{i'} \rangle$: if $i = i'$, triple $(x, y, \langle t_i \rangle)$; if $i \neq i'$, no triples.
2. $x = \langle t_i \rangle, y = \langle t_{i'}, v, 0^{l'-2} \rangle$ (or symmetrically swapped), $l' \ge 2$: if $i = i'$, triple $(x, y, \langle t_i, v, 0^{l'-2} \rangle)$; if $i \neq i'$, no triples.
3. $x = \langle t_i, u, 0^{l-2} \rangle, y = \langle t_{i'}, v, 0^{l'-2} \rangle$, $l, l' \ge 2$: if $i = i'$, triples $(x, y, \langle t_i, w, 0^{\max(l,l')-2} \rangle)$ for all $(u, v, w) \in S_{\mathbf{A}_i}$; if $i \neq i'$, no triples.

In both $\tilde{\mathbf{Y}}^{(0)}$ and $\tilde{\mathbf{Y}}^{(1)}$, every pair with $i = i' = j$ evaluates cleanly via $\nu_{\mathbf{B}_j}(t_j) = \{0\}$ and $S_{\mathbf{A}_j}$, every pair with $i = i' = 1 - j$ has LHS $= \emptyset =$ RHS (since all emitted triples carry $t_{1-j}$), and every pair with $i \neq i'$ has LHS $= \emptyset = \bigcup\emptyset =$ RHS. Hence $\tilde{\mathbf{Y}}^{(0)}, \tilde{\mathbf{Y}}^{(1)} \in \Delta\langle \tilde{r}_\omega, \tilde{s}_\omega \rangle$.

Let $\mathbf{T}^{(j)} := \mathbf{A}_j \times \mathbf{1} \times \mathbf{1} \times \cdots$ ($j = 0, 1$) be the target tail products. Both share domain $D_T := \{\langle u, 0^{l-1} \rangle : l \ge 1, u \in \{a, b\}\}$, and **every** $z = \langle w, 0^{l-1} \rangle \in D_T$ has $\nu_{\mathbf{T}^{(1)}}(z) = \nu_{\mathbf{A}_1}(w) \times Z \neq \emptyset$ (since $\nu_{\mathbf{A}_1}(a) = \{0\}$ and $\nu_{\mathbf{A}_1}(b) = \{1\}$). Suppose a function $g$ realized Theorem 4.6(4), so $\mathbf{T}^{(0)}, \mathbf{T}^{(1)} \in \Delta(g\langle \tilde{r}_\omega, \tilde{s}_\omega \rangle)$ with intersection set $S_T \subseteq D_T^3$:
- From $\mathbf{T}^{(0)}$: $\nu_{\mathbf{T}^{(0)}}\langle a \rangle \cap \nu_{\mathbf{T}^{(0)}}\langle b \rangle = \{0\} \times Z \neq \emptyset$, so there exists $z^* \in D_T$ with $(\langle a \rangle, \langle b \rangle, z^*) \in S_T$.
- From $\mathbf{T}^{(1)}$: $\emptyset = \nu_{\mathbf{T}^{(1)}}\langle a \rangle \cap \nu_{\mathbf{T}^{(1)}}\langle b \rangle \supseteq \nu_{\mathbf{T}^{(1)}}(z^*) \neq \emptyset$, a contradiction. $\square$

---

## Remark (If $\emptyset \in \beta_1$ Is Explicitly Required)

Adding a third word $c := 00$ to $\mathrm{dom}(\nu_{\mathbf{A}_j})$ with $\nu_{\mathbf{A}_j}(c) := \emptyset$ (so every empty intersection is explicitly witnessed by a triple ending in $c$ instead of the empty union, and $\beta_{\mathbf{A}_j}$ is closed under finite intersections including $\emptyset$) yields the exact same refutation: extend $S_{\mathbf{A}_0}$ by pairs involving $c$ mapped to $c$, extend $S_{\mathbf{A}_1}$ similarly plus $(a,b,c), (b,a,c)$, and add the cross-triples $\{(\langle u, t_0 \rangle, \langle v, t_1 \rangle, \langle c, t_0 \rangle), (\langle v, t_1 \rangle, \langle u, t_0 \rangle, \langle c, t_0 \rangle)\}$ (still $\mathbf{P}^{(0)}, \mathbf{P}^{(1)} \in \Delta(p)$ because $\nu_{\mathbf{A}_j}(c) = \emptyset$, and in the Lemma, $w^*$ must still lie in $\{a, b\}$ since $\nu_{\mathbf{A}_0}(c) = \emptyset$, yielding the same contradiction in $\mathbf{A}_1$). (Verified in `verify.py` as well.)

---

## Verification

Running `.venv/bin/python -B -W error -u targets/rettinger-1310.5572-t1-product-decomp/verify.py` performs zero-float exact verification (exit `0`, AST-clean with no `float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `eval`, `exec`, `compile`, or `__import__`):
1. `BUILDING_BLOCKS_OK` — checks topology (incl. $\beta \subseteq \mathcal{P}(X)$, $X \in \tau$, closure under finite intersections), base, $T_0$, non-emptiness, and bijectivity for $\mathbf{A}_0, \mathbf{A}_1, \mathbf{B}_0, \mathbf{B}_1, \mathbf{1}$, plus `S_A0`/`S_A1`.
2. `PART_1_2_OK` (`triples=6 pairs=16`) — validates $S$ for both $\mathbf{P}^{(0)}$ and $\mathbf{P}^{(1)}$ (and swapped $i = 2$ coordinates) and distinct topologies (3 vs. 4 opens).
3. `SEPARATION_LEMMA_OK` — exhaustively checks all $2^2 = 4$ subsets of $\{a, b\}$ and all $2^3 = 8$ subsets of $\{a, b, c\}$ for the $(a, b)$ row.
4. `REMARK_EXPLICIT_EMPTY_OK` (`triples=36`) — validates the explicit $c \mapsto \emptyset$ variant for both $\mathbf{P}^{(0)}$ and $\mathbf{P}^{(1)}$.
5. `PART_3_COUNTABLE_OK` (`dom=14 triples=94`) & `PART_4_COUNTABLE_OK` (`dom=14 triples=80`) — validates $S_\omega$ and $\tilde{S}_\omega$ truncated to depths $l \le 4$, plus $\nu_{\mathbf{T}^{(1)}}(z) \neq \emptyset$ for all $z \in D_T$ at $l \le 4$.
6. `AST_CLEAN_OK` & `ALL_CHECKS_PASSED`.
