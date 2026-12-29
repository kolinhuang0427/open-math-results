---
source: "Robert Šámal and Tomáš Valla, \"The guarding game is E-complete\", Theoretical Computer Science 521:92–106 (Feb. 2014), arXiv:1112.6140, doi:10.1016/j.tcs.2013.11.034 (extended abstract: IWOCA 2011, LNCS 7056:361–373)"
status: reported
reported_utc: "2026-12-29T09:33:48Z"
owner: scout-4
updated: "2026-12-22T20:20:00Z"
identifiers:
  - "arXiv:1112.6140"
  - "doi:10.1016/j.tcs.2013.11.034"
---

# Strongly Connected Component Size Thresholds for the Guarding Game

## Exact Primary Statement (Verbatim)

From `arXiv:1112.6140v2` (`2013-11-14`, `cops.tex` L1392–1396, *Theoretical Computer Science* 521:92–106, 2014):

> `For a guarding game $\G=(G,V_C,c)$, what happens if we restrict the size of strongly connected components of $G$? If the sizes are restricted by 1, we get DAG, for which the decision problem is \PSPACE-complete. For unrestricted sizes we have shown that $\G$ is \E-complete. Is there some threshold for $\G$ to become \E-complete from being \PSPACE-complete? This may give us some insight into the original conjecture.`

*(Side question on L1397: bounded degree of $G$ — out of scope for this settlement; we settle the SCC-size threshold question.)*

Exact rules (`cops.tex` L144–169, L262–274): $(G, V_C, c)$ is played on a directed (or undirected) graph $G = (V, E)$ with guarded region $V_C \subset V$ and robber region $V_R = V \setminus V_C$. Turn 1: Robber places on some $r \in V_R$. Turn 2: Cops place $c$ indistinguishable cops on $V_C$ (multiple cops may share a vertex). Alternating turns: Robber moves to an out-neighbor (or stays) avoiding occupied vertices; Cops simultaneously move each cop to an out-neighbor in $V_C$ (or stay). Robber wins iff Robber reaches a vertex of $V_C$ (unoccupied) in finitely many turns; otherwise Cops win. $\mathsf{E} = \mathsf{DTIME}(2^{O(n)})$ under log-space reductions (`cops.tex` L306–313, L866–880).

## Settlement Summary

We completely resolve the SCC-size threshold for the cop-region $G[V_C]$ and bound the threshold for all of $G$ between $s = 2$ and $s = 8$ (see `PROOF.md` and `verify.py`):

1. **Theorem 1 ($\mathrm{SCC}(G[V_C]) \le 2 \implies$ directed $\mathsf{PSPACE}$-complete, undirected in $\mathsf{PSPACE}$):** For any directed or undirected guarding game $(G, V_C, c)$ whose cop-region $G[V_C]$ has every strongly connected component of size $\le 2$ (with *no* restriction on $G[V_R]$; hence in particular whenever $\mathrm{SCC}(G) \le 2$), Robber wins iff Robber wins within at most $1 + (1 + c(|V_C| - 1))|V_R| \le |V|^3$ rounds ($2|V|^3$ plies). Thus the problem lies in $\mathsf{APTIME} = \mathsf{PSPACE}$. For directed instances, it is $\mathsf{PSPACE}$-complete (by Fomin et al. [2011] for directed DAGs), and cannot be $\mathsf{E}$-complete under log-space reductions unless $\mathsf{E} \subseteq \mathsf{PSPACE}$, i.e., $\mathsf{E} \subsetneq \mathsf{PSPACE}$ by Book [1974]; undirected instances lie in $\mathsf{PSPACE}$.
2. **Theorem 2 ($\mathrm{SCC}(G[V_C]) \le 3 \implies \mathsf{E}$-complete):** Directed `Guard` (without prescribed starting positions) restricted to instances with every SCC of $G[V_C]$ of size $\le 3$ is $\mathsf{E}$-complete under log-space reductions (via length order $n (\log n)^3$ from `FormSAT`, `thm:stocha`). Together with Theorem 1, **$s = 2$ vs. $s = 3$ is the exact $\mathsf{PSPACE}$-complete vs. $\mathsf{E}$-complete threshold for $\mathrm{SCC}(G[V_C])$.**
3. **Theorem 3 ($\mathrm{SCC}(G) \le 8 \implies \mathsf{E}$-complete):** Directed `Guard` (without prescribed starting positions) restricted to instances where *every* SCC of the entire graph $G$ has size $\le 8$ is $\mathsf{E}$-complete under log-space reductions (via length order $n (\log n)^4$ from `FormSAT`; $O((p+f)(\log p)^2)$ edges and $O(|\mathcal{F}|(\log|\mathcal{F}|)^3)$ bits). Together with Theorem 1, the threshold for $\mathrm{SCC}(G)$ to jump from $\mathsf{PSPACE}$-complete to $\mathsf{E}$-complete exists and lies in $\{3, 4, 5, 6, 7, 8\}$.

