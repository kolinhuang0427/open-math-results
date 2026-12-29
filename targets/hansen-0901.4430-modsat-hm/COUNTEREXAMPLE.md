# Counterexample: Modally Saturated Neighbourhood Models Do Not Form a Hennessy–Milner Class

**Target:** `arXiv:0901.4430v4` (Helle Hvid Hansen, Clemens Kupke, and Eric Pacuit, *"Neighbourhood Structures: Bisimilarity and Basic Model Theory"*, *LMCS* **5**(2:2):1–38, 2009, `doi:10.2168/LMCS-5(2:2)2009`), `final-lmcs.tex` `L2782–2788`.

We refute **both** the conjecture at `L2784–2788` (that modal equivalence is a congruence on $\mathcal{M} + \mathcal{N}$ whenever $\mathcal{M}$ and $\mathcal{N}$ are modally saturated) **and** the question at `L2782–2783` (whether the class of all modally saturated neighbourhood models is a Hennessy–Milner class).

---

## 1. The Counterexample $(\mathcal{M}, \mathcal{N})$

Let $\mathrm{At} = \{p_j \mid j \in \omega\}$ be the fixed set of atomic propositions (`L707`). (In fact, only $p_0, p_1$ are ever made true, so the construction works for any set of propositions of size at least $2$.)

- **Model $\mathcal{M} = (S_M, \nu_M, V_M)$ (2 states):**
  - $S_M := \{a, b\}$.
  - $\nu_M(a) := \{\{b\}\}$ and $\nu_M(b) := \emptyset$.
  - $V_M(p_0) := \{a\}$, and $V_M(p_j) := \emptyset$ for all $j \ge 1$.

