# Proof: `stochastic-blind-policy` Is `∃R`-Complete

## Theorem

**Theorem 1.** The `stochastic-blind-policy` decision problem (`arXiv:1107.3090v2`, Section 3; *ACM TOCT* **4**(4):1–8, Nov 2012, `doi:10.1145/2382559.2382563`) — given a discounted MDP $(n, k, \gamma, \boldsymbol{\mu}, p, \mathbf{C})$ with rational parameters ($\gamma \in (0, 1)$, $\boldsymbol{\mu} \in \Delta_n$, transition probabilities $p(\bar s | s, a)$, costs $c_{sa}$) and a rational target cost $r$, decide whether there exists a stationary stochastic blind policy $\boldsymbol{\pi} \in \Delta_k$ with $J(\boldsymbol{\pi}) \le r$ — is **$\exists\mathbb{R}$-complete**.

Moreover, $\exists\mathbb{R}$-hardness already holds when:
- all transitions are **deterministic** ($p(\bar s | s, a) \in \{0, 1\}$),
- the discount factor is fixed to $\gamma = \tfrac{1}{2}$,
- the costs are **state-only and non-negative** integers ($c_{sa} = c_s \in \mathbb{Z}_{\ge 0}$),
- the target cost $r \in \mathbb{Z}_{\ge 0}$ is non-negative, and
- the starting distribution $\boldsymbol{\mu}$ is uniform over the gadget entry states.

