# Complete Resolution of the Complexity of Max-Closed Semilinear Constraint Satisfaction (Bodirsky & Mamino, 2015)

**Target:** `targets/bodirsky-1506.04184-maxclosed-semilinear-csp/`  
**Primary Source:** Manuel Bodirsky and Marcello Mamino, *"Tropically convex constraint satisfaction"*, `arXiv:1506.04184v2` (CSR 2016, `doi:10.1007/978-3-319-34171-2_7`; *Theory of Computing Systems* 2018, `doi:10.1007/s00224-017-9762-0`).  
**Resolution:** **$\operatorname{CSP}(\Gamma_0)$ is $\mathbf{NP}$-complete.** Consequently, $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP}$ if and only if $\mathbf{NP} = \mathbf{coNP}$.  
**Strengthenings:** The problem remains $\mathbf{NP}$-complete for (a) the closed fragment $\Gamma_0^{\mathrm{cl}} = (\mathbb{Q}; 1, -1, S_1, S_2, M_0)$ without $<$, even over $\mathbb{Z}$ and even if $1,-1$ are weakened to $\{x \le 1\}, \{x \le -1\}$; (b) the purely open fragment $\Gamma_0^{\mathrm{open}} = (\mathbb{Q}; U_1^{<}, U_{-1}^{<}, S_1^{<}, S_2^{<}, M_0^{<})$ (where $U_c^{<} = \{x \mid x < c\}$) without $\le$ or $=$; and (c) the two-variable-per-inequality fragment (`Max-2VPI`) using pure max-atoms together with only two non-translation-invariant 2-variable linear inequalities.

---

## 1. Exact Problem Statement and Novelty Verification

In `arXiv:1506.04184v2`, Bodirsky and Mamino characterize the class $\mathcal{C}$ of all max-closed semilinear relations over $\mathbb{Q}$ (relations preserved by the componentwise maximum polymorphism $(x, y) \mapsto \max(x, y)$) both syntactically via *semilinear Horn formulas* (`results.tex`, L43–62) and algebraically via primitive positive definability from the finite relational template (`results.tex`, L106–122):
$$
\Gamma_0 = (\mathbb{Q}; <, 1, -1, S_1, S_2, M_0),
$$
where:
- $<$ is the strict order $\{(x, y) \in \mathbb{Q}^2 \mid x < y\}$,
- $1$ and $-1$ denote the unary constant relations $\{1\}$ and $\{-1\}$ over $\mathbb{Q}$,
- $S_1 = \{(x, y) \in \mathbb{Q}^2 \mid 2x \le y\}$,
- $S_2 = \{(x, y, z) \in \mathbb{Q}^3 \mid x \le y + z\}$,
- $M_0 = \{(x, y, z) \in \mathbb{Q}^3 \mid x \le y \lor x \le z\}$.

Every max-closed semilinear relation has a primitive positive definition in $\Gamma_0$, and conversely every semilinear Horn formula $\Phi$ admits a linear-size polynomial-time computable primitive positive definition in $\Gamma_0$ (`results.tex`, L118–122; `syntax.tex`, L25 `\label{th-normal-form}`, parts (3)–(4)). While Bodirsky and Mamino prove that the translation-invariant (*tropically convex*) subfragment $\operatorname{CSP}(\Gamma_t)$ lies in $\mathbf{NP} \cap \mathbf{coNP}$ (`duality.tex`, L602 `\label{th-csp}`), they explicitly pose the complexity of general max-closed semilinear constraints as open (`intro.tex`, L158–163; `ms.tex`, L58–61):

> *"The complexity of the CSP for max-closed semilinear constraints, on the other hand, is open. Since this problem is more general than the max atoms problem, it is at least as hard as determining the winner of mean payoff games. But unlike the max-atoms problem, it is not known whether the CSP for max-closed semilinear constraints is in $\mathrm{coNP}$."*

**Gate 1 Novelty Check (`2026-12-29`):** Cross-checked `arXiv:1506.04184v2`, subsequent Bodirsky–Mamino–Viola papers (`LIPIcs.CSL.2018.12`, `ACM TOCL 2022` `10.1145/3488721`, `arXiv:1808.10068v2` median-closed semilinear), Allamigeon–Gaubert–Meunier (`10.1137/21m1446861`), Chatterjee–Luo–Saona–Svoboda (`arXiv:2412.12228`, AAAI 2025, which proves $\mathbf{NP}$-hardness for *equality* systems $x_k = q_k^\top x + b_k$ that are not max-closed), and Bodirsky's ERC PoCoCoP problem materials (`pococop.eu`), which continue to list the complexity of max-closed semilinear CSPs as open.

---

## 2. Main Theorems

**Theorem 1 (Main Theorem).** *The constraint satisfaction problem $\operatorname{CSP}(\Gamma_0)$ — equivalently, feasibility over $\mathbb{Q}$ of finite conjunctions of semilinear Horn clauses in binary representation — is $\mathbf{NP}$-complete. In particular, $\operatorname{CSP}(\Gamma_0) \in \mathbf{coNP}$ if and only if $\mathbf{NP} = \mathbf{coNP}$.*

