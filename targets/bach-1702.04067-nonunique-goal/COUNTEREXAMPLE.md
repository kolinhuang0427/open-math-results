# Counterexample: Optimal Submodular Goal Functions Are Not Unique ($n = 3$)

This note answers the open question of Bach, Dusart, Hellerstein, and Kletenik (`arXiv:1702.04067v3` / *Discrete Applied Mathematics* 238, 1–13, 2018, L204–205 & L1822–1824) in the **negative**, at the exact minimum possible arity $n = 3$.

---

## Theorem 1

Consider the $3$-variable Boolean function
$$f(x_0, x_1, x_2) \;:=\; x_0 \wedge (x_1 \oplus x_2).$$
1. Its exact goal value is $\Gamma(f) = 4$.
2. For each $c \in \{1, 2\}$, define $g_c : \{0, 1, *\}^3 \to \{0, 1, 2, 3, 4\}$ by:
   $$g_c(b) \;:=\; \begin{cases}
     4 & \text{if } b \text{ contains a certificate of } f \text{ (i.e., } b_0 = 0\text{, or } b_0 = 1 \text{ with } b_1, b_2 \in \{0, 1\}\text{, or } b_1 = b_2 \in \{0, 1\}\text{)}, \\
     0 & \text{if } b = (*, *, *), \\
     c & \text{if } b = (1, *, *), \\
     2 & \text{if } b_0 = * \text{ and exactly one of } b_1, b_2 \text{ is in } \{0, 1\}, \\
     3 & \text{if } b_0 = 1 \text{ and exactly one of } b_1, b_2 \text{ is in } \{0, 1\}, \text{ or } b_0 = * \text{ and } b_1 \neq b_2 \text{ in } \{0, 1\}.
   \end{cases}$$
   Both $g_1$ and $g_2$ are distinct optimal goal functions for $f$ (both normalized with $g_c(*, *, *) = 0$), differing solely at $(1, *, *)$, where $g_1(1, *, *) = 1$ and $g_2(1, *, *) = 2$.
3. Moreover, $g_1$ and $g_2$ are **not** equivalent under any symmetry (variable permutation / input negation) preserving $f$, because every automorphism of $f$ fixes $x_0$ and the literal $x_0 = 1$, hence fixes $(1, *, *)$.
4. **(Minimality of $n = 3$)** Every Boolean function on $n \le 2$ variables has a unique optimal goal function (verified exhaustively across all $16$ functions on $n = 2$ in `verify.py`).

*(Remark: Even within the restricted classes of **monotone read-once** functions and **symmetric** functions, optimal goal functions are non-unique at $n = 3$: e.g., both $x_0 \vee (x_1 \wedge x_2)$ and $\mathrm{EXACT}_2(x_0, x_1, x_2)$ have $\Gamma = 4$ and admit distinct optimal goal functions, also checked in `verify.py`.)*

---

## Proof of Theorem 1

### Step 1: Certificates of $f$

The minimal $0$-certificates of $f = x_0 \wedge (x_1 \oplus x_2)$ are $(0, *, *)$, $(*, 0, 0)$, and $(*, 1, 1)$; the minimal $1$-certificates are $(1, 0, 1)$ and $(1, 1, 0)$. Hence a partial assignment $b = (b_0, b_1, b_2) \in \{0, 1, *\}^3$ contains a certificate of $f$ if and only if $b_0 = 0$, or $b_0 = 1$ with $b_1, b_2 \in \{0, 1\}$, or $b_1 = b_2 \in \{0, 1\}$. The $27$ partial assignments split into:
- **Certificates ($15$):** all $9$ with $b_0 = 0$; all $4$ with $b_0 = 1$ and $b_1, b_2 \in \{0, 1\}$; and $(*, 0, 0), (*, 1, 1)$.
- **Non-certificates ($12$):**
  - $(*, *, *)$ (value $0$);
  - $(1, *, *)$ (value $c \in \{1, 2\}$);
  - $(*, 0, *), (*, 1, *), (*, *, 0), (*, *, 1)$ ($4$ assignments, value $2$);
  - $(1, 0, *), (1, 1, *), (1, *, 0), (1, *, 1)$ ($4$ assignments, value $3$);
  - $(*, 0, 1), (*, 1, 0)$ ($2$ assignments, value $3$).
