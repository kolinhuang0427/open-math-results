---
source: "arXiv:1302.3309v2 (cs.GT) — Georgios Askalidis, Nicole Immorlica, Emmanouil Pountourakis, 'Socially Stable Matchings', Section 'Conclusions and Future Work' (conclusion.tex L7)"
status: reported
reported_utc: 2026-12-29T10:18:43Z
owner: scout-5
updated: 2026-12-21T23:34:00Z
identifiers:
  - arXiv:1302.3309
  - arXiv:1302.3309v2
  - doi:10.48550/arXiv.1302.3309
  - arXiv:1303.2041
  - doi:10.1007/978-3-642-40104-6_8
  - OA:W2104372291
---

# Target: `Soc-Stable` on Connected Spanning Bipartite Trees (with a One-Sided Master Preference List)

## Primary Source Metadata
- **Paper:** Georgios Askalidis, Nicole Immorlica, Emmanouil Pountourakis, *"Socially Stable Matchings"*, `arXiv:1302.3309v2` (`cs.GT`).
  - `[v1]` Thu, 14 Feb 2013 04:37:06 UTC (26 KB)
  - `[v2]` Sat, 23 Feb 2013 21:03:05 UTC (15 KB)
  - `Comments:` `12 pages`
  - `Journal-ref:` absent on arXiv abs page
  - `DOI:` `10.48550/arXiv.1302.3309`
- **Distinct companion paper:** Georgios Askalidis, Nicole Immorlica, Augustine Kwanashie, David F. Manlove, Emmanouil Pountourakis, *"Socially stable matchings in the Hospitals / Residents problem"*, `arXiv:1303.2041v3` (`cs.GT`), *WADS 2013*, LNCS, `doi:10.1007/978-3-642-40104-6_8` (cites `AIP13` separately; solves `(2, ∞)-MAX SMISS`, constant `|U|`, and constant `|A|`, leaving trees and master lists unaddressed).

## Verbatim Problem Statement (`arXiv:1302.3309v2`)

From `conclusion.tex` L2–L7:
> `\section{Conclusions and Future Work}`
> ...
> `A lot of interesting future directions arise from this work. First of all it would be interesting to see special cases of the social graph $G$ and/or the preferences of the agents for which the {\sc Soc-Stable} problem is polynomial-time solvable. We believe that when the graph is a tree as well as when there is a master preference list in at least one side of the market, the problem becomes polynomial-time solvable.`

From `prelim.tex` L3, L5, L7, L9, L13, L17 (exact model definition):
> `The agents of a standard matching market are partitioned into two sets: a set of men $M$ and a set of women $W$. Each man $m\in M$ has a strict preference order $\succ_m$ over $W\cup\{m\}$, and each woman $w\in W$ has a strict preference order $\succ_w$ over $M\cup \{w\}$.  We say that an agent $a$ prefers $b$ to $b'$ if $b\succ_a b'$, and that $a$ prefers being unmatched to being matched with $b$ if $a\succ_a b$.  The set of agents $\{b:a\succ_a b\}$ are said to be {\it unacceptable} to $a$; the remaining agents $\{b:b\succ_aa\}$ are said to be {\it acceptable}.`
>
> `In addition to this standard input, we augment the model to take into account social ties between the men and women.  We respresent these social ties by a bipartite graph $G=(M\cup W,E)$ which we call the {\it social graph}.  We say $(m,w)$ are friends if $(m,w)$ is an edge in $G$, and interpret this to mean that agents $m$ and $w$ have a direct channel of communication.  Note that there is no correlation between the social graph and the preferences: even if $(m,w)$ is not an edge in $G$, it can be that $m$ and/or $w$ prefer each other to being single and/or to being matched to other candidates.`
>
> `A matching $\mu$ is a function mapping $M\cup W$ to itself such that $\mu(m)=w$ if and only if $\mu(w)=m$.  If for some agent $a$, $\mu(a)=a$, then we say that agent $a$ is {\it single} in matching $\mu$.  The cardinality of a matching is the number of matched (i.e., not-single) agents.`
>
> `A matching $\mu$ is {\it individually rational} if, for all agents $a$ such that $\mu(a)\not=a$, $\mu(a)\succ_a a$, i.e., $a$ prefers his or her assigned match to being single.   A pair $(m,w)$ are a {\it blocking pair} for a matching $\mu$ if $w\succ_m\mu(m)$ and $m\succ_w\mu(w)$, i.e., if they both strictly prefer each other to their assigned matches.`
>
> `We say a pair $(m,w)$ are a {\it social blocking pair} for a matching $\mu$ if $(m,w)$ are a blocking pair for $\mu$ and $(m,w)$ is an edge in the social graph $G$.  Similar to stable matchings, we define a matching $\mu$ to be {\it socially stable} if it is individually rational and has no social blocking pairs.`
>
> `Given a set of preferences $\{\succ_m \mid m\in M\}$ and $\{\succ_w \mid w\in W\}$, and a social graph $G=(M\cup W, E)$, find a maximum-cardinality socially stable matching. We call this the \textsc{Soc-Stable} problem.`

*(Note: `prelim.tex` L7 defines cardinality as the number of matched agents, while `nphard.tex` L81 writes $|\mu| = n - |S| + 2|S| = n + r$ for the number of matched pairs; since the two differ by a constant factor of $2$, maximizing either is identical. Our proof targets a perfect matching of size $N$ pairs = $2N$ matched agents.)*