**Theorem 2 (Sharp Fragment Strengthenings).** *Each of the following restricted subproblems is already $\mathbf{NP}$-complete:*
1. *(Closed fragment, no strict $<$):* $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ for $\Gamma_0^{\mathrm{cl}} = (\mathbb{Q}; 1, -1, S_1, S_2, M_0)$, even if the domain is restricted to $\mathbb{Z}$ and even if the unary relations $1, -1$ are replaced by the one-sided bounds $U_1 = \{x \mid x \le 1\}$ and $U_{-1} = \{x \mid x \le -1\}$.
2. *(Purely open fragment, no $\le$ or $=$):* $\operatorname{CSP}(\Gamma_0^{\mathrm{open}})$ for $\Gamma_0^{\mathrm{open}} = (\mathbb{Q}; U_1^{<}, U_{-1}^{<}, S_1^{<}, S_2^{<}, M_0^{<})$, where $U_c^{<} = \{x \mid x < c\}$, $S_1^{<} = \{2x < y\}$, $S_2^{<} = \{x < y + z\}$, and $M_0^{<} = \{x < y \lor x < z\}$.
3. *(Two-variable max-closed linear constraints, `Max-2VPI`):* Feasibility over $\mathbb{Q}$ of finite conjunctions of constraints of the form $x_i \le \max_{\ell} (\gamma_{i,\ell} x_{j(i,\ell)} + c_{i,\ell})$ with $\gamma_{i,\ell} \in \{\frac{1}{2}, 1, 3\}$ and binary-encoded $c_{i,\ell} \in \mathbb{Q}$ — indeed, even when every constraint except two 2-variable linear inequalities is a pure max-atom $x_i \le \max_\ell (x_{j(\ell)} + c_\ell)$.

---

## 3. Membership in $\mathbf{NP}$

**Proposition 1.** *The feasibility problem over $\mathbb{Q}$ for finite conjunctions of semilinear Horn clauses in binary representation — and hence $\operatorname{CSP}(\Gamma_0)$, $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$, $\operatorname{CSP}(\Gamma_0^{\mathrm{open}})$, and `Max-2VPI` — belongs to $\mathbf{NP}$.*

*Proof.* Let $\Phi = \bigwedge_{r=1}^m \bigvee_{\ell=1}^{d_r} (\bar a_{r,\ell}^\top \bar x \succ_{r,\ell} c_{r,\ell})$ be an instance in $n$ variables of total bit-length $L$, where $\succ_{r,\ell} \in \{\ge, >\}$. (For a $\operatorname{CSP}(\Gamma_0)$ instance, each atomic constraint is already a semilinear Horn clause with $d_r \in \{1, 2\}$; specifically $1(x)$ is $x \ge 1 \land -x \ge -1$, $-1(x)$ is $x \ge -1 \land -x \ge 1$, $x < y$ is $-x + y > 0$, $S_1(x,y)$ is $-2x + y \ge 0$, $S_2(x,y,z)$ is $-x + y + z \ge 0$, and $M_0(x,y,z)$ is $(-x + y \ge 0) \lor (-x + z \ge 0)$.)

Clearly $\Phi$ is satisfiable over $\mathbb{Q}^n$ if and only if there exists a choice tuple $(\ell_1, \dots, \ell_m) \in \prod_{r=1}^m \{1, \dots, d_r\}$ such that the resulting linear system
$$
A_1 x \le b_1 \;\wedge\; A_2 x < b_2
$$
(where $A_1 \in \mathbb{Q}^{m_1 \times n}, A_2 \in \mathbb{Q}^{m_2 \times n}$) has a solution $x \in \mathbb{Q}^n$. A nondeterministic polynomial-time machine guesses $(\ell_1, \dots, \ell_m)$ (of size $O(L)$) and verifies feasibility of $A_1 x \le b_1 \land A_2 x < b_2$ in deterministic polynomial time as follows:
- If $m_2 = 0$, test feasibility of the rational linear system $A_1 x \le b_1$ in polynomial time via Khachiyan's ellipsoid method.
- If $m_2 \ge 1$, introduce a single scalar variable $s \in \mathbb{Q}$ and consider the non-strict rational linear program
  $$
  \max\; s \quad \text{subject to} \quad A_1 x \le b_1,\;\; A_2 x + s \mathbf{1} \le b_2,\;\; s \le 1. \tag{LP-slack}
  $$
  If $x^* \in \mathbb{Q}^n$ satisfies $A_1 x^* \le b_1$ and $A_2 x^* < b_2$, then setting $s^* := \min\bigl(1, \min_{1 \le j \le m_2} (b_{2,j} - (A_2 x^*)_j)\bigr) \in \mathbb{Q}_{>0}$ gives a feasible point $(x^*, s^*)$ with strictly positive objective value $s^* > 0$. Conversely, if `(LP-slack)` is feasible with strictly positive optimal value (since the objective is bounded above by $1$, whenever feasible it attains a rational optimal value at a rational feasible point $(x^*, s^*)$ with $s^* > 0$), then $x^* \in \mathbb{Q}^n$ satisfies $A_1 x^* \le b_1$ and $A_2 x^* \le b_2 - s^*\mathbf{1} < b_2$. Solving `(LP-slack)` in polynomial time in $L$ therefore decides feasibility of $A_1 x \le b_1 \land A_2 x < b_2$ in $\mathbf{P}$. $\square$

---

## 4. The Monotone Triangle-Wave Gadget and Exact Gray-Code Inversion

Fix an integer $n \ge 1$. For every $t \in \mathbb{Q}$, define the **canonical envelope sequences** $A_k^*(t), B_k^*(t)$ ($0 \le k \le n - 1$) recursively by
$$
A_0^*(t) := 3t, \qquad B_0^*(t) := t + 2^{n+1},
$$
and for $0 \le k \le n - 2$:
$$
A_{k+1}^*(t) := \max\bigl(A_k^*(t),\; B_k^*(t)\bigr), \qquad B_{k+1}^*(t) := \min\bigl(A_k^*(t),\; B_k^*(t)\bigr) + 2^{n - k}.
$$
Define the **difference (triangle-wave) sequence** and **shifted literal envelopes** for $0 \le k \le n - 1$:
$$
w_k(t) := A_k^*(t) - B_k^*(t), \qquad \widehat{A}_k^*(t) := A_k^*(t) + 2^{n - k}, \qquad \widehat{B}_k^*(t) := B_k^*(t) + 2^{n - k}.
$$

