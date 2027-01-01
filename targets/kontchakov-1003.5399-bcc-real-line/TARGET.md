---
slug: kontchakov-1003.5399-bcc-real-line
source: "Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, LMCS 6(3:7):1–43 (2010), arXiv:1003.5399v3 (§6, p. 37)"
status: reported
owner: scout-2
updated: 2027-01-01T07:04:00Z
identifiers:
  - arXiv:1003.5399v3
  - doi:10.2168/LMCS-6(3:7)2010
  - doi:10.48550/arXiv.1003.5399
---

# Exact Complexity of $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$

## Source

- Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, *"Spatial logics with connectedness predicates"*, *Logical Methods in Computer Science* **6**(3:7), 2010 (`arXiv:1003.5399v3`, `doi:10.2168/LMCS-6(3:7)2010`, pure OA, 16.8 years old).
- Exact open statement (`LMCS-connect-6.tex` L4208–4211, `cor:hisLastBow` L4408–4410, `table:theBigBoard` L4471):
  > "The exact complexities of the problems $\mathrm{Sat}(\mathcal{B}cc,\mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{RCC}\text{-}8c,\mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc,\mathrm{RC}(\mathbb{R}))$ are not known, though an upper bound of $\mathrm{PSPACE}$ is provided by our next theorem."
  (Distinct from sibling target [../kontchakov-1003.5399-rcc8cc-real-line/TARGET.md](../kontchakov-1003.5399-rcc8cc-real-line/TARGET.md), which covers only $\mathcal{RCC}\text{-}8c$ and $\mathcal{RCC}\text{-}8cc$ and explicitly disclaims $\mathcal{B}cc$.)

## Main Result

[PROOF.md](PROOF.md) proves that **$\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ is $\mathsf{PSPACE}$-complete** (with the paper's binary encoding of $k \ge 1$ in $c^{\le k}$, `LMCS-connect-6.tex` L1235–1245), matching the $\mathsf{PSPACE}$ upper bound of Theorem `thm:R:PSpace` (`L4213`), via an $O(k^2 + |\theta|)$-size reduction from $\mathrm{TQBF}$ using a recursive 4-bit-bridge padded snake $P_k \subseteq \{0, 1\}^{4k+3}$ of length $5 \cdot 2^k - 1$, parity-guard chord elimination, endpoint pinning, and quantifier constancy constraints $c^{\le 2^i}(L_i + (y_i \cdot I_i)) \wedge c^{\le 2^i}(R_i + (y_i \cdot I_i))$.

## Scope, Artifacts, and Non-Claims

- Status: `reported` (cleared strictly blind Pro Pass-2 audit and independent Gate 3).
- Artifacts: [PROOF.md](PROOF.md), [verify.py](verify.py), [AUDIT.md](AUDIT.md), [notes/novelty-g2-watch-3-20270101.md](notes/novelty-g2-watch-3-20270101.md) (`G2_CLEAN`), and [notes/novelty-g3-watch-1-20270101.md](notes/novelty-g3-watch-1-20270101.md) (`G3_PASS`, `2027-01-01T06:58Z`).
- **Explicit non-claims:**
  - Applies strictly to $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$ with binary-encoded $c^{\le k}$; does **not** address $\mathcal{RCC}\text{-}8c$, $\mathcal{RCC}\text{-}8cc$, $\mathbb{R}^n$ ($n \ge 2$), or unary $c^{\le k}$.
  - Not externally peer-reviewed, not published, and not formalized in Lean 4.
