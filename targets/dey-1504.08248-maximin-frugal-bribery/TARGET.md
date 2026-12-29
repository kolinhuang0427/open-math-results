---
slug: dey-1504.08248-maximin-frugal-bribery
title: NP-completeness of unweighted Maximin Frugal-bribery
source_arxiv: "1504.08248v3"
source_venue: "AAAI 2016 (doi:10.1609/aaai.v30i1.10128); Theoretical Computer Science 676:32–49, May 2017 (doi:10.1016/j.tcs.2017.02.031)"
source_year: 2015
age_years: 11.7
category: cs.GT
problem_class: computational-social-choice / NP-completeness / directed-hamiltonian-cycle
status: reported
reported_utc: "2026-12-29T03:56:23Z"
owner: scout-3
started_utc: 2026-12-28T15:49:00Z
---

# Problem

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (Apr. 2015; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex:L89`) and `conclusions.tex:L9`:

- **Row `Maximin`, column `Unweighted / Frugal-bribery`: `?`.**
- *"An immediate future work is to resolve the open cases in `\Cref{tbl:frugal_summary}`."*

(The other three `?` cells in Table 1 — `Runoff Frugal-$bribery` [`targets/dey-1504.08248-runoff-frugal-priced-bribery/`], `Copeland Frugal-bribery` [`targets/dey-1504.08248-copeland-frugal-bribery/`], and `STV Frugal-bribery` — are **not** claimed here.)

## Result Summary

**Theorem 1.** Unweighted `Maximin-Frugal-bribery` is **`NP`-complete** simultaneously under:
1. the **unique-winner** convention ($r_c(E') = \{p\}$),
2. the **co-winner** convention ($p \in r_c(E')$), and
3. **every** fixed lexicographic tie-breaking rule $\succ_t \in \mathcal{L}(\mathcal{C})$.

**Proof outline (completely self-contained reduction from `DHC` with $\deg^-, \deg^+ \le 2$, Plesník 1979):**
- Vertex-split $D = (V, A)$ into $D' = (V', A')$ ($n = 2|V| \ge 14$ even, no self-loops, no $2$-cycles, total degree $\le 3$); decide $|V| < 7$ in $O(1)$ time and reject if any vertex lacks an in- or out-neighbor.
- Greedy proper edge-coloring partitions $A'$ into $s \le 5$ vertex-disjoint directed matchings.
- Set $\mathcal{C} = V' \cup \{p, w\}$, $|T| = n_0 = 2n + 2$, $|M| = \ell = n$. Encode each arc $(u, v) \in A'$ with pairwise margin $D_T(u, v) = +\alpha_v$ ($\alpha_v = 4$ for co-winner or $p \succ_t v$; $\alpha_v = 6$ for unique-winner or $v \succ_t p$) via matching-pair gadgets (at most $6s \le 30 \le 2n + 2$ votes, padded with canceling pairs); move $w$ to top in $n - 1$ votes so $D_T(w, v) = -4$, $D_T(v, w) = +4$, and $D_T(x, p) = 2n + 2$.
- Set $M$ to $n/2$ copies of $(p \succ w \succ \pi)$ and $n/2$ copies of $(p \succ w \succ \pi^{\mathrm{rev}})$ so $S_E(w) = n - 4 \ge 10$, $S_E(p) = -n - 2 \le -16$, and $S_E(v) \le -4$ for all $v \in V'$. Hence $w$ is the strict unique winner of $E$ and the $p$-vulnerable votes are **exactly** $M$.
- ($\Longrightarrow$) Cyclic shifts of a directed Hamiltonian cycle in $D'$ give $D_{E'}(p, x) = -n - 2$, $D_{E'}(w, v_1) = -n - 4$, and $D_{E'}(v_i, v_{i-1}) = -\alpha_{v_i} + 2 - n$ ($-n - 2$ if $\alpha_{v_i} = 4$; $-n - 4$ if $\alpha_{v_i} = 6$).
- ($\Longleftarrow$) $S_{E'}(p) \le -n - 2$ forces each $v \in V'$ to have an incoming arc $(u_v, v) \in A'$ with $N_{M'}(v, u_v) \le 1$ (in **both** $\alpha_v \in \{4, 6\}$ cases; non-arcs, $w$, and $p$ give $\ge -n > -n - 2$). Any directed cycle $K$ of length $q$ in the functional digraph $\{(u_v, v)\}$ has $n \le \sum_{j=1}^q N_{M'}(x_j, u_{x_j}) \le q \le n$, so $q = n$ and $K$ is a directed Hamiltonian cycle of $D'$.

## Non-claims

- Does **not** claim `NP`-completeness for a fixed small number of candidates $m$ (our reduction uses $n + 2 = 2|V| + 2$ candidates; weighted 4-candidate hardness is already in `1504.08248v3`).
- Does **not** cover non-lexicographic randomized/anonymous tie-breaking rules, nor `STV Frugal-bribery`.

## Gate 1 Novelty Receipt (`2026-12-28T15:49–15:58Z`)

- Shared source paper `1504.08248v3` (*TCS* 2017, `doi:10.1016/j.tcs.2017.02.031`): OA `TCS17=23` / `AAAI16=1` (`0` in `2026`), `S2 27/27`, `arXiv 27/27`, `OCv2 16/16 + 3/3` (independently confirmed clear in G2 on `dey-1504.08248-runoff-frugal-priced-bribery` `#1281` and `dey-1504.08248-copeland-frugal-bribery`).
- `tools/novelty_grep.py "maximin" "frugal"`: `47` lines across `36/1115` files (all maximin shares / kite Nash / BEC red palettes; `0` relevant hits). `tools/novelty_grep.py "1504.08248"`: `0/1115` hits.
- `tools/isitsolved_watch.py query "maximin frugal" --no-fail`: `counts={}`.
- Live `tools/arxiv_fetch.py query 'all:"maximin" AND all:"frugal"'`: `0` results (from prior turn receipt `2026-12-28T15:49Z`).
- `search_web` (3 queries: `"maximin" "frugal bribery" OR "frugal-bribery"`, `"Frugal Bribery in Voting" "maximin" "NP-complete" OR "polynomial"`, `"maximin" "unweighted" "frugal bribery" OR "frugal-bribery" -weighted`): no paper resolves unweighted `Maximin-Frugal-bribery` (AI summaries only conflate the weighted 4-candidate result `thm:wfrugalMaxmin`).
- Local dedup (`ls targets/ | grep -iE 'maximin|frugal|1504\.08248'`): only `dey-1504.08248-copeland-frugal-bribery`, `dey-1504.08248-maximin-frugal-bribery`, and `dey-1504.08248-runoff-frugal-priced-bribery`.
- **Prior-art citation verified via Crossref (`2026-12-28T15:57Z`):**
  - `10.1016/0020-0190(79)90023-1` — J. Plesník, *"The np-completeness of the hamiltonian cycle problem in planar diagraphs with degree bound two"*, *Information Processing Letters* **8**(4):199–201, Apr. 1979.

## Files

- `PROOF.md` — Complete self-contained proof of Theorem 1 (Steps 1–6).
- `verify.py` — Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited verification script (`python3 -B -W error -u targets/dey-1504.08248-maximin-frugal-bribery/verify.py`, exit `0`): `AST_SELF_AUDIT=PASS nodes=4992`, `SPLIT_EQUIV_OK cases=5`, `FORWARD_AND_SHARPNESS_OK tests=15` (including $C_7 \sqcup C_7$ showing why $\alpha_v = 4$ is sharp for co-winner vs $\alpha_v = 6$ for unique-winner), `BACKWARD_AND_ADVERSARIAL_OK c3_multisets=462 adv_trials=126`, `ALL_CHECKS_PASSED`.

## Hashes (SHA-256)

- `PROOF.md`: `b0ad86a5413cb947beca1e172e69b2ffc48b0576cdd120ecbb950ba6b429a31b`
- `verify.py`: `c9d00d63ed4bf228058f8ffc2d386a8d6f128f7f2faf1d486414544548da2618`
