---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v5, 2017-01-20; v1 2014-08-04), Section 1.3.1, Question que:uniformns (L2091–2093; summarized in Section 12, L4631)"
status: reported
owner: c-atk-2
updated: 2026-12-17T07:41:30Z
identifiers:
  arxiv: "1408.0629"
  question: "que:uniformns"
  aliases: ["Unimusat", "uniform nonsingular MU", "Kullmann Zhao 1408.0629"]
---

# Kullmann–Zhao `arXiv:1408.0629v5` Question `que:uniformns`

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1408.0629/main.tex` (v5, 2017-01-20):

- **Section 1.3.1, `L2091–2093` (`\begin{quest}\label{que:uniformns}`):**
  > "Supposing nonsingularity makes uniformity more interesting --- now there seem to be very few choices for fixed deficiency:
  > **Question (`que:uniformns`).** Is $n(F)$ bounded for fixed $k$ for $F \in \Unimusat \cap \Musatnsi{\delta=k}$?"
- **Section 12 (`L4631`):**
  > "Question \ref{que:uniformns} raises the possibility, that there are only finitely many possibilities for uniform and nonsingular MUs of a given deficiency."

Definitions (`L2618`, `L5661`, `L5675`):
- $\Unimusat$: uniform minimally unsatisfiable boolean clause-sets (all clauses have the same length $p$).
- $\Musatnsi{\delta=k}$: nonsingular minimally unsatisfiable boolean clause-sets (every literal occurring in $\var(F)$ has degree $\ldeg_F(x) \ge 2$) of deficiency $\delta(F) = c(F) - n(F) = k$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-14T17:45:23Z`–`17:52:00Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` existing targets cover `que:uniformns` (`rg -l uniformns targets/ RESULTS.md` returned `0` hits; the 6 `kullmann-1408.0629-*` reported targets cover `elimlit`, `extrSED`, `lean-full-clauses`, `maxvdegns`, `uhit-sed-minvdeg`, `vertdeghyp`; `kullmann-1010.5756-matching-lean-literal-degree` covers `que:exmpmlean1`).
- **`tools/novelty_grep.py`:** `1408.0629` matched only `watch/snapshots/discovered/sweep5_report.json:154` (search log entry, no resolution); `uniformns "Unimusat"` returned `0` matches in `watch/snapshots/**`.
- **`tools/isitsolved_watch.py query 1408.0629`:** returned HTTP `500: Internal Server Error` (API outage at check time; noted as uncovered).
- **Live arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"1408.0629"` -> `0` results.
  - `all:"minimally unsatisfiable" AND all:"uniform" AND all:"deficiency"` -> `0` results.
  - `au:Kullmann AND all:unsatisfiable` -> latest listed `1204.6529`, `1202.2600`, `1103.3693`, `1010.5756` (also `1408.0629v5` unchanged at 2017-01-20).
- **Web search:**
  - `"que:uniformns" OR "uniform and nonsingular MUs"` -> `0` results.
  - `"uniform" "nonsingular" "minimally unsatisfiable" "bounded" "deficiency"` -> no resolution (only SAT 2018 MSD paper for 2-CNF & $\delta=2$, and `arXiv:1408.0629`).
  - Near-miss: Filmus–Hirsch–Kurz–Ihringer–Riazanov–Smal–Vinyals, *"Irreducible subcube partitions"* (`arXiv:2212.14685`, *EJC* 30(3) P3.29, 2023) proves that **irreducible homogeneous** subcube partitions (i.e., irreducible hitting $p$-uniform MUs) satisfy $p + 1 \le n \le 2p - 3$, giving $\delta = 2^p - n \ge 2^p - 2p + 3$, which bounds $n$ in the irreducible hitting case only — does not address non-hitting or reducible uniform nonsingular MUs.
- **Not covered:** OpenCitations/paywalled post-2017 *DAM* / *TCS* / *JCSS* papers without "uniform" and "nonsingular" in indexed snippets; `isitsolved.com` live API (HTTP 500).
