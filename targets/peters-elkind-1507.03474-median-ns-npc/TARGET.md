---
id: peters-elkind-1507.03474-median-ns-npc
title: "`NP`-completeness of Nash stability existence (`NS-existence`) in cardinal Median hedonic games on `S` (including self)"
source: arXiv:1507.03474v1 (Dominik Peters & Edith Elkind, 2015; IJCAI 2015:1110–1116)
section: Table 1 (ResultsTable.tex L48, `Median` column `NS` = `\open`); §6 (tex/6-Applications.tex L153–158)
status: reported
reported_utc: 2026-12-29T16:08:00Z
owner: scout-2
updated: 2026-12-29T16:08:00Z
---

## Exact Source Problem Statement
From `arXiv:1507.03474v1` (*Simple Causes of Complexity in Hedonic Games*, Dominik Peters & Edith Elkind, *IJCAI 2015*), Table 1 (`ResultsTable.tex` L48) and §6 (`tex/6-Applications.tex` L153–158):
- `Median Games`: *"Agents evaluate coalitions according to their median value, which in odd-size coalitions is the middle element, and in even-size coalitions is the mean of the middle two elements."*
- In `tex/6-Applications.tex` L153–158, Peters & Elkind note that `NS` and `IS` follow from their framework when agents take the median of $S \setminus \{i\}$, leaving `NS`, `IS`, and `SNS` **open** (`\open`) in `ResultsTable.tex` L48 for standard Median games evaluating the median of $S$ (including $i$).

## Main Result (`PROOF.md`, verified by `verify.py`)
**Theorem 1 (`NS-existence` for cardinal Median games on $S$ is $\mathsf{NP}$-complete):**
Deciding whether a cardinal **Median hedonic game** (where agent $i$'s utility for $S \ni i$ is the median of the multiset $\{v_i(j) : j \in S\}$, mean of middle two when $|S|$ is even) admits a **Nash-stable (`NS`)** partition is **$\mathsf{NP}$-complete**, already with constant integer valuations $v_i(j) \in \{-1, 0, 1, 2, 4, 6, 8\}$ and $v_i(i) = 0$ (and equivalently, by translation invariance of the median, with non-negative valuations in $\{0, 1, 2, 3, 5, 7, 9\}$ and $v_i(i) = 1$).

The proof adapts Peters & Elkind's bipartite `(3, B2)-SAT` reduction (`Appendix.tex`, `Proof of Theorem 2`) by overcoming the failure of strict $\{1|1\}$-toxicity on $S$ (since $\mathrm{median}(-1, 0, f) = 0$ ties $\{i\}$ rather than falling below $0$):
- Attach a **bait** agent $u_b$ ($v_u(u_b) = 1$, all other incident values $-1$) to every core/auxiliary owner so every owner must achieve strictly positive utility $\ge \frac{1}{2}$ (forcing every core coalition to have size $\le 2$ via girth $\ge 8$).
- Attach a two-agent **escape/trap** gadget $(x_{\mathrm{pos}}', x_{\mathrm{pos}}'')$ (and symmetrically $(x_{\mathrm{neg}}', x_{\mathrm{neg}}'')$) with one-way weights $v(x_1, x_{\mathrm{pos}}') = v(x_2, x_{\mathrm{pos}}') = 4$ so that if a false literal $x_2$ pairs with its clause, $x_1$ (in $\{x_{\mathrm{main}}, x_1\}$ at utility $1$) strictly benefits by joining $\{x_{\mathrm{pos}}, x_{\mathrm{pos}}'\}$ (median of $\{0, 4, 6\} = 4 > 1$), while a true literal matched to its clause (utility $4$) does not strictly benefit ($4 \not> 4$).

## Scope Note (What Remains Open)
- `IS-existence` for cardinal Median games on $S$ (the bait trick requires unilateral entry without bait consent). *(Note: `SNS-existence` was subsequently settled separately as sibling target `peters-elkind-1507.03474-median-sns-nph`, published as `#368` in `094e802ba`.)*
- Ordinal lower-median variant on $S$, and social variant restricted to $v_i(j) \ge 0$ with $v_i(i) = 0$ (our non-negative shift sets $v_i(i) = 1$).

## Dedup Notes (2026-12-23)
- `targets/` & `INDEX.md` / `RESULTS.md`: 0 hits for `1507.03474` or `median` hedonic games.
- `tools/isitsolved_watch.py query 1507.03474`: `{}`.
- DataCite API: `DC_1507: 0`.
- `tools/novelty_grep.py "1507.03474" "median game" "median hedonic"`: 0 hits across `500` files.
- `search_web`: 0 prior papers solving `NS-existence` for cardinal Median games on $S$ (note: `1507.03474` itself left `NS` `\open` in `ResultsTable.tex` L48).
