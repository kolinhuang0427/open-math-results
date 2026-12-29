# Proof: $\delta(r, s)$-SAT with $r, s$ in the Input is $\Sigma_3^p$-Complete

**Source:** Amitabha Roy, *Fault Tolerant Boolean Satisfiability*, *JAIR* **25** (2006), 503–527, `doi:10.1613/jair.1914`, `arXiv:1109.6348v1` (`roy06a.tex:434–440, 469–476, 1846–1852`).

---

## 1. Problem Definition and Global Assumptions

Given a CNF formula $\phi$ on variable set $V$ ($|V| = N$) and nonnegative integers $r, s$ (in unary or binary):
A **$\delta(r, s)$-model** of $\phi$ is a satisfying assignment $M \in \{0, 1\}^V$ such that for every break set $B \subseteq V$ with $|B| \le r$, there exists a disjoint repair set $S \subseteq V \setminus B$ with $|S| \le s$ such that $M \oplus B \oplus S \models \phi$, where $(M \oplus X)(v) = 1 - M(v)$ iff $v \in X$.

**Decision problem ($\delta(r, s)$-SAT with $r, s$ in input):** Given $(\phi, r, s)$, decide whether $\phi$ has a $\delta(r, s)$-model.

Because every break $B \subseteq V$ and repair $S \subseteq V$ satisfies $|B|, |S| \le N$, replacing $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$ preserves the answer identically; hence binary and unary encodings of $r, s$ are polynomially equivalent.

**Roy's global assumptions (`roy06a.tex:469–476`):**
1. Every variable appears in both positive and negative literals.
2. $\phi$ is in clausal form (CNF) with no variable appearing more than once in a clause.
3. No clause has length $1$ (no unit clauses).

---

## 2. Basic Forcing Lemma (Lemma B)

**Lemma B.** Let $r \ge 2$ and $s \ge 0$. If a formula $\phi$ contains the 2-clause $(\neg v \lor w)$ (for distinct variables $v, w$), then every $\delta(r, s)$-model $M$ of $\phi$ satisfies $M(v) = M(w)$.

*Proof.* The assignment $(M(v), M(w)) = (1, 0)$ falsifies $(\neg v \lor w)$. If $(M(v), M(w)) = (0, 1)$, then the break $B = \{v, w\}$ (with $|B| = 2 \le r$) gives $(M \oplus B)(v) = 1$ and $(M \oplus B)(w) = 0$; since any repair $S$ is disjoint from $B$, $(M \oplus B \oplus S)$ still falsifies $(\neg v \lor w)$, regardless of $s$. $\square$

---

## 3. Shared `FORCE_0` Gadget (Lemma 2)