- **Model $\mathcal{N} = (S_N, \nu_N, V_N)$ (countably infinite):**
  - Set $C := \{c_k : k \in \mathbb{N}\} \cup \{c_\omega\}$ (where $\mathbb{N} = \{0, 1, 2, \dots\}$ and all elements are pairwise distinct and disjoint from $\{a, b, a', b'\}$), and $S_N := \{a', b'\} \cup C$.
  - Define the family $\mathcal{F} \subseteq \mathcal{P}(C)$ of finite-or-cofinite subsets anchored at $c_\omega$:
    $$\mathcal{F} := \bigl\{Y \subseteq C : Y \text{ is a finite subset of } \{c_k : k \in \mathbb{N}\},\text{ or } C \setminus Y \text{ is a finite subset of } \{c_k : k \in \mathbb{N}\}\bigr\}.$$
    Equivalently, $Y \in \mathcal{F}$ iff either ($c_\omega \notin Y$ and $Y$ is finite) or ($c_\omega \in Y$ and $C \setminus Y$ is finite).
  - Neighbourhood function $\nu_N : S_N \to \mathcal{P}(\mathcal{P}(S_N))$:
    $$\begin{aligned}
    \nu_N(a') &:= \bigl\{\{b'\} \cup Y : Y \in \mathcal{F}\bigr\}, \\
    \nu_N(b') &:= \emptyset, \\
    \nu_N(c_\omega) &:= \emptyset, \\
    \nu_N(c_0) &:= \{S_N\}, \\
    \nu_N(c_k) &:= \{\{c_{k-1}\}\} \quad \text{for all } k \ge 1.
    \end{aligned}$$
  - Valuation $V_N : \mathrm{At} \to \mathcal{P}(S_N)$:
    $$V_N(p_0) := \{a'\}, \qquad V_N(p_1) := C, \qquad V_N(p_j) := \emptyset \quad \text{for all } j \ge 2.$$

Note that $\mathcal{M}$ and $\mathcal{N}$ have disjoint state sets, so $S_M + S_N = S_M \cup S_N$.

---

## 2. Verification of Modal Saturation

Define the modal depth $\mathrm{md}(\varphi)$ of $\varphi \in \mathcal{L}$ inductively by $\mathrm{md}(\bot) = \mathrm{md}(p_j) = 0$, $\mathrm{md}(\neg\psi) = \mathrm{md}(\psi)$, $\mathrm{md}(\psi_1 \wedge \psi_2) = \max(\mathrm{md}(\psi_1), \mathrm{md}(\psi_2))$, and $\mathrm{md}(\Box\psi) = \mathrm{md}(\psi) + 1$.

**Lemma 1 (Modal-depth stabilization on $C$).** *For every $\varphi \in \mathcal{L}$ and every $k \in \mathbb{N}$ with $k > \mathrm{md}(\varphi)$, we have $\mathcal{N}, c_k \models \varphi \iff \mathcal{N}, c_\omega \models \varphi$. Consequently, $\llbracket \varphi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ for every $\varphi \in \mathcal{L}$.*

*Proof.* We induct on the structure of $\varphi$.
- $\varphi = \bot$: false at both $c_k$ and $c_\omega$.
- $\varphi = p_j$: since $c_k, c_\omega \in C$, both satisfy $p_1$ and both refute $p_j$ for $j \neq 1$.
- $\varphi = \neg\psi$ or $\varphi = \psi_1 \wedge \psi_2$: immediate from the induction hypothesis, since $k > \mathrm{md}(\varphi)$ implies $k > \mathrm{md}(\psi)$ (respectively, $k > \mathrm{md}(\psi_1)$ and $k > \mathrm{md}(\psi_2)$).
- $\varphi = \Box\psi$: suppose $k > \mathrm{md}(\Box\psi) = \mathrm{md}(\psi) + 1$. Then $k \ge 2$ and $k - 1 > \mathrm{md}(\psi)$. Since $\nu_N(c_\omega) = \emptyset$, we have $\mathcal{N}, c_\omega \not\models \Box\psi$. On the other hand, since $k \ge 1$, $\nu_N(c_k) = \{\{c_{k-1}\}\}$, so $\mathcal{N}, c_k \models \Box\psi$ iff $\llbracket \psi \rrbracket^{\mathcal{N}} = \{c_{k-1}\}$. By the induction hypothesis applied to $\psi$ at $k - 1$ and $k$ (both strictly larger than $\mathrm{md}(\psi)$),
  $$\mathcal{N}, c_{k-1} \models \psi \iff \mathcal{N}, c_\omega \models \psi \iff \mathcal{N}, c_k \models \psi.$$
  Since $c_\omega \neq c_{k-1}$, the truth set $\llbracket \psi \rrbracket^{\mathcal{N}}$ cannot equal the singleton $\{c_{k-1}\}$ (if $c_{k-1} \in \llbracket \psi \rrbracket^{\mathcal{N}}$ then $c_\omega \in \llbracket \psi \rrbracket^{\mathcal{N}}$ as well). Therefore $\mathcal{N}, c_k \not\models \Box\psi$, agreeing with $c_\omega$.

For the consequence, let $d := \mathrm{md}(\varphi)$. If $\mathcal{N}, c_\omega \not\models \varphi$, then $\llbracket \varphi \rrbracket^{\mathcal{N}} \cap C \subseteq \{c_0, \dots, c_d\}$, which is a finite subset of $\{c_k : k \in \mathbb{N}\}$. If $\mathcal{N}, c_\omega \models \varphi$, then $C \setminus \llbracket \varphi \rrbracket^{\mathcal{N}} \subseteq \{c_0, \dots, c_d\}$, which is a finite subset of $\{c_k : k \in \mathbb{N}\}$. In either case, $\llbracket \varphi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$. $\square$

**Lemma 2 (Modal saturation).** *Both $\mathcal{M}$ and $\mathcal{N}$ are modally saturated (in fact, for every state $s$ and every neighbourhood $U \in \nu(s)$, both $U$ and its complement are modally compact).*

*Proof.*
For $\mathcal{M}$: $S_M = \{a, b\}$ is finite, so every subset of $S_M$ is modally compact (`L2695`), hence $\mathcal{M}$ is modally saturated.

For $\mathcal{N}$: first note that every finite subset of $S_N$ is modally compact. Next, we claim that **every subset $A \subseteq S_N$ with $c_\omega \in A$ is modally compact**. Indeed, let $\Psi \subseteq \mathcal{L}$ be finitely satisfiable in $A$. If $\mathcal{N}, c_\omega \models \psi$ for all $\psi \in \Psi$, then $\Psi$ is satisfied at $c_\omega \in A$. Otherwise, pick $\psi^* \in \Psi$ with $\mathcal{N}, c_\omega \not\models \psi^*$, and let $d := \mathrm{md}(\psi^*)$. By Lemma 1, $\llbracket \psi^* \rrbracket^{\mathcal{N}} \cap C \subseteq \{c_0, \dots, c_d\}$, so the set
$$F := A \cap \llbracket \psi^* \rrbracket^{\mathcal{N}} \subseteq \{a', b', c_0, \dots, c_d\}$$
is finite. If no state in $F$ satisfied all of $\Psi$, then for each $x \in F$ we could choose $\psi_x \in \Psi$ with $\mathcal{N}, x \not\models \psi_x$; the finite subset $\Psi_0 := \{\psi^*\} \cup \{\psi_x : x \in F\} \subseteq_\omega \Psi$ would then have no satisfying state in $A$ (any state satisfying $\psi^*$ lies in $F$, and thus fails $\psi_x$), contradicting finite satisfiability of $\Psi$ in $A$. (If $F = \emptyset$, $\{\psi^*\}$ alone fails in $A$, the same contradiction.) Hence some $x \in F \subseteq A$ satisfies all of $\Psi$.

Now check every $s \in S_N$ and every $U \in \nu_N(s)$:
- $s \in \{b', c_\omega\}$: $\nu_N(s) = \emptyset$, vacuous.
- $s = c_0$: $U = S_N$ contains $c_\omega$; $S_N \setminus U = \emptyset$ is finite. Both are modally compact.
- $s = c_k$ ($k \ge 1$): $U = \{c_{k-1}\}$ is finite; $S_N \setminus U$ contains $c_\omega$. Both are modally compact.
- $s = a'$: $U = \{b'\} \cup Y$ for some $Y \in \mathcal{F}$, and $S_N \setminus U = \{a'\} \cup (C \setminus Y)$.
  - If $Y$ is a finite subset of $\{c_k : k \in \mathbb{N}\}$, then $U$ is finite and $c_\omega \in C \setminus Y \subseteq S_N \setminus U$. Both are modally compact.
  - If $C \setminus Y$ is a finite subset of $\{c_k : k \in \mathbb{N}\}$, then $c_\omega \in Y \subseteq U$ and $S_N \setminus U$ is finite. Both are modally compact.

Thus $\mathcal{N}$ is modally saturated. $\square$

---

## 3. Modal Equivalence Classes of $\mathcal{M} + \mathcal{N}$

**Lemma 3.**
1. *$\mathcal{M}, a \equiv \mathcal{N}, a'$ and $\mathcal{M}, b \equiv \mathcal{N}, b'$.*
2. *The modal equivalence classes of $\mathcal{M} + \mathcal{N}$ are precisely $\{a, a'\}$, $\{b, b'\}$, $\{c_k\}$ ($k \in \mathbb{N}$), and $\{c_\omega\}$.*

*Proof.*
**(1)** We prove simultaneously by structural induction on $\varphi \in \mathcal{L}$ that
$$(\mathcal{M}, a \models \varphi \iff \mathcal{N}, a' \models \varphi) \quad \text{and} \quad (\mathcal{M}, b \models \varphi \iff \mathcal{N}, b' \models \varphi).$$
- $\varphi = \bot$: false at all four states.
- $\varphi = p_j$: $a$ and $a'$ both satisfy $p_0$ and refute $p_j$ ($j \ge 1$); $b$ and $b'$ both refute all $p_j$ ($j \ge 0$).
- $\varphi = \neg\psi$ or $\varphi = \psi_1 \wedge \psi_2$: immediate from the induction hypothesis.
- $\varphi = \Box\psi$:
  - For $b$ and $b'$: $\nu_M(b) = \emptyset = \nu_N(b')$, so both refute $\Box\psi$.
  - For $a$ and $a'$: we have
    $$\mathcal{M}, a \models \Box\psi \iff \llbracket \psi \rrbracket^{\mathcal{M}} = \{b\} \iff (\mathcal{M}, a \not\models \psi \text{ and } \mathcal{M}, b \models \psi).$$
    By the induction hypothesis, this holds iff $(\mathcal{N}, a' \not\models \psi \text{ and } \mathcal{N}, b' \models \psi)$. Since Lemma 1 guarantees $\llbracket \psi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}$ for *every* formula $\psi \in \mathcal{L}$, we have
    $$\llbracket \psi \rrbracket^{\mathcal{N}} \in \nu_N(a') \iff \bigl(\llbracket \psi \rrbracket^{\mathcal{N}} \cap \{a', b'\} = \{b'\} \text{ and } \llbracket \psi \rrbracket^{\mathcal{N}} \cap C \in \mathcal{F}\bigr) \iff (\mathcal{N}, a' \not\models \psi \text{ and } \mathcal{N}, b' \models \psi).$$
    Therefore $\mathcal{M}, a \models \Box\psi \iff \mathcal{N}, a' \models \Box\psi$.

