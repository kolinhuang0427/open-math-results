# Proof of Gwynne–Kullmann `Conjecture \ref{con:diffw2u2}` ($\Wrefc_2 \not\subseteq \Urefc_k$)

**Label:** Written proof, internally verified via exact computation ([`verify.py`](verify.py); not peer review).

## 1. Main Theorem

**Theorem 1 (Settles `Conjecture \ref{con:diffw2u2}` of `arXiv:1310.5746v2` L2094–2096).**
There exists an explicit family $(F_d)_{d \ge 1}$ of unsatisfiable CNF clause-sets ($F_1$ coinciding with `Example \ref{exp:diffw2u2}`) such that for every integer $d \ge 1$:
1. $F_d$ has $n(F_d) = 3 \cdot 2^{d+1} - 1$ variables, $c(F_d) = 3 \cdot 2^{d+1}$ clauses, and maximum clause length $d + 2$;
2. $F_d \in \Wrefc_2 \cap \Usat$ (with an explicit tree $2$-resolution refutation $T : F_d \vdash \bot$, hence $\whardness(F_d) = 2$; moreover $\whardness(\vp * F_d) \le 2$ for every $\vp \in \Pass$ since restricting a $2$-resolution refutation never increases clause length);
3. $\hardness(F_d) = d + 2$, so $F_d \notin \Urefc_{d+1}$.

In particular, for every $k \in \NNZ$, taking $d := \max(1, k)$ gives $F_d \in (\Wrefc_2 \cap \Usat) \setminus \Urefc_k$, proving $\Wrefc_2 \not\subseteq \Urefc_k$.

---

## 2. Construction of the Recursive Family $(F_d)_{d \ge 1}$

For any integer $d \ge 1$, any literal $t \in \Lit$, and any finite list of literals $E = (e_1, \dots, e_r)$ whose variables are pairwise distinct and disjoint from $\var(t)$, we recursively construct a clause-set $G_d(t, E) \in \Cls$ using a fresh pool of internal Boolean variables disjoint from $\{ \var(t) \} \cup \var(E)$:

- **Base case ($d = 1$):** Choose $5$ fresh variables $y, z, a, b, c$ and set
  $$G_1(t, E) := \big\{\, \{y, z, a\} \cup E,\; \{\overline{a}, y\},\; \{\overline{y}, t, b\},\; \{\overline{b}, \overline{y}\},\; \{\overline{z}, t, c\},\; \{\overline{c}, \overline{z}\} \,\big\}.$$
- **Inductive step ($d \ge 2$):** Choose $1$ fresh splitting variable $y$ and two disjoint pools of internal variables for the recursive calls, and set
  $$G_d(t, E) := G_{d-1}\big(y,\; (t) \mathbin{\Vert} E\big) \;\cup\; G_{d-1}\big(\overline{y},\; (t)\big),$$
  where $(t) \mathbin{\Vert} E$ prepends $t$ to $E$.

Finally, pick a single root variable $v_1 \in \Va$ and define, using disjoint internal variable pools for the two halves,
$$F_d := G_d(v_1, \emptyset) \;\cup\; G_d(\overline{v_1}, \emptyset).$$

*Sanity & size check:* Along every root-to-leaf path in $G_d(t, E)$, `E` grows by one fresh literal (`t` or `y`) at each step, so every clause $\{y, z, a\} \cup E'$ is complement-free and has length $3 + |E'| \le d + 2$ when $E = \emptyset$. For $d = 1$, $F_1$ has $v_1$ plus $5 + 5 = 11$ variables and $6 + 6 = 12$ clauses (verbatim `Example \ref{exp:diffw2u2}`). Inductively $G_d$ uses $3 \cdot 2^d - 1$ internal variables and $3 \cdot 2^d$ clauses, giving $n(F_d) = 3 \cdot 2^{d+1} - 1$ and $c(F_d) = 3 \cdot 2^{d+1}$.

---

## 3. Proof of Upper Bound: $F_d \in \Wrefc_2 \cap \Usat$

