# Proof: Polyhedral Matrix Interpretations Are Strictly More Powerful Than Standard Matrix Interpretations

**Question** (J. Waldmann, *RTA 2015*, *LIPIcs* `36:318–333`, `doi:10.4230/LIPIcs.RTA.2015.318`, §5 p. 325 / PDF p. 8):
> *"The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof."*

We prove a strict separation between the polyhedral matrix interpretation method (Waldmann Defs. 3, 9, 13, Thm. 18) and the standard matrix interpretation method (Waldmann §2) across **all** dimensions $d \ge 1$, together with extensions covering translated orthants, relative termination / iterative rule removal, basic dependency pairs with usable rules and arbitrary argument filterings, nonnegative polynomial interpretations, arctic matrix interpretations, and $k$-step iterated root-labeling.

---

## 1. Exact Definitions (Waldmann *RTA 2015*, §§2–4, §7, §8)

On $\mathbb{N}^d$ (or $\mathbb{Q}_+^d$), the strict order $>$ is defined by
$$x > y \iff x_1 > y_1 \;\land\; x_2 \ge y_2 \;\land\; \cdots \;\land\; x_d \ge y_d,$$
and $\ge$ is the componentwise order ($x_i \ge y_i$ for all $1 \le i \le d$).

- **Standard $d$-dimensional matrix interpretation (§2, p. 320):** Domain $\mathbb{N}^d$; each $k$-ary symbol $g \in \Sigma$ is mapped to $[g](x_1, \dots, x_k) = F_0 + \sum_{i=1}^k F_i x_i$ with $F_0 \in \mathbb{N}^{d \times 1}$, $F_i \in \mathbb{N}^{d \times d}$, monotone iff $(F_i)_{1,1} \ge 1$ for all $i$. It is *strictly* (resp. *weakly*) compatible with a rule $(l, r)$ having $|\mathrm{Var}(l) \cup \mathrm{Var}(r)| = m$, $[l] = F_0 + \sum_{i=1}^m F_i x_i$, $[r] = G_0 + \sum_{i=1}^m G_i x_i$, iff $F_0 > G_0$ (resp. $F_0 \ge G_0$) and $F_i \ge G_i$ entrywise for all $1 \le i \le m$.
- **Polyhedral interpretation (Def. 3, p. 321):** Dimension $d$, constraint dimension $c$, domain $D_A = \{ x \in \mathbb{Q}^d \mid x \ge 0 \land C_A x + B_A \ge 0 \}$ ($C_A \in \mathbb{Q}^{c \times d}$, $B_A \in \mathbb{Q}^{c \times 1}$), and underlying matrix interpretation $[g]_A(x_1, \dots, x_k) = F_0 + \sum_{i=1}^k F_i x_i$ with $F_0 \in \mathbb{N}^{d \times 1}$, $F_i \in \mathbb{N}^{d \times d}$.
  - *Valid domain certificate* (Def. 9, p. 323): $n \in \mathbb{Q}_+^d$ with $C n + B \ge 0$, and for each $(g, k) \in \Sigma$, matrices $W_1, \dots, W_k \in \mathbb{Q}_+^{c \times c}$ with $C F_i \ge W_i C$ ($1 \le i \le k$) and $C F_0 + B \ge (\sum_{i=1}^k W_i) B$.
  - *Valid strict compatibility certificate* (Def. 13, p. 323): for each rule $(l, r)$ with $([l]_A - [r]_A)(x_1, \dots, x_m) = \Delta_0 + \sum_{i=1}^m \Delta_i x_i$, matrices $U_1, \dots, U_m \in \mathbb{Q}_+^{d \times c}$ with $\Delta_i \ge U_i C$ ($1 \le i \le m$) and $\Delta_0 > \sum_{i=1}^m U_i B$.
  - By Theorem 18 (p. 324), monotonicity + valid domain certificate + valid strict compatibility certificate certifies termination of $\mathcal{R}$. (By Observation 20, every standard matrix interpretation is a polyhedral interpretation with $c = 0$ or $C = 0, B = 0$.)

---

## 2. Theorem 1 (Strict Separation)

