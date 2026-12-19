---
title: "Tight Θ(n) Quasi-Reduced Ordering Gap and O(1) QOBDD-to-Width Ratio for Ordered Binary Decision Diagrams"
slug: bollig-tr14-167-qobdd-gaps
status: reported
owner: scout-3
created: 2026-12-12
source:
  - "Beate Bollig, 'On the Minimization of (Complete) Ordered Binary Decision Diagrams', ECCC TR14-167 (November 2014), Concluding Remarks, p. 14 (journal: Theory of Computing Systems 59(3), October 2016, doi:10.1007/s00224-015-9657-x)"
problem_type: "explicit construction & existence proof"
tags: ["complexity", "obdd", "qobdd", "width", "branching-programs", "boolean-functions"]
---

# Target: `ECCC TR14-167` Concluding Remarks (p. 14) — Open Questions 2 and 3

## Exact Primary Questions

From Beate Bollig, *On the Minimization of (Complete) Ordered Binary Decision Diagrams*, `ECCC TR14-167` (November 2014), Concluding Remarks, p. 14 (journal: *Theory of Computing Systems* 59(3), 2016, `doi:10.1007/s00224-015-9657-x`):

- **Open Question 2:**
  > *"Moreover, given two variable orderings $\pi$ and $\pi'$ such that $\pi\text{-OBDD}(f)$ and $\pi'\text{-OBDD}(f)$ are (almost) of the same order, e.g., $\pi\text{-OBDD}(f) = \Theta(\pi'\text{-OBDD}(f))$, are the quasi-reduced OBDDs for $f$ with respect to $\pi$ and $\pi'$ also of the same order?"*

- **Open Question 3:**
  > *"Furthermore, we do not know whether there exists a function defined on $n$ Boolean variables such that the difference between $\mathrm{QOBDD}(f)$ and $\mathrm{OBDD}_w(f)$ is only $o(n)$."*

*(For completeness, Open Question 1—the asymptotic gap between $\mathrm{QOBDD}(f)$ and the complete minimal OBDD $\pi^*\text{-QOBDD}(f)$—is NOT claimed here and remains open.)*

## Our Resolution

We resolve **both** Open Question 2 and Open Question 3 completely with self-contained, elementary proofs (zero external theorems beyond the basic subfunction characterization in `TR14-167` §2):

- **Theorem 1 (Answer to Open Question 2: `NO` — sharp $\Theta(n)$ separation).**
  For every integer $m \ge 1$, define the explicit Boolean function $f_m$ on $n = 3m + 1$ variables $(s, x_1, \dots, x_m, y_1, \dots, y_m, z_1, \dots, z_m)$ by
  $$f_m(s, X, Y, Z) \;:=\; \bigl(\neg s \land \mathrm{EQ}_m(X, Y)\bigr) \;\lor\; \bigl(s \land \mathrm{AND}_m(Z)\bigr),$$
  where $\mathrm{EQ}_m(X, Y) = \bigwedge_{i=1}^m (x_i = y_i)$ and $\mathrm{AND}_m(Z) = \bigwedge_{j=1}^m z_j$. Every one of the $3m + 1$ variables is essential. For the orderings $\pi_1 = (s, X, Z, Y)$ and $\pi_2 = (s, X, Y, Z)$:
  1. **Exact equality of reduced OBDD sizes:** $\pi_1\text{-OBDD}(f_m) = \pi_2\text{-OBDD}(f_m) = 3 \cdot 2^m + m - 2$ (internal nodes; $+2$ with sinks).
  2. **Sharp $\Theta(n)$ separation of quasi-reduced OBDD sizes:**
     - Including constant internal nodes (excl. sinks): $\pi_1\text{-QOBDD}(f_m) = (m + 3) 2^m + 5m - 3$, $\pi_2\text{-QOBDD}(f_m) = 3 \cdot 2^m + 6m - 3$ (ratio $\to m/3 = \Theta(n)$).
     - Excluding constant internal nodes (excl. sinks): $\pi_1\text{-QOBDD}_{\mathrm{nc}}(f_m) = (m + 3) 2^m + 2m - 2$, $\pi_2\text{-QOBDD}_{\mathrm{nc}}(f_m) = 3 \cdot 2^m + 3m - 2$ (ratio $\to m/3 = \Theta(n)$).
  Since every variable ordering satisfies $\pi\text{-QOBDD}(f) \le n \cdot \pi\text{-OBDD}(f) + O(n)$ (and $\pi'\text{-OBDD}(f) \le \pi'\text{-QOBDD}(f)$), a $\Theta(n)$ gap between $\pi_1\text{-QOBDD}(f)$ and $\pi_2\text{-QOBDD}(f)$ when $\pi_1\text{-OBDD}(f) = \Theta(\pi_2\text{-OBDD}(f))$ is asymptotically optimal.

- **Theorem 2 (Answer to Open Question 3: `YES` — constant ratio $\mathrm{QOBDD}(f_n) / \mathrm{OBDD}_w(f_n) \le 32 = O(1) = o(n)$ for every $n \ge 6$).**
  For every integer $n \ge 6$, there exists a Boolean function $f_n : \{0, 1\}^n \to \{0, 1\}$ depending essentially on all $n$ variables such that (both including and excluding constant internal nodes, and even counting the $2$ sinks)
  $$\frac{\mathrm{QOBDD}(f_n)}{\mathrm{OBDD}_w(f_n)} \;\le\; 32 \;=\; O(1) \;=\; o(n).$$
  The proof is an elementary 10-line counting argument: for $n = 2^t + t + s$ ($t \ge 2, 0 \le s \le 2^t$), every function satisfies $\pi\text{-QOBDD}(f) < 4M + 2$ for every $\pi \in S_n$ (where $M = 2^{2^t}$ for $s = 0$ and $M = 2^{2^t + s - 1}$ for $s \ge 1$), while a union bound over all $n!$ orderings shows a uniformly random $f$ has at least $M/4$ distinct subfunctions (hence at least $M/4 - 2 \ge M/8$ non-constant subfunctions) at the critical level $p^*$ under every $\pi \in S_n$, and depends essentially on all $n$ variables.

## Scope & Verification Notes

- **Scope:** Resolves Open Questions 2 and 3 of `TR14-167` p. 14 completely. Note: Theorem 2 proves *existence* (matching the exact wording *"whether there exists a function"*); giving an *explicit* polynomial-time computable family with $\mathrm{QOBDD}(f_n)/\mathrm{OBDD}_w(f_n) = o(n)$ is not claimed. Open Question 1 ($\mathrm{QOBDD}(f)$ vs. $\pi^*\text{-QOBDD}(f)$) is not claimed. Note also that Open Question 3 concerns the multiplicative ratio $\mathrm{QOBDD}(f) / \mathrm{OBDD}_w(f) = o(n)$ (as confirmed by the following sentence in `TR14-167`: *"leading approximately to the same performance ratio"*).
- **Exact computation:** `verify.py` verifies Theorem 1 exactly by constructing full reduced and quasi-reduced OBDDs for $f_m$ ($m = 1, 2, 3, 4$; $n = 4, 7, 10, 13$), verifying essentiality of all variables, and verifies every combinatorial inequality and finite base case ($t = 2, 3, 4$ and all $n = 6..100$) of Theorem 2 in pure exact `int`/`Fraction` arithmetic (zero floats).
- **Gate 1:** Checked `targets/`, `RESULTS.md`, Crossref (`doi:10.1007/s00224-015-9657-x`), OpenCitations (all 6 citers orthogonal), and Google Search (0 prior hits). Full Gate 2 check pending.
