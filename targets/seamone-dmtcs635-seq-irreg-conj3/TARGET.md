---
id: seamone-dmtcs635-seq-irreg-conj3
source: "Ben Seamone and Brett Stevens, 'Sequence variations of the 1-2-3 Conjecture and irregularity strength', Discrete Mathematics & Theoretical Computer Science (DMTCS) 15(1):15-28, 2013 (doi:10.46298/dmtcs.635, https://dmtcs.episciences.org/635; arXiv:1211.0463v1), §3 Conjectures 3 & 4 (journal p. 25 / PDF p. 11)"
status: reported
owner: scout-2
updated: 2026-12-25T13:14:00Z
identifiers: doi:10.46298/dmtcs.635, arXiv:1211.0463
vor_url: "https://dmtcs.episciences.org/635/pdf"
license: "Diamond OA (DMTCS / Episciences / HAL open-access distribution license, https://about.hal.science/hal-authorisation-v1; arXiv:1211.0463v1 non-exclusive distribution license)"
verdict: DISPROVED
---

# Target: General Sequence (List-)Irregularity Strength Conjectures (`s^e_σ(G) = M_G` and `ls^e_σ(G) = M_G`)

- **Venue / OA:** *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), Vol. 15:1, 2013, pp. 15–28 (pure diamond-OA; received 2012-03-23, accepted 2012-10-30, published 2013-01-28; `arXiv:1211.0463v1` submitted 2012-11-02; 13.9 yr VoR / 14.1 yr preprint; no paywalled journal extension)

## Verbatim Statements (`dmtcs.episciences.org/635/pdf`, journal pp. 15, 17, 24–25 / PDF pp. 1, 3, 10–11)

- **Simple, loopless, nice graph** (p. 15): *"A graph $G = (V, E)$ will be simple and loopless unless otherwise stated. Throughout, we write $[k]$ for the set $\{1, 2, \dots, k\}$."* *"We say that a graph $G$ is **nice** if no component is isomorphic to $K_2$."*
- **Induced sequence colouring** (p. 17, §2): *"Let $E(G) = \{e_1, e_2, \dots, e_m\}$ be the edge set of a graph $G$, $\prec$ a total order on $E(G)$, and let $w : E(G) \to S$ be an edge weighting of $G$. For a vertex $v \in V(G)$, let $I_v = \{i : e_i \ni v\}$. A **colouring** of $V(G)$ from $w$ by **sequences** is obtained by constructing a sequence for each $v \in V(G)$ by taking the multiset $\{\{w(e_i) : i \in I_v\}\}$ and ordering the elements according to $w(e_i) \prec w(e_j)$ if and only if $e_i \prec e_j$."* (Table 1 and eqs. (1)–(4) on pp. 17–18 confirm the ordering is by the edge order $e_i \prec e_j$, not by weight value.)
- **$\mathrm{s}^e_{\sigma^*}(G)$, $\mathrm{s}^e_\sigma(G)$, $\mathrm{ls}^e_\sigma(G)$** (pp. 24–25, §3): *"The **specific sequence irregularity strength** of $G$, denoted $\mathrm{s}^e_{\sigma^*}(G)$, is the smallest $k$ such that there exists an ordering of $E(G)$ and an edge $k$-weighting of $G$ such every vertex receives a distinct induced sequence of incident edge weights. The **general sequence irregularity strength** of $G$, denoted $\mathrm{s}^e_\sigma(G)$, is the smallest $k$ such that for every ordering of $E(G)$ there exists an edge $k$-weighting of $G$ such every vertex receives a distinct induced sequence of incident edge weights."* *"The **general sequence list-irregularity strength** of a graph $G$ is denoted $\mathrm{ls}^e_\sigma(G)$"* (where each edge is weighted from its own independently assigned list of $k$ weights).
- **$M_G$ and Conjectures 3 & 4** (p. 25, §3; $n_i$ = number of vertices of degree $i$, defined p. 24): *"Let $M_G := \max\{\lceil n_i^{1/i} \rceil : 1 \le i \le \Delta(G)\}$. Clearly $\mathrm{s}^e_{\sigma^*}(G) \ge M_G$, since any valid weighting from $\{1, 2, \dots, k\}$ must satisfy $k^d \ge n_d$ for each degree $d$. We make the following conjectures, which motivates the results that follow:*
  - ***Conjecture 3.** If $G$ is a nice graph, then $\mathrm{s}^e_\sigma(G) = M_G$.*
  - ***Conjecture 4.** If $G$ is a nice graph, then $\mathrm{ls}^e_\sigma(G) = M_G$."*

