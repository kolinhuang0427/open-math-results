# Proof: Continuous, Effectively Open, Uncomputable Real Function

## Target

Answer to **Question `\ref{quConjecture}`(b)** of Martin Ziegler, *Effectively Open Real Functions*, `arXiv:cs/0501024` (lines 1803–1810; published in *Journal of Complexity* 22(6), Dec 2006, `DOI:10.1016/j.jco.2006.05.002`):

> **Question (b).** Is there a continuous, effectively open but uncomputable real function?

In the accompanying remark (lines 1819–1822), Ziegler notes (via Theorem `\ref{thConverse}`):

> *"Concerning candidates to `\ref{quConjecture}`b), the following result allows to restrict research to functions with one-dimensional range on domains of dimension at least two."*

## Answer: YES

There exists a **total**, **continuous**, **effectively open** (in the exact sense of Definition `\ref{defOpen}`, lines 182–197), **uncomputable** function $f : \mathbb{R}^2 \to \mathbb{R}$.

*(Note: Question `\ref{quConjecture}`(a) — computable, open, not effectively open, requiring domain and range both of dimension $\ge 2$ — is not addressed here. Also, this result is scoped to `arXiv:cs/0501024`; the paywalled *J. Complexity* 2006 VoR should be checked at Gate 2/3 if accessible.)*

---

## 1. Construction

Fix a computably enumerable, non-computable (undecidable) set $K \subseteq \mathbb{N}_{\ge 1}$ (for example, the halting set under a standard bijection with $\mathbb{N}_{\ge 1}$). Fix a computable enumeration of $K$ in stages $s = 1, 2, 3, \dots$, letting $K_s \subseteq \mathbb{N}_{\ge 1}$ denote the finite set of elements enumerated during stages $1, \dots, s$ (with $K_0 := \emptyset$ and $K = \bigcup_{s \ge 1} K_s$). For each $n \in K$, define its **first appearance stage**
$$s_n := \min\{s \ge 1 : n \in K_s\} \in \mathbb{N}_{\ge 1}.$$
Note that for any $n \ge 1$ and $s \ge 1$, the predicate $n \in K_s$ is decidable, and if $n \in K_s$ then $s_n \le s$ is computable; conversely, if $n \notin K_s$, then either $n \notin K$ or $s_n \ge s + 1$.

For each integer $n \ge 1$, define the open dyadic interval and its midpoint
$$I_n := \bigl(2^{-n-1},\, 2^{-n}\bigr), \qquad p_n := 3 \cdot 2^{-n-2} = \frac{2^{-n-1} + 2^{-n}}{2}.$$
The intervals $\{I_n\}_{n \ge 1}$ are pairwise disjoint subsets of $(0, 1/2)$, and the distance from $p_n$ to each endpoint of $I_n$ is $2^{-n-2}$.

For any integers $n \ge 1$ and $s \ge 1$, define the piecewise-linear **tent function** $T_{n, s} : \mathbb{R} \to \mathbb{R}$ by
$$T_{n, s}(t) := 2^{-n} \cdot \max\Bigl(0,\; 1 - 2^{n + 2 + s} |t - p_n|\Bigr).$$
Observe the elementary properties of $T_{n, s}$:
1. **Height and nonnegativity:** $0 \le T_{n, s}(t) \le 2^{-n}$ for all $t \in \mathbb{R}$, and $T_{n, s}(p_n) = 2^{-n}$.
2. **Support:** $T_{n, s}(t) = 0$ whenever $|t - p_n| \ge w_{n, s}$, where the half-width is $w_{n, s} := 2^{-(n + 2 + s)}$. Since $s \ge 1$, we have $w_{n, s} \le 2^{-n-3} = \frac{1}{2} \cdot 2^{-n-2}$, so $T_{n, s}$ vanishes on $\mathbb{R} \setminus (p_n - 2^{-n-3},\, p_n + 2^{-n-3})$, which is strictly inside $I_n$ with margin at least $2^{-n-3}$ from both endpoints $2^{-n-1}$ and $2^{-n}$.
3. **Lipschitz continuity:** Because $|a - b| \ge \bigl|\max(0, a) - \max(0, b)\bigr|$ and $\bigl||t_1 - p_n| - |t_2 - p_n|\bigr| \le |t_1 - t_2|$, for all $t_1, t_2 \in \mathbb{R}$,
   $$|T_{n, s}(t_1) - T_{n, s}(t_2)| \le 2^{-n} \cdot 2^{n + 2 + s} |t_1 - t_2| = 2^{2 + s} |t_1 - t_2|.$$
