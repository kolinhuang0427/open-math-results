---
slug: schwerdtfeger-1312.6679-d-distance-dichotomy
title: "Complete Post's-Lattice Dichotomy for d-Distance Solution-Space Connectivity of Boolean Formulas and Circuits"
source: "arXiv:1312.6679v3 (Konrad W. Schwerdtfeger, 2013, cs.CC; Theory Comput. Syst. 61:263-282, 2017, doi:10.1007/s00224-015-9663-z, tocs.tex L1271-1276)"
problem_statement: "From arXiv:1312.6679v3 tocs.tex L1271-1276: 'Furthermore, our definition of connectivity is not the only sensible one: One could regard two solutions connected whenever their Hamming distance is at most d, for any fixed d >= 1; this was already considered related to random satisfiability, see [achlioptas2006solution]. This generalization seems meaningful as well as challenging.'"
status: reported
reported_utc: 2026-12-29T14:35:00Z
owner: scout-2
updated: 2026-12-29T14:35:00Z
---

# Target: `schwerdtfeger-1312.6679-d-distance-dichotomy`

## Summary
- **Source:** Konrad W. Schwerdtfeger, *"The Connectivity of Boolean Satisfiability: Dichotomies for Formulas and Circuits"*, `arXiv:1312.6679v3` (`cs.CC`, 2013; *Theory of Computing Systems* 61:263–282, 2017, `doi:10.1007/s00224-015-9663-z`), §6 *Future Directions*, `tocs.tex` L1271–1276. *(13.0 years old; first author `Schwerdtfeger` in `n`–`z`.)*
- **Result (`reported`):** **Complete Post's-lattice dichotomy for every fixed integer $d \ge 1$** for $d$-distance connectivity ($\mathrm{BF\text{-}Conn}_d(B)$, $\mathrm{st\text{-}BF\text{-}Conn}_d(B)$, $\mathrm{Circ\text{-}Conn}_d(B)$, $\mathrm{st\text{-}Circ\text{-}Conn}_d(B)$, and component diameter of $G_d(\phi)$ where edges connect solutions at Hamming distance $\le d$):
  1. If $B \subseteq \mathsf{M}$, $B \subseteq \mathsf{S}_0$, or $B \subseteq \mathsf{L}$, then all four decision problems lie in $\mathsf{P}$ and the $G_d$-diameter of every $f \in [B]$ is linear in $n$ (in fact, for $d \ge 2$, $G_d(f)$ is **always connected** in all three classes, including $\mathsf{L}$, with diameter $\le \lceil n / d \rceil$ for $\mathsf{M}$, $\le \lceil (n+2)/d \rceil$ for $\mathsf{S}_0$, and $\le n$ for $\mathsf{L}$).
  2. Otherwise ($[B] \supseteq \mathsf{S}_{12}$, $\mathsf{D}_1$, or $\mathsf{S}_{02}^k$ for some $k \ge 2$), all four decision problems are $\mathsf{PSPACE}$-complete and there exist functions $f \in [B]$ of arity $N$ whose $G_d$-diameter is at least $2^{\lfloor (N - c_{B,d})/(2d) \rfloor} = 2^{\Omega_{B,d}(N)}$.
- **Proof sketch:** Easy side via triangle inequality on $G_1$ for $\mathsf{M}, \mathsf{S}_0$ and coordinate-pair flipping for $\mathsf{L}$ ($d \ge 2$). Hard side combines $d$-duplication of 1-reproducing 3-CNF formulas ($G_d(\widehat{\psi}) \cong G_1(\psi)$) with $d$-generalized self-contained clone-preserving bridge gadgets $T_\psi$ for $\mathsf{S}_{12}$ ($1$ aux var), $\mathsf{D}_1$ ($2d+1$ aux vars, weight moat $1 \le |\boldsymbol{y}| \le d$, single bridge $\boldsymbol{y}^* = 1^{d+1}0^d$), and $\mathsf{S}_{02}^k$ ($kd+2$ aux vars, threshold $|\boldsymbol{z}| > d$, single bridge $\boldsymbol{z}^* = 1^d 0^{(k-1)d+1}$), plus the logarithmic-depth recursive transformation $\mathrm{Tr}$.
- **Dedup check (clean):** `targets/`/`INDEX.md`/`RESULTS.md` clean (sibling `1403.6165`/`1312.4524`/`1510.06700` cover unrelated `CNF(S)` problems at $d=1$), `isitsolved_watch.py query 1312.6679` `{}`, `novelty_grep.py` clean, Zenodo `total: 0`, Schwerdtfeger arXiv follow-ups (`2022-2026`) unrelated, arXiv API clean, `search_web` confirms no dichotomy for $d \ge 2$ on $B$-formulas/$B$-circuits.
- **Files:** [PROOF.md](PROOF.md), [verify.py](verify.py), [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)