Observe immediately that $A_0^*(t), B_0^*(t)$ are strictly increasing in $t$, and because $\max$ and $\min$ preserve monotonicity, every function $A_k^*(t), B_k^*(t), \widehat{A}_k^*(t), \widehat{B}_k^*(t)$ is monotonically nondecreasing in $t$.

### Lemma 1 (Exact Sum, Difference, and Shifted-Literal Identities)
*For every $t \in \mathbb{Q}$ and every $k \in \{0, 1, \dots, n - 1\}$:*
1. *$w_0(t) = 2t - 2^{n+1}$, and for $0 \le k \le n - 2$, $w_{k+1}(t) = |w_k(t)| - 2^{n - k}$.*
2. *$A_k^*(t) + B_k^*(t) = 4t + 2^{n+2} - 2^{n + 1 - k}$.*
3. *$\widehat{A}_k^*(t) = 2t + 2^{n+1} + \frac{1}{2} w_k(t)$ and $\widehat{B}_k^*(t) = 2t + 2^{n+1} - \frac{1}{2} w_k(t)$; in particular,*
   $$
   \widehat{A}_k^*(t) + \widehat{B}_k^*(t) = 2\bigl(2t + 2^{n+1}\bigr).
   $$

*Proof.*
(1) At $k = 0$, $w_0(t) = 3t - (t + 2^{n+1}) = 2t - 2^{n+1}$. For $0 \le k \le n - 2$, using the identity $\max(u, v) - \min(u, v) = |u - v|$ for all $u, v \in \mathbb{Q}$,
$$
w_{k+1}(t) = \max(A_k^*(t), B_k^*(t)) - \min(A_k^*(t), B_k^*(t)) - 2^{n - k} = |A_k^*(t) - B_k^*(t)| - 2^{n - k} = |w_k(t)| - 2^{n - k}.
$$
(2) We induct on $k$. For $k = 0$, $A_0^*(t) + B_0^*(t) = 3t + (t + 2^{n+1}) = 4t + 2^{n+1} = 4t + 2^{n+2} - 2^{n+1}$. Assuming the formula for $k \le n - 2$, the identity $\max(u, v) + \min(u, v) = u + v$ gives
$$
A_{k+1}^*(t) + B_{k+1}^*(t) = A_k^*(t) + B_k^*(t) + 2^{n - k} = 4t + 2^{n+2} - 2^{n + 1 - k} + 2^{n - k} = 4t + 2^{n+2} - 2^{n + 1 - (k+1)}.
$$
(3) From $A_k^*(t) = \frac{1}{2}\bigl((A_k^*(t) + B_k^*(t)) + w_k(t)\bigr)$ and (2),
$$
A_k^*(t) = 2t + 2^{n+1} - 2^{n - k} + \frac{1}{2} w_k(t), \qquad B_k^*(t) = 2t + 2^{n+1} - 2^{n - k} - \frac{1}{2} w_k(t).
$$
Adding $2^{n - k}$ to each yields $\widehat{A}_k^*(t) = 2t + 2^{n+1} + \frac{1}{2} w_k(t)$ and $\widehat{B}_k^*(t) = 2t + 2^{n+1} - \frac{1}{2} w_k(t)$, whose sum is $2(2t + 2^{n+1})$. $\square$

### Lemma 2 (Explicit Reflected-Binary Gray-Code Inversion)
*For every sign vector $s = (s_0, s_1, \dots, s_{n-1}) \in \{-1, +1\}^n$, define the integer*
$$
t^*(s) := 2^n + \sum_{r=0}^{n-1} \Biggl(\prod_{j=0}^{r} s_j\Biggr) 2^{n - 1 - r}.
$$
*Then $t^*(s)$ is an odd integer in $\{1, 3, 5, \dots, 2^{n+1} - 1\}$ (indeed, $s \mapsto t^*(s)$ is a bijection $\{-1, +1\}^n \to \{1, 3, \dots, 2^{n+1} - 1\}$), and for every $k \in \{0, 1, \dots, n - 1\}$:*
$$
w_k\bigl(t^*(s)\bigr) = \sum_{r=k}^{n-1} \Biggl(\prod_{j=k}^{r} s_j\Biggr) 2^{n - r}, \qquad s_k \cdot w_k\bigl(t^*(s)\bigr) \ge 2.
$$
*Consequently, at $t = t^*(s)$:*
- *if $s_k = +1$, then $\widehat{A}_k^*(t) \ge 2t + 2^{n+1} + 1$;*
- *if $s_k = -1$, then $\widehat{B}_k^*(t) \ge 2t + 2^{n+1} + 1$.*

*Proof.* Define $W_n(s) := 0$, and for $k = n - 1, n - 2, \dots, 0$ define
$$
W_k(s) := \sum_{r=k}^{n-1} \Biggl(\prod_{j=k}^{r} s_j\Biggr) 2^{n - r}.
$$
First, by the triangle inequality, for every $0 \le k \le n$:
$$
|W_k(s)| \le \sum_{r=k}^{n-1} 2^{n - r} = 2^{n + 1 - k} - 2.
$$
(For $k = n$, the empty sum is $0 = 2^1 - 2$.) Factoring out $s_k$ from every term of $W_k(s)$ yields, for $0 \le k \le n - 1$,
$$
W_k(s) = s_k \cdot \bigl(2^{n - k} + W_{k+1}(s)\bigr).
$$
Since $|W_{k+1}(s)| \le 2^{n - k} - 2$, we have
$$
2^{n - k} + W_{k+1}(s) \ge 2^{n - k} - (2^{n - k} - 2) = 2 > 0.
$$
Therefore, for every $0 \le k \le n - 1$:
- $s_k \cdot W_k(s) = 2^{n - k} + W_{k+1}(s) \ge 2$, so $|W_k(s)| = 2^{n - k} + W_{k+1}(s)$;
- for $0 \le k \le n - 2$, $|W_k(s)| - 2^{n - k} = W_{k+1}(s)$.

