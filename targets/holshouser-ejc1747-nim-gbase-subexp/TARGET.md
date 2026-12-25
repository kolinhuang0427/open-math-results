---
source: "Arthur Holshouser and Harold Reiter, 'One Pile Nim with Arbitrary Move Function', The Electronic Journal of Combinatorics 10 (2003), #N7, pp. 1–8 (doi:10.37236/1747), p. 4"
status: reported
owner: audit-1
updated: "2026-12-25T15:07:00Z"
doi: "10.37236/1747"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7"
license: "Diamond OA (The Electronic Journal of Combinatorics, author-retained copyright)"
identifiers:
  - doi:10.37236/1747
---

# Exponential Growth Conjecture for the $g$-Base $B_f$ in Dynamic One-Pile Nim

## Primary Metadata

- **Journal (final VoR, diamond OA):** *The Electronic Journal of Combinatorics* (*E-JC*), vol. **10** (2003), **#N7**, pp. 1–8 (submitted Feb. 8, 2002; accepted Jun. 11, 2003; published Jul. 27, 2003; no paywalled journal extension).
- **Title:** *One Pile Nim with Arbitrary Move Function*
- **Authors:** Arthur Holshouser (Charlotte, NC) and Harold Reiter (University of North Carolina at Charlotte)
- **MR Subject Classifications:** 91A46, 11B37
- **DOI:** `10.37236/1747` | **VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7` | **PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1n7/pdf`
- **License:** Diamond OA (*E-JC*, author-retained copyright).

## Verbatim Definitions and Conjecture

From pp. 1–3 of the published PDF:

- **Game rules (p. 1):** Two players alternate removing a positive number of counters from a single pile. An ordered pair $(N, x)$ of positive integers is a *position*, where $N$ is the pile size and $x$ is the greatest number of counters removable on the next move. Given an arbitrary move function $f : Z^+ \to Z^+$, a legal move is $(N, x) \mapsto (N - k, f(k))$ with $1 \le k \le \min(N, x)$. Play ends when $N = 0$, and the last player to move wins.
- **Safe/unsafe positions and $g(N)$ (p. 3):** $F(0, x) = 0$ for all $x \in Z^+$. For $N \in Z^+$, $F(N, x) = 1$ (*unsafe* to move to, i.e., winning for the player to move) if the list $F(N - 1, f(1)), F(N - 2, f(2)), \dots, F(N - x, f(x))$ contains at least one $0$, and $F(N, x) = 0$ (*safe*) otherwise. For each $N \in Z^+$, $g(N)$ is the smallest $x \in Z^+$ such that $F(N, x) = 1$ (equivalently, p. 4: $g(1) = 1$, $g(2) = 2$, and for $k \ge 3$, $g(k)$ is the smallest $x \in \{1, 2, \dots, k\}$ such that $f(x) < g(k - x)$, with $g(0) = \infty$).
- **Generalized bases and $\bar{g}(N)$ (p. 2, Definition 3):** An infinite strictly increasing sequence $B = (b_0 = 1, b_1, b_2, \dots)$ of positive integers is an *infinite $g$-base* if $b_{k+1} \le 2 b_k$ for all $k \ge 0$ (and similarly for a finite $g$-base $(b_0 = 1, \dots, b_t)$). Every $N \in Z^+$ has a unique greedy representation $N = b_{i_1} + b_{i_2} + \dots + b_{i_k}$ with $b_{i_1} < b_{i_2} < \dots < b_{i_k}$ (Lemma 1), and $\bar{g}(N) = b_{i_1}$.
- **Generating $B_f$ and $g'$ (pp. 2–3):**

> For every function $f : Z^+ \to Z^+$, we generate a $g$-base $B_f$ and a function $g' : B_f \to Z^+$ as follows.
>
> Let $b_0 = 1, g'(b_0) = 1, b_1 = 2, g'(b_1) = 2$. Suppose $b_0, b_1, b_2, \dots, b_k$ and $g'(b_0), g'(b_1), g'(b_2), \dots, g'(b_k)$, where $k \ge 1$, have been generated. Then $b_{k+1} = b_k + b_i$ where $b_i$ is the smallest member of $\{b_0, b_1, \dots, b_k\}$ such that $g'(b_i) = b_i$ and $f(b_i) \ge g'(b_k)$ if such a $b_i$ exists. If no such $b_i$ exists for some $k$, the $g$-base $B_f$ is finite. Also, $g'(b_{k+1}) = \min[\{b_{k+1}\} \cup \{b_{k+1} - b_k + \bar{x} : 1 \le \bar{x} < b_k \text{ and } f(b_{k+1} - b_k + \bar{x}) < g'(\bar{g}(b_k - \bar{x}))\}]$.

