# Disproof of the Weighted Plurality `weak-FDRP` Conjecture (`arXiv:1606.05837v1`, §5.2)

## Theorem
The weighted Plurality game form with lexicographic tie-breaking, $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$, is **not** weak-FDRP. More strongly, there exists a 3-voter, 4-candidate game with $\hat{\mathbf{s}} = (0, 1, 2, 3)$ and $\vec{w} = (1, 2, 3)$ (the exact weight and initial-score parameters of Theorem `th:f_star` in `arXiv:1606.05837v1`, line 1299) such that, starting from the **truthful** profile $\vec{a}^0 = (a, b, a)$, **every** sequence of direct replies stays forever inside a closed set $R$ of 13 profiles, each of which has at least one outgoing direct reply (and hence none of which is a direct-reply equilibrium or a pure Nash equilibrium).

In particular, there is no direct-reply scheduler $\phi$ guaranteeing convergence from the truthful state (let alone from every initial state $\vec{a}^0 \in C^n$).

*(Scope remark: This refutes the conjecture that $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is weak-FDRP. It does **not** refute the weaker parenthetical statement that $f^{PL}_{\hat{\mathbf{s}}, \vec{w}}$ is weak-FIP when indirect better replies are allowed: in the game below, an indirect reply exits $R$ and can reach the pure Nash equilibrium $(d, b, b)$.)*

---

## Construction

Let the candidate set be $C = \{a, b, c, d\}$ (indexed $0, 1, 2, 3$) with lexicographic tie-breaking in favor of the smallest index: $a \triangleright b \triangleright c \triangleright d$. (This matches `plurality.TEAC_new.tex` line 322 and `f_star.tex`, where $(c, b, a)$ gives scores $(3, 3, 3, 3)$ and winner $a$.)

Set:
- Initial fixed score vector: $\hat{\mathbf{s}} = (0, 1, 2, 3)$ (for $a, b, c, d$, respectively).
- Strategic voters: $N = \{1, 2, 3\}$ with weights $\vec{w} = (1, 2, 3)$.
- Strict preference profile $\vec{Q}$:
  - Voter $1$ ($w_1 = 1$): $a \succ_1 d \succ_1 c \succ_1 b$.
  - Voter $2$ ($w_2 = 2$): $b \succ_2 c \succ_2 d \succ_2 a$.
  - Voter $3$ ($w_3 = 3$): $a \succ_3 b \succ_3 c \succ_3 d$.
- Initial profile (truthful): $\vec{a}^0 = (a, b, a)$.

