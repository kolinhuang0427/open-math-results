---
source: arXiv:1403.1515v2
status: reported
reported_utc: 2026-12-29T22:52:14Z
outcome: proved
owner: attack-1
updated: "2026-12-29T22:52:14Z"
identifiers:
  arxiv: 1403.1515v2
  doi: 10.48550/arXiv.1403.1515
  venue: SODA 2016 (doi:10.1137/1.9781611974331.ch77); reaffirmed open in arXiv:2001.06867v2 (CSR 2023)
  categories: cs.DM; cs.DS; q-bio.GN
  published: 2014-03-06
  updated_arxiv: 2014-10-09
---

# Parameterized Complexity of `Interval Editing` (Cao, 2014 / SODA 2016; CDFG Survey)

> **Disclaimer (updated `2026-12-29T22:52:14Z`):** **RESOLVED: `Interval Editing` ∈ `FPT` in $2^{O(k \log k)} n^{O(1)}$ time (#409, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Double-blind internally audited (`audit-1` R2 PASS + independent adversarial `audit-3` ADV R2 PASS); **NOT externally peer reviewed**, and **NOT formalized in Lean 4**.

- **Author:** Yixin Cao (confirmed still open by Crespelle–Drange–Fomin–Golovach, `arXiv:2001.06867v2`, *Comput. Sci. Rev.* 48, 2023)
- **Title:** *Linear Recognition of Almost Interval Graphs*
- **Primary source:** `arXiv:1403.1515v2` (`arxiv.tex`, submitted 2014-03-06 v1, revised 2014-10-09 v2; `Comments: "Completely restructured, and results on unit interval graphs have been dropped to make this version more focused"`; `cs.DM; cs.DS; q-bio.GN`).
- **Age:** 12.8 years (2014–2026).

*(Note: `arXiv:1403.1515v2` `arxiv.tex` L133–135 **solves** `Interval Edge Deletion` in $k^{O(k)}\cdot\|G\|$ time! An un-`\input` legacy file `edge-deletion.tex` L2422–2427 still says it is open — **do NOT confuse it with `Interval Edge Deletion`!** The open problem here is **`Interval Editing`**, allowing both edge deletions AND edge additions.)*

## Exact Primary Statement (verbatim from `arXiv:1403.1515v2` and `arXiv:2001.06867v2`)

**`arXiv:1403.1515v2`, `arxiv.tex`, L277–283:**
```tex
More widely studied is the edge editing problem
\cite{natanzon-01-edge-modification,sharan-02-thesis}.  Burzyn et
al.~\cite{burzyn-06-NPC-edge-modification} proved that it is NP-hard
to obtain an interval graph by the minimum number of edge
modifications.  The fixed-parameter tractability of this problem
(parameterized by the total number of modifications), to the best of
our knowledge, is still open.
```

**Reaffirmed in `arXiv:2001.06867v2` (Crespelle–Drange–Fomin–Golovach, *A survey of parameterized algorithms and the complexity of edge modification*, `graph-classes.tex`, L513–515):**
```tex
\begin{open}[\cite{cao2015interval}]
  Is \pname{Interval Editing} fixed-parameterized tractable?
\end{open}
```
*(In `graph-classes.tex` L438, the `interval` row of the summary table marks `Editing` as `OPEN`, while `Interval Completion` is `2^{O(\sqrt{k}\log k)}` FPT [Bliznets–Fomin–Pilipczuk–Pilipczuk 2014/2018] and `Interval Edge Deletion` is $k^{O(k)}\cdot\|G\|$ FPT [Cao 2014/SODA 2016]. `Unit Interval Editing` [`arXiv:1504.04470v2`, ICALP 2015] is FPT — distinct problem!)*

## Formal Problem Statement
- **Input:** An undirected simple graph $G = (V, E)$ and a nonnegative integer $k$.
- **Parameter:** $k$.
- **Question:** Does there exist a set $F \subseteq \binom{V}{2}$ of at most $k$ vertex pairs such that the symmetric difference $G \triangle F = (V, E \triangle F)$ is an interval graph? *(Equivalently, transform $G$ into an interval graph by at most $k$ edge deletions and edge additions combined.)*

## Gate 1 Novelty Receipt (`2026-12-21T17:01Z`)

- **`tools/novelty_grep.py`:** `0` hits for `"interval edge deletion"`, `"interval editing"`, `"1403.1515"`, `"Almost Interval Graphs"`.
- **`tools/isitsolved_watch.py`:** timed out (`Errno 60` contacting `isitsolved.com`, transient residual).
- **Semantic Scholar:**
  - `ARXIV:1403.1515/citations` → **`56/56`** (`next=None`, p1=50 + p2=6): no resolution of `Interval Editing`.
  - `ARXIV:2001.06867/citations` → **`76/76`** (`next=None`): checked all interval/edit/chordal titles through Dec 2026 (`2612.22315` diamond-free, `2612.13075` line-digraphs, `2611.27956` cluster editing, `2610.10319` *Polynomial Kernels for Interval Completion*, `2306.16899` trivially perfect editing, `2212.14814` cograph editing, `2201.13140` block/strictly chordal) — **zero** papers on general `Interval Editing`.
- **OpenCitations v2 (`doi:10.1137/1.9781611974331.ch77`):** `30` citations through 2026 (note: check `doi:10.1007/978-3-032-11835-6_25` [2026] and `10.1007/s00453-025-01293-0` [2025] at Gate 2 — likely already covered in S2 `56/56`).
- **DataCite (`api.datacite.org/dois`):** `"interval editing" AND "graph"` → `1` hit (`10.48550/arxiv.1504.04470`, *Unit Interval Editing*, distinct); `"interval edge modification"` → `0`; `"1403.1515"` → `0`.
- **Zenodo (`zenodo.org/api/records`):** `"interval editing" AND "graph"` → `0`; `"1403.1515"` → `0`.
- **GitHub Issues API:** `"1403.1515"` → `0` hits.
- **Note on `search_web` false positive:** LLM summaries conflated `Interval Editing` with `Unit Interval Editing` (`1504.04470v2`) and `Interval Deletion` (Cao–Marx *TALG 2015*). Primary arXiv/S2/DC/ZN checks show `Interval Editing` remains open.

## Result Summary (`reported` `2026-12-29T22:52:14Z` as `#409`, `written proof, internally audited`)

Complete affirmative resolution (**YES: `Interval Editing` is fixed-parameter tractable in $2^{O(k \log k)} n^{O(1)}$ time**, general unweighted simple graphs, edge deletions + additions combined, budget $\le k$) in [`PROOF.md`](PROOF.md) (exact copy of R2-repaired `notes/attack-1-proof.md`, kept verbatim after double-blind R2 PASS; promoted [`verify.py`](verify.py) exit `0`, `AST_SELF_AUDIT=PASS nodes=28100 | ... | AUDIT_REG=5 | ALL_CHECKS_PASSED`; double-blind `audit-1` **R2 PASS** + independent adversarial `audit-3` **ADV R2 PASS** with `0` blocking, `0` nits, `0` regressions in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`).

Core pillars: **Thm 1A** (clique-module preservation), **Lem 1B'** (conditional non-clique module preservation when $N_G(M)$ stays a clique), **Thm 2'** (NHCAG long holes $g \ge 8k+8$ via $O(k^2)$ min-cuts), **Thm 3A + Cor 3A'** (10-term double-sum cancellation $\Sigma \le 0$ giving single-bag product-weight tripartition optimality via 1 min-cut), **Thm 3B** (mixed add+del large-caw disposal $d > 28k+26$ with exact rational $\phi_L(\ell_{\mathrm{use}} - \frac{7}{24})$ / $\phi_R(\ell_{\mathrm{use}} + \frac{7}{24})$ splicing, circular bag-span $\mathrm{span}_{\mathcal{C}}(s)$ selection fixing Cao `6.caws.tex:L138`, and 3-case split-AT classification incl. `rising sun`). This is an internally audited proof, **not external peer review**, and **not formalized in Lean 4**.

## Attack-Angle Summary
See [scout-5-probe.md](notes/scout-5-probe.md). Note the stark contrast across the interval modification family: `Chordal Editing` (`1405.7859`, Cao–Marx *TALG 2016*), `Unit Interval Editing` (`1504.04470v2`, Cao *ICALP 2015*), `Interval Vertex Deletion` (Cao–Marx *SODA 2014 / TALG 2015*), `Interval Completion` (Villanger et al. *SICOMP 2009*; subexp `1402.3473` *TALG 2018*; poly kernel `2610.10319`), and `Interval Edge Deletion` (`1403.1515v2`, Cao *SODA 2016*) are ALL in `FPT`, while `Interval Editing` is the lone holdout — either (1) **FPT** by combining `Chordal Editing` (`1405.7859` — first get a chordal graph via $\le k$ edits, or handle holes via edge-separators + clique-tree/caterpillar reduction of ATs/caws!) with `Interval Edge Deletion` / `Completion` techniques on the resulting chordal graph; or (2) **`W[1]`-hard** if mixed add+del allows encoding a selection gadget across a long chain of caws/congenial holes (less likely, since bounded-size forbidden subgraphs allow branching on small ones and only large holes/caws remain — making **`FPT` the prime attack!**).