**Lemma 1 (Explicit Tree $2$-Resolution Derivation).**
For every $d \ge 1$, literal $t$, and disjoint literal list $E$, there exists a resolution tree $T_{d}(t, E) : G_d(t, E) \vdash \{t\} \cup E$ in which every resolution step $C \res D$ satisfies $|C| \le 2$ or $|D| \le 2$.

*Proof by induction on $d \ge 1$.*
- **Base ($d = 1$):** From $G_1(t, E)$:
  1. Resolve $\{\overline{y}, t, b\}$ with $\{\overline{b}, \overline{y}\}$ (length $2$) to get $D_y := \{\overline{y}, t\}$ (length $2$).
  2. Resolve $\{\overline{z}, t, c\}$ with $\{\overline{c}, \overline{z}\}$ (length $2$) to get $D_z := \{\overline{z}, t\}$ (length $2$).
  3. Resolve $\{y, z, a\} \cup E$ with $\{\overline{a}, y\}$ (length $2$) to get $\{y, z\} \cup E$.
  4. Resolve $\{y, z\} \cup E$ with $D_y = \{\overline{y}, t\}$ (length $2$) to get $\{z, t\} \cup E$.
  5. Resolve $\{z, t\} \cup E$ with $D_z = \{\overline{z}, t\}$ (length $2$) to get $\{t\} \cup E$.
  Every step uses a premise of length $2$.
- **Step ($d \ge 2$):** By the inductive hypothesis on the two disjoint subformulas in $G_d(t, E) = G_{d-1}(y, (t)\mathbin{\Vert} E) \cup G_{d-1}(\overline{y}, (t))$:
  1. Left subtree derives $L := \{y, t\} \cup E$ with all steps $\le 2$-resolution;
  2. Right subtree derives $R := \{\overline{y}, t\}$ with all steps $\le 2$-resolution.
  Since $|R| = |\{\overline{y}, t\}| = 2$, resolving $L$ with $R$ on $y$ is a valid $2$-resolution step and yields $\{t\} \cup E$. (Notice the two subtrees use disjoint axioms, so the derivation is a resolution tree.) $\square$

Applying Lemma 1 to both halves of $F_d = G_d(v_1, \emptyset) \cup G_d(\overline{v_1}, \emptyset)$ yields tree $2$-resolution derivations $G_d(v_1, \emptyset) \vdash \{v_1\}$ and $G_d(\overline{v_1}, \emptyset) \vdash \{\overline{v_1}\}$; resolving $\{v_1\}$ and $\{\overline{v_1}\}$ (both length $1 \le 2$) produces a tree $2$-resolution refutation $T : F_d \vdash \bot$. Therefore $F_d \in \Usat$ and by `Def. \ref{def:whd}`(1), $\whardness(F_d) \le 2$ (equality holds since $\bot \notin F_d$ and all clauses have length $\ge 2$). Hence $F_d \in \Wrefc_2 \cap \Usat$. $\blacksquare$

---

## 4. Proof of Lower Bound: $\hardness(F_d) \ge d + 2$

### 4.1. Satisfiability & Single-Variable Flexibility of $G_d(t, E)$

**Lemma 2 (Flexibility Lemma).**
For every $d \ge 1$, every literal $t$, and every disjoint literal list $E$:
1. Under any assignment to $\var(t) \cup \var(E)$ setting $t \mapsto 0$ and at least one literal $e \in E$ to $1$, the restricted clause-set $G_d(t, E)$ is satisfiable.
2. Under any assignment setting $t \mapsto 1$ (regardless of $E$), for **every** internal variable $v \in \var(G_d(t, E)) \setminus (\{\var(t)\} \cup \var(E))$ and **both** values $\beta \in \{0, 1\}$, the restricted clause-set $G_d(t, E) * \langle t \mapsto 1, v \mapsto \beta \rangle$ is satisfiable.

