---
title: "A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs — Weak NP-hardness of #DDCC"
source: "arXiv:1604.06302v3 (submitted 2016-04-21, revised 2018-01-31); IPEC 2016 (LIPIcs 63:10:1–10:14, 2017, doi:10.4230/LIPIcs.IPEC.2016.10); Algorithmica 81(4):1584–1614 (April 2019, doi:10.1007/s00453-018-0494-6)"
status: reported
reported_utc: 2026-12-29T11:29:00Z
owner: scout-3
updated: 2026-12-29T11:29:00Z
identifiers: ["arXiv:1604.06302", "arXiv:1604.06302v3", "doi:10.4230/LIPIcs.IPEC.2016.10", "doi:10.1007/s00453-018-0494-6", "OA:W2537300886", "S2:198088ee52688204843630bf05f94fe8016ec735", "DBLP:journals/algorithmica/BredereckFKMNN19"]
---

# Target: Weak NP-hardness of Numbers Only Digraph Degree Constraint Completion (`#DDCC`)

## Primary Source & Exact Metadata

- **Authors:** Robert Bredereck, Vincent Froese, Marcel Koseler, Marcelo Garlet Millani, André Nichterlein, Rolf Niedermeier
- **Title:** *A Parameterized Algorithmics Framework for Degree Sequence Completion Problems in Directed Graphs*
- **Preprint:** `arXiv:1604.06302v3` (submitted `2016-04-21`, revised `2018-01-31`, `cs.DM`; cached eprint `tools/.arxiv_cache/eprint/1604.06302.src`, SHA-256: `27c21e395668fb074fb5f7ae9d767bdc58dff4f27eda67763a6c86d6208a53b5`; source file `directed-degree-completion-arxiv.tex`).
- **Conference VoR:** *IPEC 2016*, *LIPIcs* 63:10:1–10:14 (2017), `doi:10.4230/LIPIcs.IPEC.2016.10`.
- **Journal VoR:** *Algorithmica* 81(4):1584–1614 (April 2019; online 2018-08-21), `doi:10.1007/s00453-018-0494-6`.
- **Note on sibling target:** `targets/bredereck-1604.06302-da-fpt-delta/` (`scout-5`) addresses a separate open question from Section 4.3 (`L1809`, FPT of `DA` w.r.t. $\Delta_D$). This target settles only the `#DDCC` weak NP-hardness conjecture in Section 4.1 (`L1150`).

## Verbatim Problem Statement & Conjecture (`directed-degree-completion-arxiv.tex`)

Macros (`L190–191`, `L203`, `L205–206`):
> `\newcommand{\numO}{\textsc{\#}}`
> `\newcommand{\numOlong}{\textsc{Numbers Only}\xspace}`
> `\newcommand{\DDCClong}{\textsc{Digraph Degree Constraint Completion}\xspace}`
> `\newcommand{\nDDCClong}{\numOlong \DDCClong}`
> `\newcommand{\nDDCC}{\numO\DDCC}`

Definition of `#DDCC` (`L1138–1146`):
> ```latex
> \begin{problemdef}
>     \problemtitle{\textsc{\nDDCClong} (\nDDCC)}
>     \probleminput{A sequence $\sigma = (c_1,d_1),\ldots,(c_n,d_n)$ of~$n$ nonnegative integer tuples,
>                   a positive integer~$s$, and
>                   a ``tuple list function'' $\tau\colon \{1,\ldots,n\} \rightarrow 2^{\{0,\ldots,r\}^2}$.}
>     \problemquestion{Is there a sequence $\sigma' = (c'_1,d'_1),\ldots,(c'_n,d'_n)$
>                      such that $\sum_{i=1}^n (c'_i-c_i) = \sum_{i=1}^n (d'_i-d_i) = s$, and
>                      $c_i \le c'_i$, $d_i \le d'_i$, and $(c'_i, d'_i)\in\tau(i)$ for all $1 \le i \le n$?}
> \end{problemdef}
> ```

Conjecture (`L1148–1154`):
> ```latex
> \nDDCC can be solved in pseudo-polynomial time by a dynamic programming algorithm.
> Note that pseudo-polynomial time is sufficient for our purposes since all occurring numbers will be bounded by~$O(n^2)$ when creating the \nDDCC instance from the given \DDCC instance.
> (In fact, we conjecture that \nDDCC is weakly NP-hard and a reduction from \textsc{Partition} should be possible as in the case for \nDA in \cref{sec:DA}, \cref{thm:nDAhard}.)
>
> \begin{lemma}\label[lemma]{lem:nDDCC-poly}
> \nDDCC is solvable in $O(n(sr)^2)$ time.
> \end{lemma}
> ```