Total: $15 + 1 + 1 + 4 + 4 + 2 = 27$. Every certificate receives $g_c(b) = 4$, and every non-certificate receives $g_c(b) \in \{0, 1, 2, 3\} < 4$.

### Step 2: Lower Bound $\Gamma(f) \ge 4$

Let $g : \{0, 1, *\}^3 \to \mathbb{Z}_{\ge 0}$ be any goal function for $f$ with goal value $Q$.
- Since $(1, 0, 1)$ is a certificate whereas $(1, 0, *)$ and $(*, 0, 1)$ are not, we have $g(1, 0, 1) = Q$, $g(1, 0, *) \le Q - 1$, and $g(*, 0, 1) \le Q - 1$. Applying submodularity to $(*, 0, *) \preceq (1, 0, *)$ with $x_2 \leftarrow 1$ gives
  $$g(*, 0, 1) - g(*, 0, *) \;\ge\; g(1, 0, 1) - g(1, 0, *) \;\ge\; Q - (Q - 1) \;=\; 1,$$
  so $g(*, 0, *) \le g(*, 0, 1) - 1 \le Q - 2$.
- Symmetrically, since $(1, 1, 0)$ is a certificate whereas $(1, *, 0)$ and $(*, 1, 0)$ are not, applying submodularity to $(*, *, 0) \preceq (1, *, 0)$ with $x_1 \leftarrow 1$ gives
  $$g(*, 1, 0) - g(*, *, 0) \;\ge\; g(1, 1, 0) - g(1, *, 0) \;\ge\; Q - (Q - 1) \;=\; 1,$$
  so $g(*, *, 0) \le g(*, 1, 0) - 1 \le Q - 2$.
- Finally, since $(*, 0, 0)$ is a certificate and $g(*, *, *) \ge 0$, applying submodularity to $(*, *, *) \preceq (*, 0, *)$ with $x_2 \leftarrow 0$ gives
  $$Q - 2 \;\ge\; g(*, *, 0) \;\ge\; g(*, *, 0) - g(*, *, *) \;\ge\; g(*, 0, 0) - g(*, 0, *) \;\ge\; Q - (Q - 2) \;=\; 2.$$
Therefore $Q \ge 4$, proving $\Gamma(f) \ge 4$.

### Step 3: Monotonicity and Submodularity of $g_1$ and $g_2$

Notice $g_c$ is completely symmetric under swapping $x_1 \leftrightarrow x_2$ and independently flipping $x_1$ or $x_2$.
Write $k(b) := |\{i \in \{1, 2\} : b_i \in \{0, 1\}\}| \in \{0, 1, 2\}$ for the number of assigned variables among $\{x_1, x_2\}$. Then on all non-certificates,
- when $b_0 = *$: $g_c(b) = 0$ ($k=0$), $2$ ($k=1$), $3$ ($k=2$);
- when $b_0 = 1$: $g_c(b) = c$ ($k=0$), $3$ ($k=1$).

Let $\Delta_i(b \to \ell) := g_c(b_{x_i \leftarrow \ell}) - g_c(b)$ for $b_i = *$ and $\ell \in \{0, 1\}$. Using the $\{x_1, x_2\}$-symmetry, every possible pair $(b, i, \ell)$ with $b$ a non-certificate falls into one of only $6$ cases (if $b$ is a certificate, then every extension is also a certificate, so $\Delta_i(b \to \ell) = 0$):
1. $b = (*, *, *)$, $i = 0$, $\ell = 0$: $\Delta = 4 - 0 = 4$.
2. $b = (*, *, *)$, $i = 0$, $\ell = 1$: $\Delta = c - 0 = c \in \{1, 2\}$.
3. $b = (*, *, *)$, $i \in \{1, 2\}$, $\ell \in \{0, 1\}$: $\Delta = 2 - 0 = 2$.
4. $b = (1, *, *)$, $i \in \{1, 2\}$, $\ell \in \{0, 1\}$: $\Delta = 3 - c \in \{1, 2\}$.
5. $b = (*, b_1, *)$ with $b_1 \in \{0, 1\}$ (or symmetric):
   - $i = 0$, $\ell = 0$: $\Delta = 4 - 2 = 2$;
   - $i = 0$, $\ell = 1$: $\Delta = 3 - 2 = 1$;
   - $i = 2$, $\ell = b_1$ (yields cert): $\Delta = 4 - 2 = 2$;
   - $i = 2$, $\ell = 1 - b_1$: $\Delta = 3 - 2 = 1$.
