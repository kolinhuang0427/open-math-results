---
source: "Sebastian Müller and Iddo Tzameret (2011/2014), Short Propositional Refutations for Dense Random 3CNF Formulas, arXiv:1101.3970v2 / Annals of Pure and Applied Logic 165(12):1864-1918 (2014), Section 1.1 (Conjecture, lines 419-420)"
status: reported
owner: attack-87
updated: 2026-12-07T11:11:00Z
identifiers:
  - "arXiv:1101.3970v2"
  - "APAL 165(12):1864-1918 (2014)"
  - "FKO06"
---

# Quasipolynomial-Size Refutations of Dense Random 3CNFs (`m = c n^{1.4}`) in Proof Systems Weaker Than `TC^0`-Frege

## Verbatim Conjecture Statement

From Müller–Tzameret (`arXiv:1101.3970v2`, `3CNF-EF.tex`, Section 1.1, line 419):

> **Theorem (`thm:our result`, L403–405):** With probability $1 - o(1)$ a random 3CNF formula with $n$ variables and $c n^{1.4}$ clauses (for a sufficiently large constant $c$) has polynomial-size $\mathrm{TC}^0$-Frege refutations.
>
> **Conjecture (L419):** We conjecture that random 3CNF upper bounds similar to Theorem `thm:our result` could be achieved even for systems weaker than $\mathrm{TC}^0$-Frege on the expense of at most a quasipolynomial increase in the size of proofs. This might help in understanding the limits of known techniques used to prove random 3CNFs lower bounds on resolution and $\mathrm{Res}(k)$ refutations.

## Exact Scope & Known Lower Bounds

- **Target regime:** Random 3CNF formulas on $n$ variables with $m = c n^{1.4}$ clauses (`c` sufficiently large constant), where polynomial-size witnesses exist via Feige–Kim–Ofek (`FKO06`), and $\mathrm{TC}^0$-Frege admits polynomial-size refutations via formalization in $\mathrm{VTC}^0$ (`1101.3970`).
- **Systems ruled out at $m = c n^{1.4}$:**
  - Resolution (`Chvátal–Szemerédi 1988`, `Ben-Sasson–Wigderson 2001`, `BKPS02`): requires $\exp(\Omega(n^\delta))$ size for $m \le n^{1.5-\epsilon}$ (poly upper bound only at $m = \Omega(n^2/\log n)$).
  - $\mathrm{Res}(k)$ for $k \le \sqrt{\log n / \log\log n}$ (`Segerlind–Buss–Impagliazzo 2004`, `Alekhnovich 2005`): exponential lower bounds at $m \le n^{1.5-\epsilon}$.
- **Open systems strictly weaker than $\mathrm{TC}^0$-Frege:** $\mathrm{AC}^0$-Frege (bounded-depth Frege), $\mathrm{AC}^0[p]$-Frege (e.g., $\mathrm{AC}^0[2]$-Frege), $\mathrm{Res}(\log)$ / $\mathrm{Res}(\mathrm{polylog})$, Cutting Planes (`CP`), Polynomial Calculus (`PC`/`PCR`), and constant-depth fragments of $\mathrm{TC}^0$-Frege or $\mathrm{IPS}$ subsystems.

## Gate 1 Novelty Check (2026-11-29)

- `targets/` grep (`1101.3970|3CNF-EF|Müller.*Tzameret|FKO`): 0 matching targets (`targets/feige-2002-random-3sat-refutation/` covers Feige's *STOC 2002* algorithmic $O(n)$-clause weak refutation problem `IIS-O-5394`, orthogonal to quasipolynomial proof complexity at $cn^{1.4}$).
- `tools/novelty_grep.py`: 0 resolutions.
- `tools/isitsolved_watch.py query "random 3CNF"`: 0 hits.
- `watch/snapshots/eccc-2026-index.md`: `TR26-316` (Nov 2026, `AC0[2]-Frege` deep formulas), `TR26-288` (Oct 2026, `Res(2)` vs Sherali-Adams), `TR26-070`, `TR26-055` (`Res(\log)` proves bounded-depth Frege LBs) — none address $cn^{1.4}$ random 3CNF upper/lower bounds.
- `gh search code "1101.3970"`: 0 proof-complexity resolutions.
- `search_web` & `arxiv_fetch.py` (2011–2026):
  - **Hrubeš–Pudlák (FOCS 2017)** and **Fleming–Pankratov–Pitassi–Robere (FOCS 2017)** proved exponential Cutting Planes lower bounds for random $\Theta(\log n)$-CNFs at linear/near-threshold density, not 3CNFs at $cn^{1.4}$ clauses.
  - **Gryaznov–Talebanfard (2024)** proved $\Omega(n^{1+\epsilon_k})$ super-linear lower bounds for depth-$k$ $\mathrm{AC}^0$-Frege on $\Theta(n)$-clause random 3CNFs, leaving superpolynomial/quasipolynomial bounds at both $\Theta(n)$ and $cn^{1.4}$ open.
  - No quasipolynomial upper bound or lower bound settling Conjecture L419 at $m = c n^{1.4}$ for $\mathrm{AC}^0$-Frege, $\mathrm{AC}^0[p]$-Frege, $\mathrm{CP}$, or $\mathrm{Res}(\log)$ was found.