Now check the base $k = 0$: by definition of $t^*(s)$,
$$
w_0\bigl(t^*(s)\bigr) = 2t^*(s) - 2^{n+1} = 2 \sum_{r=0}^{n-1} \Biggl(\prod_{j=0}^{r} s_j\Biggr) 2^{n - 1 - r} = W_0(s).
$$
By forward induction on $k = 0, \dots, n - 1$, Lemma 1(1) gives $w_k(t^*(s)) = W_k(s)$ for all $k$, and hence $s_k \cdot w_k(t^*(s)) \ge 2$. Since $|W_0(s)| \le 2^{n+1} - 2$ and $t^*(s) = 2^n + \frac{1}{2} W_0(s)$, we have $1 \le t^*(s) \le 2^{n+1} - 1$; moreover, every term $r \le n - 2$ in $\sum_{r=0}^{n-1} (\prod_{j=0}^r s_j) 2^{n-1-r}$ is even while the $r = n - 1$ term is $\pm 1$, and $2^n$ is even (as $n \ge 1$), so $t^*(s)$ is an odd integer. Since distinct $s, s' \in \{-1, +1\}^n$ have different sign vectors $(\operatorname{sgn}(w_0(t^*)), \dots, \operatorname{sgn}(w_{n-1}(t^*)))$, the map $s \mapsto t^*(s)$ is injective between two sets of cardinality $2^n$, hence bijective.

Finally, by Lemma 1(3): if $s_k = +1$ then $w_k(t^*(s)) \ge 2$, so $\widehat{A}_k^*(t^*(s)) = 2t^*(s) + 2^{n+1} + \frac{1}{2} w_k(t^*(s)) \ge 2t^*(s) + 2^{n+1} + 1$; if $s_k = -1$ then $-w_k(t^*(s)) \ge 2$, so $\widehat{B}_k^*(t^*(s)) = 2t^*(s) + 2^{n+1} - \frac{1}{2} w_k(t^*(s)) \ge 2t^*(s) + 2^{n+1} + 1$. $\square$

---

## 5. Proof of Theorem 1 and Theorem 2(a): Literal Reduction from 3-SAT to $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$

We give a linear-size polynomial-time reduction from `3-SAT` to $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ — using **only** the closed atomic relations $\{1, -1, S_1, S_2, M_0\}$ (no strict $<$). Since $\Gamma_0^{\mathrm{cl}}$ is a reduct of $\Gamma_0$, this immediately proves $\mathbf{NP}$-hardness of both $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ and $\operatorname{CSP}(\Gamma_0)$.

Let $\varphi = C_1 \land \dots \land C_m$ be an instance of `3-SAT` over Boolean variables $X_0, \dots, X_{n-1}$ ($n \ge 1$, $m \ge 0$), where each clause $C_j = (\lambda_{j, 1} \lor \lambda_{j, 2} \lor \lambda_{j, 3})$ has three literals $\lambda_{j, r} \in \{X_k, \neg X_k : 0 \le k \le n - 1\}$ (repeated variables within a clause are permitted).

### Construction of the $\operatorname{CSP}(\Gamma_0^{\mathrm{cl}})$ Instance $\Phi^{\mathrm{cl}}(\varphi)$

**Variables ($7n + m + 8$ variables):**
- Positive power-of-two upper-bound chain: $p_0, p_1, \dots, p_{n+1}$ ($n + 2$ variables).
- Negative power-of-two upper-bound chain: $m_0, m_1, \dots, m_{n+1}$ ($n + 2$ variables).
- Coordinate and threshold variables: $t, t_2, Z, v_1, v_2$ ($5$ variables).
- Triangle-wave variables: $a_0, \dots, a_{n-1}$ ($n$), $b_0, \dots, b_{n-1}$ ($n$), and $y_0, \dots, y_{n-2}$ ($n - 1$).
- Shifted literal variables: $\hat a_0, \dots, \hat a_{n-1}$ ($n$) and $\hat b_0, \dots, \hat b_{n-1}$ ($n$).
- Clause-splitting variables: $q_1, \dots, q_m$ ($m$ variables).

For a literal $\lambda$, write $\ell(\lambda) := \hat a_k$ if $\lambda = X_k$, and $\ell(\lambda) := \hat b_k$ if $\lambda = \neg X_k$.

**Constraints ($8n + 2m + 6$ atomic constraints in $\{1, -1, S_1, S_2, M_0\}$):**
1. *Power-of-two chains ($2n + 4$ constraints):*
   - $1(p_0)$ (i.e. $p_0 = 1$), and $S_2(p_{i+1}, p_i, p_i)$ (i.e. $p_{i+1} \le p_i + p_i$) for $0 \le i \le n$.
   - $-1(m_0)$ (i.e. $m_0 = -1$), and $S_2(m_{i+1}, m_i, m_i)$ (i.e. $m_{i+1} \le m_i + m_i$) for $0 \le i \le n$.
2. *Base layer of triangle wave ($3$ constraints):*
   - $S_2(t_2, t, t)$ ($t_2 \le t + t$),
   - $S_2(a_0, t_2, t)$ ($a_0 \le t_2 + t$),
   - $S_2(b_0, t, p_{n+1})$ ($b_0 \le t + p_{n+1}$).
3. *Triangle-wave layers ($4n - 4$ constraints):* For each $k = 0, 1, \dots, n - 2$:
   - $M_0(a_{k+1}, a_k, b_k)$ ($a_{k+1} \le a_k \lor a_{k+1} \le b_k$),
   - $M_0(y_k, a_k, a_k)$ ($y_k \le a_k$),
   - $M_0(y_k, b_k, b_k)$ ($y_k \le b_k$),
   - $S_2(b_{k+1}, y_k, p_{n - k})$ ($b_{k+1} \le y_k + p_{n - k}$).
