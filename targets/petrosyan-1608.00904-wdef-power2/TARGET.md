---
id: petrosyan-1608.00904-wdef-power2
source: arXiv:1608.00904 (main.tex:L830-834); Discrete Appl. Math. 226 (2017) 117-126 (doi:10.1016/j.dam.2017.04.005)
status: reported
reported_utc: 2026-12-29T14:02:12Z
owner: scout-3
updated: 2026-12-29T14:02:12Z
identifiers: [1608.00904, 10.1016/j.dam.2017.04.005]
---

# Petrosyan & Khachatrian (2016/2017) — $W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$

- **Primary source:** Petros A. Petrosyan and Hrant H. Khachatrian, *Further results on the deficiency of graphs*, `arXiv:1608.00904` (`math.CO`, Aug 2016; cached `tools/.arxiv_cache/eprint/1608.00904.src`, SHA-256 `7264c5db6e2e93d847c8af98e561ba0bafbcca9f23943167929523cffd610ff4`), published in *Discrete Applied Mathematics* 226 (2017) 117–126 (`doi:10.1016/j.dam.2017.04.005`). Age: ~10.3 yrs from arXiv posting (Aug 2016 to Dec 2026).
- **Conjecture (verbatim, `main.tex:L830–834`, Section 4 "Concluding Remarks"):**
  > \begin{conjecture} For any $q\in \mathbb{Z}_+$,
  > \begin{center}
  > $w_{def}\left(K_{2^{q+1}+1}\right)=W_{def}\left(K_{2^{q+1}+1}\right)=3\cdot2^q$.
  > \end{center}
  > \end{conjecture}
- **Relevant definitions (verbatim, `main.tex:L191–214`, Section 2):**
  > Let $A$ be a finite set of integers. The deficiency $def(A)$ of $A$ is the number of integers between $\min A$ and $\max A$ not belonging to $A$. Clearly, $def(A)=\max A-\min A-\vert A\vert +1$. A set $A$ with $def(A)=0$ is an interval.
  >
  > If $\alpha$ is a proper edge-coloring of a graph $G$ and $v\in V(G)$, then the spectrum of a vertex $v$, denoted by $S(v,\alpha)$, is the set of colors appearing on edges incident to $v$. ... The deficiency of $\alpha$ at vertex $v\in V(G)$, denoted by $def(v,\alpha)$, is defined as follows: $def(v,\alpha)=def(S(v,\alpha))$. The deficiency of a proper edge-coloring $\alpha$ of $G$ is defined as the sum $def(G,\alpha)=\sum_{v\in V(G)}def(v,\alpha)$. For a graph $G$, define the deficiency $def(G)$ as follows: $def(G)=\min_{\alpha}def(G,\alpha)$, where minimum is taken over all possible proper edge-colorings of $G$. ... For a graph $G$, the smallest and the largest values of $t$ for which it has a proper $t$-edge-coloring $\alpha$ with deficiency $def(G,\alpha)=def(G)$ are denoted by $w_{def}(G)$ and $W_{def}(G)$, respectively.
- **Note on $\mathbb{Z}_+$:** In `main.tex:L495` the paper writes "$n = p2^q$, where $p$ is odd and $q \in \mathbb{Z}_+$", so $q = 2 \in \mathbb{Z}_+$ under both $\mathbb{Z}_+ = \{0,1,2,\dots\}$ and $\mathbb{Z}_+ = \{1,2,\dots\}$.
- **Known value of $\mathrm{def}(K_{2n+1})$ (`main.tex:L482–487`):** Giaro, Kubale, and Małafiejski (*Discrete Math.* 236 (2001) 131–143, `[GiaroKubaleMalaf2]`) proved $\mathrm{def}(K_{2n+1}) = n$ for all $n \in \mathbb{N}$ (also implied by `Theorem 3.1` of Borowiecka-Olszewska, Drgas-Burchardt, and Hałuszczak, *Discrete Appl. Math.* 201 (2016) 24–37, `[B-OD-BHal]`, quoted in `main.tex:L584–590`), and Bouchard, Hertz, and Desaulniers (*J. Comb. Optim.* 17 (2009), `[BouchHertzDesau]`) proved $w_{\mathrm{def}}(K_{2n+1}) = 3n$. For $q = 2$ ($n = 4$), $K_{2^{2+1}+1} = K_9$, $\mathrm{def}(K_9) = 4$, and $3 \cdot 2^2 = 12$.

