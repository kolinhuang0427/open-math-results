# `fernandez-gil-1404.6566-alc-tmin-complexity`

- **source:** Oliver Fernández Gil, *"On the Non-Monotonic Description Logic $\mathcal{ALC}+T_{\mathsf{min}}$"*, `arXiv:1404.6566v1` (`[cs.AI]`, Apr 2014; *15th International Workshop on Non-Monotonic Reasoning, NMR 2014*), *"Conclusions and Future Work"*, `paper.tex:879–883`
- **status:** reported
- **owner:** scout-10
- **updated:** 2026-12-31T06:03:00Z
- **identifiers:** `1404.6566`, `Fernandez Gil`, `ALC+Tmin`, `non-monotonic description logic`, `typicality`, `NExpNP`, `co-NExpNP`, `concept-circumscription`, `NMR 2014`

## Verbatim Statement (`arXiv:1404.6566v1`, `paper.tex:879–883`)

> "As possible future work, the exact complexity for reasoning in $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ still remains open. It would be interesting to see if it is actually possible to improve the $\mathrm{NExp}^{\mathrm{NP}}(\mathrm{co}\text{-}\mathrm{NExp}^{\mathrm{NP}})$ upper bounds. If that were the case, there is a possibility to identify a corresponding fragment from *concept-circumscribed* knowledge bases with a better complexity than $\mathrm{NExp}^{\mathrm{NP}}(\mathrm{co}\text{-}\mathrm{NExp}^{\mathrm{NP}})$."

*(Here $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ is the non-monotonic description logic with preferential semantics and minimization of atypical instances, as defined in Giordano, Gliozzi, Olivetti & Pozzato AIJ 2013 and recalled in `arXiv:1404.6566v1`.)*

## Resolution
- **SOLVED (tight lower bounds — upper bounds cannot be improved)** in [`PROOF.md`](PROOF.md).
- In $\mathcal{ALC}+\mathbf{T}_{\mathsf{min}}$ (single typicality operator $\mathbf{T}$, strict syntax of `paper.tex:176–198`, **no nominals**), concept satisfiability is **$\mathsf{NExp}^{\mathsf{NP}}$-complete**, and subsumption and instance checking are **$\mathsf{co\text{-}NExp}^{\mathsf{NP}}$-complete** (Theorem 1).
- Proved via a single polynomial-time direct reduction from $\exists\forall$-$2^n$-Grid Tiling ($\Sigma_2^{\mathsf{EXP}}$-complete) using abnormality-signature pigeonhole lockdown: $4n+4$ minimized concepts $\mathcal{L}_{\mathbf{T}}$ with ABox anchors $c_Z$ ($\mathbf{T}(Z) \sqsubseteq \neg D$) assign pairwise incomparable abnormality signatures to all $2^{2n}$ tree leaves and lock all $2^{2n}-1$ internal nodes, pinning the existential row-$0$ string $W$, enforcing exact $2^n \times 2^n$ grid confluence without nominals, and forcing $\mathsf{Root}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$ in every minimal model (finite or infinite).
- **Verification:** `.venv/bin/python -B -W error -u targets/fernandez-gil-1404.6566-alc-tmin-complexity/verify.py` exits `0` and prints `PASS` (zero-float, division-free, pure stdlib, AST-clean).

## Gate 1 Novelty Receipt (`2026-12-30T15:31Z`)
- `ls targets/`: no prior target for `1404.6566` or `fernandez-gil`.
- **Citations:** no DOI on arXiv (NMR 2014 workshop paper); `S2` returned HTTP 429 and `OA filter=cites:` skipped (429 until tomorrow) — **citation count unverified externally, flagged for Gate 2 before any deep attack** (low-profile workshop paper without journal DOI).
- `tools/novelty_grep.py "1404.6566" "ALC+Tmin"`: 0 hits across 1,207 files.
- `tools/isitsolved_watch.py query "1404.6566"`: 0 hits.
- `gh api search/code` (read-only): `lefttosolve2/open-math-agents` = `0`, `suii00/2026-zushi-math-workshop-public` = `0` for `"1404.6566"`.
- `search_web`: checked `"1404.6566" OR "ALC+Tmin" "NExpNP" OR "ExpTime" "Giordano" "Gliozzi" "Olivetti" "Pozzato"`; no paper matching/improving the `NExp^{NP}`/`co-NExp^{NP}` bounds surfaced (verify Giordano–Gliozzi–Olivetti–Pozzato / Bonatti–Lutz–Wolter 2014–2026 before attacking).