**(2)** Since the inclusion maps $\iota_1 : \mathcal{M} \to \mathcal{M} + \mathcal{N}$ and $\iota_2 : \mathcal{N} \to \mathcal{M} + \mathcal{N}$ are bounded morphisms (hence preserve modal truth, `L2564`), part (1) yields $a \equiv a'$ and $b \equiv b'$ in $\mathcal{M} + \mathcal{N}$, and all distinctness checks reduce to $\mathcal{M}$ and $\mathcal{N}$:
- $p_0$ separates $\{a, a'\}$ from $\{b, b'\} \cup C$.
- $p_1$ separates $C$ from $\{a, a', b, b'\}$.
- Define $\delta_0 := p_1 \wedge \Box\top$ and $\delta_k := p_1 \wedge \Box\delta_{k-1}$ for all $k \ge 1$. We prove by induction on $k$ that $\llbracket \delta_k \rrbracket^{\mathcal{N}} = \{c_k\}$:
  - Base $k = 0$: states outside $C$ fail $p_1$. Within $C$, $\llbracket \top \rrbracket^{\mathcal{N}} = S_N$; we have $S_N \in \nu_N(c_0) = \{S_N\}$, $S_N \notin \nu_N(c_\omega) = \emptyset$, and for every $j \ge 1$, $S_N \notin \nu_N(c_j) = \{\{c_{j-1}\}\}$ since $|S_N| > 1$. Hence $\llbracket \delta_0 \rrbracket^{\mathcal{N}} = \{c_0\}$.
  - Step $k \ge 1$: by IH, $\llbracket \delta_{k-1} \rrbracket^{\mathcal{N}} = \{c_{k-1}\}$. States outside $C$ fail $p_1$. Within $C$, $\{c_{k-1}\} \notin \nu_N(c_\omega) = \emptyset$, $\{c_{k-1}\} \notin \nu_N(c_0) = \{S_N\}$ (since $|S_N| > 1$), and for $j \ge 1$, $\{c_{k-1}\} \in \nu_N(c_j) = \{\{c_{j-1}\}\}$ iff $j = k$. Hence $\llbracket \delta_k \rrbracket^{\mathcal{N}} = \{c_k\}$.

