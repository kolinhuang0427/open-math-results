# Proof: Undecidability of Monodic First-Order Temporal-Epistemic Logic with No Learning

This document resolves the decidability question posed in F. Belardinelli and A. Lomuscio, *Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results*, *Journal of Artificial Intelligence Research* **45** (2012), pp. 1–45 (`doi:10.1613/jair.3547`, §6, p. 41), for **every** class of quantified interpreted systems ($\mathsf{QIS}$) in Table 1 (p. 7) satisfying **no learning** (`nl`), via a self-contained reduction from the $\mathbb{N} \times \mathbb{N}$ Wang tiling problem using only **one variable, unary predicates, zero binary predicates, zero equality, and zero constants**.

---

## 1. Main Theorem

Recall Definitions 2–5 (pp. 4–7) of Belardinelli & Lomuscio (2012):
- A $\mathsf{QIS}$ $\mathcal{P} = \langle R, D, I \rangle$ has a non-empty set of runs $R$ (each $r : \mathbb{N} \to S \subseteq L_e \times L_1 \times \dots \times L_m$), a single constant non-empty domain $D$, and a first-order interpretation $I(P^k, r(n)) \subseteq D^k$ depending on the global state $r(n)$. Epistemic equivalence is $(r, n) \sim_i (r', n') \iff r_i(n) = r'_i(n')$.
- By **Definition 3** (p. 5), $\mathcal{P}$ satisfies:
  - **synchronicity (`sync`)** iff $(r, n) \sim_i (r', n') \implies n = n'$ for all $i \in \mathrm{Ag}$;
  - **perfect recall (`pr`)** iff for all $i$, if $(r, n) \sim_i (r', n')$ and $n > 0$, then either $(r, n-1) \sim_i (r', n')$, or there exists $k < n'$ with $(r, n-1) \sim_i (r', k)$ and $(r, n) \sim_i (r', k')$ for all $k < k' \le n'$;
  - **no learning (`nl`)** iff for all $i$, if $(r, n) \sim_i (r', n')$, then either $(r, n+1) \sim_i (r', n')$, or there exists $k > n'$ with $(r, n+1) \sim_i (r', k)$ and $(r, n) \sim_i (r', k')$ for all $k > k' \ge n'$;
  - **unique initial state (`uis`)** iff $r(0) = r'(0)$ for all $r, r' \in R$.
- By **Definition 5** (p. 7), a formula lies in the monodic fragment $\mathcal{L}^1_m$ (resp. $\mathcal{LC}^1_m$) if every subformula of the form $K_i \psi$, $\bigcirc \psi$, $\psi_1 U \psi_2$ (and $C \psi$) contains at most one free variable.
- By **Definition 4** (p. 6), $G\psi := \neg(\top U \neg\psi)$, $F\psi := \top U \psi$, and $\overline{K}_1\psi := \neg K_1 \neg\psi$; a formula is satisfiable on $\mathcal{C}$ if it holds at some point $(r, n)$ in some $\mathcal{P} \in \mathcal{C}$ (and note $\bigcirc\varphi$ holds at $(r, 0)$ iff $\varphi$ holds at $(r, 1)$).

**Theorem.** *Let $\mathcal{C}$ be any class of quantified interpreted systems satisfying **no learning** (`nl`) — in particular, any of the following Table 1 (p. 7) classes:*
- *Single-agent ($m = 1$, over $\mathcal{L}^1_1$): $\mathsf{QIS}^{\mathrm{nl}}_1$, $\mathsf{QIS}^{\mathrm{nl,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,uis}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_1$ (as well as $\mathsf{QIS}^{\mathrm{nl,uis}}_1$ and $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_1$);*
- *Multi-agent ($m \ge 1$, over $\mathcal{L}^1_m$ and $\mathcal{LC}^1_m$): $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_m$ and $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$ (and likewise $\mathsf{QIS}^{\mathrm{nl}}_m$, $\mathsf{QIS}^{\mathrm{nl,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,uis}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,uis}}_m$).*

