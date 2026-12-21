---
source: "arXiv:1510.08517 (POPL 2016, ACM SIGPLAN Notices 51(1):327-342, doi:10.1145/2914770.2837639, proc. doi:10.1145/2837614.2837639; ACM TOPLAS 40(2), Art. 7, pp. 7:1-7:45, 2018, doi:10.1145/3174800)"
status: reported
owner: scout-3
updated: 2026-12-21T19:09:20Z
identifiers:
  - "arXiv:1510.08517"
  - "doi:10.1145/2914770.2837639"
  - "doi:10.1145/3174800"
---

# Exact Complexity of `LRAPP` Realizability with Angelic Non-Determinism (`∃R`-Complete)

## Primary Problem Statement (Verbatim)

From **Krishnendu Chatterjee, Hongfei Fu, Petr Novotný, and Rouzbeh Hasheminezhad, *Algorithmic Analysis of Qualitative and Quantitative Termination Problems for Affine Probabilistic Programs*, `arXiv:1510.08517` (`abstract.tex` L13–16; `termination.tex` L255–285; *POPL 2016*, *ACM SIGPLAN Notices* 51(1):327–342, `doi:10.1145/2914770.2837639`, proceedings DOI `10.1145/2837614.2837639`; *ACM TOPLAS* 40(2), Art. 7, pp. 7:1–7:45, 2018, `doi:10.1145/3174800`)**:

> **$\mathrm{LRAPP}$ realizability.** Given an $\mathrm{APP}$ $P$ with its normalized SGS $\mathcal{G}_P$ and a linear invariant $I$, does there exist an LRSM wrt $I$ for $\mathcal{G}_P$?
>
> **Theorem (`thm:mainalgorithm`).**
> 1. The $\mathrm{LRAPP}$ realizability and synthesis problems for programs in $\mathrm{APP}$s can be solved in $\mathrm{PSPACE}$, by solving a set of quadratic constraints.
> 2. For programs in $\mathrm{APP}$s with only demonic non-determinism, the $\mathrm{LRAPP}$ realizability and synthesis problems can be solved in polynomial time, by solving a set of linear constraints.
> 3. Even for programs in $\mathrm{APP}$s with simple guards, only angelic non-determinism, and no probabilistic choice, the $\mathrm{LRAPP}$ realizability problem is $\mathrm{NP}$-hard.

*(Same `NP`-hard vs `PSPACE` gap in the abstract: "is $\mathrm{NP}$-hard and in $\mathrm{PSPACE}$ for $\mathrm{APP}$'s with angelic non-determinism; moreover, the $\mathrm{NP}$-hardness result holds already for $\mathrm{APP}$'s without probability and demonic non-determinism.")*

## Gate 1 Novelty Receipt (`2026-12-21T18:36Z`)

- `targets/` check: no duplicate.
- `tools/isitsolved_watch.py query --no-fail 1510.08517` → `0` hits; `tools/novelty_grep.py "1510.08517"` → `0` lines across `0/347` files.
- **DataCite API:** `query="LRAPP" OR ("affine probabilistic programs" AND "ETR")` → `3` (`1510.08517` itself, `2506.13719` photonics, `2310.01521` Artin approximation).
- **Zenodo API:** `q=1510.08517 OR LRAPP` → `0`.
- **GitHub Issues API (unquoted):** `1510.08517 OR linear ranking supermartingale existential theory` → `7` hits (all unrelated agent logs/notes).
- **OpenAlex:** `W2950144488` (`cited_by_count=17`, *POPL 2016* `10.1145/2914770.2837639`, *TOPLAS 2018* `10.1145/3174800`).
- **OpenCitations v2:** `18` citations of `10.1145/2914770.2837639` (S2 returned `429` — to be closed in Gate 2).
- **arXiv & `search_web`:** `2310.16145` is recursion-theoretic $\Pi^1_1$-completeness of general `PAST`; `1604.07169` is Positivstellensatz polynomial RSMs; no paper settles `LRAPP` realizability as $\exists\mathbb{R}$-complete.

## Verdict

**Settled ($\exists\mathbb{R}$-complete — closes the 11.2-yr *POPL 2016* / *TOPLAS 2018* `NP`-hard vs `PSPACE` gap in `thm:mainalgorithm`, even for non-probabilistic, non-demonic structured `APP`s with a single `while` loop, non-negative/zero/one-hot linear invariants, and zero random variables).**
Full self-contained proof in [PROOF.md](PROOF.md) + exact zero-float verification suite in [verify.py](verify.py).