*Proof by induction on $d \ge 1$.*
- **Base ($d = 1$):** Recall $G_1(t, E) = \{\{y, z, a\} \cup E, \{\overline{a}, y\}, \{\overline{y}, t, b\}, \{\overline{b}, \overline{y}\}, \{\overline{z}, t, c\}, \{\overline{c}, \overline{z}\}\}$.
  - *Part (1):* When some $e \in E$ is $1$, $\{y, z, a\} \cup E$ is satisfied; setting $y = z = a = b = c = 0$ satisfies every remaining clause ($\{\overline{a}, y\}$, $\{\overline{y}, t, b\}$, $\{\overline{b}, \overline{y}\}$, $\{\overline{z}, t, c\}$, $\{\overline{c}, \overline{z}\}$).
  - *Part (2):* When $t = 1$, clauses $\{\overline{y}, t, b\}$ and $\{\overline{z}, t, c\}$ are satisfied. The three explicit truth assignments
    $$(y,z,a,b,c) \in \{(1,1,1,0,0),\; (0,1,0,1,0),\; (1,0,0,0,1)\}$$
    all satisfy $\{y,z,a\} \cup E$, $\{\overline{a}, y\}$, $\{\overline{b}, \overline{y}\}$, and $\{\overline{c}, \overline{z}\}$, and every variable $v \in \{y, z, a, b, c\}$ takes both $0$ and $1$ among these three models.
- **Inductive step ($d \ge 2$):** Recall $G_d(t, E) = G_{d-1}(y, (t)\mathbin{\Vert} E) \cup G_{d-1}(\overline{y}, (t))$ where the two subformulas share only $\{t\}$ and have disjoint internal variables.
  - *Part (1):* Assume $t = 0$ and some $e \in E$ is $1$. Set $y := 0$ (so $\overline{y} = 1$). Then $G_{d-1}(y, (t)\mathbin{\Vert} E)$ has target $y = 0$ and satisfied extra literal $e \in (t)\mathbin{\Vert} E$, so it is satisfiable by IH(1); $G_{d-1}(\overline{y}, (t))$ has target $\overline{y} = 1$, so it is satisfiable by IH(2) (choosing either value for any internal variable, which exists since $d - 1 \ge 1$). Since internal pools are disjoint, the assignments combine.
  - *Part (2):* Assume $t = 1$, and let $v$ be an internal variable of $G_d(t, E)$ with $\beta \in \{0, 1\}$.
    - If $v = y$: when $\beta = 1$ ($y = 1, \overline{y} = 0$), IH(2) satisfies $G_{d-1}(y, (t)\mathbin{\Vert} E)$ (target $y = 1$) and IH(1) satisfies $G_{d-1}(\overline{y}, (t))$ (target $\overline{y} = 0$ and extra literal $t = 1$); when $\beta = 0$ ($y = 0, \overline{y} = 1$), IH(1) satisfies $G_{d-1}(y, (t)\mathbin{\Vert} E)$ (extra $t = 1$) and IH(2) satisfies $G_{d-1}(\overline{y}, (t))$ (target $\overline{y} = 1$).
    - If $v$ is internal to $G_{d-1}(y, (t)\mathbin{\Vert} E)$: fix $y := 1$. By IH(2), $G_{d-1}(y, (t)\mathbin{\Vert} E)$ has a satisfying assignment with $v \mapsto \beta$; by IH(1) (since $t = 1$ and $\overline{y} = 0$), $G_{d-1}(\overline{y}, (t))$ is satisfiable.
    - If $v$ is internal to $G_{d-1}(\overline{y}, (t))$: fix $y := 0$ ($\overline{y} = 1$). By IH(2), $G_{d-1}(\overline{y}, (t))$ has a satisfying assignment with $v \mapsto \beta$; by IH(1) (since $t = 1$ and $y = 0$), $G_{d-1}(y, (t)\mathbin{\Vert} E)$ is satisfiable. $\square$

### 4.2. Subformula Reduction Under Any Single-Variable Assignment