*(This closes the prior `NP`-hard & `SQRT-SUM`-hard vs `PSPACE` gap for the exact discounted-cost `stochastic-blind-policy` problem, and simultaneously removes the action-dependent cost assumption noted in Section 5, L373–375, of `arXiv:1107.3090v2`. **Relation to prior work:** Combining Junges et al. [3, *UAI 2018*], Junges–Katoen–Pérez–Winkler [4, *JCSS* 2021], and Asadi–Chatterjee–Saona–Shafiee [6, *UAI 2025*, Lemma 1] already implies $\exists\mathbb{R}$-completeness for **undiscounted reachability** in blind MDPs under memoryless randomized policies — see also Jansen–Junges–Katoen [5, *Principles of Systems Design* 2022], which notes that POMDP reachability improves [1]. However, [6, Lemma 1]'s self-loops on mismatched observations $o(s) \neq z$ do not preserve **discounted** cost $\gamma \in (0,1)$, and none of [3–6] establishes $\exists\mathbb{R}$-completeness for discounted-cost blind MDPs, nor for deterministic transitions, fixed $\gamma = 1/2$, and non-negative state-only integer costs.)*

---

## Membership in $\exists\mathbb{R}$

Given an instance $(n, k, \gamma, \boldsymbol{\mu}, p, \mathbf{C}, r)$ with rational parameters encoded in binary, consider the existential real formula $\Phi_{\mathrm{MDP}}$ over $n + k$ real variables $\mathbf{x} = (x_1, \dots, x_n)$ and $\boldsymbol{\pi} = (\pi_1, \dots, \pi_k)$:
1. $x_s \ge 0$ for all $s \in \{1, \dots, n\}$;
2. $\pi_a \ge 0$ for all $a \in \{1, \dots, k\}$, and $\sum_{a=1}^k \pi_a = 1$;
3. $x_{\bar s} = (1 - \gamma)\mu_{\bar s} + \gamma \sum_{a=1}^k \pi_a \sum_{s=1}^n p(\bar s | s, a) x_s$ for all $\bar s \in \{1, \dots, n\}$;
4. $\sum_{s=1}^n \sum_{a=1}^k c_{sa} x_s \pi_a \le r$.

Clearing denominators in each constraint by multiplying by the positive integer product (or LCM) of its rational denominators yields a conjunction of polynomial equalities and non-strict inequalities of degree at most $2$ with integer coefficients of polynomial bit-length (recall that `ETR` with $=, \le, <$ is equivalent to `ETR` with $=$, e.g., introducing slack variables $u^2$).

**Exactness:** For any $\boldsymbol{\pi} \in \Delta_k$, let $\mathbf{M}_{\boldsymbol{\pi}} \in \mathbb{R}^{n \times n}$ be the matrix with entries $(\mathbf{M}_{\boldsymbol{\pi}})_{\bar s, s} = \sum_{a=1}^k \pi_a p(\bar s | s, a)$. Since $p(\cdot | s, a)$ is a probability distribution and $\boldsymbol{\pi} \in \Delta_k$, $\mathbf{M}_{\boldsymbol{\pi}}$ is entrywise non-negative and column-stochastic ($\sum_{\bar s} (\mathbf{M}_{\boldsymbol{\pi}})_{\bar s, s} = 1$). Because $0 < \gamma < 1$, the induced $\ell_1$ operator norm satisfies $\|\gamma \mathbf{M}_{\boldsymbol{\pi}}\|_1 = \gamma < 1$. Therefore:
- $\mathbf{I} - \gamma \mathbf{M}_{\boldsymbol{\pi}}$ is invertible;
- the Neumann series $(\mathbf{I} - \gamma \mathbf{M}_{\boldsymbol{\pi}})^{-1} = \sum_{t=0}^\infty \gamma^t \mathbf{M}_{\boldsymbol{\pi}}^t$ converges absolutely and is entrywise non-negative;
- constraint (3) has the **unique** real solution $\mathbf{x} = (1 - \gamma)(\mathbf{I} - \gamma \mathbf{M}_{\boldsymbol{\pi}})^{-1} \boldsymbol{\mu}$, which automatically satisfies $\mathbf{x} \ge 0$ (as $\boldsymbol{\mu} \ge 0$) and $\sum_s x_s = 1$ (since summing (3) over $\bar s$ gives $\sum_{\bar s} x_{\bar s} = (1 - \gamma) + \gamma \sum_s x_s$).

Hence $\Phi_{\mathrm{MDP}}$ is satisfiable over $\mathbb{R}^{n+k}$ if and only if there exists $\boldsymbol{\pi} \in \Delta_k$ with $J(\boldsymbol{\pi}) = \mathbf{x}^\top \mathbf{C} \boldsymbol{\pi} \le r$. Thus `stochastic-blind-policy` $\in \exists\mathbb{R}$.

---

## $\exists\mathbb{R}$-Hardness (Reduction from `ETR-INV`)

We reduce in polynomial time from **`ETR-INV`** (Abrahamsen–Adamaszek–Miltzow, *JACM* **69**(1), Article 4, 2022, `doi:10.1145/3486220`, `arXiv:1704.06969v4`, `def:etrinv`), which is $\exists\mathbb{R}$-complete. An `ETR-INV` instance $\Phi$ asks whether there exist real variables $v_1, \dots, v_N \in [\tfrac{1}{2}, 2]$ satisfying a given finite list of $m$ constraints, each of one of the three forms:
$$v_i = 1, \qquad v_i + v_j = v_k, \qquad v_i \cdot v_j = 1 \qquad (i, j, k \in \{1, \dots, N\}).$$

*(If $N = 0$, return a fixed trivial YES-instance with $1$ state, $1$ action, $c = 0$, $r = 0$. Assume $N \ge 1$ henceforth.)*

### Step 1: Simplex Encoding and Sum-of-Squares Polynomial $P(\boldsymbol{\pi})$

Introduce $k := 3N + 1$ actions, indexed by variables:
$$\boldsymbol{\pi} = \bigl(\pi_1, \dots, \pi_N,\; \pi_1^{\mathrm{lo}}, \dots, \pi_N^{\mathrm{lo}},\; \pi_1^{\mathrm{hi}}, \dots, \pi_N^{\mathrm{hi}},\; \pi_0\bigr) \in \Delta_{3N+1}.$$
Under the linear identification $v_i = 8N \pi_i$, the box constraint $v_i \in [\tfrac{1}{2}, 2]$ reads $\pi_i \in [\tfrac{1}{16N}, \tfrac{1}{4N}]$, which is enforced via the non-negative slack actions $\pi_i^{\mathrm{lo}} = \pi_i - \tfrac{1}{16N}$ and $\pi_i^{\mathrm{hi}} = \tfrac{1}{4N} - \pi_i$.

Define the degree-$\le 4$ polynomial $P(\boldsymbol{\pi})$ with integer coefficients as the sum of squares:
$$\begin{aligned}
P(\boldsymbol{\pi}) := &\sum_{(v_i = 1) \in \Phi} (8N \pi_i - 1)^2
\;+\; \sum_{(v_i + v_j = v_k) \in \Phi} (\pi_i + \pi_j - \pi_k)^2 \\
&+\; \sum_{(v_i \cdot v_j = 1) \in \Phi} (64N^2 \pi_i \pi_j - 1)^2 \\
&+\; \sum_{i=1}^N \bigl(16N \pi_i - 16N \pi_i^{\mathrm{lo}} - 1\bigr)^2
\;+\; \sum_{i=1}^N \bigl(4N \pi_i + 4N \pi_i^{\mathrm{hi}} - 1\bigr)^2.
\end{aligned}$$

*(Note: repeated indices such as $i = j$ or $i = k$ are allowed and expanded algebraically as written.)*

Expand every squared term into monomials with non-zero integer coefficients and separate the constant term $C_0 \in \mathbb{Z}_{\ge 0}$ from the non-constant monomials:
$$P(\boldsymbol{\pi}) = C_0 + \sum_{g=1}^G c_g \prod_{l=1}^{d_g} \pi_{t_{g,l}},$$
where (leaving monomials unmerged across distinct squared terms; equivalently, merging like monomials as in `verify.py` only reduces $G$ while keeping $1 \le G \le 6m + 10N$ and $|c_g| \le 4096 (m + 2N) N^4$ — still $O(\log(m + N))$ bits!):
- each unmerged $c_g \in \mathbb{Z} \setminus \{0\}$ satisfies $|c_g| \le 4096 N^4$ (since $(64N^2)^2 = 4096N^4$ dominates all other coefficients; when merging like monomials across distinct squared terms, $|c_g| \le 4096(m + 2N)N^4$);
- each $d_g \in \{1, 2, 3, 4\}$ (in fact $d_g \in \{1, 2, 4\}$), and $t_{g,1}, \dots, t_{g,d_g}$ are action indices (allowing repeats, e.g., $\pi_i^2 \pi_j^2$ has $(t_{g,1}, t_{g,2}, t_{g,3}, t_{g,4}) = (a_i, a_i, a_j, a_j)$);
- the number of non-constant monomials satisfies $10N \le G \le 6m + 10N$ unmerged (or $1 \le G \le 6m + 10N$ after merging like terms; note $G \ge 1$ whenever $N \ge 1$ since the $(\pi_i^{\mathrm{lo}})^2$ terms never cancel!), and $C_0 = m_{=1} + m_{\mathrm{inv}} + 2N \ge 2N$.

*(Explicit expansion of each type for clarity:*
- $(8N\pi_i - 1)^2 = 64N^2 \pi_i^2 - 16N \pi_i + 1$;
- $(\pi_i + \pi_j - \pi_k)^2 = \pi_i^2 + \pi_j^2 + \pi_k^2 + 2\pi_i\pi_j - 2\pi_i\pi_k - 2\pi_j\pi_k$;
- $(64N^2 \pi_i \pi_j - 1)^2 = 4096N^4 \pi_i^2 \pi_j^2 - 128N^2 \pi_i \pi_j + 1$;
- $(16N\pi_i - 16N\pi_i^{\mathrm{lo}} - 1)^2 = 256N^2 \pi_i^2 + 256N^2 (\pi_i^{\mathrm{lo}})^2 - 512N^2 \pi_i \pi_i^{\mathrm{lo}} - 32N \pi_i + 32N \pi_i^{\mathrm{lo}} + 1$;
- $(4N\pi_i + 4N\pi_i^{\mathrm{hi}} - 1)^2 = 16N^2 \pi_i^2 + 16N^2 (\pi_i^{\mathrm{hi}})^2 + 32N^2 \pi_i \pi_i^{\mathrm{hi}} - 8N \pi_i - 8N \pi_i^{\mathrm{hi}} + 1$.)

### Step 2: Deterministic-Transition MDP Encoding $P(\boldsymbol{\pi})$

Construct the discounted MDP as follows:
- **Actions:** $k = 3N + 1$ actions as above.
- **Discount factor:** $\gamma := \tfrac{1}{2}$.
- **States:** one global absorbing state $\mathsf{sink}$, plus for each monomial gadget $g \in \{1, \dots, G\}$ a chain of $d_g + 1$ fresh states $s_{g,0}, s_{g,1}, \dots, s_{g,d_g}$. Total states: $n = 1 + \sum_{g=1}^G (d_g + 1) \le 1 + 5G = O(m + N)$.
- **Starting distribution $\boldsymbol{\mu}$:** $\mu(s_{g,0}) := \tfrac{1}{G}$ for each $g \in \{1, \dots, G\}$, and $\mu(s) := 0$ for all other states. (Clearly $\mu \ge 0$ and $\sum_s \mu(s) = 1$.)
- **Deterministic transitions ($p(\bar s | s, a) \in \{0, 1\}$):**
  - From $\mathsf{sink}$: every action $a$ transitions to $\mathsf{sink}$.
  - For each $g \in \{1, \dots, G\}$ and each $l \in \{0, \dots, d_g - 1\}$: from $s_{g,l}$, action $t_{g, l+1}$ transitions to $s_{g, l+1}$; every other action transitions to $\mathsf{sink}$.
  - From $s_{g, d_g}$: every action $a$ transitions to $\mathsf{sink}$.
- **State-only non-negative integer costs:** Define the raw state costs $\tilde{c}(s_{g, d_g}) := 2^{d_g + 1} G c_g \in \mathbb{Z}$ for each $g \in \{1, \dots, G\}$, and $\tilde{c}(s) := 0$ for all other states (including $\mathsf{sink}$). Set the non-negative shift
  $$M := C_0 + \max\bigl(\{0\} \cup \{-\tilde{c}(s_{g, d_g}) : g \in \{1, \dots, G\}\}\bigr) \in \mathbb{Z}_{\ge 0}.$$
  Assign $c_{sa} := \tilde{c}(s) + M \in \mathbb{Z}_{\ge 0}$ for every state $s$ and action $a$, and set the target threshold $r := M - C_0 \in \mathbb{Z}_{\ge 0}$.

*(Polynomial size: $k = 3N + 1$, $n \le 1 + 5(6m + 10N) = O(m + N)$, transition probabilities in $\{0, 1\}$, $\gamma = 1/2$, $\mu(s_{g,0}) = 1/G$ of $O(\log(m+N))$ bits, and every cost satisfies $0 \le c_{sa} \le C_0 + 2 \cdot 2^5 G \cdot 4096 N^4 = O((m+N)N^4)$ of $O(\log(m+N))$ bits!)*

### Step 3: Exactness Proof

Fix any blind controller $\boldsymbol{\pi} \in \Delta_{3N+1}$. Consider the unique occupancy vector $\mathbf{x}$ solving the Bellman equations $x_{\bar s} = (1 - \gamma)\mu_{\bar s} + \gamma \sum_a \pi_a \sum_s p(\bar s | s, a) x_s$ with $\gamma = \tfrac{1}{2}$.

For each gadget $g \in \{1, \dots, G\}$:
- State $s_{g,0}$ has zero incoming transitions, so $x_{s_{g,0}} = (1 - \tfrac{1}{2})\mu(s_{g,0}) = \tfrac{1}{2G}$.
- For each $l \in \{1, \dots, d_g\}$, state $s_{g,l}$ has only the single incoming transition $(s_{g,l-1}, t_{g,l}, s_{g,l})$ and $\mu(s_{g,l}) = 0$, so
  $$x_{s_{g,l}} = \tfrac{1}{2} \pi_{t_{g,l}} x_{s_{g,l-1}}.$$
By induction on $l$,
$$x_{s_{g,d_g}} = \frac{1}{2^{d_g + 1} G} \prod_{l=1}^{d_g} \pi_{t_{g,l}}.$$
Moreover, since every transition distribution sums to $1$, summing the Bellman equations over all states gives $\sum_s x_s = 1$. Therefore the cost of $\boldsymbol{\pi}$ is identically
$$\begin{aligned}
J(\boldsymbol{\pi}) &= \sum_{s,a} x_s \pi_a (\tilde{c}(s) + M)
= M \sum_s x_s \Bigl(\sum_a \pi_a\Bigr) + \sum_{g=1}^G x_{s_{g,d_g}} \cdot \tilde{c}(s_{g,d_g}) \\
&= M + \sum_{g=1}^G \frac{1}{2^{d_g + 1} G} \Bigl(\prod_{l=1}^{d_g} \pi_{t_{g,l}}\Bigr) \cdot 2^{d_g + 1} G c_g \\
&= M + \sum_{g=1}^G c_g \prod_{l=1}^{d_g} \pi_{t_{g,l}}
= M + P(\boldsymbol{\pi}) - C_0.
\end{aligned}$$
Since $r = M - C_0$, we obtain the exact identity
$$J(\boldsymbol{\pi}) - r = P(\boldsymbol{\pi}) \qquad \text{for every } \boldsymbol{\pi} \in \Delta_{3N+1}.$$

Now verify both directions:
- **($\Rightarrow$)** Suppose $\Phi$ is a YES-instance, witnessed by $\mathbf{v} = (v_1, \dots, v_N) \in [\tfrac{1}{2}, 2]^N$. Set
  $$\pi_i := \frac{v_i}{8N}, \qquad \pi_i^{\mathrm{lo}} := \pi_i - \frac{1}{16N}, \qquad \pi_i^{\mathrm{hi}} := \frac{1}{4N} - \pi_i \qquad (1 \le i \le N),$$
  and $\pi_0 := 1 - \sum_{i=1}^N (\pi_i + \pi_i^{\mathrm{lo}} + \pi_i^{\mathrm{hi}})$. Since $\tfrac{1}{2} \le v_i \le 2$, we have $\tfrac{1}{16N} \le \pi_i \le \tfrac{1}{4N}$, so $\pi_i \ge 0$, $\pi_i^{\mathrm{lo}} \ge 0$, $\pi_i^{\mathrm{hi}} \ge 0$, and $\pi_i^{\mathrm{lo}} + \pi_i^{\mathrm{hi}} = \tfrac{3}{16N}$. Hence
  $$\sum_{i=1}^N (\pi_i + \pi_i^{\mathrm{lo}} + \pi_i^{\mathrm{hi}}) \le N \cdot \Bigl(\frac{1}{4N} + \frac{3}{16N}\Bigr) = \frac{7}{16} < 1,$$
  so $\pi_0 \ge \tfrac{9}{16} > 0$, and thus $\boldsymbol{\pi} \in \Delta_{3N+1}$. Every squared term in $P(\boldsymbol{\pi})$ evaluates to $0$:
  - $8N\pi_i - 1 = v_i - 1 = 0$ for $(v_i = 1) \in \Phi$;
  - $\pi_i + \pi_j - \pi_k = \tfrac{1}{8N}(v_i + v_j - v_k) = 0$ for $(v_i + v_j = v_k) \in \Phi$;
  - $64N^2 \pi_i \pi_j - 1 = v_i v_j - 1 = 0$ for $(v_i \cdot v_j = 1) \in \Phi$;
  - $16N\pi_i - 16N\pi_i^{\mathrm{lo}} - 1 = 16N(\tfrac{1}{16N}) - 1 = 0$;
  - $4N\pi_i + 4N\pi_i^{\mathrm{hi}} - 1 = 4N(\tfrac{1}{4N}) - 1 = 0$.
  Hence $P(\boldsymbol{\pi}) = 0$, so $J(\boldsymbol{\pi}) = r \le r$.

- **($\Leftarrow$)** Suppose there exists $\boldsymbol{\pi} \in \Delta_{3N+1}$ with $J(\boldsymbol{\pi}) \le r$. Then $P(\boldsymbol{\pi}) = J(\boldsymbol{\pi}) - r \le 0$. Because $P(\boldsymbol{\pi})$ is a sum of squares of real numbers, $P(\boldsymbol{\pi}) \ge 0$, so $P(\boldsymbol{\pi}) = 0$, and **every** squared term in $P(\boldsymbol{\pi})$ must vanish. Set $v_i := 8N\pi_i \in \mathbb{R}$ for $i = 1, \dots, N$:
  - $16N\pi_i - 16N\pi_i^{\mathrm{lo}} - 1 = 0 \implies v_i = 8N\pi_i = \tfrac{1}{2} + 8N\pi_i^{\mathrm{lo}} \ge \tfrac{1}{2}$ (since $\pi_i^{\mathrm{lo}} \ge 0$);
  - $4N\pi_i + 4N\pi_i^{\mathrm{hi}} - 1 = 0 \implies v_i = 8N\pi_i = 2 - 8N\pi_i^{\mathrm{hi}} \le 2$ (since $\pi_i^{\mathrm{hi}} \ge 0$);
  - $(8N\pi_i - 1)^2 = 0 \implies v_i = 1$ for every $(v_i = 1) \in \Phi$;
  - $(\pi_i + \pi_j - \pi_k)^2 = 0 \implies v_i + v_j = 8N(\pi_i + \pi_j) = 8N\pi_k = v_k$ for every $(v_i + v_j = v_k) \in \Phi$;
  - $(64N^2\pi_i\pi_j - 1)^2 = 0 \implies v_i v_j = 64N^2\pi_i\pi_j = 1$ for every $(v_i \cdot v_j = 1) \in \Phi$.
  Therefore $\mathbf{v} \in [\tfrac{1}{2}, 2]^N$ satisfies $\Phi$, so $\Phi$ is a YES-instance.

Combining $\exists\mathbb{R}$ membership and $\exists\mathbb{R}$-hardness, `stochastic-blind-policy` is **$\exists\mathbb{R}$-complete**. $\square$

---

## Verification

See [verify.py](verify.py) (zero-float exact stdlib verification over `fractions.Fraction` and exact $\mathbb{Q}(\sqrt{2})$, AST-audited with `AST_BAD: []`):
- **Suite 1 (Rational YES-instance, boundary values):** `v_1 = 1, v_1 + v_1 = v_3, v_2 * v_3 = 1` ($v_1 = 1, v_2 = 1/2, v_3 = 2$ — hits both box endpoints!). Builds the full MDP explicitly, verifies stochasticity, determinism, $c_{sa} \ge 0$, $r \ge 0$, solves $(\mathbf{I} - \tfrac{1}{2}\mathbf{M}_{\boldsymbol{\pi}})\mathbf{x} = \tfrac{1}{2}\boldsymbol{\mu}$ directly via exact Gaussian elimination over `Fraction`, and verifies $J(\boldsymbol{\pi}) = r$ exactly and $J(\boldsymbol{\pi}') > r$ on perturbations!
- **Suite 2 (Irrational $\mathbb{Q}(\sqrt{2})$ YES-instance):** `v_1 = v_2 + v_2, v_1 * v_2 = 1` ($v_1 = \sqrt{2}, v_2 = \sqrt{2}/2 \in [1/2, 2]$). Solves the full Bellman linear system $(\mathbf{I} - \tfrac{1}{2}\mathbf{M}_{\boldsymbol{\pi}})\mathbf{x} = \tfrac{1}{2}\boldsymbol{\mu}$ **directly by exact Gaussian elimination over $\mathbb{Q}(\sqrt{2})$** (zero floats!), verifying $J(\boldsymbol{\pi}^*) = r$ identically and verifying $P(\boldsymbol{\pi}) > 0$ (hence $J(\boldsymbol{\pi}) > r$ by Suite 4's exact identity) via `eval_poly` across all rational grid points with $v_1 = 2v_2$, $v_2 \in [1/2, 1]$, denominator $\le 40$!
- **Suite 3 (Repeated-index & UNSAT & out-of-box instances):** Tests:
  - self-inversion `v_1 * v_1 = 1` ($v_1 = 1$, repeated index $i = j$) and `v_1 + v_1 = v_2` ($i = j$);
  - contradictory UNSAT `v_1 = 1, v_2 = 1, v_1 + v_2 = v_1` ($J(\boldsymbol{\pi}) > r$ on 20 random simplex policies, verified via exact Bellman elimination);
  - out-of-box UNSAT `v_1 + v_1 = v_2, v_2 + v_1 = v_3, v_3 * v_3 = 1` (unique positive real root $v_1 = 1/3 < 1/2$: confirms exact $J(\boldsymbol{\pi}) > r$ at the unconstrained point $v_1 = 1/3$, blocked by $\pi_1^{\mathrm{lo}} \ge 0$!).
- **Suite 4 (Zero-float identity check on 25 random simplex vectors):** Verifies the exact identity $J(\boldsymbol{\pi}) - r = P(\boldsymbol{\pi})$ via independent Gaussian elimination on the full MDP Bellman system vs direct polynomial evaluation!
- **Suite 5:** Zero-float/complex AST audit (`AST_BAD: []`).

## References

1. N. Vlassis, M. L. Littman, and D. Barber, *On the Computational Complexity of Stochastic Controller Optimization in POMDPs*, `arXiv:1107.3090v2`, 2012 (v1 2011); *ACM Transactions on Computation Theory* **4**(4), pp. 1–8, 2012 (`doi:10.1145/2382559.2382563`).
2. M. Abrahamsen, A. Adamaszek, and T. Miltzow, *The Art Gallery Problem is $\exists\mathbb{R}$-complete*, *Journal of the ACM* **69**(1), Article 4, pp. 4:1–4:70, 2022 (`doi:10.1145/3486220`, `arXiv:1704.06969v4`).
3. S. Junges, N. Jansen, R. Wimmer, T. Quatmann, L. Winterer, J.-P. Katoen, and B. Becker, *Finite-state controllers of POMDPs using parameter synthesis*, in *Proc. UAI 2018*, pp. 519–529, AUAI Press, 2018.
4. S. Junges, J.-P. Katoen, G. A. Pérez, and T. Winkler, *The complexity of reachability in parametric Markov decision processes*, *Journal of Computer and System Sciences* **119**, pp. 183–210, 2021 (`doi:10.1016/j.jcss.2021.02.006`, `arXiv:2009.13128`).
5. N. Jansen, S. Junges, and J.-P. Katoen, *Parameter Synthesis in Markov Models: A Gentle Survey*, in *Principles of Systems Design*, *LNCS*, pp. 407–437, 2022 (`doi:10.1007/978-3-031-22337-2_20`, `arXiv:2207.06801`).
6. A. Asadi, K. Chatterjee, R. Saona, and A. Shafiee, *Limit-sure reachability for small memory policies in POMDPs is NP-complete*, in *Proc. UAI 2025*, *PMLR* **286**, 2025 (`arXiv:2412.00941v2`, Lemma 1).
