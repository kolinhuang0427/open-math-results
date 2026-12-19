# Disproof of Problem 6(1) and Problem 6(2) (`arXiv:1612.09343v2`)

**Theorem 1.** Let $F_1$ be the core of $\overline{C_5 \boxtimes C_5}$, let $F := K_6 \sqcup F_1$ be the disjoint union of $K_6$ and $F_1$, and let $G := \overline{F} = \overline{K_6} \bowtie \overline{F_1}$ (the graph join, adding all edges between $\overline{K_6}$ and $\overline{F_1}$). Then:
1. $G$ is a finite, simple, loopless, connected graph with $|E(G)| \ge 36 \ge 1$;
2. $\overline{G} = F$ is a core;
3. $\Theta(G) = \vartheta(G) = 6 < \frac{25}{4} = \overline{\chi}_f(G)$, so $G$ is not information-equivalent to $\overline{K_s}$ for any integer $s$;
4. For every edge $e \in E(G)$, either $\mathrm{Ir}((G \setminus e)/\overline{K_2}) = \mathrm{Ir}(G/\overline{K_2})$ or $\mathrm{Ir}(\overline{K_2}/(G \setminus e)) = \mathrm{Ir}(\overline{K_2}/G)$. Hence $G$ is **not** information-critical.

This answers both **Problem 6(1)** and **Problem 6(2)** of Wang–Shayevitz (`arXiv:1612.09343v2`, §8, L1626–1632) in the **negative**.

*(We also record Proposition 2 below: the explicit 25-vertex graph $G_0 = \overline{K_4 \sqcup KG(7,2)}$ has a core complement and satisfies $G_0 \setminus e \equiv_{\mathrm{info}} G_0 \equiv_{\mathrm{info}} \overline{K_4}$ for every edge $e \in E(G_0)$, so it is neither source-critical nor channel-critical with respect to any graph.)*

---

## 1. Two Short Lemmas on the Lovász Theta Function

Recall the primal SDP formulation of the Lovász theta function (Lovász 1979, Theorem 4) for a finite nonempty simple graph $H$:
$$\vartheta(H) = \max\bigl\{\langle J, X \rangle : X \succeq 0,\; \mathrm{Tr}(X) = 1,\; X_{ij} = 0 \text{ for all } ij \in E(H)\bigr\},$$
where $J = \mathbf{1}\mathbf{1}^T$ is the all-ones matrix. Note $\vartheta(H) \ge 1$ for every nonempty graph $H$ (taking $X = E_{vv}$).

**Lemma 1 (Join).** For any two nonempty graphs $A$ and $B$, $\vartheta(A \bowtie B) = \max\{\vartheta(A), \vartheta(B)\}$.

*Proof.* Every feasible matrix for $A$ (resp. $B$) pads with zero rows/columns to a feasible matrix for $A \bowtie B$, giving $\vartheta(A \bowtie B) \ge \max\{\vartheta(A), \vartheta(B)\}$. Conversely, if $X$ is feasible for $A \bowtie B$, then $X_{ab} = 0$ for all $a \in V(A)$ and $b \in V(B)$, so $X = \mathrm{diag}(X_A, X_B)$ with $X_A, X_B \succeq 0$. Set $s := \mathrm{Tr}(X_A) \in [0, 1]$, so $\mathrm{Tr}(X_B) = 1 - s$. Note $\langle J_A, X_A \rangle \le s\,\vartheta(A)$ (trivially $0 = 0$ if $s = 0$, and by feasibility of $X_A/s$ if $s > 0$), and similarly $\langle J_B, X_B \rangle \le (1 - s)\,\vartheta(B)$. Thus
$$\langle J, X \rangle = \langle J_A, X_A \rangle + \langle J_B, X_B \rangle \le s\,\vartheta(A) + (1 - s)\,\vartheta(B) \le \max\{\vartheta(A), \vartheta(B)\}. \qquad \square$$

**Lemma 2 (Single-edge deletion).** For any graph $H$ and any edge $e = (u, v) \in E(H)$,
$$\vartheta(H \setminus e) \le \vartheta(H) + 1.$$