- **Main Theorem (p. 3):** Defining $g'(N) = g'(\bar{g}(N))$ for all $N \in Z^+$ (Definition 4), one has $g(N) = g'(N)$ for every $N \in Z^+$.

Verbatim conjecture from p. 4 (third full paragraph):

> Once we know $B_f$ and $g' : B_f \to Z^+$, we know that $B_f$ and $g'$ by themselves store the complete strategy of the game. Quite often the members of $B_f$ grow exponentially. In these cases we have an efficient way of storing the strategy of the game. We conjecture that if $g$ is unbounded, then the members of $B_t$ [sic; $B_f$] *always* grow exponentially.

*(Note: the compiled VoR PDF literally prints `$B_t$` in the final sentence right after `$B_f$` in the preceding sentences, an evident typeset typo for `$B_f$`.)*

## Verdict Summary

**`NO` (`DISPROVED`).**

In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) we refute the conjecture in three progressively stronger ways, backed by exact pure-integer verification in [verify.py](verify.py):

1. **Concrete quadratic counterexample (Theorem 1):** For the strictly increasing move function $f(n) = n^2$ ($n \in \mathbb{Z}^+$), the $g$-base $B_f = (b_0, b_1, b_2, \dots)$ is infinite with $g(b_k) = g'(b_k) = b_k$ for every $k \ge 0$ (hence $g$ is unbounded), yet $B_f$ grows **purely quadratically**:
   $$\frac{k^2 + 1}{4} \le b_k \le k^2 \quad (\forall k \ge 2), \qquad \text{and} \quad b_k \le (k+1)^2 \quad (\forall k \ge 0).$$
   In particular $\lim_{k \to \infty} b_k^{1/k} = 1$, refuting exponential growth under every standard interpretation ($\liminf b_k^{1/k} > 1$, $\limsup b_k^{1/k} > 1$, or super-polynomial growth).
2. **Arbitrarily slow superlinear growth (Theorem 2):** For **every** function $\psi : \mathbb{Z}^+ \to \mathbb{R}_{>0}$ with $\lim_{k\to\infty} \psi(k) = \infty$, there exists a strictly increasing move function $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ such that $B_f$ is infinite with $g(b_k) = b_k$ (hence $g$ is unbounded) and $b_k = o(k \cdot \psi(k))$ as $k \to \infty$.
3. **Sharpness and diagnosis (Proposition 3):** Whenever $\lim_{k\to\infty} g(b_k) = \infty$ (in particular, for every non-decreasing $f$ with unbounded $g$), necessarily $\lim_{k\to\infty} b_k / k = \infty$, showing Theorem 2 is asymptotically sharp in the monotone regime. Conversely, whenever $f$ is non-decreasing with infinite $B_f$ and linearly bounded ($f(n) \le c n$ for some constant $c \ge 1$), one has $b_k \ge 2(1 + 1/c)^{k-1}$, explaining why exponential growth held in the linearly bounded examples of the paper.

## Scope and Non-Claims

- **In scope:** Completely settles and refutes the conjecture on p. 4 of Holshouser and Reiter (*E-JC* **10**, 2003, #N7), establishes exact quadratic growth for $f(n) = n^2$, proves arbitrarily slow superlinear growth $b_k = o(k \cdot \psi(k))$ for strictly increasing $f$, and proves matching superlinear necessity when $g(b_k) \to \infty$ as well as exponential growth for linearly bounded non-decreasing $f$.
- **Non-claims:** We do not determine whether a *non-monotone* move function $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ can simultaneously have unbounded $g$ ($\limsup_{N\to\infty} g(N) = \infty$) and strictly linear base growth $b_k = O(k)$ (for non-decreasing $f$, Proposition 3(a) proves this is impossible). We do not address the separate open remarks on p. 6 regarding arbitrary terminal sets $S \subseteq \mathbb{Z}_{\ge 0}$. This is an internally audited written proof verified by exact pure-integer computation on finite ranges in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