## Result

**DISPROVED (both Conjecture 3 and Conjecture 4).** The 4-cycle $G = C_4$ is a connected, simple, loopless, 2-regular, nice graph with $n_2 = 4$ and $M_{C_4} = \lceil 4^{1/2} \rceil = 2$, yet under the edge ordering $e_1 = \{0,1\} \prec e_2 = \{1,2\} \prec e_3 = \{3,0\} \prec e_4 = \{2,3\}$, no edge $2$-weighting $w : E(C_4) \to \{1, 2\}$ assigns distinct sequences to all four vertices. All $4! = 24$ edge orderings admit a valid $3$-weighting (and $16/24$ admit a valid $2$-weighting), so $\mathrm{s}^e_{\sigma^*}(C_4) = 2 = M_{C_4}$ while $\mathrm{s}^e_\sigma(C_4) = 3 > 2 = M_{C_4}$, and hence $\mathrm{ls}^e_\sigma(C_4) \ge \mathrm{s}^e_\sigma(C_4) = 3 > 2 = M_{C_4}$. Two further verified counterexamples (`bowtie`, `P_3 ∪ K_3`) are included in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Scope and Non-Claims

- **Settled:** Universal Conjectures 3 ($\mathrm{s}^e_\sigma(G) = M_G$) and 4 ($\mathrm{ls}^e_\sigma(G) = M_G$) for nice graphs are **disproved** via the verified finite counterexamples $C_4$, `bowtie`, and $P_3 \cup K_3$ (with exact values $\mathrm{s}^e_{\sigma^*}(C_4) = 2$, $\mathrm{s}^e_\sigma(C_4) = 3$, and $\mathrm{ls}^e_\sigma(C_4) \ge 3$).
- **Not claimed:** This note does not settle whether $\mathrm{s}^e_{\sigma^*}(G) = M_G$ holds for all nice graphs, does not address Conjectures 1–2 of Seamone–Stevens (2013), does not determine the exact value of $\mathrm{ls}^e_\sigma(C_4)$, and does not establish general additive-gap bounds or infinite counterexample families. The result is an internally audited written proof with exact computation, not external peer review and not formalized in Lean 4.

## Novelty Receipt (`2026-12-24`)

- Repository deduplication across `592` files returned `0` hits for `1211.0463`, `Seamone`, or `sequence irregularity`.
- Registry search of open-problem trackers returned `0` relevant hits for `1211.0463`, `Seamone`, or `sequence irregularity`.
- `OCv2` (`https://opencitations.net/index/api/v2/citations/doi:10.46298/dmtcs.635`): 4 citing records — `10.1007/s10878-015-9966-7` (Skowronek-Kaziów 2017, multiplicative 2-edge-weightings), `10.1016/j.dam.2020.07.003` (Dehghan & Havet 2021, semi-proper orientations), `10.1007/978-88-7642-475-5_104` (Bensmail 2013, complexity of irregular chromatic index), and false-positive `arXiv:2103.10114v1` (atmospheric general circulation model AGCM-3DLF). None resolves Conjecture 3 or 4.
- Web search (`Seamone`, `general sequence irregularity strength`, `Conjecture 3`, `C4`, `counterexample`): no prior disproof found.
- Verification artifact: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), [verify.py](verify.py).