*Proof.* Let $X$ be feasible for $H \setminus e$, and partition $X$ by separating vertex $u$ from $V(H) \setminus \{u\}$:
$$X = \begin{pmatrix} t & b^T \\ b & Y \end{pmatrix} \succeq 0,$$
where $t = X_{uu} \in [0, 1]$ and $\mathrm{Tr}(Y) = 1 - t$. Note $Y$ vanishes on all edges of $H - u$, so (as in Lemma 1, treating $t = 1$ trivially since $Y = 0$) $\mathbf{1}^T Y \mathbf{1} = \langle J, Y \rangle \le (1 - t)\,\vartheta(H - u) \le (1 - t)\,\vartheta(H)$ (padding a feasible matrix for $H - u$ with a zero row/column gives one for $H$). Writing $M := \vartheta(H) \ge 1$ and noting that
$$\begin{pmatrix} 1 & 0 \\ 0 & \mathbf{1}^T \end{pmatrix} \begin{pmatrix} t & b^T \\ b & Y \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & \mathbf{1} \end{pmatrix} = \begin{pmatrix} t & b^T \mathbf{1} \\ \mathbf{1}^T b & \mathbf{1}^T Y \mathbf{1} \end{pmatrix} \succeq 0,$$
we have $b^T \mathbf{1} \le \sqrt{t\,(\mathbf{1}^T Y \mathbf{1})} \le \sqrt{t(1 - t)M}$. Therefore, by Cauchy–Schwarz,
$$\langle J, X \rangle = t + 2 b^T \mathbf{1} + \mathbf{1}^T Y \mathbf{1} \le \bigl(\sqrt{t} + \sqrt{(1 - t)M}\bigr)^2 \le (1 + M)(t + (1 - t)) = \vartheta(H) + 1. \qquad \square$$

---

## 2. Proof of Theorem 1

### Step 1: Invariants of $F_1$ and $\overline{F_1}$
For $C_5$, Lovász (1979) proved $\alpha(C_5) = 2$, $\Theta(C_5) = \vartheta(C_5) = \sqrt{5}$, and $\overline{\chi}_f(C_5) = \frac{5}{2}$ (witnessed by the $5$ edges of $C_5$, each vertex in $2$). By multiplicativity of $\vartheta$ and $\overline{\chi}_f$ under the strong product $\boxtimes$ (and $\alpha(C_5 \boxtimes C_5) = 5$, witnessed by $\{(i, 2i \bmod 5) : i \in \mathbb{Z}_5\}$):
$$\alpha(C_5 \boxtimes C_5) = \Theta(C_5 \boxtimes C_5) = \vartheta(C_5 \boxtimes C_5) = 5, \qquad \overline{\chi}_f(C_5 \boxtimes C_5) = \chi_f(\overline{C_5 \boxtimes C_5}) = \frac{25}{4}.$$
Explicitly, $\overline{C_5 \boxtimes C_5}$ admits a $(25 : 4)$-colouring with colour set $\mathbb{Z}_5^2$: assign each vertex $(i, j) \in \mathbb{Z}_5^2$ the $4$-element set
$$C_0(i, j) := \bigl\{(i', j') \in \mathbb{Z}_5^2 : i' \in \{i, i - 1\},\; j' \in \{j, j - 1\}\bigr\} \pmod 5.$$
Indeed, each colour class $(i', j')$ is $\{i', i'+1\} \times \{j', j'+1\}$, a $4$-clique in $C_5 \boxtimes C_5$ and hence an independent set in $\overline{C_5 \boxtimes C_5}$, and every vertex receives exactly $4$ colours.