**Lemma 3 (Reduction to $F_{d-1}$ under Every Single-Literal Assignment).**
For every $d \ge 2$, every variable $v \in \var(F_d)$, and both $\beta \in \{0, 1\}$, there exists a partial assignment $\sigma_{v,\beta} \in \Pass$ such that $\sigma_{v,\beta} * (\langle v \mapsto \beta \rangle * F_d)$ is isomorphic (by variable renaming) to $F_{d-1}$.

*Proof.* Recall $F_d = G_d(v_1, \emptyset) \cup G_d(\overline{v_1}, \emptyset)$.
- **Case $v = v_1$:**
  - If $\beta = 0$: in $G_d(v_1, \emptyset) = G_{d-1}(y, (v_1)) \cup G_{d-1}(\overline{y}, (v_1))$, setting $v_1 \mapsto 0$ removes literal $v_1$ from every clause in which it occurs, leaving literally $G_{d-1}(y, \emptyset) \cup G_{d-1}(\overline{y}, \emptyset) \cong F_{d-1}$ (with $y$ as root variable). Meanwhile, $G_d(\overline{v_1}, \emptyset) * \langle v_1 \mapsto 0 \rangle$ has target $\overline{v_1} = 1$ and is disjoint from the left half; by Lemma 2(2), it has a satisfying assignment $\sigma$, so $\sigma * (\langle v_1 \mapsto 0 \rangle * F_d) \cong F_{d-1}$.
  - If $\beta = 1$: symmetrically, $\langle v_1 \mapsto 1 \rangle * G_d(\overline{v_1}, \emptyset) \cong F_{d-1}$ while $G_d(v_1, \emptyset) * \langle v_1 \mapsto 1 \rangle$ is satisfied on disjoint variables.
- **Case $v$ is internal to $G_d(v_1, \emptyset)$:** By Lemma 2(2) with $t = v_1$, $G_d(v_1, \emptyset) * \langle v_1 \mapsto 1, v \mapsto \beta \rangle$ has a satisfying assignment $\tau$. Let $\sigma_{v,\beta} := \langle v_1 \mapsto 1 \rangle \cup \tau$. Since $v$ does not occur in $G_d(\overline{v_1}, \emptyset)$ and $\tau$ touches only variables internal to $G_d(v_1, \emptyset)$, applying $\sigma_{v,\beta}$ to $\langle v \mapsto \beta \rangle * F_d$ satisfies all of $G_d(v_1, \emptyset)$ and restricts $G_d(\overline{v_1}, \emptyset)$ via $v_1 \mapsto 1$ ($\overline{v_1} \mapsto 0$) to $F_{d-1}$.
- **Case $v$ is internal to $G_d(\overline{v_1}, \emptyset)$:** Symmetric, using $\langle v_1 \mapsto 0 \rangle$ and Lemma 2(2) on $G_d(\overline{v_1}, \emptyset)$. $\square$

### 4.3. Resolution Restriction Lemma and Horton–Strahler Induction

**Lemma 4 (Tree-Resolution Restriction preserves Horton–Strahler Bound).**
Let $T : H \vdash C$ be a resolution tree and $\vp \in \Pass$ a partial assignment such that $\vp * \{C\} \neq \top$ (i.e., no literal of $C$ is set to $1$ by $\vp$). Then there exists a clause $C' \subseteq \vp * C$ and a resolution tree $T' : (\vp * H) \vdash C'$ with $\hts(T') \le \hts(T)$.

