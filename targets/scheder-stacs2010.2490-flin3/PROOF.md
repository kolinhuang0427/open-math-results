# Proof: $f_{\mathrm{LIN}}(3) = 3$

We settle the $k = 3$ case of Dominik Scheder's open problem (*STACS 2010*, LIPIcs Vol. 5, p. 631, §5; `arXiv:0905.1587v5`, p. 11):

> *"Let $f_{\mathrm{LIN}}(k)$ be the largest integer $d$ such that any linear $k$-CNF formula $F$ with $d(F) \le d$ is satisfiable. ... It is not difficult to show that $f(2) = f_{\mathrm{LIN}}(2) = 2$, but we do not know the value of $f_{\mathrm{LIN}}(k)$ for any $k \ge 3$."*

## Main Theorem

**Theorem.** $f_{\mathrm{LIN}}(3) = f(3) = 3$.

Specifically:
1. *(Lower bound.)* Every exact-$3$-CNF formula $F$ (and hence every linear exact-$3$-CNF formula) with $d(F) \le 3$ is satisfiable. Thus $f_{\mathrm{LIN}}(3) \ge f(3) \ge 3$.
2. *(Upper bound.)* There exists an explicit, strictly linear, monotone, exact-$4$-regular exact-$3$-CNF formula $F$ on $84$ variables and $112$ clauses (with every variable occurring either $3$ times positive and $1$ time negative, or $1$ time positive and $3$ times negative) that is minimally unsatisfiable. Thus $f_{\mathrm{LIN}}(3) \le 3$ (and $f(3) \le 3$).

