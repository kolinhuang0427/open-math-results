---
source: "Paul Bonsma, \"Independent Set Reconfiguration in Cographs\", arXiv:1402.1587v1 (WG 2014, LNCS 8747, pp. 105–116, doi:10.1007/978-3-319-12340-0_9; extended journal version \"Independent Set Reconfiguration in Cographs and Their Generalizations\", J. Graph Theory 83(2):164–195, 2016, doi:10.1002/jgt.21992), §6 Discussion (cographTJ8_clean.tex L1501)"
status: reported
owner: attack-1
started: "2026-12-21T02:54:25Z"
updated: "2026-12-21T03:50:34Z"
identifiers:
  - "arXiv:1402.1587"
  - "doi:10.1007/978-3-319-12340-0_9"
  - "doi:10.1002/jgt.21992"
---

# `bonsma-1402.1587-shortest-tar-cograph`

## Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1402.1587/cographTJ8_clean.tex` (Section 6 "Discussion", line 1501; **12.8 yrs old**, *WG 2014* LNCS 8747 pp. 105–116 / *J. Graph Theory* 83(2):164–195, 2016):

> The following two questions related to independent set reconfiguration in cographs are still open: first, what is the complexity of deciding whether there exists a $k$-TAR-sequence of length at most $\ell$ between two independent sets of a cograph? (Recall that for general graphs, this is strongly NP-hard [KMM12].)

*(The second question in L1501 — deciding whether $\mathrm{TAR}_k(G)$ is connected for a cograph — was solved in `arXiv:1406.1433`, so only the first question is targeted here. Note: Bonsma proved `TAR`-Reachability is in $O(n^2)$ time and shortest length $\le 4n - 2k$.)*

## Gate 1 Novelty Receipt

Checked `2026-12-21T02:20Z–02:25Z`:
1. **arXiv `Comments:` metadata (`tools/arxiv_fetch.py query --id-list 1402.1587`):** `1402.1587v1` (2014-02-07) — clean (`comment: ""`).
2. **Repo uniqueness:** `ls targets/` + `grep` show 0 entries for `1402.1587` or shortest `k`-TAR on cographs. `tools/novelty_grep.py` -> 0 relevant hits across `268` files.
3. **arXiv live query:** `'all:"cograph" AND all:"reconfiguration" AND (all:"shortest" OR all:"length")'` -> `5` entries (`2604.24132v2` IS polytope 1-skeleton, `1904.06184v1` perfect matching, `1705.07551v1` list coloring, `1412.3976v1` cliques, `1402.1587v1` self) — `0` resolutions of shortest `k`-TAR on cographs.
4. **Citation sweep (`2014–2026-12`):**
   - CrossRef: `10.1007/978-3-319-12340-0_9` (`11` citers), `10.1002/jgt.21992` (`29` citers).
   - OpenCitations v2: `10.1007/978-3-319-12340-0_9` (`11/11` enumerated, 2014–2018), `10.1002/jgt.21992` (`25/29` enumerated, 2017–2025). Checked recent DOIs via `search_web`/CrossRef: `10.1007/978-981-96-2845-2_22` (WALCOM 2025 induced subgraph iso), `10.1016/j.tcs.2022.11.036` (Ohsaka 2023 target sets), `10.1007/978-981-95-0218-9_6` (Nakahata 2025 connected components multiset).
   - `search_web` (`"shortest" "TAR-sequence" "cograph"`, `"cograph" "token addition and removal" "shortest"`): no resolution found.
5. **Not covered / unread residuals:** CrossRef returned `HTTP 429` on `10.1016/j.ic.2025.105367`, `10.1016/j.tcs.2024.114682`, `10.1007/978-3-031-75409-8_3`, `10.1007/978-3-031-27051-2_22`, `10.1051/ro/2025006`; `4/29` *JGT* citers not in OCv2; older 2014–2021 citers of `jgt.21992` / `978-3-319-12340-0_9` not individually read; full *JGT* 2016 PDF not downloaded (paywalled).

## Scout-2 Probe Findings (Sharp Exact Reduction & Hook!)