*Proof by induction on the structure of $T$.*
- If $T$ is a leaf $C \in H$, then $\vp * C \in \vp * H$ since $\vp * \{C\} \neq \top$, and $T'$ is the 1-node tree $\vp * C$ with $\hts(T') = 0 = \hts(T)$.
- Otherwise $T$ has root $C = C_1 \res C_2$ resolving $T_1 : H \vdash C_1$ and $T_2 : H \vdash C_2$ on some variable $u$ ($u \in C_1, \overline{u} \in C_2$). Since $\vp * \{C\} \neq \top$ and $\vp$ assigns no literal in $(C_1 \cup C_2) \setminus \{u, \overline{u}\}$ to $1$:
  - If $u \notin \var(\vp)$, then $\vp * \{C_1\} \neq \top$ and $\vp * \{C_2\} \neq \top$. By IH we get $T_1' : (\vp * H) \vdash C_1'$ ($C_1' \subseteq \vp * C_1$) and $T_2' : (\vp * H) \vdash C_2'$ ($C_2' \subseteq \vp * C_2$) with $\hts(T_i') \le \hts(T_i)$. If $u \notin C_1'$ then $C_1' \subseteq \vp * C$ and we take $T' := T_1'$; if $\overline{u} \notin C_2'$ then $C_2' \subseteq \vp * C$ and we take $T' := T_2'$; otherwise resolving $T_1'$ and $T_2'$ on $u$ yields $C_1' \res C_2' \subseteq \vp * C$ with $\hts(T') \le \hts(T)$ by monotonicity of $\hts$ in both arguments (`Def. \ref{def:hthts}`).
  - If $u \in \var(\vp)$, say $\vp(u) = 0$ (so $\vp(\overline{u}) = 1$; the case $\vp(u) = 1$ is symmetric on $T_2$), then $\vp * \{C_1\} \neq \top$ (since $u \mapsto 0$ and all other literals of $C_1$ lie in $C$). By IH on $T_1$, we get $T_1' : (\vp * H) \vdash C_1'$ with $C_1' \subseteq \vp * C_1 \subseteq \vp * C$ and $\hts(T_1') \le \hts(T_1) \le \hts(T)$. $\square$

*(In particular, taking $H \in \Usat$ and $C = \bot$ recovers monotonicity $\hardness(\vp * H) \le \hardness(H)$, and taking $C = \{x\}$ with $\vp = \langle x \mapsto 0 \rangle$ proves the root-splitting inequality used below.)*

**Theorem 2 ($\hardness(F_d) \ge d + 2$ for every $d \ge 1$).**
For every $d \ge 1$, $\hardness(F_d) \ge d + 2$ (and in fact $\hardness(F_d) = d + 2$).

*Proof by induction on $d \ge 1$.*
- **Base case ($d = 1$):** Every clause in $F_1$ has length $2$ or $3$, so $\bot \notin F_1$ and $\rk_1(F_1) = F_1 \neq \{\bot\}$. Moreover, for every literal $x \in \lit(F_1)$, $\rk_1(\langle x \mapsto 0 \rangle * F_1) \neq \{\bot\}$: by symmetry between $G_1(v_1, \emptyset)$ and $G_1(\overline{v_1}, \emptyset)$, it suffices to inspect the six variables $\{v_1, y, z, a, b, c\}$ of $G_1(v_1, \emptyset)$ (verified exhaustively across all $22$ literals in [`verify.py`](verify.py)):
  - $v_1 \mapsto 0$ leaves all $6$ clauses of $G_1(v_1, \emptyset)$ with length $\ge 2$ (`\{y,z,a\}`, `\{\overline{a},y\}`, `\{\overline{y},b\}`, `\{\overline{b},\overline{y}\}`, `\{\overline{z},c\}`, `\{\overline{c},\overline{z}\}`) and reduces $G_1(\overline{v_1}, \emptyset)$ to $4$ clauses of length $\ge 2$ (`\{y',z',a'\}`, `\{\overline{a'},y'\}`, `\{\overline{b'},\overline{y'}\}`, `\{\overline{c'},\overline{z'}\}`), so $\rk_1$ halts with $10$ clauses ($v_1 \mapsto 1$ is symmetric);
  - $y \mapsto 0$ forces $a=0$ (`\{\overline{a},y\}`), then $z=1$ (`\{y,z,a\}`), then $c=0$ (`\{\overline{c},\overline{z}\}`), then $v_1=1$ (`\{\overline{z},v_1,c\}`), leaving $G_1(\overline{v_1}, \emptyset) * \langle v_1 \mapsto 1 \rangle$ with $6$ unit-free clauses;
  - $y \mapsto 1$ forces $b=0$ (`\{\overline{b},\overline{y}\}`), then $v_1=1$ (`\{\overline{y},v_1,b\}`), leaving $G_1(\overline{v_1}, \emptyset) * \langle v_1 \mapsto 1 \rangle$ (`6` clauses) plus `\{\overline{c},\overline{z}\}` (`7` clauses total);
  - $z \mapsto 0$ creates no unit clauses (`10` clauses remain); $z \mapsto 1$ forces $c=0, v_1=1$, leaving $8$ clauses;
  - $a \mapsto 0$ creates no unit clauses (`11` clauses remain); $a \mapsto 1$ forces $y=1, b=0, v_1=1$, leaving $7$ clauses;
  - $b \mapsto 0$ creates no unit clauses (`11` clauses remain); $b \mapsto 1$ forces $y=0, a=0, z=1, c=0, v_1=1$, leaving $6$ clauses;
  - $c \mapsto 0$ creates no unit clauses (`11` clauses remain); $c \mapsto 1$ forces $z=0$, leaving $10$ clauses.
  Hence $\rk_2(F_1) = F_1 \neq \{\bot\}$, so by `Lemma \ref{lem:charachd}`, $\hardness(F_1) \ge 3$ (and resolving $T_1(v_1, \emptyset)$ of $\hts=2$ with $T_1(\overline{v_1}, \emptyset)$ of $\hts=2$ gives $\hardness(F_1) = 3$).
