---
source: Takehiro Ito, Erik D. Demaine, Nicholas J. A. Harvey, Christos H. Papadimitriou, Martha Sideri, Ryuhei Uehara, and Yushi Uno, "On the complexity of reconfiguration problems", ISAAC 2008 / Theoretical Computer Science 412(12-14):1054-1065 (2011)
status: reported
owner: attack-4
updated: 2026-12-13T00:37:00Z
verdict: refuted (strongly PSPACE-complete)
identifiers: doi:10.1016/j.tcs.2010.12.005, ISAAC 2008 (LNCS 5369, pp. 28-39)
---

# Target: Complexity of Weighted Matching Reconfiguration (TAR Rule)

## Verbatim Statements

From Ito, Demaine, Harvey, Papadimitriou, Sideri, Uehara, and Uno, *On the complexity of reconfiguration problems*, ISAAC 2008 (`https://www.cs.ubc.ca/~nickhar/papers/Reconfiguration/Reconfiguration.pdf`, §3, p. 8):

> "We note in passing that the matching reconfiguration problem for edge-weighted graphs seems quite a bit more complicated; however, we conjecture that it also can be solved in polynomial time."

From the journal version, *Theoretical Computer Science* 412(12–14):1054–1065 (2011) (`https://erikdemaine.org/papers/NPReconfiguration_TCS/paper.pdf`, §5, Open Problems, via Google search snippet and `dmarx/nucleation` `NOTE-1595.md`):

> "Can the matching reconfiguration problem for edge-weighted graphs be solved also in polynomial time?" (and "conjecture that the answer is positive.")

*(Note: verify full §5 paragraph from TCS PDF when direct access permits; the ISAAC 2008 verbatim quote above was read directly via `google:browse`.)*

Restated explicitly as an open question in Ito, Kakimura, Kamiyama, Kobayashi, and Okamoto, *Reconfiguration of Maximum-Weight b-Matchings in a Graph*, COCOON 2017 / *Journal of Combinatorial Optimization* 37(2):454–464 (2018) (`https://catalog.lib.kyushu-u.ac.jp/opac_download_md/4362392/4362392.pdf`, §4, p. 7):

> "In the weighted b-matching reconfiguration problem under the TAR rule, we are given two b-matchings (which do not necessarily have the maximum weight) together with an integer threshold k ∈ Z_{≥0}, and asked the existence of a sequence of b-matchings between them, obtained by either adding or deleting one edge at a time, with keeping weights at least k. It remains open to clarify the complexity status for weighted b-matching reconfiguration under the TAR rule; this open question was originally posed by Ito et al. [11] for weighted matching reconfiguration."

## Formal Problem Setup (TAR Rule)

- **Input:** An undirected graph $G = (V, E)$, positive integer edge weights $w : E \to \mathbb{Z}_+$ (also consider $w : E \to \mathbb{Z}_{\ge 0}$), an integer threshold $k \in \mathbb{Z}_{\ge 0}$, and two matchings $M_s, M_t \subseteq E$ with $w(M_s) \ge k$ and $w(M_t) \ge k$.
- **Adjacency (TAR rule):** Two matchings $M, M'$ are adjacent iff $|M \mathbin{\triangle} M'| = 1$ (one edge is added or deleted).
- **Question:** Does there exist a sequence of matchings $M_s = M_0, M_1, \dots, M_\ell = M_t$ such that $w(M_i) \ge k$ for all $0 \le i \le \ell$ and $|M_{i-1} \mathbin{\triangle} M_i| = 1$ for all $1 \le i \le \ell$?
- **Known special cases:**
  - Identical weights ($w \equiv 1$, i.e., cardinality matching reconfiguration with $|M_i| \ge k - 1$): **in P** (Ito et al. 2008/2011, Prop. 2); generalized to unweighted degree-constrained subgraphs / $b$-matchings (Mühlenthaler, MFCS 2015).
  - Maximum-weight $b$-matchings under **TJ** (swap 1 edge out, 1 edge in) with positive weights and zero LP integrality gap (including bipartite graphs and 2-matchings in general graphs): **in P** (Ito, Kakimura, Kamiyama, Kobayashi, Okamoto, COCOON 2017 / JCO 2018).
  - Relaxed $\Delta$-change moves (allowing $\Delta \ge 2$ edge edits per step): Solomon & Solomon (`arXiv:1803.05825v3`, ITCS 2021) give linear-time approximate-weight transformations for dynamic recourse; does not address exact threshold $w(M) \ge k$ with $\Delta = 1$.

## Gate 1 Novelty Receipt (`2026-12-12T22:05:16Z`)

- **`tools/novelty_grep.py "matching reconfiguration" "Ito"`:** `0` hits for `matching reconfiguration` across `targets/` and `RESULTS.md` (and `watch/snapshots/`); `Ito` matched only `AItoBit` in `formal-conjectures`.
- **`tools/isitsolved_watch.py query "matching reconfiguration" "Ito"`:** `0` hits for `matching reconfiguration`; `2` unrelated `outclaim` hits for `Ito` (`IIS-C-4386`, `IIS-C-1352`).
- **`gh search repos "matching reconfiguration"` / `gh search code "weighted matching reconfiguration"`:** Only hit `dmarx/nucleation:record/notes.d/NOTE-1595.md`, which confirms Ito et al. TCS 2011 leaves weighted matching reconfiguration open in §5.
- **`tools/arxiv_fetch.py` queries (`2026-12-12`):**
  - `all:"matching reconfiguration" AND all:weighted`: 2 hits (`2501.09293v8` coflow scheduling; `1803.05825v3` Solomon–Solomon $\Delta$-edit recourse).
  - `all:"weighted matching" AND all:reconfiguration`: 4 hits (online optical datacenter $b$-matching, disjoint weighted matchings, Solomon–Solomon).
  - `all:"b-matching" AND all:reconfiguration`: 3 hits (datacenter optical networks).
  - `all:"matching" AND all:"reconfiguration" AND all:"weight"`: 31 hits; top 10 are optics/ML/robotics noise.
- **Web search (`google_search`, `2026-12-12`):** Checked `"weighted matching reconfiguration" "TAR" OR "threshold"`, `"Mühlenthaler" "weighted" "matching reconfiguration"`, `"weighted matching reconfiguration" "NP-complete" OR "weakly NP-complete" OR "strongly NP-complete"`, `"Ito" "Kakimura" "Kamiyama" "Kobayashi" "Okamoto" "matching reconfiguration" "TAR"`. Only direct follow-up is Ito et al. 2017/2018 (JCO 37:454–464), which explicitly restates the weighted TAR problem as open. (Note: `On the Complexity of Optimal Matching Reconfiguration`, LNCS 2019, studies TJ shortest-distance for bipartite max-weight matchings, not threshold TAR reachability.)
- **Uncovered scope:** Non-English papers and paywalled optimization journals without arXiv/indexing; note also the exact wording of Ito et al. 2011 TCS §5 (whether they mean `w(M) >= k - w_max`, `w(M) >= k`, or `w(M) >= k - 1`; for `w : E -> Z_+`, `w(M) >= k` subsumes all of them as special cases!).