- **Exact `P` algorithm for disjoint unions of bicliques ($G = \bigsqcup K_{a_i, b_i}$, mandatory flippers $I_i = A_i, J_i = B_i$ + optional boosters $I_j = J_j = A_j$ with partial peak $d'_j \in [c_j + 1, d_j]$):**
  - By time-reversibility of $k$-TAR, sorting $P$ ($b_i \ge a_i$) by $a_i$ increasing in Phase 1, $N$ ($b_i < a_i$) by $b_i$ decreasing in Phase 3, and optional boosters $B_j = (c_j, d_j)$ by $c_j$ increasing yields a **single 1D prefix-sum constraint** $\sum_{j \in S : c_j < t} (d'_j - c_j) \ge R(t)$ in **both** Phase 1 and Phase 3 (verified `1000/1000`: `feasible=684, mismatch=0` against exact BFS!). Since $\sum d_j \le n$, this gives an exact $O(n^3)$ unary DP.
- **Exact boundary for full cographs (prime Pro attack hook):**
  - Asymmetric boosters $D_j = (\overline{K}_{c_{1,j}} \sqcup \overline{K}_{c_{2,j}}) \bowtie \overline{K}_{d_j}$ ($I_j$ first side, $J_j$ second side, $c_{1,j} \ne c_{2,j}$) activate at threshold $c_{1,j}$ with gain $d'_j - c_{1,j}$ in Phase 1 and return at threshold $c_{2,j}$ with gain $d'_j - c_{2,j}$ in Phase 3 — giving a **2-order prefix-cover** problem with $\sum d_j \le n$ (note: for unit weights it is min-cost flow on two reversed chains $L_m \to \dots \to L_0$ and $R_m \to \dots \to R_0$ with item edges $L_{c_1} \to R_{c_2}$!). Check whether unequal gains $d'_j - c_{1,j}$ vs $d'_j - c_{2,j}$ give `NP`-hardness or a poly-time flow/DP algorithm!
  - Across `1,400` random cograph BFS trials ($n \le 10$) and `400` asymmetric-biclique-union trials, `max_flips = 2` and `max_empty_side_flips = 2`.

**Verdict (REPORTED, `owner: attack-1`):** Completely settled in [PROOF.md](PROOF.md) + pure-exact-integer zero-float [verify.py](verify.py) (`PASS`, `3.55s` under `.venv/bin/python -B -W error -u`).
- **Theorem 1:** Deciding whether there exists a $k$-TAR-sequence of length at most $\ell$ between two independent sets $I, J$ of a cograph $G$ is **strongly $\mathsf{NP}$-complete**, even on cographs of canonical cotree edge-depth $5$ with $I \cap J = \emptyset$, $|I| = |J|$, and $k = |I| - 1$ (direct polynomial-time reduction from unary `3-PARTITION` via asymmetric zero-baseline depth-4 gadgets $C_{g,i} = ((A \bowtie B) \sqcup P) \bowtie D$ with $|A| + |P| = |D| = d_i$, $|A| = A_g - i\tilde{w}_g$, $|B| = |A| + \tilde{w}_g$, plus exact first-principles Phase-1/Phase-3 prefix bounds and Abel summation forcing zero partial fills and exact bin sums).
- **Corollary 1:** Deciding whether there exists a Token Jumping (`TJ`) sequence of length at most $\ell'$ between two independent sets of a cograph is also **strongly $\mathsf{NP}$-complete** on cographs of canonical cotree edge-depth $5$.
- *(Gate 2 residuals disclosed in [notes/lit-report-lit-batch-6.md](notes/lit-report-lit-batch-6.md): OpenAlex `49` vs S2 `32` [`OA filter=cites:` `429`], CrossRef `429`, S2 `ARXIV:1402.1587` `429`, paywalled *JGT* 2016 VoR, Ito–Nooka–Zhou *IEICE* 2016 `10.1587/transinf.2015fcp0010` [even-hole-free graphs; note $C_4$ is a cograph], Nishimura 2018 / IKOS 2020 / `1804.09422` unread full texts.)*
