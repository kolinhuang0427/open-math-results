# Disproof of Item (1) of the Admissibility Analogue of Proposition 4.5 for $D_S$

- **Target:** [TARGET.md](TARGET.md)
- **Paper:** Hideki Tsuiki and Yasuyuki Tsukamoto, *Domain Representations Induced by Dyadic Subbases*, *Logical Methods in Computer Science* **11**(1:17):1–19 (2015), `doi:10.2168/LMCS-11(1:17)2015`, `arXiv:1401.1393` (source file `0revise6.tex`).
- **Outcome:** **FALSE (refutation of Item (1)).** Even when $S$ is an *independent* (hence *proper*) dyadic subbase of a second-countable Hausdorff space $X$, the domain representation $(D_S, \widetilde{X}, \varphi_S^{-1})$ need not be admissible. The counterexample is the paper's own Example 5.6 (`exampleA`).
- **Scope:** Item (2) of Proposition 4.5—whether $(D_S, \uparrow\widetilde{X}, \rho_S)$ is admissible for every proper dyadic subbase $S$ of a *regular* space $X$—is not settled here and remains open.

---

## 1. Exact Statement and Definitions

In Section 4 of the paper (`0revise6.tex:L1037–1070`, *LMCS* VoR p. 11), Proposition 4.5 (`p:admDS`) states:

1. If $S$ is a dyadic subbase of a space $X$, then the domain representation $(\widehat{D}_S, \widetilde{X}, \varphi_S^{-1})$ is admissible.
2. If $S$ is a proper dyadic subbase of a regular space $X$, then the domain representation $(\widehat{D}_S, \uparrow\widetilde{X}, \rho_S)$ is admissible.

Immediately afterwards (`0revise6.tex:L1068–1070`, VoR p. 11), the paper leaves open:

> As Example 4.6 [`e:2`] shows, $D_S$ is not bounded complete in general. It is left open whether the results corresponding to Proposition 4.5 [`p:admDS`] hold for $D_S$.

We recall the exact definitions used below (throughout the paper, "space" means second-countable Hausdorff space):

