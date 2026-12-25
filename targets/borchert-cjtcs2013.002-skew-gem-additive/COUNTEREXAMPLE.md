# Counterexample: A Skew $191$-Gem over $\mathbb{R}$ with $c_+ = 5 < 11/2 = \ell_{191}/2$

This refutes the conjecture in Borchert, McKenzie, and Reinhardt, *"Few Product Gates but Many Zeroes"*, *Chicago Journal of Theoretical Computer Science* 2013, Art. 2, p. 13:

> "We conjecture that $c_+ \ge \ell_d/2$ for a skew $d$-gem $c$ over $\mathbb{R}$."

## 1. Explicit Circuit Construction

We construct a skew arithmetic $\{+,-,\times\}$-circuit $c$ computing a monic degree-$191$ polynomial $f_c(t) \in \mathbb{Q}[t] \subset \mathbb{R}[t]$ with $191$ distinct real roots in $(-2, 2)$, using $c_\times = 11$ product gates and $c_+ = 5$ additive (subtraction-of-constant) gates. (In Section 2 below, rescaling $x = 2t$ yields an equivalent skew $191$-gem $c_{\mathbb{Z}}$ whose constants are all positive integers in $\mathbb{Z}$.)

Define the circuit $c$ on input $t$ and positive rational constants $3$ and $\frac{1}{256}$ as the following rooted DAG with $11$ product gates ($p_1, \dots, p_{11}$) and $5$ additive gates ($a_1, \dots, a_5$):

| Gate | Type | Operation | Degree |
| --- | --- | --- | ---: |
| $p_1$ | $\times$ | $t \times t$ | $2$ |
| $a_1$ | $-$ | $p_1 - 3$ | $2$ |
| $p_2$ | $\times$ | $a_1 \times t$ | $3$ |
| $p_3$ | $\times$ | $p_2 \times p_2$ | $6$ |
| $a_2$ | $-$ | $p_3 - 3$ | $6$ |
| $p_4$ | $\times$ | $a_2 \times p_2$ | $9$ |
| $p_5$ | $\times$ | $p_4 \times p_4$ | $18$ |
| $a_3$ | $-$ | $p_5 - 3$ | $18$ |
| $p_6$ | $\times$ | $a_3 \times p_4$ | $27$ |
| $p_7$ | $\times$ | $p_6 \times p_6$ | $54$ |
| $a_4$ | $-$ | $p_7 - 3$ | $54$ |
| $p_8$ | $\times$ | $a_4 \times p_6$ | $81$ |
| $p_9$ | $\times$ | $a_4 \times t$ | $55$ |
| $p_{10}$ | $\times$ | $p_9 \times p_9$ | $110$ |
| $a_5$ | $-$ | $p_{10} - \frac{1}{256}$ | $110$ |
| $p_{11}$ | $\times$ | $a_5 \times p_8$ | $191$ |

The root gate is $p_{11}$, computing
$$f_c(t) = a_5(t) \cdot a_4(t) \cdot p_6(t).$$

We check every condition of a skew $d$-gem over $\mathbb{R}$:
1. **Valid DAG with in-degree-2 gates:** Every product gate and additive gate has in-degree $2$; input gates are $t$, $3$, and $\frac{1}{256}$ (or $t$ and five distinct constant nodes if one forbids sharing the constant node $3$; in either convention $c_+$ counts only $\{+,-\}$ gates per Section 2, p. 5). Every non-root gate is used along a directed path to $p_{11}$.
2. **Skewness:** Each of the $5$ additive gates $a_1, a_2, a_3, a_4, a_5$ subtracts a constant in $\mathbb{R}$ from a polynomial (equivalently adds a negative real constant).
3. **Gate counts:** $c_\times = 11$ and $c_+ = 5$.
4. **Degree and leading coefficient:** Since every gate computes a monic polynomial and product degrees add, $\deg(f_c) = 110 + 54 + 27 = 191$ with leading coefficient $1$.

## 2. Equivalent All-Integer-Constant Circuit $c_{\mathbb{Z}}$

Substituting $t = x/2$ and multiplying by $2^{191}$ (the scaling symmetry of Proposition 3.1 generalized to arbitrary skew circuits: each gate of degree $d_v$ scales by $2^{d_v}$) gives a skew circuit $c_{\mathbb{Z}}$ with the exact same DAG topology, $c_\times = 11$, $c_+ = 5$, and **all additive constants in $\mathbb{Z}_{>0}$**:
- $a_1 = p_1 - 3 \cdot 2^2 = p_1 - 12$,
- $a_2 = p_3 - 3 \cdot 2^6 = p_3 - 192$,
- $a_3 = p_5 - 3 \cdot 2^{18} = p_5 - 786432$,
- $a_4 = p_7 - 3 \cdot 2^{54} = p_7 - 54043195528445952$,
- $a_5 = p_{10} - 2^{102} = p_{10} - 5070602400912917605986812821504$.

