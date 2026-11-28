# Target: Separations Between `TFNP` Subclasses in the Random Oracle Model

- **Target ID:** `fleming-2611.05308-tfnp-rom-sep`
- **Source:** `arXiv:2611.05308v1` / IACR ePrint `2026/2748` (*"TFNP in the Random Oracle Model"*, Noah Fleming, Mika Göös, Ziyi Guan, Oliver Korten, Daniel Mitropolsky, Toniann Pitassi, Artur Riazanov, Dmitry Sokolov, Tianqi Yang, Weiqiang Yuan), `main.tex` §1 (Introduction), offset ~14640.
- **Status:** `reported`
- **Owner:** `attack-1`
- **Started (UTC):** `2026-11-28T09:13:21Z`
- **Updated (UTC):** `2026-11-28T10:12:00Z`

## Resolution Summary

Solved in `PROOF.md` (with zero-float exact verification in `verify.py` and Step 0 novelty receipt in `notes/novelty-attack.md`) via three unconditional theorems:
1. **Theorem 1 (Unconditional Black-Box Private-Coin Collapse: $\mathsf{TFNP}^{\mathrm{dt}} \subseteq_{\mathrm{priv}} \mathsf{UEoPL}^{\mathrm{dt}}$):** Every $F \in \mathsf{TFNP}^{\mathrm{dt}}$ (verifier depth $v$, $|\mathcal{O}| = M$) reduces via unrestricted black-box private coins to $\mathsf{UEoPL}_T$ (pointer depth $\le 2v$, decoder depth $0$, $\log_2 T = O(\log M + \log K)$) with worst-case error $< 2/K$ against all unbounded $(u, I)$-solvers—collapsing all subclasses containing $\mathsf{UEoPL}$ ($\mathsf{UEoPL}, \mathsf{EoPL}, \mathsf{CLS}, \mathsf{PPAD}, \mathsf{PPADS}, \mathsf{PPA}_q, \mathsf{PPP}, \mathsf{PLS}$), plus a direct $5$-line $\mathsf{PPP}$ reduction with exact error $\frac{M-C}{M(KC+1)}$ (Proposition 1.4).
2. **Theorem 2 (Private-to-Public Compiler & Sharp Randomness Barrier Against $\mathsf{PLS}$):** Restricting to $|\mathrm{supp}(\mathbf{r})| \le 2^s$ private coins gives a general Private-to-Public Compiler (Lemma 2.1) and grid-size-independent $\mathsf{PLS}$-to-Strategy contradiction (Lemma 2.2), proving $\mathrm{err}_{\mathrm{priv}} \ge (1 - W/N)^W \ge 1 - W^2/N$ for $\mathsf{PWPP}_N \to \mathsf{PLS}_M$ with $W = 2d_f + 2^s(d_g + 2) \le N$ (forcing $s \ge \frac{1}{2}\log_2 N - O(\log\log N)$ for $\mathrm{polylog}(N)$ depth).
3. **Theorem 3 (New Subclass Separations in Romantica: $\mathsf{PPA}_q \not\subseteq \mathsf{PLS}$ for Every $q \ge 2$):** Explicit uniform rectangular-box $\mathrm{Mod}_p$ construction $F^{(p)}_N = \mathrm{ZeroEdge}^{(p)}_G \in \mathsf{PPA}_p \subseteq \mathsf{PPA}_q$ ($p \mid q$ prime) proving $\mathsf{PPA}_q \not\subseteq_{\mathrm{pub\text{-}ROM}} \mathsf{PLS}$ up to depth $\exp((\log N)^{1/4 - o(1)})$ and bounded-coin $\mathsf{PPA}_q \not\subseteq_{\mathrm{priv\text{-}ROM}, s} \mathsf{PLS}$ up to $s = \Omega((\log N / \log\log N)^{1/4}\log\log N)$.
*(Explicitly scoped open: intermediate polynomial-coin regime $\omega(\log N) \le s \le \mathrm{polylog}(N)$ against unbounded $(u, I)$-solvers, white-box circuit-description private-coin reductions, private-coin targets not containing $\mathsf{UEoPL}$ such as $\mathsf{PWPP}$, and public-coin pairs requiring lower bounds beyond $\mathsf{PLS}$.)*

## Exact Quoted Statement

> "Our proofs reduce these separations to proof-complexity lower bounds; see \cref{subsec:pls-separations-overview}. This step relies on the reductions being public. The oracle is visible to the solver of the target problem, so a public reduction hides nothing from the solver, who may choose which solution to return with full knowledge of the reduction. A \emph{private-coin} reduction may in addition toss coins hidden from the solver, which may help the reduction. Separating $\TFNP$ subclasses in Romantica under private-coin reductions remains open, as do separations between other pairs of subclasses."

## Gate 1 Novelty Receipt

- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.05308" "TFNP in the Random Oracle Model" "Romantica" "private-coin reductions"` -> `0 lines across 0/981 files`.
- **Targets directory:** `0` matching/overlapping folders in `targets/` (`604` targets checked).
- **arXiv / web check:** `arXiv:2611.05308v1` (sole version) / IACR `2026/2748`; web search confirms no subsequent resolution of public/private-coin separations for additional `TFNP` subclass pairs in Romantica.