- **$\mathbb{T}^\omega$ and $\mathbb{T}^*$** (`0revise6.tex:L227–256`, VoR p. 3 / `L349` for $K(\mathbb{T}^\omega) = \mathbb{T}^*$): Let $\mathbb{T} = \{0, 1, \bot\}$ ordered by $\bot \sqsubseteq 0$ and $\bot \sqsubseteq 1$, and equip $\mathbb{T}^\omega$ with the product order $\sqsubseteq$. The compact elements are $K(\mathbb{T}^\omega) = \mathbb{T}^*$, the sequences with finite domain $\mathrm{dom}(p) = \{k \in \mathbb{N} : p(k) \neq \bot\}$. We write $p|_n \in \mathbb{T}^*$ for the prefix agreeing with $p$ on $\{0, \dots, n-1\}$ and equal to $\bot$ on all indices $\ge n$, and $\sqcup$ for least upper bounds. Clearly $\mathbb{T}^\omega$ is a domain ($\omega$-algebraic pointed dcpo) with the Scott topology.
- **Dyadic subbase, proper, independent** (`0revise6.tex:L439–651`): A dyadic subbase $S = \{S_{n, a} : n \in \mathbb{N},\, a \in \{0, 1\}\}$ of $X$ is a subbase consisting of regular open sets such that $S_{n, 1} = \mathrm{ext}_X(S_{n, 0})$ (equivalently, $S_{n, 0} = \mathrm{ext}_X(S_{n, 1})$) for each $n \in \mathbb{N}$. Write $S_{n, \bot} = X \setminus (S_{n, 0} \cup S_{n, 1}) = \partial S_{n, 0} = \partial S_{n, 1}$, and $S(e) = \bigcap_{k \in \mathrm{dom}(e)} S_{k, e(k)}$ for $e \in \mathbb{T}^*$. The embedding $\varphi_S : X \to \mathbb{T}^\omega$ maps $x$ to the sequence with $\varphi_S(x)(n) = c \in \mathbb{T}$ iff $x \in S_{n, c}$, and $\widetilde{X} = \varphi_S(X)$. $S$ is *proper* if $\mathrm{cl}_X S(e) = \bigcap_{k \in \mathrm{dom}(e)} \mathrm{cl}_X S_{k, e(k)}$ for all $e \in \mathbb{T}^*$, and *independent* if $S(e) \neq \emptyset$ for all $e \in \mathbb{T}^*$. Every independent subbase is proper (Proposition 2.7, `ppp1`, VoR p. 7).
- **Gray subbase $G$ on $\mathbb{I} = [0, 1]$** (Example 2.2, `e-1`, `0revise6.tex:L503–528`): Let $X_0 = [0, 1/2)$, $X_1 = (1/2, 1]$, and define the tent map $t : \mathbb{I} \to \mathbb{I}$ by $t(x) = 2x$ for $x \in [0, 1/2]$ and $t(x) = 2(1 - x)$ for $x \in [1/2, 1]$. Set $G_{n, a} = \{x \in \mathbb{I} : t^n(x) \in X_a\}$ for $n \in \mathbb{N}$ and $a \in \{0, 1\}$. Then $G$ is an independent subbase of $\mathbb{I}$ with $\varphi_G(x) \in \{0, 1\}^\omega$ whenever $x$ is not a dyadic rational in $(0, 1)$.
- **$K_S$, $D_S$, and Lemma 4.7(1)** (`0revise6.tex:L932–943`, `L1114–1120`, VoR p. 11): Set $K_S = \{p|_n : p \in \widetilde{X},\, n \in \mathbb{N}\} \subseteq \mathbb{T}^*$ and $D_S = \mathrm{Idl}(K_S)$, ordered by inclusion. Identifying each ideal $I \in \mathrm{Idl}(K_S)$ with $\iota(I) = \bigsqcup I \in \mathbb{T}^\omega$ embeds $D_S$ as a subset of $\mathbb{T}^\omega$ containing $\widetilde{X}$:
  - *Injectivity:* Every $e \in K_S$ is compact in $\mathbb{T}^\omega$, so for $I \in \mathrm{Idl}(K_S)$ and $e \in K_S$, $e \sqsubseteq \bigsqcup I$ implies $e \in \downarrow I = I$; thus $I = \{e \in K_S : e \sqsubseteq \bigsqcup I\}$.
  - *Order-embedding and directed suprema:* It follows immediately that $I_1 \subseteq I_2 \iff \bigsqcup I_1 \sqsubseteq \bigsqcup I_2$. Moreover, for any directed family $(I_j)_{j \in J}$ in $\mathrm{Idl}(K_S)$, its supremum in $\mathrm{Idl}(K_S)$ is $I = \bigcup_{j \in J} I_j$, and $\bigsqcup (\bigcup_{j \in J} I_j) = \bigsqcup_{j \in J} (\bigsqcup I_j)$ in $\mathbb{T}^\omega$. Hence $\iota$ preserves all directed suprema, so coordinate projections $p \mapsto p(i)$ (with respect to the product order on $\mathbb{T}^\omega$) are Scott-continuous on $D_S$.
  - *Lemma 4.7(1) (`lemmale`, `0revise6.tex:L1114–1120`):* For every $p \in D_S$ and every $n \in \mathbb{N}$, $p|_n \in K_S$.
- **Admissibility** (`0revise6.tex:L420–425`, VoR p. 4): A domain representation $(D, D^R, \mu)$ of $X$ (where $D^R \subseteq D$ and $\mu : D^R \to X$ is a quotient map) is *admissible* if for every domain $E$, every dense subset $E^R \subseteq E$ (in the Scott topology on $E$), and every continuous function $\nu : E^R \to X$, there exists a *(total)* Scott-continuous function $\phi : E \to D$ such that $\nu(x) = \mu(\phi(x))$ for all $x \in E^R$. (In particular, $\phi(x) \in \mathrm{dom}(\mu) = D^R$ for every $x \in E^R$.)

---

## 2. Counterexample: Example 5.6 (`exampleA`)

We use the space $A$ and subbase $S^A$ of Example 5.6 (`0revise6.tex:L1239–1261`, VoR p. 13; on VoR p. 14, `0revise6.tex:L1397–1402`, the authors note $\varphi_{S^A}(A) \subseteq \min(L(D_{S^A}))$ but do not observe the failure of admissibility).