Now let $F_1$ be the core of $\overline{C_5 \boxtimes C_5}$. Then $F_1$ is a core (and is a retract of $\overline{C_5 \boxtimes C_5}$), with homomorphisms $\phi : F_1 \to \overline{C_5 \boxtimes C_5}$ and $\psi : \overline{C_5 \boxtimes C_5} \to F_1$.
- **Connectedness and nonemptiness:** $\overline{C_5 \boxtimes C_5}$ is connected (it is $16$-regular on $25$ vertices; any two vertices have at least $16 + 16 - 25 = 7 \ge 1$ common neighbors). As a retract of a connected nonempty graph, $F_1$ is connected and nonempty. (In fact $|V(F_1)| \ge \chi(F_1) \ge \lceil 25/4 \rceil = 7$.)
- **Exact invariants:** By `1612.09343v2` (Proposition at L1014-1016, since $\overline{G_1} \leftrightarrow \overline{G_2}$ implies identical spectra and $\Theta, \vartheta, \overline{\chi}_f$ are invariant under information equivalence),
  $$\Theta(\overline{F_1}) = \vartheta(\overline{F_1}) = 5 \qquad \text{and} \qquad \chi_f(F_1) = \overline{\chi}_f(\overline{F_1}) = \frac{25}{4}.$$
  *(Equivalently, $\chi_f(F_1) = \frac{25}{4}$ directly by pulling back colourings along $\phi$ and $\psi$, and $\omega(F_1) \le \vartheta(\overline{F_1}) \le \vartheta(C_5 \boxtimes C_5) = 5$ since $\phi : F_1 \to \overline{C_5 \boxtimes C_5}$ pulls back any orthonormal representation of $C_5 \boxtimes C_5$ to one of $\overline{F_1}$!)*
  Moreover, pulling back $C_0$ along $\phi$ yields an explicit **$(25 : 4)$-colouring** $C(v) := C_0(\phi(v)) \subseteq \mathbb{Z}_5^2$ of $F_1$ (each vertex receives $4$ colours, and $vw \in E(F_1) \implies C(v) \cap C(w) = \emptyset$).

### Step 2: $G$ has $\ge 36$ edges, $\overline{G} = F$ is a core, and $G \not\equiv_{\mathrm{info}} \overline{K_s}$
Set $F := K_6 \sqcup F_1$ and $G := \overline{F} = \overline{K_6} \bowtie \overline{F_1}$.
- Since $|V(F_1)| \ge 7$ and $G$ contains all edges between $\overline{K_6}$ and $\overline{F_1}$, $G$ is connected, simple, loopless, and has $|E(G)| \ge 6 \cdot 7 = 42 \ge 36$ edges.
- **$\overline{G} = F$ is a core:** Let $\eta : F \to F$ be any endomorphism.
  - Since $K_6$ is connected, $\eta(K_6)$ lies in either $K_6$ or $F_1$. It cannot lie in $F_1$ because $\omega(F_1) \le \alpha(\overline{F_1}) \le \vartheta(\overline{F_1}) = 5 < 6 = \omega(K_6)$. Thus $\eta(K_6) \subseteq K_6$, and because $K_6$ is complete, $\eta|_{K_6}$ is a bijection onto $K_6$.
  - Since $F_1$ is connected, $\eta(F_1)$ lies in either $K_6$ or $F_1$. It cannot lie in $K_6$ because $\chi(F_1) \ge \chi_f(F_1) = \frac{25}{4} > 6 = \chi(K_6)$. Thus $\eta(F_1) \subseteq F_1$, and because $F_1$ is a core, $\eta|_{F_1}$ is a bijection onto $F_1$.
  - Hence $\eta$ is a bijection on $V(F)$, proving that $F$ is a core.
- **$G$ is not information-equivalent to $\overline{K_s}$ for any integer $s$:** Using Lemma 1 and $\Theta(\overline{K_6}) = \vartheta(\overline{K_6}) = 6$,
  $$6 = \alpha(\overline{K_6}) \le \alpha(G) \le \Theta(G) \le \vartheta(G) = \max\{\vartheta(\overline{K_6}), \vartheta(\overline{F_1})\} = \max\{6, 5\} = 6,$$
  so $\Theta(G) = \vartheta(G) = 6$. Meanwhile, for a disjoint union,
  $$\overline{\chi}_f(G) = \chi_f(K_6 \sqcup F_1) = \max\{\chi_f(K_6), \chi_f(F_1)\} = \max\!\left\{6, \tfrac{25}{4}\right\} = \frac{25}{4}.$$
  If $G \equiv_{\mathrm{info}} \overline{K_s}$ for some integer $s$, then $\Theta(G) = \Theta(\overline{K_s}) = s$ and $\overline{\chi}_f(G) = \overline{\chi}_f(\overline{K_s}) = s$, contradicting $6 < \frac{25}{4}$.