4. *Shifted literal variables ($2n$ constraints):* For each $k = 0, 1, \dots, n - 1$:
   - $S_2(\hat a_k, a_k, p_{n - k})$ ($\hat a_k \le a_k + p_{n - k}$),
   - $S_2(\hat b_k, b_k, p_{n - k})$ ($\hat b_k \le b_k + p_{n - k}$).
5. *Lower bound on threshold $Z$ ($3$ constraints):*
   - $S_2(v_1, Z, m_0)$ ($v_1 \le Z + m_0$),
   - $S_2(v_2, v_1, m_{n+1})$ ($v_2 \le v_1 + m_{n+1}$),
   - $S_1(t, v_2)$ ($2t \le v_2$).
6. *3-SAT clauses ($2m$ constraints):* For each $j = 1, \dots, m$:
   - $M_0\bigl(Z,\; \ell(\lambda_{j, 1}),\; q_j\bigr)$ ($Z \le \ell(\lambda_{j, 1}) \lor Z \le q_j$),
   - $M_0\bigl(q_j,\; \ell(\lambda_{j, 2}),\; \ell(\lambda_{j, 3})\bigr)$ ($q_j \le \ell(\lambda_{j, 2}) \lor q_j \le \ell(\lambda_{j, 3})$).

Clearly $\Phi^{\mathrm{cl}}(\varphi)$ has $7n + m + 8$ variables and $8n + 2m + 6$ atomic constraints and is computable in deterministic linear (in fact log-space) time from $\varphi$.

### Lemma 3 (Soundness of $\Phi^{\mathrm{cl}}(\varphi)$)
*If $\Phi^{\mathrm{cl}}(\varphi)$ has a satisfying assignment $\rho: V(\Phi^{\mathrm{cl}}(\varphi)) \to \mathbb{Q}$ (even under the weaker constraints $p_0 \le 1$ and $m_0 \le -1$), then $\varphi$ is satisfiable.*

*Proof.* Set $t := \rho(t) \in \mathbb{Q}$. We verify upper bounds on every variable inductively:
1. Since $\rho(p_0) \le 1 = 2^0$ and $\rho(p_{i+1}) \le 2\rho(p_i)$, induction on $i$ yields $\rho(p_i) \le 2^i$ for all $0 \le i \le n + 1$. Similarly $\rho(m_0) \le -1 = -2^0$ and $\rho(m_{i+1}) \le 2\rho(m_i)$ yield $\rho(m_i) \le -2^i$ for all $0 \le i \le n + 1$.
2. From group (2), $\rho(t_2) \le 2t$, hence $\rho(a_0) \le \rho(t_2) + t \le 3t = A_0^*(t)$, and $\rho(b_0) \le t + \rho(p_{n+1}) \le t + 2^{n+1} = B_0^*(t)$.
3. Inductively for $k = 0, \dots, n - 2$, assuming $\rho(a_k) \le A_k^*(t)$ and $\rho(b_k) \le B_k^*(t)$, group (3) gives:
   - $\rho(a_{k+1}) \le \max(\rho(a_k), \rho(b_k)) \le \max(A_k^*(t), B_k^*(t)) = A_{k+1}^*(t)$,
   - $\rho(y_k) \le \min(\rho(a_k), \rho(b_k)) \le \min(A_k^*(t), B_k^*(t))$,
   - $\rho(b_{k+1}) \le \rho(y_k) + \rho(p_{n-k}) \le \min(A_k^*(t), B_k^*(t)) + 2^{n-k} = B_{k+1}^*(t)$.
4. By group (4), for every $0 \le k \le n - 1$:
   $$
   \rho(\hat a_k) \le \rho(a_k) + \rho(p_{n-k}) \le A_k^*(t) + 2^{n-k} = \widehat{A}_k^*(t), \qquad
   \rho(\hat b_k) \le \rho(b_k) + \rho(p_{n-k}) \le B_k^*(t) + 2^{n-k} = \widehat{B}_k^*(t).
   $$
5. By group (5),
   $$
   2t \le \rho(v_2) \le \rho(v_1) + \rho(m_{n+1}) \le \rho(Z) + \rho(m_0) + \rho(m_{n+1}) \le \rho(Z) - 1 - 2^{n+1},
   $$
   and hence $\rho(Z) \ge 2t + 2^{n+1} + 1$.
6. Combining (4), Lemma 1(3), and (5) gives, for **every** $k \in \{0, \dots, n - 1\}$ (without any restriction on the sign or magnitude of $t \in \mathbb{Q}$!):
   $$
   \rho(\hat a_k) + \rho(\hat b_k) \le \widehat{A}_k^*(t) + \widehat{B}_k^*(t) = 2\bigl(2t + 2^{n+1}\bigr) \le 2\bigl(\rho(Z) - 1\bigr) = 2\rho(Z) - 2 < 2\rho(Z).
   $$
   Therefore, for each $k$, it is **impossible** for both $\rho(\hat a_k) \ge \rho(Z)$ and $\rho(\hat b_k) \ge \rho(Z)$ to hold simultaneously.
