# Disproof of Barekat–van Willigenburg Conjecture 5.11 (*E-JC* **16**(1):R110, 2009)

**Claim settled:** **FALSE.** Conjecture 5.11 of Barekat and van Willigenburg (*Electron. J. Combin.* **16**(1), 2009, #R110, Section 5.1, p. 26; `doi:10.37236/199`, `arXiv:0811.3801v2`) fails already for ribbons of size **$n = 12$** (one smaller than the paper's claim on p. 26 that it *"has been confirmed for ribbons with up to 13 cells"*).

## 1. Counterexample

Take the two ribbons (written as compositions of $12$, top-to-bottom row lengths in English notation)
$$\alpha = (1, 5, 1, 2, 3), \qquad \beta = (1, 3, 2, 1, 1, 1, 3).$$
Their skew shapes $\lambda/\mu$ (with bottom row starting at column $0$ and each higher row starting one column left of the previous row's right end) are:
$$\alpha = (8, 8, 4, 4, 3)/(7, 3, 3, 2, 0), \qquad \beta = (6, 6, 4, 3, 3, 3, 3)/(5, 3, 2, 2, 2, 2, 0).$$
Both are valid connected skew diagrams with $12$ cells and no $2 \times 2$ subdiagram (ribbons).

Following the paper's **top-right to bottom-left** convention (*E-JC* **16**(1):R110, Section 2.1, pp. 4–5, eq. (2.1)), encode a ribbon as a word in $\{\cdot, \odot\}^{n-1}$ (where `0` $= \cdot$ is a vertical step down starting a new row and `1` $= \odot$ is a horizontal step left extending the current row):
- $\alpha = (1, 5, 1, 2, 3)$: $w(\alpha) = (0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1)$, i.e., $\cdot\,\odot\odot\odot\odot\,\cdot\,\cdot\,\odot\,\cdot\,\odot\odot$.
- $\beta = (1, 3, 2, 1, 1, 1, 3)$: $w(\beta) = (0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1)$, i.e., $\cdot\,\odot\odot\,\cdot\,\odot\,\cdot\,\cdot\,\cdot\,\cdot\,\odot\odot$.

Setting $D = (1, 3)$ (word $(0, 1, 1)$), we have
$$D^t = (1, 1, 2)\;((0, 0, 1)), \qquad D^\circ = (3, 1)\;((1, 1, 0)), \qquad (D^t)^\circ = (2, 1, 1)\;((1, 0, 0)).$$
Then
$$\alpha = D \odot (D^t)^\circ \odot D, \qquad \beta = D \cdot (D^t)^\circ \cdot D.$$
Notice why this differs from the paper's operation $3 \bullet D = D \odot D^t \odot D = (1, 4, 1, 3, 3)$: the middle block is $(D^t)^\circ$ instead of $D^t$. Indeed, $\mathfrak{r}_{3 \bullet D} \neq \mathfrak{r}_\alpha$.

*(Remark: $\alpha^t = (1, 1, 2, 3, 1, 1, 1, 2) = D^t \cdot D^\circ \cdot D^t$ also gives a counterexample pair $(\alpha, \beta)$ or $(\beta, \alpha^t)$; in fact the entire $\mathfrak{r}$-equality class at $n = 12$ has size $8$, equal to the union of the two disjoint $\{\mathrm{id}, {}^t, {}^\circ, ({}^t)^\circ\}$-orbits of $\alpha$ and $\beta$.)*

## 2. Proof that $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$

Recall that $\Omega = \mathbb{Z}[q_1, q_2, q_3, \ldots] \subset \mathbb{Q}[q_1, q_3, q_5, \ldots]$, where $q_0 = 1$ and the even generators are uniquely determined in $\mathbb{Q}[q_1, q_3, q_5, \ldots]$ by the Euler relations (*E-JC* **16**(1):R110, eq. (3.11), p. 10):
$$2q_{2x} = \sum_{r=1}^{2x-1} (-1)^{r-1} q_r q_{2x-r} \qquad (x \ge 1).$$
Setting $Q_k := 2^{k-1} q_k \in \mathbb{Z}[q_1, q_3, \ldots]$ for $k \ge 1$ clears all denominators cleanly: $Q_{2x-1} = 2^{2x-2} q_{2x-1}$ and $Q_{2x} = \sum_{r=1}^{2x-1} (-1)^{r-1} Q_r Q_{2x-r}$.

Multiplying the coarsening expansion (Proposition 3.3, eq. (3.6), p. 9),
$$\mathfrak{r}_\gamma = (-1)^{\ell(\gamma)} \sum_{\delta < \gamma} (-1)^{\ell(\delta)} q_{\lambda(\delta)},$$
by $2^{12} = 4096$ yields
$$4096\,\mathfrak{r}_\gamma = (-1)^{\ell(\gamma)} \sum_{\delta < \gamma} (-1)^{\ell(\delta)} 2^{\ell(\delta)} \prod_{d \in \delta} Q_d \in \mathbb{Z}[q_1, q_3, q_5, q_7, q_9, q_{11}].$$
Evaluating this exact integer polynomial for both $\alpha$ ($2^4 = 16$ coarsenings) and $\beta$ ($2^6 = 64$ coarsenings) gives the exact same 9-term polynomial:
$$\begin{aligned}
4096\,\mathfrak{r}_\alpha = 4096\,\mathfrak{r}_\beta &= -100\,q_1^{12} + 960\,q_1^9 q_3 - 1024\,q_1^7 q_5 - 1920\,q_1^6 q_3^2 \\
&\quad + 1536\,q_1^5 q_7 + 1536\,q_1^4 q_3 q_5 - 2048\,q_1^3 q_9 + 1024\,q_1^2 q_5^2 + 512\,q_3^4,
\end{aligned}$$
i.e.,
$$\mathfrak{r}_\alpha = \mathfrak{r}_\beta = -\frac{25}{1024} q_1^{12} + \frac{15}{64} q_1^9 q_3 - \frac{1}{4} q_1^7 q_5 - \frac{15}{32} q_1^6 q_3^2 + \frac{3}{8} q_1^5 q_7 + \frac{3}{8} q_1^4 q_3 q_5 - \frac{1}{2} q_1^3 q_9 + \frac{1}{4} q_1^2 q_5^2 + \frac{1}{8} q_3^4.$$

Since $\{q_\lambda\}_{\lambda\text{ strict}}$ is a $\mathbb{Z}$-basis of $\Omega$ (Proposition 3.1, p. 8), the canonical map $\Omega \hookrightarrow \mathbb{Q}[q_1, q_3, q_5, \ldots]$ is injective; hence equality of $4096\,\mathfrak{r}_\alpha$ and $4096\,\mathfrak{r}_\beta$ in $\mathbb{Z}[q_1, q_3, q_5, q_7, q_9, q_{11}]$ implies $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ in $\Omega$ (and therefore equality of generating functions in infinitely many variables $x_1, x_2, \ldots$).

**Independent cross-checks in [verify.py](verify.py):**
1. Exact equality of $4096\,\mathfrak{r}_\alpha = 4096\,\mathfrak{r}_\beta$ (and all 8 class members) via the Jacobi–Trudi determinant (Proposition 3.3, eq. (3.5), p. 9), $\det(q_{\lambda_i - \mu_j - i + j})$ (scaled as $M'_{ij} = 2^{d_{ij}} q_{d_{ij}} = 2 Q_{d_{ij}}$ for $d_{ij} \ge 1$, $1$ for $d_{ij} = 0$, $0$ for $d_{ij} < 0$, so $\det M' = 2^n \mathfrak{r}_\gamma$).
2. Exact equality via the multiplication recurrence (Proposition 3.3, eq. (3.8), p. 9), $\mathfrak{r}_{a_1, a_2, \ldots} = q_{a_1} \mathfrak{r}_{a_2, \ldots} - \mathfrak{r}_{a_1 + a_2, \ldots}$.
3. Direct combinatorial equality of the weakly amenable tableau generating polynomials (Section 3, eq. (3.1), pp. 6–7) on $m = 2$ variables ($13$ terms) and $m = 3$ variables ($91$ terms), plus $[\mathfrak{r}_\alpha]_{x_1^{12}} = [\mathfrak{r}_\beta]_{x_1^{12}} = 2$ (matching Proposition 5.3, pp. 23–24).
4. Confirmed $\mathfrak{r}_{3 \bullet (1,3)} = \mathfrak{r}_{(1,4,1,3,3)} \neq \mathfrak{r}_\alpha$ across all four methods.

## 3. Proof that $(\alpha, \beta)$ violates Conjecture 5.11

Suppose for contradiction that there exist $j, k, \ell \ge 0$ and ribbons $\alpha_i, \beta_i, \gamma_i, \delta_i, \varepsilon_i, \eta_i$ satisfying Conjecture 5.11:
$$\alpha = \alpha_1 \bullet \cdots \bullet \alpha_j \bullet (\gamma_1 \circ \cdots \circ \gamma_k) \bullet \varepsilon_1 \bullet \cdots \bullet \varepsilon_\ell,$$
$$\beta = \beta_1 \bullet \cdots \bullet \beta_j \bullet (\delta_1 \circ \cdots \circ \delta_k) \bullet \eta_1 \bullet \cdots \bullet \eta_\ell,$$
with $\alpha_i, \beta_i \in \{2, 11\}$, $\delta_i \in \{\gamma_i, \gamma_i^\circ\}$, and $\eta_i \in \{\varepsilon_i, \varepsilon_i^t, \varepsilon_i^\circ, (\varepsilon_i^t)^\circ\}$.

The $1$-cell ribbon $\square = (1)$ is the two-sided identity for both $\circ$ and $\bullet$ and satisfies $\square^t = \square^\circ = (\square^t)^\circ = \square$. Deleting any factor equal to $(1)$ leaves a valid representation with all remaining factors of size $\ge 2$ (preserving the pairing of every factor of $\alpha$ with its corresponding factor of $\beta$).

Now note that a ribbon word $w \in \{0, 1\}^{n-1}$ (read top-right to bottom-left, per eq. (2.1), p. 5) factors as $w = u \circ v$ with $|u| = d \ge 2$ and $|v| = m = n/d \ge 2$ if and only if its $d$ contiguous subwords of length $m - 1$ (at offsets $0, m, 2m, \ldots, (d-1)m$) are all equal; it factors as $w = u \bullet v$ iff those subwords alternate $v, v^t, v, v^t, \ldots$.

For $\alpha = (1, 5, 1, 2, 3)$, its length-$11$ top-right-to-bottom-left word (using `0` $= \cdot$, `1` $= \odot$) is
$$w(\alpha) = (0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 1).$$
Check every proper divisor $d \in \{2, 3, 4, 6\}$ of $12$ (with block size $m = 12/d$ and block subword length $m - 1$):
- $d = 2, m = 6$: blocks are $(0, 1, 1, 1, 1)$ and $(0, 1, 0, 1, 1)$; transpose of block $0$ is $(0, 0, 0, 0, 1)$. Neither matches block $1$.
- $d = 3, m = 4$: blocks are $(0, 1, 1)$, $(1, 0, 0)$, and $(0, 1, 1)$; transpose of block $0$ is $(0, 0, 1) \neq (1, 0, 0)$.
- $d = 4, m = 3$: blocks (indices `0..1`, `3..4`, `6..7`, `9..10`) are $(0, 1)$, $(1, 1)$, $(0, 1)$, $(1, 1)$; transpose of $(0, 1)$ is $(0, 1) \neq (1, 1)$.
- $d = 6, m = 2$: blocks (indices `0,2,4,6,8,10`) are $(0, 1, 1, 0, 0, 1)$, neither constant nor alternating.

Thus $w(\alpha)$ admits **no** non-trivial $\circ$-factorization and **no** non-trivial $\bullet$-factorization! Since both $\circ$ and $\bullet$ are associative (Proposition 2.5, p. 6), after removing all size-$1$ factors:
- We cannot have $j \ge 1$ (since $\alpha_1 \in \{2, 11\}$ has size $2$, which would give a non-trivial $\bullet$-factorization with $d = 2, m = 6$).
- We cannot have $k \ge 2$ and $\ell = 0$ (non-trivial $\circ$-factorization).
- We cannot have $\ell \ge 2$ (non-trivial $\bullet$-factorization), nor $k \ge 1$ and $\ell \ge 1$ (grouping $\gamma_1 \circ \cdots \circ \gamma_k$ as the left factor gives a non-trivial $\bullet$-factorization).

Hence $j = 0$ and $(k, \ell) \in \{(1, 0), (0, 1)\}$ (with the single non-trivial factor equal to $\alpha$). In either case, Conjecture 5.11 forces $\beta$ to lie in the $4$-element orbit
$$\{\alpha, \alpha^t, \alpha^\circ, (\alpha^t)^\circ\} = \{(1, 5, 1, 2, 3),\; (1, 1, 2, 3, 1, 1, 1, 2),\; (3, 2, 1, 5, 1),\; (2, 1, 1, 1, 3, 2, 1, 1)\}.$$
Since $\beta = (1, 3, 2, 1, 1, 1, 3)$ is **not** in this set, Conjecture 5.11 is **FALSE**. $\blacksquare$

## 4. Full $n = 12$ Equality Class and Companion Witnesses (verified in [verify.py](verify.py))

- **All $2048$ ribbons of size $12$:** An exhaustive DP scan (exact evaluation mod $2^{61}-1$ followed by exact $\mathbb{Z}[q_1, q_3, \ldots]$ confirmation) shows the equality class of $\alpha$ has size exactly $8$, namely the union of the two disjoint $4$-element orbits:
  - Orbit of $\alpha$: $(1,5,1,2,3)$, $(1,1,2,3,1,1,1,2)$, $(3,2,1,5,1)$, $(2,1,1,1,3,2,1,1)$.
  - Orbit of $\beta$: $(1,3,2,1,1,1,3)$, $(1,1,5,2,1,2)$, $(3,1,1,1,2,3,1)$, $(2,1,2,5,1,1)$.
  None of these $8$ ribbons admits any non-trivial $\circ$- or $\bullet$-factorization.
- **Additional verified counterexample pairs (none factorable under $\circ$ or $\bullet$, not in the same $\{\mathrm{id}, {}^t, {}^\circ, ({}^t)^\circ\}$-orbit):**
  - Same $D_k \odot (D_k^t)^\circ \odot D_k$ vs. $D_k \cdot (D_k^t)^\circ \cdot D_k$ pattern for $D_k = (1, k)$:
    - $k = 4$ ($n = 15$): $(1, 6, 1, 1, 2, 4)$ vs. $(1, 4, 2, 1, 1, 1, 1, 4)$.
    - $k = 5$ ($n = 18$): $(1, 7, 1, 1, 1, 2, 5)$ vs. $(1, 5, 2, 1, 1, 1, 1, 1, 5)$.
    *(Note: for $k = 1$, $D_1 = (1, 1) \neq (2) = D_1^t$ and the pair $((1,4,1), (1,1,2,1,1)) = (3 \bullet D_1, 111 \bullet D_1)$ is allowed by Conjecture 5.11 since $111 = 3^t$; for $k = 2$, $D_2 = (1, 2) = D_2^t$ so the pair collapses into a single $\{\mathrm{id}, {}^t, {}^\circ, ({}^t)^\circ\}$-orbit; $k = 3$ giving $n = 12$ is the smallest counterexample.)*
  - $n = 15$: $(1, 1, 2, 1, 3, 2, 1, 1, 2, 1)$ vs. $(1, 1, 2, 4, 3, 1, 2, 1)$.
  - $n = 16$: $(1, 1, 2, 3, 1, 1, 1, 5, 1)$ vs. $(1, 1, 5, 1, 1, 1, 2, 3, 1)$, and $(1, 1, 2, 3, 2, 1, 5, 1)$ vs. $(1, 1, 5, 2, 1, 2, 3, 1)$.

## 5. Scope and Non-Claims

- **Settled:** Conjecture 5.11 (*E-JC* **16**(1):R110, Section 5.1, p. 26) is **disproved** at $n = 12$ via $\alpha = (1, 5, 1, 2, 3)$ and $\beta = (1, 3, 2, 1, 1, 1, 3)$, with the entire size-$12$ equality class (size $8$) classified exhaustively and companion witnesses verified at $n = 15, 16, 18$.
- **Not claimed:** We do not propose or prove a corrected necessary-and-sufficient classification of $\mathfrak{r}_\alpha = \mathfrak{r}_\beta$ (nor prove an infinite family beyond the explicitly verified cases $k = 3, 4, 5$). The forward ("if") direction proven in *E-JC* **16**(1):R110 is unaffected. This is an internally audited written disproof verified by exact computation in [verify.py](verify.py), not external peer review and not formalized in Lean 4.

## 6. Verification Command

Run:
```bash
.venv/bin/python -B -W error -u targets/barekat-0811.3801-ribbon-q-ce/verify.py
```
Expected: exit `0`, checks `0–5` all `PASS`, final line `PASS`. Pure stdlib, zero floats, zero complex numbers, zero `ast.Div`, zero `ast.FloorDiv`, zero `ast.Pow`.
