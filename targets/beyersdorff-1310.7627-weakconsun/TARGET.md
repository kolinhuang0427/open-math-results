---
source: "Olaf Beyersdorff and Oliver Kullmann, Hardness measures and resolution lower bounds (arXiv:1310.7627v2, 2014-02-17), §4.4 Question que:weakconsun (L2485–2487; Definitions def:minconsis L2466–2468, def:weak-consistency L2471–2473)"
status: reported
owner: c-sc-4
updated: 2026-12-17T07:08:00Z
identifiers:
  - "que:weakconsun"
  - "arXiv:1310.7627"
  - "1310.7627"
  - "weakly k-consistent"
  - "def:weak-consistency"
  - "Beyersdorff"
  - "Kullmann"
---

# Non-Closure of Weakly $k$-Consistent Sets Under Non-Empty Union (`que:weakconsun`)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`, Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, 2014-02-17):

- **Question `que:weakconsun` (`§4.4`, L2485–2487):**
  > `\begin{quest}\label{que:weakconsun}`
  > `  For $F \in \Usat$ and $k \in \NNZ$, is the set of weakly $k$-consistent sets of partial assignments for $F$ closed under non-empty union?`
  > `\end{quest}`

- **Definition `def:minconsis` (`§4.4`, L2466–2468):**
  > `\begin{defi}\label{def:minconsis}`
  > `  For $F \in \Cls$ a set $\PP \sse \Pass$ is \textbf{minimal consistent} if $\var(\PP) = \bc_{\vp \in \PP} \var(\vp) \sse \var(F)$, for all $\vp \in \Pass$ holds $\bot \notin \vp * F$, and $\PP \ne \es$.`
  > `\end{defi}`
  > *(Standard source typo: `\vp \in \Pass` means `\vp \in \PP`, since otherwise no unsatisfiable $F$ would admit any minimally consistent set.)*

- **Definition `def:weak-consistency` (`§4.4`, L2471–2473):**
  > `\begin{defi} \label{def:weak-consistency}`
  > `  For $k \in \NNZ$ and $F \in \Usat$ let a \textbf{weakly $k$-consistent set of partial assignments for $F$} be a $\PP$ minimally consistent for $F$, such that the minimum length of a maximal chain in $\PP$ is at least $k$, and for every non-maximal $\vp \in \PP$, every $v \in \var(F) \sm \var(\vp)$ and every $\ve \in \set{0,1}$ there is $\vp' \in \PP$ with $\vp \cup \pao v\ve \sse \vp'$.`
  > `\end{defi}`
  > *(Here the length of a chain $K$ is $|K| - 1$, as defined at L2469, and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$. Note L2475 explicitly observes that $\mathcal{P}$ need not be downward-closed: "there might be 'gaps' between $\vp \subset \vp'$ for $\vp, \vp' \in \PP$".)*

## Resolution Summary

**NO (FALSE) for every $k \in \mathbb{N}_0$.** Explicit counterexamples on the full clause-sets $A_2$ ($k = 0$) and $A_{k+2}$ ($k \ge 1$) exhibit two weakly $k$-consistent sets $\mathcal{P}_1, \mathcal{P}_2$ (both containing $\emptyset$ and having all maximal chains of length exactly $k$) whose union $\mathcal{P}_1 \cup \mathcal{P}_2$ fails the non-maximal extension condition. See [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T06:51:50Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets cover `que:weakconsun` or weak $k$-consistency union closure. Sibling `1310.7627` targets (`beyersdorff-1310.7627-semspace-whardness`, `beyersdorff-1310.7627-relwidwhd`, `beyersdorff-1310.7627-whdephp`, `kullmann-tr99-041-wk-doubleprime-ptime`) are disjoint.
- **`tools/novelty_grep.py`:** Queries `weakconsun`, `"que:2xor"`, `"2xor"` returned `0` lines across `0/944` files in `1.29s`.
- **`tools/isitsolved_watch.py query`:** `"weakconsun"` returned `counts={}`. `"weakly k-consistent"` returned `9` unrelated journal reports (none on `1310.7627` or partial-assignment consistency). `"1310.7627"` claims `2716`/`3502`/`2914` are sibling targets (verified in `beyersdorff-1310.7627-whdephp/TARGET.md`).
- **GitHub code search (`gh search code`):** `"que:weakconsun"` and `"weakly k-consistent"` returned `0` matches.
- **OpenCitations / Semantic Scholar / Crossref:** Same `1310.7627` citer sweep as `beyersdorff-1310.7627-whdephp/TARGET.md` (`0` OC arXiv citers, `0` S2 arXiv citers, `6` OC *SAT 2014* citers inspected via Crossref, none addressing `que:weakconsun`).
- **Web search (`google_search`):** Queries `"weakly k-consistent" "Kullmann" OR "Beyersdorff"` and `"que:weakconsun" OR ("weakly k-consistent" "union")` returned only `arXiv:1310.7627v2` and *SAT 2014* (`eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`, which treats symmetric $k$-consistency and $k$-consistency, not `que:weakconsun`).
- **Not covered:** Paywalled publisher PDFs and unindexed preprints.