Consider the one-rule TRS over $\Sigma_0 = \{(a, 0), (b, 0), (f, 2)\}$:
$$\mathcal{R}_0 := \{\, f(x, x) \to f(a, b) \,\}.$$

**Theorem 1.** $\mathcal{R}_0$ admits a valid, strictly monotone, $\sup$-closed, upper-triangular $\{0,1\}$-diagonal polyhedral matrix interpretation (with $d = 2, c = 1$), and yet admits **no** strictly compatible standard matrix interpretation of **any** dimension $d \ge 1$. Moreover, the interpretation certifies linear derivational complexity $\mathrm{dc}_{\mathcal{R}_0}(s) \le 2s$.

*Proof.*

### Part (a): Explicit polyhedral certificate for $\mathcal{R}_0$
Set $d = 2$, $c = 1$,
$$C := \begin{pmatrix} 1 & 1 \end{pmatrix}, \qquad B := \begin{pmatrix} -1 \end{pmatrix}, \qquad D_A = \{ (x_1, x_2)^\top \in \mathbb{Q}_+^2 \mid x_1 + x_2 \ge 1 \}.$$
Define the underlying interpretation $A_0$:
$$[a] := \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad [b] := \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad [f](x, y) := \begin{pmatrix} 0 \\ 0 \end{pmatrix} + \underbrace{\begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}}_{F_1} x + \underbrace{\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}}_{F_2} y.$$

1. **Monotonicity:** All entries are in $\mathbb{N}$, and $(F_1)_{1,1} = 1 > 0$, $(F_2)_{1,1} = 1 > 0$.
2. **Upper-triangular $\{0,1\}$-diagonal & $\sup$-closed:** Both $F_1, F_2$ are upper triangular with diagonal entries $(1, 0) \in \{0,1\}^2$. The unique row of $C$ has no negative entries, so $D_A$ is $\sup$-closed by Theorem 27 (p. 329).
3. **Domain certificate (Def. 9):**
   - Witness $n := (1, 0)^\top \in \mathbb{Q}_+^2$: $C n + B = (1 + 0) - 1 = 0 \ge 0$.
   - For $a$ ($k = 0$): $C[a] + B = 1 - 1 = 0 \ge 0$.
   - For $b$ ($k = 0$): $C[b] + B = 1 - 1 = 0 \ge 0$.
   - For $f$ ($k = 2$): choose $W_1 := (1) \in \mathbb{Q}_+^{1 \times 1}$, $W_2 := (0) \in \mathbb{Q}_+^{1 \times 1}$. Then
     $$C F_1 = \begin{pmatrix} 1 & 2 \end{pmatrix} \ge \begin{pmatrix} 1 & 1 \end{pmatrix} = W_1 C, \qquad C F_2 = \begin{pmatrix} 1 & 0 \end{pmatrix} \ge \begin{pmatrix} 0 & 0 \end{pmatrix} = W_2 C,$$
     $$C F_0 + B = (-1) \ge (-1) = (W_1 + W_2) B.$$
4. **Strict compatibility certificate (Def. 13) for $f(x, x) \to f(a, b)$:**
   - $[f(x, x)] = (F_1 + F_2) x = \begin{pmatrix} 2 & 2 \\ 0 & 0 \end{pmatrix} x$.
   - $[f(a, b)] = F_1 [a] + F_2 [b] = \begin{pmatrix} 1 \\ 0 \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$.
   - Hence $\Delta_1 = \begin{pmatrix} 2 & 2 \\ 0 & 0 \end{pmatrix}$ and $\Delta_0 = \begin{pmatrix} -1 \\ 0 \end{pmatrix}$.
   - Choose $U_1 := \begin{pmatrix} 2 \\ 0 \end{pmatrix} \in \mathbb{Q}_+^{2 \times 1}$. Then
     $$U_1 C = \begin{pmatrix} 2 & 2 \\ 0 & 0 \end{pmatrix} \le \Delta_1, \qquad U_1 B = \begin{pmatrix} -2 \\ 0 \end{pmatrix} < \begin{pmatrix} -1 \\ 0 \end{pmatrix} = \Delta_0$$
     (since $-1 > -2$ in coordinate $1$ and $0 \ge 0$ in coordinate $2$).

