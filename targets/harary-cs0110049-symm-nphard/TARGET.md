---
source: arXiv:cs/0110049 (Harary, Slany, Verbitsky, 2001; More Games of No Chance, MSRI Vol. 42, CUP 2002)
status: reported
reported_utc: 2026-12-29T07:33:00Z
owner: scout-3
updated: 2026-12-22T20:22Z
identifiers:
  - arXiv:cs/0110049
  - doi:10.1017/9781316135167.027
---

# NP-Hardness of Recognizing Graphs with a Symmetric Strategy in Avoidance Games (`SYMM`)

## Verbatim Primary Statement
From `tools/.arxiv_cache/eprint/cs_0110049.src` (`dbai-tr-2001-42.tex`, Section 5, unnumbered `\begin{question}`, lines 1037–1042):

> \begin{question}
> Is deciding membership in $\symm$ NP-hard? A priori we can say only that
> $\symm$ is in PSPACE. Of course, if the difference $\symm\setminus\auto$
> is decidable in polynomial time, then NP-completeness of $\symm$ would
> follow from Theorem \ref{thm:npcompl}.
> \end{question}

Definitions (`cs_0110049.src`, Section `\ref{s:defn}` and Section `\ref{s:list}`):
- Players I and II alternately color uncolored edges of a simple undirected graph $G = (V, E)$ red and blue respectively, Player I moving first. After round $i$, let $A_i = \{a_1, \dots, a_i\}$ and $B_i = \{b_1, \dots, b_i\}$ denote the red and blue edge sets.
- A *symmetric strategy* of Player II on $G$ ensures that, irrespective of Player I's strategy, the subgraphs (edge-induced by) $A_i$ and $B_i$ are isomorphic for every $i \le \lfloor |E(G)|/2 \rfloor$.
- $\symm$ is the class of all graphs $G$ on which Player II has a symmetric strategy.
- $\auto \subseteq \symm$ is the subclass of graphs admitting an involutory automorphism $\phi : V(G) \to V(G)$ ($\phi^2 = \mathrm{id}$) whose induced edge permutation $\phi'(\{u,v\}) = \{\phi(u),\phi(v)\}$ has no fixed element.

## Answer Summary
**YES — deciding membership in $\symm$ is NP-hard** (under polynomial-time many-one reductions $\le_m^p$), even restricted to **connected** simple graphs of even size. In fact, our reduction from 3-SAT satisfies the stronger separation:
- $\Phi \in \text{3-SAT} \implies G_\Phi \in \auto \subseteq \symm$,
- $\Phi \notin \text{3-SAT} \implies G_\Phi \notin \symm$.

Hence every graph class $L$ with $\auto \subseteq L \subseteq \symm$ is NP-hard to recognize. See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/harary-cs0110049-symm-nphard/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/harary-cs0110049-symm-nphard/verify.py).

## Gate 1 Novelty Receipt (`2026-12-22T20:09Z`)
- `tools/isitsolved_watch.py query "cs/0110049" "0110049" "Harary" "Slany" "Verbitsky" "avoidance game" --no-fail`:
  - `cs/0110049`, `0110049`, `Slany`: `{}`.
  - `Harary` (4 unrelated: `IIS-C-5693`, `IIS-O-5072`, `IIS-C-0772`, `IIS-C-1106`), `Verbitsky` (1 unrelated: `IIS-C-3781`), `avoidance game` (unrelated).
- `tools/novelty_grep.py "cs/0110049" "0110049" "Harary" "Slany" "Verbitsky" "symmetric strategy" "avoidance game"`: 27 lines, 0 relevant hits.
- **Semantic Scholar citations** (`ARXIV:cs/0110049/citations`): HTTP `200`, **12 citing papers**:
  - `2603.26006` (*Computing fixed point free automorphisms of graphs*, 2026) — fetched via `arxiv_fetch.py abs` (studies FPFAut complexity on graph classes, unrelated to `SYMM`).
  - `2204.07971` (*On strong avoiding games*, Stojaković–Stratijev, *Discrete Math.* 2023) — fetched via `arxiv_fetch.py abs` (strong Avoider-Avoider $P_4$ and $\mathcal{CC}_{>3}$ games on $K_n$, unrelated).
  - `math/0401363` (*On the lengths of symmetry breaking-preserving games on graphs*, Harary–Slany–Verbitsky, *TCS* 2004) — fetched via `arxiv_fetch.py abs` (duration $l(G)$ on odd paths/cycles, unrelated).
  - `zenodo.25139865` (*Fixed-response winning strategies beyond graph opposability in Snort*, 2026) — checked record description via Zenodo API (Snort vertex-coloring opposability, not edge-avoidance `SYMM`).
  - `ECCC TR26-143` (*The Complexity of Boolean-Weighted Graph Isomorphism*, Cristiano 2026) — checked via `search_web` (Boolean-weighted GI, unrelated).
  - Remaining 7 older papers (`MehtaS13` triangle avoidance, `Slany02`/`Slany00` endgame Sim-like games, vertex deletion parity games, odd complete bipartite graphs, DLV): unrelated to NP-hardness of `SYMM`.
- **Multi-API check (`task-11270`):**
  - DataCite: `0110049` (8 hits, only GBIF unrelated); `symmetric+strategy+avoidance+games` (5 hits, incl. `cs/0110049` and `cs/9911004`).
  - Zenodo: 10+10 hits, 0 relevant (checked `25139865` separately above).
  - GitHub (`repositories` & `issues`): repos 0/0; issues `0110049` (28 unrelated PR/issue numbers), `symmetric strategy graph avoidance` (782 noise hits, top 5 unrelated).
  - HexagonMath: HTTP `200` (`None` / 0 hits).
  - HAL: HTTP `200`, `0` hits.
  - Figshare (POST): HTTP `200`, `0` hits.
  - CrossRef: HTTP `200`, matched book chapter `10.1017/9781316135167.027` (*More Games of No Chance*, CUP 2002).
  - OpenCitations v2: `10.1017/9781316135167.027` HTTP `200`, `0` citations; `10.1016/j.tcs.2002.10.003` HTTP `404`.
- `search_web`: 0 results claiming NP-hardness of `SYMM`.
- Residuals / caveats: `OA`/`CR` rate limits noted in prior checks (`S2` worked `200` for single-paper citations). Full `.tex` of `2603.26006`, `2204.07971`, `math/0401363` left for Gate 2 deep check.