*(Remark on definitions: Scheder, STACS 2010, p. 622 defines a $k$-clause as a clause with exactly $k$ literals over distinct variables, with no complementary pair $\{x, \bar{x}\}$, and a $k$-CNF formula as a set of $k$-clauses; $F$ is linear if $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for all distinct $C, D \in F$; $d_F(x) = |\{C \in F : x \in \operatorname{vbl}(C)\}|$ and $d(F) = \max_x d_F(x)$. Note that the upper bound witness $F$ is an exact-$3$-CNF, so $f_{\mathrm{LIN}}(3) \le 3$ also holds for $\le 3$-CNF; the lower bound $f(3) \ge 3$ uses exact $3$-clauses, matching Scheder's definition.)*

---

## 1. Proof of the Lower Bound: $f_{\mathrm{LIN}}(3) \ge f(3) \ge 3$

Let $F$ be any exact-$3$-CNF formula with $d(F) \le 3$. (If $F = \emptyset$, it is vacuously satisfiable.) Consider the bipartite graph $B = (F, V, E)$ where $V = \bigcup_{C \in F} \operatorname{vbl}(C)$ and $\{C, x\} \in E$ iff $x \in \operatorname{vbl}(C)$.

For any subset $S \subseteq F$ of clauses, count the edges incident to $S$:
- Since every clause $C \in S$ has exactly $3$ distinct variables, there are exactly $3|S|$ edges leaving $S$.
- Every variable $x \in N_B(S)$ has degree $d_F(x) \le 3$ in $F$, hence at most $3$ edges into $S$.

Therefore $3|S| = |E(S, N_B(S))| \le 3|N_B(S)|$, so $|N_B(S)| \ge |S|$ for all $S \subseteq F$.

By Hall's marriage theorem (proved self-containedly in Lemma 1 below for completeness), there exists an injective map $\mu : F \to V$ such that $\mu(C) \in \operatorname{vbl}(C)$ for every $C \in F$. Define a truth assignment $\beta : V \to \{0, 1\}$ by setting, for each $C \in F$:
- $\beta(\mu(C)) = 1$ if $\mu(C) \in C$ (positive literal), and
- $\beta(\mu(C)) = 0$ if $\overline{\mu(C)} \in C$ (negative literal);

and setting $\beta(x) = 0$ arbitrarily for all $x \notin \mu(F)$. Because $\mu$ is injective, $\beta$ is well-defined, and because each clause $C$ contains no complementary pair of literals, the literal on $\mu(C)$ in $C$ is uniquely determined and evaluates to $1$ under $\beta$. Thus $\beta$ satisfies every clause of $F$. Since every linear $3$-CNF is a $3$-CNF, $f_{\mathrm{LIN}}(3) \ge f(3) \ge 3$. $\square$

### Lemma 1 (Hall's Marriage Theorem, finite case)

*If $B = (L, R, E)$ is a finite bipartite graph satisfying $|N_B(S)| \ge |S|$ for every $S \subseteq L$, then $B$ has a matching covering $L$.*

*Proof.* By strong induction on $|L|$. For $|L| = 0$ the empty matching suffices. For $|L| \ge 1$, distinguish two cases:
- *Case 1:* $|N_B(S)| \ge |S| + 1$ for every nonempty proper subset $S \subsetneq L$. Pick any $\ell \in L$; since $|N_B(\{\ell\})| \ge 1$, pick $r \in N_B(\ell)$ and match $\ell$ to $r$. In $B' = (L \setminus \{\ell\}, R \setminus \{r\}, E')$, every nonempty $S \subseteq L \setminus \{\ell\}$ satisfies $|N_{B'}(S)| \ge |N_B(S)| - 1 \ge |S|$ (and $S = \emptyset$ holds trivially), so by IH $B'$ has a matching covering $L \setminus \{\ell\}$.
- *Case 2:* Some nonempty proper subset $S_0 \subsetneq L$ satisfies $|N_B(S_0)| = |S_0|$. By IH, the induced subgraph $B_1 = B[S_0 \cup N_B(S_0)]$ has a matching $M_1$ covering $S_0$ (and hence all of $N_B(S_0)$). Consider $B_2 = B[(L \setminus S_0) \cup (R \setminus N_B(S_0))]$. For any $T \subseteq L \setminus S_0$, $N_B(S_0 \cup T) = N_B(S_0) \sqcup N_{B_2}(T)$, so $|S_0| + |T| \le |N_B(S_0 \cup T)| = |S_0| + |N_{B_2}(T)|$, giving $|N_{B_2}(T)| \ge |T|$. Since $|L \setminus S_0| < |L|$, by IH $B_2$ has a matching $M_2$ covering $L \setminus S_0$. Then $M_1 \cup M_2$ is a matching covering $L$. $\square$

---

## 2. The 12-Clause Strictly Linear Enforcer $C_{\mathrm{lin}}(x, y)$

Let $a, b, c, d, e, f, g, h, x, y$ be $10$ distinct Boolean variables ($V_{\mathrm{aux}} = \{a, b, c, d, e, f, g, h\}$). Define the $12$-clause monotone exact-$3$-CNF formula $C_{\mathrm{lin}}(x, y)$ consisting of $8$ negative $3$-clauses and $4$ positive $3$-clauses:

**Negative clauses:**
1. $\{\bar{b}, \bar{c}, \bar{f}\}$
2. $\{\bar{a}, \bar{f}, \bar{h}\}$
3. $\{\bar{b}, \bar{d}, \bar{h}\}$
4. $\{\bar{a}, \bar{d}, \bar{e}\}$
5. $\{\bar{b}, \bar{e}, \bar{g}\}$
6. $\{\bar{a}, \bar{c}, \bar{g}\}$
7. $\{\bar{d}, \bar{f}, \bar{g}\}$
8. $\{\bar{c}, \bar{e}, \bar{h}\}$

**Positive clauses:**
9. $\{a, b, x\}$
10. $\{c, d, x\}$
11. $\{e, f, x\}$
12. $\{g, h, y\}$

### Lemma 2 (Properties of $C_{\mathrm{lin}}(x, y)$)

1. *(Syntax and monotonicity.)* Every clause has exactly $3$ distinct variables and is monotone (all negative in 1–8, all positive in 9–12).
2. *(Strict linearity.)* For any two distinct clauses $C, D \in C_{\mathrm{lin}}(x, y)$, $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$.
3. *(Degrees.)* Each auxiliary variable $v \in V_{\mathrm{aux}}$ appears $1$ time positive and $3$ times negative (total degree $4$). Variable $x$ appears $3$ times positive and $0$ times negative; variable $y$ appears $1$ time positive and $0$ times negative.
4. *(Forcing semantics.)* A truth assignment $\beta : \{x, y\} \to \{0, 1\}$ extends to a satisfying assignment $\beta' : \{x, y\} \cup V_{\mathrm{aux}} \to \{0, 1\}$ of $C_{\mathrm{lin}}(x, y)$ if and only if $\beta(x) = 1$ or $\beta(y) = 1$.
5. *(Minimality at $(0, 0)$.)* For every clause $C \in C_{\mathrm{lin}}(x, y)$, the assignment $\beta(x) = \beta(y) = 0$ extends to a satisfying assignment of $C_{\mathrm{lin}}(x, y) \setminus \{C\}$.

*Proof.*
1. Immediate by inspection of clauses 1–12.

2. We list all $12 \times 3 = 36$ unordered variable pairs appearing inside the $12$ clauses and confirm all $36$ are distinct:
   - Within $\{a, b, c, d, e, f, g, h\}$ ($\binom{8}{2} = 28$ pairs total):
     - Clause 9: $\{a, b\}$. Clause 10: $\{c, d\}$. Clause 11: $\{e, f\}$. Clause 12: $\{g, h\}$. (4 pairs.)
     - Clause 1: $\{b, c\}, \{b, f\}, \{c, f\}$.
     - Clause 2: $\{a, f\}, \{a, h\}, \{f, h\}$.
     - Clause 3: $\{b, d\}, \{b, h\}, \{d, h\}$.
     - Clause 4: $\{a, d\}, \{a, e\}, \{d, e\}$.
     - Clause 5: $\{b, e\}, \{b, g\}, \{e, g\}$.
     - Clause 6: $\{a, c\}, \{a, g\}, \{c, g\}$.
     - Clause 7: $\{d, f\}, \{d, g\}, \{f, g\}$.
     - Clause 8: $\{c, e\}, \{c, h\}, \{e, h\}$.
     (Notice these 8 triples cover all $28 - 4 = 24$ remaining pairs: $a$ pairs with $\{c,d,e,f,g,h\}$ in clauses 6,4,4,2,6,2; $b$ pairs with $\{c,d,e,f,g,h\}$ in clauses 1,3,5,1,5,3; $\{c,d\} \times \{e,f\}$ is covered by $\{c,f\}(1), \{d,e\}(4), \{d,f\}(7), \{c,e\}(8)$; $\{c,d\} \times \{g,h\}$ is covered by $\{c,g\}(6), \{d,h\}(3), \{d,g\}(7), \{c,h\}(8)$; $\{e,f\} \times \{g,h\}$ is covered by $\{e,g\}(5), \{f,h\}(2), \{f,g\}(7), \{e,h\}(8)$.)
   - Pairs involving $x$: $\{a, x\}, \{b, x\}, \{c, x\}, \{d, x\}, \{e, x\}, \{f, x\}$ (6 distinct pairs, clauses 9–11).
   - Pairs involving $y$: $\{g, y\}, \{h, y\}$ (2 distinct pairs, clause 12).
   Total: $4 + 24 + 6 + 2 = 36$ pairwise distinct pairs (also checked mechanically by `verify.py`). Thus no two distinct clauses share $2$ variables.

3. Count occurrences of each variable:
   - Positive: $a,b,x$ (9); $c,d,x$ (10); $e,f,x$ (11); $g,h,y$ (12) — so each $v \in V_{\mathrm{aux}}$ has $1$, $x$ has $3$, $y$ has $1$.
   - Negative: $a$ in (2,4,6); $b$ in (1,3,5); $c$ in (1,6,8); $d$ in (3,4,7); $e$ in (4,5,8); $f$ in (1,2,7); $g$ in (5,6,7); $h$ in (2,3,8) — so each $v \in V_{\mathrm{aux}}$ has $3$, $x$ and $y$ have $0$.

4. *($\Rightarrow$)* Suppose for contradiction that $\beta'$ satisfies $C_{\mathrm{lin}}(x, y)$ with $\beta'(x) = \beta'(y) = 0$. Clauses 9–12 reduce to the four positive $2$-clauses:
   $$(a \lor b),\quad (c \lor d),\quad (e \lor f),\quad (g \lor h).$$
   We split on $(a \lor b)$ and $(g \lor h)$ (4 cases; every implication uses one of clauses 1–6 or 9–12, and ends by falsifying clause 7 $\{\bar{d}, \bar{f}, \bar{g}\}$ or clause 8 $\{\bar{c}, \bar{e}, \bar{h}\}$):
   - **Case 1: $a = 1, g = 1$.** Clause 6 ($\{\bar{a},\bar{c},\bar{g}\}$) forces $c = 0$; clause 10 forces $d = 1$; clause 4 ($\{\bar{a},\bar{d},\bar{e}\}$) forces $e = 0$; clause 11 forces $f = 1$. Now $d = f = g = 1$, falsifying clause 7.
   - **Case 2: $a = 1, g = 0$.** Clause 12 forces $h = 1$; clause 2 ($\{\bar{a},\bar{f},\bar{h}\}$) forces $f = 0$; clause 11 forces $e = 1$; clause 4 ($\{\bar{a},\bar{d},\bar{e}\}$) forces $d = 0$; clause 10 forces $c = 1$. Now $c = e = h = 1$, falsifying clause 8.
   - **Case 3: $a = 0, g = 1$.** Clause 9 forces $b = 1$; clause 5 ($\{\bar{b},\bar{e},\bar{g}\}$) forces $e = 0$; clause 11 forces $f = 1$; clause 1 ($\{\bar{b},\bar{c},\bar{f}\}$) forces $c = 0$; clause 10 forces $d = 1$. Now $d = f = g = 1$, falsifying clause 7.
   - **Case 4: $a = 0, g = 0$.** Clause 9 forces $b = 1$ and clause 12 forces $h = 1$; clause 3 ($\{\bar{b},\bar{d},\bar{h}\}$) forces $d = 0$; clause 10 forces $c = 1$; clause 1 ($\{\bar{b},\bar{c},\bar{f}\}$) forces $f = 0$; clause 11 forces $e = 1$. Now $c = e = h = 1$, falsifying clause 8.

   *(Note: We never even needed to assume $b = 0$ in Cases 1–2 or $h = 0$ in Cases 1, 3, so all assignments with $x = y = 0$ are exhausted.)*

   *($\Leftarrow$)* Explicit extensions:
   - If $\beta(x) = 1$ (and $\beta(y) \in \{0, 1\}$ arbitrary): set $a = b = c = d = e = f = h = 0$ and $g = 1$. Then clauses 9–11 are satisfied by $x = 1$, clause 12 by $g = 1$, and every negative clause 1–8 contains at least one variable from $\{a, b, c, d, e, f, h\}$ (in fact at least two), all set to $0$.
   - If $\beta(x) = 0, \beta(y) = 1$: set $a = c = e = 1$ and $b = d = f = g = h = 0$. Then clauses 9, 10, 11 are satisfied by $a, c, e$ respectively, clause 12 by $y = 1$, and clauses 1–8 are satisfied by: 1 ($\bar{b}$), 2 ($\bar{f}$), 3 ($\bar{b}$), 4 ($\bar{d}$), 5 ($\bar{b}$), 6 ($\bar{g}$), 7 ($\bar{d}$), 8 ($\bar{h}$).

5. Verified explicitly by exhibiting a concrete assignment $\alpha_C : V_{\mathrm{aux}} \to \{0, 1\}$ satisfying $C_{\mathrm{lin}}(x, y) \setminus \{C\}$ with $x = y = 0$ for each of the $12$ clauses $C$ (note: for any removed negative clause, set the remaining $7$? No — we exhibit them directly below and verify all $12$ in `verify.py`):
   - Removing 1 ($\{\bar{b},\bar{c},\bar{f}\}$): $(a,b,c,d,e,f,g,h) = (0,1,1,0,0,1,1,0)$ (satisfies 9–12 via $b,c,f,g$; 2–8 via $\bar{a},\bar{h},\bar{a},\bar{e},\bar{a},\bar{d},\bar{e}$).
   - Removing 2 ($\{\bar{a},\bar{f},\bar{h}\}$): $(1,0,0,1,0,1,0,1)$ (9–12 via $a,d,f,h$; 1,3–8 via $\bar{c},\bar{b},\bar{e},\bar{b},\bar{c},\bar{g},\bar{c}$).
   - Removing 3 ($\{\bar{b},\bar{d},\bar{h}\}$): $(0,1,0,1,1,0,0,1)$ (9–12 via $b,d,e,h$; 1–2,4–8 via $\bar{c},\bar{a},\bar{a},\bar{g},\bar{a},\bar{f},\bar{c}$).
   - Removing 4 ($\{\bar{a},\bar{d},\bar{e}\}$): $(1,0,0,1,1,0,1,0)$ (9–12 via $a,d,e,g$; 1–3,5–8 via $\bar{b},\bar{f},\bar{b},\bar{b},\bar{c},\bar{f},\bar{h}$).
   - Removing 5 ($\{\bar{b},\bar{e},\bar{g}\}$): $(0,1,1,0,1,0,1,0)$ (9–12 via $b,c,e,g$; 1–4,6–8 via $\bar{f},\bar{a},\bar{d},\bar{a},\bar{a},\bar{d},\bar{h}$).
   - Removing 6 ($\{\bar{a},\bar{c},\bar{g}\}$): $(1,0,1,0,0,1,1,0)$ (9–12 via $a,c,f,g$; 1–5,7–8 via $\bar{b},\bar{h},\bar{b},\bar{d},\bar{b},\bar{d},\bar{e}$).
   - Removing 7 ($\{\bar{d},\bar{f},\bar{g}\}$): $(1,0,0,1,0,1,1,0)$ (9–12 via $a,d,f,g$; 1–6,8 via $\bar{b},\bar{h},\bar{b},\bar{e},\bar{b},\bar{c},\bar{c}$).
   - Removing 8 ($\{\bar{c},\bar{e},\bar{h}\}$): $(1,0,1,0,1,0,0,1)$ (9–12 via $a,c,e,h$; 1–7 via $\bar{b},\bar{f},\bar{b},\bar{d},\bar{b},\bar{g},\bar{d}$).
   - Removing 9 ($\{a,b,x\}$): $(0,0,1,0,0,1,1,0)$ (10–12 via $c,f,g$; 1–8 via $\bar{b},\bar{a},\bar{b},\bar{a},\bar{b},\bar{a},\bar{d},\bar{e}$).
   - Removing 10 ($\{c,d,x\}$): $(1,0,0,0,0,1,1,0)$ (9,11,12 via $a,f,g$; 1–8 via $\bar{b},\bar{h},\bar{b},\bar{e},\bar{b},\bar{c},\bar{d},\bar{c}$).
   - Removing 11 ($\{e,f,x\}$): $(1,0,1,0,0,0,0,1)$ (9,10,12 via $a,c,h$; 1–8 via $\bar{b},\bar{f},\bar{b},\bar{d},\bar{b},\bar{g},\bar{d},\bar{e}$).
   - Removing 12 ($\{g,h,y\}$): $(1,0,1,0,1,0,0,0)$ (9–11 via $a,c,e$; 1–8 via $\bar{b},\bar{f},\bar{b},\bar{d},\bar{b},\bar{g},\bar{d},\bar{h}$).

   $\square$

---

## 3. Proof of the Upper Bound: $f_{\mathrm{LIN}}(3) \le 3$

Define the $37$-clause forcing formula on a variable $x$ using three fresh variables $u, v, w$ and three pairwise disjoint copies of the $8$-variable auxiliary block $V_{\mathrm{aux}}$:
$$B_1(x) := C_{\mathrm{lin}}^{(1)}(u, x) \cup C_{\mathrm{lin}}^{(2)}(v, x) \cup C_{\mathrm{lin}}^{(3)}(w, x) \cup \{\{\bar{u}, \bar{v}, \bar{w}\}\}.$$

Now take three distinct variables $x_1, x_2, x_3$ and three pairwise disjoint copies $B_1^{(1)}(x_1), B_1^{(2)}(x_2), B_1^{(3)}(x_3)$ (sharing no variables at all across $i = 1, 2, 3$), and set:
$$F := \{\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}\} \cup B_1^{(1)}(x_1) \cup B_1^{(2)}(x_2) \cup B_1^{(3)}(x_3).$$

