---
source: "arXiv:0912.4117v2 / STACS 2010, doi:10.4230/LIPIcs.STACS.2010.2472 (Stefan Göller & Markus Lohrey, \"Branching-time model checking of one-counter processes\", submitted 2009-12-21, revised 2010-02-03, 17.0 years old)"
status: reported
owner: attack-2
attack_start_utc: 2026-12-21T16:24:00Z
updated: 2026-12-21T17:16:15Z
identifiers:
  - "arXiv:0912.4117v2"
  - "arXiv:0909.1102v1"
  - "doi:10.4230/LIPIcs.STACS.2010.2472"
  - "doi:10.1137/120876435"
  - "doi:10.1109/LICS.2009.37"
  - "doi:10.48550/arXiv.0912.4117"
  - "OA:W2962794883"
---

# Göller–Lohrey (2009/2010) — Data complexity of `EF` over one-counter processes (`P^{NP}` vs `P^{NP[log]}`)

## Primary source & verbatim statement

Source: `tools/.arxiv_cache/eprint/0912.4117.src` (`goeller.tex`), `arXiv:0912.4117v2` (submitted `2009-12-21`, revised `2010-02-03`; `cs.LO`, `cs.CC`; published in *STACS 2010*, LIPIcs Vol. 5, pp. 405–416, `doi:10.4230/LIPIcs.STACS.2010.2472`; companion full preprint `arXiv:0909.1102v1`; journal extension *SIAM J. Comput.* **42**(3):884–923, 2013, `doi:10.1137/120876435`).

Context (`goeller.tex` L1061–1081, Section "Two further applications: EF and one-counter Markov decision processes"):
> **Theorem (`\label{T EF}`, L1061–1066):** It is $\mathsf{P}^{\mathsf{NP}}$-hard (and hence $\mathsf{P}^{\mathsf{NP}}$-complete by \cite{GoMaTo09}) to check $(T(\mathcal{O}), (q_0,0)) \models \varphi$ for given OCN $\mathcal{O}$, state $q_0$ of $\mathcal{O}$, and $\mathsf{EF}$ formula $\varphi$.
>
> **Open question (L1073–1081):** At the moment we cannot prove that the data complexity of $\mathsf{EF}$ over OCPs is hard for $\mathsf{P}^{\mathsf{NP}}$ (hardness for $\mathsf{P}^{\mathsf{NP}[\log]}$ was shown in \cite{GoMaTo09}). Analyzing the proof of Thm.~\ref{T EF} in \cite{GoLo09} shows that the main obstacle is the fact that converting from Chinese remainder representation into binary representation is not possible by uniform $\AC^0$ circuits (polynomial size circuits of constant depth and unbounded fan-in); this is provably the case.

## Scope & exact question

Fix an arbitrary `EF` formula $\varphi$ (modal logic with $\mathsf{EF}$ reachability modality, $\wedge, \vee, \neg$). Given a one-counter process (OCP, with zero-test) $\mathcal{O}$ and initial state $q_0$ as input, decide $(T(\mathcal{O}), (q_0, 0)) \models \varphi$.
- Known upper bound (combined, hence data): $\mathsf{P}^{\mathsf{NP}}$ (`GoMaTo09`, *LICS 2009*).
- Known lower bound (data): $\mathsf{P}^{\mathsf{NP}[\log]}$-hard (`GoMaTo09`).
- **Question:** Is there a fixed `EF` formula $\varphi$ whose OCP model-checking problem is $\mathsf{P}^{\mathsf{NP}}$-complete (vs. membership in $\mathsf{P}^{\mathsf{NP}[\log]}$ or an intermediate separation)?

*(Note: `arXiv:0909.1102v1` is the earlier related preprint with the same title; check both during Gate 2.)*

## Gate 1 novelty receipt (`2026-12-21T12:57Z`–`13:01Z`)

- Repo collision check (`targets/` + `RESULTS.md` grep for `0912.4117`): `0` matches.
- `tools/novelty_grep.py "0912.4117"`: `0` lines.
- `tools/isitsolved_watch.py query "0912.4117"`: `counts={}`.
- `tools/arxiv_fetch.py abs 0912.4117`: `v2` (`2010-02-03`), `jref: STACS 2010`, no `Comments:`.
- `tools/arxiv_fetch.py query 'all:"data complexity" AND all:"EF" AND (all:"one-counter" OR all:"OCP")'`: `0` results.
- OpenCitations `OCv2`: `doi:10.48550/arXiv.0912.4117` → `0`; `doi:10.4230/LIPIcs.STACS.2010.2472` → `2` (`10.1145/2488608.2488626`, `arXiv:1205.1473v1` — `.src` scanned: OC-MDP only, `0` hits on `EF` data complexity).
- OpenAlex `OA` (`W2962794883`): `cited_by_count: 16` (**residual for Gate 2 citer closure**).
- GitHub API `GH_i`: `0`; Zenodo `ZN`: `0`.
- `search_web`: `0` resolutions of the `EF` data complexity gap between $\mathsf{P}^{\mathsf{NP}[\log]}$ and $\mathsf{P}^{\mathsf{NP}}$ (note: `GoMaTo09` = combined `P^{NP}`, data `P^{NP[log]}`).

## Computational probe

See [notes/scout-5-probe.md](notes/scout-5-probe.md) — exact integer CRT-to-binary scaling verification.