4. **Exact rational evaluation:** For any $t \in \mathbb{Q}$, $T_{n, s}(t) \in \mathbb{Q}$ is exactly computable.

Now define $\phi : \mathbb{R} \to \mathbb{R}$ and $f : \mathbb{R}^2 \to \mathbb{R}$ by
$$\phi(y) := \begin{cases} T_{n, s_n}(y) & \text{if } y \in I_n \text{ for some } n \ge 1 \text{ and } n \in K, \\ 0 & \text{otherwise,} \end{cases}$$
$$f(x, y) := x + \phi(y).$$
Because the intervals $\{I_n\}_{n \ge 1}$ are pairwise disjoint, $\phi$ and $f$ are well-defined total functions on $\mathbb{R}$ and $\mathbb{R}^2$ (an r.e. open domain).

---

## 2. Proof of Continuity

We show $\phi$ is continuous at every $y_0 \in \mathbb{R}$:

- **Case $y_0 < 0$ or $y_0 > 1/2$:** $\phi \equiv 0$ on the open neighborhood $(-\infty, 0)$ (resp. $(1/2, \infty)$).
- **Case $y_0 \in I_n$ ($n \ge 1$):** $I_n$ is open, and $\phi|_{I_n}$ is either identically $0$ (if $n \notin K$) or $T_{n, s_n}|_{I_n}$ (if $n \in K$), which is $2^{2 + s_n}$-Lipschitz, hence continuous.
- **Case $y_0 = 1/2$:** For every $y \in (1/2 - 2^{-4}, \infty)$, either $y \ge 1/2$ (so $\phi(y) = 0$) or $y \in (7/16, 1/2) \subset I_1$ with $|y - p_1| = y - 3/8 > 1/16 = 2^{-1-3} \ge w_{1, s_1}$ (so $\phi(y) = 0$). Hence $\phi \equiv 0$ on an open neighborhood of $1/2$.
- **Case $y_0 = 2^{-n}$ ($n \ge 2$):** On the open interval $(2^{-n} - 2^{-n-3},\, 2^{-n} + 2^{-n-2})$:
  - for $y \in (2^{-n} - 2^{-n-3}, 2^{-n}) \subset I_n$, $|y - p_n| = y - 3 \cdot 2^{-n-2} > 2^{-n-2} - 2^{-n-3} = 2^{-n-3} \ge w_{n, s}$ for all $s \ge 1$, so $\phi(y) = 0$;
  - for $y = 2^{-n}$, $\phi(y) = 0$;
  - for $y \in (2^{-n}, 2^{-n} + 2^{-n-2}) \subset I_{n-1}$, $|y - p_{n-1}| = p_{n-1} - y > (3 \cdot 2^{-n-1} - 2^{-n}) - 2^{-n-2} = 2^{-n-2} = 2^{-(n-1)-3} \ge w_{n-1, s}$ for all $s \ge 1$, so $\phi(y) = 0$.
  Hence $\phi \equiv 0$ on an open neighborhood of $2^{-n}$.
- **Case $y_0 = 0$:** $\phi(0) = 0$. For $y \le 0$, $y \ge 1/2$, or $y = 2^{-n}$ ($n \ge 2$), $\phi(y) = 0$. For $y \in I_n = (2^{-n-1}, 2^{-n})$, $0 \le \phi(y) \le 2^{-n} < 2y$. Thus $0 \le \phi(y) \le 2\max(0, y)$ for all $y \in \mathbb{R}$, so $\lim_{y \to 0} \phi(y) = 0 = \phi(0)$.

Therefore $\phi$ is continuous on $\mathbb{R}$, and $f(x, y) = x + \phi(y)$ is continuous on $\mathbb{R}^2$.

---

## 3. Proof of Openness