### Verification of All Properties

1. **Size:**
   - Each $B_1^{(i)}(x_i)$ introduces $3 + 3 \cdot 8 = 27$ fresh internal variables and $3 \cdot 12 + 1 = 37$ clauses.
   - Total variables: $3 + 3 \cdot 27 = 84$.
   - Total clauses: $1 + 3 \cdot 37 = 112$.

2. **Exact $3$-CNF and monotonicity:** Every clause of $F$ is either a clause of one of the $9$ copies of $C_{\mathrm{lin}}$ or one of the $4$ negative clauses $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$ ($i=1,2,3$), $\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}$. Hence every clause has exactly $3$ distinct variables and is monotone.

3. **Strict linearity:**
   - Inside each copy of $C_{\mathrm{lin}}$: holds by Lemma 2(2).
   - Between two distinct copies of $C_{\mathrm{lin}}$ in the same $B_1^{(i)}(x_i)$: their variable sets intersect only in $\{x_i\}$ (size $1$).
   - Between a copy of $C_{\mathrm{lin}}^{(j)}(t, x_i)$ ($t \in \{u_i, v_i, w_i\}$) and $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$: their variable sets intersect only in $\{t\}$ (size $1$).
   - Between $B_1^{(i)}(x_i)$ and $B_1^{(i')}(x_{i'})$ for $i \ne i'$: disjoint (intersection size $0$).
   - Between $B_1^{(i)}(x_i)$ and $\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}$: their variable sets intersect only in $\{x_i\}$ (size $1$).
   Thus $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$ for all distinct $C, D \in F$.