Let $P \subseteq \mathbb{I} = [0, 1]$ be the set of dyadic irrational numbers in $\mathbb{I}$ (i.e., numbers not of the form $k / 2^r$ with $k, r \in \mathbb{N}$), and let $\mathbb{N}^+ = \{1, 2, 3, \dots\}$. Set $A = P \cup \mathbb{N}^+$. For each $m \in \mathbb{N}^+$, define the finite set of odd dyadic rationals
$$O_m = \{k / 2^m : k \text{ odd},\, 0 < k < 2^m\}.$$
Equip $A$ with the topology specified by the neighbourhood bases:
- at $x \in P$: $\{U \cap P : U \text{ a Euclidean neighbourhood of } x \text{ in } \mathbb{I}\}$;
- at $m \in \mathbb{N}^+$: $\{\{m\} \cup (U \cap P) : U \text{ a Euclidean neighbourhood of } O_m \text{ in } \mathbb{I}\}$.

For each $n \in \mathbb{N}$ and $a \in \{0, 1\}$, define (renaming the bound variable $n$ in `0revise6.tex:L1255–1256` to $m$ to avoid variable capture):
$$S^A_{n, a} = (G_{n, a} \cap P) \cup \{m \in \mathbb{N}^+ : O_m \subseteq G_{n, a}\}.$$

### Lemma 1 (Properties of $A$ and $S^A$)

1. $A$ is a second-countable Hausdorff space.
2. $S^A$ is an independent (hence proper) dyadic subbase of $A$.
3. $\varphi_{S^A}(x) = \varphi_G(x) \in \{0, 1\}^\omega$ for every $x \in P$, and $\varphi_{S^A}(m) = \bot^m 1 0^\omega$ for every $m \in \mathbb{N}^+$.

*Proof.*
**(1)** Distinct points $x, y \in P$ are separated by disjoint Euclidean open neighbourhoods in $\mathbb{I}$. Since the finite sets $O_m$ ($m \in \mathbb{N}^+$) consist of dyadic rationals, they are pairwise disjoint and disjoint from $P$; hence any $x \in P$ and $m \in \mathbb{N}^+$, as well as any distinct $m, m' \in \mathbb{N}^+$, are separated by disjoint Euclidean open neighbourhoods of their corresponding points/sets in $\mathbb{I}$. Taking a countable base of $P$ together with $\{\{m\} \cup (U_{m, q} \cap P) : m \in \mathbb{N}^+,\, q \in \mathbb{Q}_{>0}\}$, where $U_{m, q} = \{x \in \mathbb{I} : \mathrm{dist}(x, O_m) < q\}$, yields a countable base of $A$.

**(2)** First, each $S^A_{n, a}$ is open in $A$: if $x \in G_{n, a} \cap P$, then $G_{n, a} \cap P$ is an open neighbourhood of $x$ inside $S^A_{n, a}$; if $m \in \mathbb{N}^+$ satisfies $O_m \subseteq G_{n, a}$, then since $G_{n, a}$ is open in $\mathbb{I}$, $\{m\} \cup (G_{n, a} \cap P)$ is a neighbourhood of $m$ contained in $S^A_{n, a}$.

Next, we compute $\mathrm{cl}_A(S^A_{n, 0})$. For $x \in P$, $x \in \mathrm{cl}_A(S^A_{n, 0}) \iff x \in \mathrm{cl}_{\mathbb{I}}(G_{n, 0})$ (since $P$ is dense in $\mathbb{I}$ and $G_{n, 0}$ is open in $\mathbb{I}$). For $m \in \mathbb{N}^+$, every basic neighbourhood $\{m\} \cup (U \cap P)$ meets $G_{n, 0} \cap P$ iff $O_m \cap \mathrm{cl}_{\mathbb{I}}(G_{n, 0}) \neq \emptyset$. Since $G$ is a dyadic subbase of $\mathbb{I}$, we have $\mathbb{I} \setminus \mathrm{cl}_{\mathbb{I}}(G_{n, 0}) = G_{n, 1}$ (and symmetrically $\mathbb{I} \setminus \mathrm{cl}_{\mathbb{I}}(G_{n, 1}) = G_{n, 0}$). Therefore:
$$\mathrm{ext}_A(S^A_{n, 0}) = A \setminus \mathrm{cl}_A(S^A_{n, 0}) = (G_{n, 1} \cap P) \cup \{m \in \mathbb{N}^+ : O_m \subseteq G_{n, 1}\} = S^A_{n, 1},$$
and symmetrically $\mathrm{ext}_A(S^A_{n, 1}) = S^A_{n, 0}$. Thus $S^A_{n, 0}$ and $S^A_{n, 1}$ are regular open and mutual exteriors.