For any profile $\vec{a} = (a_1, a_2, a_3) \in C^3$, the final score of $x \in C$ is
$$s_{\vec{a}}(x) = \hat{s}(x) + \sum_{i \in \{1,2,3\} : a_i = x} w_i,$$
and the winner is $f(\vec{a}) = \arg\max_{x \in C} (s_{\vec{a}}(x), -\mathrm{idx}(x))$.
A unilateral deviation $\vec{a} \xrightarrow{i} \vec{a}' = (x, \vec{a}_{-i})$ (with $x \neq a_i$) is a **direct reply** (`plurality.TEAC_new.tex`, line 470) if and only if:
1. $f(\vec{a}') = x$, and
2. $x \succ_i f(\vec{a})$.

Note that if $\vec{a}$ has an outgoing direct reply, then $\vec{a}$ is neither a pure Nash equilibrium nor a direct-reply equilibrium.

---

## Proof (Complete Enumeration of All Outgoing Direct Replies on $R$)

Let $R \subset C^3$ consist of the following 13 profiles. For each $\vec{a} \in R$, let $\vec{s}_{-i}$ denote the score vector after removing voter $i$'s weight $w_i$ from $a_i$. A candidate $x \neq a_i$ can become the winner by voter $i$ switching to $x$ iff $(s_{-i}(x) + w_i, -\mathrm{idx}(x))$ strictly dominates $(s_{-i}(y), -\mathrm{idx}(y))$ for every $y \neq x$.

We list every profile $\vec{a} \in R$, its score vector $(s(a), s(b), s(c), s(d))$, winner $f(\vec{a})$, and **all** valid direct replies of all three voters (checking every candidate $x \neq a_i$ strictly preferred to $f(\vec{a})$ by voter $i$):

1. **$(a, b, a)$**, scores $(4, 3, 2, 3)$, winner **$a$**:
   - v1 ($w_1=1$): $a$ is top choice → none.
   - v2 ($w_2=2$, $b \succ_2 c \succ_2 d \succ_2 a$): $s_{-2}=(4,1,2,3)$. Try $c$: $2+2=4$ ties $a$ and loses $a \triangleright c$; try $d$: $3+2=5 > 4$ → **v2 → $d$: $(a, d, a) \in R$**.
   - v3 ($w_3=3$): $a$ is top choice → none.

2. **$(a, c, a)$**, scores $(4, 1, 4, 3)$, winner **$a$** ($a \triangleright c$):
   - v1: $a$ is top → none.
   - v2 ($w_2=2$, $b \succ_2 c \succ_2 d \succ_2 a$): $s_{-2}=(4,1,2,3)$. Try $b$: $1+2=3 < 4$; try $d$: $3+2=5 > 4$ → **v2 → $d$: $(a, d, a) \in R$**.
   - v3: $a$ is top → none.

3. **$(a, d, a)$**, scores $(4, 1, 2, 5)$, winner **$d$**:
   - v1 ($w_1=1$, $a \succ_1 d$): already votes $a$ → none.
   - v2 ($w_2=2$, $b \succ_2 c \succ_2 d$): $s_{-2}=(4,1,2,3)$. Try $b$: $1+2=3 < 4$; try $c$: $2+2=4$ ties $a$ and loses $a \triangleright c$ → none.
   - v3 ($w_3=3$, $a \succ_3 b \succ_3 c \succ_3 d$): $s_{-3}=(1,1,2,5)$. Already votes $a$. Try $b$: $1+3=4 < 5$; try $c$: $2+3=5$ ties $d$ and wins $c \triangleright d$ → **v3 → $c$: $(a, d, c) \in R$**.

4. **$(a, d, c)$**, scores $(1, 1, 5, 5)$, winner **$c$** ($c \triangleright d$):
   - v1 ($w_1=1$, $a \succ_1 d \succ_1 c$): already votes $a$. Try $d$: $5+1=6 > 5$ → **v1 → $d$: $(d, d, c) \in R$**.
   - v2 ($w_2=2$, $b \succ_2 c$): $s_{-2}=(1,1,5,3)$. Try $b$: $1+2=3 < 5$ → none.
   - v3 ($w_3=3$, $a \succ_3 b \succ_3 c$): $s_{-3}=(1,1,2,5)$. Try $a$: $1+3=4 < 5$; try $b$: $1+3=4 < 5$ → none.

5. **$(d, d, c)$**, scores $(0, 1, 5, 6)$, winner **$d$**:
   - v1 ($w_1=1$, $a \succ_1 d$): $s_{-1}=(0,1,5,5)$. Try $a$: $0+1=1 < 5$ → none.
   - v2 ($w_2=2$, $b \succ_2 c \succ_2 d$): $s_{-2}=(0,1,5,4)$. Try $b$: $1+2=3 < 5$; try $c$: $5+2=7 > 5$ → **v2 → $c$: $(d, c, c) \in R$**.
   - v3 ($w_3=3$, $a \succ_3 b \succ_3 c \succ_3 d$): $s_{-3}=(0,1,2,6)$. Try $a$: $3 < 6$; try $b$: $4 < 6$; try $c$: $5 < 6$ → none.

6. **$(d, c, c)$**, scores $(0, 1, 7, 4)$, winner **$c$**:
   - v1 ($w_1=1$, $a \succ_1 d \succ_1 c$): $s_{-1}=(0,1,7,3)$. Try $a$: $1 < 7$; already votes $d$ → none.
   - v2 ($w_2=2$, $b \succ_2 c$): $s_{-2}=(0,1,5,4)$. Try $b$: $3 < 5$ → none.
   - v3 ($w_3=3$, $a \succ_3 b \succ_3 c$): $s_{-3}=(0,1,4,4)$. Try $a$: $3 < 4$; try $b$: $1+3=4$ ties $c,d$ and wins $b \triangleright c \triangleright d$ → **v3 → $b$: $(d, c, b) \in R$**.

7. **$(d, c, b)$**, scores $(0, 4, 4, 4)$, winner **$b$** ($b \triangleright c \triangleright d$):
   - v1 ($w_1=1$, $a \succ_1 d \succ_1 c \succ_1 b$): $s_{-1}=(0,4,4,3)$. Try $a$: $1 < 4$; already votes $d$; try $c$: $4+1=5 > 4$ → **v1 → $c$: $(c, c, b) \in R$**.
   - v2 ($w_2=2$, $b \succ_2 c \succ_2 d \succ_2 a$): $b$ is top → none.
   - v3 ($w_3=3$, $a \succ_3 b$): $s_{-3}=(0,1,4,4)$. Try $a$: $3 < 4$ → none.

8. **$(c, c, b)$**, scores $(0, 4, 5, 3)$, winner **$c$**:
   - v1 ($w_1=1$, $a \succ_1 d \succ_1 c$): $s_{-1}=(0,4,4,3)$. Try $a$: $1 < 4$; try $d$: $3+1=4$ ties $b,c$ and loses $b \triangleright d$ → none.
   - v2 ($w_2=2$, $b \succ_2 c$): $s_{-2}=(0,4,3,3)$. Try $b$: $4+2=6 > 3$ → **v2 → $b$: $(c, b, b) \in R$**.
   - v3 ($w_3=3$, $a \succ_3 b \succ_3 c$): $s_{-3}=(0,1,5,3)$. Try $a$: $3 < 5$; already votes $b$ → none.

9. **$(c, b, b)$**, scores $(0, 6, 3, 3)$, winner **$b$**:
   - v1 ($w_1=1$, $a \succ_1 d \succ_1 c \succ_1 b$): $s_{-1}=(0,6,2,3)$. All alternatives yield score $\le 4 < 6$ → none.
   - v2 ($w_2=2$, $b$ is top) → none.
   - v3 ($w_3=3$, $a \succ_3 b$): $s_{-3}=(0,3,3,3)$. Try $a$: $0+3=3$ ties $b,c,d$ and wins $a \triangleright b \triangleright c \triangleright d$ → **v3 → $a$: $(c, b, a) \in R$**.

10. **$(c, b, a)$**, scores $(3, 3, 3, 3)$, winner **$a$** ($a \triangleright b \triangleright c \triangleright d$):
    - v1: $a$ is top → none.
    - v2 ($w_2=2$, $b \succ_2 c \succ_2 d \succ_2 a$): $s_{-2}=(3,1,3,3)$. Already votes $b$. Try $c$: $3+2=5 > 3$ → **v2 → $c$: $(c, c, a) \in R$**; try $d$: $3+2=5 > 3$ → **v2 → $d$: $(c, d, a) \in R$**.
    - v3: $a$ is top → none.

11. **$(c, c, a)$**, scores $(3, 1, 5, 3)$, winner **$c$**:
    - v1 ($w_1=1$, $a \succ_1 d \succ_1 c$): $s_{-1}=(3,1,4,3)$. Try $a$: $3+1=4$ ties $c$ and wins $a \triangleright c$ → **v1 → $a$: $(a, c, a) \in R$**; try $d$: $3+1=4$ ties $c$ and loses $c \triangleright d$ → none.
    - v2 ($w_2=2$, $b \succ_2 c$): $s_{-2}=(3,1,3,3)$. Try $b$: $1+2=3$ ties $a,c,d$ and loses $a \triangleright b$ → none.
    - v3 ($w_3=3$, $a \succ_3 b \succ_3 c$): $s_{-3}=(0,1,5,3)$. Already votes $a$; try $b$: $4 < 5$ → none.

12. **$(c, d, a)$**, scores $(3, 1, 3, 5)$, winner **$d$**:
    - v1 ($w_1=1$, $a \succ_1 d$): $s_{-1}=(3,1,2,5)$. Try $a$: $4 < 5$ → none.
    - v2 ($w_2=2$, $b \succ_2 c \succ_2 d$): $s_{-2}=(3,1,3,3)$. Try $b$: $1+2=3$ ties $a,c,d$ and loses $a \triangleright b$; try $c$: $3+2=5 > 3$ → **v2 → $c$: $(c, c, a) \in R$**.
    - v3 ($w_3=3$, $a \succ_3 b \succ_3 c \succ_3 d$): $s_{-3}=(0,1,3,5)$. Already votes $a$; try $b$: $4 < 5$; try $c$: $3+3=6 > 5$ → **v3 → $c$: $(c, d, c) \in R$**.

13. **$(c, d, c)$**, scores $(0, 1, 6, 5)$, winner **$c$**:
    - v1 ($w_1=1$, $a \succ_1 d \succ_1 c$): $s_{-1}=(0,1,5,5)$. Try $a$: $1 < 5$; try $d$: $5+1=6 > 5$ → **v1 → $d$: $(d, d, c) \in R$**.
    - v2 ($w_2=2$, $b \succ_2 c$): $s_{-2}=(0,1,6,3)$. Try $b$: $3 < 6$ → none.
    - v3 ($w_3=3$, $a \succ_3 b \succ_3 c$): $s_{-3}=(0,1,3,5)$. Try $a$: $3 < 5$; try $b$: $4 < 5$ → none.

## Conclusion
1. **Closure:** Every outgoing direct reply from every profile in $R$ lands in $R$.
2. **No equilibrium:** Every profile in $R$ has at least one outgoing direct reply (in fact, the 12 profiles $R \setminus \{(a,b,a)\}$ form a single strongly connected sink component, reached in one forced step from the truthful profile $(a,b,a)$ via $(a,b,a) \xrightarrow{v_2 \to d} (a,d,a)$).
3. Therefore, starting from the truthful profile $\vec{a}^0 = (a,b,a)$, **no** sequence of direct replies ever terminates, and in particular no pure Nash equilibrium is reachable by direct replies. Hence $f^{PL}_{(0,1,2,3),(1,2,3)}$ is **not** weak-FDRP. $\square$

---

## Corollary (Zero Fixed Voters, $\hat{\mathbf{s}} = \mathbf{0}$)
The disproof holds even with **no fixed voters** ($\hat{\mathbf{s}} = (0,0,0,0)$). Consider $n = 15$ strategic voters on $C = \{a,b,c,d\}$ (with tie-breaking $a \triangleright b \triangleright c \triangleright d$), initial score vector $\hat{\mathbf{s}} = (0,0,0,0)$, and weights $\vec{w}' = (2, 4, 6, \underbrace{1, \dots, 1}_{12})$:
- Voters $1, 2, 3$ have weights $(2, 4, 6)$ and the exact same preferences $\vec{Q}$ as above.
- $2$ unit-weight voters have preference $b \succ a \succ c \succ d$ (voting truthfully for $b$).
- $4$ unit-weight voters have preference $c \succ a \succ b \succ d$ (voting truthfully for $c$).
- $6$ unit-weight voters have preference $d \succ a \succ b \succ c$ (voting truthfully for $d$).

Let $\vec{d} = (b^2, c^4, d^6)$ denote the truthful profile of the 12 unit-weight voters, and let $R' = \{(\vec{a}, \vec{d}) : \vec{a} \in R\}$. The truthful initial profile is $((a,b,a), \vec{d}) \in R'$.

**Proof.** For every $(\vec{a}, \vec{d}) \in R'$, every candidate's score equals $2 s_{\vec{a}}(x)$, an **even** integer, so the winner $f(\vec{a}, \vec{d}) = f(\vec{a})$ and the outgoing direct replies of voters $1, 2, 3$ match those listed above identically (all strict inequalities and ties scale by $2$).

For any unit-weight voter $j$ voting truthfully for $t \in \{b, c, d\}$, let $cw = f(\vec{a})$ have score $2M$. Since all scores are even, switching $j$ from $t$ to any $x \neq t$ can make $x$ win (directly) only if $s_{(\vec{a},\vec{d})}(x) + 1 \ge 2M$ (with $x \neq cw$, since if $x = cw$ then $j$ does not change the winner). Hence either:
- $s_{(\vec{a},\vec{d})}(x) \le 2M - 2$, in which case $s'(x) \le 2M - 1 < 2M \le s'(cw)$ (impossible, as $cw \neq t$ when $t \neq cw$, and if $t = cw$ then $cw$ is $j$'s strictly top choice so $j$ has no improving deviation at all); or
- $s_{(\vec{a},\vec{d})}(x) = 2M$ (so $x$ is tied with $cw$ at $2M$). Inspecting all 13 states of $R$, ties for the maximum score occur in only four profiles: $(a,c,a)$ with $cw=a$ and tied $\{a,c\}$; $(a,d,c)$ with $cw=c$ and tied $\{c,d\}$; $(d,c,b)$ with $cw=b$ and tied $\{b,c,d\}$; and $(c,b,a)$ with $cw=a$ and tied $\{a,b,c,d\}$. In each case, if $t = cw$ then $j$ already gets her strictly top choice; if $t \neq cw$, then every candidate $x \neq t$ tied at $2M$ satisfies $x \in \{a, b, c, d\}$ and every unit-weight voter $j$ with $t \neq cw$ has ranking $t \succ_j a \succ_j b \succ_j c \succ_j d$ (restricted to $C \setminus \{t\}$), so $cw \triangleright x$ implies $cw \succ_j x$! Thus $j$ strictly prefers the current winner $cw$ over every other tied candidate $x$.

Therefore no unit-weight voter has any outgoing direct reply (in fact, `verify.py` confirms none has any indirect better reply either) from any profile in $R'$. Hence $R'$ is closed under all direct replies, every profile in $R'$ has an outgoing direct reply (from voters $1, 2, 3$), and no sequence of direct replies from the truthful profile $((a,b,a), \vec{d})$ ever converges. Thus $f^{PL}_{\mathbf{0}, (2,4,6,1^{12})}$ is **not** weak-FDRP. $\square$

*(Additional facts checked by `verify.py`: across all $4^3 = 64$ profiles of the 3-voter game, 43 cannot reach any pure Nash equilibrium by direct replies; allowing indirect better replies, the reachable set from $(a,b,a)$ has 23 states and contains the pure Nash equilibrium $(d,b,b)$.)*