4. **Degree $d(F) = 4$ (exact $4$-regular, $(3,1)/(1,3)$-balanced):**
   - Each of the $9 \cdot 8 = 72$ auxiliary variables inside the $9$ copies of $C_{\mathrm{lin}}$ appears only in its own copy: $(1\text{ pos}, 3\text{ neg})$, total $4$ (Lemma 2(3)).
   - Each of the $9$ variables $u_i, v_i, w_i$ appears as the first argument of exactly one $C_{\mathrm{lin}}$ copy ($3\text{ pos}, 0\text{ neg}$) and once in $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$ ($0\text{ pos}, 1\text{ neg}$): $(3\text{ pos}, 1\text{ neg})$, total $4$.
   - Each of the $3$ variables $x_1, x_2, x_3$ appears as the second argument of three $C_{\mathrm{lin}}$ copies ($3\text{ pos}, 0\text{ neg}$) and once in $\{\bar{x}_1, \bar{x}_2, \bar{x}_3\}$ ($0\text{ pos}, 1\text{ neg}$): $(3\text{ pos}, 1\text{ neg})$, total $4$.
   Thus $d_F(v) = 4$ for all $84$ variables, and $d(F) = 4$.

5. **Unsatisfiability:** Let $\beta$ be any truth assignment to the $84$ variables of $F$, and suppose $\beta$ satisfies $F$. Fix $i \in \{1, 2, 3\}$. Since $\beta$ satisfies $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$, at least one $t \in \{u_i, v_i, w_i\}$ has $\beta(t) = 0$. Since $\beta$ also satisfies the copy of $C_{\mathrm{lin}}(t, x_i)$ in $B_1^{(i)}(x_i)$, Lemma 2(4) forces $\beta(x_i) = 1$. Since this holds for every $i \in \{1, 2, 3\}$, we get $\beta(x_1) = \beta(x_2) = \beta(x_3) = 1$, falsifying $\{\bar{x}_1, \bar{x}_2, \bar{x}_3\} \in F$, a contradiction. Hence $F$ is unsatisfiable, so $f_{\mathrm{LIN}}(3) \le 3$.