- **Inductive step ($d \ge 2$):** Assume $\hardness(F_{d-1}) \ge (d - 1) + 2 = d + 1$. Let $T : F_d \vdash \bot$ be any resolution tree refuting $F_d$. Since $\bot \notin F_d$, the root of $T$ resolves two subtrees $T_0 : F_d \vdash \{v\}$ and $T_1 : F_d \vdash \{\overline{v}\}$ for some variable $v \in \var(F_d)$.
  Applying Lemma 4 to $T_0$ with $\langle v \mapsto 0 \rangle$ and to $T_1$ with $\langle v \mapsto 1 \rangle$ yields resolution trees
  $$T_0' : (\langle v \mapsto 0 \rangle * F_d) \vdash \bot \quad\text{with } \hts(T_0') \le \hts(T_0),$$
  $$T_1' : (\langle v \mapsto 1 \rangle * F_d) \vdash \bot \quad\text{with } \hts(T_1') \le \hts(T_1).$$
  By Lemma 3 and monotonicity of $\hardness$ under partial assignments (Lemma 4 with $C = \bot$), for both $\beta \in \{0, 1\}$,
  $$\hts(T_\beta) \ge \hts(T_\beta') \ge \hardness(\langle v \mapsto \beta \rangle * F_d) \ge \hardness\big(\sigma_{v,\beta} * (\langle v \mapsto \beta \rangle * F_d)\big) = \hardness(F_{d-1}) \ge d + 1.$$
  Since both subtrees of $T$ have Horton–Strahler number $\ge d + 1$, by `Def. \ref{def:hthts}`(2b):
  - if $\hts(T_0) = \hts(T_1)$, then $\hts(T) = \hts(T_0) + 1 \ge d + 2$;
  - if $\hts(T_0) \neq \hts(T_1)$, then $\hts(T) = \max(\hts(T_0), \hts(T_1)) \ge \min(\hts(T_0), \hts(T_1)) + 1 \ge d + 2$.
  Because $T$ was an arbitrary resolution refutation of $F_d$, $\hardness(F_d) \ge d + 2$. (Conversely, Lemma 1's resolution trees $T_d(v_1, \emptyset)$ and $T_d(\overline{v_1}, \emptyset)$ have Horton–Strahler number $d + 1$, giving $\hardness(F_d) = d + 2$.) $\square$

Combining Theorem 1's Lemma 1 ($F_d \in \Wrefc_2 \cap \Usat$) and Theorem 2 ($\hardness(F_d) = d + 2 \implies F_d \notin \Urefc_{d+1}$), $\Wrefc_2 \not\subseteq \Urefc_k$ holds for every $k \in \NNZ$, settling `Conjecture \ref{con:diffw2u2}`. $\blacksquare$
