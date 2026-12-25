# Proof of Conjecture 3.12 (Bahmani–Mehta–Motwani, *Theory of Computing* 8 (2012), v008a025)

## Source Statement

From Bahman Bahmani, Aranyak Mehta, and Rajeev Motwani, *"Online Graph Edge-Coloring in the Random-Order Arrival Model"*, *Theory of Computing*, Vol. 8 (2012), pp. 567–595 (`doi:10.4086/toc.2012.v008a025`, CC-BY; preliminary version in *SODA 2010*):

- **Definition 3.1 (p. 584):**
  > The sequence $\{g_\ell\}_{\ell \ge 0}$ is defined recursively as follows:
  > $$g_0 = 1, \qquad g_{\ell+1} = g_\ell - \left(1 - \frac{1}{e}\right) g_\ell^2.$$

- **Definition 3.9 (p. 590):**
  > The sequence $\{c_\ell\}_{\ell \ge 1}$ is defined recursively as follows:
  > $$c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j}.$$

- **Conjecture 3.12 (p. 591):**
  > Defining $\{g_\ell\}_{\ell \ge 0}$ as in Definition 3.1, and $\{c_\ell\}_{\ell \ge 1}$ as in Definition 3.9, we have $\forall \ell \ge 1:\ c_\ell \ge 0$.

*(Also listed in §4, p. 592: "Prove Conjecture 3.12 or find an alternate way of calculating the number of colors used in the k-round algorithm.")*

## Theorem (Stronger Form)

For every real $\alpha \in (0, 1)$, define $\{g_\ell\}_{\ell \ge 0}$ by
$$g_0 = 1, \qquad g_{\ell+1} = g_\ell - \alpha g_\ell^2 \quad (\ell \ge 0),$$
and define $\{c_\ell\}_{\ell \ge 1}$ by
$$c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j} \quad (\ell \ge 1).$$
Then $c_\ell > 0$ (and in particular $c_\ell \ge 0$) for every integer $\ell \ge 1$.

Setting $\alpha = 1 - \frac{1}{e} \in (0, 1)$ proves Conjecture 3.12 with strict positivity.

## Proof

### Step 1: Positivity and strict monotonicity of $\{g_\ell\}_{\ell \ge 0}$

We prove by induction on $\ell \ge 0$ that $0 < g_{\ell+1} < g_\ell \le 1$.

- **Base case ($\ell = 0$):** By definition $g_0 = 1 \in (0, 1]$, and since $\alpha \in (0, 1)$,
  $$g_1 = g_0 - \alpha g_0^2 = 1 - \alpha \in (0, 1) = (0, g_0).$$
- **Inductive step ($\ell \ge 1$):** Assume $0 < g_\ell \le 1$. Because $\alpha \in (0, 1)$, we have $0 < \alpha g_\ell \le \alpha < 1$, and hence $0 < 1 - \alpha g_\ell < 1$. Multiplying by $g_\ell > 0$ yields
  $$0 < g_{\ell+1} = g_\ell(1 - \alpha g_\ell) < g_\ell \le 1.$$

Thus $\{g_\ell\}_{\ell \ge 0}$ is strictly positive and strictly decreasing.

### Step 2: Strict positivity of $\{c_\ell\}_{\ell \ge 1}$

Since $g_{m-1} > 0$ for all $m \ge 1$, define the consecutive ratios
$$r_m := \frac{g_m}{g_{m-1}} = 1 - \alpha g_{m-1} \qquad (m \ge 1).$$
We prove $c_\ell > 0$ for all $\ell \ge 1$ by strong induction on $\ell$.

- **Base case ($\ell = 1$):** The empty sum vanishes, so
  $$c_1 = g_1 = 1 - \alpha > 0.$$

- **Inductive step ($\ell \ge 2$):** Assume $c_1, \dots, c_{\ell-1} > 0$. Applying the defining recurrence of $c_m$ at $m = \ell - 1 \ge 1$ and using $g_0 = 1$ gives
  $$g_{\ell-1} = c_{\ell-1} g_0 + \sum_{j=1}^{\ell-2} c_j g_{\ell-1-j} = \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}.$$
  Multiplying both sides by $r_\ell$ yields
  $$g_\ell = r_\ell g_{\ell-1} = \sum_{j=1}^{\ell-1} c_j r_\ell g_{\ell-1-j}.$$
  Meanwhile, for every $j \in \{1, \dots, \ell - 1\}$ we have $\ell - j \ge 1$ and hence $g_{\ell-j} = r_{\ell-j} g_{\ell-1-j}$. Subtracting gives
  $$c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j} = \sum_{j=1}^{\ell-1} c_j (r_\ell - r_{\ell-j}) g_{\ell-1-j}.$$
  Now substitute $r_\ell = 1 - \alpha g_{\ell-1}$ and $r_{\ell-j} = 1 - \alpha g_{\ell-1-j}$ to obtain
  $$r_\ell - r_{\ell-j} = \alpha (g_{\ell-1-j} - g_{\ell-1}),$$
  and therefore
  $$c_\ell = \alpha \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j} (g_{\ell-1-j} - g_{\ell-1}). \tag{$\star$}$$
  For every $j \in \{1, \dots, \ell - 1\}$:
  1. $\alpha > 0$;
  2. $c_j > 0$ by the inductive hypothesis;
  3. $g_{\ell-1-j} > 0$ by Step 1;
  4. $0 \le \ell - 1 - j < \ell - 1$, so $g_{\ell-1-j} - g_{\ell-1} > 0$ by the strict decrease of $\{g_m\}$ from Step 1.

  Because $\ell \ge 2$, the sum $(\star)$ contains $\ell - 1 \ge 1$ strictly positive terms, so $c_\ell > 0$.

### Step 3: Specialization to Conjecture 3.12

Since $e = \sum_{k=0}^\infty \frac{1}{k!} > 1 + 1 = 2 > 1$, we have $0 < \frac{1}{e} < 1$, and thus $\alpha = 1 - \frac{1}{e} \in (0, 1)$. By Steps 1–2, $c_\ell > 0$ (hence $c_\ell \ge 0$) for every integer $\ell \ge 1$. $\square$

## Remarks

1. **Connection to Kaluza's theorem.** Writing $G(x) = \sum_{\ell \ge 0} g_\ell x^\ell$, the recurrence in Definition 3.9 states that $G(x)\bigl(1 - \sum_{\ell \ge 1} c_\ell x^\ell\bigr) = 1$, so the coefficients of $1/G(x)$ for $\ell \ge 1$ are $-c_\ell$. Since $r_m = 1 - \alpha g_{m-1}$ is strictly increasing (as $g_{m-1}$ is strictly decreasing), the sequence $\{g_\ell\}$ is strictly log-convex ($g_m^2 < g_{m-1} g_{m+1}$ for all $m \ge 1$). The argument above is a completely self-contained proof of the corresponding instance of Kaluza's theorem (1928), requiring no external citations.
2. **Scope relative to the paper's algorithmic claim.** Conjecture 3.12 discharges the non-negativity hypothesis of Corollary 3.11 (p. 590), yielding $|N^i_j| \ge 0$ for all $i \in [1, L]$, $j \in [1, K]$ conditional on the paper's Lemma 3.10 and Definition 3.6. Note that in the paper's §3, Theorem 3.3 is presented with a proof sketch (`Proof (sketch):`, p. 584); this proof establishes Conjecture 3.12 unconditionally and does not purport to audit or complete the probabilistic proof sketch of Theorem 3.3.
