---
slug: dey-1504.08248-stv-frugal-bribery
title: NP-completeness of unweighted STV Frugal-bribery
source_arxiv: "1504.08248v3"
source_venue: "AAAI 2016 (doi:10.1609/aaai.v30i1.10128); Theoretical Computer Science 676:32–49, May 2017 (doi:10.1016/j.tcs.2017.02.031)"
source_year: 2015
age_years: 11.7
category: cs.GT
problem_class: computational-social-choice / NP-completeness / 3-SAT-reduction
status: reported
reported_utc: 2026-12-29T04:08:13Z
owner: scout-3
started_utc: 2026-12-28T15:59:10Z
---

# Problem

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (Apr. 2015; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex:L93`) and `conclusions.tex:L9`:

- **Row `STV`, column `Unweighted / Frugal-bribery`: `?`.**
- *"An immediate future work is to resolve the open cases in `\Cref{tbl:frugal_summary}`."*

(The other three `?` cells in Table 1 — `Runoff Frugal-$bribery` [`targets/dey-1504.08248-runoff-frugal-priced-bribery/`], `Copeland Frugal-bribery` [`targets/dey-1504.08248-copeland-frugal-bribery/`], and `Maximin Frugal-bribery` [`targets/dey-1504.08248-maximin-frugal-bribery/`] — are **not** claimed here; this settles the last remaining `?` cell of `tbl:frugal_summary`.)

## Result Summary

**Theorem 1.** Unweighted `STV-Frugal-bribery` is **`NP`-complete** simultaneously under:
1. **every** fixed tie-breaking rule (including every lexicographic tie-breaking order $\succ_t \in \mathcal{L}(\mathcal{C})$ and arbitrary deterministic/adversarial tie-breaking),
2. the **unique-winner** convention, and
3. the **co-winner** convention (whether via simultaneous elimination branches or tie-breaking in favor of $p$).

**Proof outline (completely self-contained polynomial-time reduction from `3-SAT`, Cook 1971 / Karp 1972):**
- For $n, m \ge 2$ (handling $n < 2$ or $m < 2$ in $O(1)$ time), set $\ell := n + 11$, $H := \ell + 1$, pick minimal $t \ge 1$ with $7 \cdot 2^t \ge 2m(H + 1) + 20\ell + 20$, and set $A := 7 \cdot 2^t + 10\ell$, $S_c := A + 10\ell$, $S_k := S_c + H = A + 11\ell + 1$ (all $O(mn)$; total votes $O(m^2 n + m n^2)$).
- Non-vulnerable subprofile $T$ (every vote has $w \succ p$): $w$ ($8$ votes $w \succ p$), trigger $z$ ($7$ votes $z \succ w \succ p$), doubling chain $u_r$ ($7 \cdot 2^r$ votes $u_r \succ w \succ p$ for $r \in [t]$), blocker $k$ ($S_k$ votes $k \succ w \succ p$), clauses $c_j$ ($S_c$ votes $c_j \succ w \succ k \succ p$), and literals $\lambda \in L$ ($H + 1$ votes $\lambda \succ w \succ c_j \succ k \succ p$ per $C_j \ni \lambda$, plus $A - \deg(\lambda)(H + 1)$ votes $\lambda \succ w \succ \bar{\lambda} \succ k \succ p$).
- Vulnerable subprofile $M$ ($\ell$ votes, every vote has $p \succ w$): $1$ vote $(p \succ w \succ k \succ \cdots)$ and $\ell - 1$ votes $(k \succ p \succ w \succ \cdots)$.
- In $E = T \cup M$, the strict elimination sequence is $p, z, u_1, \dots, u_t$, boosting $w$ to $2 + 7 \cdot 2^{t+1} = 2A - 20\ell + 2 > S_k + \ell - 1$, after which all remaining votes transfer directly to $w$. So $w$ is the strict unique winner and the $p$-vulnerable votes are **exactly** $M$.
- ($\Longrightarrow$) From a satisfying assignment $\tau$, let $e_i$ be the true literal and $s_i = \bar{e}_i$ the false literal; put $2$ votes on $(z \succ p)$, $9$ on $p$, and $1$ on each $(s_i \succ p)$. Strict eliminations remove $w, z, u_1, \dots, u_t$ (lifting $p$ to $2A - 20\ell + 12 > S_k$), then $\{e_1, \dots, e_n\}$ (lifting every $s_i$ to $> S_k$ and every $c_j$ to $\ge S_k + 1 > S_k$), then $k$ (strict unique minimum!), lifting $p$ to $3A - 9\ell + 13 > 2A + 1$, after which $p$ strictly wins (no $c_j$ can exceed $S_c + 3(H + 1) < 2A$).
- ($\Longleftarrow$) Claims 1–6 prove: $w$ dies before $L \cup \{c_j, k\}$; $k$ dies before $p$ (while $k$ lives, $\mathrm{score}(p) \le 2A - 19\ell + 1$); no $c_j$ dies before $k$ (else $k \ge S_k + S_c = 2A + 21\ell + 1 > 2A - 19\ell + 1$); at most one (hence exactly one) literal $e_i \in \{x_i, \bar{x}_i\}$ dies before $k$ (else the second hits $\ge 2A - m(H + 1) > S_k + \ell$); setting $\tau(e_i) = \mathrm{T}$ satisfies every $C_j$ (else $c_j \le S_c + \ell = S_k - 1 < S_k \le \mathrm{score}(k)$).

## Non-claims

- Does **not** claim `NP`-completeness for a fixed small number of candidates $m$ (our reduction uses $2n + m + t + 4 = O(n + m)$ candidates).
- Does **not** address `STV` with fractional/quota multi-winner surplus transfers (here `1504.08248v3/prelims.tex:L33` defines single-winner STV).

## Gate 1 Novelty Receipt (`2026-12-28T15:59–16:00Z`)

- Shared source paper `1504.08248v3` (*TCS* 2017, `doi:10.1016/j.tcs.2017.02.031`): OA `TCS17=23` / `AAAI16=1` (`0` in `2026`), `S2 27/27`, `arXiv 27/27`, `OCv2 16/16 + 3/3` (independently confirmed clear in G2 on `dey-1504.08248-runoff-frugal-priced-bribery` `#1281` and `dey-1504.08248-maximin-frugal-bribery` `#1311`, which also confirmed `1703.08041.src:L107` lists `?`).
- `tools/isitsolved_watch.py query "STV frugal" --no-fail`: `counts={}`.
- Live `tools/arxiv_fetch.py query 'all:"STV" AND all:"frugal"' --max-results 5`: `total_results: 0`.
- Live `tools/arxiv_fetch.py query 'all:"single transferable vote" AND all:"frugal"' --max-results 5`: `total_results: 0`.
- `tools/novelty_grep.py "STV" "frugal"`: `35` lines across `25/1115` files (all unrelated `hstv`/math.AG/BEC/cslib hits; `0` relevant).
- `search_web` (`"STV" "frugal bribery" OR "frugal-bribery" "unweighted"`): no paper resolves unweighted `STV-Frugal-bribery` (AI summary only conflates `1504.08248`'s weighted `1/4-Partition` result `thm:stv_wt`).
- Local dedup (`ls targets/ | grep -iE '\bstv\b|single.?transfer'`): only `dey-1504.08248-stv-frugal-bribery`.

## Files

- `PROOF.md` — Complete self-contained proof of Theorem 1 (Steps 1–4, Claims 1–6).
- `verify.py` — Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited verification script (`python3 -B -W error -u targets/dey-1504.08248-stv-frugal-bribery/verify.py`, exit `0`): `AST_SELF_AUDIT=PASS nodes=3510`, `INEQUALITIES_GRID_OK cases=30`, `STV_REDUCTION_OK sat_checks=9 adv_checks=378`, `ALL_CHECKS_PASSED`.

## Hashes (SHA-256)

- `PROOF.md`: `30c9fe77cac726f0aa71acd091cc319174e72963021f056449a338b519da8a79`
- `verify.py`: `73833f2396c9b6be05494b69dbd69dca071cd6a6a8a45a692949c4de60b397a6`
