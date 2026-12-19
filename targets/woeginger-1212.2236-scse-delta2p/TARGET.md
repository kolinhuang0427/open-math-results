---
source: "Gerhard J. Woeginger, 'Core stability in hedonic coalition formation', arXiv:1212.2236v1 (SOFSEM 2013, LNCS 7741, pp. 33-50, DOI:10.1007/978-3-642-35843-2_4), Section 4, Open Problem 4.6 (open:graph.1)"
status: reported
owner: scout-1
updated: 2026-12-19T22:36:00Z
identifiers:
  - "arXiv:1212.2236"
  - "arXiv:1212.2236v1"
  - "DOI:10.1007/978-3-642-35843-2_4"
  - "Open Problem 4.6"
  - "open:graph.1"
  - "SCSE"
  - "Delta_2^p"
---

# Woeginger (2012/2013) Open Problem 4.6: Exact $\Delta_2^p$-Completeness of Strictly Core Stable Partition Existence in Enemy-Oriented Hedonic Games (`SCSE`)

## Exact Verbatim Statement

From Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**, pp. 33–50, `DOI:10.1007/978-3-642-35843-2_4`), Section 4, `\begin{Xopen}\label{open:graph.1}` (cached eprint `tools/.arxiv_cache/eprint/1212.2236.src`, lines 563–576):

> *"Next let us discuss **strictly** core stable partitions. The proof of Theorem~\ref{th:graph.e2} also implies NP-completeness of the strict verification problem. The strict existence problem seems to be fairly messy, and I would not be surprised if it turns out to be $\Sigma_2^p$-complete; note for instance that the path $P_n$ on $n \ge 2$ vertices and the cycle $C_n$ on $n \ge 4$ vertices allow a strictly core stable partition if and only if $n$ is even.*
>
> ***Open Problem 4.6 (`open:graph.1`):** Pinpoint the computational complexity of deciding whether a given hedonic game with enemy-oriented preferences has a **strictly** core stable partition."*

**Verbatim enemy-oriented preference definition (`1212.2236.src`, Definition `df:graph`, ll. 437–460):**

> *"Dimitrov, Borm, Hendrickx & Sung [DiBoHeSu2006] study hedonic games where each player views every other player either as a friend or as an enemy: the players form the vertices of a directed graph $G = (N, A)$, an arc $(x, y)$ from player $x$ to player $y$ means that $x$ considers $y$ a friend, and the absence of such an arc means that $x$ considers $y$ an enemy. ... For a player $x \in N$, we denote by $F_x$ the set of his friends and by $E_x$ the set of his enemies.*
>
> *Under enemy-oriented preferences, player $x$ prefers coalition $T$ to coalition $S$ (that is, $S \preceq_x T$ with $x \in S$ and $x \in T$)*
> - *if $|S \cap E_x| > |T \cap E_x|$, or*
> - *if $|S \cap E_x| = |T \cap E_x|$ and $|S \cap F_x| \le |T \cap F_x|$."*

*(Note: This is the enemy-oriented model **without neutrals**; as noted in ll. 507–514 of `1212.2236.src`, only mutual friendships matter, reducing to undirected friendship graphs $G$.)*

## Resolution Summary (`PROOF.md`)

**`SCSE` is $\Delta_2^p$-complete ($\mathsf{P}^{\mathsf{NP}}$-complete)** under deterministic polynomial-time many-one reductions — refuting Woeginger's l. 565 $\Sigma_2^p$-completeness intuition (modulo $\Delta_2^p \neq \Sigma_2^p$):

1. **Upper bound (`SCSE` $\in \Delta_2^p$, Theorem 1):** Canonical clique-number peeling ($k_i := \omega(G_i)$, $U_i := \{v \in V(G_i) : \omega_{G_i}(v) = k_i\}$, $G_{i+1} := G_i[V(G_i) \setminus U_i]$) satisfies `SCSE(G)` $\iff \forall i,\, G[U_i]$ partitions into disjoint $k_i$-cliques, yielding a $\mathsf{P}^{\mathsf{NP}} = \Delta_2^p$ algorithm (previously observed in Durand–Erlacher–Vistisen–Simola 2025, `arXiv:2502.13703v1`, Lemma `lem:SCE_Partition` and l. 1136; proved self-contained in `PROOF.md` §2).
2. **Lower bound (`SNSAT` $\le_m^p$ `SCSE`, Theorems 2 & Lemma 1–4):** Deterministic polynomial-time many-one reduction from `SNSAT` (self-contained $\Delta_2^p$-completeness proof via Cook–Levin + universal 3-CNF circuit evaluator) producing an undirected friendship graph of size $O(L^2(L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}}))$:
   - Each level `Main(t)` uses a weighted 3-coloring blow-up $H_3(G_t, w_t)$ with Garey–Johnson 3-vertex OR-triangle clause gadgets, bypass vertex $s_t$, output vertex $v_t$ of weight $2$, prior-level inputs $z_{j,t}, y_{j,t}$ of weight $4$, and normal weight $W_{m,t} \ge 3$, so $v_t$ is peeled iff $\Phi_t(x_1, \dots, x_{t-1}; \cdot)$ is satisfiable.
   - Each pair $1 \le j < t \le L$ uses a 3-disjoint-copy signal relay `Relay(j, t)` (palette weight $W_{B,j,t} = K_{q+1} + 1$) with zero cross-copy edges, forwarding $x_j$ into `(z_{j,t}, w_{j,t})` when $x_j = 0$ and `(y_{j,t}, u_{j,t})` when $x_j = 1$.
   - Additive backward weight assignment keeps $K_1 \le 10 + 9\binom{L}{2} + \sum_{t=1}^L (3n_t + 4(t-1) + 2)$ (polynomial!).
   - A single degree-1 vertex $p_{\mathrm{final}}$ attached to $v_L^{(0,0)}$ yields only disjoint $K_3, K_2, K_1$ components (peeling cleanly $\implies$ YES) iff $x_L = 1$, and an isolated $P_3$ component at $\omega = 2$ (odd size 3 $\implies$ NO) iff $x_L = 0$.

