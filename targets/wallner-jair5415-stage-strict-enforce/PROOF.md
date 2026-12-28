# Proof: Strict Extension Enforcement for Stage Semantics is $\Sigma_2^P$-Complete

**Target:** `wallner-jair5415-stage-strict-enforce`
**Source:** Johannes P. Wallner, Andreas Niskanen, and Matti Järvisalo, *Complexity Results and Algorithms for Extension Enforcement in Abstract Argumentation*, *Journal of Artificial Intelligence Research* **60** (2017), 1–40 (`doi:10.1613/jair.5415`, `jair:11080/26265`), Section 3.2 (Corollary 10 & Conjecture, pp. 17–18 / PDF pp. 17–18).
**Answer:** **$\Sigma_2^P$-complete** (confirming the conjecture of Wallner, Niskanen, & Järvisalo, 2017, p. 17 — *"the only missing piece in the complexity map"*).

---

## 1. Exact Problem Statement

Following Wallner, Niskanen, & Järvisalo (2017, pp. 4–5, 17–18; self-attacks $(a, a) \in R$ are permitted, as in Definition 4 p. 14, Figure 9 p. 18, and Theorem 9 p. 33):

- An **argumentation framework (AF)** is a finite directed graph $F = (A, R)$ with $R \subseteq A \times A$.
- A subset $S \subseteq A$ is **conflict-free** in $F$ ($S \in \mathrm{cf}(F)$) if $(a, b) \notin R$ for all $a, b \in S$ (including $a = b$).
- The **range** of $S$ in $F$ is $S_F^+ := S \cup \{b \in A : \exists a \in S,\, (a, b) \in R\}$.
- A set $S \subseteq A$ is a **stage extension** of $F$ ($S \in \mathrm{stg}(F)$) if $S \in \mathrm{cf}(F)$ and there is no $S' \in \mathrm{cf}(F)$ with $S_F^+ \subsetneq (S')_F^+$.
- **Strict extension enforcement under stage semantics:** Given an AF $F = (A, R)$, a target set $T \subseteq A$, and an integer $k \ge 0$, does there exist a relation $R' \subseteq A \times A$ with symmetric difference $|R \triangle R'| \le k$ such that $T \in \mathrm{stg}((A, R'))$?

**Theorem 1.** *Strict extension enforcement under stage semantics is $\Sigma_2^P$-complete.*

---

## 2. Membership in $\Sigma_2^P$

Membership in $\Sigma_2^P$ is already established by Corollary 10 (Wallner et al., 2017, p. 17): nondeterministically guess $R' \subseteq A \times A$, verify $|R \triangle R'| \le k$ and $T \in \mathrm{cf}((A, R'))$ in polynomial time, and query a $\mathrm{coNP}$ oracle to verify that no $S \in \mathrm{cf}((A, R'))$ satisfies $T_{F'}^+ \subsetneq S_{F'}^+$ (equivalently, stage-extension verification is in $\mathrm{coNP}$, Dvořák & Woltran, 2010).

---

## 3. $\Sigma_2^P$-Hardness Reduction

We give a polynomial-time reduction from $\mathrm{QBF}_{2,\exists}$: given a closed quantified Boolean formula $\psi = \exists X \forall Y\, \varphi(X, Y)$ where $X$ and $Y$ are disjoint finite sets of Boolean variables and $\varphi$ is a DNF formula (as in Theorem 9 of Wallner et al., 2017, p. 33), decide whether $\psi$ is true.

Write the negation $\neg \varphi(X, Y)$ in CNF as a finite set of clauses $C$ (obtained in linear time by De Morgan's laws: each clause $c \in C$ is the disjunction of the negated literals of one conjunction of $\varphi$). Thus $\psi$ is true if and only if
$$\exists \tau_X : X \to \{0, 1\}\;\; \neg \exists \tau_Y : Y \to \{0, 1\}\;\; \forall c \in C,\;\; (\tau_X \cup \tau_Y) \models c.$$
*(If $C = \emptyset$, $\neg\varphi \equiv \top$ and $\psi$ is false; if $\emptyset \in C$, $\neg\varphi \equiv \bot$ and $\psi$ is true.)*

Construct the enforcement instance $(F = (A, R), T, k)$ as follows:

- **Target set and budget:** $T := \{t\}$ and $k := |X|$.
- **Arguments $A$:**
  $$A := \{t, f, w\} \;\cup\; \{x, \bar{x} : x \in X\} \;\cup\; \{y, \bar{y}, u_y : y \in Y\} \;\cup\; C$$
  (all sets pairwise disjoint; $|A| = 3 + 2|X| + 3|Y| + |C|$).
- **Attacks $R \subseteq A \times A$:**
  1. *(Existential choice gadgets)* For each $x \in X$: $(x, \bar{x})$ (**one-way**: $(\bar{x}, x) \notin R$) and $(t, \bar{x})$. *(Note that $(t, x), (x, t), (x, x) \notin R$.)*
  2. *(Universal variable gadgets)* For each $y \in Y$: $(y, \bar{y}), (\bar{y}, y), (y, u_y), (\bar{y}, u_y), (u_y, u_y), (t, y), (t, \bar{y}), (t, u_y)$.
  3. *(Clause gadgets)* For each $c \in C$: $(c, c), (t, c)$, together with $(\ell, c)$ for every literal in $c$ (specifically $(x, c)$ if $x \in c$, $(\bar{x}, c)$ if $\neg x \in c$, $(y, c)$ if $y \in c$, $(\bar{y}, c)$ if $\neg y \in c$).
  4. *(Trigger and uncovered target)* $(t, f), (f, t), (f, w), (w, w)$. *(Note that $(t, w) \notin R$.)*

Clearly $(F, T, k)$ is constructed in polynomial time. In $F$, $T = \{t\}$ is conflict-free and has range
$$T_F^+ = \{t, f\} \cup \{\bar{x} : x \in X\} \cup \{y, \bar{y}, u_y : y \in Y\} \cup C = A \setminus \bigl(X \cup \{w\}\bigr).$$

*(Why this avoids the Figure 6a obstruction noted on p. 17:)* Instead of forcing $T$ to defend itself against $x, \bar{x}$ (which fails under stage semantics), leaving each $x \in X$ unattacked and self-loop-free forces the enforcer to spend at least one edit inside $E_x := \{(t, x), (x, t), (x, x)\}$ merely to block $T \cup \{x\}$ from strictly expanding $T^+$! With budget $k = |X|$, zero edits remain to touch $f, w, Y, C$, or $\bar{x}$, and the three choices in $E_x$ encode $\tau_X(x) = 1$ (adding $(t, x)$), $\tau_X(x) = 0$ (adding $(x, x)$), or a strictly weaker "free" choice (adding $(x, t)$).

---

## 4. Proof of Correctness

### Forward direction: $\psi$ is true $\implies \exists R'$ with $|R \triangle R'| \le k$ and $T \in \mathrm{stg}((A, R'))$

Let $\tau_X : X \to \{0, 1\}$ witness that no $\tau_Y : Y \to \{0, 1\}$ satisfies every clause in $C$. Define
$$R' := R \cup \{(t, x) : x \in X,\, \tau_X(x) = 1\} \cup \{(x, x) : x \in X,\, \tau_X(x) = 0\}, \qquad F' := (A, R').$$
All added pairs are distinct and absent from $R$, so $|R \triangle R'| = |X| = k$. Clearly $(t, t) \notin R'$, so $T = \{t\} \in \mathrm{cf}(F')$, and its range is
$$T_{F'}^+ = A \setminus \bigl(\{w\} \cup X_0\bigr), \qquad X_0 := \{x \in X : \tau_X(x) = 0\}.$$

Suppose for contradiction that some $S \in \mathrm{cf}(F')$ satisfies $T_{F'}^+ \subsetneq S_{F'}^+$.

1. **No element of $X_0$ lies in $S_{F'}^+$:** For every $x \in X_0$, the only arc in $R'$ with head $x$ is the self-loop $(x, x)$. Hence $x \in S_{F'}^+$ would imply $x \in S$, contradicting $S \in \mathrm{cf}(F')$.
2. **Thus $w \in S_{F'}^+$, forcing $f \in S$ and $t \notin S$:** Because $T_{F'}^+ \subsetneq S_{F'}^+$ and $A \setminus T_{F'}^+ = \{w\} \cup X_0$, we must have $w \in S_{F'}^+$. The only arcs in $R'$ with head $w$ are $(w, w)$ and $(f, w)$; since $(w, w) \in R'$ excludes $w$ from $S$, we obtain $f \in S$. As $(f, t) \in R'$ and $S \in \mathrm{cf}(F')$, it follows that $t \notin S$.
3. **Consistency with $\tau_X$:**
   - For every $x \in X$ with $\tau_X(x) = 1$: we have $x \in T_{F'}^+ \subseteq S_{F'}^+$. The only arc in $R'$ with head $x$ is $(t, x)$, and $t \notin S$, so $x \in S$. Since $(x, \bar{x}) \in R'$, we have $\bar{x} \notin S$.
   - For every $x \in X$ with $\tau_X(x) = 0$: $(x, x) \in R'$ implies $x \notin S$. Also $\bar{x} \in T_{F'}^+ \subseteq S_{F'}^+$, and the only arcs in $R'$ with head $\bar{x}$ are $(t, \bar{x})$ and $(x, \bar{x})$. Since $t, x \notin S$, we obtain $\bar{x} \in S$.
4. **Total assignment on $Y$:** For every $y \in Y$, we have $u_y \in T_{F'}^+ \subseteq S_{F'}^+$, while $(u_y, u_y) \in R'$ excludes $u_y$ from $S$. The only other arcs in $R'$ with head $u_y$ are $(t, u_y)$ (with $t \notin S$), $(y, u_y)$, and $(\bar{y}, u_y)$. Hence $S \cap \{y, \bar{y}\} \neq \emptyset$, and $(y, \bar{y}) \in R'$ yields $|S \cap \{y, \bar{y}\}| = 1$. Define $\tau_Y : Y \to \{0, 1\}$ by $\tau_Y(y) = 1$ if $y \in S$ and $\tau_Y(y) = 0$ if $\bar{y} \in S$.
5. **Every clause in $C$ is satisfied:** For every $c \in C$, we have $c \in T_{F'}^+ \subseteq S_{F'}^+$, while $(c, c) \in R'$ excludes $c$ from $S$. The only other arcs in $R'$ with head $c$ are $(t, c)$ (with $t \notin S$) and the literal arcs $(\ell, c)$ for literals occurring in $c$. Hence at least one literal argument $\ell$ of $c$ belongs to $S$. By steps 3 and 4, $(\tau_X \cup \tau_Y) \models \ell$, so $(\tau_X \cup \tau_Y) \models c$.

Therefore $\tau_Y$ satisfies every clause $c \in C$, contradicting the choice of $\tau_X$. Thus $T \in \mathrm{stg}(F')$.

---

### Reverse direction: $\exists R'$ with $|R \triangle R'| \le k$ and $T \in \mathrm{stg}((A, R')) \implies \psi$ is true

Let $R' \subseteq A \times A$ satisfy $|R \triangle R'| \le k = |X|$ and $T \in \mathrm{stg}(F')$, where $F' := (A, R')$. In particular, $(t, t) \notin R'$.

1. **Exact localization of edits:** For each $x \in X$, define the $3$-element pair set
   $$E_x := \{(t, x),\, (x, t),\, (x, x)\}.$$
   The sets $E_x$ ($x \in X$) are pairwise disjoint and disjoint from $R$. If $(R \triangle R') \cap E_x = \emptyset$ for some $x \in X$, then $(t, x), (x, t), (x, x) \notin R'$; thus $T \cup \{x\} = \{t, x\}$ is conflict-free in $F'$ and $x \in (T \cup \{x\})_{F'}^+ \setminus T_{F'}^+$ (since $(t, x) \notin R'$), contradicting $T \in \mathrm{stg}(F')$.

   Hence $|(R \triangle R') \cap E_x| \ge 1$ for every $x \in X$. Since $|R \triangle R'| \le |X|$, it follows that
   $$|(R \triangle R') \cap E_x| = 1 \quad \forall x \in X, \qquad \text{and} \qquad R \triangle R' \subseteq \bigcup_{x \in X} E_x.$$
   In particular, **every arc in $R$ stays in $R'$**, and **no arc outside $\bigcup_{x \in X} E_x$ is added**.

2. **Induced assignment $\tau_X$:** For each $x \in X$, define
   $$\tau_X(x) := \begin{cases} 1 & \text{if } (R \triangle R') \cap E_x = \{(t, x)\}, \\ 0 & \text{if } (R \triangle R') \cap E_x \in \{\{(x, x)\}, \{(x, t)\}\}. \end{cases}$$
   Then:
   - for $\tau_X(x) = 1$, we have $(x, x) \notin R'$ and $x \in T_{F'}^+$;
   - for $\tau_X(x) = 0$, we have $(t, x) \notin R'$, hence $x \notin T_{F'}^+$.

   Consequently,
   $$T_{F'}^+ = \{t, f\} \cup \{\bar{x} : x \in X\} \cup \{x \in X : \tau_X(x) = 1\} \cup \{y, \bar{y}, u_y : y \in Y\} \cup C,$$
   and in particular $w \notin T_{F'}^+$.

3. **No $\tau_Y$ satisfies all clauses in $C$:** Suppose for contradiction that there exists $\tau_Y : Y \to \{0, 1\}$ such that $(\tau_X \cup \tau_Y) \models c$ for every $c \in C$. Define
   $$S := \{f\} \cup \{x \in X : \tau_X(x) = 1\} \cup \{\bar{x} : x \in X : \tau_X(x) = 0\} \cup \{y \in Y : \tau_Y(y) = 1\} \cup \{\bar{y} \in Y : \tau_Y(y) = 0\}.$$
   - **$S$ is conflict-free in $F'$:** Every arc in $R$ with tail in $S$ has head in $\{t, w\} \cup C \cup \{u_y : y \in Y\} \cup \{\bar{x} : \tau_X(x) = 1\} \cup \{y : \tau_Y(y) = 0\} \cup \{\bar{y} : \tau_Y(y) = 1\}$, which is disjoint from $S$. Every added arc $(a, b) \in R' \setminus R$ lies in some $E_x = \{(t, x), (x, t), (x, x)\}$; since $t \notin S$, the only candidate conflict is $(x, x)$, which is added only when $\tau_X(x) = 0$, in which case $x \notin S$. Thus $S \in \mathrm{cf}(F')$.
   - **$T_{F'}^+ \subsetneq S_{F'}^+$:** Since $R \subseteq R'$ and $f \in S$, the arcs $(f, t), (f, w) \in R'$ give $t, f, w \in S_{F'}^+$. For every $x \in X$: if $\tau_X(x) = 1$, then $x \in S$ and $(x, \bar{x}) \in R'$ cover $\{x, \bar{x}\}$; if $\tau_X(x) = 0$, then $\bar{x} \in S$ covers $\bar{x}$ (and $x \notin T_{F'}^+$). For every $y \in Y$, the chosen element of $\{y, \bar{y}\} \cap S$ covers $\{y, \bar{y}, u_y\}$. For every $c \in C$, since $(\tau_X \cup \tau_Y) \models c$, at least one literal argument of $c$ lies in $S$ and attacks $c$ in $R'$, so $c \in S_{F'}^+$. Thus $T_{F'}^+ \cup \{w\} \subseteq S_{F'}^+$, and since $w \notin T_{F'}^+$, we have $T_{F'}^+ \subsetneq S_{F'}^+$.

   This contradicts $T \in \mathrm{stg}(F')$. Therefore no $\tau_Y$ satisfies every clause in $C$, so $\psi$ is true. $\square$

---

## 5. Remarks and Edge Cases

1. **Edge cases:** $X = \emptyset$ ($k = 0$), $Y = \emptyset$, $C = \emptyset$ ($\psi$ false: $S = \{f\}$ defeats $T = \{t\}$), $\emptyset \in C$ ($\psi$ true: empty clause $c$ has no literal attackers and cannot be covered when $t \notin S$), and tautological clauses containing both $x$ and $\neg x$ all work identically without special cases.
2. **Self-attacks:** The reduction uses self-attacks on $u_y$, $c$, $w$, and (for $\tau_X(x) = 0$) $x$, matching the standard Dung AF model allowing self-attacks used throughout Wallner et al. (2017, e.g., Definition 4 p. 14, Figure 9 p. 18, Theorem 9 p. 33). Whether strict extension enforcement under stage semantics remains $\Sigma_2^P$-complete when restricted to *irreflexive* (self-attack-free) AFs is not claimed here.
3. **Comparison with Wallner et al. (2017):** Their Table 1 / Corollary 10 left strict stage enforcement as $\mathrm{coNP}$-hard and in $\Sigma_2^P$. Theorem 1 closes this gap completely.

---

## 6. Computational Verification Scope

`verify.py` (exact pure-integer Python stdlib script, AST-audited: imports only `ast` and `sys`, zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops) verifies:
- Full brute-force equivalence (`QBF_{2,∃}` truth value `==` strict stage enforceability searched over **every** subset of `A × A` of size `<= k`, with zero restriction to `E_x`!) on:
  - `12` targeted `|X| = 1, |Y| = 1` instances (incl. `C = ∅`, `∅ ∈ C`, tautology, `x`-only, `y`-only),
  - `5` targeted `|X| = 2, |Y| = 1` instances (incl. `C = ∅` and 3-CNF clauses),
  - `4` `X = ∅, k = 0` instances (incl. `Y = ∅`),
  - `1` `|X| = 1, |Y| = 0` instance.
- Explicit forward/reverse witness checks on larger formulas (`|X| = 3, |Y| = 2, |C| = 4`, both TRUE and FALSE), including direct verification of the `Option 2` edit `(x, t)` being defeated whenever `QBF` is false.
- Regression check of the original `SEP3`, `FIG9` ($n = 2$), and `AF4` baseline examples.

Finite computational checks do not substitute for the general proof above. Nothing here is externally peer-reviewed or formalized in Lean 4.
