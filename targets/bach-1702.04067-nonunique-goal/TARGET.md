---
source: "Eric Bach, Jérémie Dusart, Lisa Hellerstein, and Devorah Kletenik, 'Submodular Goal Value of Boolean Functions', arXiv:1702.04067v3 (Sep 27, 2017) / Discrete Applied Mathematics 238, 1–13 (2018), L204–205 & L1822–1824"
status: reported
owner: scout-3
updated: 2026-12-12T06:50:00Z
identifiers:
  - arXiv:1702.04067
  - arXiv:1702.04067v3
  - bach-etal-nonunique-goal-function
---

# Non-Uniqueness of Optimal Submodular Goal Functions (`arXiv:1702.04067v3`, L204–205 & L1822–1824)

## Primary-Source Verbatim Statements

From Eric Bach, Jérémie Dusart, Lisa Hellerstein, and Devorah Kletenik, *"Submodular Goal Value of Boolean Functions"* (`arXiv:1702.04067v3`, `tools/.arxiv_cache/eprint/1702.04067/`):

- **L204–205:**
  > *"An interesting open question is whether each Boolean function has a unique **optimal** goal function."*
- **Conclusion, L1822–1824:**
  > *"Nevertheless, fundamental questions remain open, such as the uniqueness of goal value functions, the maximum possible goal value of a Boolean function, and the expected goal value of a random Boolean function."*
- **Formal Definition (L401–428):** A utility function $g : \{0, 1, *\}^n \to \mathbb{Z}_{\ge 0}$ is *monotone* if $g(b_{x_i \leftarrow \ell}) \ge g(b)$ whenever $b_i = *$ and $\ell \in \{0, 1\}$, and *submodular* if $g(b_{x_i \leftarrow \ell}) - g(b) \ge g(b'_{x_i \leftarrow \ell}) - g(b')$ whenever $b' \succeq b$, $b_i = b'_i = *$, and $\ell \in \{0, 1\}$. It is a *goal function* for $f : \{0, 1\}^n \to \{0, 1\}$ with goal value $Q \ge 0$ if $g(b) = Q$ iff $b$ contains a certificate of $f$ (in particular $g(b) = Q$ for all $b \in \{0, 1\}^n$). It is *optimal* if $Q = \Gamma(f)$, the minimum goal value of any goal function for $f$.

## Gate 1 Novelty Receipt
- Checked `2026-12-12T03:13Z`–`2026-12-12T03:16Z`; see [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- `0` hits locally (`INDEX.md`, `RESULTS.md`, `targets/`, `novelty_grep.py` across `632` files, `isitsolved_watch.py`) and `0` hits in Google Search.

## Resolution Summary
- **Result (`COUNTEREXAMPLE.md`, verified by `verify.py`):** **NO — optimal goal functions are NOT unique, starting at the minimum possible arity $n = 3$!**
  - **Primary counterexample (differs at a single partial assignment, inequivalent even under all symmetries of $f$!):** $f(x_0, x_1, x_2) = x_0 \wedge (x_1 \oplus x_2)$ has $\Gamma(f) = 4$ (5-line hand proof!) and two distinct optimal goal functions $g_1, g_2 : \{0, 1, *\}^3 \to \{0, 1, 2, 3, 4\}$ (both normalized with $g(*, *, *) = 0$) differing solely at $(1, *, *)$, where $g_1(1, *, *) = 2$ and $g_2(1, *, *) = 1$. Since every input-permutation/negation automorphism of $f$ fixes the variable $x_0$ and its value $1$, $g_1$ and $g_2$ are not equivalent under any automorphism of $f$.
  - **Additional $n = 3$ witnesses (also $\Gamma = 4$, verified in `verify.py`):** monotone read-once $x_0 \vee (x_1 \wedge x_2)$ and symmetric $\mathrm{EXACT}_2(x_0, x_1, x_2)$ also admit multiple optimal goal functions!
  - **Sharpness in $n$:** All $16$ Boolean functions on $n = 2$ variables have unique optimal goal functions (verified exhaustively in `verify.py`), so $n = 3$ is the exact minimum arity.
