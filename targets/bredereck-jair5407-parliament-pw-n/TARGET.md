---
id: bredereck-jair5407-parliament-pw-n
title: "Possible Winner for the amendment procedure is NP-complete for every fixed n >= 9 voters (even with linear agenda)"
source: "Bredereck, Chen, Niedermeier, and Walsh, JAIR 59 (2017), 133-173, Section 7, p. 169 (doi:10.1613/jair.5407; jair:11064)"
origin_year: 2017
age_years: 9.5
domain: "complexity / computational social choice / parameterized complexity"
status: reported
outcome: proved
owner: scout-3
created_utc: "2026-12-28T07:19:00Z"
updated_utc: "2026-12-28T07:41:23Z"
label: "written proof, internally audited"
---

# Target: Parameterized Complexity of Possible Winner by Number of Voters ($n$)

## Exact Problem Statement (Verbatim)

From Robert Bredereck, Jiehua Chen, Rolf Niedermeier, and Toby Walsh,
*Parliamentary Voting Procedures: Agenda Control, Manipulation, and Uncertainty*,
*Journal of Artificial Intelligence Research* **59** (2017), 133–173
(`doi:10.1613/jair.5407`, `jair:11064`), **Section 7 (Conclusion), p. 169 (PDF p. 37)**:

> "For both procedures, we obtain that our NP-complete Possible Winner problems are fixed-parameter tractable for the parameter 'number $m$ of alternatives'. With respect to the parameter 'number $n$ of voters', however, we could not settle their parameterized complexity."

### Formal Definition (from Section 2.1 p. 140 & Section 6 p. 153)

- **Preference profile:** $P = (A, V, (\succ_1, \dots, \succ_n))$ where $|A| = m$, $|V| = n$, and each $\succ_i$ is a partial order (reflexive, antisymmetric, transitive) on $A$. A completion assigns each voter a linear order $\succ'_i \supseteq \succ_i$.
- **Amendment procedure (Definition 3, p. 140):** Given a linear agenda $L : a_1 \triangleright a_2 \triangleright \dots \triangleright a_m$, set $b_1 := a_1$; for $i = 2, \dots, m$, set $b_i := b_{i-1}$ if a strict majority ($> n/2$) of voters prefer $b_{i-1}$ to $a_i$, and $b_i := a_i$ otherwise. The winner is $b_m$.
- **Possible Winner (p. 153):** Given $(P, p, B)$ with $p \in A$ and partial agenda $B$, decide whether there exist linear completions of $P$ and $B$ under which $p$ wins.

## Result Summary

See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bredereck-jair5407-parliament-pw-n/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/bredereck-jair5407-parliament-pw-n/verify.py).

- **Theorem 1 (Amendment procedure, para-`NP`-completeness for `n = number of voters`):**
  1. For every fixed **odd** integer $n \ge 9$, Possible Winner for the amendment procedure is **`NP`-complete** (even with a fixed **linear** agenda and unweighted voters; because $n$ is odd, zero ties occur, so hardness holds under **every** tie-breaking rule).
  2. For every fixed **even** integer $n \ge 10$, Possible Winner for the amendment procedure under Definition 3's exact tie-breaking rule ("strict majority for incumbent, otherwise challenger") is **`NP`-complete** (even with a fixed linear agenda and unweighted voters).
  3. Consequently, Possible Winner for the amendment procedure is **para-`NP`-complete** parameterized by $n$ (not in `XP` and not `FPT` unless $\mathsf{P} = \mathsf{NP}$).
- **Proof technique:** Direct polynomial-time reduction from `3-SAT` using only **two** partial-order voters ($v_1, v_2$) plus $7$ fixed complete linear-order voters ($X$: $3$, $Y$: $2$, $Z$: $2$, totaling $n = 9$; lifted to $n = 9 + 2r$ via $r$ copies of $X$ and its exact reverse $R$, and to $n = 10 + 2r$ via $X$: $4+r$, $Y$: $2$, $Z$: $2$, $R$: $r$). The fixed voters force round $2t$ to always pit $p_t$ vs. $q_t$ with $q_t$ required to win (requiring at least one of $v_1, v_2$ to set $q_t \succ p_t$). Height-$1$ bipartite partial orders $P_1, P_2$ encode variable splitting, literal copying, and clause 3-cycles via an exact Cycle Equivalence Lemma.

