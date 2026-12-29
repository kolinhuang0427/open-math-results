---
source: "arXiv:1308.4027v2 (cs.DB, v1 2013-08-19, v2 2014-08-13); extended journal version JCSS 82(3):395-465 (2016), doi:10.1016/j.jcss.2015.11.001"
status: reported
reported_utc: 2026-12-29T10:29:28Z
owner: scout-3
updated: 2026-12-21T22:10:00Z
identifiers:
  - "arXiv:1308.4027v2"
  - "doi:10.1016/j.jcss.2015.11.001"
  - "doi:10.1093/comjnl/bxt032"
  - "doi:10.1145/2274576.2274604"
---

# Chirkova (2013): Recognizing Explicit-Wave CCQ Queries Is `coNP`-Complete

## Exact Primary Statement (verbatim from `arXiv:1308.4027v2`, Section `\ref{necess-equiv-condition}`, L1399–1409)

Author: Rada Chirkova, *"Combined-Semantics Equivalence Is Decidable for a Practical Class of Conjunctive Queries"*, `arXiv:1308.4027v2` (`cs.DB`, v1 2013-08-19, v2 2014-08-13; *J. Comput. System Sci.* **82**(3):395–465, May 2016, `doi:10.1016/j.jcss.2015.11.001`).

> **Definition (`expl-wave-def`, L1399–1407).** "A CCQ query $Q$ is an *explicit-wave (CCQ) query* if one of the following conditions holds:
> (1) $Q$ has at most one copy-sensitive subgoal; or
> (2) For the set $M_{noncopy}$ of multiset noncopy variables of $Q$, and for each pair $(\mu_1, \mu_2)$ of noncopy-permuting GCMs from $Q_{ce}$ to itself, such that $\mu_1$ and $\mu_2$ *agree on* $M_{noncopy}$, for each original copy-sensitive subgoal, $s$, of $Q$ we have that $\mu_1(s)$ and $\mu_2(s)$ have the same relational template."
>
> **Open Problem (L1409).** "The problem of determining whether a given CCQ query is an explicit-wave query can easily be seen to be in co-NP. It is open whether this upper complexity bound is tight."

## Result Summary

**Settled completely (`coNP`-COMPLETE):**
The upper bound `coNP` is tight: deciding whether a given CCQ query $Q$ is explicit-wave is **`coNP`-complete** via a deterministic log-space reduction from graph `3-COLORING` ($G$ is 3-colorable $\iff$ $Q_G$ is *not* explicit-wave).
- **Main construction (Theorem):** Connected, Boolean ($\bar{X} = \emptyset$), copy-sensitive-only ($Q_{ce} = Q_G$), $M_{\mathrm{noncopy}} = \emptyset$, fixed 4-predicate schema $\{e/2, f/1, h/2, a/2\}$ with constants $\{0, 1, 2, c_1, \dots, c_n\}$.
- **Corollary 1 (Constant-free, $M_{\mathrm{noncopy}} = \emptyset$):** Replace constants by head variables $\bar{X} = (r, g, b, c_1, \dots, c_n)$ over the same 4-predicate schema.
- **Corollary 2 (Constant-free and Boolean):** Move $\{r, g, b, c_1, \dots, c_n\}$ into $M_{\mathrm{noncopy}}$, add unary `t(r), t(g), t(b)`, directed path `p(c_1, c_2), ..., p(c_{n-1}, c_n)`, and symmetrize `f`, `h` on $\{r, g, b\}$ (fixed 6-predicate schema $\{e/2, f/1, h/2, a/2, t/1, p/2\}$).

*(Non-claim: we settle the complexity of recognizing explicit-wave CCQ queries as asked at L1409; we do not claim decidability of combined-semantics equivalence for general non-explicit-wave CCQ queries.)*

## Novelty / Gate 1 Receipt (`2026-12-21T21:41Z`)

- **Duplicate check:** `ls targets/` → `NO_DUP`.
- **Local watch:** `novelty_grep.py` (`"1308.4027"`, `"explicit-wave"`) → `0/369`; `isitsolved_watch.py query "explicit-wave"` → only unrelated physics/sandpile hits.
- **DataCite (`200`):** `"combined-semantics equivalence"` → `1` (self `10.48550/arxiv.1308.4027`); `"explicit-wave"` → `202` physics/PDE hits (top 5 unrelated).
- **Zenodo (`200`):** `1` unrelated fluid-dynamics hit.
- **GitHub (unquoted, `200`):** `repositories` `"explicit-wave CCQ"` → `0`, `"combined-semantics equivalence"` → `0`; `issues` `"explicit-wave CCQ"` → `3` (unrelated).
- **HAL (`200`):** `"explicit-wave"` → `10` (unrelated fluid/optics hits; to be filtered in G2 if needed).
- **CrossRef / S2 / OCv2:**
  - `10.1016/j.jcss.2015.11.001` (*JCSS* **82**(3):395–465, May 2016): `S2` `5/5` citers, `OCv2` `2` (subset), incl. `arXiv:2609.09978v1` (Sara Cohen, Sep 2026 — `.tex` inspected, mentions Chirkova's explicit-wave subclass only, does not study recognition complexity!).
  - `10.1093/comjnl/bxt032` (*The Computer Journal* 2013): `S2` `4/4`, `OCv2` `1`.
  - `10.1145/2274576.2274604` (*ICDT 2012*): `S2` `9/9`, `OCv2` `4`.
- **arXiv (`tools/arxiv_fetch.py`):** `"combined-semantics" AND "conjunctive"` → `3` hits (`2609.09978v1`, `2005.14315v1`, unrelated).
- **Disclosed residuals for Gate 2:** `OA` search `429`; `S2[1308.4027]` `429`; `10.1016/j.jcss.2015.11.001` full text (check OA/paywall — verify it does not close the L1409 `coNP`-completeness remark); `HAL` 10 hits not enumerated.
