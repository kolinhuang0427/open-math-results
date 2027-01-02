# Strict Ordering Between `hd`-Bisimilarity and `ST`-Bisimilarity on Partial Higher-Dimensional Automata

- **Target:** [`TARGET.md`](TARGET.md) — Uli Fahrenberg and Axel Legay, *"Partial Higher-dimensional Automata"*, *6th International Conference on Algebra and Coalgebra in Computer Science (CALCO 2015)*, *LIPIcs* **35**, pp. 101–115, 2015, DOI `10.4230/LIPIcs.CALCO.2015.101`.
- **Verbatim open problem (Section 7, p. 114):**
  > "We have lifted this notion to a relation on computations in PHDA and seen that it is strictly weaker than history-preserving bisimilarity but not weaker than split bisimilarity, but its precise placement in the concurrent hierarchy, especially its relation with ST-bisimilarity, remains open."
- **Answer:** Under the paper's primary definition of `hd`-bisimilarity (Definition 8, Theorem 9, Corollary 10, and Theorem 12 on $\mathrm{LHDA} = \ast \downarrow \mathrm{PPS} \downarrow !\Sigma$), **`hd`-bisimilarity is strictly stronger than `ST`-bisimilarity**:
  1. `hd`-bisimilarity implies `ST`-bisimilarity on **all** labeled partial higher-dimensional automata (finite, infinite, cyclic, partial, and auto-concurrent).
  2. `ST`-bisimilarity does **not** imply `hd`-bisimilarity — in fact, even **history-preserving (`hp`)** and **hereditary history-preserving (`hhp`)** bisimilarity do not imply `hd`-bisimilarity, as witnessed by a $13$-cube total HDA pair $(X, X')$.

> **Note on an internal discrepancy in Fahrenberg and Legay (2015).** Because the paper defines `PPS` morphisms and open maps with ordered face maps $\delta^\nu_k$, Definition 8, Theorem 9, Corollary 10, Theorem 12, and Example 19 (*"in the same direction"*) all enforce preservation of the face-map index $k$. Theorem 17 (p. 112) erroneously drops index preservation when translating Theorem 9 from unfoldings to cube paths, and Theorem 18 relies on Theorem 17. Our counterexample $(X, X')$ satisfies all five conditions of Theorem 17 (and is even `hhp`-bisimilar) yet fails Definition 8 / Theorem 9 / Theorem 12, thereby refuting both Theorem 17 ($\Leftarrow$) and Theorem 18 as stated.

---

## 1. Preliminaries

Recall from Sections 3–6 of Fahrenberg and Legay (2015):
- A **partial precubical set** (PPS) is a graded family $X = \{X_n\}_{n \in \mathbb{N}}$ of pairwise disjoint sets equipped with partial face maps $\delta^\nu_k : X_n \rightharpoonup X_{n-1}$ ($k \in \{1, \dots, n\}$, $\nu \in \{0, 1\}$) satisfying the precubical identity $\delta^\nu_k \delta^\mu_\ell = \delta^\mu_{\ell-1} \delta^\nu_k$ for all $k < \ell$ whenever all involved maps are defined. Morphisms $f : X \to Y$ are graded total maps satisfying $\delta^\nu_k \circ f_n = f_{n-1} \circ \delta^\nu_k$ whenever the face maps are defined.
- A **pointed partial higher-dimensional automaton** (PHDA) is an object $i : \ast \to X$ in $\ast \downarrow \mathrm{PPS}$ (identifying $i$ with the initial $0$-cube $i \in X_0$). For a finite or infinite totally ordered alphabet $\Sigma = \{a_1, a_2, \dots\}$, the labeling precubical set $!\Sigma$ is defined on p. 106 by
  $$!\Sigma_n := \bigl\{(a_{i_1}, \dots, a_{i_n}) \mid i_k \le i_{k+1} \text{ for all } k = 1, \dots, n - 1\bigr\},$$
  with $\delta^\nu_k(a_{i_1}, \dots, a_{i_n}) := (a_{i_1}, \dots, a_{i_{k-1}}, a_{i_{k+1}}, \dots, a_{i_n})$. Note the **non-strict** inequality $i_k \le i_{k+1}$, which explicitly permits auto-concurrency such as $(a, a) \in !\Sigma_2$. A **labeled PHDA** is an object $\ast \xrightarrow{i} X \xrightarrow{\lambda} !\Sigma$ in $\mathrm{LHDA} = \ast \downarrow \mathrm{PPS} \downarrow !\Sigma$.
- A **path object** $P$ is a PPS whose cubes are ordered into a unique finite sequence $(p_1, \dots, p_m)$ such that for each $r = 1, \dots, m - 1$ there is a unique $k_r$ with either $p_r = \delta^0_{k_r} p_{r+1}$ (start of a new event at slot $k_r$) or $p_{r+1} = \delta^1_{k_r} p_r$ (termination of the event at slot $k_r$), and no other face relations exist. A **pointed path object** has $p_1 \in P_0$. A **pointed cube path** in $X$ is a pointed PPS morphism $\rho : P \to X$ from a pointed path object $P$; note that even when $X$ has self-loops with $x_r = \delta^0_1 x_{r+1} = \delta^0_2 x_{r+1}$, the step direction ($\delta^0$ vs. $\delta^1$) and face index $k_r$ are uniquely fixed by the domain path object $P$. A **cube path extension** $\rho \sqsubseteq \rho'$ arises from an inclusion $P \hookrightarrow P'$ of a prefix path object into a longer one, with $\rho'|_{P} = \rho$.
- **Open-map `hd`-bisimilarity (Definition 8, Theorem 9, lifted to `LHDA`):** Two labeled PHDA $\ast \xrightarrow{i} X \xrightarrow{\lambda} !\Sigma$ and $\ast \xrightarrow{j} Y \xrightarrow{\mu} !\Sigma$ are `hd`-bisimilar iff there exists a PPS $R \subseteq X \times Y$ (a partial precubical set with partial face maps $\delta^\nu_k(x, y) := (\delta^\nu_k x, \delta^\nu_k y)$ defined whenever $(\delta^\nu_k x, \delta^\nu_k y) \in R$; unlike total precubical sets, a sub-PPS need not be closed under $\delta^0_k$, so Definition 8, Theorem 9, and Theorem 12 coincide) such that $(i, j) \in R$, $\lambda(x) = \mu(y)$ for all $(x, y) \in R$, and for all $(x_1, y_1) \in R$:
  1. if $x_1 = \delta^0_k x_2$ for some $x_2 \in X$ and $k$, then there exists $y_2 \in Y$ with $y_1 = \delta^0_k y_2$ and $(x_2, y_2) \in R$;
  2. if $x_2 = \delta^1_k x_1$ for some $x_2 \in X$ and $k$, then there exists $y_2 \in Y$ with $y_2 = \delta^1_k y_1$ and $(x_2, y_2) \in R$;
  3. symmetrically, if $y_1 = \delta^0_k y_2$, then there exists $x_2 \in X$ with $x_1 = \delta^0_k x_2$ and $(x_2, y_2) \in R$;
  4. symmetrically, if $y_2 = \delta^1_k y_1$, then there exists $x_2 \in X$ with $x_2 = \delta^1_k x_1$ and $(x_2, y_2) \in R$.
  *(Equivalently, Duplicator wins the `hd`-bisimulation game of Section 4.3 / Theorem 12, where every reply preserves the exact index $k$ and label.)*
- **`ST`-bisimilarity, `hp`-bisimilarity, and `hhp`-bisimilarity (Section 6, p. 112; van Glabbeek, 2006):**
  For any pointed cube path $\rho : P \to X$ with $P = (p_1, \dots, p_m)$ and step sequence $(\mathrm{dir}_r, k_r)_{r=1}^{m-1}$, define the **active-event list** $L_r(\rho)$ of length $\dim(\rho(p_r))$ inductively by $L_1(\rho) := []$, and for $r = 1, \dots, m - 1$:
  - if $\mathrm{dir}_r = \mathrm{start}$ ($p_r = \delta^0_{k_r} p_{r+1}$), insert $(r, \lambda(\rho(p_{r+1}))_{k_r})$ at $1$-based position $k_r$ of $L_r(\rho)$ (shifting positions $\ge k_r$ up by $1$) to obtain $L_{r+1}(\rho)$, and emit start event $(\mathrm{s}, \lambda(\rho(p_{r+1}))_{k_r})$;
  - if $\mathrm{dir}_r = \mathrm{term}$ ($p_{r+1} = \delta^1_{k_r} p_r$), remove the pair $(e, a)$ at $1$-based position $k_r$ of $L_r(\rho)$ (shifting positions $> k_r$ down by $1$) to obtain $L_{r+1}(\rho)$, and emit termination event $(\mathrm{t}, a, e)$ pointing back to the exact starting step $e$.
  *(Any events still remaining in $L_m(\rho)$ are active/unterminated in the partial path $\rho$.)* The resulting sequence of length $m - 1$ is $\mathrm{ST}\text{-}\mathrm{trace}(\rho)$ (matching van Glabbeek, 2006, Section 7.5). Two labeled PHDA are **`ST`-bisimilar** iff there exists a relation $\widehat{R}$ between pointed cube paths in $X$ and $Y$ containing $((i), (j))$ such that for all $(\rho, \sigma) \in \widehat{R}$: (1') $\mathrm{ST}\text{-}\mathrm{trace}(\rho) = \mathrm{ST}\text{-}\mathrm{trace}(\sigma)$, (2) every extension $\rho \sqsubseteq \rho'$ is matched by some $\sigma \sqsubseteq \sigma'$ with $(\rho', \sigma') \in \widehat{R}$, and (3) symmetrically for $\sigma \sqsubseteq \sigma'$. They are **`hp`-bisimilar** if in addition (4)–(5) match every $p$-adjacency $\rho \stackrel{p}{\sim} \rho'$ with some $\sigma \stackrel{p}{\sim} \sigma'$ (and conversely) preserving cube-path labels $\lambda(\rho) = \mu(\sigma)$ *(VoR p. 112 prints a broken cross-reference `"6, 2 and 3"` for `(1'), (2), (3)`)*, and **`hhp`-bisimilar** if moreover $\widehat{R}$ is closed under backtracking along prefix extensions ($\rho' \sqsupseteq \rho$ is matched by $\sigma' \sqsupseteq \sigma$).

---

## 2. Theorem: `hd`-Bisimilarity Implies `ST`-Bisimilarity

**Theorem 1.** *Let $\ast \xrightarrow{i} X \xrightarrow{\lambda} !\Sigma$ and $\ast \xrightarrow{j} Y \xrightarrow{\mu} !\Sigma$ be any two labeled PHDA (possibly infinite, cyclic, partial, or auto-concurrent). If $X$ and $Y$ are `hd`-bisimilar (Definition 8 / Theorem 9), then $X$ and $Y$ are `ST`-bisimilar.*

*Proof.* Let $R \subseteq X \times Y$ be a labeled `hd`-bisimulation given by Theorem 9. Define a relation $\widehat{R}$ between pointed cube paths in $X$ and $Y$ by setting $(\rho, \sigma) \in \widehat{R}$ if and only if $\rho : P \to X$ and $\sigma : P \to Y$ share the **exact same** domain pointed path object $P = (p_1, \dots, p_m)$ and satisfy $(\rho(p_r), \sigma(p_r)) \in R$ for every $r \in \{1, \dots, m\}$.

1. **Initial pair:** For the unique single-cube pointed path object $P_1 = (p_1)$, we have $(i, j) \in R$, hence $((i), (j)) \in \widehat{R}$.

2. **Condition (1') ($\mathrm{ST}\text{-}\mathrm{trace}(\rho) = \mathrm{ST}\text{-}\mathrm{trace}(\sigma)$):** Let $(\rho, \sigma) \in \widehat{R}$ with domain $P = (p_1, \dots, p_m)$. We prove by induction on $r \in \{1, \dots, m\}$ that $L_r(\rho) = L_r(\sigma)$ and that the first $r - 1$ entries of $\mathrm{ST}\text{-}\mathrm{trace}(\rho)$ and $\mathrm{ST}\text{-}\mathrm{trace}(\sigma)$ coincide.
   - *Base case ($r = 1$):* Both $p_1 \in P_0$ are $0$-cubes, so $L_1(\rho) = L_1(\sigma) = []$ and both prefixes have length $0$.
   - *Inductive step ($r \to r + 1$):* Since $(\rho(p_r), \sigma(p_r)) \in R$ and $(\rho(p_{r+1}), \sigma(p_{r+1})) \in R$, we have $\lambda(\rho(p_{r+1})) = \mu(\sigma(p_{r+1})) \in !\Sigma$. Moreover, $\rho$ and $\sigma$ execute the exact same transition $(\mathrm{dir}_r, k_r)$ of $P$.
     - If $p_r = \delta^0_{k_r} p_{r+1}$, both paths insert $(r, \lambda(\rho(p_{r+1}))_{k_r}) = (r, \mu(\sigma(p_{r+1}))_{k_r})$ at position $k_r$ of $L_r(\rho) = L_r(\sigma)$ and emit the identical start event $(\mathrm{s}, \lambda(\rho(p_{r+1}))_{k_r})$.
     - If $p_{r+1} = \delta^1_{k_r} p_r$, both paths remove the identical entry $(e, a)$ at position $k_r$ of $L_r(\rho) = L_r(\sigma)$ and emit the identical termination event $(\mathrm{t}, a, e)$.
   *(Note: because $\rho$ and $\sigma$ are morphisms from the same path object $P$, self-loops where $\rho(p_r) = \delta^0_1 \rho(p_{r+1}) = \delta^0_2 \rho(p_{r+1})$ cause zero ambiguity — $k_r$ is determined by $P$!)* Thus $\mathrm{ST}\text{-}\mathrm{trace}(\rho) = \mathrm{ST}\text{-}\mathrm{trace}(\sigma)$.

3. **Conditions (2) and (3) (Extensions):** Let $(\rho, \sigma) \in \widehat{R}$ with domain $P = (p_1, \dots, p_m)$, and let $\rho' : P' \to X$ satisfy $\rho \sqsubseteq \rho'$. By induction on $|P'| - |P|$, it suffices to treat a one-cube extension $P' = (p_1, \dots, p_m, p_{m+1})$.
   - If $p_m = \delta^0_k p_{m+1}$, then $\rho(p_m) = \delta^0_k \rho'(p_{m+1})$ (since $\rho'$ is a PPS morphism). Because $(\rho(p_m), \sigma(p_m)) \in R$, Theorem 9(1) yields $y_{m+1} \in Y$ with $\sigma(p_m) = \delta^0_k y_{m+1}$ and $(\rho'(p_{m+1}), y_{m+1}) \in R$. Extending $\sigma$ by $\sigma'(p_{m+1}) := y_{m+1}$ defines a valid PPS morphism $\sigma' : P' \to Y$ (as $P'$ has no other face relations involving $p_{m+1}$) with $\sigma \sqsubseteq \sigma'$ and $(\rho', \sigma') \in \widehat{R}$.
   - If $p_{m+1} = \delta^1_k p_m$, then $\rho'(p_{m+1}) = \delta^1_k \rho(p_m)$, and Theorem 9(2) yields $y_{m+1} \in Y$ with $y_{m+1} = \delta^1_k \sigma(p_m)$ and $(\rho'(p_{m+1}), y_{m+1}) \in R$, defining $\sigma' : P' \to Y$ with $\sigma \sqsubseteq \sigma'$ and $(\rho', \sigma') \in \widehat{R}$.
   Condition (3) holds symmetrically using Theorem 9(3)–(4).

Hence $\widehat{R}$ is an `ST`-bisimilarity between $X$ and $Y$. $\square$

---

## 3. Counterexample: `ST`-Bisimilar (Even `hp`- and `hhp`-Bisimilar) but Not `hd`-Bisimilar

**Theorem 2.** *There exist two finite, acyclic, **total** labeled HDA $X, X' \in \mathrm{LHDA}$ (with $13$ cubes each, over $\Sigma = \{a < b < c\}$) that are `hhp`-bisimilar — hence also `hp`-bisimilar and `ST`-bisimilar — yet are **not** `hd`-bisimilar under Definition 8 / Theorem 9 / Theorem 12.*

### Construction

Take $\Sigma = \{a < b < c\}$. Both $X$ and $X'$ share the exact same graded cube sets, initial $0$-cube $x_0$, and labeling $\lambda : X \to !\Sigma$, $\mu : X' \to !\Sigma$:
- $0$-cubes: $\{x_0, x_1, x_2, x_3, x_4, x_5\}$, all labeled $()$;
- $1$-cubes: $\{y_1, y_2, y_3, y_4\}$ labeled $(a)$, $e_b$ labeled $(b)$, and $e_c$ labeled $(c)$;
- $2$-cube: $\{z\}$ labeled $(a, a) \in !\Sigma_2$ (valid because $!\Sigma_2$ uses the non-strict inequality $i_1 \le i_2$).

Write primed symbols $x'_r, y'_r, e'_b, e'_c, z'$ for the cubes of $X'$. The shared face maps (all total!) are:
- $y_1 : x_0 \to x_1$, $y_2 : x_0 \to x_2$, $y_3 : x_1 \to x_3$, $y_4 : x_2 \to x_3$ (i.e., $\delta^0_1 y_1 = \delta^0_1 y_2 = x_0$, $\delta^1_1 y_1 = \delta^0_1 y_3 = x_1$, $\delta^1_1 y_2 = \delta^0_1 y_4 = x_2$, $\delta^1_1 y_3 = \delta^1_1 y_4 = x_3$);
- $\delta^0_1 z = y_2$, $\delta^0_2 z = y_1$, $\delta^1_1 z = y_3$, $\delta^1_2 z = y_4$.

The **only** difference swaps the post-$a$ branches $b$ and $c$:
- In $X$: $\delta^0_1 e_b = x_1$, $\delta^1_1 e_b = x_4$; $\delta^0_1 e_c = x_2$, $\delta^1_1 e_c = x_5$.
- In $X'$: $\delta^0_1 e'_c = x'_1$, $\delta^1_1 e'_c = x'_4$; $\delta^0_1 e'_b = x'_2$, $\delta^1_1 e'_b = x'_5$.

*(Intuition: both automata realize the concurrent composition of two $a$-actions, one enabling $b$ upon completion and the other enabling $c$ upon completion; $X$ puts the $b$-enabling $a$ on axis $1$ of $z$, while $X'$ puts it on axis $2$ of $z'$.)*

**Well-formedness:** Every $1$-cube has both faces and the unique $2$-cube $z$ satisfies all four precubical identities:
$$\delta^0_1 \delta^0_2 z = \delta^0_1 y_1 = x_0 = \delta^0_1 y_2 = \delta^0_1 \delta^0_1 z, \qquad \delta^0_1 \delta^1_2 z = \delta^0_1 y_4 = x_2 = \delta^1_1 y_2 = \delta^1_1 \delta^0_1 z,$$
$$\delta^1_1 \delta^0_2 z = \delta^1_1 y_1 = x_1 = \delta^0_1 y_3 = \delta^0_1 \delta^1_1 z, \qquad \delta^1_1 \delta^1_2 z = \delta^1_1 y_4 = x_3 = \delta^1_1 y_3 = \delta^1_1 \delta^1_1 z.$$
Labeling commutes with every face map since $\delta^\nu_1(a) = \delta^\nu_1(b) = \delta^\nu_1(c) = ()$ and $\delta^\nu_k(a, a) = (a)$. The exact same checks hold in $X'$.

### Proof of Non-`hd`-Bisimilarity (Theorem 12 Game)

Start the `hd`-bisimulation game (Section 4.3) at $(x_0, x'_0)$.
1. Spoiler plays $y_1$ in $X$ (noting $x_0 = \delta^0_1 y_1$).
2. The only $1$-cubes in $X'$ with $\delta^0_1 y' = x'_0$ are $y'_1$ and $y'_2$.
   - **If Duplicator answers $y'_1$:** Spoiler plays $x_1 = \delta^1_1 y_1$, forcing Duplicator to answer $x'_1 = \delta^1_1 y'_1$. Spoiler then plays $e_b$ (noting $x_1 = \delta^0_1 e_b$, label $(b)$). The only $1$-cubes in $X'$ with $\delta^0_1 y' = x'_1$ are $y'_3$ (label $(a)$) and $e'_c$ (label $(c)$); neither has label $(b)$. Spoiler wins.
   - **If Duplicator answers $y'_2$:** Spoiler plays $z$ in $X$ (noting $y_1 = \delta^0_2 z$). Duplicator must supply a $2$-cube $w \in X'_2$ with $\delta^0_2 w = y'_2$. However, $X'_2 = \{z'\}$ and $\delta^0_2 z' = y'_1 \neq y'_2$. Spoiler wins.

Thus Duplicator has no winning strategy, so by Theorem 12 (and equivalently Theorem 9 / Definition 8), $X$ and $X'$ are **not** `hd`-bisimilar. $\square$

### Proof of `hhp`-Bisimilarity (Hence `hp`- and `ST`-Bisimilarity)

Define the cube bijection $\varphi : X \to X'$ by:
- $\varphi(x_0) = x'_0$, $\varphi(x_3) = x'_3$, $\varphi(z) = z'$;
- $\varphi(x_1) = x'_2$, $\varphi(x_2) = x'_1$, $\varphi(x_4) = x'_5$, $\varphi(x_5) = x'_4$;
- $\varphi(y_1) = y'_2$, $\varphi(y_2) = y'_1$, $\varphi(y_3) = y'_4$, $\varphi(y_4) = y'_3$, $\varphi(e_b) = e'_b$, $\varphi(e_c) = e'_c$.

Then $\varphi$ preserves all labels ($\mu \circ \varphi = \lambda$), commutes with every $1$-cube face map ($\varphi(\delta^\nu_1 c) = \delta^\nu_1 \varphi(c)$ for all $c \in X_1$, $\nu \in \{0, 1\}$), and swaps the axis index on $z$ ($\varphi(\delta^\nu_k z) = \delta^\nu_{3-k} z'$ for all $k \in \{1, 2\}$, $\nu \in \{0, 1\}$).

For every pointed cube path $\rho = (c_1, \dots, c_m)$ in $X$ with step sequence $(\mathrm{dir}_r, k_r)_{r=1}^{m-1}$, define $\widehat{\varphi}(\rho) := (\varphi(c_1), \dots, \varphi(c_m))$ with transformed step indices $k'_r := 3 - k_r$ whenever $c_r = z$ or $c_{r+1} = z$, and $k'_r := k_r$ otherwise. (Since $X$ is acyclic, $\widehat{\varphi}$ is a bijection onto the set of all $23$ pointed cube paths of $X'$.)

Let $\widehat{R} := \{(\rho, \widehat{\varphi}(\rho)) : \rho \text{ pointed cube path in } X\}$. Because $\widehat{\varphi}$ is a bijection:
1. **Initial pair:** $\widehat{\varphi}((x_0)) = (x'_0)$, so $((x_0), (x'_0)) \in \widehat{R}$.
2. **Labels and `ST`-traces:** Clearly $\lambda(\rho) = \mu(\widehat{\varphi}(\rho))$. Moreover, in any path entering $z$ via $\delta^0_k$ and exiting $z$ via $\delta^1_\ell$, swapping the two active slots $(1 \leftrightarrow 2)$ during the single cube $z$ leaves the identity of the event started first (slot $k$ on entry, swapped to $3 - k$ in $\widehat{\varphi}(\rho)$) and terminated on exit (slot $\ell$, swapped to $3 - \ell$ in $\widehat{\varphi}(\rho)$) completely unchanged. Hence $\mathrm{ST}\text{-}\mathrm{trace}(\rho) = \mathrm{ST}\text{-}\mathrm{trace}(\widehat{\varphi}(\rho))$ for all $23$ paths (note that when $z$ is the final cube of $\rho$, both paths simply have the same two active $(a)$-events started in the same order).
3. **Extensions and backtracking:** $\rho \sqsubseteq \rho' \iff \widehat{\varphi}(\rho) \sqsubseteq \widehat{\varphi}(\rho')$ directly from the prefix definition of $\widehat{\varphi}$.
4. **All four $p$-adjacency clauses (Section 5.2, p. 110):** Since $\dim(X) = 2$, any $p$-adjacency $\rho \stackrel{p}{\sim} \tilde{\rho}$ replaces a single cube $c_p \neq \tilde{c}_p$ while fixing $c_{p-1}$ and $c_{p+1}$. Inspecting all four clauses on p. 110 (with $k = 1, \ell = 2$):
   - *Clause 1* ($c_{p-1} = \delta^0_1 c_p$, $c_p = \delta^0_2 c_{p+1}$, $c_{p-1} = \delta^0_1 \tilde{c}_p$, $\tilde{c}_p = \delta^0_1 c_{p+1}$): forces $c_{p+1} = z$, $c_p = y_1$, $\tilde{c}_p = y_2$, $c_{p-1} = x_0$. Under $\widehat{\varphi}$, the images satisfy $x'_0 = \delta^0_1 y'_2$, $y'_2 = \delta^0_1 z'$, $x'_0 = \delta^0_1 y'_1$, $y'_1 = \delta^0_2 z'$ — exactly the *vice versa* form of Clause 1 at the same index $p$.
   - *Clause 2* ($c_p = \delta^1_1 c_{p-1}$, $c_{p+1} = \delta^1_1 c_p$, $\tilde{c}_p = \delta^1_2 c_{p-1}$, $c_{p+1} = \delta^1_1 \tilde{c}_p$): forces $c_{p-1} = z$, $c_p = y_3$, $\tilde{c}_p = y_4$, $c_{p+1} = x_3$. *(Note: VoR p. 110 swaps the two indices $\ell$ and $\ell-1$, printing $x_{p+1} = \delta^1_\ell x_p$ and $y_p = \delta^1_{\ell-1} y_{p-1}$; for $k=1, \ell=2$ that would apply $\delta^1_2$ to a $1$-cube, and by the precubical identity $\delta^1_k \delta^1_\ell = \delta^1_{\ell-1} \delta^1_k$, the intended indices are $x_{p+1} = \delta^1_{\ell-1} x_p$ and $y_p = \delta^1_\ell y_{p-1}$, i.e., $c_{p+1} = \delta^1_1 c_p$ and $\tilde{c}_p = \delta^1_2 c_{p-1}$.)* Under $\widehat{\varphi}$, the images swap $y'_4$ and $y'_3$, giving the exact *vice versa* form of Clause 2 at the same index $p$.
   - *Clause 3* ($c_p = \delta^0_1 \delta^1_2 \tilde{c}_p$, $c_{p-1} = \delta^0_1 \tilde{c}_p$, $c_{p+1} = \delta^1_2 \tilde{c}_p$): forces $\tilde{c}_p = z$, $c_{p-1} = y_2$, $c_{p+1} = y_4$, $c_p = x_2$. Under $\widehat{\varphi}$, the images have $\tilde{c}'_p = z'$, $c'_{p-1} = y'_1 = \delta^0_2 z'$, $c'_{p+1} = y'_3 = \delta^1_1 z'$, $c'_p = x'_1 = \delta^1_1 \delta^0_2 z'$ — exactly **Clause 4** at the same index $p$.
   - *Clause 4* (symmetric to Clause 3): forces $\tilde{c}_p = z$, $c_{p-1} = y_1$, $c_{p+1} = y_3$, $c_p = x_1$, and maps under $\widehat{\varphi}$ to **Clause 3** at the same index $p$.

Because $\widehat{R}$ is a bijection preserving initial states, labels, `ST`-traces, forward extensions, backward extensions, and all $p$-adjacencies (in both directions, at the same index $p$), $X$ and $X'$ are **`hhp`-bisimilar**, hence also **`hp`-bisimilar** and **`ST`-bisimilar**. $\square$

---

## 4. Remarks on Theorem 17, Theorem 18, and Auto-Concurrency

1. **Discrepancy in Theorem 17 and Theorem 18 of Fahrenberg and Legay (2015):**
   - `X` and `X'` are both higher-dimensional trees (so they equal their own unfoldings $\widetilde{X} \cong X$ and $\widetilde{X'} \cong X'$ by Theorem 14). By Corollary 16, $X$ and $X'$ are not `hd`-bisimilar. Yet the relation $\widehat{R}$ in Section 3 satisfies all five conditions of Theorem 17 (p. 112), directly contradicting Theorem 17 ($\Leftarrow$).
   - Since $X$ and $X'$ are `hp`-bisimilar (indeed `hhp`-bisimilar) yet not `hd`-bisimilar, Theorem 18 (*"hd-bisimilarity is strictly weaker than history-preserving bisimilarity"*) is likewise false as stated under Definition 8 / Theorem 9.
   - The root cause is that ordered face-map indices $k$ allow two distinct representations of the same auto-concurrent $(a, a)$-square that are isomorphic as event structures / symmetric HDA but not isomorphic in $\mathrm{LHDA} = \ast \downarrow \mathrm{PPS} \downarrow !\Sigma$.
   - **Auto-concurrency is essential for Theorem 2:** If every cube has strictly increasing labels ($i_1 < i_2 < \cdots < i_n$), then the face index $k$ in any step $\delta^\nu_k$ is uniquely determined by which label is inserted or removed, so `hp`-bisimilarity (preserving labels) automatically preserves $k$.

2. **Distinction from Fahrenberg and Legay (2014) (`arXiv:1409.5865`, Ref. [7] of CALCO 2015):**
   - The 2014 paper works in the category `pCub` of **total** HDA, where spans $X \leftarrow Z \rightarrow Y$ must have total $Z$ (forcing $R \subseteq X \times Y$ to be closed under both $\delta^0_k$ and $\delta^1_k$). Its non-auto-concurrent pair (Section 8, Example 8.4, labels $ab, ac, bc$; $37$ vs. $29$ cubes) separates `hp`-bisimilarity from that total-HDA homotopy bisimilarity because $(z_5, z'_4) \in R$ forces $(y_{15}, y'_9) \in R$ under $\delta^0_2$-closure.
   - In **CALCO 2015** (`PHDA` / `LHDA`), a PPS morphism only requires $\delta^\nu_k \circ f_n = f_{n-1} \circ \delta^\nu_k$ whenever the involved face maps are defined (VoR pp. 105–106), so a partial sub-PPS $R \subseteq X \times Y$ may leave $\delta^0_k(x, y)$ undefined whenever $(\delta^0_k x, \delta^0_k y) \notin R$. Thus Definition 8, Theorem 9, and Theorem 12 **all coincide**, and the 2014 $(ab, ac, bc)$ pair **is** `hd`-bisimilar under all three (as witnessed explicitly by the $79$-cube partial sub-PPS with $18$ undefined $\delta^0_k$-faces verified in [verify.py](verify.py), matching the authors' remark on VoR p. 102 that passing to partial HDA removes the 2014 total-boundary obstruction). Consistent with Remark 4.1 above, auto-concurrency in our $13$-cube pair $(X, X')$ is therefore genuinely necessary to separate `hhp`/`hp`/`ST`-bisimilarity from `hd`-bisimilarity in CALCO 2015.

---

## 5. What Is Not Established

- **Alternative unordered/symmetric `hd`-bisimilarity:** If one replaces Definition 8 / Theorem 9 by Theorem 17's weaker path-based formula (without face-index preservation) as a standalone definition, the separation between `ST`-bisimilarity and that unordered relation remains open (in particular, whether a non-auto-concurrent pair separates them).
- **Related work (`arXiv:2402.01589v3`):** Zouari, Ziemiański, and Fahrenberg (*ICTAC 2024*, `doi:10.1007/978-3-031-77019-7_8`) study finitely branching *total* HDAs as presheaves over conclists and prove equivalence of open-map `Cell-bisimulation` (Definition 39) and `strong Path-bisimulation` (Theorem 51, for empty-conclist initial cells, a variant of `ST`-bisimulation); that framework does not cite Fahrenberg–Legay (2015) and does not treat `hd`-bisimilarity on partial HDAs.
- **Unread secondary literature:** Haucourt's 2016 HDR thesis (`tel-01429492`), Fahrenberg (2018, `arXiv:1802.07038`), and two minor metadata-only citations (`S2 CorpusId:278630026`, `51859366`) were not read directly.
- **Formalization and external review:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review.
- **Companion executable verification:** A standalone pure-integer verifier [verify.py](verify.py) (SHA-256 `d4acf6f65c427e0f54cbe6d427ecbe5f89af820585d5ee47f120f606a36f71c5`, `530` lines, `4,818` AST nodes, `RC=0`) independently checks finite PHDA bisimulation, the explicit `79`-cube partial sub-PPS for the 2014 $(ab, ac, bc)$ pair (`undef_d0=18`), all `22` symmetric directed $p$-adjacency pairs, and cube-pair assertions; finite computational checks are separate from and do not replace the general proofs above.

---

## References

- U. Fahrenberg and A. Legay, *Homotopy Bisimilarity for Higher-Dimensional Automata*, `arXiv:1409.5865`, 2014.
- U. Fahrenberg and A. Legay, *Partial Higher-dimensional Automata*, *CALCO 2015*, *LIPIcs* **35**, pp. 101–115, 2015, DOI `10.4230/LIPIcs.CALCO.2015.101`.
- R. J. van Glabbeek, *On the Expressiveness of Higher Dimensional Automata*, *Theoretical Computer Science* **356**(3), pp. 265–290, 2006.
- R. J. van Glabbeek and U. Goltz, *Refinement of Actions and Equivalence Notions for Concurrent Systems*, *Acta Informatica* **37**(4/5), pp. 229–327, 2001.
- S. Zouari, K. Ziemiański, and U. Fahrenberg, *Bisimulations and Logics for Higher-Dimensional Automata*, *ICTAC 2024*, `doi:10.1007/978-3-031-77019-7_8`, `arXiv:2402.01589v3`, 2024.
