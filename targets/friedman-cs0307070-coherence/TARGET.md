---
source: "Friedman & Halpern, Artificial Intelligence 95(2):257-316 (Sep 1997), arXiv:cs/0307070v1, Section 4, frh1corr.tex:L4549-4627"
status: reported
owner: scout-1
updated: 2026-12-27T23:07:59Z
identifiers: ["arXiv:cs/0307070v1", "doi:10.1016/S0004-3702(97)00040-4", "CorpusId:1495763"]
---

# Full-$\mathcal{L}^{KCT}$ Coherence Theorem (`arXiv:cs/0307070`)

## Problem Statement (Verbatim Primary Source)

- **Paper:** Nir Friedman and Joseph Y. Halpern, *"Modeling Belief in Dynamic Systems, Part I: Foundations"*, *Artificial Intelligence*, Vol. 95, Issue 2, pp. 257–316 (September 1997; CrossRef-verified `10.1016/s0004-3702(97)00040-4`).
- **Preprint:** `arXiv:cs/0307070v1` (**29.3 yrs old** from *AIJ* Sep 1997 / **23.5 yrs old** from arXiv Jul 2003).
- **Source hashes:**
  - `cs_0307070.src` (`113409` bytes): `sha256:90aa8fc8fdbba1928703147ec70d0d00a559acb68b2e58933c7a5e7788339be6`
  - `frh1corr.tex` (`243821` bytes): `sha256:1f5dd08243ee33c3d0c87de40fa7741765be6dad2f9a9c84830d8707bed9f02b`

Excerpt from `frh1corr.tex:L4549–4627` (Section 4, *"Plausibility and Time"* / `SEC:PRIOR-PROP`):

```latex
\Thm\label{thm:coherence}
Let $\A$ be a subset of $\{ \QUAL, \NORM, \REF, \RANK \}$ and
let $\Sys$ be a coherent synchronous system satisfying perfect recall, CONS,
    and $\A$. Then there is a synchronous system $\Sys'$
    satisfying perfect recall, PRIOR, and $\A$, and a mapping $f:\R
\mapsto
    \R'$ such that for all temporally linear formulas $\phi\in\L^{KCT}$,
    we have $(\Sys,r,m)\sat \phi$ if and only if $(\Sys',f(r),m) \sat \phi$.
\eThm
...
Can we extend \Tref{thm:coherence} to the full language?
We conjecture that \Tref{thm:coherence} actually holds for all
    $\phi\in\L^{KCT}$, not just temporally linear formulas.
This conjecture implies that a formula is valid with
    respect to synchronous systems satisfying perfect recall, CONS,
    and PRIOR
    if and only if it is valid with respect to synchronous coherent
    systems satisfying CONS
and perfect recall. That is, except for
COH and C9, we do not get any new properties by assuming PRIOR
and CONS.
```

*(Note: blank `%`-only comment lines from the original TeX source are omitted above.)*

> **Explicit Scope Note:** Only Theorem `thm:coherence` for $\mathcal{A} \subseteq \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$ (extended from temporally linear formulas to all of $\mathcal{L}^{KCT}$) and its validity corollary (`L4607–4618`) are claimed. `SDP` and `UNIF` (discussed separately at `L4629` and `thm:coherence-UNIF`, `L4688`) are **not** claimed.

## Definitions Anchored in Primary Source

- `frh1corr.tex:L1021–1071`: plausibility space $(W, \mathcal{F}, \mathrm{Pl})$, `A1`, pointed poset $(D, \le_D)$.
- `frh1corr.tex:L1508–1509`: `QUAL` (`A2` + `A3`).
- `frh1corr.tex:L1736–1747`: semantics of $\phi \Rightarrow_i \psi$ and $K_i\phi$.
- `frh1corr.tex:L2153–2228, L2358–2363`: `CONS`, `NORM`, `REF`, `RANK`.
- `frh1corr.tex:L3243–3264`: $\mathcal{L}^{KCT}$ and `Next` ($\bigcirc$).
- `frh1corr.tex:L3668–3670, L3804–3809, L3853–3859`: perfect recall, time-$m$ projection, `PRIOR`.
- `frh1corr.tex:L4421–4428`: coherence of a synchronous system.
- `frh1corr.tex:L5927–6073`: ordinal lexicographic combination $\bigoplus_{k < \lambda} S_k$ and `Lemma lem:Plex`.