7. Define a Boolean assignment $\alpha: \{0, \dots, n-1\} \to \{\mathrm{False}, \mathrm{True}\}$ by $\alpha_k := \mathrm{True}$ if $\rho(\hat a_k) \ge \rho(Z)$, and $\alpha_k := \mathrm{False}$ otherwise. By (6), if $\rho(\hat b_k) \ge \rho(Z)$ then necessarily $\rho(\hat a_k) < \rho(Z)$ and thus $\alpha_k = \mathrm{False}$. Hence for every literal $\lambda$, the condition $\rho(\ell(\lambda)) \ge \rho(Z)$ implies that $\alpha$ satisfies $\lambda$.
8. Finally, for every clause $C_j$ ($1 \le j \le m$), group (6) implies either $\rho(Z) \le \rho(\ell(\lambda_{j, 1}))$, or $\rho(Z) \le \rho(q_j) \le \max(\rho(\ell(\lambda_{j, 2})), \rho(\ell(\lambda_{j, 3})))$. In either case $\rho(\ell(\lambda_{j, r})) \ge \rho(Z)$ for at least one $r \in \{1, 2, 3\}$, so $\alpha$ satisfies $C_j$. Thus $\alpha$ satisfies $\varphi$. $\square$

### Lemma 4 (Completeness of $\Phi^{\mathrm{cl}}(\varphi)$ — With Exact Integer Witness)
*If $\varphi$ is satisfiable, then $\Phi^{\mathrm{cl}}(\varphi)$ has a satisfying assignment $\rho: V(\Phi^{\mathrm{cl}}(\varphi)) \to \mathbb{Z} \subset \mathbb{Q}$.*

*Proof.* Let $\alpha \in \{\mathrm{False}, \mathrm{True}\}^n$ satisfy $\varphi$. Define $s \in \{-1, +1\}^n$ by $s_k := +1$ if $\alpha_k = \mathrm{True}$ and $s_k := -1$ if $\alpha_k = \mathrm{False}$, and let $t := t^*(s) \in \{1, 3, \dots, 2^{n+1} - 1\}$ be the odd integer from Lemma 2. Assign every variable of $\Phi^{\mathrm{cl}}(\varphi)$ an integer value as follows:
- $\rho(p_i) := 2^i$ and $\rho(m_i) := -2^i$ for $0 \le i \le n + 1$;
- $\rho(t) := t$, $\rho(t_2) := 2t$;
- $\rho(a_k) := A_k^*(t)$ and $\rho(b_k) := B_k^*(t)$ for $0 \le k \le n - 1$;
- $\rho(y_k) := \min(A_k^*(t), B_k^*(t))$ for $0 \le k \le n - 2$;
- $\rho(\hat a_k) := \widehat{A}_k^*(t)$ and $\rho(\hat b_k) := \widehat{B}_k^*(t)$ for $0 \le k \le n - 1$;
- $\rho(Z) := 2t + 2^{n+1} + 1$, $\rho(v_1) := 2t + 2^{n+1}$, $\rho(v_2) := 2t$;
- $\rho(q_j) := \max\bigl(\rho(\ell(\lambda_{j, 2})),\; \rho(\ell(\lambda_{j, 3}))\bigr)$ for $1 \le j \le m$.

Every value is clearly an integer (by induction from $t \in \mathbb{Z}$ and $2^i \in \mathbb{Z}$). Groups (1)–(4) hold with equality by definition of $A_k^*, B_k^*, \widehat{A}_k^*, \widehat{B}_k^*$. Group (5) holds with equality: $\rho(v_1) = \rho(Z) + (-1)$, $\rho(v_2) = \rho(v_1) + (-2^{n+1})$, and $2\rho(t) = \rho(v_2)$. For group (6), let $C_j = (\lambda_{j,1} \lor \lambda_{j,2} \lor \lambda_{j,3})$ be any clause. Since $\alpha$ satisfies $C_j$, some literal $\lambda_{j, r}$ ($r \in \{1, 2, 3\}$) is true under $\alpha$; by Lemma 2, $\rho(\ell(\lambda_{j, r})) \ge 2t + 2^{n+1} + 1 = \rho(Z)$.
- By definition of $\rho(q_j)$, $M_0(q_j, \ell(\lambda_{j, 2}), \ell(\lambda_{j, 3}))$ holds.
- If $r = 1$, then $\rho(Z) \le \rho(\ell(\lambda_{j, 1}))$; if $r \in \{2, 3\}$, then $\rho(Z) \le \rho(\ell(\lambda_{j, r})) \le \rho(q_j)$. Hence $M_0(Z, \ell(\lambda_{j, 1}), q_j)$ holds.

Thus $\rho$ satisfies every constraint of $\Phi^{\mathrm{cl}}(\varphi)$. $\square$

*Proof of Theorem 1 and Theorem 2(a).* Combine Proposition 1 with Lemmas 3 and 4. Since $\operatorname{CSP}(\Gamma_0)$ is $\mathbf{NP}$-complete, membership in $\mathbf{coNP}$ holds if and only if $\mathbf{NP} \subseteq \mathbf{coNP}$, which is equivalent to $\mathbf{NP} = \mathbf{coNP}$. $\square$

---

## 6. Proof of Theorem 2(b) (Purely Open Fragment $\Gamma_0^{\mathrm{open}}$) and Theorem 2(c) (`Max-2VPI`)

### 6.1 Purely Open Fragment $\Gamma_0^{\mathrm{open}}$ (No $\le$, No $=$)

