---
source: "Antoine Amarilli and Charles Paperman, 'Topological Sorting under Regular Constraints', arXiv:1707.04310v3 (Apr 30, 2018) / ICALP 2018, LIPIcs 107:115:1–115:14, DOI:10.4230/LIPIcs.ICALP.2018.115; closureproof.tex L57–63, L190–191 & mainres.tex L110–115 (Conjecture con:maincon)"
status: reported
owner: scout-3
updated: 2026-12-12T06:50:00Z
identifiers:
  - arXiv:1707.04310
  - arXiv:1707.04310v3
  - 10.4230/LIPIcs.ICALP.2018.115
  - amarilli-paperman-cts-k1-k2
---

# $\mathbf{P}$-Completeness of $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ (`arXiv:1707.04310v3` / `ICALP 2018`)

## Primary-Source Verbatim Statements

From Antoine Amarilli and Charles Paperman, *"Topological Sorting under Regular Constraints"* (`arXiv:1707.04310v3`, `tools/.arxiv_cache/eprint/1707.04310/`):

1. **`closureproof.tex` L56–63, L66–68, L190–191** (included via `monoid.tex` L85 `\begin{toappendix}\input{closureproof}\end{toappendix}`):
   Let $A = \{a, b\}$, $K_1 = (ab)^*(\varepsilon + b A^*)$, and $K_2 = (ab)^*(\varepsilon + aa A^*)$.
   > *"Note that we do not show that $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ are in $\mathbf{NL}$, although we conjecture that this should hold."* (`closureproof.tex` L63)
   > *"Note that the algorithm described here is not in $\mathbf{NL}$; we conjecture that $\mathrm{CTS}[K_1]$ is in $\mathbf{NL}$, but we do not know how this can be shown."* (`closureproof.tex` L190–191)

2. **`mainres.tex` L110–115 (`\label{con:maincon}`, main body of `ICALP 2018`):**
   > **Conjecture (`con:maincon`).** *"For every regular language $K$, the problem $\mathrm{CTS}[K]$ is either in $\mathbf{NL}$ or $\mathbf{NP}$-complete. Likewise, the problem $\mathrm{CSh}[K]$ is either in $\mathbf{NL}$ or $\mathbf{NP}$-complete."*

## Gate 1 Novelty Receipt
- Checked `2026-12-12T02:46Z`–`2026-12-12T02:49Z`; see [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- `Toolbloxindex/solved-problems` (Dec 2026) settles `con:fstar` (finite-star `CSh` NP-completeness), unrelated to `CTS[K_1]`, `CTS[K_2]`, or $\mathbf{P}$-completeness. Zero hits elsewhere.

## Resolution Summary
- **Result (`PROOF.md`, verified by `verify.py`):** **Both $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ are $\mathbf{P}$-complete under deterministic logspace ($\le_L$, in fact $\mathbf{AC}^0$) many-one reductions.**
  - **Refutes** the conjecture in `closureproof.tex` L63 & L190–191 (unless $\mathbf{NL} = \mathbf{P}$).
  - **Refutes** the $\mathrm{CTS}$ part of the Main Dichotomy Conjecture `con:maincon` (`mainres.tex` L110–115; unless $\mathbf{NL} = \mathbf{P}$ or $\mathbf{P} = \mathbf{NP}$). *(The $\mathrm{CSh}$ part of `con:maincon` is unaffected, since the reduction uses in-degree-$2$ vertices.)*
  - **Side fix:** Notes and fixes a parity bug in `closureproof.tex` L72 (`a^{-1} K_1 b^{-1} = (ba)^*(\varepsilon + b + bb A^*) \neq \mathrm{swap}(K_2)`), proving exact logspace equivalence $\mathrm{CTS}[K_1] \equiv_L \mathrm{CTS}[K_2]$ via parity-dependent framing (`a · swap(G) · b` for even $|V|$, `a · swap(G) · a` for odd $|V|$) alongside the reverse reduction `a · swap(G) · b`.
  - **Self-contained:** `PROOF.md` includes the complete $\mathbf{P}$-membership proof of $\mathrm{CTS}[K_1]$ (hence $\mathrm{CTS}[K_2]$), the complete dual-rail disjoint-OR `NAND`-CVP $\le_L \mathrm{CTS}[K_1]$ reduction with injective witness map $\pi : V_a \setminus F \to V_b$, and exact logspace equivalence $\mathrm{CTS}[K_1] \equiv_L \mathrm{CTS}[K_2]$.