By structural induction on the DAG, for every gate $v$ of degree $d_v$, $f_{c_{\mathbb{Z}}, v}(2t) = 2^{d_v} f_{c, v}(t)$. Thus $f_{c_{\mathbb{Z}}}(2t) = 2^{191} f_c(t)$, so $f_{c_{\mathbb{Z}}}$ has degree $191$ and $191$ distinct real roots $\{2r : f_c(r) = 0\} \subset (-4, 4)$. (This identity is also checked symbolically in `verify.py`.) Hence the counterexample even works if skew $d$-gems over $\mathbb{R}$ are restricted to integer constants!

## 3. Proof that $\ell_{191} = 11$

- **Upper bound ($\ell_{191} \le 11$):** The increasing sequence
  $$(1, 2, 3, 6, 9, 18, 27, 54, 55, 81, 110, 191)$$
  is an addition chain of length $11$:
  $2=1+1$, $3=2+1$, $6=3+3$, $9=6+3$, $18=9+9$, $27=18+9$, $54=27+27$, $55=54+1$, $81=54+27$, $110=55+55$, $191=110+81$.
- **Lower bound ($\ell_{191} \ge 11$):** No addition chain of length $\le 10$ ends at $191$. This is proved by exhaustive depth-first search in `verify.py` using only the sound pruning rule that from a chain ending at $m$ with $r$ steps remaining, the maximum reachable value is at most $m \cdot 2^r$. (At $r = 1$, a chain of length $k$ reaching $191$ without reusing its penultimate element $m$ would contain a shorter chain of length $k-1$ reaching $191$, so checking $191 - m \in \text{chain}$ is exact when testing existence of a chain of length $\le 10$.) This also matches the standard value $\ell_{191} = 11$ (OEIS A003064: $191$ is the smallest integer with $\ell_d = 11$).

Therefore $c_\times = 11 = \ell_{191}$, confirming that $c$ (and $c_{\mathbb{Z}}$) is a skew $191$-gem over $\mathbb{R}$, while
$$c_+ = 5 < \frac{11}{2} = \frac{\ell_{191}}{2}.$$

## 4. Exact Proof that $f_c(t)$ Has $191$ Distinct Real Roots

### Intuition (Chebyshev identity)
By the triple-angle identity $2\cos(3\theta) = 2\cos(\theta)\bigl((2\cos\theta)^2 - 3\bigr)$ and induction on $k \ge 0$, writing $t = 2\cos\theta$ gives:
- $p_2(2\cos\theta) = 2\cos(3\theta)$,
- $p_4(2\cos\theta) = 2\cos(9\theta)$,
- $p_6(2\cos\theta) = 2\cos(27\theta)$,
- $a_4(2\cos\theta) = 4\cos^2(27\theta) - 3 = 2\cos(54\theta) - 1$,
- $p_9(2\cos\theta) = (2\cos(54\theta) - 1)(2\cos\theta)$,
- $a_5(2\cos\theta) = (2\cos(54\theta) - 1)^2 (2\cos\theta)^2 - \frac{1}{256}$.

The Chebyshev parameterization motivates the sample angles $\theta_j = \frac{j\pi}{162}$ ($0 \le j \le 162$):
- $p_6$ vanishes at $j \equiv 3 \pmod 6$ ($27$ points) and alternates sign at $j \in \{0, 6, 12, \dots, 162\}$ ($28$ points).
- $a_4$ vanishes at $j \equiv 1, 5 \pmod 6$ ($54$ points) and alternates sign at $j \in \{0, 3, 6, \dots, 162\}$ ($55$ points).
- $p_9 = a_4 \cdot t$ vanishes at $j \equiv 1, 5 \pmod 6$ and $j = 81$ ($55$ points). On the remaining points $j \equiv 0, 3 \pmod 6$ (plus $j = 80, 82$ flanking $j = 81$), $|p_9(2\cos\theta_j)|$ is bounded well above $1/16$: at $j = 80, 82$, $|2\cos(54\theta_j) - 1| = |2\cos(2\pi/3) - 1| = 2$ and $|2\cos(\theta_j)| = 2\sin(\pi/162) > 2 \cdot \frac{3}{162} = \frac{1}{27}$, so $p_9^2 > \frac{4}{729} > \frac{1}{256}$; at all other $j \equiv 0, 3 \pmod 6$ with $j \ne 81$, $|2\cos(54\theta_j) - 1| \ge 1$ and $|2\cos(\theta_j)| \ge 2\sin(\pi/54) > \frac{1}{9}$, so $p_9^2 > \frac{1}{81} > \frac{1}{256}$. Hence $a_5$ strictly alternates sign across the $111$ indices
  $$J_{111} = \{j \in \{0,\dots,162\} : j \bmod 6 \in \{0,1,3,5\}\} \cup \{80, 82\}.$$