### Step 3: No edge of $G$ is information-critical
Recall that $\overline{K_2}$ is the complement of the core $K_2$, so by Propositions `prop:cap` and `prop:chif` of `1612.09343v2`,
$$\mathrm{Ir}(H/\overline{K_2}) = \log\Theta(H) \qquad \text{and} \qquad \mathrm{Ir}(\overline{K_2}/H) = \frac{1}{\log\overline{\chi}_f(H)}$$
appear as coordinates of $\sigma_C(H)$ and $\sigma_S(H)$, respectively. Let $e \in E(G)$ be arbitrary (equivalently, $e$ is a non-edge of $F = K_6 \sqcup F_1$). Since $K_6$ is complete, there are only two cases:

- **Case 1: $e \in E(\overline{F_1})$.** Then $G \setminus e = \overline{K_6} \bowtie (\overline{F_1} \setminus e)$. By Lemmas 1 and 2,
  $$6 = \alpha(G) \le \Theta(G \setminus e) \le \vartheta(G \setminus e) = \max\bigl\{\vartheta(\overline{K_6}),\, \vartheta(\overline{F_1} \setminus e)\bigr\} \le \max\{6,\, 5 + 1\} = 6.$$
  Hence $\Theta(G \setminus e) = 6 = \Theta(G)$, so $\mathrm{Ir}((G \setminus e)/\overline{K_2}) = \log 6 = \mathrm{Ir}(G/\overline{K_2})$. Thus $\sigma_C(G \setminus e) > \sigma_C(G)$ fails.

- **Case 2: $e = (u, v)$ joins $u \in V(\overline{K_6})$ to $v \in V(\overline{F_1})$.** In the complement, $\overline{G \setminus e} = F + e$ adds the single edge $uv$ between $K_6$ and $F_1$. Label $V(K_6) = \{u, x_1, x_2, x_3, x_4, x_5\}$, and recall the $(25 : 4)$-colouring $C : V(F_1) \to \binom{\mathbb{Z}_5^2}{4}$ from Step 1. Extend $C$ to $F + e$ as follows:
  - Since $|\mathbb{Z}_5^2 \setminus C(v)| = 25 - 4 = 21 \ge 4$, choose any $4$-element subset $C(u) \subseteq \mathbb{Z}_5^2 \setminus C(v)$.
  - Since $|\mathbb{Z}_5^2 \setminus C(u)| = 25 - 4 = 21 \ge 20 = 5 \cdot 4$, choose five pairwise disjoint $4$-element subsets $C(x_1), \dots, C(x_5) \subseteq \mathbb{Z}_5^2 \setminus C(u)$.
  This is a valid $(25 : 4)$-colouring of $F + e$: every vertex receives $4$ colours, edges inside $F_1$ have disjoint colour sets, $C(u), C(x_1), \dots, C(x_5)$ are pairwise disjoint (covering all edges of $K_6$), and $C(u) \cap C(v) = \emptyset$ (covering $e = uv$). Therefore
  $$\frac{25}{4} = \overline{\chi}_f(G) \le \overline{\chi}_f(G \setminus e) = \chi_f(F + e) \le \frac{25}{4},$$
  so $\overline{\chi}_f(G \setminus e) = \frac{25}{4} = \overline{\chi}_f(G)$ and $\mathrm{Ir}(\overline{K_2}/(G \setminus e)) = 1/\log(25/4) = \mathrm{Ir}(\overline{K_2}/G)$. Thus $\sigma_S(G \setminus e) < \sigma_S(G)$ fails.

In both cases, $e$ fails the definition of information-criticality. Hence $G$ is not information-critical, completing the proof of Theorem 1. $\blacksquare$

