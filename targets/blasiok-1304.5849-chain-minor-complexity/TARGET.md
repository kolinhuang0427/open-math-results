---
source: "arXiv:1304.5849v1 (Jaroslaw Blasiok and Marcin Kaminski, IPEC 2013 / Algorithmica 79(3):698-707, 2017)"
status: reported
owner: scout-5
updated: 2026-12-21T21:08:13Z
identifiers:
  - "arXiv:1304.5849v1"
  - "doi:10.1007/978-3-319-03898-8_8"
  - "doi:10.1007/s00453-016-0220-1"
  - "doi:10.1006/jctb.1995.1045"
---

# Target: Exact Complexity of Chain Minor & Chain Minor Witness Verification

## Primary Metadata
- **Paper:** Jarosław Błasiok and Marcin Kamiński, *"Chain minors are FPT"*, `arXiv:1304.5849v1` (submitted `2013-04-22T06:22:34Z`; `Comments:` empty, `Journal-ref:` empty on arXiv; published in *IPEC 2013*, LNCS 8246, pp. 78–83, `doi:10.1007/978-3-319-03898-8_8`, and *Algorithmica* 79(3), pp. 698–707, print `2017-11` / online `2016-10-20`, `doi:10.1007/s00453-016-0220-1`; categories `cs.DS, cs.DM`). Primary origin: Jens Gustedt, PhD thesis (TU Berlin, 1992) & *JCTB* 65(1):111–124 (1995), `doi:10.1006/jctb.1995.1045`.
- **Age:** 13.7 years since `arXiv:1304.5849v1` (34 years since Gustedt's 1992 PhD thesis).

## Verbatim Definitions (`chainminors.tex` L88–L90)
> `88:` A finite partially ordered set (\emph{poset}) is a pair $(V, <)$ where $V$ is a finite set and $<$ is a binary relation on $V$ that is transitive, irreflexive, and antisymmetric. A \emph{chain} in a poset is a sequence of elements $(v_1, v_2, \ldots v_n)$, $v_i \in V$ such that $v_i < v_j$, for all $1 \leq i < j \leq n$.
>
> `90:` Given two finite posets $P=(V_P, <_P)$ and $Q=(V_Q, <_Q)$, we say that $P$ is a {\it chain minor} of $Q$ ($P \preceq Q$) if and only if there exists a partial function $f: V_Q \longrightarrow V_P$ with a property that for every chain $(c_1, c_2, \ldots, c_n)$ in $P$ there is a chain $(c'_1, c'_2, \ldots c'_n)$ in $Q$ such that $f(c'_i) = c_i$. In this case, $f$ a {\it witness} for $P \preceq Q$ and we write $P \preceq^f Q$. It is easy to check that $\preceq$ is a quasi-order (transitive and antisymmetric). One can easily check that if $V_P \subseteq V_Q$ and $<_P$ is induced by $<_Q$ (that is, $P$ is subposet of $Q$), then $P$ is also a chain minor of $Q$.

*(Also `chainminors.tex` L79: "The {\sc Chain minor} problem is to decide, given two posets $P$ and $Q$, whether $P$ is a chain minor of $Q$... Note that it is not known whether {\sc Chain Minor} is NP-complete. There is no obvious nondeterministic polynomial-time algorithm for that problem, except for a very simple case --- Gustedt in his PhD thesis has proved that {\sc Chain Minor} is NP-complete when restricted to posets of height at most 3.")*

## Verbatim Open Problem (`chainminors.tex` Section 4, L198 & *Algorithmica* 79(3) VoR Section 5, Item 3)
> `chainminors.tex` L198 (`\section{Conclusions}` starts at L185):
> \item Let us recall that Gustedt showed in \cite{Gustedt} that the \textsc{Chain Minor} problem is NP-hard but it is not known whether the problem is NP-complete. This is an interesting question. In particular, given two posets $P$, $Q$ and a function $w: Q  \longrightarrow P$, is there a polynomial-time deterministic algorithm deciding whether $w$ is a witness for $P\preceq Q$? Such algorithm would naturally give rise to an NP algorithm for \textsc{Chain Minor}.\medskip

> *Algorithmica* 79(3):698–707 (2017) CC-BY 4.0 VoR, Section 5 (*Conclusions*), Item 3:
> 3. What can we say about complexity of the Chain minor problem? It would be particularly interesting to see that it is $\varSigma^P_2$-complete, as the number of known complete problems for this class is relatively small—especially when compared to a huge number of NP-complete problems. Nevertheless even the proof that this problem is co-NP-hard would be valuable as well—such a proof, together with a known NP-hardness, would give a strong argument that this problem in fact is neither in NP nor in co-NP.

## Gate 1 Novelty Check Receipt (`2026-12-21T18:22–18:34Z`)
- `tools/novelty_grep.py "1304.5849" "chain minor" "Chain Minor" "Gustedt"`: **0 hits** across 345 files.
- `tools/isitsolved_watch.py query --no-fail "chain minor" "1304.5849"`: `1304.5849` **0 hits**; `chain minor` 22 unrelated substring reports.
- `tools/arxiv_fetch.py query 'all:"chain minor"'`: `total_results: 1` (`1304.5849v1` only).
- **DataCite** (`api.datacite.org/dois`): `"1304.5849"` = 0; `"chain minor" AND "poset"` = 1 (self `10.48550/arxiv.1304.5849`); `"chain minors" AND "NP-complete"` = 0; `"chain minor" AND "Sigma"` = 0; `"chain minor" "polynomial hierarchy"` = 0; `"10.1007/s00453-016-0220-1"` = 0; `"10.1007/978-3-319-03898-8_8"` = 0.
- **Zenodo** (`zenodo.org/api/records`): `"1304.5849"` = 0; `"chain minor" AND "poset"` = 0; `"chain minors" AND "posets"` = 0.
- **GitHub issues** (`api.github.com/search/issues`): `1304.5849` = 0; `"Blasiok" "Kaminski"` = 0; `"10.1007/s00453-016-0220-1"` = 0; `"chain minor" "Gustedt"` = 2 (unrelated Rust/shell issues).
- **OpenCitations v2**: `10.1007/978-3-319-03898-8_8` = 0 citers; `10.1007/s00453-016-0220-1` = 0 citers.
- **OpenAlex**: `W2532249214` (`10.1007/s00453-016-0220-1`) has `cited_by_count: 1` (citer list query returned HTTP 429 — residual for Gate 2!).
- **Semantic Scholar**: `ARXIV:1304.5849` returned HTTP 429; `DOI:10.1007/s00453-016-0220-1` HTTP 400; `DOI:10.1007/978-3-319-03898-8_8` HTTP 404 (residual for Gate 2!).
- **`search_web` / WRS**: no prior `coNP`-completeness of `Chain Minor Witness` or `Σ₂^p`-completeness of `Chain Minor` found. Residual for Gate 2: inspect the 1 OpenAlex citer of `W2532249214` and check Gustedt (1992/1995) & *Algorithmica* 79 (2017) citers.

## Result Summary
Settled in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/blasiok-1304.5849-chain-minor-complexity/PROOF.md) and checked by [verify.py](file:///Users/kolin/Documents/open-math/targets/blasiok-1304.5849-chain-minor-complexity/verify.py):
1. **Theorem 1:** $\mathrm{Chain Minor}$ is **$\Sigma_2^p$-complete** (hence not in $\mathrm{NP}$, and not $\mathrm{NP}$-complete, unless $\mathrm{NP} = \mathrm{coNP}$, i.e., $\Sigma_2^p = \mathrm{NP}$).
2. **Theorem 2:** $\mathrm{Chain Minor Witness}$ (deciding whether $P \preceq^w Q$ for given posets $P, Q$ and partial function $w: V_Q \to V_P$) is **$\mathrm{coNP}$-complete** (hence has no deterministic polynomial-time algorithm unless $\mathrm{P} = \mathrm{NP}$).