6. **Minimal unsatisfiability (bonus verification):** For any $C \in F$, $F \setminus \{C\}$ is satisfiable:
   - If $C = \{\bar{x}_1, \bar{x}_2, \bar{x}_3\}$: set $x_i = 1$, $u_i = 0$, $v_i = w_i = 1$ for each $i = 1, 2, 3$ (satisfying $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$), and extend $C_{\mathrm{lin}}^{(1)}(u_i, x_i)$ at $(0, 1)$ and $C_{\mathrm{lin}}^{(2)}(v_i, x_i), C_{\mathrm{lin}}^{(3)}(w_i, x_i)$ at $(1, 1)$ by Lemma 2(4).
   - If $C = \{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$: set $x_i = 0$ and $u_i = v_i = w_i = 1$ (extending the $3$ copies in $B_1^{(i)}$ at $(1, 0)$ by Lemma 2(4)); for each $j \ne i$, set $x_j = 1$, $u_j = 0$, $v_j = w_j = 1$ (satisfying $\{\bar{u}_j, \bar{v}_j, \bar{w}_j\}$, extending $C_{\mathrm{lin}}^{(1)}(u_j, x_j)$ at $(0, 1)$ and the other two copies at $(1, 1)$ by Lemma 2(4)).
   - If $C$ belongs to a copy $C_{\mathrm{lin}}^{(r)}(t, x_i)$ (with $t \in \{u_i, v_i, w_i\}$): set $x_i = 0$, $t = 0$, and the other two variables of $\{u_i, v_i, w_i\}$ to $1$ (satisfying $\{\bar{u}_i, \bar{v}_i, \bar{w}_i\}$), extending $C_{\mathrm{lin}}^{(r)}(t, x_i) \setminus \{C\}$ at $(0, 0)$ by Lemma 2(5) and the other two copies in $B_1^{(i)}$ at $(1, 0)$ by Lemma 2(4); for each $j \ne i$, set $x_j = 1$, $u_j = 0$, $v_j = w_j = 1$ (satisfying $\{\bar{u}_j, \bar{v}_j, \bar{w}_j\}$, extending $C_{\mathrm{lin}}^{(1)}(u_j, x_j)$ at $(0, 1)$ and the other two copies at $(1, 1)$ by Lemma 2(4)).

Combining Sections 1 and 3 gives $3 \le f(3) \le f_{\mathrm{LIN}}(3) \le 3$, hence $f_{\mathrm{LIN}}(3) = f(3) = 3$. $\square$

---

## 4. Remark on $k = 2$ (Scheder's Baseline)

For completeness, $f(2) = f_{\mathrm{LIN}}(2) = 2$:
- Lower bound: for any exact-$2$-CNF with $d(F) \le 2$, every $S \subseteq F$ has $2|S| \le 2|N_B(S)|$, so Hall's theorem (Lemma 1) matches each clause to a distinct variable, satisfying $F$.
- Upper bound: the $4$-variable, $6$-clause strictly linear exact-$2$-CNF on $K_4$ (hence $d(F) = 3$),
  $$\{\{x_1, \bar{x}_2\},\ \{x_1, \bar{x}_3\},\ \{\bar{x}_1, x_4\},\ \{x_2, x_3\},\ \{\bar{x}_2, \bar{x}_4\},\ \{\bar{x}_3, \bar{x}_4\}\},$$
  is unsatisfiable ($x_1 = 0 \Rightarrow x_2 = x_3 = 0$, falsifying $\{x_2, x_3\}$; $x_1 = 1 \Rightarrow x_4 = 1 \Rightarrow x_2 = x_3 = 0$, falsifying $\{x_2, x_3\}$).

---

## 5. Exact Non-Claims

- Values of $f_{\mathrm{LIN}}(k)$ for $k \ge 4$ and the asymptotic relationship between $f(k)$ and $f_{\mathrm{LIN}}(k)$ are **not** settled here.
- Other open problems in Scheder (*STACS 2010*, §5) — explicit singly-exponential unsatisfiable linear $k$-CNFs and general resolution lower bounds for linear $k$-CNFs — are **not** addressed here.
- NP-completeness of linear monotone `3-SAT-(3,1)/(1,3)` is **not** claimed here.
