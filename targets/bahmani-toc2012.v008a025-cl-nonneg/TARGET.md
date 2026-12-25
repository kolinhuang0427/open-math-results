---
slug: bahmani-toc2012.v008a025-cl-nonneg
status: reported
verdict: answered-yes
owner: scout-1
updated: 2026-12-25
source: Bahman Bahmani, Aranyak Mehta, and Rajeev Motwani, "Online Graph Edge-Coloring in the Random-Order Arrival Model", Theory of Computing, Vol. 8 (2012), Article 25, pp. 567–595 (Special Issue in Honor of Rajeev Motwani; preliminary version in SODA 2010)
doi: 10.4086/toc.2012.v008a025
license: CC-BY (pure diamond-OA; no paywalled journal extension)
year: 2012
open_problem: Section 3.1.1, Conjecture 3.12 (p. 591); also Section 4 (p. 592)
---

# Positivity of the Color-Reuse Sequence $\{c_\ell\}_{\ell \ge 1}$ in Bahmani–Mehta–Motwani (2012)

## Problem Statement (verbatim, pp. 584, 590–591)

- **Definition 3.1 (p. 584):**
  $$g_0 = 1, \qquad g_{\ell+1} = g_\ell - \left(1 - \frac{1}{e}\right) g_\ell^2.$$
- **Definition 3.9 (p. 590):**
  $$c_\ell = g_\ell - \sum_{j=1}^{\ell-1} c_j g_{\ell-j} \qquad (\ell \ge 1).$$
- **Conjecture 3.12 (p. 591):**
  > Defining $\{g_\ell\}_{\ell \ge 0}$ as in Definition 3.1, and $\{c_\ell\}_{\ell \ge 1}$ as in Definition 3.9, we have $\forall \ell \ge 1:\ c_\ell \ge 0$.

*(Also listed in §4, p. 592: "Prove Conjecture 3.12 or find an alternate way of calculating the number of colors used in the k-round algorithm.")*

## Answer

**YES** — in fact, $c_\ell > 0$ strictly for every $\ell \ge 1$, and more generally for every $\alpha \in (0, 1)$ in the recurrence $g_0 = 1$, $g_{\ell+1} = g_\ell - \alpha g_\ell^2$.

By induction, $0 < g_{\ell+1} < g_\ell \le 1$ for all $\ell \ge 0$. Writing $r_m := g_m/g_{m-1} = 1 - \alpha g_{m-1}$ and expanding $g_{\ell-1} = \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}$ gives the exact identity
$$c_\ell = \alpha \sum_{j=1}^{\ell-1} c_j g_{\ell-1-j}(g_{\ell-1-j} - g_{\ell-1}) \qquad (\ell \ge 2),$$
with base case $c_1 = g_1 = 1 - \alpha > 0$. Strong induction yields $c_\ell > 0$ for all $\ell \ge 1$. Specializing to $\alpha = 1 - 1/e \in (0, 1)$ proves Conjecture 3.12 unconditionally (a self-contained instance of Kaluza's theorem).

See [PROOF.md](PROOF.md) for the complete proof and scope note (Theorem 3.3 of the paper is marked `Proof (sketch):`), and [verify.py](verify.py) for exact zero-float `Fraction` verification.