### Fully rigorous elementary verification (zero trigonometry, zero floating point)
`verify.py` does **not** rely on any floating-point or trigonometric proof! Instead, it takes the explicit rational approximations $q_j = \frac{n_j}{10^5}$ (for $j \in J_{111}$, with $n_{162-j} = -n_j$ and $n_{81} = 0$, listed in full in `verify.py`) and checks by exact `Fraction` arithmetic:

1. **Strict ordering and sign alternation of $p_6$ (degree $27$):** On the $28$ strictly increasing rationals $q_{162} < q_{156} < \dots < q_0$, $p_6(q_j)$ is nonzero and strictly alternates sign ($27$ sign changes). By the Intermediate Value Theorem (IVT), $p_6$ has at least $27$ distinct real roots; since $\deg(p_6) = 27$, $p_6$ has **exactly $27$** distinct real roots (all in $(-2, 2)$).
2. **Strict ordering and sign alternation of $a_4$ (degree $54$):** On the $55$ strictly increasing rationals $q_{162} < q_{159} < \dots < q_0$, $a_4(q_j)$ is nonzero and strictly alternates sign ($54$ sign changes). By IVT, $a_4$ has **exactly $54$** distinct real roots (all in $(-2, 2)$).
3. **Strict ordering and sign alternation of $a_5$ (degree $110$):** On the $111$ strictly increasing rationals $\{q_j : j \in J_{111}\}$ ordered by decreasing $j$, $a_5(q_j)$ is nonzero and strictly alternates sign ($110$ sign changes). By IVT, $a_5$ has **exactly $110$** distinct real roots (all in $(-2, 2)$).
4. **Pairwise disjointness of root sets:**
   - $\mathcal{Z}(a_4) \cap \mathcal{Z}(p_6) = \emptyset$: Since $a_4(t) = p_6(t)^2 - 3$, any common root $r$ satisfies $0^2 - 3 = 0$, contradiction.
   - $\mathcal{Z}(a_5) \cap \mathcal{Z}(a_4) = \emptyset$: Since $a_5(t) = (a_4(t)\cdot t)^2 - \frac{1}{256}$, any common root $r$ satisfies $0^2 - \frac{1}{256} = 0$, contradiction.
   - $\mathcal{Z}(a_5) \cap \mathcal{Z}(p_6) = \emptyset$: If $p_6(r) = 0$ and $a_5(r) = 0$, then $a_4(r) = p_6(r)^2 - 3 = -3$, so $0 = a_5(r) = (-3r)^2 - \frac{1}{256} = 9r^2 - \frac{1}{256}$, giving $r^2 = \frac{1}{2304}$. In particular $r \ne 0$. Since $p_6$ is an odd polynomial, $p_6(t) = t \cdot g(t^2)$ for a unique degree-$13$ polynomial $g(y) \in \mathbb{Z}[y]$ (verified symbolically in `verify.py`). Then $p_6(r) = 0$ and $r \ne 0$ force $g(r^2) = g\!\left(\frac{1}{2304}\right) = 0$. Exact `Fraction` evaluation in `verify.py` verifies $g\!\left(\frac{1}{2304}\right) \ne 0$, contradiction!

Since $f_c = a_5 \cdot a_4 \cdot p_6$, its real root set is the disjoint union $\mathcal{Z}(a_5) \sqcup \mathcal{Z}(a_4) \sqcup \mathcal{Z}(p_6)$, so
$$|\mathcal{Z}(f_c)| = 110 + 54 + 27 = 191 = \deg(f_c).$$

## 5. Verification
Run:
```bash
python3 -W error targets/borchert-cjtcs2013.002-skew-gem-additive/verify.py
```
This runs in under 1 second with pure `int`/`Fraction` arithmetic (zero floating point, zero complex, zero `/` or `//`, AST self-audited) and prints `ALL_CHECKS_PASSED`.

## 6. Remark on the Construction Pattern
The circuit follows the $3^k$ Chebyshev chain ($1, 2, 3, 6, 9, 18, 27, 54, 81$ with $4$ additions and $8$ multiplications), then branches once off an already-computed factor $a_4$ (degree $54$) multiplied by $t$ (degree $1$) to obtain degree $55$ in $1$ multiplication and $0$ additions, squares and shifts it ($110$, $+1$ mult, $+1$ add), and multiplies by $81$ ($191$, $+1$ mult, $+0$ adds). This beats the threshold $c_+ \ge \ell_d/2$ precisely because $191 = 3^4 + 2(2\cdot 3^3 + 1)$ lies below $3^5 = 243$ yet requires $\ell_{191} = 11 > 10 = 2 \cdot 5$.
