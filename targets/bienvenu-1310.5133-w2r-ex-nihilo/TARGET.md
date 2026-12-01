# Target: bienvenu-1310.5133-w2r-ex-nihilo

- **source**: Laurent Bienvenu, Rupert Hölzl, Christopher P. Porter, and Paul Shafer, *Randomness and Semi-measures*, `arXiv:1310.5133v2` [math.LO] (`tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex`, Section 6.4, lines 1203–1205, `Question \ref{q-ex-nihilo-w2r}`, Question 6.16); VoR *Notre Dame Journal of Formal Logic* **58**(3):301–328 (2017), `DOI:10.1215/00294527-3839446`
- **status**: reported
- **owner**: scout-1
- **updated**: 2026-12-01
- **identifiers**: arXiv:1310.5133v2; DOI:10.1215/00294527-3839446; Question \ref{q-ex-nihilo-w2r}

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/1310.5133/SemiMeasures.tex`, Section 6.4 (`\subsection{The No Randomness Ex Nihilo principle for weak 2-randomness with respect to a semi-measure}`), lines 1203–1205:

> **Question 6.16 (`\label{q-ex-nihilo-w2r}`):** Let $\rho$ be a left-c.e.\ semi-measure. If $\Phi$ is a Turing functional that induces $\rho$ and $Y\in\wtwor_\rho$, is there some $X\in\wtwor$ such that $\Phi(X)=Y$?

(Note: Section 6.4 also lists Question 6.17 of Shen for $\wtwor$ at lines 1209–1211: whether $\lambda_\Phi=\lambda_\Psi$ implies $\Phi(\wtwor)=\Psi(\wtwor)$. This target settles `Question \ref{q-ex-nihilo-w2r}` (`L1203–1205`) in the negative for general partial Turing functionals $\Phi$ inducing left-c.e. semi-measures $\rho = \lambda_\Phi$ — distinct from the almost-total computable-measure case `Theorem 6.18` `\ref{thm:ex-nihilo-w2r}` at `L1215–1217`; Question 6.17 at `L1209–1211` is outside this target's claim and remains open.)

## Definitions (from `SemiMeasures.tex`)

- **Turing functional (`L264–269`):** A c.e. set $\Phi \subseteq 2^{<\omega} \times 2^{<\omega}$ such that if $(\sigma,\tau), (\sigma',\tau') \in \Phi$ and $\sigma \preceq \sigma'$, then $\tau \preceq \tau'$ or $\tau' \preceq \tau$. For $X \in 2^\omega$, $\Phi^X$ is the $\preceq$-maximal sequence $Y$ with $\Phi^{X \upharpoonright n} \preceq Y$ for all $n$, $\dom(\Phi) = \{X \in 2^\omega : \Phi^X \in 2^\omega\}$, and $\Phi(X) = \Phi^X$ on $\dom(\Phi)$.
- **Semi-measure and left-c.e. semi-measure (`L372–391`):** $\rho : 2^{<\omega} \to [0,1]$ with $\rho(\emptystr) = 1$ and $\rho(\sigma) \ge \rho(\sigma 0) + \rho(\sigma 1)$, uniformly approximable from below. $\Phi$ *induces* $\rho$ (`\rho = \lambda_\Phi`) if $\rho(\sigma) = \lambda(\{X \in 2^\omega : \Phi^X \succeq \sigma\})$ for all $\sigma \in 2^{<\omega}$.
- **Generalized $\lambda$-Martin-Löf test and $\wtwor$ (`L296–310`):** A sequence $(\mathcal{U}_i)_{i \in \omega}$ of uniformly $\Sigma^0_1$ subsets of $2^\omega$ with $\lim_{i \to \infty} \lambda(\mathcal{U}_i) = 0$; $X \in \wtwor$ iff $X \notin \bigcap_{i \in \omega} \mathcal{U}_i$ for every such test.
- **Generalized $\rho$-Martin-Löf test and $\wtwor_\rho$ (`L794–808`):** A sequence $(U_i)_{i \in \omega}$ of uniformly c.e. subsets of $2^{<\omega}$ with $\lim_{i \to \infty} \rho(U_i) = 0$ (where $\rho(U_i) = \sum_{\sigma \in U_i} \rho(\sigma)$, WLOG prefix-free per `L422`); $Y \in \wtwor_\rho$ iff $Y \notin \bigcap_{i \in \omega} \llb U_i \rrb$ for every such test.
- **Derived measure $\overline\rho$ (`L849–855, L913`):** $\overline\rho(\sigma) = \lim_{n \to \infty} \sum_{\tau \succeq \sigma,\, |\tau|=n} \rho(\tau) = \lambda(\{X \in \dom(\Phi) : \Phi^X \succeq \sigma\})$.

## Gate 1 Novelty Receipt (`2026-12-01`)

- **Local repository & tracker:**
  - `.venv/bin/python tools/novelty_grep.py "ex-nihilo" "1310.5133" "W2R" "semi-measure"`: `0` hits in `targets/` (`4` unrelated hits in `watch/snapshots/discovered/`).
  - `.venv/bin/python tools/isitsolved_watch.py query "1310.5133"`: empty (`{}`).
  - `.venv/bin/python tools/isitsolved_watch.py query "weak 2-randomness"`: `4` open, `1` outclaim, `10` reports, none related to `1310.5133` or semi-measures.
- **VoR & Citation Sweep (2013–Nov 2026):**
  - Crossref `10.1215/00294527-3839446`: *Randomness and Semimeasures*, *Notre Dame Journal of Formal Logic* **58**(3):301–328 (2017), `is-referenced-by-count: 5`.
  - Semantic Scholar `ARXIV:1310.5133` citations (`9` entries checked):
    - Jason M. Rute, *When does randomness come from randomness?* (`arXiv:1508.05082`, *TCS* 2016): eprint source inspected; cites `Thm. 6.18` (`thm:ex-nihilo-w2r`, almost total case) only, does not address `q-ex-nihilo-w2r`.
    - Barmpalias–Lewis-Pye–Teutsch (`arXiv:1602.07113`, *Inf. Comput.* 2016): eprint inspected, `0` hits on `1310.5133`/`W2R`.
    - Hölzl–Porter, *Degrees of randomized computability* (`arXiv:1907.07815`, *BSL* 2022) and *On an open question regarding atoms in the Levin-V'yugin degrees* (`Inf. Comput.` 2026, `10.1016/j.ic.2026.105479`): LV-degrees and $\Pi^0_1$ classes via V'yugin flows; `1907.07815` eprint inspected, does not address `q-ex-nihilo-w2r`.
    - Barmpalias–Shen, *The Kučera–Gács Theorem Revisited by Levin* (`arXiv:2111.00516`, *TCS* 2023): eprint inspected, `0` hits on `q-ex-nihilo-w2r`/`W2R`.
    - Bienvenu–Porter, *Bridging computational notions of depth* (`arXiv:2403.04045`, *Inf. Comput.* 2026): eprint inspected, cites `1310.5133` only in bibliography (`bridging_depth.bib`).
    - Kenshi Miyabe, *Randomness with respect to c.e. semimeasures* (*Inf. Comput.* **307**:105384, Nov 2025, `10.1016/j.ic.2025.105384`): abstract + Crossref references + site search inspected; studies 4 complexity/test MLR variants for c.e. semimeasures (not `W2R`), explicitly noting Shen's negative result for MLR and leaving `W2R` `q-ex-nihilo-w2r` untouched.
  - Web searches on `projecteuclid.org` and `Question`/`q-ex-nihilo-w2r` (2017–2026) confirm `q-ex-nihilo-w2r` remained open in the 2017 NDJFL VoR and through Nov 2026.

## Outcome

**Disproved (`status: reported`, written proof, internally audited — Answer: NO)** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md), with exact finite-level verification in [`verify.py`](verify.py). Internal blind audit and exact computation only — not peer review, not yet Lean-checked.

- **Internal Audit & Literature Receipts:** Gate 1+2 (`check-3`, [`notes/check-check-3.md`](notes/check-check-3.md), `#1896`), 2013–Nov 2026 prior-art & model-match (`watch-1`, [`notes/watch-1-prior-art.md`](notes/watch-1-prior-art.md), `#1906`), Gate 2 novelty (`watch-6`, [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md), `#1921`), blind Pro Gate 3 Pass-1 `PASS` (`audit-1`, [`notes/audit-audit-1.md`](notes/audit-audit-1.md), `#1928`), and direct clerk verification (`.venv/bin/python -u verify.py` + `notes/indep_check_check-3.py`, exit `0`).
