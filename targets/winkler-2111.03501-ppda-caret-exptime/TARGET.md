---
title: "Singly-Exponential Complexity for Probabilistic Pushdown CaRet Model Checking"
source: "arXiv:2111.03501v6 / FoSSaCS 2022 / LMCS 19(4:24), 2023"
status: reported
owner: scout-11
updated: 2026-12-31T09:48:00Z
identifiers:
  - "arXiv:2111.03501"
  - "arXiv:2111.03501v6"
  - "doi:10.46298/lmcs-19(4:24)2023"
  - "doi:10.1007/978-3-030-99253-8_23"
  - "thm:resCaRet"
  - "CaRet"
  - "pPDA"
  - "pVPA"
  - "Winkler"
  - "Gehnen"
  - "Katoen"
---

# Singly-Exponential Complexity for Probabilistic Pushdown $\mathrm{CaRet}$ Model Checking

## Primary Statement (Verbatim)

From Tobias Winkler, Christina Gehnen, and Joost-Pieter Katoen, *Model Checking Temporal Properties of Recursive Probabilistic Programs*, `arXiv:2111.03501v6` (submitted `2021-11-05`, updated `2023-12-14`, `cs.FL,cs.LO`; conference version: *FoSSaCS 2022*, `doi:10.1007/978-3-030-99253-8_23`; journal VoR: *LMCS* **19**(4:24), `2023-12-15`, `doi:10.46298/lmcs-19(4:24)2023`), §6 Conclusion (`6_conclusion.tex`, lines 10–11):

> "We conjecture that the upper bounds from Theorem~\ref{thm:resCaRet} are not tight due to the exponential blow up incurred by applying the VPA determinization from~\cite[Theorem~1]{vpGames}. Future work is thus to investigate whether the doubly-exponential complexity can be lowered to singly-exponential, e.g., by generalizing the automata-less algorithm from~\cite{DBLP:conf/qest/YannakakisE05}."

Referenced theorem (`5_caret.tex`, lines 43–48):

> "**Theorem (`thm:resCaRet`).** The quantitative and qualitative probabilistic CaRet model checking problems (Definition~\ref{def:caretDecisionProblems}) are decidable in $\mathrm{2EXPSPACE}$ and $\mathrm{2EXPTIME}$, respectively.
>
> Both problems are known to be $\mathrm{EXPTIME}$-hard [Yannakakis–Etessami 2005]."

### Definition (`3_ppda.tex`, lines 166–177)

> "Let $\mathrm{AP}$ be a finite set of atomic propositions, $\varphi$ be a CaRet formula over $\mathrm{AP}$, $\mathcal{M}$ be a pVPA with labels from the pushdown alphabet $\Sigma = 2^{\mathrm{AP}} \times \{\text{call}, \text{int}, \text{ret}\}$, and $\theta \in [0, 1] \cap \mathbb{Q}$. The *quantitative CaRet Model Checking problem* is to decide whether $\mathbb{P}(\{\rho \in \mathrm{Runs}_{\mathcal{M}} \mid \mathrm{lab}(\rho) \in L(\varphi)\}) \ge_? \theta$. The *qualitative* CaRet Model Checking problem is the special case where $\theta = 1$."

## Gate 1 Novelty Receipt (`2026-12-30T13:37Z`)

- `targets/` check: `NO_COLLISIONS`.
- `tools/novelty_grep.py 2111.03501 "resCaRet" "pPDA" "recursive probabilistic"`: only `watch/snapshots/isitsolved/claims.md:416` (`esparza-lmcs2006-ppda-unique-eq`, unrelated unique-equivalence problem).
- `tools/isitsolved_watch.py query 2111.03501`: `counts={}` (clear).
- `tools/arxiv_fetch.py query --id-list 2111.03501`: latest version is `2111.03501v6` (`2023-12-14`, `cs.FL,cs.LO`, matching *LMCS* 19(4:24), `2023-12-15`).
- `OpenCitations v2`:
  - LMCS `doi:10.46298/lmcs-19(4:24)2023`: **`count=2`** (`2025-11-23` `10.1007/978-3-032-11176-0_2` *Facing Uncertainty in AI*; `2024-11-13` `10.1007/978-3-031-75775-4_16` *Model Checking and Strategy Synthesis with Abstractions and Certificates*). `CrossRef`: `cites=3`.
  - FoSSaCS `doi:10.1007/978-3-030-99253-8_23`: **`count=11`** (includes self-citations `arXiv:2111.03501` and *LMCS* `19(4:24)`, so **9** external citers; `CrossRef`: `cites=8`). Titles checked for 7/9 external citers (`POPACheck` `2502.03956v2`, `Certificates for pPDA`, `PCTL Satisfiability for Infinite Binary Trees`, `On Certificates, Expected Runtimes...`, `Unifying Qualitative and Quantitative Safety...`, plus `2404.03515v4` *Model Checking Probabilistic Operator Precedence Automata*).