## Outcome & Deliverables

- **Verdict:** **PROVED** (exact statement for all $\mathcal{A} \subseteq \{\mathrm{QUAL}, \mathrm{NORM}, \mathrm{REF}, \mathrm{RANK}\}$ and all $\phi \in \mathcal{L}^{KCT}$, all $r \in \mathcal{R}$, and all $m \in \mathbb{N}$).
- **Proof:** [PROOF.md](PROOF.md) replaces Friedman & Halpern's frozen runs $\mathcal{R}^l$ with **binary-tree peeling** $\mathcal{R}' = \{r^{(\sigma)} : r \in \mathcal{R},\ \sigma \in (\{0,1\}^\omega)^n\}$, where every run $r^{(\sigma)}$ simulates $r$ faithfully at all times $m \in \mathbb{N}$, agent $i$'s local state reveals $\sigma_i[0..m-1]$, and $\mathcal{P}'_{(r^{(\sigma)}, i)} = \bigoplus_{k < \lambda} S_k$ ($\lambda = \omega$ if $\mathrm{REF} \notin \mathcal{A}$; $\lambda = \omega+1$ with singleton $S_\omega = (\{r^{(\sigma)}\}, \mathrm{Pl}_\omega)$ if $\mathrm{REF} \in \mathcal{A}$) places a copy of $\mathcal{P}_i(r, k)$ on the flipped-bit slice $\tau_{k,i}(\sigma)$. Also rigorously covers Subcase 2b ($\mathrm{QUAL} \notin \mathcal{A}$, $\mathrm{Pl}_m(A^m_1) = \mathrm{Pl}_m(A^m_2) = \bot_m$).
- **Exact verifier:** [verify.py](verify.py) (zero imports, zero floats, zero `/`, `//`, `**`, `%`), run via:
  ```
  .venv/bin/python -B -W error -u targets/friedman-cs0307070-coherence/verify.py
  PASS (4 coherent multi-agent/non-QUAL/non-RANK/REF/non-NORM systems verified)
  ```
  AST audit: `IMPORTS: [] FLOATS: [] AST_BAD_OPS: [] AST_BAD_CALLS: []`.

## Gate 1 Novelty Receipt (`2026-12-23T00:56–01:01Z`)

- **`targets/` collision check:** `ls targets | grep -i -E "friedman|0307070|coherence"` -> no prior `cs/0307070` directory; `tools/novelty_grep.py "0307070" "thm:coherence" "frh1" "temporally linear"` -> `0` hits across `453` files.
- **IsItSolved:** `tools/isitsolved_watch.py query "Friedman Halpern coherence PRIOR" --no-fail` -> `0` hits (`counts={}`).
- **CrossRef (`10.1016/s0004-3702(97)00040-4`):** `200 OK`, verified *Artificial Intelligence* 95(2):257–316, Sep 1997.
- **Semantic Scholar (`ARXIV:cs/0307070`):** `87` citations fetched and title-scanned; zero papers claim to extend `thm:coherence` from temporally linear formulas to full $\mathcal{L}^{KCT}$.
- **OpenCitations v2 (`doi:10.1016/s0004-3702(97)00040-4`):** `39` citations.
- **arXiv:** `all:"temporally linear" AND all:"PRIOR" AND all:"plausibility"` -> `0` results; `all:"coherent synchronous" AND all:"plausibility"` -> `0` results.
- **DataCite / Zenodo / HAL / GitHub / HuggingFace / Figshare:** `DC: 0`, `HAL: 0`, `HX: []`, `FS`: empty, `GH: 0`, `ZN`: unrelated.
- **OpenAlex:** HTTP `429` globally.
- **Web search:** `"Friedman" "Halpern" "temporally linear" "PRIOR" "CONS" "coherent"` and `"Modeling Belief in Dynamic Systems" "PRIOR" "coherent" "temporally linear" OR "KCT"` -> no resolution found.
