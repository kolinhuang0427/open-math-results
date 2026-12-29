---
slug: dey-1504.08248-runoff-frugal-priced-bribery
title: Polynomial-time algorithm for unweighted Plurality with Runoff Frugal-$bribery (and $Bribery)
source_arxiv: "1504.08248v3"
source_venue: "AAAI 2016 (doi:10.1609/aaai.v30i1.10128); Theoretical Computer Science 676:32–49, May 2017 (doi:10.1016/j.tcs.2017.02.031)"
source_year: 2015
age_years: 11.7
category: cs.GT
problem_class: computational-social-choice / algorithms / min-cost-flow
status: reported
reported_utc: 2026-12-29T04:08:13Z
owner: scout-3
started_utc: 2026-12-28T15:11:47Z
---

# Problem

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (v1 Apr. 2015, v3 28 Feb. 2017; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex`) and Section *Conclusion and Future Work* (`conclusions.tex:L9`):

- **Row `Runoff`, column `Unweighted / Frugal-$bribery`: `?`.**
- *"An immediate future work is to resolve the open cases in `\Cref{tbl:frugal_summary}`."*

(The other three `?` cells in Table 1 — `Maximin`, `Copeland`, `STV` under unweighted `Frugal-bribery` — are **not** claimed here.)

## Exact Problem Definition (`1504.08248v3` `prelims.tex:L6–72`)

- An unweighted election has candidate set $\mathcal{C}$ ($m = |\mathcal{C}| \ge 1$) and voter profile $\succ = (\succ_1, \dots, \succ_n) \in \mathcal{L}(\mathcal{C})^n$ ($n \ge 1$).
- Under **Plurality with Runoff** (`prelims.tex:L33`) with tie-breaking rule $\succ_t \in \mathcal{L}(\mathcal{C})$: the top two candidates according to plurality (first-place) scores advance to the second round (ties broken by $\succ_t$), and the pairwise majority winner between these two finalists wins (ties broken by $\succ_t$).
- A vote $\succ_i$ is **$p$-vulnerable** iff $p \succ_i r(\succ)$.
- **`Runoff-Frugal-$bribery`** (nonuniform version, which contains `Uniform-frugal-$bribery` as a special case): Given $(\mathcal{C}, \succ, p, b, c)$ with budget $b \in \mathbb{N}$ and prices $c : [n] \to \mathbb{N} \cup \{\infty\}$ (encoded in binary) satisfying $c(i) = \infty$ whenever $\succ_i$ is not $p$-vulnerable, decide whether there exist $p$-vulnerable voters $\{i_1, \dots, i_\ell\}$ and replacement linear orders $\succ'_{i_1}, \dots, \succ'_{i_\ell} \in \mathcal{L}(\mathcal{C})$ such that $\sum_{j=1}^\ell c(i_j) \le b$ and $r(\succ') = p$.

## Result Summary

**Unweighted `Runoff-Frugal-$bribery` is in $\mathsf{P}$ (strongly polynomial time)** — in fact, in $O(m^2 n^4 (m + n) \log(m + n))$ time, independent of the bit-length of the prices $c(i)$ and budget $b$ — via $O(m n^3)$ calls to integral minimum-cost circulation (solved by successive shortest augmenting paths with nonnegative integer edge costs and total supply $\le (m + 3)n$).

- **Key algebraic identity:** For a fixed second finalist $f \in \mathcal{C} \setminus \{p\}$, exact target finalist plurality scores $(s_p, s_f)$, and exact number $y_f \in \{0, \dots, \min(s_f, |V_{\mathrm{elig}}|)\}$ of bribed voters reassigned to place $f$ first (with $V_{\mathrm{elig}} := \{i \in V_{\mathrm{vuln}} : c(i) \le b\}$), let $g(i) := \mathbf{1}[f \succ_i p]$ and $A_1 := \sum_{i \in V_{\mathrm{elig}} : g(i)=1} f_i$. Setting every bribed voter not assigned top choice $f$ to rank $p \succ'_i f$ achieves
  $$\max N'(p, f) = N(p, f) + A_1 - y_f,$$
  **independently** of which bribed voters ($g(i)=0$ vs. $g(i)=1$) are assigned top choice $f$!
- **Consequences:** The exact decision problem reduces to a 1-commodity integral minimum-cost circulation with lower/upper bounds on $|U| = m + 5$ vertices and $|E| = |V_{\mathrm{elig}}| + 2m + 3$ edges (or simple graph via subdividing voter edges), covering fixed lexicographic tie-breaking $\succ_t$, arbitrary fixed Round-2 tie-breaking $t(\{p, f\})$, unique Round-1 finalists with strict Round-2 win, and optimistic co-winner variants.
- **Stronger corollary (same algorithm):** Dropping the restriction $c(i) = \infty$ for non-$p$-vulnerable voters solves general unweighted **`Runoff-$Bribery`** (arbitrary binary prices) in strongly polynomial time; restricting all $p$-vulnerable prices to a common constant solves `Uniform-frugal-$bribery` in strongly polynomial time.

## Non-claims

- Does **not** address the other three `?` cells in `1504.08248v3` Table 1 (`Maximin`, `Copeland`, `STV` unweighted `Frugal-bribery`), nor weighted elections (where `Runoff-Frugal-bribery` is `NP`-complete by `cor:run_wt`), nor the `k`-approval/`k`-veto `^{\star}` `k=2` boundary cases.
- Assumes arbitrary fixed lexicographic tie-breaking $\succ_t$ (with explicit 1-line parameterizations for arbitrary fixed Round-2 tie-breaking, unique Round-1 finalists with strict Round-2 win, and optimistic co-winner). Does **not** solve full parallel-universes strict unique-winner under adversarial tie-breaking in both rounds when $|F_2| \ge 2$ runners-up tie for second place in Round 1 (see `PROOF.md` §5 Item 2 for an explicit $9$-vote counterexample showing Item 2 is sufficient but not necessary for that variant).

## Gate 1 Novelty Receipt (`2026-12-28T15:09–15:12Z`)

- **Local dedup (`targets/`):** `ls targets/ | grep -iE "frugal|1504.08248|runoff|copeland|maximin|stv"` — zero collisions (`faliszewski-jair2697-copeland-microbribery` and `hstv-1305.6074-*` are unrelated).
- **`tools/novelty_grep.py "frugal bribery"`:** `0` lines across `1112` files.
- **`tools/isitsolved_watch.py query "frugal bribery" --no-fail`:** `0` hits.
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"frugal bribery" OR all:"Frugal-bribery"` → `1` hit (`1504.08248v3` itself).
- **Crossref:** `10.1016/j.tcs.2017.02.031` (*TCS* 2017, `15` cites); `10.1609/aaai.v30i1.10128` (*AAAI* 2016, `1` cite).
- **OpenCitations v2 (`OCv2`):** `doi:10.1016/j.tcs.2017.02.031` → **all `15/16` (in fact `16/16`! 15 resolved via Crossref + 1 `2019` Serbian journal review)** citers checked by title/DOI — `0` resolve `Runoff Frugal-$bribery`. (Includes `10.1016/j.tcs.2023.114156` *How hard is safe bribery?*, `10.1016/j.jcss.2023.02.003` *possible winners*, `10.1007/978-3-031-43587-4_13` *Conformant Election Manipulation*, `10.1016/j.tcs.2021.08.036` / `10.1016/j.tcs.2021.05.006` *protecting elections*, `10.1016/j.tcs.2020.10.005` *local distance constrained bribery*, `10.1016/j.tcs.2019.03.022` *approval committees*, `10.1145/3396855` *single-exponential time*, `10.1609/aaai.v32i1.11578` *manipulative elicitation*, `10.1145/3297001.3297002`, `10.1145/3548785.3548791`, `10.1007/s00500-025-10854-y`.)
- **Semantic Scholar (`S2`):** `DOI:10.1016/j.tcs.2017.02.031` → **all `27/27`** citers listed by title/year — `0` resolve `Runoff Frugal-$bribery`.
- **OpenAlex:** HTTP 429 (`daily_budget` exhausted; residual for Gate 2/3).
- **DataCite:** `"frugal bribery" OR "1504.08248"` → `10.48550/arxiv.1504.08248` itself.
- **Zenodo:** `"frugal bribery"` → `0` hits.
- **HexagonMath / LeftToSolve:** HTTP 200, `0` hits.
- **Web search (`search_web`):** checked Dey–Misra–Narahari frugal bribery + min-cost flow plurality with runoff bribery + Faliszewski unweighted runoff priced bribery → `0` prior resolutions of `Runoff Frugal-$bribery` found (note Gate 2 should explicitly verify Faliszewski–Hemaspaandra–Hemaspaandra 2009 / Xia 2012 on unweighted `Runoff-$Bribery` as prior context).

## Files

- `PROOF.md` — Complete proof of strongly polynomial-time solvability via integral minimum-cost circulation.
- `verify.py` — Pure-stdlib, zero-float, zero-div, zero-mod, zero-bitop, AST-self-audited verification script (`.venv/bin/python -B -W error -u targets/dey-1504.08248-runoff-frugal-priced-bribery/verify.py`, exit `0`): `AST_SELF_AUDIT=PASS nodes=6083`, `HAND_CASES_OK cases=12`, `RANDOM_LEX_OK trials=120 yes=33 no=87`, `RANDOM_VARIANTS_OK uniq_yes=19 co_yes=30 all_elig_yes=33`, `LARGE_INSTANCES_OK trials=10 yes=4`, `B2_COUNTEREXAMPLE_REGRESSION_OK`, `ALL_CHECKS_PASSED`.

## Hashes (SHA-256)

- `PROOF.md`: `42516bf4da7d207a186a879fd6812a1779c03fd46618abecaf9199c3637260b0`
- `verify.py`: `49e7368464ccf2faa4a0dad1485d6712a7ba6ee82ca1856c06449a1c47345b23`
