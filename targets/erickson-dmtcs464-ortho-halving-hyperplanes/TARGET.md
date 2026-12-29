---
slug: "erickson-dmtcs464-ortho-halving-hyperplanes"
title: "Balanced Opposite Orthants from d Mutually Orthogonal Halving Hyperplanes in R^d"
source: "Jeff Erickson, Ferran Hurtado, and Pat Morin, 'Centerpoint Theorems for Wedges', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 11:1 (2009), pp. 45–54 (received Jul 3, 2008, revised Dec 2, 2008, accepted Nov 11, 2008; 0 errata), Section 5, Open Problem 4, p. 53"
doi: "10.46298/dmtcs.464"
identifiers: ["doi:10.46298/dmtcs.464", "hal:hal-00988186", "dmtcs:464"]
vor_url: "https://dmtcs.episciences.org/464"
vor_pdf_url: "https://dmtcs.episciences.org/464/pdf"
vor_pdf_sha256: "d9dc1ea71272c25bf2f547c54d38232cbd48fcf840947b58d9b2830476154773"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: "2026-12-29T01:12Z"
outcome: disproved
owner: scout-4
updated: "2026-12-28T13:45:38Z"
---

# Balanced Opposite Orthants from $d$ Mutually Orthogonal Halving Hyperplanes in $\mathbb{R}^d$