Given a 3-CNF formula $\varphi = C_1 \land \dots \land C_m$ on $n \ge 1$ variables, construct $\Phi^{\mathrm{open}}(\varphi)$ over the strictly open template $\Gamma_0^{\mathrm{open}} = (\mathbb{Q}; U_1^{<}, U_{-1}^{<}, S_1^{<}, S_2^{<}, M_0^{<})$ (using the same variables except omitting $v_1$, total $7n + m + 7$ variables and $8n + 2m + 5$ strict constraints):
1. $p_0 < 1$, $p_{i+1} < p_i + p_i$ ($0 \le i \le n$); $m_0 < -1$, $m_{i+1} < m_i + m_i$ ($0 \le i \le n$).
2. $t_2 < t + t$, $a_0 < t_2 + t$, $b_0 < t + p_{n+1}$.
3. For $0 \le k \le n - 2$: $M_0^{<}(a_{k+1}, a_k, b_k)$, $M_0^{<}(y_k, a_k, a_k)$ (i.e. $y_k < a_k$), $M_0^{<}(y_k, b_k, b_k)$ (i.e. $y_k < b_k$), and $b_{k+1} < y_k + p_{n - k}$.
4. For $0 \le k \le n - 1$: $\hat a_k < a_k + p_{n - k}$, $\hat b_k < b_k + p_{n - k}$.
5. $v_2 < Z + m_{n+1}$ and $2t < v_2$.
6. For $1 \le j \le m$: $M_0^{<}(Z, \ell(\lambda_{j, 1}), q_j)$ and $M_0^{<}(q_j, \ell(\lambda_{j, 2}), \ell(\lambda_{j, 3}))$.

**Soundness:** By identical induction to Lemma 3 with every $\le$ replaced by $<$, any solution $\rho$ with $t := \rho(t)$ satisfies $\rho(p_i) < 2^i$, $\rho(m_i) < -2^i$, $\rho(\hat a_k) < \widehat{A}_k^*(t)$, $\rho(\hat b_k) < \widehat{B}_k^*(t)$, and $2t < \rho(v_2) < \rho(Z) + \rho(m_{n+1}) < \rho(Z) - 2^{n+1}$, hence $\rho(Z) > 2t + 2^{n+1}$. By Lemma 1(3),
$$
\rho(\hat a_k) + \rho(\hat b_k) < \widehat{A}_k^*(t) + \widehat{B}_k^*(t) = 2(2t + 2^{n+1}) < 2\rho(Z),
$$
so at most one of $\rho(\hat a_k) > \rho(Z)$ and $\rho(\hat b_k) > \rho(Z)$ holds. Setting $\alpha_k := \mathrm{True} \iff \rho(\hat a_k) > \rho(Z)$ satisfies every clause $C_j$ by group (6).

**Completeness:** Given a satisfying assignment $\alpha$ with sign vector $s \in \{-1, +1\}^n$ and $t := t^*(s)$, set the explicit dyadic step sizes
$$
\delta := 2^{-(2n + 6)}, \qquad \eta := 2^{n+2}\delta = 2^{-(n+4)}, \qquad d_k := (3k + 1)\eta \quad (0 \le k \le n - 1).
$$
Define the rational assignment $\rho$:
- $\rho(p_i) := 2^i - (2^{i+1} - 1)\delta$ and $\rho(m_i) := -2^i - (2^{i+1} - 1)\delta$ for $0 \le i \le n + 1$;
- $\rho(t) := t$, $\rho(t_2) := 2t - \delta$;
- $\rho(a_k) := A_k^*(t) - d_k$ and $\rho(b_k) := B_k^*(t) - d_k$ for $0 \le k \le n - 1$;
- $\rho(y_k) := \min(A_k^*(t), B_k^*(t)) - (d_k + \eta)$ for $0 \le k \le n - 2$;
- $\rho(\hat a_k) := \widehat{A}_k^*(t) - (d_k + 2\eta)$ and $\rho(\hat b_k) := \widehat{B}_k^*(t) - (d_k + 2\eta)$ for $0 \le k \le n - 1$;
- $\rho(Z) := 2t + 2^{n+1} + \frac{1}{2}$, $\rho(v_2) := 2t + \frac{1}{4}$;
- $\rho(q_j) := \max\bigl(\rho(\ell(\lambda_{j, 2})),\; \rho(\ell(\lambda_{j, 3}))\bigr) - \frac{1}{8}$ for $1 \le j \le m$.

We verify every single strict inequality:
- For (1): $\rho(p_0) = 1 - \delta < 1$, $2\rho(p_i) - \rho(p_{i+1}) = \delta > 0$, $\rho(m_0) = -1 - \delta < -1$, $2\rho(m_i) - \rho(m_{i+1}) = \delta > 0$. Note also $0 < 2^i - \rho(p_i) = (2^{i+1}-1)\delta < 2^{n+2}\delta = \eta$ for all $0 \le i \le n + 1$, and $-2^{n+1} - \rho(m_{n+1}) = (2^{n+2}-1)\delta < \eta$.
- For (2): $\rho(t_2) = 2t - \delta < 2t$; $\rho(t_2) + t - \rho(a_0) = \eta - \delta = (2^{n+2} - 1)\delta > 0$; $t + \rho(p_{n+1}) - \rho(b_0) = \eta - (2^{n+2} - 1)\delta = \delta > 0$.
- For (3) ($0 \le k \le n - 2$): $\max(\rho(a_k), \rho(b_k)) - \rho(a_{k+1}) = d_{k+1} - d_k = 3\eta > 0$; $\min(\rho(a_k), \rho(b_k)) - \rho(y_k) = \eta > 0$; and $\rho(y_k) + \rho(p_{n-k}) - \rho(b_{k+1}) = d_{k+1} - (d_k + \eta) - (2^{n-k+1} - 1)\delta > 2\eta - \eta = \eta > 0$.
- For (4) ($0 \le k \le n - 1$): $\rho(a_k) + \rho(p_{n-k}) - \rho(\hat a_k) = 2\eta - (2^{n-k+1} - 1)\delta > \eta > 0$, and identically for $\hat b_k$.
- For (5): $2\rho(t) = 2t < 2t + \frac{1}{4} = \rho(v_2)$; and since $\eta = 2^{-(n+4)} \le \frac{1}{32} < \frac{1}{4}$,
  $$
  \rho(Z) + \rho(m_{n+1}) - \rho(v_2) = \frac{1}{4} - (2^{n+2} - 1)\delta > \frac{1}{4} - \eta > 0.
  $$
