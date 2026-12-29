---
slug: lonc-truszczynski-cs0107027-spm-horn-w1
title: Exact W[1]-completeness of deciding exact-k supported models for Horn logic programs (SP_=(H))
source_arxiv: "cs/0107027v2"
source_venue: "ICLP 2001 (LNCS 2237, doi:10.1007/3-540-45635-x_21); ACM Transactions on Computational Logic 4(1):91–119, Jan. 2003 (doi:10.1145/601775.601779)"
source_year: 2001
age_years: 25.4
category: cs.LO
problem_class: parameterized-complexity / logic-programming / W-hierarchy
status: reported
reported_utc: 2026-12-29T00:40:01Z
owner: scout-3
started_utc: 2026-12-28T15:05:32Z
---

# Problem

From Zbigniew Lonc and Mirosław Truszczyński, *"Fixed-parameter complexity of semantics for logic programs"*, `arXiv:cs/0107027v2` (`cs.LO`, July 2001; *ICLP 2001*, `doi:10.1007/3-540-45635-x_21`; *ACM TOCL* **4**(1):91–119, Jan. 2003, `doi:10.1145/601775.601779`), Table 2 and Theorem `\ref{tw14}` (`L379–380, L404–407, L483–486, L1523–1532`):

> *"The problem $\mathcal{SP}_=(\mathcal{H})$ is $\mathrm{W}[1]$-hard and belongs to $\mathrm{W}[2]$. The exact fixed-parameter complexity of $\mathcal{SP}_=(\mathcal{H})$ remains unresolved."*
>
> *"Finally, our work leaves three problems unresolved. While we obtained some bounds for the problems $\mathcal{SP}_=(\mathcal{H})$, $\mathcal{ST}'_\le(\mathcal{A})$ and $\mathcal{ST}'_=(\mathcal{A})$, we did not succeed in establishing their precise fixed-parameter complexities."*

(Note: the other two unresolved problems, $\mathcal{ST}'_\le(\mathcal{A})$ and $\mathcal{ST}'_=(\mathcal{A})$, are already settled as `W[P]`-complete in `targets/truszczynski-cs0002001-co-ssm-wp/`.)

## Exact Problem Definition (`cs/0107027v2` `L506–575, L601–622`)

- A propositional **Horn logic program** $P$ is a finite collection of rules $r$ of the form $p \leftarrow q_1, \dots, q_m$ ($m \ge 0$), where $h(r) = p$ is the head and $b(r) = \{q_1, \dots, q_m\}$ is the (positive) body. $\mathrm{At}(P)$ is the set of all atoms occurring in $P$.
- A subset $M \subseteq \mathrm{At}(P)$ is a **model** of $P$ iff for every $r \in P$, $b(r) \subseteq M \implies h(r) \in M$.
- $M \subseteq \mathrm{At}(P)$ is a **supported model** of $P$ iff $M$ is a model of the Clark completion $\mathrm{comp}(P) = \{ p \Leftrightarrow \bigvee \{ \bigwedge_{q \in b(r)} q : r \in P, h(r) = p \} : p \in \mathrm{At}(P) \}$ (empty disjunction = $\bot$). Equivalently, $M$ is a model of $P$ and for every $p \in M$, there exists $r \in P$ with $h(r) = p$ and $b(r) \subseteq M$.
- **$\mathcal{SP}_=(\mathcal{H})$** (parameterized by $k \in \mathbb{Z}$): Given a finite propositional Horn logic program $P$ and integer $k$, decide whether $P$ has a supported model $M \subseteq \mathrm{At}(P)$ with $|M| = k$.

## Result Summary

**$\mathcal{SP}_=(\mathcal{H})$ is $\mathrm{W}[1]$-complete.**

