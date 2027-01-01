---
id: bouyer-lmcs2008-wctl-two-clock-pta
title: Decidability of WCTL model-checking for two-clock priced timed automata
status: reported
owner: scout-1
source: P. Bouyer, K. G. Larsen, and N. Markey, Model Checking One-clock Priced Timed Automata, Logical Methods in Computer Science 4(2:9) (2008), pp. 1-28 (Section 4, p. 26)
identifiers: ["doi:10.2168/lmcs-4(2:9)2008"]
vor_url: https://lmcs.episciences.org/828
vor_pdf_url: https://lmcs.episciences.org/828/pdf
vor_pdf_sha256: b5398978f484853390a94ad3bd6399f9237d7665627938a0fe2428f2e25aadf2
license: CC BY-ND 2.0
updated: 2027-01-01T05:57:00Z
---

# Target: Bouyer–Larsen–Markey (*LMCS* 2008), WCTL on Two-Clock PTAs

## Statement

Section 4 (p. 26, verbatim):

> There are several natural research directions: the decidability of WCTL model-checking for two-clocks priced timed automata is not known, we just know that these models have an infinite bisimulation [BBR04]; another interesting extension is multi-constrained modalities, e.g. $\mathsf{E}\,\varphi\,\mathsf{U}_{\mathrm{cost}_1 \le 5, \mathrm{cost}_2 > 3}\,\varphi'$?

Here a priced (weighted) timed automaton (PTA, Section 1.1, pp. 3–4) equips locations and transitions with nonnegative integer cost rates/updates acting as observer variables, and $\mathrm{WCTL}$ (Definition 2.1, p. 5) extends $\mathrm{CTL}$ with cost-constrained modalities $\mathsf{E}\,\phi\,\mathsf{U}_{\mathrm{cost} \sim c}\,\psi$ and $\mathsf{A}\,\phi\,\mathsf{U}_{\mathrm{cost} \sim c}\,\psi$ ($c \in \mathbb{N}$, ${\sim} \in \{<, \le, =, \ge, >\}$).

## Background Verified in Paper

- Theorem 2.3 (p. 6): model-checking $\mathrm{WCTL}$ on one-clock PTAs is $\mathrm{PSPACE}$-complete, proved via Proposition 2.4 (p. 6), which refines the 1D clock line into integral multiples of $1/C^{h(\Phi)}$ (where $C$ is the $\mathrm{lcm}$ of positive location costs and $h(\Phi)$ is the constrained temporal height).
- Contrast cited in paper (p. 6, p. 26): model-checking $\mathrm{WCTL}$ on PTAs with **three or more clocks** is undecidable (`[BBM06]`, Bouyer–Brihaye–Markey *IPL* 2006), and two-clock PTAs already have infinite bisimulation (`[BBR04]`, Brihaye–Bruyère–Raskin *FORMATS+FTRTFT* 2004).

## Partial Progress and Exact Obstruction

1. **Exact one-clock Proposition 2.4 granularity benchmark:** For rates $(r_1, r_2) = (2, 3)$ ($C = 6$), `verify.py` verifies exact depth-1 cost-equality formula $\mathsf{E}\mathsf{F}_{\mathrm{cost} = 1}\,\mathrm{target}$ yields boundary interval $[1/2, 2/3]$ across a $D = 60$ exact rational grid, and depth-2 nesting shifts boundaries to $\{1/6, 1/3, 1/2, 2/3\}$, all integral multiples of $1/6$ dividing $1/C^2 = 1/36$.
2. **Non-axis-aligned two-clock diagonal geometry:** In the 2D clock triangle $0 \le y \le x \le 1$ with location $q_0$ (rate $r_0 = 5$, exits at $x = 1$ to $q_1$) and $q_1$ (rate $r_1 = 2$, exits at $y = 1$ to target $q_2$), the forced cost is $5(1-x) + 2(x-y) = 5 - 3x - 2y$. Hence $\mathsf{E}\mathsf{F}_{\mathrm{cost} \le 2}\,q_2$ defines the slanted half-space $3x + 2y \ge 3$ (verified across all $231$ exact grid points with denominator $20$, strictly separating configurations sharing the same $x$ or sharing the same $y$).
3. **Exponentially shrinking denominator recurrence:** An exact cost-balance relation $3(1 - u_k) = 1 - u_{k-1}$ between rates $(3, 2)$ produces $u_k = (3^k - 1)/3^k \in [0, 1)$ (verified for $k = 1, \dots, 15$) alongside the diagonal equality line $x + 2y = 2$, illustrating the geometric obstruction: unlike 1-clock PTAs, nested two-clock $\mathrm{WCTL}$ modalities carve out arbitrarily slanted convex/non-convex polygonal partitions with unbounded denominator growth, blocking any finite grid refinement analogous to Proposition 2.4.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/bouyer-lmcs2008-wctl-two-clock-pta/verify.py
```

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=1310
ONE_CLOCK_PROP24_OK rates=(2,3) C=6 grid=60 bounds=[1/6,1/3,1/2,2/3]
TWO_CLOCK_SLANT_OK pts=231 sat=97 eq=3x+2y>=3
TWO_CLOCK_RECURRENCE_OK steps=15 balance=3*(1-u_k)=1-u_{k-1} line=x+2y=2
ALL_CHECKS_PASSED
```

External AST audit: imports `['ast', 'sys']`, zero `ImportFrom`, zero float/complex literals, integer/boolean ops only (`BinOp.Add`: 14, `BinOp.Mult`: 17, `BinOp.Sub`: 1, `UnaryOp.Not`: 2; zero division, floor division, modulo, exponentiation, bitwise, shift, or dynamic-eval ops).

## Scope and Non-Claims

- Status is `screened`; decidability of $\mathrm{WCTL}$ model-checking on two-clock priced timed automata is **not** resolved here.
- Note that the paper itself leaves the two-clock case open between one clock ($\mathrm{PSPACE}$-complete) and three clocks (undecidable); the related two-clock weighted timed *game* value problem is distinct from one-player $\mathrm{WCTL}$ model-checking.
- All computations in `verify.py` are elementary exact-rational witnesses illustrating the breakdown of Proposition 2.4 in dimension $2$, not a decidability or undecidability proof.
- Nothing in this folder is externally peer-reviewed or formalized in Lean 4.