## Verdict
**DISPROVED (FALSE)** — See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py). For $q = 2$ ($K_9$), there exists a surjective proper $13$-edge-coloring $\alpha : E(K_9) \to \{1, \dots, 13\}$ with $\mathrm{def}(K_9, \alpha) = 4 = \mathrm{def}(K_9)$, proving $W_{\mathrm{def}}(K_9) \ge 13 > 12 = 3 \cdot 2^2$.

## Gate 1 Novelty Receipt (`2026-12-23T01:23:11Z`)
- `isitsolved_watch.py query --no-fail 1608.00904 Petrosyan Khachatrian`: `1608.00904 {}`; `Petrosyan` only unrelated `IIS-O-5359` (Petersen graph conjecture); `Khachatrian` only unrelated `IIS-C-3067`, `Erdos83`, `IIS-C-3887`.
- `novelty_grep.py 1608.00904 Petrosyan Khachatrian`: 14 lines across 13/457 files — all pertain to `petrosyan-0911.4459-strong-product-interval`, `petrosyan-1411.0290-cyclic-interval-deg`, or `1711.04292v1` cyclic deficiency bound `def_c(G) <= |V(G)|` (`2612.06246` / `zenodo:25366215`); 0 overlaps with `1608.00904` or `W_def(K_{2^{q+1}+1})`.
- `CrossRef`: confirmed VoR `10.1016/j.dam.2017.04.005` (*Discrete Appl. Math.* 226 (2017) 117–126, `cited: 2`).
- `S2[10.1016/j.dam.2017.04.005]`: `cites: 6`:
  - `arXiv:2609.15873` (*Local measures of interval edge-uncolorability*, 2026) — fetched via `arxiv_fetch.py` and full-text scanned: 0 mentions of `W_def`, `w_def`, `K_9`, `3*2^q` (bibliography citation only).
  - `arXiv:1912.01546` (*On the deficiency of complete multipartite graphs*, 2019) — fetched via `arxiv_fetch.py` and full-text scanned: 0 mentions (bibliography citation only).
  - `arXiv:1711.04292` (*Cyclic deficiency of graphs*, *DAM* 2019) — fetched via `arxiv_fetch.py` and full-text scanned: 0 mentions of `W_def(K_9)` (only cites `def(K_5)=2, def(K_9-e)=3`).
  - `10.1007/s40314-024-02909-x` (Hamiltonian properties / Zagreb indices, 2024) — unrelated topic.
  - `zenodo:25366215` (*Disproof of the cyclic deficiency bound def_c(G) <= |V(G)|*, 2026) — cyclic deficiency of `1711.04292v1`, distinct problem.
  - Duplicate entry `CorpusId:13871766` (*Cyclic Deficiency of Graphs*, 2018).
- `OCv2[10.1016/j.dam.2017.04.005]`: 2 citers (`10.1007/s40314-024-02909-x`, `10.1016/j.dam.2018.12.003`), both covered above.
- `DataCite`: 0 hits; `Zenodo`: 0 hits; `HAL`: 0 hits; `Figshare` (POST): 10 unrelated hits (matroids, bio, physics, hydraulics); `GH-repositories`: 0; `GH-issues`: 0.
- `search_web`: no disproof of $W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$ found.
- **Residuals:** `S2[ARXIV:1608.00904]` returned HTTP `429` (covered via `S2[10.1016/j.dam.2017.04.005]` instead); `OA filter=cites:` not queried (daily cap); VoR `10.1016/j.dam.2017.04.005` and `10.1007/s40314-024-02909-x` paywalled (not bypassed).