## Prior Status & Gate 1 Novelty Receipt (2026-12-19)

- **Sibling target check:** `targets/woeginger-1212.2236-wsp-theta2p/` (reported, Open Problem 4.7 `WSPE` $\Theta_2^p$-complete) explicitly states *"We do not claim anything about Open Problem 4.6 (`SCSE`, strict core stability existence in enemy-oriented hedonic games)"*.
- **Prior literature bounds:**
  - Rey, Rothe, Schadrack, and Schend, *AMAI* **77**(3–4):317–333 (2016), `DOI:10.1007/s10472-015-9461-y`: proved `DP`-hardness (`SCSE` is beyond `NP` unless `NP = coNP`).
  - Chen, Hatschka, and Simola, `arXiv:2410.14078` (*Computer Science Review* Aug 2026, `DOI:10.1016/j.cosrev.2025.100835`), l. 2071: states only `"\score-\exist, on the other hand, is beyond NP [rey2016toward]"` (no `Delta_2^p`-completeness).
  - Durand, Erlacher, Vistisen, and Simola, `arXiv:2502.13703v1` (Feb 2025, *AAMAS 2025* ext. abstract): proved `SCSE ∈ Δ_2^p` (Lemma `lem:SCE_Partition` + l. 1136) and `NP`-hardness for bounded enemy/friend degree (`maxDegreeEnemy = 6`, `maxDegreeFriend = 4`), with **zero** `Delta_2^p`-hardness or `SNSAT` reduction.
  - Csáji–Gergely–Roy–Simola `arXiv:2203.09655` (*AAMAS 2023*): covers friend-oriented core verification (`coNP`-complete) and neutrals individual stability (`NP`-complete); no `SCSE` `Delta_2^p`-hardness.
- **Database / API checks (2026-12-19T22:32Z–22:35Z):**
  - `tools/novelty_grep.py "enemy-oriented" "woeginger" "strictly core stable" "1212.2236"`: 1 hit (`claims.md:264`, our own reported Open Problem 4.7).
  - `tools/isitsolved_watch.py query`: `"enemy-oriented"` = `0` hits; `"Woeginger"` = `0` hits; `"strictly core"` = `37` unrelated report hits + `1` outclaim (Erdős #36).
  - `tools/arxiv_fetch.py query --no-cache`: `all:"enemy-oriented" AND all:"strictly core"` = `1` hit (`2502.13703v1` only); `all:"enemy-aversion" AND all:"strict core"` = `1` hit (`2502.13703v1` only); `all:"enemy-oriented" AND all:"Delta"` = `0` hits.
  - Figshare (`POST api.figshare.com/v2/articles/search`): `0` hits.
  - HexagonMath (`hexagonmath.org/api/v1/works`): `0` hits for `"enemy-oriented"`, `"strictly core stable"`, `"hedonic core"`.
  - GitHub Search API: `0` repos for `"enemy-oriented" "strictly core"`, `"Open Problem 4.6" hedonic`, `"Woeginger" "enemy-oriented"`.
  - OpenCitations (`doi:10.1007/s10472-015-9461-y`: 6 citers; `doi:10.1007/978-3-642-35843-2_4`: 28 citers) & Semantic Scholar (`S2` citers of Rey et al. 2016: 19 citers, latest 2025 `2502.13703`, 2024 `2410.14078`, 2022 `2203.09655`) — inspected recent citers (`10.1016/j.jcss.2026.103779`, `10.4204/eptcs.437.3`, `10.1007/s10726-025-09956-7`, `2502.08827`, `2511.19107`), 0 prior resolutions.
  - `search_web`: 4 queries covering `"Delta_2^p-complete"`, `"P^NP"`, `"SNSAT"`, `"strictly core stable"`, `"enemy-oriented"`, `"comsoc-community.org"`, `2023–2026` — 0 prior `Delta_2^p`-hardness results found.
  - *(API caveats: Zenodo returned HTTP `403`, Crossref returned HTTP `429`, S2 single-paper lookups on `2502.08827`/`2511.19107` returned `429` [titles/abstracts checked via `search_web`]; Gate 2 watcher should re-probe Zenodo/Crossref.)*

## Explicit Non-Claims / Scope

- Enemy-oriented model **without neutrals** only (no claim on the with-neutrals variant).
- No claim of bounded maximum degree for `SCSE` $\Delta_2^p$-hardness (degree grows polynomially in $|V|$).
- Does not re-claim `WSPE` (Open Problem 4.7, already reported) or the prior observation `SCSE ∈ Δ_2^p` (`arXiv:2502.13703v1`).
- Written proof + exact finite Python verification only (not Lean 4 formalized; internal audit ≠ external peer review).