By Theorem 18, $A_0$ certifies termination of $\mathcal{R}_0$. (In fact, every ground term $t \in \mathcal{T}(\Sigma_0)$ satisfies $([t])_1 + 2([t])_2 \le 2|t|$ and $([t])_2 \ge 0$ by structural induction: $[a] = (1, 0)$ gives $1 \le 2$, $[b] = (0, 1)$ gives $2 \le 2$, and for $t = f(u, v)$, $([t])_2 = 0$ and $([t])_1 + 2([t])_2 = (u_1 + 2u_2) + v_1 \le 2|u| + 2|v| < 2|t|$. Hence $([t])_1 \le 2|t|$, and since every step strictly decreases $([t])_1 \in \mathbb{N}$, $\mathrm{dc}_{\mathcal{R}_0}(s) \le 2s$.)

### Part (b): Impossibility for every standard matrix interpretation ($d \ge 1$)
Suppose for contradiction that some $d$-dimensional standard matrix interpretation $M$ over $\mathbb{N}^d$ ($d \ge 1$) is strictly compatible with $f(x, x) \to f(a, b)$, with $[a] = a_0 \in \mathbb{N}^d$, $[b] = b_0 \in \mathbb{N}^d$, and $[f](x, y) = F_0 + F_1 x + F_2 y$ ($F_0 \in \mathbb{N}^{d \times 1}$, $F_1, F_2 \in \mathbb{N}^{d \times d}$). Then:
$$[f(x, x)]_M = F_0 + (F_1 + F_2) x, \qquad [f(a, b)]_M = F_0 + F_1 a_0 + F_2 b_0.$$
Hence the constant vector of $[f(x, x)]_M - [f(a, b)]_M$ is
$$\Delta_0 = F_0 - (F_0 + F_1 a_0 + F_2 b_0) = -(F_1 a_0 + F_2 b_0).$$
Since all entries of $F_1, F_2, a_0, b_0$ are nonnegative, $(F_1 a_0 + F_2 b_0)_1 \ge 0$, so $(\Delta_0)_1 \le 0$. This contradicts strict compatibility $\Delta_0 > 0$ (which requires $(\Delta_0)_1 \ge 1$). $\square$

*(Equivalently, even without invoking coefficient-wise comparison, evaluating $[f(x, x)]_M > [f(a, b)]_M$ at $x = 0 \in \mathbb{N}^d$ yields the identical contradiction.)*

---

## 3. Theorem 2 (Robustness Against Extensions)

**Theorem 2.** Termination of $\mathcal{R}_0 = \{ f(x, x) \to f(a, b) \}$ cannot be proved by any of the following methods (for any dimension $d \ge 1$ or degree $m \ge 0$):
1. **Standard matrix interpretations over any translated orthant $v_0 + \mathbb{N}^d$ ($v_0 \in \mathbb{N}^d$):** Because $[a], [b] \in v_0 + \mathbb{N}^d$, we have $v_0 - [a] \le 0$ and $v_0 - [b] \le 0$ entrywise. Since $F_1, F_2 \ge 0$, evaluating at $x = v_0 \in v_0 + \mathbb{N}^d$ yields
   $$[f(v_0, v_0)] - [f(a, b)] = F_1(v_0 - [a]) + F_2(v_0 - [b]) \le 0$$
   entrywise, contradicting strict compatibility $([f(v_0, v_0)] - [f(a, b)])_1 \ge 1$.