> **Status:** Full disproof for all $d \ge 5$ in [PROOF.md](PROOF.md) (pure ZFC / elementary real analysis), with exact pure-integer verification of the finite algebraic, combinatorial, and cube-bound core in [verify.py](verify.py) (screening verifier archived at [notes/screen-verify.py](notes/screen-verify.py)); not externally peer reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Jeff Erickson, Ferran Hurtado, and Pat Morin, *"Centerpoint Theorems for Wedges"*, *DMTCS* Vol. **11:1** (2009), pp. 45–54 (`received July 3, 2008, revised December 2, 2008, accepted November 11, 2008` [note exact printed date order on VoR p. 1], **18.1 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/464`](https://dmtcs.episciences.org/464) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/464/pdf`](https://dmtcs.episciences.org/464/pdf) (`170,905` bytes, `10` pages matching published `pp. 45–54`, SHA-256 `d9dc1ea71272c25bf2f547c54d38232cbd48fcf840947b58d9b2830476154773`).
- **HAL record:** `hal-00988186`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Problem (Verbatim, p. 53 / PDF p. 9)

> *"4. In $\mathbb{R}^2$ any pair of orthogonal halving lines partitions the plane into four quadrants such that the number of points in opposite quadrants is equal. In $\mathbb{R}^3$, Fekete and Meijer [8] showed the existence of $3$ orthogonal halving planes with the same property. This raises the following question: Given a set $S$ of $n$ points in $\mathbb{R}^d$ is it the case that we can always find an arrangement of $d$ mutually orthogonal halving hyperplanes of $S$ such that cells with opposite sign vectors in the arrangement contain the same number of points of $S$?"*

*(Note: in general position, the $d$ hyperplanes determine $2^d$ open orthants indexed by sign vectors in $\{-1, +1\}^d$, forming $2^{d-1}$ antipodal pairs; a halving hyperplane splits $S$ into equal halves, with the standard measure/even-$n$ convention or up to rounding for odd $n$.)*

## Resolution Summary (`outcome: disproved` for all $d \ge 5$)

Full self-contained proof in [PROOF.md](PROOF.md). **Answer: NO** — for **every integer $d \ge 5$**, there exists a finite set $S \subset \mathbb{Q}^d$ (or rescaled $S \subset \mathbb{Z}^d$) of even cardinality $n = |S|$ in general position such that for **every** arrangement of $d$ mutually orthogonal halving hyperplanes $H_1, \dots, H_d$ of $S$, some antipodal pair of open orthants satisfies $\bigl||O_s \cap S| - |O_{-s} \cap S|\bigr| > d^2$. Because $|S \cap \bigcup_{i=1}^d H_i| \le d^2$ by general position, balance fails under open orthants, closed orthants, hyperplanes forbidden or allowed to contain points of $S$, and any assignment of boundary points (and adding $1$ point with gap $> d^2 + 1$ also covers odd cardinality).

Proof outline:
1. **Lemma 1 (Dimension Count & Odd Characters):** Opposite-orthant imbalance decomposes along the $K = 2^{d-1} - d$ odd Walsh–Hadamard characters $\mathcal{I}_d = \{I \subseteq [d] : |I| \text{ odd},\, |I| \ge 3\}$; for all $d \ge 5$, $K > \binom{d}{2} = \dim O(d)$ (at $d = 5$: $11 > 10$).
2. **Lemma 2 (Gaussian-Mixture Perturbation Set):** Using $h(r) = \sqrt{2/\pi} \int_0^r e^{-y^2/2}\,dy$, a minimal-cardinality evaluation on $[-1, 1]^d$ plus compactness and a Riemann-sum approximation yields a finite set $A = \{a_1, \dots, a_m\} \subset [-1, 1]^d$ such that $M(U)_{I, j} = \prod_{i \in I} h(u_i \cdot a_j)$ has full row rank $K$ for all $U \in O(d)$.
3. **Lemma 3 (Regular Value & Median Stability):** For $p_u(x) = (1 - \sum u_j)\varphi_d(x) + \sum u_j \varphi_d(x - a_j)$ on $(0, \eta_0)^m \times O(d)$, the Implicit Function Theorem gives a unique smooth median $t(u, U)$ with $t(0, U) = 0$, the shift derivatives vanish identically since $|I| \ge 3$ and $h(0) = 0$, so $D_u c(0, U) = M(U)$ has rank $K$, and the Regular Value Theorem + null measure of lower-dimensional $C^1$ images yields $u^* \in (0, \eta_0)^m$ with $\varepsilon_0 := \min_{U \in O(d)} \max_{s \in S_+} |\mu_{u^*}(O_s) - \mu_{u^*}(O_{-s})| > 0$ plus compact median stability ($\gamma_0 > 0$).
4. **Theorem 1 (Deterministic Finite Discretization):** Partitioning $[-R', R']^d$ into $M^d$ cubes (every hyperplane meets at most $(d + 2)M^{d-1}$ cubes) and placing $\lfloor N\mu(Q_r) \rfloor$ rational points in general position inside each $\mathrm{int}(Q_r)$ (with parity adjustment) preserves imbalance $> d^2$ for every orthogonal halving arrangement.

## Verification

Command: `.venv/bin/python -B -W error -u targets/erickson-dmtcs464-ortho-halving-hyperplanes/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=2629
DIM_COUNTS_OK d2_4=non_obstruct d5=11>10 d5_30=strict_obstruct
CHARACTER_MOMENTS_OK dims=2,3,4,5 odd_d5=16 I_d5=11
DERIV_AND_TRIANG_OK I_5=11 total_exp=35 upper_triangular=True
CUBE_BOUND_OK 2d_checked=133 2d_max=13 2d_cap=20 3d_checked=101 3d_max=44 3d_cap=80
DISCRETIZATION_ALG_OK d=5 d_sq=25 N=100000 eta=4/1024 all_bounds_exact=True
ALL_CHECKS_PASSED
```

SHA-256 hashes:
- `PROOF.md`: `5ce44759e61cd6ab4152c03716380653ec9965ed780b8f91b2a6de73cd47805e`
- `verify.py`: `b2d8f58205cfa11751324bdb0cddf9399eb6743170d2a902b1ed01a0124a6d69`

## Scope and Non-Claims

- **Gate 1 novelty receipt (`2026-12-28T13:45Z`):** `tools/novelty_grep.py "halving hyperplanes"` (only unrelated `2612.09142`), `tools/isitsolved_watch.py query "orthogonal halving"` (0 relevant hits), `arXiv` queries (`opposite orthants AND orthogonal`: `0`; `orthogonal hyperplanes AND equipartition OR halving`: `2603.18550v5` Musin equipartition, `1011.1922v6`, `1006.4614v9`; `Soberon AND orthogonal AND hyperplanes`: `2608.23312v2` Grünbaum 16-part equipartition in $\mathbb{R}^4$, not opposite orthants; `Blagojevic AND orthogonal AND orthants`: `0`), web searches (`0` resolving hits).
- `verify.py` validates the finite algebraic, combinatorial, and cube-hyperplane bounds in `PROOF.md` (a finite script cannot formalize the Implicit Function Theorem, Regular Value Theorem, compactness, or Lebesgue measure zero).
- **Still open (not claimed here):** The single dimension **$d = 4$** (where $\dim O(4) = 6 \ge 4 = 2^3 - 4$), and the minimum counterexample cardinality $n_{\min}(d)$ for $d \ge 5$.
- Not externally peer reviewed and not formalized in Lean 4.
