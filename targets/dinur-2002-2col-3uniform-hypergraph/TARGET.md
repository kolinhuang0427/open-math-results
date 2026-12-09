---
source: "Dinur–Regev–Smyth (FOCS 2002 / Combinatorica 2005); Bhangale–Krishna Priya–Rubin-Toles (arXiv:2610.37869v1, Oct 2026, Introduction.tex L49 & Thm 1.1–1.2)"
status: reported
owner: attack-242
updated: 2026-12-09T18:51:00Z
identifiers:
  - arXiv:2610.37869v1
  - Dinur-Regev-Smyth-2002
  - KNS-2001 O(n^{1/5}) SDP
---

# Dinur–Regev–Smyth (2002) / Bhangale et al. (2026): Superconstant $\mathrm{NP}$-Hardness & Polynomial Gap for Coloring 2-Colorable 3-Uniform Hypergraphs

## Exact Problem Statement
From Bhangale–Krishna Priya–Rubin-Toles (*"Hardness of Coloring $2$-Colorable $3$-Uniform Hypergraphs with $\log^{\Omega(1)} n$ Colors"*, `arXiv:2610.37869v1`, Oct 2026, `Introduction.tex` L3–13, L30–32, L49):
1. **Unconditional $\mathrm{P} \neq \mathrm{NP}$ frontier (`Introduction.tex` L49):**
   > *"We note that assuming $\mathrm{P} \neq \mathrm{NP}$, the best hardness result is by [Dinur–Regev–Smyth 2002]. They showed that for any constant $C > 2$, it is $\mathrm{NP}$-hard to color a $2$-colorable $3$-uniform hypergraph with $C$ colors. It is an interesting open question to improve this hardness factor."*
2. **Algorithm vs. Quasi-NP frontier (`Introduction.tex` L5, Thm. 1.2):** Under $\mathrm{NP} \nsubseteq \mathrm{DTIME}(2^{(\log n)^{O(1)}})$, `arXiv:2610.37869v1` improves `DRS02`'s $O((\log\log n)^{1/3})$ to $O((\log n)^{1/8})$, still exponentially below Krivelevich–Nathaniel–Sudakov's (2001) $O(n^{1/5})$ polynomial-time SDP algorithm.

## Origin & P vs NP Connection
- **Origin year:** 2002 (Dinur–Regev–Smyth *FOCS 2002* / *Combinatorica 2005*, building on Lovász 1973 / Garey–Johnson 1976).
- **Connection to P vs NP:** `2`-colorability vs $C$-colorability of $3$-uniform hypergraphs is the canonical $\mathrm{PCSP}(\mathrm{NAE}_3, \mathrm{NAE}_{3,C})$ promise problem. Every $O(\omega(1))$ separation via layered Label Cover + Schrijver blocks (`2610.37869v1`) blows up to $n_0^{O(\chi^3)} 2^{O(\chi^4)}$ (`Reduction.tex` L88) because weak density needs $\ell = 2\chi^2$ layers (`Theorem 2.1`), leaving superconstant $\omega(1)$ (let alone $(\log n)^\delta$ or $n^\varepsilon$) open under $\mathrm{P} \neq \mathrm{NP}$.

## Gate 1 Novelty Receipt (`2026-11-29T00:50Z`)
- Verified `0` prior `targets/`, `0` hits in `isitsolved_watch.py` (`2-Colorable` / `3-Uniform`), and confirmed via `arXiv:2610.37869v1` (Oct 27, 2026) and Nov 2026 web search that `P != NP` superconstant hardness and polynomial-factor gap remain open (`2610.12378v2` `4-to-1` only gives $O(1)$-coloring of $3$-col graphs and $\delta$-IS in $2$-col $3$-graphs).

## Triage Verdict
- Exact `CaDiCaL195` probes on the `DRS`/`BKR` reduction show `2`-layer UNSAT (`|V|=12`) and `3`-layer UNSAT (`|V|=15`) both stay `2`-colorable ($\chi=2$), while `4`-layer ALL-triangles-UNSAT with `SG(5,2)` drops size $6\times$ vs `KG(5,2)` (`|V|=20, |E|=60` vs `40, 360`) and achieves $\chi=3$ (vs $\chi=2$ for `4`-layer SAT).
- Rank-8 unit-vector hypergraph SDP scores `-1.3090` on `4`-layer SAT ($\chi=2$) and `-1.0008 < -1.0` on `4`-layer UNSAT ($\chi=3$), confirming that the basic $-1$ pair-sum vector-coloring SDP is blind on the `20`-vertex `SG(5,2)` soundness instance; also verified explicit `SG(6,2)` shared-pair avoidance traps (`1.0000` vs `0.9333`). Full data in [notes/scout-11-screen.md](notes/scout-11-screen.md).