2. **Relative termination / iterative rule removal by standard matrix interpretations:** $\mathcal{R}_0$ consists of a single rule, so removing any rule requires strict compatibility with $f(x, x) \to f(a, b)$, ruled out by Theorem 1(b).
3. **Basic dependency pairs (Waldmann §7) + usable rules + arbitrary argument filterings + standard matrix interpretations:** We have $\mathrm{Def}(\mathcal{R}_0) = \{f\}$ and $\mathrm{DP}(\mathcal{R}_0) = \{ f^\#(x, x) \to f^\#(a, b) \}$ (with usable rules $\mathrm{UR} = \emptyset$). Basic DP termination requires a reduction pair $(>, \ge)$ with $f^\#(x, x) > f^\#(a, b)$. Let $\pi$ be any argument filtering on $\Sigma_0 \cup \{f^\#\}$ (note that $a, b$ are $0$-ary, so $\pi(a) = a$, $\pi(b) = b$, and $f$ does not occur in $\mathrm{DP}(\mathcal{R}_0)$). Exhaustively, the six possible values of $\pi(f^\#)$ produce:
   - $\pi(f^\#) = [1, 2]$: $f^\#(x, x) \to f^\#(a, b)$ — ruled out by Theorem 1(b) (with $f^\#$ in place of $f$, $F_1, F_2 \in \mathbb{N}^{1 \times d}$ for target $\mathbb{N}^1$, sort $O^2 \to \#$; or any $d \ge 1$ in the untyped setting).
   - $\pi(f^\#) = [1]$ (resp. $[2]$): $f^\#(x) \to f^\#(a)$ (resp. $f^\#(x) \to f^\#(b)$) — at $x = 0$, $F_0 \le F_0 + F_1 a_0$ (resp. $F_0 + F_1 b_0$), contradicting $>$.
   - $\pi(f^\#) = 1$ (resp. $2$): $x \to a$ (resp. $x \to b$) — at $x = 0$, $0 \le a_0$ (resp. $0 \le b_0$), contradicting $>$.
   - $\pi(f^\#) = []$: $f^\# \to f^\#$ — $F_0 \ngtr F_0$, contradicting $>$.
   (The same argument works for any translated orthant $v_0 + \mathbb{N}^d$.)
4. **Nonnegative polynomial interpretations over $\mathbb{N}$ (or $v_0 + \mathbb{N}$) of any degree:** Any polynomial $P(x_1, x_2) = \sum c_{i,j} x_1^i x_2^j$ with $c_{i,j} \in \mathbb{N}$ is nondecreasing in both arguments on $\mathbb{N}^2$. Since $[a], [b] \ge v_0$, evaluating at $x = v_0$ gives $P(v_0, v_0) \le P([a], [b])$, contradicting $P(v_0, v_0) > P([a], [b])$.
5. **Arctic matrix interpretations over $(\mathbb{N} \cup \{-\infty\})^d$ ($d \ge 1$):** Here addition is $\oplus = \max$ (identity $-\infty$) and multiplication is $\odot = +$ (identity $0$, absorbing $-\infty$). The weak order is pointwise $\ge$ (with $n > -\infty$ for all $n \in \mathbb{N}$) and the well-founded strict order $u >_{\mathrm{arc}} v$ compares the first coordinate by $\gg$ (either $u_1 >_{\mathbb{N}} v_1$, or $u_1 \in \mathbb{N}$ and $v_1 = -\infty$; in either case $v_1 \ge u_1$ implies $\neg(u_1 \gg v_1)$). For $[f(x, x)] = F_0 \oplus (F_1 \oplus F_2) \odot x$ and $[f(a, b)] = F_0 \oplus F_1 \odot a_0 \oplus F_2 \odot b_0$:
   - Over $(\mathbb{N} \cup \{-\infty\})^d$, evaluating at $x = (-\infty, \dots, -\infty)^\top$ gives $[f(x, x)]_1 = (F_0)_1 \le \max\bigl((F_0)_1,\, (F_1 \odot a_0)_1,\, (F_2 \odot b_0)_1\bigr) = [f(a, b)]_1$.
   - Over the restricted domain $\mathbb{N} \times (\mathbb{N} \cup \{-\infty\})^{d-1}$ (with $a_0, b_0$ in that domain), evaluating at $x = (0, -\infty, \dots, -\infty)^\top$ gives $a_0 \ge x$ and $b_0 \ge x$ componentwise, so by monotonicity of arctic matrix multiplication, $[f(x, x)]_1 \le [f(a, b)]_1$.
   In both cases $\neg([f(x, x)]_1 \gg [f(a, b)]_1)$, contradicting $[f(x, x)] >_{\mathrm{arc}} [f(a, b)]$. $\square$

---

## 4. Theorem 3 (Defeating $k$-Step Iterated Root-Labeling)

For every integer $k \ge 0$, define the one-rule TRS over $\Sigma_k = \{(0, 0), (1, 0), (s, 1), (f, 2)\}$:
$$\mathcal{R}_k := \{\, f(x, x) \to f(s^k(0), s^k(1)) \,\}.$$

Recall 1-step **root-labeling** $\mathrm{rlab}$ (Sternagel & Middeldorp, *RTA 2008*, LNCS 5117:336–350): for a signature $\Sigma$, it is the semantic labeling induced by the algebra $\mathcal{A}_\Sigma$ with carrier $\Sigma$ and interpretation $\llbracket g \rrbracket(r_1, \dots, r_m) = g$ (returning the root symbol). Each symbol $g$ of arity $m$ is replaced by $g_{r_1, \dots, r_m}$ for $(r_1, \dots, r_m) \in \Sigma^m$, and for each rule $l \to r$ and assignment $\alpha : \mathrm{Var}(l) \to \Sigma$, $\mathrm{rlab}(\mathcal{R})$ includes $\mathrm{lab}_\alpha(l) \to \mathrm{lab}_\alpha(r)$.

**Theorem 3.** For every $k \ge 0$:
1. $\mathcal{R}_k$ is certified terminating (with linear derivational complexity $\mathrm{dc}_{\mathcal{R}_k}(m) \le 2m$) by the polyhedral interpretation $A_k$ extending $A_0$ (with $0, 1$ replacing $a, b$) by $[s](x) := I_2 x + (0, 0)^\top$ and $W_s := (1)$ (same $d = 2, c = 1, C, B, n, W_f, U_1$ as in Theorem 1).
2. For every $0 \le j \le k$, the $j$-th iterated root-labeling $\mathrm{rlab}^j(\mathcal{R}_k)$ contains a rule of the form
   $$f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$$
   with $u_j, v_j$ ground terms (and if $j < k$, $\mathrm{root}(u_j) = \mathrm{root}(v_j)$). Consequently, $\mathrm{rlab}^j(\mathcal{R}_k)$ cannot be proved terminating by standard matrix interpretations (nor any of the extensions in Theorem 2: translated orthants, relative termination, basic DP + usable rules + arbitrary argument filterings, nonnegative polynomials, or arctic matrix interpretations).

*Proof.*
1. For $s$, $(I_2)_{1,1} = 1 > 0$, $I_2$ is upper triangular with diagonal $(1, 1) \in \{0,1\}^2$, $C I_2 = C = W_s C$, and $C \cdot 0 + B = B = W_s B$. Since $[s^k(0)] = [0] = (1, 0)^\top$ and $[s^k(1)] = [1] = (0, 1)^\top$, the rule interpretation and certificate $U_1 = (2, 0)^\top$ are identical to Theorem 1(a). Moreover, $[s]$ preserves both coordinates, so the uniform invariant $([t])_1 + 2([t])_2 \le 2|t|$ and $([t])_2 \ge 0$ holds verbatim (for $t = s(u)$, $([t])_1 + 2([t])_2 = u_1 + 2u_2 \le 2|u| < 2|t|$ and $([t])_2 = u_2 \ge 0$), giving $([t])_1 \le 2|t|$ and $\mathrm{dc}_{\mathcal{R}_k}(m) \le 2m$.
2. We prove by induction on $j \in \{0, \dots, k\}$ that $\mathrm{rlab}^j(\mathcal{R}_k)$ contains a rule $f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$ where $u_j, v_j$ are ground terms of the form
   $$u_j = g_1(g_2(\cdots g_{k-j}(u'_j)\cdots)), \qquad v_j = g_1(g_2(\cdots g_{k-j}(v'_j)\cdots))$$
   sharing the same top $k - j$ unary symbols $g_1, \dots, g_{k-j}$ (with $u'_j, v'_j$ ground).
   - *Base case $j = 0$:* $f^{(0)} = f$, $u_0 = s^k(0)$, $v_0 = s^k(1)$, sharing the top $k$ unary symbols $s, \dots, s$.
   - *Step $j \to j + 1$ ($j < k$):* Since $k - j \ge 1$, both $u_j$ and $v_j$ have root symbol $g_1$. Choose the assignment $\alpha_j(x) := g_1$ in $\mathrm{rlab}$ applied to $\mathrm{rlab}^j(\mathcal{R}_k)$. Then $\mathrm{lab}_{\alpha_j}(f^{(j)}(x, x)) = f^{(j)}_{g_1, g_1}(x, x)$ and $\mathrm{lab}_{\alpha_j}(f^{(j)}(u_j, v_j)) = f^{(j)}_{g_1, g_1}(u_{j+1}, v_{j+1})$ where $u_{j+1} = \mathrm{lab}_{\alpha_j}(u_j)$ and $v_{j+1} = \mathrm{lab}_{\alpha_j}(v_j)$ are ground. For each $1 \le i \le k - j - 1$, the $i$-th unary symbol $g_i$ in both $u_j$ and $v_j$ has immediate child rooted at $g_{i+1}$, so both receive the same new symbol $(g_i)_{g_{i+1}}$. Thus $u_{j+1}, v_{j+1}$ share their top $k - (j+1)$ unary symbols, completing the induction.

   Finally, the rule $f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$ has $u_j, v_j$ ground (so $[u_j], [v_j] \in \mathbb{N}^d$ are constant vectors, and under any argument filtering $\pi$, $\pi(u_j)$ and $\pi(v_j)$ remain ground — even if $\pi$ erases or collapses unary symbols inside $u_j, v_j$). Hence the exact same arguments as Theorems 1(b) and 2 rule out every standard matrix interpretation, translated orthant, relative rule removal (because $f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$ itself can never be strictly decreased by any standard matrix interpretation at any stage, even if other rules of $\mathrm{rlab}^j(\mathcal{R}_k)$ are removed first), basic DP + usable rules + arbitrary argument filtering, nonnegative polynomial interpretation, and arctic matrix interpretation. $\square$

---

## 5. Honest Scope Note

1. **Ground semantics:** For any polyhedral interpretation $A$, every ground term $t \in \mathcal{T}(\Sigma)$ satisfies $[t]_A \in D_A \cap \mathbb{N}^d$ (note Def. 3 allows $D_A \subseteq \mathbb{Q}^d$ in general), so the underlying matrix interpretation of $A$ is automatically compatible on ground terms ($t \to t' \implies [t]_A > [t']_A$). The separation proved here is strictly between Waldmann's *polyhedral* matrix method (Defs. 3, 9, 13, Thm. 18) and the *standard* matrix method (Waldmann §2, universal over $\mathbb{N}^d$) together with the extensions in Theorems 2–3.
2. **SCC pruning and $(k+1)$-step root-labeling:** For $\mathcal{R}_0$ (and each $\mathcal{R}_k$), the ground terms $u_j \ne v_j$ are distinct normal forms, so the single DP pair $f^{(j)\#}(x, x) \to f^{(j)\#}(u_j, v_j)$ has no self-edge in the dependency graph and is eliminated immediately by SCC decomposition (and $(k+1)$-step root-labeling assigns distinct roots to $u_k, v_k$ in $\mathcal{R}_k$). This proof does **not** claim to separate polyhedral interpretations from SCC-pruned DP or from arbitrary external termination methods.

---

## 6. Verification

Run `.venv/bin/python -B -W error -u targets/waldmann-rta2015.318-polyhedral-beats-matrix/verify.py`.
It uses exact integer arithmetic only (zero floats, zero divisions) and verifies:
- Waldmann Defs. 9 & 13 certificates, monotonicity, upper-triangular `{0,1}`-diagonal property, and Thm. 27 $\sup$-closedness for $A_0$ on $\mathcal{R}_0$ and $A_k$ on $\mathcal{R}_k$ ($k = 0, \dots, 5$);
- exhaustive ground term evaluation ($[t] \in D_A$, $([t])_1 \le 2|t|$, $([t])_2 \in \{0,1\}$, and $[t] > [t']$ on all ground steps $t \to_{\mathcal{R}_0} t'$);
- explicit computation of iterated root-labeling $\mathrm{rlab}^j(\mathcal{R}_k)$ for $0 \le j \le k \le 4$, confirming the surviving diagonal rule $f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$ with ground $u_j, v_j$ (and confirming separation at $j = k + 1$);
- all $6$ argument filterings of $f^\#$ on $\mathrm{DP}(\mathcal{R}_0)$.