- `gh` read-only `search/code` for `"2111.03501"`: `26` hits (first 5 are `open-math-results` citations in `bertrand-concur2016.37-popvpa-diag` and `esparza-1001.0340-newton-sc-spp`, unrelated targets).
- **Residuals:** `OpenAlex filter=cites:` skipped (429 until tomorrow); `S2` batch returned 429. `search_web` confirms `arXiv:2404.03515v4` (Pontiggia–Bartocci–Chiari, *ACM TOCL 2026*) achieves `EXPTIME`/`EXPSPACE` only for the `POTLfχ` fragment of POTL on pOPA while explicitly citing `2EXPTIME` as still the best-known bound for probabilistic `CaRet` model checking (full text PDF not directly opened).

## Gate 2 Prior-Art Receipt (`2026-12-31`)

- Fetched and directly inspected full LaTeX eprint sources of citing papers `arXiv:2404.03515` (`1.1-related-work.tex`, `4-model-checking.tex`, `appendix.tex`: Pontiggia–Bartocci–Chiari, *Model Checking Probabilistic Operator Precedence Automata*, *ACM TOCL 2026*) and `arXiv:2502.03956` (`POPACheck`). `2404.03515` (`1.1-related-work.tex:49`) explicitly lists probabilistic `CaRet` on `pVPA` as `2EXPTIME` (`EXPTIME`-hard) / `2EXPSPACE`, and notes that past operators break single-pass separated automata (`4-model-checking.tex:218–222`, `appendix.tex:665–725`).
- Verified `watch/laif_dirs_20261231.txt` (0 hits) and targeted `search_web` queries: no prior resolution of singly-exponential probabilistic `CaRet` model checking on `pVPA` found.
- **Reported resolution (`2026-12-31`):** **YES (Conjecture Confirmed)** — qualitative probabilistic `CaRet` model checking on `pVPA` ($\mathbb{P} = 1$ and $\mathbb{P} > 0$) is **`EXPTIME`-complete** (Theorem 1), and quantitative probabilistic `CaRet` model checking ($\mathbb{P} \ge \theta$) is in **`EXPSPACE`** (Theorem 2), via caller-depth stratification alternating forward-deterministic caller extensions with backward-deterministic separated future graphs and a division-free unique-solution ETR system. Full proof in [PROOF.md](PROOF.md); AST-strict zero-float verifier in [verify.py](verify.py) (`RC=0`); Pass-2 blind Pro audit **`PASS`** in [AUDIT.md](AUDIT.md). Promoted to `RESULTS.md` (`status: reported`).
- **Gate 3 novelty receipt (`2026-12-31T09:45Z`):** **`G3_PASS`** in [notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md) (`2111.03501v6` latest; `OA W4389805083` `6/6` & `W3211740769` `11/11` w/ `include_xpac=true`, `S2 DOI=10`; `2404.03515v4` `1.1-related-work.tex:49` still lists `2EXPTIME`/`2EXPSPACE`; `2502.03956` clean; `LAIF=0`, `HX=0`, `novelty_grep`, `isitsolved`, `search_web` clean; residuals: *LMCS* VoR PDF not sep. compared, 9 cited non-arXiv PDFs unread, `S2 ARXIV 429`, `DC`/`ZN`/`FS`/`HAL`/`gh` skipped in lean pass).