**Lemma 2.** Let $r \ge 2$, $c \ge 2$, set $q := c - 1 \ge 1$, $s := c r$, and $L := s = c r$. Let $W$ be a nonempty finite set of variables. Define the CNF $\Gamma_{r, c}(W)$ on $W$ together with fresh pairwise disjoint variable sets
$$F = \{f_1, \dots, f_r\}, \quad G = \{g_{j, t} : j \in [r],\, t \in [q]\}, \quad F' = \{f'_{j, t} : j \in [r],\, t \in [L]\},$$
$$H = \{h_1, \dots, h_{r-1}\}, \quad H' = \{h'_{m, t} : m \in [r-1],\, t \in [c]\}, \quad D = \{d_0, d_1, \dots, d_{r+1}\},$$
consisting of the clauses:
- **(G1a)** $(\neg g_{j, t} \lor f_j)$ for all $j \in [r], t \in [q]$.
- **(G1b)** $(\neg f'_{j, t} \lor f_j)$ for all $j \in [r], t \in [L]$.
- **(G2)** $(\neg h_m \lor h'_{m, t})$ and $(\neg h'_{m, t} \lor h_m)$ for all $m \in [r-1], t \in [c]$.
- **(G3)** $(\bigvee_{j=1}^r \neg f_j \lor g_{j', t})$ for all $j' \in [r], t \in [q]$.
- **(G4)** $(\bigvee_{j=1}^r \neg f_j \lor \neg w)$ for all $w \in W$.
- **(G5)** $(\bigvee_{\ell=0}^{r+1} d_\ell)$, and $(\bigvee_{\ell=0}^{r+1} \neg d_\ell \lor f'_{j, t})$ for all $j \in [r], t \in [L]$.

Then:
1. **(Forcing property)** If a formula $\phi$ contains $\Gamma_{r, c}(W)$, then every $\delta(r, s)$-model $M$ of $\phi$ satisfies $M(w) = 0$ for all $w \in W$.
2. **(Base-model repair property)** Let $M_0$ set $d_0 = 1$ and every other variable in $F \cup G \cup F' \cup H \cup H' \cup (D \setminus \{d_0\}) \cup W$ to $0$. Then $M_0 \models \Gamma_{r, c}(W)$, and for any break set $B$ with $|B| \le r$:
   - Partition $F \cup G \cup F' = \bigsqcup_{j=1}^r C_j$ where $C_j := \{f_j\} \cup \{g_{j, t} : t \in [q]\} \cup \{f'_{j, t} : t \in [L]\}$, and partition $H \cup H' = \bigsqcup_{m=1}^{r-1} K_m$ where $K_m := \{h_m\} \cup \{h'_{m, t} : t \in [c]\}$.
   - **(Case 2a)** If $B \cap C_j \neq \emptyset$ for all $j \in [r]$, then $|B \cap C_j| = 1$ for every $j \in [r]$ and $B \subseteq \bigcup_{j=1}^r C_j$ (so $B \cap (H \cup H' \cup D) = \emptyset$). Setting
     $$S := \bigl(F \cup G\bigr) \setminus B$$
     satisfies $S \cap B = \emptyset$, $|S| \le |F \cup G| = r + rq = r(1 + c - 1) = cr = s$, and $M_0 \oplus B \oplus S \models \Gamma_{r, c}(W)$ (with all variables of $W$ unchanged at $0$).
   - **(Case 2b)** Otherwise, some $j^* \in [r]$ satisfies $B \cap C_{j^*} = \emptyset$. Setting
     $$S_{\Gamma} := \{f_j : j \in [r],\, B \cap C_j \neq \emptyset,\, f_j \notin B\} \;\cup\; \bigcup_{m \in [r-1] : B \cap K_m \neq \emptyset} (K_m \setminus B) \;\cup\; S_D,$$
     where $S_D := \{d_\ell\}$ for an arbitrary $\ell \in \{1, \dots, r+1\}$ with $d_\ell \notin B$ (such an $\ell$ exists because $|\{d_1, \dots, d_{r+1}\}| = r + 1 > r \ge |B|$) if $d_0 \in B$, and $S_D := \emptyset$ if $d_0 \notin B$, gives $S_\Gamma \cap B = \emptyset$, satisfies every clause (G1a)–(G5) regardless of any flips made to $W$, and satisfies
     $$|S_\Gamma| \le |B \cap (F \cup G \cup F')| + c \cdot |B \cap (H \cup H')| + |B \cap \{d_0\}| \le c \cdot |B \cap V(\Gamma_{r, c}(W) \setminus W)|.$$
3. **(Syntax)** Every variable in $F \cup G \cup F' \cup H \cup H' \cup D$ appears both positively and negatively in $\Gamma_{r, c}(W)$, every $w \in W$ appears negatively in (G4), every clause has length $\ge 2$, no clause repeats a variable, and $|\Gamma_{r, c}(W)| = \mathrm{poly}(r, c, |W|)$.

*Proof.*
*(1) Forcing property.* Suppose for contradiction that $M$ is a $\delta(r, s)$-model of $\phi \supseteq \Gamma_{r, c}(W)$ with $M(w) = 1$ for some $w \in W$. By Lemma B applied to (G1a), (G1b), and (G2) (since $r \ge 2$), we have $M(g_{j, t}) = M(f'_{j, t}) = M(f_j)$ for all $j, t$, and $M(h'_{m, t}) = M(h_m)$ for all $m, t$.

Let $Z := \{j \in [r] : M(f_j) = 0\}$, $O := [r] \setminus Z$, and $k := |Z|$. If $k = 0$, then $M(f_j) = 1$ for all $j \in [r]$ and $M(w) = 1$, falsifying (G4). Hence $1 \le k \le r$, so $0 \le r - k \le r - 1$. Consider the break set
$$B := \{f'_{j, 1} : j \in Z\} \cup \{h_1, \dots, h_{r-k}\}.$$
Then $|B| = k + (r - k) = r$. Let $S \subseteq V \setminus B$ be any repair with $A := M \oplus B \oplus S \models \phi$. Note that $B$ is disjoint from $F, G, H', W$, and $\{f'_{j, t} : j \in O, t \in [L]\}$.
- **Subcase A:** $f_{j_0} \in S$ for some $j_0 \in O$. Then $A(f_{j_0}) = 1 - M(f_{j_0}) = 0$. For every $t \in [L]$, we have $M(f'_{j_0, t}) = M(f_{j_0}) = 1$ and $f'_{j_0, t} \notin B$, so clause (G1b) $(\neg f'_{j_0, t} \lor f_{j_0})$ forces $f'_{j_0, t} \in S$. Thus $|S| \ge 1 + L = s + 1 > s$, a contradiction.
- **Subcase B:** $f_j \notin S$ for all $j \in O$. For every $j \in Z$, we have $M(f'_{j, 1}) = 0$ and $f'_{j, 1} \in B$, so $A(f'_{j, 1}) = 1$; since $M(f_j) = 0$ and $f_j \notin B$, clause (G1b) $(\neg f'_{j, 1} \lor f_j)$ forces $f_j \in S$, giving $A(f_j) = 1$. Since also $A(f_j) = M(f_j) = 1$ for all $j \in O$, we have $A(f_j) = 1$ for every $j \in [r]$.
  Now:
  - By (G3), for every $j \in Z$ and $t \in [q]$, since $M(g_{j, t}) = 0$ and $g_{j, t} \notin B$, we must have $g_{j, t} \in S$ ($qk$ flips).
  - By (G4), since $M(w) = 1$ and $w \notin B$, we must have $w \in S$ ($1$ flip).
  - By (G2), for every $m \in [r-k]$ and $t \in [c]$, since $h_m \in B$ flips $h_m$ away from $M(h_m) = M(h'_{m, t})$ and $h'_{m, t} \notin B$, we must have $h'_{m, t} \in S$ ($c(r - k)$ flips).
  Since $\{f_j : j \in Z\}$, $\{g_{j, t} : j \in Z, t \in [q]\}$, $\{h'_{m, t} : m \in [r-k], t \in [c]\}$, and $\{w\}$ are pairwise disjoint,
  $$|S| \ge k + qk + c(r - k) + 1 = (1 + c - 1)k + c(r - k) + 1 = cr + 1 = s + 1 > s,$$
  a contradiction.

*(2) Base-model repair property.* In $M_0$, all variables in $F \cup G \cup F' \cup H \cup H' \cup W$ are $0$ and $d_0 = 1$, $d_1 = \dots = d_{r+1} = 0$, so (G1a)–(G5) all hold. For any $|B| \le r$:
- In Case 2a, $B$ takes exactly one variable from each $C_j$ and nothing from $H \cup H' \cup D$. After flipping $S = (F \cup G) \setminus B$, every variable in $F \cup G$ equals $1$, every variable in $H \cup H' \cup W$ equals $0$, $d_0 = 1$, and $d_1 = \dots = d_{r+1} = 0$. All clauses (G1a)–(G5) hold, and $|S| \le |F \cup G| = r + rq = cr = s$.
- In Case 2b, let $A := M_0 \oplus B \oplus S_\Gamma$. For every $j$ with $B \cap C_j \neq \emptyset$, $A(f_j) = 1$, satisfying (G1a)–(G1b); for every $j$ with $B \cap C_j = \emptyset$, all variables of $C_j$ remain $0$, satisfying (G1a)–(G1b). Since $B \cap C_{j^*} = \emptyset$, we have $A(f_{j^*}) = 0$, so all clauses (G3) and (G4) hold regardless of $W$. For each $m \in [r-1]$, either $B \cap K_m = \emptyset$ (all variables of $K_m$ stay $0$) or $B \cap K_m \neq \emptyset$ (all variables of $K_m$ become $1$), satisfying (G2). For (G5): if $d_0 \notin B$, then $A(d_0) = 1$ (satisfying the first clause) and at most $|B| \le r$ of $d_1, \dots, d_{r+1}$ are flipped to $1$, so at least one remains $0$ (satisfying all second clauses); if $d_0 \in B$, then $A(d_0) = 0$ (satisfying all second clauses) and $A(d_\ell) = 1$ for the chosen $d_\ell \in S_D$ (satisfying the first clause).

*(3) Syntax.* Immediate from (G1a)–(G5): $f_j$ is positive in (G1a,b) and negative in (G3,G4); $g_{j,t}$ is positive in (G3) and negative in (G1a); $f'_{j,t}$ is positive in (G5) and negative in (G1b); $h_m, h'_{m,t}$ are positive and negative in (G2); $d_\ell$ is positive and negative in (G5). $\square$

---

## 4. Main Theorem: $\Sigma_3^p$-Completeness of $\delta(r, s)$-SAT (Theorem 1)

**Theorem 1.** When $r$ and $s$ are given as part of the input (in either unary or binary), $\delta(r, s)$-SAT is $\Sigma_3^p$-complete, even restricted to formulas satisfying all of Roy's global assumptions (`roy06a.tex:469–476`).

*Proof.*

### Membership in $\Sigma_3^p$
Clamp $r \leftarrow \min(r, N)$ and $s \leftarrow \min(s, N)$. The formula
$$\exists M \in \{0,1\}^V \;\forall B \subseteq V\,(|B| \le r) \;\exists S \subseteq V \setminus B\,(|S| \le s) : M \oplus B \oplus S \models \phi$$
has polynomially bounded witnesses and a polynomial-time predicate, so $\delta(r, s)$-SAT $\in \Sigma_3^p$.

### $\Sigma_3^p$-Hardness (Reduction from $\Sigma_3$-QBF)
Let $\Phi = \exists x \in \{0,1\}^{n_x} \forall y \in \{0,1\}^{n_y^0} \exists z \in \{0,1\}^{n_z^0}\,\psi(x, y, z)$, where $\psi$ is a CNF formula (without loss of generality, $\Sigma_3$-QBF is $\Sigma_3^p$-complete). Deduplicate repeated literals in each clause of $\psi$ and drop tautological clauses containing both a variable and its negation. If $\psi$ contains an empty clause, output a trivial NO-instance satisfying Roy's assumptions (e.g., $\{(v_1 \lor v_2), (\neg v_1 \lor v_2), (v_1 \lor \neg v_2), (\neg v_1 \lor \neg v_2)\}$ with $r = s = 1$). If $\psi$ has no clauses, output a trivial YES-instance satisfying Roy's assumptions (e.g., $\{(v_1 \lor \neg v_2), (\neg v_1 \lor v_2)\}$ with $r = 1, s = 1$). If any quantifier block is empty, introduce one dummy variable not appearing in $\psi$, so $n_x, n_y^0, n_z^0 \ge 1$.

Pad $y$ and $z$ with fresh unused variables so that
$$n_y := \max(2, n_y^0), \qquad n_z := \max(n_y, n_z^0).$$
Clearly $n_x \ge 1$, $n_y \ge 2$, $n_z \ge n_y \ge 2$, and the truth value of $\Phi$ is unchanged. Define the parameters
$$r := n_y + 1 \ge 3, \qquad c := n_z + 1 \ge r \ge 3, \qquad q := c - 1 = n_z, \qquad s := c r, \qquad L := s = c r.$$

**Variables of $\phi$:**
1. Switch variable $a$.
2. Existential-$x$ copies $x_{i, 0}, x_{i, 1}, \dots, x_{i, r}$ for each $i \in [n_x]$ (set $X_i := \{x_{i, 0}, \dots, x_{i, r}\}$).
3. Exception and shield variables $e^+_{i, p}, e'^+_{i, p}, e^-_{i, p}, e'^-_{i, p}$ for each $i \in [n_x], p \in [r]$ (set $E := \{e^+_{i, p}, e^-_{i, p} : i \in [n_x], p \in [r]\}$ and $E' := \{e'^+_{i, p}, e'^-_{i, p} : i \in [n_x], p \in [r]\}$).
4. Universal-$y$ blocks: for each $j \in [n_y]$, $Y_j := \{y_j, y'_{j, 1}, \dots, y'_{j, c}\}$ and $DY_j := \{dy_j, dy'_{j, 1}, \dots, dy'_{j, c}\}$. Set $Y := \bigcup_{j=1}^{n_y} (Y_j \cup DY_j)$.
5. Anchor block $U := \{u_0, u_1, \dots, u_r\}$.
6. Dual-rail $z$ pairs $Z_k := \{z^+_k, z^-_k\}$ for each $k \in [n_z]$ (set $Z := \bigcup_{k=1}^{n_z} Z_k$).
7. Fresh variables $F, G, F', H, H', D$ of the shared gadget $\Gamma_{r, c}(W)$, where
   $$W := E \cup E' \cup Y \cup Z.$$

**Clauses of $\phi$:**
- **(C1)** For all $i \in [n_x], p \in [r]$:
  $$(a \lor \neg x_{i, p} \lor x_{i, 0}), \qquad (a \lor x_{i, p} \lor \neg x_{i, 0}).$$
- **(C2)** For all $i \in [n_x], p \in [r]$:
  $$(\neg e^+_{i, p} \lor x_{i, 0} \lor e'^+_{i, p}), \quad (\neg e^+_{i, p} \lor \neg x_{i, p} \lor e'^+_{i, p}), \quad (\neg e^-_{i, p} \lor \neg x_{i, 0} \lor e'^-_{i, p}), \quad (\neg e^-_{i, p} \lor x_{i, p} \lor e'^-_{i, p}).$$
- **(C3)** For all $j \in [n_y], t \in [c]$:
  $$(\neg y_j \lor y'_{j, t}), \quad (\neg y'_{j, t} \lor y_j), \quad (\neg dy_j \lor dy'_{j, t}), \quad (\neg dy'_{j, t} \lor dy_j).$$
- **(C4a)** For all distinct $p, p' \in \{0, \dots, r\}$: $(a \lor \neg u_p \lor u_{p'})$.
- **(C4b)** $(\neg a \lor \bigvee_{p=0}^r u_p)$ and $(\neg a \lor \bigvee_{p=0}^r \neg u_p)$.
- **(C5)** Write $E_{\mathrm{pos}} := \bigvee_{e \in E} e$. For $k = 1$: $(\neg a \lor z^+_1 \lor z^-_1 \lor E_{\mathrm{pos}})$. For each $k \in \{2, \dots, n_z\}$: $(\neg a \lor z^+_k \lor z^-_k)$.
- **(C6)** For each clause $C$ of $\psi$, form the clause $(\neg a \lor \widehat{C} \lor E_{\mathrm{pos}})$, where $\widehat{C}$ replaces each literal $x_i \mapsto x_{i, 0}$, $\neg x_i \mapsto \neg x_{i, 0}$, $y_j \mapsto y_j$, $\neg y_j \mapsto \neg y_j$, $z_k \mapsto z^+_k$, and $\neg z_k \mapsto z^-_k$.
- **(C7)** All clauses of $\Gamma_{r, c}(W)$.

**Polynomial size and Roy's global assumptions:**
The construction runs in polynomial time: $|V| = O(n_x r + n_y c + n_z + c r^2)$, $|\phi| = O(n_x r + n_y c + r^2 + c r^2 + |\psi| \cdot n_x r)$, and $r, s$ are bounded by $|V|$ (indeed $s = cr = L < |F'|$), so both unary and binary encodings are polynomial. Every clause has length $\ge 2$ and no repeated variable (since $\psi$ clauses were cleaned). Every variable appears both positively and negatively: $a$ (pos in C1, C4a; neg in C4b, C5, C6), $x_{i, 0}, x_{i, p}$ (pos/neg in C1), $e \in E$ (pos in C5, C6; neg in C2), $e' \in E'$ (pos in C2; neg in C7), $y \in Y$ (pos/neg in C3), $u_p \in U$ (pos/neg in C4a,b), $z \in Z$ (pos in C5; neg in C7), and $F, G, F', H, H', D$ (by Lemma 2(3)).

---

### Correctness ($\Phi$ is True $\iff$ $\phi$ has a $\delta(r, s)$-Model)

#### ($\Rightarrow$) Completeness
Suppose $\Phi$ is true, witnessed by $x^* \in \{0, 1\}^{n_x}$ such that for every $y^* \in \{0, 1\}^{n_y}$ there exists $z^* \in \{0, 1\}^{n_z}$ with $\psi(x^*, y^*, z^*) = 1$.

Define $M$ by:
- $M(x_{i, p}) := x^*_i$ for all $i \in [n_x], p \in \{0, \dots, r\}$;
- $M(d_0) := 1$;
- every other variable ($a, E, E', Y, U, Z, F, G, F', H, H', D \setminus \{d_0\}$) is set to $0$.

Clearly $M$ satisfies (C1)–(C7). Let $B \subseteq V$ be any break set with $|B| \le r$. We construct $S \subseteq V \setminus B$ with $|S| \le s$ such that $A := M \oplus B \oplus S \models \phi$.

**Pre-step (always executed):**
- For each block $T \in \{Y_j, DY_j : j \in [n_y]\}$ with $B \cap T \neq \emptyset$, add $T \setminus B$ to $S$ (so all variables in $T$ become $1$, costing $|T \setminus B| \le c$ per hit block, hence $\le c \cdot |B \cap T|$).
- For each $(i, p) \in [n_x] \times [r]$: if $e^+_{i, p} \in B$ and $e'^+_{i, p} \notin B$, add $e'^+_{i, p}$ to $S$; symmetrically, if $e^-_{i, p} \in B$ and $e'^-_{i, p} \notin B$, add $e'^-_{i, p}$ to $S$. (Total cost $\le |B \cap E|$.)

After this pre-step (and never later flipping any variable in $Y$ or $E'$), clauses (C3) hold unconditionally, and clauses (C2) hold for every variable already in $B \cap E$ (regardless of any subsequent flips in $X$); below we only ever add an $e^+_{i, p}$ when $(A(x_{i, 0}), A(x_{i, p})) = (1, 0)$, or an $e^-_{i, p}$ when $(A(x_{i, 0}), A(x_{i, p})) = (0, 1)$, so (C2) remains satisfied.

**Case 1: $a \notin B$** (so $A(a) = 0$, keeping (C5) and (C6) satisfied automatically).
- For each $i \in [n_x]$ with $B \cap X_i \neq \emptyset$, add $\{v \in X_i \setminus B : (M \oplus B)(v) \neq 1 - x^*_i\}$ to $S$. Since every variable in $B \cap X_i$ already equals $1 - x^*_i$, all variables of $X_i$ become $1 - x^*_i$, satisfying (C1). This flips at most $|X_i| - 1 = r \le c$ variables per hit $X_i$, hence $\le c \cdot |B \cap X_i|$.
- If $B \cap U \neq \emptyset$, add $U \setminus B$ to $S$ (all variables of $U$ become $1$, satisfying (C4a,b), at cost $\le |U| - 1 = r \le c \le c \cdot |B \cap U|$).
- Repair $\Gamma_{r, c}(W)$ using Lemma 2(2):
  - In Case 2a, $B \subseteq \bigcup_{j=1}^r C_j$ (so no other block is hit at all), and $|S| \le cr = s$.
  - In Case 2b, add $S_\Gamma$ (cost $\le c \cdot |B \cap (F \cup G \cup F' \cup H \cup H' \cup D)|$).
- Because the groups are pairwise disjoint, in Case 2b:
  $$|S| \le c|B \cap Y| + |B \cap E| + c|B \cap X| + c|B \cap U| + c|B \cap (F \cup G \cup F' \cup H \cup H' \cup D)| \le c |B| \le cr = s.$$

**Case 2: $a \in B$** (so $A(a) = 1$, keeping (C1) and (C4a) satisfied automatically).
- Since $|B \setminus \{a\}| \le r - 1$, some $C_{j^*}$ is disjoint from $B$, so Lemma 2(2) is always in Case 2b; add $S_\Gamma$ to $S$ (cost $\le c \cdot |B \cap (F \cup G \cup F' \cup H \cup H' \cup D)|$).
- If $B \cap U = \emptyset$, add $u_0$ to $S$ (cost $1$), so $A(u_0) = 1$ and $A(u_1) = 0$ (since $r \ge 3$). If $B \cap U \neq \emptyset$, since $|B| \le r < r + 1 = |U|$, $U$ already contains a $1$ (in $B$) and a $0$ (outside $B$), so cost is $0$. In both cases (C4b) holds.
- Define $R := Y \cup F \cup G \cup F' \cup H \cup H' \cup D$, and let $b_R := |B \cap R|$, $b_E := |B \cap E|$, $b_X := |B \cap X|$. Since $a \in B$, we have $b_R + b_E + b_X \le r - 1$.
  - **Subcase 2a:** $b_E \ge 1$ (some $e \in E$ lies in $B$, so $A(e) = 1$ and $E_{\mathrm{pos}}$ is true!).
    Then (C6) and the $k = 1$ clause of (C5) are satisfied. For each $k \in \{2, \dots, n_z\}$ with $B \cap Z_k = \emptyset$, add $z^+_k$ to $S$ (cost $\le n_z - 1 = c - 2$). Using $b_E \ge 1$ and $c \ge 3$:
    $$|S| \le c b_R + b_E + 1 + (c - 2) = c b_R + b_E + c - 1 \le c(b_R + b_E) \le c(r - 1) < s.$$
    (Check: $b_E + c - 1 \le c b_E \iff c - 1 \le (c - 1) b_E$, TRUE for all $b_E \ge 1$!)
  - **Subcase 2b:** $b_E = 0$ and $x_{i, 0} \in B$ for some $i \in [n_x]$ (so $b_X \ge 1$, hence $b_R \le r - 2$).
    Since $|B \setminus \{a, x_{i, 0}\}| \le r - 2 < r$, there exists $p \in [r]$ with $x_{i, p} \notin B$. Thus $(A(x_{i, 0}), A(x_{i, p})) = (1 - x^*_i, x^*_i)$. Add $e^+_{i, p}$ (if $x^*_i = 0$) or $e^-_{i, p}$ (if $x^*_i = 1$) to $S$ (cost $1$). This satisfies (C2) (since $(x_{i, 0}, x_{i, p})$ matches the guarded pattern), sets $E_{\mathrm{pos}}$ true, and waives (C6) and the $k = 1$ clause of (C5). For each $k \in \{2, \dots, n_z\}$ with $B \cap Z_k = \emptyset$, add $z^+_k$ to $S$ (cost $\le n_z - 1 = c - 2$). Total:
    $$|S| \le c b_R + 1 + 1 + (c - 2) = c b_R + c \le c(r - 1) < s.$$
  - **Subcase 2c:** $b_E = 0$ and $x_{i, 0} \notin B$ for all $i \in [n_x]$.
    Then $A(x_{i, 0}) = x^*_i$ for every $i \in [n_x]$. Let $y^*_j := A(y_j)$ for each $j \in [n_y]$. By assumption on $x^*$, there exists $z^* \in \{0, 1\}^{n_z}$ with $\psi(x^*, y^*, z^*) = 1$. For each $k \in [n_z]$: if $z^*_k = 1$ and $z^+_k \notin B$, add $z^+_k$ to $S$; if $z^*_k = 0$ and $z^-_k \notin B$, add $z^-_k$ to $S$. (At most $n_z = c - 1$ flips.) Under $A$, for every $k \in [n_z]$: if $z^*_k = 1$ then $A(z^+_k) = 1$, and if $z^*_k = 0$ then $A(z^-_k) = 1$; thus every clause of (C5) holds and every literal in $\widehat{C}$ true under $(x^*, y^*, z^*)$ is true under $A$, so (C6) holds. Total:
    $$|S| \le c b_R + 1 + (c - 1) = c(b_R + 1) \le c r = s.$$

Hence $M$ is a $\delta(r, s)$-model of $\phi$.

---

#### ($\Leftarrow$) Soundness
Suppose $M$ is a $\delta(r, s)$-model of $\phi$.

1. **$M(a) = 0$.** Suppose for contradiction $M(a) = 1$. By (C4b), $U = \{u_0, \dots, u_r\}$ contains some $p$ with $M(u_p) = 0$ and some $p'$ with $M(u_{p'}) = 1$. The break $B = \{a, u_p, u_{p'}\}$ has size $|B| = 3 \le r$ and yields $(M \oplus B)(a, u_p, u_{p'}) = (0, 1, 0)$, which falsifies (C4a) $(a \lor \neg u_p \lor u_{p'})$ for every repair $S$ disjoint from $B$, a contradiction.
2. **$M(w) = 0$ for all $w \in W = E \cup E' \cup Y \cup Z$.** Immediate from Lemma 2(1) applied to (C7) $\Gamma_{r, c}(W) \subseteq \phi$.
3. **$M(x_{i, 0}) = M(x_{i, p})$ for all $i \in [n_x], p \in [r]$.** Immediate from $M(a) = 0$ and (C1). Define $x^*_i := M(x_{i, 0})$.
4. **$M(u_0) = M(u_1) = \dots = M(u_r)$.** Immediate from $M(a) = 0$ and (C4a).
5. **For every $y^* \in \{0, 1\}^{n_y}$, there exists $z^* \in \{0, 1\}^{n_z}$ with $\psi(x^*, y^*, z^*) = 1$.**
   Fix $y^* \in \{0, 1\}^{n_y}$ and define the break set
   $$B := \{a\} \cup \{y_j : j \in [n_y],\, y^*_j = 1\} \cup \{dy_j : j \in [n_y],\, y^*_j = 0\}.$$
   Then $|B| = 1 + n_y = r$. Let $S \subseteq V \setminus B$ with $|S| \le s = cr$ be a repair such that $A := M \oplus B \oplus S \models \phi$. Note $A(a) = 1$, and consider the following pairwise disjoint subsets of $V \setminus B$:
   - For each $j$ with $y^*_j = 1$: $\{y'_{j, 1}, \dots, y'_{j, c}\}$. Since $y_j \in B$ flips $0 \to 1$ and $M(y'_{j, t}) = 0$, clauses (C3) force all $c$ variables into $S$.
   - For each $j$ with $y^*_j = 0$: $\{dy'_{j, 1}, \dots, dy'_{j, c}\}$. Since $dy_j \in B$ flips $0 \to 1$ and $M(dy'_{j, t}) = 0$, clauses (C3) force all $c$ variables into $S$.
   - $U$: since $A(a) = 1$ and all variables of $U$ agree in $M$ (and $U \cap B = \emptyset$), (C4b) forces $|S \cap U| \ge 1$.
   - $Z_1 \cup E$: since $A(a) = 1$ and $M(w) = 0$ for all $w \in Z_1 \cup E$, (C5) for $k = 1$ forces $|S \cap (Z_1 \cup E)| \ge 1$.
   - $Z_k$ for each $k \in \{2, \dots, n_z\}$: since $A(a) = 1$ and $M(z^+_k) = M(z^-_k) = 0$, (C5) forces $|S \cap Z_k| \ge 1$.

   The sum of these minimum contributions is
   $$c n_y + 1 + 1 + (n_z - 1) = c(r - 1) + 1 + n_z = c(r - 1) + c = cr = s.$$
   Because $|S| \le s$, equality holds everywhere and $S$ contains **no** variable outside these sets. In particular:
   - For every $j \in [n_y]$: if $y^*_j = 1$ then $y_j \in B$ gives $A(y_j) = 1$; if $y^*_j = 0$ then $y_j \notin B \cup S$ gives $A(y_j) = M(y_j) = 0$. So $A(y_j) = y^*_j$.
   - For every $i \in [n_x], p \in \{0, \dots, r\}$: $x_{i, p} \notin B \cup S$, so $A(x_{i, p}) = M(x_{i, p}) = x^*_i$.
   - For every $e' \in E'$: $e' \notin B \cup S$, so $A(e') = M(e') = 0$.
   - By (C2), for every $(i, p)$: since $A(e'^+_{i, p}) = 0$ and $A(x_{i, 0}) = A(x_{i, p}) = x^*_i$, at least one of $x_{i, 0}$ and $\neg x_{i, p}$ is false under $A$, forcing $A(e^+_{i, p}) = 0$; symmetrically, $A(e^-_{i, p}) = 0$. Thus $E_{\mathrm{pos}}$ is **false** under $A$!
   - Consequently, $|S \cap Z_1| = 1$ and $|S \cap Z_k| = 1$ for every $k \in \{2, \dots, n_z\}$. Define $z^*_k := A(z^+_k) \in \{0, 1\}$. Since exactly one of $z^+_k, z^-_k$ was flipped from $0$ to $1$, we have $A(z^-_k) = 1 - z^*_k$.
   - Since $A(a) = 1$, $E_{\mathrm{pos}}$ is false, $A(x_{i, 0}) = x^*_i$, $A(y_j) = y^*_j$, $A(z^+_k) = z^*_k$, and $A(z^-_k) = 1 - z^*_k$, clauses (C6) imply $\psi(x^*, y^*, z^*) = 1$.

Thus $\Phi$ is true. $\square$

---

## 5. Companion Theorem: $\delta(r, s)$-2-SAT $\in \Sigma_2^p$ (Theorem 3)

**Theorem 3.** For any 2-CNF formula $\phi$ on variable set $V$, any satisfying assignment $M \models \phi$, and any break set $B \subseteq V$, deciding whether there exists a disjoint repair set $S \subseteq V \setminus B$ with $|S| \le s$ such that $M \oplus B \oplus S \models \phi$ is solvable in polynomial time. Consequently, $\delta(r, s)$-2-SAT with $r$ and $s$ in the input (in unary or binary) belongs to $\Sigma_2^p$.

*Proof.*
Given $(\phi, M, B)$, evaluate every literal under $M$. For each clause $C = (\ell_1 \lor \ell_2)$ of $\phi$ (ignoring tautologies, and handling any unit clause $(\ell)$ as $(\ell \lor \ell)$):
- Since $M \models \phi$, at least one literal of $C$ evaluates to $1$ under $M$.
- If $M(\ell_1) = 1$ and $M(\ell_2) = 0$, let $u = \mathrm{var}(\ell_1)$ and $v = \mathrm{var}(\ell_2)$, and add the directed edge $u \to v$ to the **propagation digraph** $G_M$ on vertex set $V$.
- If $M(\ell_1) = 1$ and $M(\ell_2) = 1$, let $u = \mathrm{var}(\ell_1)$ and $v = \mathrm{var}(\ell_2)$, and add the undirected edge $\{u, v\}$ (allowing self-loops if $u = v$, from a unit clause) to the **conflict graph** $F_M$ on vertex set $V$.

Let $R := R_{G_M}(B) \subseteq V$ be the set of all vertices reachable from $B$ in $G_M$ (including $B$ itself, computable in linear time by BFS/DFS).

**Claim:** A disjoint repair $S \subseteq V \setminus B$ satisfies $M \oplus B \oplus S \models \phi$ if and only if $R \subseteq B \cup S$ and $B \cup S$ is an independent set in $F_M$ (no edge $\{u, v\} \in E(F_M)$ has both $u \in B \cup S$ and $v \in B \cup S$, including no self-loop $\{u, u\}$ with $u \in B \cup S$).

*Proof of Claim.* Let $X := B \cup S$ and $A := M \oplus X$. For any clause $C = (\ell_1 \lor \ell_2)$:
- If $M(\ell_1) = 1, M(\ell_2) = 0$ (edge $u \to v$ in $G_M$): $A(\ell_1) = 1$ iff $u \notin X$, and $A(\ell_2) = 1$ iff $v \in X$. So $A \models C$ iff $(u \in X \Rightarrow v \in X)$. Across all such clauses, this holds for all $u \to v$ in $G_M$ and $B \subseteq X$ iff $R_{G_M}(B) \subseteq X$.
- If $M(\ell_1) = 1, M(\ell_2) = 1$ (edge $\{u, v\}$ in $F_M$): $A(\ell_1) = 1$ iff $u \notin X$, and $A(\ell_2) = 1$ iff $v \notin X$. So $A \models C$ iff not both $u \in X$ and $v \in X$, i.e., $X$ is independent in $F_M$. $\square$

By the Claim, since $R$ is the unique inclusion-minimal set containing $B$ and closed under $G_M$, and independence in $F_M$ is downward-closed (hereditary): a valid repair $S \subseteq V \setminus B$ with $|S| \le s$ exists **if and only if** $R$ is independent in $F_M$ and $|R \setminus B| \le s$ (witnessed by the unique minimum repair $S^* := R \setminus B$). Both conditions are checkable in linear time $O(|V| + |\phi|)$.

Clamping $r \leftarrow \min(r, |V|)$ and $s \leftarrow \min(s, |V|)$, the decision problem
$$\exists M \in \{0, 1\}^V \;\forall B \subseteq V\,(|B| \le r) : \bigl(M \models \phi \;\land\; R_{G_M}(B) \text{ independent in } F_M \;\land\; |R_{G_M}(B) \setminus B| \le s\bigr)$$
therefore lies in $\Sigma_2^p$. $\square$
