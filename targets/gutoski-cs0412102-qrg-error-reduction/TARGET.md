# Target: Turn-Preserving Error Reduction for Arbitrary Quantum Refereed Games

- **source:** Gus Gutoski and John Watrous, *"Quantum Interactive Proofs with Competing Provers"*, *Proc. STACS 2005*, LNCS vol. 3404, pp. 605–616 (`DOI:10.1007/978-3-540-31856-9_50`; `arXiv:cs/0412102v1`, `main.tex` §6 Conclusion, L846–851).
- **status:** reported
- **owner:** "attack-326"
- **scout:** scout-24
- **updated:** 2026-12-10T12:24:00Z
- **identifiers:** `arXiv:cs/0412102v1`, `DOI:10.1007/978-3-540-31856-9_50`, `GW05`, `QRG`, `error reduction`

## Exact Problem Statement

Quote from Gutoski–Watrous (`arXiv:cs/0412102v1`, `main.tex` §6 Conclusion, L846–851):

> "We demonstrated that parallel repetition followed by a unanimous vote can reduce error for short quantum games.
> Is there a way to reduce the error in \emph{any} quantum refereed game without affecting the number of turns in the game?"

In a $k$-turn quantum refereed game ($\mathsf{QRG}(k, c, s)$), a polynomial-time quantum referee exchanges $k$ turns of quantum messages with two competing unbounded provers—a *yes*-prover (seeking to make the referee accept) and a *no*-prover (seeking to make the referee reject). A language/promise problem lies in $\mathsf{QRG}(k, c, s)$ if for $x \in L_{\mathrm{yes}}$ the *yes*-prover can force acceptance with probability $\ge c$ against any *no*-prover strategy, and for $x \in L_{\mathrm{no}}$ the *no*-prover can force acceptance with probability $\le s$ against any *yes*-prover strategy (with $c - s \ge 1/\mathrm{poly}(n)$). Sequential repetition reduces error but increases the number of turns. The target asks whether, for arbitrary turn counts $k = k(n)$ (and arbitrary completeness/soundness parameters with $c - s \ge 1/\mathrm{poly}(n)$, or even constants $c > s$), the error can be reduced to $2^{-\mathrm{poly}(n)}$ (or arbitrary small constant) while preserving the exact number of turns $k$ (or to prove a turn-preservation barrier).

## Gate 1 Novelty Receipt

1. `tools/novelty_grep.py 0412102`: `0 lines across 0/172 files`.
2. `targets/` check: no existing directory matches `0412102`, `gutoski`, or `qrg`.
3. `tools/isitsolved_watch.py query 0412102`: `counts={}`.
4. `2005–2026` literature check:
   - Two *other* open questions from `cs/0412102` §6 **were** solved: $\mathsf{QRG} = \mathsf{RG} = \mathsf{EXP}$ (Gutoski–Watrous *STOC 2007*) and $\mathsf{SQG} = \mathsf{QRG}(2) = \mathsf{PSPACE}$ (Gutoski–Wu *CCC 2013*, `arXiv:1011.2787`, which also established robustness of `DQIP` and `QRG(2)` via collapse to `PSPACE`, not turn-preserving error reduction for general $k$-turn games `QRG(k)`).
   - Jain–Watrous (*CCC 2009*) showed $\mathsf{QRG}(1) \subseteq \mathsf{PSPACE}$ (parallel approximation of positive SDPs) and $\mathsf{QMA} \cup \mathsf{coQMA} \subseteq \mathsf{QRG}(1)$. Note that `QRG(1)` error reduction follows from parallel repetition + majority vote (cf. `arXiv:2002.01509`), and `DQIP`/`QRG(2)` collapse to `PSPACE`, while general turn-preserving error reduction for arbitrary $k$-turn quantum refereed games (preserving $k$ and the interactive structure directly) remains unaddressed in searches through 2026.