6. $k(b) = 2$ or ($b_0 = 1, k(b) = 1$), $b$ non-certificate:
   - if $b = (*, 0, 1)$ or $(*, 1, 0)$ and $i = 0, \ell \in \{0, 1\}$: $\Delta = 4 - 3 = 1$;
   - if $b = (1, b_1, *)$ (or symmetric) and $i = 2, \ell \in \{0, 1\}$: $\Delta = 4 - 3 = 1$.

**Monotonicity:** Every $\Delta_i(b \to \ell) \ge 0$ in all cases.

**Submodularity:** Because the extension graph is ranked by the number of non-$*$ coordinates, checking $\Delta_i(b \to \ell) \ge \Delta_i(b' \to \ell)$ for all $b' \succeq b$ with $b_i = b'_i = *$ follows immediately by transitivity from covering pairs $b' = b_{x_j \leftarrow m}$ ($j \neq i$, $b_j = *$, $m \in \{0, 1\}$). Inspect every covering pair where $b$ is a non-certificate (if $b'$ is a certificate, $\Delta_i(b' \to \ell) = 0 \le \Delta_i(b \to \ell)$ trivially):
- $i = 0, \ell = 0$: $\Delta_0(b \to 0) = 4$ at $(*, *, *)$, $2$ at $k=1$, $1$ at $k=2$ — strictly decreasing with $k(b)$!
- $i = 0, \ell = 1$: $\Delta_0(b \to 1) = c$ at $(*, *, *)$, $1$ at $k=1$, $1$ at $k=2$ — non-increasing since $c \ge 1$!
- $i \in \{1, 2\}$ (WLOG $i = 2$, $b_2 = *$, $\ell \in \{0, 1\}$):
  - From $b = (*, *, *)$ ($\Delta = 2$) to $b' = (1, *, *)$ ($\Delta = 3 - c$): $2 \ge 3 - c$ holds since $c \ge 1$!
  - From $b = (*, *, *)$ ($\Delta = 2$) to $b' = (*, b_1, *)$ ($\Delta = 2$ if $\ell = b_1$, $1$ if $\ell = 1 - b_1$): $2 \ge 2$ and $2 \ge 1$!
  - From $b = (1, *, *)$ ($\Delta = 3 - c$) to $b' = (1, b_1, *)$ ($\Delta = 1$): $3 - c \ge 1$ holds since $c \le 2$!
  - From $b = (*, b_1, *)$ ($\Delta = 2$ if $\ell = b_1$, $1$ if $\ell = 1 - b_1$) to $b' = (1, b_1, *)$ ($\Delta = 1$): $2 \ge 1$ and $1 \ge 1$!

Hence **both** $g_1$ ($c = 1$) and $g_2$ ($c = 2$) are valid optimal goal functions for $f$ with goal value $\Gamma(f) = 4$!

### Step 4: Automorphism Inequivalence

Suppose $\sigma$ is any permutation of variables combined with input negations that satisfies $f(\sigma(x)) = f(x)$ for all $x \in \{0, 1\}^3$. Because $f(0, x_1, x_2) \equiv 0$ whereas $f(1, x_1, x_2) = x_1 \oplus x_2$ is non-constant, $x_0$ is the unique variable for which some fixing makes $f$ constant, and $x_0 = 0$ is the unique literal doing so. Thus $\sigma$ must fix $x_0$ without negation, so $\sigma$ fixes $(1, *, *)$. Consequently, $g_1(\sigma(1, *, *)) = g_1(1, *, *) = 1 \neq 2 = g_2(1, *, *)$, so $g_1$ and $g_2$ are inequivalent even modulo all symmetries of $f$. $\blacksquare$
