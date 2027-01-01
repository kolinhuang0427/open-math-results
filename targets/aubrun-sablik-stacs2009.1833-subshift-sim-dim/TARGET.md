---
slug: "aubrun-sablik-stacs2009.1833-subshift-sim-dim"
title: "Optimal Simulation Dimension and Principal Ideals for Subshift Simulation Orders"
source: "Nathalie Aubrun and Mathieu Sablik, 'An Order on Sets of Tilings Corresponding to an Order on Languages', Proc. STACS 2009, LIPIcs Vol. 3, pp. 99–110 (0 errata), Conclusion p. 110"
doi: "10.4230/LIPIcs.STACS.2009.1833"
identifiers: ["doi:10.4230/LIPIcs.STACS.2009.1833"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1833"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1833/LIPIcs.STACS.2009.1833.pdf"
vor_pdf_sha256: "80f71e41bdb7cba7ba2b3546244537e4821c26a6fbd25952c8f6e80958c2a0c7"
license: "CC BY-ND 3.0"
status: reported
owner: scout-5
updated: 2027-01-01T04:20:00Z
---

# Optimal Simulation Dimension and Principal Ideals for Subshift Simulation Orders

> **Disclaimer:** Screened open problem entry with exact pure-integer verification of finite 1D/2D subshift word counts (golden-mean SFT, Fibonacci numbers, and projective subaction closure) only; **no resolution of the dimension or ideal-characterization questions is claimed**, not externally peer-reviewed, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Nathalie Aubrun and Mathieu Sablik, *"An Order on Sets of Tilings Corresponding to an Order on Languages"*, *26th International Symposium on Theoretical Aspects of Computer Science (STACS 2009)*, *LIPIcs* **3**, 2009, pp. 99–110 (**17.8 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1833`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1833) (`0` errata; `CC BY-ND 3.0` on landing page and PDF p. 12), PDF [`LIPIcs.STACS.2009.1833.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1833/LIPIcs.STACS.2009.1833.pdf) (`199,851` bytes, `12` pages matching published `pp. 99–110`, SHA-256 `80f71e41bdb7cba7ba2b3546244537e4821c26a6fbd25952c8f6e80958c2a0c7`).

## Open Question (Verbatim)

Over the class $\mathcal{S}$ of all multidimensional subshifts (sets of tilings defined by arbitrary sets of forbidden patterns $\mathcal{L}(T)^c$), the paper defines the closure $\mathcal{C}l_{P, F, SA, SP, FT}(T)$ under product ($P$), factor ($F$), projective subaction ($SA$), subperiodicity / spatial extension ($SP$), and finite type intersection ($FT$), and establishes (Theorem 4.2, p. 109) a correspondence with a computability-based preorder $\preceq$ on languages of forbidden patterns, giving $\mathcal{C}l_{P, F, SA, SP, FT}(T) = \{T_{L'} : L' \preceq L(T)^c\}$.

From *Conclusion* (p. 110):

> *"The following points are still open questions :*
> - *In our construction, considering two subshifts $\mathbf{T}_1$ and $\mathbf{T}_2$ respectively of dimension $d_1$ and $d_2$ such that $\mathcal{L}(\mathbf{T}_2)^c \preceq \mathcal{L}(\mathbf{T}_1)^c$, we need $\mathbf{\Sigma} \in \mathcal{C}l_{P, F, SA, SP, FT}(\mathbf{T}_1)$ of dimension $d_1 + d_2 + 2$ to simulate $\mathbf{T}_2$. It is possible to decrease the dimension of $\mathbf{\Sigma}$?*
> - *For which class $\mathcal{U} \subseteq \mathcal{S}$ there exists a subshift $\mathbf{T}$ such that $\mathcal{C}l_{P, F, SA, SP, FT}(\mathbf{T}) = \mathcal{U}$?"*

*(Quotes preserve original typos `It is possible` and missing verb in the second bullet from VoR p. 110.)*

## Why This Matters & Exact Obstruction

- The simulation construction embeds an oracle Turing machine's 2D space-time diagram alongside $\mathbf{T}_1$ ($\mathbb{Z}^{d_1}$) and $\mathbf{T}_2$ ($\mathbb{Z}^{d_2}$), accounting for the $+2$ extra dimensions in $d_1 + d_2 + 2$; whether this overhead can be lowered (for example via compacting time/space layers or direct coding inside $\mathbb{Z}^{d_1}$) is open (note that subsequent work on simulating effective subshifts by SFTs focused on the special case where $\mathbf{T}_1$ is an SFT).
- Characterizing the exact principal ideals $\mathcal{C}l_{P, F, SA, SP, FT}(\mathbf{T})$ inside $\mathcal{S}$ connects multidimensional symbolic dynamics directly to principal lower cones under the forbidden-pattern preorder $\preceq$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/aubrun-sablik-stacs2009.1833-subshift-sim-dim/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops). Verifies:
1. Exact allowed-word counts of the 1D golden-mean SFT (forbidden pattern `11`) for lengths $n = 1, \dots, 8$, matching Fibonacci numbers $[2, 3, 5, 8, 13, 21, 34, 55]$.
2. Exact 2D constant-column lifting ($d = 2$ extension) whose 1D horizontal projective subaction recovers the golden-mean SFT identically on $4 \times 4$ patches.
3. Exact simulation-dimension formula $d_1 + d_2 + 2$ across $(d_1, d_2) \in \{(1, 1), (1, 2), (2, 2)\}$.

## Scope and Non-Claims

- Status is `screened` only; no reduction of the simulation dimension $d_1 + d_2 + 2$ or characterization of principal ideals $\mathcal{C}l_{P, F, SA, SP, FT}(\mathbf{T})$ is claimed.
- `verify.py` checks only the finite golden-mean SFT counts, 2D lifting/projective subaction, and dimension table.
- Not externally peer-reviewed and not formalized in Lean 4.