## Settlement Summary (Rescoped after Gate 2 Prior-Art Discovery)
- **Prior art credited (`Kwanashie 2015`):** Augustine Kwanashie's 2015 Glasgow PhD thesis (*"Efficient algorithms for optimal matching problems under preferences"*, `https://theses.gla.ac.uk/6706/`, `S2 CorpusId:123930371`) **already disproved** the standalone one-sided master-list conjecture in `conclusion.tex` L7 — proving `COM SMISS` is `NP`-complete with a one-sided strict master list (`Thm 5.3.3`, pp. 84–85) and even two-sided strict master lists (`Thm 5.3.4`, pp. 85–86) while keeping the social graph $G$ of maximum degree $1$ — and also proved `COM SMISS` is `NP`-complete with lists of length $\le 3$ and a disconnected max-degree-$1$ matching/forest $G$ (`Thm 5.3.1`, pp. 80–83). We do **not** claim the standalone master-list conjecture or disconnected-forest hardness as new.
- **Novel verdict (connected spanning tree):** **FALSE** (assuming $\mathrm{P} \neq \mathrm{NP}$). We prove in `PROOF.md` that the decision version of `Soc-Stable` is **`NP`-complete** (hence the optimization problem is `NP`-hard, and not polynomial-time solvable unless `P = NP`) even when:
  1. the social graph $G = (M \cup W, E)$ is a **connected spanning bipartite tree** of diameter at most $4$ (exactly $4$ for $n, m \ge 1$) with every edge of $G$ mutually acceptable and every agent having a non-empty acceptable list; and
  2. (simultaneously, reproving a weaker 1-sided form alongside the connected tree) **all men's strict preference lists** are induced by a **single strict master preference list** $\succ_{\mathrm{master}}$ over $W$ (both over acceptable agents and, placing each man's self between his acceptable and unacceptable women, over unacceptable agents as well).
- Our direct, self-contained polynomial-time reduction from `3-SAT` produces an instance with $|M| = |W| = N := 3n + 3m + 2$ where a socially stable matching of $N$ matched pairs ($2N$ matched agents) exists if and only if the input formula $\phi$ is satisfiable.
- Incomplete preference lists (unacceptable agents) are inherent to `Soc-Stable` as defined in `prelim.tex` L3 and used in `nphard.tex` L68–L71 (with complete lists, any Gale–Shapley stable matching matches $\min(|M|, |W|)$ pairs with no blocking pairs at all, trivially achieving the maximum possible matching cardinality).

## Gate 1 Novelty Receipt (UTC `2026-12-21T23:15Z–23:23Z`)
- Local workspace: `targets/*1302.3309*` empty; `RESULTS.md` 0 hits; `tools/isitsolved_watch.py query "1302.3309"` -> 0 hits; `tools/novelty_grep.py` -> 0 hits.
- `DataCite` (`query=1302.3309` and `query=1303.2041`): 0 hits each.
- `GitHub` (`search/issues?q=1302.3309`): 0 hits.
- `Palomar` CC0 API (`q=socially+stable`): 0 entries.
- `Zenodo`: returned `None` (no record hit; retry in Gate 2 if desired).
- `HAL` (`socially stable matching tree`, `socially stable matching master list`, `Soc-Stable master`): 0 hits each.
- `OpenCitations` v2 for `doi:10.1007/978-3-642-40104-6_8`: 14 citing papers fetched and every title inspected via CrossRef — none addresses `Soc-Stable` on trees or with strict one-sided master lists. (Notable 2025 paper `arxiv:2508.15296` / `10.3233/faia251252` Takeshima et al. ECAI 2025 studies local envy-freeness with single-peaked preferences.)
- `OpenAlex`: `W2104372291` (`cited_by_count: 34` for WADS 2013 `10.1007/978-3-642-40104-6_8`); `filter=cites:W2104372291` and `doi:10.48550/arXiv.1302.3309` hit HTTP `429` (Gate 2 residual).
- `Semantic Scholar`: HTTP `429` (Gate 2 residual).
- `arXiv` API (`all:"socially stable"` -> 7 results; `all:"socially stable" AND all:matching` -> 4 results; `all:"free edges" AND all:stable` -> 9; `all:"free edges" AND all:matching` -> 11; `ti:"Restricted Edges" AND ti:"Stable Marriage"` -> 2):
  - `1303.2041v3` (Askalidis et al., WADS 2013 `10.1007/978-3-642-40104-6_8`): extracted and checked — only covers `(2, ∞)-MAX SMISS`, constant `|U|`, constant `|A|`; `COM SMISS` and `(3,3)-COM SMISS` NP-completeness use general graphs without master lists.
  - `1412.0271v6` (Cseh–Manlove, *SAGT 2015* `10.1007/978-3-662-48433-3_2`): forced and forbidden edges only (no free edges).
  - `1601.03523v2`: ties and bounded length lists.
  - `1907.10458v1` (Cseh–Heeger, *Discrete Optimization* 2020 `10.1016/j.disopt.2020.100571`): ties (strong and super-stability with free edges and master lists — does not settle strict `Soc-Stable`).
  - `2205.02189`: popular matchings with few blocking edges and master list.
  - `2304.02558v3`: 3/2-approximation for MAX-SMTI with free edges (answers Askalidis et al. 2013 approximation question, not exact complexity on trees/master lists).
- `CrossRef` searches (`Socially Stable Matchings master list/tree`, `socially stable matchings free edges`, `SMISS/HRSS tree/master list`, `stable free edges matching`, `maximum socially stable matching`, `social blocking pair`): no hit settling `Soc-Stable` on trees or with strict one-sided master lists.
- `search_web`: checked Askalidis `Soc-Stable`, Kwanashie 2015 PhD thesis, Takeshima 2025, Wen–Guo COCOA 2021 (`10.2139/ssrn.4033197`), and `"free edges"` synonyms — no prior settlement found.