We verify the subbase property. Recall by induction on $n \in \mathbb{N}$ that $t^n$ maps each dyadic interval $[j / 2^n, (j+1) / 2^n]$ ($0 \le j < 2^n$) affinely onto $\mathbb{I}$ with slope $+2^n$ (if $j$ is even) or $-2^n$ (if $j$ is odd); in particular, $t^n(z) = 2^n z$ for $z \in [0, 2^{-n}]$, and for each $m \ge 1$, the preimages of $1$ under $t^m$ are precisely $O_m$ (with $t^m$ affine of slope $\pm 2^m$ on each side of every point of $O_m$ down to $0$ at $\{2j / 2^m : 0 \le j \le 2^{m-1}\}$), while $t^{m-1}(k / 2^m) = 1/2$ for every odd $k$ with $0 < k < 2^m$, and $t^n(k / 2^m) = 0$ for all $n > m$ and all $k / 2^m \in O_m$.

- *Verify value of $\varphi_{S^A}$ (needed for both subbase and part (3)):* For $x \in P$, $x \in S^A_{n, a} \iff x \in G_{n, a}$, so $\varphi_{S^A}(x) = \varphi_G(x) \in \{0, 1\}^\omega$ (since $x$ is not a dyadic rational in $(0, 1)$). For $m \in \mathbb{N}^+$:
  - At $n = m$: $t^m(O_m) = \{1\} \subseteq X_1$, so $m \in S^A_{m, 1}$ and $\varphi_{S^A}(m)(m) = 1$.
  - At $n > m$: $t^n(O_m) = \{0\} \subseteq X_0$, so $m \in S^A_{n, 0}$ and $\varphi_{S^A}(m)(n) = 0$.
  - At $n = m - 1$: $t^{m-1}(O_m) = \{1/2\} \subseteq G_{m-1, \bot}$, so $m \in S^A_{m-1, \bot}$ (i.e., $m + 1 \in S^A_{m, \bot}$ for all $m \in \mathbb{N}$) and $\varphi_{S^A}(m)(m - 1) = \bot$.
  - At $0 \le n \le m - 2$: let $k_0 = 1$ and $k_1 = 2^{m-n} - 1$. Both are odd with $0 < k_0 < k_1 < 2^m$, so $k_0 / 2^m, k_1 / 2^m \in O_m$. Since both lie in $[0, 2^{-n}]$ where $t^n(z) = 2^n z$, we obtain $t^n(k_0 / 2^m) = 2^{n-m} \in (0, 1/2) \subseteq X_0$ and $t^n(k_1 / 2^m) = 1 - 2^{n-m} \in (1/2, 1] \subseteq X_1$. Thus $O_m \not\subseteq G_{n, 0}$ and $O_m \not\subseteq G_{n, 1}$, so $m \in S^A_{n, \bot}$ and $\varphi_{S^A}(m)(n) = \bot$.
  Hence $\varphi_{S^A}(m) = \bot^m 1 0^\omega$ for every $m \in \mathbb{N}^+$.