- For (6): First observe that for all $n \ge 1$, $3n < 2^{n+2}$ (easily checked: $3 < 8$ for $n = 1$, and $3(n+1) \le 6n < 2^{n+3}$ inductively), whence
  $$
  d_{n-1} + 2\eta = 3n\eta = 3n \cdot 2^{-(n+4)} < \frac{1}{4}.
  $$
  For any clause $C_j$, let $\lambda_{j, r}$ be a literal satisfied by $\alpha$. By Lemma 2, if $\lambda_{j, r} = X_k$ then $\widehat{A}_k^*(t) \ge 2t + 2^{n+1} + 1$, and if $\lambda_{j, r} = \neg X_k$ then $\widehat{B}_k^*(t) \ge 2t + 2^{n+1} + 1$; in either case,
  $$
  \rho(\ell(\lambda_{j, r})) \ge 2t + 2^{n+1} + 1 - (d_{n-1} + 2\eta) > 2t + 2^{n+1} + \frac{3}{4} = \rho(Z) + \frac{1}{4}.
  $$
  By definition $\rho(q_j) < \max(\rho(\ell(\lambda_{j,2})), \rho(\ell(\lambda_{j,3})))$. If $r = 1$, then $\rho(Z) < \rho(\ell(\lambda_{j, 1}))$; if $r \in \{2, 3\}$, then $\rho(q_j) \ge \rho(\ell(\lambda_{j, r})) - \frac{1}{8} > \rho(Z) + \frac{1}{4} - \frac{1}{8} = \rho(Z) + \frac{1}{8} > \rho(Z)$. Thus both $M_0^{<}$ constraints of $C_j$ hold. $\square$

### 6.2 Two-Variable Fragment (`Max-2VPI`)

Eliminating the power-of-two chains and auxiliary variables by writing binary-encoded rational constants directly, $\Phi^{\mathrm{2vpi}}(\varphi)$ uses just **$2n + 2$ variables** $t, Z, a_0, \dots, a_{n-1}, b_0, \dots, b_{n-1}$ and $3n + m$ max-closed 2-variable constraints:
1. *(Two non-translation-invariant 2-variable inequalities):* $a_0 \le 3t$ and $t \le \frac{1}{2} Z - 2^n - \frac{1}{2}$.
2. *(Pure max-atoms / difference constraints):*
   - $b_0 \le t + 2^{n+1}$,
   - for $0 \le k \le n - 2$: $a_{k+1} \le \max(a_k, b_k)$, $b_{k+1} \le a_k + 2^{n-k}$, and $b_{k+1} \le b_k + 2^{n-k}$,
   - for $1 \le j \le m$: $Z \le \max\bigl(\tilde\ell(\lambda_{j,1}),\; \tilde\ell(\lambda_{j,2}),\; \tilde\ell(\lambda_{j,3})\bigr)$, where $\tilde\ell(X_k) := a_k + 2^{n-k}$ and $\tilde\ell(\neg X_k) := b_k + 2^{n-k}$.

Every atomic inequality contains at most two variables with nonnegative multipliers $\gamma \in \{\frac{1}{2}, 1, 3\}$, and only the two inequalities in (1) have slope $\gamma \neq 1$. Soundness and completeness are identical to Lemmas 3 and 4 (with $\tilde\ell(X_k) \le \widehat{A}_k^*(t)$, $\tilde\ell(\neg X_k) \le \widehat{B}_k^*(t)$, and $Z \ge 2t + 2^{n+1} + 1$). $\square$

---

## 7. Universal-Algebraic and Geometric Remarks

1. **Why the cyclic polymorphism $\max$ does not prevent $\mathbf{NP}$-completeness over $\mathbb{Q}$.** Bodirsky and Mamino remarked (`intro.tex`, L139–147) that because $\Gamma_0$ admits the cyclic polymorphism $\max(x, y)$, $\Gamma_0$ cannot primitively positively interpret any $\mathbf{NP}$-hard finite-domain CSP (by the finite-domain tractability theorem of Bulatov and Zhuk). Our reduction does not construct a finite-domain pp-interpretation; instead, it exploits the fact that over an *infinite* ordered domain $\mathbb{Q}$, **every** subset $S \subseteq \mathbb{Q}^1$ is trivially max-closed, and if $f: \mathbb{Q} \to \mathbb{Q}^N$ is componentwise nondecreasing, then the graph $\{(t, f(t)) : t \in S\} \subseteq \mathbb{Q}^{N+1}$ is also max-closed. The triangle-wave gadget constructs a linear-size monotone piecewise-linear envelope $f(t)$ whose shifted outputs decode all $n$ Gray-code bits of $t$, allowing the projection of the feasible set onto $t$ to have up to $2^n$ disconnected components corresponding exactly to the satisfying assignments of $\varphi$.
2. **Exact complexity boundary relative to tropical convexity.** Bodirsky and Mamino proved that the translation-invariant (*tropically convex*) fragment ($\sum_j a_{i,j} = 1$ in normal form $x_i \le \max_\ell (a_{i,\ell}^\top x + c_{i,\ell})$) lies in $\mathbf{NP} \cap \mathbf{coNP}$. The same holds for the sub-stochastic fragment ($\sum_j a_{i,j} \le 1$, by introducing a constant variable $x_0 = 0$ with weight $1 - \sum_j a_{i,j} \ge 0$). Theorem 2(c) shows that breaking translation invariance by **just two** 2-variable linear inequalities — one amplifying ($a_0 \le 3t$, multiplier $> 1$) and one contracting ($t \le \frac{1}{2} Z - 2^n - \frac{1}{2}$, multiplier $< 1$) — is already sufficient to jump from $\mathbf{NP} \cap \mathbf{coNP}$ to $\mathbf{NP}$-completeness.