---

## 3. Proposition 2 (Elementary 25-Vertex Counterexample to Problem 6(1))

For Problem 6(1) alone, an even simpler explicit counterexample is $G_0 := \overline{F_0}$ where $F_0 := K_4 \sqcup KG(7, 2)$ ($4 + \binom{7}{2} = 25$ vertices; $|E(G_0)| = \binom{25}{2} - 6 - 105 = 189$).

*Proof.*
1. **$F_0$ is a core:** Both $K_4$ and $KG(7, 2)$ are connected cores (Kneser graphs $KG(n, r)$ with $n \ge 2r + 1$ are cores; cf. `1612.09343v2` L193, Godsil–Royle Lemma 6.13.1). Moreover, $\omega(KG(7, 2)) = \lfloor 7/2 \rfloor = 3 < 4 = \omega(K_4)$ so $K_4 \not\to KG(7, 2)$, and $\chi(KG(7, 2)) = 7 - 4 + 2 = 5 > 4 = \chi(K_4)$ (Lovász 1978) so $KG(7, 2) \not\to K_4$. Hence every endomorphism of $F_0$ restricts to bijections on $K_4$ and $KG(7, 2)$.
2. **$\chi_f(F_0 + e) \le 4$ for every non-edge $e$ of $F_0$:** Write $S_i = \{A \in \binom{[7]}{2} : i \in A\}$ for the seven star independent sets of $KG(7, 2)$.
   - *Case 1: $e = (\{a,b\}, \{a,c\})$ inside $KG(7, 2)$ ($a,b,c \in [7]$ distinct).* Assign weight $\frac{1}{2}$ to each of the $8$ independent sets $\{S_i : i \in [7] \setminus \{a\}\} \cup \{S_a \setminus \{\{a,b\}\},\, S_a \setminus \{\{a,c\}\}\}$ (total weight $4$; every vertex $\{p, q\}$ is covered with weight $\ge 1$; $\{a,b\}$ and $\{a,c\}$ never appear together). On $K_4$, assign $4$ singleton colours of weight $1$ paired with pairs of these sets (e.g., assign each vertex of $K_4$ to two of the $8$ sets, disjointly).
   - *Case 2: $e = (u, \{a, b\})$ between $u \in K_4 = \{u, x, y, z\}$ and $\{a, b\} \in V(KG(7, 2))$.* Let $[7] \setminus \{a, b\} = \{c_1, \dots, c_5\}$. Assign weight $\frac{1}{2}$ to each of the $8$ independent sets $S_a \cup \{x\},\, S_b \cup \{x\},\, S_{c_1} \cup \{y\},\, S_{c_2} \cup \{y\},\, S_{c_3} \cup \{z\},\, S_{c_4} \cup \{z\},\, S_{c_5} \cup \{u\},\, \{u\}$ (total weight $4$; every vertex of $F_0$ has weight $\ge 1$; $\{a,b\} \in S_a \cup S_b$ never meets $u$).
3. **Complete non-criticality:** For every $e \in E(G_0)$,
   $$4 = \alpha(\overline{K_4}) \le \alpha(G_0) \le \Theta(G_0 \setminus e) \le \overline{\chi}_f(G_0 \setminus e) = \chi_f(F_0 + e) \le 4.$$
   Since $\alpha(H) \ge 4$ gives $\mathrm{Ir}(H/\overline{K_4}) \ge 1$ and $\overline{\chi}_f(H) \le 4$ gives $\mathrm{Ir}(\overline{K_4}/H) \ge \mathrm{Ir}(\overline{K_4}/\overline{K_2})\mathrm{Ir}(\overline{K_2}/H) = \log 4 / \log 4 = 1$, both $G_0$ and $G_0 \setminus e$ satisfy $G_0 \setminus e \equiv_{\mathrm{info}} G_0 \equiv_{\mathrm{info}} \overline{K_4}$ for **every** $e \in E(G_0)$. Hence $G_0$ is neither source-critical nor channel-critical with respect to any graph (and in particular not information-critical). $\square$