*Then the **satisfiability problem** on $\mathcal{C}$ — even restricted to 1-variable monodic sentences over unary predicates (no binary predicates, no equality, no constants) — is **$\Pi_1^0$-hard** (hence **undecidable**), and the **validity problem** is **$\Sigma_1^0$-hard**. Moreover, for every recursively axiomatizable class above (in particular, the `nl`-bearing classes axiomatized in Table 1, p. 7 and §5.5–§5.8, including $\mathsf{QIS}^{\mathrm{nl,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_m$, $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_m$, and $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$, Theorems 8–11, pp. 39–41), satisfiability is **$\Pi_1^0$-complete** and validity is **$\Sigma_1^0$-complete**.*

---

## 2. Proof

We give a polynomial-time many-one reduction from the **$\mathbb{N} \times \mathbb{N}$ Wang tiling problem** (Berger 1966; $\Pi_1^0$-complete via König's lemma): given a finite non-empty set $\mathbf{T}$ of tile types, each with four colours $\mathrm{up}(a), \mathrm{down}(a), \mathrm{left}(a), \mathrm{right}(a)$, decide whether there exists a map $\tau : \mathbb{N} \times \mathbb{N} \to \mathbf{T}$ such that for all $i, j \in \mathbb{N}$,
$$\mathrm{up}(\tau(i, j)) = \mathrm{down}(\tau(i, j + 1)) \qquad\text{and}\qquad \mathrm{right}(\tau(i, j)) = \mathrm{left}(\tau(i + 1, j)).$$

Use only **unary** predicate symbols $E$, $I$, $J$, and $T_a$ ($a \in \mathbf{T}$), and only the single variable $x$. Define $\varphi_{\mathbf{T}} \in \mathcal{L}^1_1$ as the conjunction of the following 17 sentence schemas:

- **Clock axioms (C1)–(C4):**
  - (C1) $K_1 G \forall x\,\bigl(E(x) \to \bigcirc G \neg E(x)\bigr)$
  - (C2) $K_1 \forall x\, F E(x)$
  - (C3) $K_1 G \exists x\, E(x)$
  - (C4) $K_1 G \forall x\,\bigl(E(x) \to K_1 E(x)\bigr)$
- **Consecutive-column axioms (P1)–(P6), (P3'), (P4'):**
  - (P1) $K_1 \bigl(\exists x\, I(x) \;\wedge\; G \forall x\,(I(x) \leftrightarrow \bigcirc I(x))\bigr)$
  - (P2) $K_1 \bigl(\exists x\, J(x) \;\wedge\; G \forall x\,(J(x) \leftrightarrow \bigcirc J(x))\bigr)$
  - (P3) $K_1 G \bigl(\exists x\,(I(x) \wedge E(x)) \to \forall x\,(I(x) \to E(x))\bigr)$
  - (P3') $K_1 G \bigl(\exists x\,(I(x) \wedge E(x)) \to \forall x\,(E(x) \to I(x))\bigr)$
  - (P4) $K_1 G \bigl(\exists x\,(J(x) \wedge E(x)) \to \forall x\,(J(x) \to E(x))\bigr)$
  - (P4') $K_1 G \bigl(\exists x\,(J(x) \wedge E(x)) \to \forall x\,(E(x) \to J(x))\bigr)$
  - (P5) $K_1 \bigl(\neg\exists x\,(J(x) \wedge E(x)) \;\wedge\; G\bigl(\exists x\,(I(x) \wedge E(x)) \leftrightarrow \bigcirc \exists x\,(J(x) \wedge E(x))\bigr)\bigr)$ *(the first conjunct is used only for clarity in $(\Rightarrow)$; $(\Leftarrow)$ uses only the $G$-conjunct)*
  - (P6) $\forall x\, \overline{K}_1 I(x)$
- **Tiling axioms (T1)–(T5):**
  - (T1) $K_1 G \forall x \bigwedge_{a \in \mathbf{T}} \bigl(T_a(x) \to K_1 T_a(x)\bigr)$
  - (T2) $K_1 G \bigwedge_{a \in \mathbf{T}} \bigl(\exists x\,(I(x) \wedge T_a(x)) \to \forall x\,(I(x) \to T_a(x))\bigr)$
  - (T3) $K_1 G \forall x \Bigl(\bigvee_{a \in \mathbf{T}} T_a(x) \;\wedge\; \bigwedge_{a \neq b} \neg(T_a(x) \wedge T_b(x))\Bigr)$
  - (T4) $K_1 G \forall x \bigwedge_{a \in \mathbf{T}} \Bigl(T_a(x) \to \bigcirc \bigvee_{\mathrm{up}(a) = \mathrm{down}(b)} T_b(x)\Bigr)$
  - (T5) $K_1 G \bigwedge_{a \in \mathbf{T}} \Bigl(\exists x\,(I(x) \wedge T_a(x)) \to \exists x\,\bigl(J(x) \wedge \bigvee_{\mathrm{right}(a) = \mathrm{left}(b)} T_b(x)\bigr)\Bigr)$
  *(For any dead tile $a$ with no matching successor $b$, the empty disjunction in (T4)/(T5) abbreviates the 1-variable contradiction $T_a(x) \wedge \neg T_a(x)$.)*

**Monodicity & vocabulary check.** Every subformula in the scope of a modal or temporal operator ($K_1, \overline{K}_1, \bigcirc, G, F$, recalling $G\psi = \neg(\top U \neg\psi)$ and $F\psi = \top U \psi$) is either closed (`0` free variables) or has sole free variable $x$ (`1` free variable). Hence $\bigcirc\varphi_{\mathbf{T}}$ is a 1-variable monodic sentence of $\mathcal{L}^1_1$ (and therefore of $\mathcal{L}^1_m$ and $\mathcal{LC}^1_m$ for all $m \ge 1$), polynomial in $|\mathbf{T}|$. We prove:
$$\mathbf{T} \text{ tiles } \mathbb{N} \times \mathbb{N} \iff \bigcirc\varphi_{\mathbf{T}} \text{ is satisfiable on } \mathcal{C}$$
(and identically for $\varphi_{\mathbf{T}}$ itself; using $\bigcirc\varphi_{\mathbf{T}}$ ensures satisfiability even at time $n = 0$ under `uis`).

### ($\Rightarrow$) Tiling $\implies$ Satisfiability in $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$ (for all $m \ge 1$)

Let $\tau : \mathbb{N} \times \mathbb{N} \to \mathbf{T}$ be a valid tiling. Define $\mathcal{P} = \langle R, D, I \rangle$ with $D := \mathbb{N}$ and $R := \{r_k : k \in \mathbb{N}\}$, where:
- $r_k(0) := \langle \bot, 0, \dots, 0 \rangle$ for all $k \in \mathbb{N}$ (so all runs share the same initial global state: **`uis`** holds!), and
- $r_k(n) := \langle (k, n), n, \dots, n \rangle$ for all $n \ge 1$ (so the environment component $(k, n)$ distinguishes every state $r_k(n)$, while every agent $i \in \{1, \dots, m\}$ has local state $r_k(n)_i = n$).

Thus, for every $i \in \{1, \dots, m\}$, $(r_k, n) \sim_i (r_{k'}, n') \iff n = n'$. Check Definition 3 (p. 5):
- **`sync`:** $(r_k, n) \sim_i (r_{k'}, n') \implies n = n'$.
- **`pr`:** if $n = n' > 0$, choosing $k_0 := n - 1 < n'$ gives $(r_k, n-1) \sim_i (r_{k'}, n-1)$, and the unique $k'$ with $n - 1 < k' \le n$ is $n$, where $(r_k, n) \sim_i (r_{k'}, n)$.
- **`nl`:** if $n = n'$, choosing $k_0 := n + 1 > n'$ gives $(r_k, n+1) \sim_i (r_{k'}, n+1)$, and the unique $k'$ with $n + 1 > k' \ge n$ is $n$, where $(r_k, n) \sim_i (r_{k'}, n)$.
- **`uis`:** $r_k(0) = \langle \bot, 0, \dots, 0 \rangle$ is identical for all $k \in \mathbb{N}$.

Hence $\mathcal{P} \in \mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m \subseteq \mathcal{C}$ for every class $\mathcal{C}$ listed in the Theorem. Define $I(\cdot, r_k(0)) := \emptyset$ for all predicates, and for all $k \in \mathbb{N}$ and $n \ge 1$:
$$I(E, r_k(n)) := \{n - 1\},\quad I(I, r_k(n)) := \{k\},\quad I(J, r_k(n)) := \{k + 1\},\quad I(T_a, r_k(n)) := \{d \in \mathbb{N} : \tau(d, n - 1) = a\}.$$
All 17 schemas of $\varphi_{\mathbf{T}}$ hold at $(\mathcal{P}, r_0, 1)$ (so $(\mathcal{P}, r_0, 0) \models \bigcirc\varphi_{\mathbf{T}}$):
- **(C1)–(C4):** For every $(r_k, 1 + j) \sim_1 (r_0, 1)$ ($j \ge 0$), $d \in I(E, r_k(1+j)) \iff d = j$, which is unique per $d$, exists for every $j$, and is independent of $k$.
- **(P1)–(P4), (P3'), (P4'):** On every $(r_k, 1 + j)$, $I = \{k\}$ and $J = \{k + 1\}$ are non-empty time-rigid singletons, so $\exists x(I\wedge E) \iff j = k$ implies $I = \{k\} = E$, and similarly for $J = \{k+1\}$.
- **(P5):** At $(r_k, 1)$, $k + 1 \neq 0$, so $\neg\exists x(J(x)\wedge E(x))$; for all $j \ge 0$, $j = k \iff j + 1 = k + 1$.
- **(P6):** For every $d \in \mathbb{N}$, $(r_0, 1) \sim_1 (r_d, 1)$ and $d \in I(I, r_d(1)) = \{d\}$.
- **(T1)–(T2):** $I(T_a, r_k(n))$ does not depend on $k$, and $I(I, r_k(n)) = \{k\}$ is a singleton.
- **(T3)–(T5):** Follow directly because $\tau$ assigns a unique tile to each $(d, j)$ with $\mathrm{up}(\tau(d, j)) = \mathrm{down}(\tau(d, j+1))$ and $\mathrm{right}(\tau(k, j)) = \mathrm{left}(\tau(k+1, j))$.

### ($\Leftarrow$) Satisfiability in $\mathsf{QIS}^{\mathrm{nl}}_1$ $\implies$ Tiling

Because $\bigcirc\varphi_{\mathbf{T}}$ mentions only $K_1$, forgetting agents $2, \dots, m$ from any model in $\mathcal{C}$ yields a model $\mathcal{P} = \langle R, D, I \rangle \in \mathsf{QIS}^{\mathrm{nl}}_1$ satisfying $\varphi_{\mathbf{T}}$ at some point $(r_0, n_0)$ (with $n_0 \ge 1$). Set $S_0 := \{(r, s) \in R \times \mathbb{N} : (r_0, n_0) \sim_1 (r, s)\}$.

**Step 1 (Clock synchronization from `nl` alone).** We prove by induction on $j \in \mathbb{N}$ that for every $(r, s) \in S_0$:
$$(r_0, n_0 + j) \sim_1 (r, s + j). \tag{1}$$
- *Base case ($j = 0$):* immediate from $(r, s) \in S_0$.
- *Inductive step:* Assume $(r_0, n_0 + j) \sim_1 (r, s + j)$. Since $(r_0, n_0) \sim_1 (r, s)$, schemas (C1), (C3), (C4) hold at both $(r_0, n_0)$ and $(r, s)$, hence at all times $\ge n_0$ on $r_0$ and $\ge s$ on $r$. Apply **`nl`** (Definition 3, p. 5) to $(r_0, n_0 + j) \sim_1 (r, s + j)$:
  1. If $(r_0, n_0 + j + 1) \sim_1 (r, s + j)$: by (C3), choose $d \in D$ with $(r_0, n_0 + j) \models E(d)$. Two applications of (C4) (using symmetry of $\sim_1$) give $(r, s + j) \models E(d)$ and then $(r_0, n_0 + j + 1) \models E(d)$, contradicting (C1) at $(r_0, n_0 + j)$.
  2. Otherwise, there exists $k > s + j$ such that $(r_0, n_0 + j + 1) \sim_1 (r, k)$ and $(r_0, n_0 + j) \sim_1 (r, k')$ for all $k'$ with $s + j \le k' < k$. If $k > s + j + 1$, then $k' := s + j + 1$ yields $(r_0, n_0 + j) \sim_1 (r, s + j + 1)$; choosing $d$ with $(r_0, n_0 + j) \models E(d)$, (C4) gives both $(r, s + j) \models E(d)$ and $(r, s + j + 1) \models E(d)$, contradicting (C1) at $(r, s + j)$. Therefore $k = s + j + 1$, proving (1).

**Step 2 (Surjective run-independent clock $t : D \to \mathbb{N}$).** For every $(r, s) \in S_0$ and every $d \in D$, (C2) and (C1) yield a unique $j \in \mathbb{N}$ with $(r, s + j) \models E(d)$, denoted $t_{r,s}(d)$. By (1) and (C4), $(r_0, n_0 + j) \models E(d) \iff (r, s + j) \models E(d)$, so $t_{r,s}(d) = t_{r_0, n_0}(d) =: t(d)$ is independent of $(r, s) \in S_0$. By (C3) at $(r_0, n_0 + j)$, every $j \in \mathbb{N}$ has some $d \in D$ with $t(d) = j$, so $t : D \to \mathbb{N}$ is surjective.

**Step 3 (Saturated consecutive columns).** Fix any $(r, s) \in S_0$; schemas (P1)–(P5), (P3'), (P4') hold at $(r, s)$. By (P1), pick $d_0 \in D$ with $(r, s + j) \models I(d_0)$ for all $j \in \mathbb{N}$, and define $i(r, s) := t(d_0) \in \mathbb{N}$. For every $d \in D$ and $j \in \mathbb{N}$:
- If $(r, s + j) \models I(d)$, time-rigidity (P1) gives $(r, s + i(r,s)) \models I(d)$; since $(r, s + i(r,s)) \models I(d_0) \wedge E(d_0)$, (P3) gives $(r, s + i(r,s)) \models E(d)$, hence $t(d) = i(r, s)$.
- Conversely, if $t(d) = i(r, s)$, then $(r, s + i(r,s)) \models I(d_0) \wedge E(d_0)$ and $(r, s + i(r,s)) \models E(d)$, so (P3') gives $(r, s + i(r,s)) \models I(d)$, and time-rigidity (P1) gives $(r, s + j) \models I(d)$.

Thus $(r, s + j) \models I(d) \iff t(d) = i(r, s)$ for all $j \in \mathbb{N}, d \in D$. Symmetrically, (P2), (P4), (P4') yield $j(r, s) \in \mathbb{N}$ such that $(r, s + j) \models J(d) \iff t(d) = j(r, s)$ for all $j \in \mathbb{N}, d \in D$. Evaluating (P5) at $j = i(r, s)$, $(r, s + i(r,s)) \models \exists x(I(x)\wedge E(x))$ (via $d_0$) forces $(r, s + i(r,s) + 1) \models \exists x(J(x)\wedge E(x))$, so $j(r, s) = i(r, s) + 1$. Finally, for every $i \in \mathbb{N}$, picking $d_i \in D$ with $t(d_i) = i$ (Step 2) and applying (P6) at $(r_0, n_0)$ yields $(r_i, s_i) \in S_0$ with $(r_i, s_i) \models I(d_i)$, hence $i(r_i, s_i) = i$ and $j(r_i, s_i) = i + 1$.

**Step 4 (Extracting $\tau : \mathbb{N} \times \mathbb{N} \to \mathbf{T}$).** For each $(i, j) \in \mathbb{N} \times \mathbb{N}$, pick $d \in D$ with $t(d) = i$ and define $\tau(i, j) := a$ for the unique $a \in \mathbf{T}$ with $(r_0, n_0 + j) \models T_a(d)$ (guaranteed by (T3)).
- *Well-definedness:* If $t(d') = i$ as well, then $(r_i, s_i + j) \models I(d) \wedge I(d')$. By (1) and (T1), $(r_i, s_i + j) \models T_a(d)$; by (T2) at $(r_i, s_i + j)$, $(r_i, s_i + j) \models T_a(d')$; by (1) and (T1) (symmetry of $\sim_1$), $(r_0, n_0 + j) \models T_a(d')$.
- *Vertical matching:* For any $(i, j)$ and $d$ with $t(d) = i$, (T4) at $(r_0, n_0 + j)$ yields $(r_0, n_0 + j + 1) \models T_b(d)$ with $\mathrm{up}(\tau(i, j)) = \mathrm{down}(b)$, so $\tau(i, j + 1) = b$.
- *Horizontal matching:* For any $(i, j)$ and $d$ with $t(d) = i$, (1) and (T1) give $(r_i, s_i + j) \models I(d) \wedge T_{\tau(i,j)}(d)$. By (T5) at $(r_i, s_i + j)$, there exists $d' \in D$ with $(r_i, s_i + j) \models J(d') \wedge T_b(d')$ where $\mathrm{right}(\tau(i, j)) = \mathrm{left}(b)$. Then $t(d') = j(r_i, s_i) = i + 1$, and (1)+(T1) give $(r_0, n_0 + j) \models T_b(d')$, so $\tau(i + 1, j) = b$.

Therefore $\tau$ is a valid $\mathbb{N} \times \mathbb{N}$ tiling for $\mathbf{T}$. For recursively axiomatizable classes (Table 1, p. 7; Theorems 8–11, pp. 39–41), validity is recursively enumerable ($\Sigma_1^0$) and satisfiability is co-r.e. ($\Pi_1^0$), establishing exact completeness. $\square$

---

## 3. Relation to Prior Work

- **Halpern & Vardi (1989, *JCSS* **38**) and Halpern, van der Meyden, & Vardi (2004, *SICOMP* **33**):** Prove propositional $\mathcal{PL}_1$ satisfiability is decidable on all `QIS_1` classes (Table 1, p. 7). Our Theorem shows that adding just one first-order variable (`x`) and unary predicates jumps all `nl`-bearing classes to undecidability ($\Pi_1^0$-complete).
- **Hodkinson, Wolter, & Zakharyaschev (2000, *APAL* **106**; 2003, *TIME-ICTL 2003*) and Wolter & Zakharyaschev (2001, *JSL* **66**; 2002, *APAL* **118**):** Study interaction-free monodic temporal and epistemic logics (decidable without equality).
- **Hirsch, Hodkinson, & Kurucz (2002, *JSL*):** Establish undecidability of 3-dimensional products $K^3 \dots S5^3$ (distinct from temporal-epistemic $\mathsf{QIS}^{\mathrm{nl}}_1$ / $S5^2 \times \mathrm{LTL}$).
- **Residual note:** Gabbay, Kurucz, Wolter, & Zakharyaschev (*Many-Dimensional Modal Logics*, 2003, Ch. 13.2) is cited in Belardinelli & Lomuscio (2012, p. 17) — which nevertheless states §6 (p. 41) as open — and was not directly inspected due to paywall; likewise Gabelaia et al. (2005, `PTL × spatial`) was not directly inspected.

---

## 4. Exact Verification & AST Audit

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/verify.py
```

[verify.py](verify.py) is strictly deterministic and pure-integer (no floats, complex numbers, division, floor-division, modulo, exponentiation, shifts, or bitwise operators), with an internal AST self-audit (`imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, string literals used strictly for formula tags, predicate/variable identifiers, and diagnostic output). It verifies:
1. All `17` axiom schemas of $\varphi_{\mathbf{T}}$ are closed, 1-variable (`x`), unary-only, equality-free, constant-free, and strictly monodic (`MAX_FV=1`);
2. The `QIS^{nl,pr,sync,uis}_2` witness (`uis` at $n = 0$, evaluation at $n_0 = 1$) satisfies `uis`, `sync`, `pr`, `nl`, and the $3 \times 3$ tiling axioms (while single-cell vertical/horizontal defects fail `(T4)`/`(T5)`);
3. Asynchronous `nl` clock synchronization from $(r_0, 1) \sim_1 (r_1, 3)$ uniquely forces `(3, 4, 5)` among all monotone sequences in `{3..7}`.
*(Note: check 2 verifies the algebraic step rule rather than simulating predicates `E, C1, C3, C4`, and its vertical/horizontal defect checks mutate single cells.)*

Verbatim stdout (`exit 0`):
```text
AST_SELF_AUDIT=PASS nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | AXIOMS=17 MAX_FV=1 QIS_TILING_OK=(True,False,False) NL_SHIFTS=[(3, 4, 5)] | ALL_CHECKS_PASSED
```

---

## 5. Scope and Non-Claims

- **Covers** all `nl`-bearing classes in Table 1 (p. 7) of Belardinelli & Lomuscio (2012) — including $\mathsf{QIS}^{\mathrm{nl}}_1$, $\mathsf{QIS}^{\mathrm{nl,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,uis}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_1$, $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_1$ ($\mathcal{L}^1_1$) and $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$ for all $m \ge 1$ ($\mathcal{L}^1_m$ and $\mathcal{LC}^1_m$).
- **Does not cover:** (i) the `pr`-without-`nl` classes $\mathsf{QIS}^{\mathrm{pr}}_1$, $\mathsf{QIS}^{\mathrm{pr,uis}}_1$, $\mathsf{QIS}^{\mathrm{pr,sync}}_1$, $\mathsf{QIS}^{\mathrm{pr,sync,uis}}_1$ (where Step 1's `nl` induction does not apply), (ii) the interaction-free row ($\mathsf{QIS}_m$, $\mathsf{QIS}^{\mathrm{sync}}_m$, $\mathsf{QIS}^{\mathrm{uis}}_m$, $\mathsf{QIS}^{\mathrm{sync,uis}}_m$), (iii) finite-domain model checking, or (iv) branching-time / explicit-knowledge extensions noted in §6.
- **Note on Table 1 completeness claims:** In Table 1 (p. 7) of Belardinelli & Lomuscio (2012), the multi-agent classes $\mathsf{QIS}^{\mathrm{nl}}_m$, $\mathsf{QIS}^{\mathrm{nl,pr}}_m$, $\mathsf{QIS}^{\mathrm{nl,sync}}_m$, and $\mathsf{QIS}^{\mathrm{nl,pr,sync}}_m$ are axiomatized (`✓`) for $\mathcal{L}^1_m$ (hence exact $\Pi_1^0$- / $\Sigma_1^0$-completeness holds over $\mathcal{L}^1_m$) but unaxiomatized (`✗`) for $\mathcal{LC}^1_m$ with $m \ge 2$ (where our Theorem gives $\Pi_1^0$- / $\Sigma_1^0$-hardness; note also the paper's minor typographical omission of `5` in Theorem 11's name $\mathsf{QKT}^{1,4}_m$ for $\mathsf{QKT}^{1,4,5}_m$).
- **Disclaimer:** Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