- **$\mathrm{W}[1]$-hardness:** Established by Lonc & Truszczyński (`cs/0107027v2`, Theorem `\ref{tw14}`), and reproduced self-containedly in `PROOF.md` via reduction from $\mathcal{M}_=(\mathcal{2N}^-)$ (weighted antimonotone 2-normalized SAT).
- **$\mathrm{W}[1]$-membership:** Proved in `PROOF.md` by an explicit FPT many-one reduction $(P, k) \mapsto (\Phi_P, k + 2^k)$ to $\mathcal{M}_=(\mathcal{2N}_3)$ (weighted exact-cardinality satisfiability of 3-CNF formulas, $\mathrm{W}[1]$-complete by Downey–Fellows 1997 / `cs/0107027v2` Theorem `\ref{t-l}`). Key idea: index the $k$ atoms of $M$ as $(a_1, \dots, a_k)$ via selector variables $v_{i, x}$; track subsets $S_I = \{a_i : i \in I\}$ that lie in the downward closure $\mathcal{B}^{\downarrow} = \{S : \exists r \in P', S \subseteq b(r)\}$ via injective-tuple variables $u_{I, \vec{t}}$ and sentinel variables $z_I$ (size $\le |P'| \cdot 2^k \cdot k! + 1$ per $I \subseteq [k]$); branch via mutually exclusive pattern selectors $s_\alpha$ over all valid support-and-closure patterns $\alpha = ((I_j)_{j=1}^k, (J_I)_{I \subseteq [k]})$ ($|\mathcal{A}| \le 2^{k^2 + k 2^k}$), matching exact head sets $H(S_I) = \{a_j : j \in J_I\}$ using clauses of length $\le 3$. Total size $f(k) \cdot (|\mathrm{At}(P)| + |P| + 1)^2$.
- **Bonus remark:** Dropping the support condition $j \in J_{I_j}$ from the same reduction gives a corrected, loophole-free proof of $\mathcal{M}_=(\mathcal{H}) \in \mathrm{W}[1]$, repairing a minor counting discrepancy in `cs/0107027v2` Theorem `\ref{t4.3}` (`L1218, L1243`, where $|M' \cap u[\mathcal{B}]|$ may be strictly less than $2^k$).

## Non-claims

- Does not re-claim $\mathcal{ST}'_\le(\mathcal{A})$ or $\mathcal{ST}'_=(\mathcal{A})$ (handled in `targets/truszczynski-cs0002001-co-ssm-wp/`).
- Does not address structural-parameter variants (treewidth, clique-width, backdoors) or disjunctive/aggregate/first-order logic programs.
- Note that the reduction relies on the standard `W[1]`-completeness of $\mathcal{M}_=(\mathcal{2N}_3)$ and $\mathcal{M}_=(\mathcal{2N}^-)$ (`cs/0107027v2` Theorems `\ref{t-l}` and Downey–Fellows 1997).

## Gate 1 Novelty Receipt (`2026-12-28T15:05–15:07Z`)

- **Local dedup (`targets/`):** `ls targets/ | grep -iE "lonc|trusz|0107027|601775|stable|support|logic-prog|0002001"` — only related target is `truszczynski-cs0002001-co-ssm-wp` (which explicitly states *"Does not address the distinct `SPM_=(H)` or Horn/normal-restricted variants in `cs/0107027`."*).
- **`tools/novelty_grep.py "supported model"`:** `0` lines across `1110` files.
- **`tools/isitsolved_watch.py`:** `query "supported model" --no-fail` (unrelated physics/matching/Lean hits only); `query "Lonc" --no-fail` (`0` hits).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"supported model" AND all:"W[2]"` → `0` hits.
  - `all:"supported model" AND all:"Horn" AND all:"W[1]"` → `0` hits.
  - `all:"Lonc" AND all:"Truszczynski" AND all:"supported"` → `1` hit (`cs/0107027v2` itself).
- **Crossref:** `10.1145/601775.601779` (*ACM TOCL* 2003, `3` cites); `10.1007/3-540-45635-x_21` (*ICLP* 2001, `0` cites); biblio query `"supported models Horn W1 complete parameterized"` → `0` relevant hits.
- **OpenCitations v2 (`OCv2`):**
  - `doi:10.1145/601775.601779` → `3/3` citers inspected (`10.1017/s1471068421000399` Besin–Hecher–Woltran 2021 treewidth epistemic LP; `10.1145/1284320.1284323` Eiter–Makino 2007 Horn abduction; `10.1007/s10472-019-09633-x` Fichte–Kronegger–Woltran 2019 multiparametric ASP).
  - `doi:10.1007/3-540-45635-x_21` → `0` citers.
- **Semantic Scholar (`S2`):** `DOI:10.1145/601775.601779` (`11` citations total) — all `11/11` listed and inspected (latest: Besin–Hecher–Woltran 2021, Fandinno–Hecher 2020/2021, Hecher–Morak–Woltran 2020, Fichte–Kronegger–Woltran 2019, Bliem–Ordyniak–Woltran 2016, Gottlob–Szeider 2008, Eiter–Makino 2007, Lonc–Truszczyński 2002/2004, Truszczyński 1999); `0` resolve `SP_=(H)`.
- **OpenAlex:** HTTP 429 (`daily_budget` exhausted, noted as residual for Gate 2/3).
- **DataCite:** `"supported model" AND "Horn"` reported `meta.total = 1` on initial call, retry returned empty body (residual for Gate 2).
- **Zenodo:** `"supported model" "Horn"` → top-5 inspected, unrelated ecology/taxonomy records.
- **HexagonMath / LeftToSolve:** HTTP 200, `0` hits for `lonc|truszczynski|0107027|supported`.
- **Web search (`search_web`):** 3 queries (`supported models Horn W[1]-complete`, `SPM_=(H) small supported models`, `Fixed-parameter complexity of semantics for logic programs 2003 SP W[1] W[2] open`) → `0` prior resolutions of `SP_=(H)`. (Note `targets/truszczynski-cs0002001-co-ssm-wp/notes/novelty-gate2-watch-3.md` also confirmed Gottlob–Szeider 2008 OA PDF does not address `SP_=(H)`.)

## Files

- `PROOF.md` — Complete self-contained proof of $\mathrm{W}[1]$-completeness of $\mathcal{SP}_=(\mathcal{H})$ (both membership via $\mathcal{M}_=(\mathcal{2N}_3)$ and hardness via $\mathcal{M}_=(\mathcal{2N}^-)$).
- `verify.py` — Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited verification script (`python3 -B -W error -u targets/lonc-truszczynski-cs0107027-spm-horn-w1/verify.py`, exit `0`): `AST_SELF_AUDIT=PASS nodes=8650`, `BOUNDARY_CASES_OK cases=33`, `NAIVE_BRUTEFORCE_PATTERN_OK checks=50`, `RANDOM_K2_FULL_OK trials=60 yes=30 no=30`, `K3_SINGLE_PATTERN_OK checks=7`, `HARDNESS_REDUCTION_OK trials=30 yes=10 no=20`, `THM43_SLIP_CHECK_OK actual=12 claimed=14`, `ALL_CHECKS_PASSED`.

## Hashes (SHA-256)

- `PROOF.md`: `b700aeb3abc391518a4d166835d3bdaae08bc6dd19986da89c2cfe208f596579`
- `verify.py`: `42a89e0f9efd4d386c525bfc67c97c688cf9eda7a52bbcdf14cb65ac668be7f2`
