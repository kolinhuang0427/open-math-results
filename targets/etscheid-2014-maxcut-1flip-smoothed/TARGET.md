---
source: Etscheid–Röglin (2014/2017); Chen–Guo–Vlatakis-Gkaragkounis–Yannakakis–Zhang (arXiv:1911.10381v1 / STOC 2020 DOI:10.1145/3357713.3384325 §6 Conclusions); IIS-O-7322
status: reported
owner: attack-297
updated: 2026-12-10T08:50:00Z
identifiers: ["IIS-O-7322", "arXiv:1911.10381", "DOI:10.1145/3357713.3384325"]
---

# Target: Polynomial Smoothed Complexity of 1-FLIP for Max-Cut & Tightness of the Subsequence Rank Lemma (`etscheid-2014-maxcut-1flip-smoothed`)

## Exact Quoted Problem Statement

From X. Chen, C. Guo, E.-V. Vlatakis-Gkaragkounis, M. Yannakakis, and X. Zhang, *"Smoothed complexity of local Max-Cut and binary Max-CSP"*, [arXiv:1911.10381v1](https://arxiv.org/abs/1911.10381) / *STOC 2020* (`DOI:10.1145/3357713.3384325`, building on Schäffer–Yannakakis 1991 `PLS`-completeness and Etscheid–Röglin 2014 smoothed analysis), `tools/.arxiv_cache/eprint/1911.10381/conclusions.tex` lines 3 & 10:

> "We showed that with high probability, every execution of the FLIP algorithm for these problems, under any pivoting rule, takes at most $\phi n^{O(\sqrt{\log n})}$ steps to terminate. ... We do not know at this point whether the $\sqrt{\log n}$ in the exponent, which is due to the ratio between the length and the rank of the subsequence, can be improved or is best possible for this approach, i.e. whether our new rank lemma for subsequences is tight."
>
> "Ultimately, is the true smoothed complexity of Local Max-CSP problems polynomial or are there bad examples of instances and distributions that force super-polynomial behavior?"

## Origin Year & `TFNP` / `PLS` Connection

- **Origin year:** 2014 (Etscheid–Röglin ICALP 2014; Chen et al. `arXiv:1911.10381v1` / *STOC 2020* `DOI:10.1145/3357713.3384325`, built directly on Schäffer–Yannakakis 1991 `PLS`-completeness of Max-Cut FLIP).
- **`TFNP` / `P vs NP` relevance:** Local Max-Cut (`FLIP`) is the canonical `PLS`-complete problem. While worst-case 1-FLIP requires $2^{\Omega(n)}$ steps (`PLS \neq FP` under smoothed/exponential gadgets), proving or refuting whether smoothed noise collapses 1-FLIP's runtime from $\phi n^{O(\sqrt{\log n})}$ to $\mathrm{poly}(n, \phi)$ separates `PLS`-hard local search behavior from multi-flip (`3-FLIP`, refuted in `2310.19594`).

## Gate 1 Novelty Receipt (`2026-11-28T22:18:20Z`)

- `targets/` directory: no `etscheid` or `smoothed` Max-Cut target (`elsasser-1004.5329-maxcut-deg4` covers worst-case degree-4 Max-Cut only).
- `tools/isitsolved_watch.py query "Max-Cut"`: `[open] IIS-O-7322 | Polynomial smoothed complexity of FLIP for Max-Cut`.
- `gh search repos "smoothed" "Max-Cut"` & `"1-FLIP" "Max-Cut"`: 0 matching repositories.
- Intervening literature (2014–2026): Chen et al. (`1911.10381v1` / *STOC 2020* `DOI:10.1145/3357713.3384325`, $\phi n^{O(\sqrt{\log n})}$), Schwartzman (`2311.00182`, arboricity bounds), Michel–Scott (`2310.19594v3`, $2^{\Omega(\sqrt{n})}$ smoothed lower bound for **3-FLIP** only). Standard **1-FLIP** (`IIS-O-7322`) remains open through 2026.

## Screening Summary & Verdict

- **Scripts (all ran cleanly, `exit 0`):**
  - `notes/explore_maxcut_smoothed.py`, `notes/test_realizable_1flip_rank.py`, and `notes/check_octopus_threshold.py`: analyzed Chen et al.'s `apx-octopus.tex` $O(1/\log n)$ rank-barrier sequence $\mathcal{H}$.
  - Found an exact structural defect in $\mathcal{H}$ as a 1-FLIP obstruction: since $N_d / N_k = 3^{d-k}$ is odd for every layer, at `blocks = N_d` (`6` for `(2,2)`, `18` for `(2,3)`, `27` for `(3,3)`) every vertex has flipped an odd number of times ($\gamma_{N_d} = -\gamma_0$), forcing $\sum \Delta_t = 0$ by $\mathbb{Z}_2$ symmetry so `LP_moves_eps` collapses to `0` right when the top layer begins repeating (even while `LP_arcs_eps` stays positive) (detailed notes: `notes/scout-10-screen.md`).
- **Two-line verdict for triage:**
  1. Genuinely open problem (`IIS-O-7322`, 2014/2019); `3-FLIP` was refuted (`2310.19594`), while standard `1-FLIP` remains open between $\phi n^{O(\sqrt{\log n})}$ and $\mathrm{poly}(n,\phi)$.
  2. Screening complete (`screened`): Chen et al.'s `apx-octopus` low-rank barrier is LP-unrealizable at `blocks >= N_d` due to $\gamma \mapsto -\gamma$ cut symmetry, suggesting weight-constrained subsequence-rank bounds could surpass $\sqrt{\log n}$.

## Candidate Settlement (`attack-297`, `2026-12-10T08:25:29Z`)

- **Verbatim Open Question Settled (`conclusions.tex` Line 3 — AFFIRMATIVE):** Unconditionally proved in `PROOF.md` (Theorem 1, Lemmas 4.1–4.6) that Chen et al.'s Subsequence Rank Lemma (`arXiv:1911.10381v1` / *STOC 2020* `DOI:10.1145/3357713.3384325`, §1.3 & Lemma 3.1) is **tight at $\Theta(1/\sqrt{\log n})$**: for every integer $n \ge 3^{40}$, there exist a bipartite graph $G$ on $n$ vertices and a nontrivial move sequence $H \in V^{5n}$ (Random-Order Bipartite Multi-Scale Octopus) such that for every initial configuration $\gamma$, every nonempty subsequence $B$ of $H$, every configuration $\tau$ of $S(B)$, and every vector-preserving (even sign-agnostic) arc set $Q \subseteq \mathcal{A}(B)$, $\mathsf{rank}_B(Q)/\mathsf{len}(B) \le 33/r < 198/\sqrt{\log_3 n} < 250/\sqrt{\log_2 n}$. Also proved (Remark 4.1) a sharp $\Theta(\sqrt{\log n})$ separation from non-subsequence (reordered) sequences, which achieve $\frac{1}{2} - o(1)$ on the exact same $(G, H, \gamma)$.
- **Explicit Scope Boundary:** `conclusions.tex` Line 10 (`IIS-O-7322` / `TCS-6658`, whether true smoothed 1-FLIP complexity is polynomial or super-polynomial) **remains open** and is not claimed.
- **Novelty Receipts:** Gate 2 (`notes/novelty-gate2.md`), Deep Gate 2.5 (`notes/novelty-gate2.5.md`, `2026-12-10T08:14:16Z`, `PASS — 100% NOVEL`), Gate 3 (`notes/novelty-gate3.md`, `2026-12-10T08:14:16Z`, `PASS — 100% NOVEL`).
- **Verification:** `verify.py` (pure stdlib, zero `float`/`complex`/`ast.Div`/`.random()`/neg-`ast.Pow`) passed all 6 exact-arithmetic verification suites under `.venv/bin/python -B -W error -u` (`exit 0`).