- *Basic neighbourhoods at $x \in P$:* Given a Euclidean open neighbourhood $U$ of $x$ in $\mathbb{I}$, choose $r \ge 1$ so large that $I_r = G(\varphi_G(x)|_r)$ satisfies $I_r \subseteq U$. Notice $I_r$ is an open interval in $\mathbb{I}$ of length $2^{-r} \le 1/2$ (namely $(j / 2^r, (j+1) / 2^r)$, or half-open $[0, 2^{-r})$ or $(1 - 2^{-r}, 1]$ in $\mathbb{I}$ when touching $0$ or $1$), contained wholly inside $[0, 1/2)$ or wholly inside $(1/2, 1]$. No $m \in \mathbb{N}^+$ belongs to $S^A(\varphi_G(x)|_r)$: for $m = 1$, $O_1 = \{1/2\} \not\subseteq I_r$; for every $m \ge 2$, $O_m$ contains both $1/2^m \in (0, 1/2)$ and $1 - 1/2^m \in (1/2, 1)$, so $O_m \not\subseteq I_r$. Hence $x \in S^A(\varphi_G(x)|_r) = I_r \cap P \subseteq U \cap P$.

- *Basic neighbourhoods at $m \in \mathbb{N}^+$:* Given a Euclidean open neighbourhood $U$ of $O_m$ in $\mathbb{I}$, choose $k \in \mathbb{N}$ such that $\{x \in \mathbb{I} : \mathrm{dist}(x, O_m) < 2^{-(m+k+1)}\} \subseteq U$. Let $e = \bot^m 1 0^k \in \mathbb{T}^*$. By the values of $\varphi_{S^A}$ above, $m \in S^A(e)$, and no $m' \in \mathbb{N}^+ \setminus \{m\}$ lies in $S^A(e)$ (if $m' > m$ then $\varphi_{S^A}(m')(m) = \bot \neq 1$; if $m' < m$ then $\varphi_{S^A}(m')(m) = 0 \neq 1$). For $x \in P$, we have $x \in S^A(e)$ iff $t^m(x) \in (1/2, 1]$ and $t^{m+j}(x) \in [0, 1/2)$ for all $1 \le j \le k$. By induction on $k$, this holds iff $t^m(x) > 1 - 2^{-(k+1)}$ (for $k = 0$: $t^m(x) > 1/2 = 1 - 2^{-1}$; if $t^m(x) \in (1 - 2^{-k}, 1]$, then $t^{m+1}(x) = 2(1 - t^m(x)) \in [0, 2^{-(k-1)})$, and $t^{m+j}(x) < 1/2$ for all $1 \le j \le k$ iff $2^{j-1} t^{m+1}(x) < 1/2$ for all $1 \le j \le k$, i.e. $t^{m+1}(x) < 2^{-k}$, i.e. $t^m(x) > 1 - 2^{-(k+1)}$). Since $t^m$ is affine with slope $\pm 2^m$ from $t^m(y) = 1$ at $y \in O_m$ to $t^m = 0$ at distance $2^{-m}$, we have $t^m(x) > 1 - 2^{-(k+1)} \iff \mathrm{dist}(x, O_m) < 2^{-(m+k+1)}$. Thus $m \in S^A(e) \subseteq \{m\} \cup (U \cap P)$.

Therefore $S^A$ is a dyadic subbase of $A$. Finally, for every $e \in \mathbb{T}^*$, $G(e)$ is a non-empty open subset of $\mathbb{I}$ (since $G$ is independent), so $G(e) \cap P \neq \emptyset$ and hence $S^A(e) \neq \emptyset$. Thus $S^A$ is independent, and proper by Proposition 2.7 (`ppp1`, VoR p. 7). Part **(3)** was established above. $\square$

---

## 3. Proof That $(D_{S^A}, \widetilde{A}, \varphi_{S^A}^{-1})$ Is Not Admissible

Suppose for contradiction that $(D_{S^A}, \widetilde{A}, \varphi_{S^A}^{-1})$ is an admissible domain representation of $A$.

Apply the admissibility definition (`0revise6.tex:L420–425`) to the domain $E = \mathbb{T}^\omega$, the subset $E^R = \widetilde{A} \subseteq \mathbb{T}^\omega$, and the map $\nu = \varphi_{S^A}^{-1} : \widetilde{A} \to A$. This is valid because:
- $\widetilde{A}$ is dense in $\mathbb{T}^\omega$: every basic Scott-open set $\uparrow e$ ($e \in \mathbb{T}^*$) meets $\widetilde{A}$, since $S^A(e) \neq \emptyset$ by independence of $S^A$ and any $a \in S^A(e)$ satisfies $e \sqsubseteq \varphi_{S^A}(a) \in \widetilde{A}$;
- $\nu = \varphi_{S^A}^{-1} : \widetilde{A} \to A$ is continuous because $\varphi_{S^A} : A \to \mathbb{T}^\omega$ is a topological embedding (`0revise6.tex:L470–485`).

By admissibility, there exists a **total** Scott-continuous (in particular, monotone) function $\phi : \mathbb{T}^\omega \to D_{S^A}$ such that
$$\varphi_{S^A}^{-1}(p) = \varphi_{S^A}^{-1}(\phi(p)) \qquad \text{for all } p \in \widetilde{A}.$$
For this equality to hold, $\phi(p)$ must belong to $\mathrm{dom}(\varphi_{S^A}^{-1}) = \widetilde{A}$ for every $p \in \widetilde{A}$; since $\varphi_{S^A}^{-1} : \widetilde{A} \to A$ is bijective, this forces
$$\phi(p) = p \qquad \text{for all } p \in \widetilde{A}.$$

Recall from Section 1 that the coordinate projections $q \mapsto q(i)$ on $D_{S^A}$ are Scott-continuous, so each composition $p \mapsto \phi(p)(i)$ is monotone and preserves directed suprema from $\mathbb{T}^\omega$ to $\mathbb{T}$.

1. **Locate a finite prefix forcing digit $1$ at index $1$.**
   Let $x_1 = \varphi_{S^A}(1) = \bot 1 0^\omega \in \widetilde{A}$. For each integer $k \ge 1$, define $q_k = \bot 1 0^k \bot^\omega \in \mathbb{T}^*$. Then $(q_k)_{k \ge 1}$ is a directed chain in $\mathbb{T}^\omega$ with $\bigsqcup_{k \ge 1} q_k = x_1$. Since $\phi(x_1)(1) = x_1(1) = 1$, Scott-continuity yields $\bigsqcup_{k \ge 1} \phi(q_k)(1) = 1$ in $\mathbb{T}$, so there exists an integer $k \ge 1$ such that
   $$\phi(q_k)(1) = 1.$$

2. **Force digits $1$ at both indices $1$ and $k + 2$.**
   Fix this $k \ge 1$, and define
   $$r_k = \bot 1 0^k 1 0^\omega \in \mathbb{T}^\omega, \qquad x_{k+2} = \varphi_{S^A}(k + 2) = \bot^{k+2} 1 0^\omega \in \widetilde{A}.$$
   - We have $q_k \sqsubseteq r_k$ (positions $0, \dots, k + 1$ match as $\bot, 1, 0^k$, and positions $\ge k + 2$ are $\bot$ in $q_k$). By monotonicity of $\phi$, $\phi(q_k) \sqsubseteq \phi(r_k)$, so $\phi(r_k)(1) = 1$.
   - We have $x_{k+2} \sqsubseteq r_k$ (positions $0, \dots, k + 1$ are $\bot$ in $x_{k+2}$, position $k + 2$ is $1$ in both, and positions $\ge k + 3$ are $0$ in both). By monotonicity of $\phi$, $x_{k+2} = \phi(x_{k+2}) \sqsubseteq \phi(r_k)$, so $\phi(r_k)(k + 2) = 1$.

3. **Force digit $\bot$ at index $0$.**
   For each integer $m \ge 0$, define $r_k^{(m)} = \bot 1 0^k 1 0^m \bot^\omega \in \mathbb{T}^*$. Set
   $$\varepsilon = 2^{-(k+2)}(1 - 2^{-(m+2)}), \qquad \delta = \frac{1}{3 \cdot 2^{k+m+10}},$$
   and define $u_0 = 1/2 - (\varepsilon + \delta)$ and $u_1 = 1/2 + (\varepsilon + \delta)$.

   Since $k \ge 1$ and $m \ge 0$, we have $2^{-(k+2)} - \varepsilon = 2^{-(k+m+4)} > 2^{-(k+m+10)} > \delta > 0$, so $0 < \varepsilon + \delta < 2^{-(k+2)} \le 1/8 < 1/2$. Hence $u_0, u_1 \in (0, 1)$. Moreover, $1/2 - \varepsilon$ and $1/2 + \varepsilon$ are dyadic rationals while $\delta = 1 / (3 \cdot 2^{k+m+10})$ is not (the odd prime $3$ divides its reduced denominator), so $u_0, u_1 \in P$. By Lemma 1(3), $\varphi_{S^A}(u_0) = \varphi_G(u_0) \in \widetilde{A}$ and $\varphi_{S^A}(u_1) = \varphi_G(u_1) \in \widetilde{A}$.

   We evaluate the tent-map orbit $t^n(u_a)$ for $a \in \{0, 1\}$:
   - $n = 0$: $u_0 \in (0, 1/2) \subseteq X_0$ gives $\varphi_G(u_0)(0) = 0$; $u_1 \in (1/2, 1) \subseteq X_1$ gives $\varphi_G(u_1)(0) = 1$.
   - $n = 1$: $t(u_0) = 2(1/2 - (\varepsilon + \delta)) = 1 - 2(\varepsilon + \delta)$ and $t(u_1) = 2(1 - u_1) = 2(1/2 - (\varepsilon + \delta)) = 1 - 2(\varepsilon + \delta) = t(u_0)$. Since $0 < \varepsilon + \delta < 2^{-(k+2)} \le 1/8$, we have $t(u_0) = t(u_1) \in (3/4, 1) \subseteq X_1$, giving digit $1$.
   - $2 \le n \le k + 1$: by induction on $n$, $t^n(u_0) = t^n(u_1) = 2^n(\varepsilon + \delta)$. Indeed, for $n = 2$, $t^2(u_0) = 2(1 - (1 - 2(\varepsilon + \delta))) = 4(\varepsilon + \delta)$. For $2 \le n \le k + 1$,
     $$0 < 2^n(\varepsilon + \delta) \le 2^{k+1}(\varepsilon + \delta) = \frac{1}{2} - 2^{-(m+3)} + \frac{1}{3 \cdot 2^{m+9}} < \frac{1}{2},$$
     so $t^n(u_0) = t^n(u_1) \in (0, 1/2) \subseteq X_0$, giving digit $0$ (and ensuring $t^{n+1} = 2 t^n$ for $n \le k$, and $t^{k+2} = 2 t^{k+1}$).
   - $n = k + 2$: $t^{k+2}(u_0) = t^{k+2}(u_1) = 2^{k+2}(\varepsilon + \delta) = 1 - 2^{-(m+2)} + \frac{1}{3 \cdot 2^{m+8}}$. Since $0 < \frac{1}{3 \cdot 2^{m+8}} < 2^{-(m+2)}$, we have $t^{k+2}(u_0) = t^{k+2}(u_1) \in (1 - 2^{-(m+2)}, 1) \subseteq (1/2, 1] = X_1$ (as $m \ge 0$ gives $1 - 2^{-(m+2)} \ge 3/4 > 1/2$), giving digit $1$.
   - $k + 3 \le n \le k + 2 + m$ (when $m \ge 1$): first, $t^{k+3}(u_0) = t^{k+3}(u_1) = 2(1 - t^{k+2}(u_0)) = 2^{-(m+1)} - \frac{1}{3 \cdot 2^{m+7}} \in (0, 2^{-(m+1)})$. By induction, for each $k + 3 \le n \le k + 2 + m$, we have $0 < t^n(u_0) = t^n(u_1) = 2^{n-(k+3)} t^{k+3}(u_0) < 2^{m-1} \cdot 2^{-(m+1)} = 1/4 < 1/2$, so $t^n(u_0) = t^n(u_1) \in X_0$, giving digit $0$.

   Therefore $r_k^{(m)} \sqsubseteq \varphi_{S^A}(u_0)$ and $r_k^{(m)} \sqsubseteq \varphi_{S^A}(u_1)$. (Note: one may also deduce the existence of such $u_0, u_1 \in P$ directly from independence of $S^A$, taking $u_a \in S^A(r_k^{(m)}[0 := a]) \cap P$.) By monotonicity of $\phi$,
   $$\phi(r_k^{(m)}) \sqsubseteq \phi(\varphi_{S^A}(u_0)) = \varphi_{S^A}(u_0) \quad\text{and}\quad \phi(r_k^{(m)}) \sqsubseteq \phi(\varphi_{S^A}(u_1)) = \varphi_{S^A}(u_1).$$
   Since $\varphi_{S^A}(u_0)(0) = 0$ and $\varphi_{S^A}(u_1)(0) = 1$, their greatest lower bound at index $0$ is $\bot$, so $\phi(r_k^{(m)})(0) = \bot$ for every $m \ge 0$.

   Because $(r_k^{(m)})_{m \ge 0}$ is a directed chain in $\mathbb{T}^\omega$ with $\bigsqcup_{m \ge 0} r_k^{(m)} = r_k$, Scott-continuity yields
   $$\phi(r_k)(0) = \bigsqcup_{m \ge 0} \phi(r_k^{(m)})(0) = \bot.$$

4. **Contradiction via Lemma 4.7(1).**
   Let $p^* = \phi(r_k) \in D_{S^A}$. By Steps 2 and 3, $p^*(0) = \bot$, $p^*(1) = 1$, and $p^*(k + 2) = 1$ with $k + 2 \ge 3$. By Lemma 4.7(1) (`lemmale`, `0revise6.tex:L1114–1120`), we have $p^*|_{k+3} \in K_{S^A}$. By definition of $K_{S^A}$, there exist $a \in A = P \cup \mathbb{N}^+$ and $n \in \mathbb{N}$ such that $\varphi_{S^A}(a)|_n = p^*|_{k+3}$; since $p^*(k + 2) = 1 \neq \bot$, necessarily $n \ge k + 3$ and hence $\varphi_{S^A}(a)|_{k+3} = p^*|_{k+3}$.
   - If $a \in P$, then by Lemma 1(3), $\varphi_{S^A}(a) \in \{0, 1\}^\omega$, contradicting $\varphi_{S^A}(a)(0) = p^*(0) = \bot$.
   - If $a = m \in \mathbb{N}^+$, then by Lemma 1(3), $\varphi_{S^A}(m) = \bot^m 1 0^\omega$ has the digit $1$ at exactly one index ($m$), contradicting $\varphi_{S^A}(m)(1) = p^*(1) = 1$ and $\varphi_{S^A}(m)(k + 2) = p^*(k + 2) = 1$ with $1 \neq k + 2$.

Both cases are impossible. Hence $(D_{S^A}, \widetilde{A}, \varphi_{S^A}^{-1})$ is not admissible, refuting Item (1) of the admissibility analogue of Proposition 4.5 for $D_S$ (even for independent, hence proper, dyadic subbases). $\square$

---

## 4. What Is Not Established

- **Item (2) of Proposition 4.5 for $D_S$ remains open:** The space $A$ is adhesive (Example 5.6), hence not Urysohn and not regular (Proposition 5.5, `prop:urysohn`, VoR p. 12). In fact, by Proposition 3.4 (`p:1234`, VoR pp. 8–9) of the paper, if $X$ is regular and $S$ is proper and $\varphi_S(x_1) = \bot 1 0^\omega$, then regularity yields some $M \ge 2$ with $\overline{S}(\bot 1 0^{M-2}) \subseteq S(\bot 1)$, which forbids $\bot^m 1 0^\omega \in \widetilde{X}$ for all $m \ge M$. Thus the exact witness family of Example 5.6 cannot occur in a regular space.
- **Example 4.6 (`e:2`) itself:** The example cited when posing the question does not yield this refutation, because $\varphi_T([1/2]) = \bot 1 0^\omega \not\sqsubseteq \bot 1 1 0^\omega$ (they disagree at index $2$).
- **Scope:** This proof refutes Item (1) using only total Scott-continuous reduction maps as defined in `0revise6.tex:L420–425`. A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `dcfb2b93`, `4500` AST nodes) independently checks finite tent-map orbits, $\varphi_{S^A}$ values, and prefix-order conditions. No external proof assistant formalization (e.g., Lean 4) has been completed, and the argument has not been externally peer-reviewed. Also note that *Math. Structures Comput. Sci.* **27**(8):1625–1638 (2017, `doi:10.1017/s0960129516000207`) and Y. Tsukamoto's 2016 Kyoto University PhD thesis (`doi:10.14989/doctor.k19795`) were not read in full.