Reference definition of `Partition` in the same paper (`L1615–1619`):
> ```latex
> \begin{problemdef}
> 	\problemtitle{\textsc{Partition}}
> 	\probleminput{A multiset~$A=\{a_1,\ldots,a_n\}$ of positive integers that sum up to~$2B$.}
> 	\problemquestion{Is there a subset~$A'\subset A$ whose elements sum up to~$B$?}
> \end{problemdef}
> ```

*(Explicit non-claims: we do NOT settle the complexity of `#DA` on digraph-realizable instances (`L1656`), nor `DA` FPT w.r.t. $\Delta_D$ (`L1809`), nor weighted variants (`L1828`). Also, `#DDCC` with numbers bounded by $\operatorname{poly}(n)$ — such as instances originating from `DDCC` — remains in `P` by Lemma `lem:nDDCC-poly`.)*

## Gate 1 Novelty Check Receipt (UTC: `2026-12-23T00:45Z–00:49Z`)

- **Local check:** No prior `nddcc` directory in `targets/`; `targets/bredereck-1604.06302-da-fpt-delta/` is a different problem (`DA` FPT w.r.t. $\Delta_D$).
- **`tools/novelty_grep.py`:** `0` relevant hits for `1604.06302` / `nDDCC`.
- **`tools/isitsolved_watch.py query --no-fail`:** `1604.06302`, `nDDCC`, `nDA`, `Froese`, `Nichterlein`, `Niedermeier`, `Bredereck`, `Koseler`, `Millani`, `DDCC` — all `counts={}`.
- **`tools/arxiv_fetch.py query`:** `'all:nDDCC OR (ti:"Degree Sequence Completion" AND au:Bredereck)'` (`--max-results 10`) returned `total_results: 1` (`1604.06302v3` itself).
- **CrossRef:** `10.1007/s00453-018-0494-6` (`2` citations); citer metadata inspected for `10.1007/s10115-018-1251-5` (*k-Degree anonymity on directed networks*) and `10.1002/cpe.7226` (*Towards publishing directed social network data with k-degree anonymization*) — both applied anonymization works.
- **OpenCitations v2 (`doi:10.1007/s00453-018-0494-6`):** `2` citers (`10.1007/s10115-018-1251-5`, `10.1016/j.cosrev.2023.100556`).
- **Cached citer inspection (`arXiv:2001.06867v2` / *Comput. Sci. Rev.* 2023 survey `10.1016/j.cosrev.2023.100556`):** `anonymization-degrees.tex` (`L78–83`, `L271–276`) mentions `DDCC` ($O(r^5)$ kernel) and `DDCSC` only; zero mention of `#DDCC` or its weak NP-hardness.
- **OpenAlex:** `W2537300886`, `cited_by_count=4`.
- **DataCite:** `2` hits (self: `LIPIcs.IPEC.2016.10` and `arXiv:1604.06302`).
- **Zenodo:** `0` hits; **HAL:** `0` hits; **Figshare:** `1` unrelated (`33476293`).
- **GitHub:** `1` repo (`NDDGG/nddcc-showcase`) and `1` issue (`alexmojaki/futurecoder#264`), checked via `search_web` — no public proof/match (unrelated).
- **`search_web`:** Queried `"nDDCC" OR "10.1007/s00453-018-0494-6" "NP-hard" OR "Partition" OR "weakly"` and `"Numbers Only Digraph Degree Constraint Completion" OR "#DDCC" "NP-hard" OR "Partition"` — no published settlement found.
- **Disclosed residuals (for Gate 2):** `OpenAlex filter=cites:W2537300886` returned daily-budget limit (`resets at 04:40 UTC`); `Semantic Scholar ARXIV:1604.06302/citations` returned HTTP `429`; *Algorithmica* 2019 VoR (`10.1007/s00453-018-0494-6`) is paywalled; *IPEC 2016* `LIPIcs` PDF (`10.4230/LIPIcs.IPEC.2016.10`) was not fetched (superseded by `arXiv:1604.06302v3`, `2018-01-31`); remaining non-arXiv citers in `OA` (`4` total) beyond the two `CrossRef`-inspected citers and `2001.06867v2` remain for Gate 2.

## Settlement Summary

**PROVED: YES (`#DDCC` is weakly NP-complete).** Both a direct 3-line binary-encoded reduction from `Partition` (with $|\tau(i)| = 2$, $s = B$, $r = \max_i a_i$) and a strengthened reduction satisfying constant $\tau(i) \equiv T$, strictly positive pairwise-distinct input tuples $(c_i, d_i)$, and pairwise-distinct target tuples in $T$ prove NP-hardness. Together with membership in `NP` and the pseudo-polynomial $O(n(sr)^2)$ DP algorithm of Lemma `lem:nDDCC-poly`, `#DDCC` is weakly NP-complete. See [PROOF.md](PROOF.md) and [verify.py](verify.py).
