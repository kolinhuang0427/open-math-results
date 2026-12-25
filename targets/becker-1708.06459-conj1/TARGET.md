---
status: reported
outcome: proved
owner: scout-1
source: "Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, Unavoidable Sets of Partial Words of Uniform Length, EPTCS 252, 2017, pp. 26–40 (Proceedings AFL 2017)"
vor_url: "https://arxiv.org/abs/1708.06459"
license: "Creative Commons Attribution License (CC BY)"
doi: "10.4204/EPTCS.252.7"
arxiv: "1708.06459v1"
updated: "2026-12-25T16:03:00Z"
---

# Conjecture 1 of Becker, Blanchet-Sadri, Flapan, and Watkins (2017)

## Target Paper Metadata

- **Title:** *Unavoidable Sets of Partial Words of Uniform Length*
- **Authors:** Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins
- **Venue:** *Proceedings of the 15th International Conference on Automata and Formal Languages (AFL 2017)*, edited by E. Csuhaj-Varjú, P. Dömösi, and Gy. Vaszil, *Electronic Proceedings in Theoretical Computer Science* (EPTCS), Vol. 252, 2017, pp. 26–40
- **DOI:** `10.4204/EPTCS.252.7`
- **arXiv:** `1708.06459v1` (`https://arxiv.org/abs/1708.06459`)
- **Dates:** Crossref `published` date: August 21, 2017 (`2017-08-21`); arXiv `1708.06459v1` submitted / `citation_date`: August 22, 2017 (`2017-08-22`); compiled VoR PDF header/footer: `EPTCS 252, 2017, pp. 26–40` (no day/month printed on PDF p. 1). No journal extension.
- **License (verbatim from VoR p. 1 / p. 26):** `© J. Becker, F. Blanchet-Sadri, L. Flapan & S. Watkins. This work is licensed under the Creative Commons Attribution License.`

## Exact Statement (from Compiled VoR)

In Section 3 (p. 28 / PDF p. 3), over the ternary alphabet $\{a, b, c\}$ with hole symbol $\diamond$, the paper defines:

> $T_0 = \{a\diamond^{m-2}a, b\diamond^{m-2}b, c\diamond^{m-2}c\}$ and $T_0' = \{a\diamond^{m-2}b, a\diamond^{m-2}c, b\diamond^{m-2}c\}$.

In Section 3.2 (p. 30 / PDF p. 5), the paper defines Eq. (1):

> "We now focus on the set created by filling in one hole in $a\diamond^{m-2}b$ and one hole in $b\diamond^{m-2}c$. We define such a set, with $x_1 + x_2 = y_1 + y_2 = m - 3$, as
> $$X_2 = T_0 \cup \{a\diamond^{x_1}b\diamond^{x_2}b, b\diamond^{y_1}b\diamond^{y_2}c, a\diamond^{m-2}c\}. \qquad (1)$$"

In Section 3.2 (p. 31 / PDF p. 6), immediately after Proposition 8, the paper poses:

> **Conjecture 1.** *Set $X_2$, defined by Eq. (1), is avoidable when $y_1 \le x_2 \le x_1 \le y_2$.*

By Section 2 (p. 27 / PDF p. 2), a two-sided infinite word $w : \mathbb{Z} \to A$ *avoids* a finite partial word $u$ if no factor of $w$ is compatible with $u$, and a set $X$ of partial words over $A$ is *avoidable* if there exists a two-sided infinite word $w \in A^{\mathbb{Z}}$ that avoids every element of $X$. Note that $x_1, x_2, y_1, y_2$ are nonnegative integers (representing hole counts), so $m \ge 3$.

## Result Summary

**PROVED (YES).** Conjecture 1 is true unconditionally for all integers $m \ge 3$ and all nonnegative integers $x_1, x_2, y_1, y_2$ satisfying $x_1 + x_2 = y_1 + y_2 = m - 3$ and $y_1 \le x_2 \le x_1 \le y_2$. In every case we construct an explicit periodic two-sided infinite word $w \in \{a, b, c\}^{\mathbb{Z}}$ avoiding $X_2$ (with period at most $2(m - 1)$ for the primitive cases).

- Full proof: [PROOF.md](PROOF.md)
- Exact pure-integer verification script: [verify.py](verify.py)

## Scope and Non-Claims

- We prove Conjecture 1 (Section 3.2, p. 31 / PDF p. 6) in full for all $m \ge 3$ and all admissible $(x_1, x_2, y_1, y_2)$ over $\{a, b, c\}$ (and hence over any finite alphabet containing three distinct letters $a, b, c$, since the constructed avoiding words use only $\{a, b, c\}$).
- As noted in Section 4 (Theorem 4, pp. 37–39 / PDF pp. 12–14), the paper proves that Conjecture 1 implies $H^k_{m, k+\binom{k}{2}} = \bigl(k + \binom{k}{2}\bigr)(m - 2) - (m - 1)$ for even $m \ge 4$ and $H^k_{m, k+\binom{k}{2}} = \bigl(k + \binom{k}{2}\bigr)(m - 2) - m$ for odd $m \ge 4$ (for any alphabet size $k \ge 3$). We **do not** re-prove Theorem 4 itself; discharging its conditional hypothesis relies on the authors' proof in Section 4 of the target paper.
- We do not claim any results on sets of partial words of size strictly greater than $k + \binom{k}{2}$, non-uniform lengths, or the complexity of deciding avoidability.
- The proof establishes existence of a periodic avoiding word with explicit multiplier/construction in all cases; we do not claim minimality of the period.
