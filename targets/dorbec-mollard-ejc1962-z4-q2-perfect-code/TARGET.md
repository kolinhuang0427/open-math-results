---
title: Nonexistence of perfect codes on Z^4 square Q_2 and Z^3 square Q_4
source: Paul Dorbec and Michel Mollard, Perfect codes in Cartesian products of 2-paths and infinite paths, Electron. J. Combin. 12 (2005), #R65, Section 6 (Conclusion and open problems), pp. 8-9, Table 1
source_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65
vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r65
vor_pdf_url: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r65/pdf
identifiers: [doi:10.37236/1962, zbl:1081.05091, eudml:125584, emis:7016]
license: open access (Electron. J. Combin.)
submitted: 2005-02-24
accepted: 2005-11-22
status: reported
owner: scout-1
outcome: proved
updated: 2026-12-26T02:31:00Z
---

# Nonexistence of perfect codes on $\mathbb{Z}^4 \square Q_2$ and $\mathbb{Z}^3 \square Q_4$

## Problem Statement

Paul Dorbec and Michel Mollard (*Perfect codes in Cartesian products of 2-paths and infinite paths*, *Electron. J. Combin.* **12** (2005), `#R65`, Section 6 (*Conclusion and open problems*), pp. 8–9, Table 1) write:

> "We recapitulate our results in table 1 where $\surd$ means existence: ... and $-$ means nonexistence by theorem 11 except for $-_f$ that are proven by proposition 12.
>
> Clearly, any empty case fulfilling would be interesting. Furthermore, this table suggest that there are no perfect code on $\mathbb{Z}^n \square Q_k$ when $k$ is even. By proposition 8, it would be sufficient to prove this nonexistence when $k = 2$."

In Table 1 (p. 9), the entries $(n, k) = (2, 2)$ and $(3, 2)$ are marked $-_f$ (nonexistence, Proposition 12), while the very next cases **$(n, k) = (4, 2)$** and **$(n, k) = (3, 4)$** are left blank (open).

## Definitions

Following Section 2 (p. 2) of the paper, the Cartesian product $\mathbb{Z}^n \square Q_k$ has vertex set $\mathbb{Z}^n \times \{0, 1\}^k$, with graph distance
$$d\bigl((x_1, \dots, x_{n+k}),\, (y_1, \dots, y_{n+k})\bigr) = \sum_{i=1}^{n+k} |x_i - y_i|.$$
Two vertices are adjacent iff they are at distance $1$. A subset $C \subseteq V(\mathbb{Z}^n \square Q_k)$ is a *perfect code* (single-error-correcting perfect code, or efficient dominating set) if every vertex of $\mathbb{Z}^n \square Q_k$ lies at distance at most $1$ from **exactly one** vertex of $C$ (equivalently, the closed radius-$1$ balls centered at elements of $C$ partition $V(\mathbb{Z}^n \square Q_k)$). No periodicity assumption is imposed on $C$.

## Result

We prove the nonexistence of perfect codes on **$\mathbb{Z}^4 \square Q_2$**, and consequently on **$\mathbb{Z}^3 \square Q_4$**, resolving the first two open even-$k$ entries $(4, 2)$ and $(3, 4)$ in Table 1 of Dorbec & Mollard (2005):

1. **Theorem 1:** There exists **no** perfect code on $\mathbb{Z}^4 \square Q_2$ (not even an aperiodic one). In fact, no partial code contained in the $\ell_1$-ball $B_3 = \{x \in \mathbb{Z}^4 : \|x\|_1 \le 3\}$ around a matched code pair $\{(0, 00), (e_1, 11)\}$ can pack radius-$1$ balls disjointly inside $B_3 \times Q_2$ while covering $B_2 \times Q_2$.
2. **Corollary 2:** There exists **no** perfect code on $\mathbb{Z}^3 \square Q_4$ (since $Q_4 \cong C_4 \square Q_2$, lifting any code on $\mathbb{Z}^3 \square Q_4$ with period $4$ along a fourth coordinate yields a perfect code on $\mathbb{Z}^4 \square Q_2$, contradicting Theorem 1). Likewise, there exists no $i$-periodic perfect code of period $4$ on $\mathbb{Z}^5$.

The complete self-contained proof is in [PROOF.md](PROOF.md), with an exact, trimmed, zero-deletion pure-LRUP refutation certificate in [certificate.lrup](certificate.lrup) ($2{,}221$ total steps across $7$ exhaustive symmetry-broken cases, $295\,\mathrm{KB}$ plain text), verified in linear time without external solvers or floating-point arithmetic by [verify.py](verify.py).

## Scope and Non-Claims

- Settles the empty Table 1 entries **$(n, k) = (4, 2)$** and **$(n, k) = (3, 4)$** of Dorbec & Mollard (2005) unconditionally (no periodicity assumed), as well as ruling out period-$4$ perfect codes on $\mathbb{Z}^5$.
- Does **not** settle $\mathbb{Z}^n \square Q_2$ for $n \ge 5$, nor the full conjecture that no perfect code exists on $\mathbb{Z}^n \square Q_k$ for all even $k \ge 2$ and all $n \ge 1$.
- Does **not** fill any odd-$k$ empty entries in Table 1.
- The finite refutation is certified by a pure propositional LRUP proof checked in pure-integer Python (`verify.py`); it is not external peer review and not formalized in Lean 4.