Thus every $c_k$ ($k \in \mathbb{N}$) is uniquely defined within $\mathcal{M} + \mathcal{N}$ by $\delta_k$, and $c_\omega$ is the unique state in $\llbracket p_1 \rrbracket^{\mathcal{M}+\mathcal{N}}$ satisfying $\neg\delta_k$ for all $k \in \mathbb{N}$. Hence the modal equivalence classes of $\mathcal{M} + \mathcal{N}$ are precisely $\{a, a'\}$, $\{b, b'\}$, $\{c_k\}$ ($k \in \mathbb{N}$), and $\{c_\omega\}$. $\square$

---

## 4. Refutation of `L2782–2788`

**Theorem 1.** *Let $\mathcal{M}, \mathcal{N}$ be the modally saturated neighbourhood models defined in Section 1. Then:*
1. *Modal equivalence $\equiv$ is **not** a congruence on $\mathcal{M} + \mathcal{N}$ (refuting the conjecture at `L2784–2788`).*
2. *$\mathcal{M}, a$ and $\mathcal{N}, a'$ are modally equivalent but **not** behaviourally equivalent ($\mathcal{M}, a \not\rightleftharpoons_b \mathcal{N}, a'$). Therefore, the class of all modally saturated neighbourhood models is **not** a Hennessy–Milner class (answering `L2782–2783` negatively).*