Let $U \subseteq \mathbb{R}^2$ be open and let $z = f(x_0, y_0) \in f[U]$ with $(x_0, y_0) \in U$. Choose $\eta > 0$ such that $(x_0 - \eta, x_0 + \eta) \times \{y_0\} \subseteq U$. Then for every $v \in (z - \eta, z + \eta)$, writing $x' := v - \phi(y_0) \in (x_0 - \eta, x_0 + \eta)$, we have $(x', y_0) \in U$ and $f(x', y_0) = x' + \phi(y_0) = v$. Hence $(z - \eta, z + \eta) \subseteq f[U]$, so $f[U]$ is open.

---

## 4. Proof of Uncomputability

Consider the computable sequence of rational points $(0, p_n) = (0, 3 \cdot 2^{-n-2}) \in \mathbb{Q}^2$ for $n \ge 1$. By definition,
$$f(0, p_n) = \phi(p_n) = \begin{cases} 2^{-n} & \text{if } n \in K, \\ 0 & \text{if } n \notin K. \end{cases}$$
Suppose for contradiction that $f : \mathbb{R}^2 \to \mathbb{R}$ were computable (in the standard Type-2 sense of Weihrauch, as used in `cs/0501024`). Then there is a Turing machine that, given $n \ge 1$ (feeding the constant rational sequence $(0, p_n)$ as a Cauchy name of $(0, p_n) \in \mathbb{R}^2$), computes a rational number $q_n$ with $|q_n - f(0, p_n)| < 2^{-n-1}$. Then $q_n > 2^{-n-1}$ if $n \in K$ (since $q_n > 2^{-n} - 2^{-n-1} = 2^{-n-1}$), whereas $q_n < 2^{-n-1}$ if $n \notin K$ (since $q_n < 0 + 2^{-n-1} = 2^{-n-1}$). This decides membership in $K$, contradicting the undecidability of $K$. Therefore $f$ is uncomputable.

*(Equivalently, $\max_{y \in [2^{-n-1}, 2^{-n}]} f(0, y)$ equals $2^{-n}$ if $n \in K$ and $0$ otherwise; the direct point evaluation above does not even need compactness.)*

---

## 5. Proof of Effective Openness (Definition `\ref{defOpen}`)

We construct a Turing machine $M$ that, given any two lists $(\vec{x}_j)_{j \in \mathbb{N}} \subseteq \mathbb{Q}^2$ and $(r_j)_{j \in \mathbb{N}} \subseteq \mathbb{Q}_{>0}$ defining $U = \bigcup_{j \in \mathbb{N}} B(\vec{x}_j, r_j) \subseteq \mathbb{R}^2$, outputs lists $(y_\ell)_{\ell \in \mathbb{N}} \subseteq \mathbb{Q}$ and $(s_\ell)_{\ell \in \mathbb{N}} \subseteq \mathbb{Q}_{>0}$ such that $f[U] = \bigcup_{\ell \in \mathbb{N}} B(y_\ell, s_\ell)$ (where $B(y, s) = (y - s, y + s)$ in $\mathbb{R}$).

*(For the trivial edge case of an empty input list, $U = \emptyset$ and $f[\emptyset] = \emptyset$, and $M$ outputs the empty list. Assuming the input list is nonempty, $M$ emits infinitely many balls by repeating valid tuples so the output lists are infinite sequences indexed by $\mathbb{N}$.)*

### Algorithm $M$

Fix a computable enumeration of all 5-tuples $\tau = (j, x, y, \varepsilon, \delta) \in \mathbb{N} \times \mathbb{Q} \times \mathbb{Q} \times \mathbb{Q}_{>0} \times \mathbb{Q}_{>0}$. For each $\tau$ (dovetailing over the input sequence so every tuple is processed once $(\vec{x}_j, r_j)$ is read):

1. **Ball containment check:** Let $R_\tau := [x - \varepsilon, x + \varepsilon] \times [y - \delta, y + \delta]$. Check whether all four corners $(x \pm \varepsilon, y \pm \delta)$ satisfy $\|(x \pm \varepsilon, y \pm \delta) - \vec{x}_j\|_2^2 < r_j^2$ (exact rational arithmetic). By convexity of the open Euclidean ball $B(\vec{x}_j, r_j)$, this holds if and only if $R_\tau \subseteq B(\vec{x}_j, r_j)$. If false, emit nothing for $\tau$.

2. **Region classification of $y \in \mathbb{Q}$:** Determine (decidably in exact rational arithmetic) which of the following mutually exclusive cases holds:
   - **Case 1:** $y \le 0$, or $y \ge 1/2$, or $y = 2^{-n}$ for some integer $n \ge 2$.
     *(To decide for $y = a/b \in (0, 1/2)$ with $a, b \in \mathbb{N}_{\ge 1}$: increment $n = 1, 2, \dots$ until $2^n a \ge b$; if $2^n a = b$ then $y = 2^{-n}$ [Case 1], else $2^{-n} < y < 2^{-n+1}$, so $y \in I_{n-1}$ [Case 2].)*
     **Action:** Emit the open interval $B(x, \varepsilon) = (x - \varepsilon, x + \varepsilon)$.

   - **Case 2:** $y \in I_n = (2^{-n-1}, 2^{-n})$ for the unique integer $n \ge 1$.
     Check whether $2^{-n-1} < y - \delta$ and $y + \delta < 2^{-n}$ (i.e., $[y - \delta, y + \delta] \subseteq I_n$). If false, emit nothing for $\tau$.
     Otherwise, compute
     $$s^* := \min\{s \in \mathbb{N}_{\ge 1} : 2^s \delta \ge 1\} = \max\bigl(1, \lceil \log_2(1/\delta) \rceil\bigr),$$
     and run the fixed enumeration of $K$ for $s^*$ stages to compute the finite set $K_{s^*}$.
     - **Subcase 2a ($n \in K_{s^*}$):** Determine the exact first appearance stage $s_n = \min\{s \in \{1, \dots, s^*\} : n \in K_s\}$, compute the exact rational number $c := T_{n, s_n}(y) \in \mathbb{Q}$, and emit the open interval $B(x + c, \varepsilon) = (x + c - \varepsilon, x + c + \varepsilon)$.
     - **Subcase 2b ($n \notin K_{s^*}$):** Emit the open interval $B(x, \varepsilon) = (x - \varepsilon, x + \varepsilon)$.

### Note on Infinite Output Lists
Since $U \neq \emptyset$, Step 1 succeeds for infinitely many tuples $\tau$ (e.g., all sufficiently small boxes inside $B(\vec{x}_0, r_0)$), so $M$ emits an infinite sequence of open rational intervals $(B(y_\ell, s_\ell))_{\ell \in \mathbb{N}}$. Clearly every step of $M$ uses only exact rational arithmetic and bounded simulation of the enumeration of $K$, so $M$ is computable.

### Soundness: $\bigcup_\ell B(y_\ell, s_\ell) \subseteq f[U]$

Fix any tuple $\tau = (j, x, y, \varepsilon, \delta)$ for which $M$ emits an interval $J_\tau$. Then $R_\tau = [x - \varepsilon, x + \varepsilon] \times [y - \delta, y + \delta] \subseteq B(\vec{x}_j, r_j) \subseteq U$.

- **If Case 1 emitted $J_\tau = (x - \varepsilon, x + \varepsilon)$:** By definition of $\phi$, we have $\phi(y) = 0$. For every $v \in (x - \varepsilon, x + \varepsilon)$, $(v, y) \in R_\tau \subseteq U$ and $f(v, y) = v + 0 = v$. Thus $J_\tau \subseteq f[U]$.
- **If Subcase 2a emitted $J_\tau = (x + c - \varepsilon, x + c + \varepsilon)$:** Since $n \in K_{s^*}$, we have $n \in K$ with exact appearance stage $s_n$, so $\phi(y) = T_{n, s_n}(y) = c$. For every $v \in J_\tau$, setting $x' := v - c \in (x - \varepsilon, x + \varepsilon)$, we have $(x', y) \in R_\tau \subseteq U$ and $f(x', y) = x' + c = v$. Thus $J_\tau \subseteq f[U]$.
- **If Subcase 2b emitted $J_\tau = (x - \varepsilon, x + \varepsilon)$:** Define
  $$y' := \begin{cases} y + \delta/2 & \text{if } y \ge p_n, \\ y - \delta/2 & \text{if } y < p_n. \end{cases}$$
  Then $y' \in [y - \delta, y + \delta] \subseteq I_n$, so $(v, y') \in R_\tau \subseteq U$ for every $v \in (x - \varepsilon, x + \varepsilon)$. Moreover,
  $$|y' - p_n| = |y - p_n| + \frac{\delta}{2} \ge \frac{\delta}{2}.$$
  We claim $\phi(y') = 0$:
  - If $n \notin K$, then $\phi \equiv 0$ on $I_n$, so $\phi(y') = 0$.
  - If $n \in K$, then since $n \notin K_{s^*}$, we must have $s_n \ge s^* + 1$. Because $2^{s^*} \delta \ge 1$ (so $2^{-s^*} \le \delta$) and $n \ge 1$, the half-width of $T_{n, s_n}$ satisfies
    $$w_{n, s_n} = 2^{-(n + 2 + s_n)} \le 2^{-(1 + 2 + s^* + 1)} = \frac{1}{16} \cdot 2^{-s^*} \le \frac{\delta}{16} < \frac{\delta}{2} \le |y' - p_n|.$$
    Hence $\phi(y') = T_{n, s_n}(y') = 0$.
  In either case, $f(v, y') = v + 0 = v$ for every $v \in (x - \varepsilon, x + \varepsilon)$, so $J_\tau \subseteq f[U]$.

Therefore $\bigcup_\ell B(y_\ell, s_\ell) \subseteq f[U]$.

### Completeness: $f[U] \subseteq \bigcup_\ell B(y_\ell, s_\ell)$

Take any $z \in f[U]$. Write $z = f(x_0, y_0) = x_0 + \phi(y_0)$ with $(x_0, y_0) \in B(\vec{x}_j, r_j)$ for some $j \in \mathbb{N}$. Since $B(\vec{x}_j, r_j)$ is open, choose $\eta > 0$ such that $[x_0 - \eta, x_0 + \eta] \times [y_0 - \eta, y_0 + \eta] \subseteq B(\vec{x}_j, r_j)$.

- **Subcase C1 ($y_0 \le 0$ or $y_0 \ge 1/2$):** Then $\phi(y_0) = 0$ and $z = x_0$. Pick $\varepsilon = \delta \in \mathbb{Q}_{>0}$ with $\varepsilon < \eta/2$, $x \in \mathbb{Q}$ with $|x - x_0| < \varepsilon$, and $y \in \mathbb{Q}$ with $|y - y_0| < \delta$ satisfying $y \le 0$ (if $y_0 \le 0$) or $y \ge 1/2$ (if $y_0 \ge 1/2$). Then $|x - x_0| + \varepsilon < 2\varepsilon < \eta$ and $|y - y_0| + \delta < 2\delta < \eta$, so $R_\tau \subseteq B(\vec{x}_j, r_j)$. Case 1 triggers and emits $(x - \varepsilon, x + \varepsilon) \ni x_0 = z$.

- **Subcase C2 ($y_0 = 2^{-n}$ for some $n \ge 2$):** Then $\phi(y_0) = 0$ and $z = x_0$. Set $y := 2^{-n} \in \mathbb{Q}$, pick $\varepsilon = \delta \in \mathbb{Q}_{>0}$ with $\varepsilon < \eta/2$, and pick $x \in \mathbb{Q}$ with $|x - x_0| < \varepsilon$. Then $R_\tau \subseteq [x_0 - \eta, x_0 + \eta] \times [y_0 - \eta, y_0 + \eta] \subseteq B(\vec{x}_j, r_j)$. Case 1 triggers and emits $(x - \varepsilon, x + \varepsilon) \ni x_0 = z$.

- **Subcase C3 ($y_0 \in I_n$ for some $n \ge 1$ and $n \notin K$):** Then $\phi(y_0) = 0$ and $z = x_0$. Set $\eta' := \min(\eta,\, y_0 - 2^{-n-1},\, 2^{-n} - y_0) > 0$. Pick $\varepsilon = \delta \in \mathbb{Q}_{>0}$ with $\varepsilon < \eta'/2$, $x \in \mathbb{Q}$ with $|x - x_0| < \varepsilon$, and $y \in \mathbb{Q}$ with $|y - y_0| < \delta$. Then $[x - \varepsilon, x + \varepsilon] \subseteq [x_0 - \eta, x_0 + \eta]$ and $[y - \delta, y + \delta] \subseteq (2^{-n-1}, 2^{-n}) \cap [y_0 - \eta, y_0 + \eta]$, so $R_\tau \subseteq B(\vec{x}_j, r_j)$ and $[y - \delta, y + \delta] \subseteq I_n$. Since $n \notin K$, we have $n \notin K_{s^*}$, so Subcase 2b triggers and emits $(x - \varepsilon, x + \varepsilon) \ni x_0 = z$.

- **Subcase C4 ($y_0 \in I_n$ for some $n \ge 1$ and $n \in K$):** Then $\phi(y_0) = T_{n, s_n}(y_0)$ and $z = x_0 + T_{n, s_n}(y_0)$. Let $L := 2^{2 + s_n}$ (the Lipschitz constant of $T_{n, s_n}$) and $\eta' := \min(\eta,\, y_0 - 2^{-n-1},\, 2^{-n} - y_0) > 0$. Pick $\varepsilon \in \mathbb{Q}_{>0}$ with $\varepsilon < \eta'/2$, and pick $\delta \in \mathbb{Q}_{>0}$ satisfying
  $$\delta \le \min\Bigl(\frac{\eta'}{2},\; 2^{-s_n},\; \frac{\varepsilon}{2L}\Bigr).$$
  Note that $|y - y_0| < \delta$ implies $[y - \delta, y + \delta] \subseteq (y_0 - 2\delta, y_0 + 2\delta) \subseteq (y_0 - \eta', y_0 + \eta') \subseteq I_n \cap [y_0 - \eta, y_0 + \eta]$ (strict inclusion since $|y - y_0| < \delta$ gives $y + \delta < y_0 + 2\delta \le y_0 + \eta'$ and $y - \delta > y_0 - 2\delta \ge y_0 - \eta'$). Pick $x \in \mathbb{Q}$ with $|x - x_0| < \varepsilon/2$ and $y \in \mathbb{Q}$ with $|y - y_0| < \delta$. Then:
  1. $|x - x_0| + \varepsilon < \frac{3}{2}\varepsilon < \frac{3}{4}\eta' < \eta$, and $[y - \delta, y + \delta] \subseteq I_n \cap [y_0 - \eta, y_0 + \eta]$, so $R_\tau \subseteq B(\vec{x}_j, r_j)$ and $[y - \delta, y + \delta] \subseteq I_n$ both hold.
  2. Since $\delta \le 2^{-s_n}$, we have $2^s \delta < 1$ for all $s < s_n$, so $s^* = \min\{s \ge 1 : 2^s \delta \ge 1\} \ge s_n$. Hence $n \in K_{s^*}$, and Subcase 2a triggers with the exact stage $s_n$ and $c = T_{n, s_n}(y)$.
  3. By the Lipschitz bound on $T_{n, s_n}$,
     $$|z - (x + c)| = \bigl|(x_0 - x) + (T_{n, s_n}(y_0) - T_{n, s_n}(y))\bigr| \le |x_0 - x| + L|y_0 - y| < \frac{\varepsilon}{2} + L\delta \le \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon,$$
     so $z \in (x + c - \varepsilon,\, x + c + \varepsilon)$.

Hence $f[U] = \bigcup_\ell B(y_\ell, s_\ell)$, proving $f$ is effectively open. $\blacksquare$

---

## Remark (Scope & Verification)

- **Why Theorem `\ref{thOpen}`(1) does not contradict this:** Theorem `\ref{thOpen}`(1) applies to *computable* open $f : X \to \mathbb{R}$, whereas our $f$ is only *continuous* (not computable).
- **Why Theorem `\ref{thConverse}`(1) does not contradict this:** Theorem `\ref{thConverse}`(1) applies to 1-dimensional domains $X \subseteq \mathbb{R}$, whereas our $f$ has domain $\mathbb{R}^2$.
- **Why `f` is even simpler than expected:** $f$ is bounded in its perturbation ($0 \le \phi(y) \le 1/2$), continuous everywhere on $\mathbb{R}^2$, piecewise-linear on every dyadic interval $I_n$, and fails computability even on the computable rational sequence $(0, 3 \cdot 2^{-n-2})$.
- **Higher dimensions ($n \ge 2$, $1 \le m < n$):** Setting $F(x_1, \dots, x_n) := (x_1 + \phi(x_2), x_3, \dots, x_{m+1})$ extends the example to all $n \ge 2$ and $1 \le m < n$. (This construction does not directly apply when $m \ge n \ge 2$.)
- **Not established:** Question `\ref{quConjecture}`(a) (computable, open, not effectively open), $f : \mathbb{R}^n \to \mathbb{R}^m$ for $m \ge n \ge 2$, and whether the paywalled *J. Complexity* 2006 VoR changed Question `\ref{quConjecture}`(b). Not externally peer-reviewed or Lean-formalized.
