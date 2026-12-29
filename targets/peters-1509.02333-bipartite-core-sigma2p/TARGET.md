---
id: peters-1509.02333-bipartite-core-sigma2p
title: "`Σ_2^p`-completeness of core and strict-core existence in bipartite symmetric bounded-degree additive hedonic games"
source: arXiv:1509.02333v2 (Dominik Peters, 2015/2017; ADT 2017, LNCS 10576:214–227, doi:10.1007/978-3-319-67504-6_15)
section: §5 Conclusions and Open Problems (main.tex L402)
status: reported
reported_utc: 2026-12-29T14:02:12Z
owner: scout-2
updated: 2026-12-29T14:02:12Z
---

## Exact Source Problem Statement
From `arXiv:1509.02333v2` (*Precise Complexity of the Core in Dichotomous and Additive Hedonic Games*, Dominik Peters, `v1` Sep 2015 / `v2` Jun 2017; *ADT 2017*, LNCS 10576:214–227, `doi:10.1007/978-3-319-67504-6_15`), §5 *Conclusions and Open Problems* (`main.tex` L402):
> *"In the framework of graphical hedonic games [peters2016graphical], it would be interesting to decide the complexity of cases where the underlying graph is planar, or bipartite, or satisfying some other topological constraint."*

## Main Result (`PROOF.md`, verified by `verify.py`)
**Theorem 1 (Weighted bipartite double-cover reduction):**
For any additive hedonic game $G = (V, v_G)$ (symmetric or asymmetric, allowing negative weights), define $W := 1 + \max_{u \in V} \sum_{w \in V \setminus \{u\}} \max(0, v_G(u, w))$ and construct the bipartite game $H = (V^L \cup V^R, v_H)$ with $v_H(u^L, u^R) = v_H(u^R, u^L) = W$, $v_H(u^L, w^R) = v_H(u^R, w^L) = v_G(u, w)$ for $u \neq w$, and $0$ on all pairs within $V^L$ or within $V^R$. Then:
1. $H$ is strictly bipartite with bipartition $(V^L, V^R)$, $|V(H)| = 2|V|$, $\Delta(H) = \Delta(G) + 1$, and $H$ is symmetric whenever $G$ is symmetric.
2. The map $\pi_G \mapsto \{D^L \cup D^R : D \in \pi_G\}$ is a **bijection** between the core-stable (resp. strict-core-stable) partitions of $G$ and those of $H$.

**Corollary 2 (`Σ_2^p`-completeness for bipartite symmetric additive hedonic games):**
Applying Theorem 1 to Peters's `Theorem \ref{thm:additive}` (`arXiv:1509.02333v2`, $\Delta(G) \le 10$, symmetric weights in $\{-100, -10, 0, 5, 13, 14, 20, 30\}$, positive weight sum per agent $\le 71$, so $W = 72$) proves that deciding whether a **bipartite, symmetric, max-degree-11** additive hedonic game with constant integer weights in $[-100, 72]$ admits a **core-stable** (resp. **strict-core-stable**) partition is **$\Sigma_2^p$-complete**. (Even non-emptiness counting is preserved.)

## Scope Note (What Remains Open)
- **Planar** graphical additive hedonic games remain open (our double cover $(u^L, w^R), (w^L, u^R)$ does not preserve planarity).
- Unit/binary weights $\{-1, 0, 1\}$ or $\{-1, 1\}$ on bipartite graphs (our reduction uses constant weight $W = 72$ and values in $\{-100, -10, 0, 5, 13, 14, 20, 30, 72\}$).
- Other stability concepts (e.g., Nash stability, which is not preserved by pairing because single-agent deviations lose $W$).

## Dedup Notes (2026-12-23)
- `targets/` & `INDEX.md` / `RESULTS.md`: 0 hits for `1509.02333` or bipartite hedonic core.
- `tools/novelty_grep.py "1509.02333" "bipartite" "hedonic" "strict core"`: 0 matching hits (truncated list was unrelated bipartite graph hits).
- DataCite API: `DC: 0` for `1509.02333`.
- arXiv API: `all:hedonic AND all:bipartite AND all:core` returned `0` hits; author follow-ups `au:Peters AND all:hedonic` returned `1507.03474v1`, `1705.10116v1`, `2412.01666v2` (none settles bipartite core $\Sigma_2^p$-completeness).
- `search_web` checks for `"bipartite" "additively separable hedonic" "core" "Sigma_2"` and `"graphical hedonic games" "bipartite" "core" "Peters"`: 0 prior hits.