*Proof.* Define the subset
$$X := \{b, b'\} \cup \{c_{2k} : k \in \mathbb{N}\} \subseteq S_M + S_N.$$
By Lemma 3(2), $X = \{b, b'\} \cup \bigcup_{k \in \mathbb{N}} \{c_{2k}\}$ is a union of modal equivalence classes of $\mathcal{M} + \mathcal{N}$, so $X$ is **modally coherent** in $\mathcal{M} + \mathcal{N}$.

By Definition `d:disjointunion` (`L1032–1043`):
- $X \cap S_M = \{b\} \in \nu_M(a)$, so $X \in \nu(a)$.
- $X \cap S_N = \{b'\} \cup \{c_{2k} : k \in \mathbb{N}\}$. The set $Y_0 := \{c_{2k} : k \in \mathbb{N}\} \subseteq C$ is infinite, and its complement $C \setminus Y_0 = \{c_{2k+1} : k \in \mathbb{N}\} \cup \{c_\omega\}$ is also infinite, so $Y_0 \notin \mathcal{F}$. Therefore $X \cap S_N \notin \nu_N(a')$, and hence $X \notin \nu(a')$.

**(1)** Since $a \equiv a'$ in $\mathcal{M} + \mathcal{N}$ (Lemma 3(2)) and $X$ is modally coherent with $X \in \nu(a)$ and $X \notin \nu(a')$, condition `(c2)` of `eq:modeq-congruence` (`L2608–2609`) fails. Thus $\equiv$ is not a congruence on $\mathcal{M} + \mathcal{N}$.

**(2)** Suppose for contradiction that $\mathcal{M}, a \rightleftharpoons_b \mathcal{N}, a'$, i.e., there exist a neighbourhood model $\mathcal{Z} = (Z, \nu_Z, V_Z)$ and bounded morphisms $f_1 : \mathcal{M} \to \mathcal{Z}$ and $f_2 : \mathcal{N} \to \mathcal{Z}$ with $f_1(a) = f_2(a')$. (Equivalently, $\langle a, a' \rangle$ belongs to the behavioural equivalence relation given by a cospan in $\mathrm{Coalg}(2^2(-) \times \mathcal{P}(\mathrm{At}))$.) By the universal property of the disjoint union (`L1044–1051`), there is a bounded morphism $f : \mathcal{M} + \mathcal{N} \to \mathcal{Z}$ with $f(a) = f_1(a) = f_2(a') = f(a')$.

Because bounded morphisms preserve truth of all $\mathcal{L}$-formulas, $f(x) = f(y)$ implies $x \equiv y$ in $\mathcal{M} + \mathcal{N}$. Since $X$ is $\equiv$-coherent, it follows that $f^{-1}[f[X]] = X$: clearly $X \subseteq f^{-1}[f[X]]$, and if $x \in f^{-1}[f[X]]$ then $f(x) = f(y)$ for some $y \in X$, so $x \equiv y$, whence $x \in X$.

Applying the bounded-morphism condition (`L799–801`: $W \in \nu_Z(f(s)) \iff f^{-1}[W] \in \nu(s)$) to $W := f[X] \subseteq Z$ gives:
$$f[X] \in \nu_Z(f(a)) \iff X \in \nu(a) \quad (\text{true}),$$
$$f[X] \in \nu_Z(f(a')) \iff X \in \nu(a') \quad (\text{false}),$$
contradicting $f(a) = f(a')$. Hence $\mathcal{M}, a \not\rightleftharpoons_b \mathcal{N}, a'$. Together with Lemma 3(1) ($\mathcal{M}, a \equiv \mathcal{N}, a'$), this shows that the class of all modally saturated neighbourhood models is not a Hennessy–Milner class. $\square$

---

## 5. Non-Claims and Remarks

- In `0901.4430v4` `Proposition prop:m-satur-mod-congr` (`L2753–2759`), modal equivalence *is* a congruence on any *single* modally saturated model. Our counterexample does not contradict that result: on $\mathcal{N}$ alone, every modally coherent $U \in \nu_N(a')$ is of the form $\{b'\} \cup Y$ with $Y \in \mathcal{F}$, which is modally definable (using $p_0, p_1$, and finitely many $\delta_k$). The obstruction arises precisely because $X \cap S_N$ is modally coherent in $\mathcal{M} + \mathcal{N}$ (where $C$ consists of singletons) yet fails to lie in $\mathcal{F}$ (i.e., fails to be definable in $\mathcal{N}$).
- The open comparison in `Remark rem:mon-m-saturation` (`L2825–2836`) between monotonic modal saturation and neighbourhood modal saturation is not addressed here (as $\nu_N(a')$ is not upward-closed).
- Note that the exact same proof works with $\mathrm{At}$ replaced by any set of atomic propositions of cardinality at least $2$ (only $p_0$ and $p_1$ are used).