## Step-0 Novelty Receipt (UTC `2026-12-22T20:11Z–20:16Z`)

- Local `targets/*/TARGET.md` grep (`1112.6140`): `0` hits. `tools/novelty_grep.py 1112.6140`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail`: `1112.6140` -> `{}`; `Valla` -> `{}`; `guarding game` -> `{}`; `Samal` -> unrelated (star chromatic index, pentagon problem, Cayley cores, etc.).
- `DC`: `0`; `ZN`: `0`; `HAL`: `0` relevant (16 unrelated matches); `GH` (`1112.6140` and `guarding game Samal Valla`): `0`.
- `CR` (`10.1016/j.tcs.2013.11.034`): `is-referenced-by-count: 2` (TCS 521:92–106, Feb. 2014).
- `OCv2` (`doi:10.1016/j.tcs.2013.11.034`): `3` citers total, all checked via CrossRef title:
  - `10.1007/978-3-031-75409-8_2` (2025): *"Fast Winning Strategies for the Attacker in Eternal Domination"*
  - `10.1016/j.ic.2023.105049` (2023): *"Can Romeo and Juliet meet? Or rendezvous games with adversaries on graphs"*
  - `10.1007/978-3-030-86838-3_24` (2021): *"Can Romeo and Juliet Meet? or Rendezvous Games with Adversaries on Graphs"*
  None address SCC-size thresholds for `Guard`.
- `search_web`: `0` resolutions of the SCC-size threshold for `Guard`.
- Residual: `OA`/`S2` hit daily/intermittent `HTTP 429` during this session; re-check once rate limits clear.

## Verification Receipts (Post-R2 Repair)

- **Exact verification command:** `.venv/bin/python -B -W error -u targets/samal-1112.6140-guarding-scc-deg/verify.py` (exit `0`, `ALL SUITES PASS`, `AST_CLEAN_OK`: stdlib-only, `0` floats/complex, `0` `/`, `//`, `**`; Suite 1: 251 instances; Suite 2: 41 FormSAT instances + dynamic non-`r_init` + `K_2` mutation; Suite 3: 26 FormSAT instances across `R1C1`, `R2C1-multiArnold`, `R1C2` + 16/16 dynamic non-`r_init` + `B1` negative regression + dynamic 3-cycle `FLG_C` mutation).
- **SHA-256 digests (post-R2 repair):**
  - `PROOF.md`: `65a884d14d19aaf750d3296b8a8ddfb4b30382da089c18e41bf89c2b0f80a2d0`
  - `verify.py`: `cdadf15d39c803306ccd991292811103285a3b189cfa8e04d7cd80a7df2a6105`
  - `tools/.arxiv_cache/eprint/1112.6140.src`: `986c47cd59f05f598e3a70efee415f0d75e0c4d624353c7f1e38605533beea10`
