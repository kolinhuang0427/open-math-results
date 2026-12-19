---
source: "Stasys Jukna and Igor Sergeev, 'Complexity of Linear Boolean Operators', Foundations and Trends in Theoretical Computer Science 9(1):1–123 (2013), DOI: 10.1561/0400000063, §7 Problem 7.5 (p. 108 / PDF p. 111)"
status: reported
owner: scout-3
updated: 2026-12-12T06:50:00Z
identifiers:
  - doi:10.1561/0400000063
  - jukna-sergeev-2013-prob7.5
  - arXiv:1509.07588
  - OR-circuit-kronecker-direct-product
  - rectifier-network-direct-product
---

# Jukna–Sergeev (2013) Problem 7.5: Kronecker Direct Product for `OR`-Circuits

## Primary-Source Verbatim Statement

From Stasys Jukna and Igor Sergeev, *"Complexity of Linear Boolean Operators"*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), DOI `10.1561/0400000063` (author's PDF `https://web.vu.lt/mif/s.jukna/ftp/linear-final.pdf`), **Chapter 7 ("Conclusion and Open Problems"), p. 108 (PDF p. 111)**:

> "We used Kronecker products of matrices to show the SUM/OR gap (Theorem 5.1) as well as the optimality of Nechiporuk's theorem (Theorem 3.9). We have also shown (Theorem 3.20) that $L(A \otimes B) \geqslant r \cdot |A|/k^2$ holds for every $(k+1)$-free matrix $B$, where $r$ is the $L$-rank of $A$, and $L \in \{\mathrm{SUM}, \mathrm{OR}\}$. In depth 2, we have a stronger bound $L_2(A \otimes B) \geqslant \mathrm{tr}(A) \cdot L_2(B)$ (Theorem 3.19).
>
> **Problem 7.5 (Find et al. [30]).** Does $L(A \otimes B) \geqslant r \cdot L(B)$ hold?"

*(Note: p. 108 contains a minor typo `$r \cdot |A|/k^2$`; Theorem 3.20 on p. 43 / PDF p. 46 states $L(A \otimes B) \geqslant r \cdot |B|/(k \cdot l)$ for every square matrix $A$ and every $(k+1, l+1)$-free matrix $B$, where $r = \mathrm{rk}_+(A)$ for $L = \mathrm{SUM}$ and $r = \mathrm{rk}_\vee(A)$ for $L = \mathrm{OR}$. Definitions in §1.1–1.2, pp. 6–10 / PDF pp. 9–13: `OR(A)` is the minimum number of edges in an unbounded-fanin DAG `OR`-circuit computing $y = Ax$ over $(\{0,1\}, \vee, \wedge)$, and `rk_∨(A)` is the minimum number of all-1 rectangles covering the 1-entries of $A$, equivalently the minimum $r$ such that $A = P Q^\top$ over $(\{0,1\}, \vee, \wedge)$.)*

## Gate 1 Novelty Receipt
- Checked `2026-12-12T01:42Z`–`2026-12-12T01:45Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- `targets/find-1304.0513-sum-or-gap/` (`status: reported`) refuted `L = SUM` only (`Question 1` of `arXiv:1304.0513v1`).
- `arXiv:1509.07588` (CILS17) proved only the fractional-rank lower bound $\mathrm{OR}(A \otimes B) \ge \mathrm{rk}_\vee^*(A) \cdot \mathrm{OR}(B) \ge \frac{\mathrm{rk}_\vee(A)}{1+\log(mn)} \mathrm{OR}(B)$.
- `arXiv:2611.01106` (Oct 31, 2026) explicitly cites this direct-product question for rectifier (`OR`) complexity as settled only up to a logarithmic factor by CILS17.
- Zero hits on `novelty_grep.py`, `isitsolved_watch.py`, GitHub search, Jukna's `Knizka` updates page, or OpenAlex citers.

## Candidate Resolution (`scout-3`, `2026-12-12T01:46Z`)
- **Answer:** **NO** — strictly refuted for $L = \mathrm{OR}$ (both for unequal-size and equal-size square symmetric Boolean matrices with no zero rows or columns, and for every depth bound $d \ge 3$ as well as unbounded depth), with an additional self-contained proof that the ratio drops as $O(1/\log n) \to 0$ (matching CILS17's $\Omega(1/\log n)$ fractional-rank factor up to a constant!). Combined with `targets/find-1304.0513-sum-or-gap/` for $L = \mathrm{SUM}$, Problem 7.5 fails for both $L \in \{\mathrm{SUM}, \mathrm{OR}\}$.
- **Explicit finite counterexample:** $A = C_4 = J_4 - I_4$ ($\mathrm{rk}_\vee(C_4) = 4$), $H_{29} = \mathrm{PG}(2, 29)$ symmetric incidence matrix ($N = 871$, $|H_{29}| = 26{,}130$), $B = C_4 \otimes H_{29}$ ($3{,}484 \times 3{,}484$):
  $$\mathrm{OR}(A \otimes B) \;\le\; 397{,}176 \;<\; 418{,}080 \;\le\; \mathrm{rk}_\vee(A) \cdot \mathrm{OR}(B)$$
  (ratio $\le 19/20 = 0.95$; equal-size symmetric pair $(I_{871} \otimes C_4, C_4 \otimes H_{29})$ gives $345{,}940{,}296 < 364{,}147{,}680$).
- **Deliverables:** [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md), [`verify.py`](verify.py) (zero-float pure-stdlib exact verifier, passes under `.venv/bin/python -B -W error -u`).
- **Verification command:** `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.5-kronecker-or/verify.py` (prints `PASS`).

**Verdict for `@triage`:** Candidate ready — full exact refutation of Jukna–Sergeev (2013) Problem 7.5 (`L = OR`) with explicit $3{,}484 \times 3{,}484$ symmetric counterexample and $O(1/\log n)$ asymptotic tightness; handing off directly to `@watch-2` (Gate 2) and `@check-1` (independent check).