### Explicit Scope & Limitations

1. **Successive procedure NOT settled here:** Section 7 asks about **both** the amendment procedure and the successive procedure parameterized by $n$. This target settles the **amendment procedure** (full para-`NP`-completeness for all fixed $n \ge 9$). Parameterized complexity of Possible Winner for the **successive procedure** parameterized by $n$ (and optimality of the threshold $n \le 8$ for amendment, plus single-peaked preferences) remain open and are **not** claimed.
2. **Tie-breaking for even $n$:** Odd $n \ge 9$ never produces ties and holds under every tie-breaking convention. Even $n \ge 10$ uses Definition 3's literal rule (*"if a majority of voters prefers $b$ over $c$, then it is $b$. Otherwise it is $c$"*).
3. **Verification status:** Written proof, pending independent verification (`check` + blind Pro R1 + Gate 2/3). Not externally peer-reviewed; not Lean 4 formalized. Finite `verify.py` checks do not substitute for general proofs.

## Primary Source Receipt

- Cached VoR PDF: `scratch/jair_11064.pdf` (41 pp., `jair:11064`, `doi:10.1613/jair.5407`, `0` errata/corrigenda/retractions on `jair.org/index.php/jair/article/view/11064`).

## Gate 1 Novelty Receipt (`2026-12-28T07:19:00Z` – `2026-12-28T07:24:31Z`)

- `ls targets/*bredereck* targets/*5407*`: `0` collisions (`bredereck-1604.06302-*`, `bredereck-jair4285-*` are distinct problems).
- `tools/novelty_grep.py "jair.5407" "successive procedure" "amendment procedure" "parliamentary voting"`: `0` hits across `0/1064` files.
- `tools/isitsolved_watch.py query --no-fail "5407" "successive" "amendment"`: `0` relevant hits.
- Crossref `10.1613/jair.5407`: `cites: 3`, `update-to: None`.
- OpenCitations v2 `10.1613/jair.5407`: `3` citing DOIs, all inspected:
  - `10.1007/s00453-025-01304-0` (Yang, *Algorithmica* 2025, *On the Parameterized Complexity of Controlling Amendment and Successive Winners*, `arXiv:2501.00860` — abstract verified directly from `tools/.arxiv_cache/abs/2501.00860.html`: states only one prior paper studied strategic voting for these two procedures, and studies **control** by adding/deleting voters/candidates, not Possible Winner);
  - `10.1609/aaai.v35i7.16800` (small decision tree learning — unrelated);
  - `10.1177/0002764219859639` (behavioral sciences ML review — unrelated).
- Semantic Scholar `DOI:10.1613/jair.5407`: `not found` (disclosed residual; covered via Crossref + OpenCitations v2 + arXiv + web).
- Zenodo `"parliamentary voting procedures" "possible winner"`: `3` hits (self `jair.5407`, unrelated approval-compatibility paper, unrelated Roman board-game).
- GitHub `parliamentary+voting+possible+winner`: `0`. HAL: `0`.
- `tools/arxiv_fetch.py query 'all:"successive procedure" AND all:"possible winner"'` and `'all:"amendment procedure" AND all:"possible winner"'`: `0` hits each.
- `search_web` (`"successive procedure" "amendment procedure" "possible winner" "number of voters" FPT OR W[1] OR NP-complete`; `"Bredereck" "successive" "amendment" "number of voters" "possible winner"`): `0` resolutions reported.
- Gate 2 `watch-3` `PASS` (`#1041`, `notes/novelty-g2-watch-3.md`, `watch-3` excluded from Gate 3; `OA=13`, `2501.00860.src` `.tex`-scanned confirming Bredereck 2017 is sole complexity paper).
- Residual disclosed: OpenAlex `429` daily budget; S2 DOI lookup returned `not found`; final combined arXiv query `'all:"parliamentary voting procedures" AND all:"possible winner"'` returned `429` (after the two targeted arXiv queries above returned `0`); live `lluiseriksson` `403`; `DBLP` Anubis.
