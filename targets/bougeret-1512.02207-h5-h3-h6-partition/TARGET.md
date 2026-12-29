---
source: "arXiv:1512.02207v1 [cs.DM; math.CO] (2015-12-07, 11.04 yr; Discrete Applied Mathematics 217:438-445, 2017, doi:10.1016/j.dam.2016.10.004; HAL lirmm-02078169), Section 4 Table tab:intersection (p3k3.tex L732-735, L753 h5∩h3, L755 h5∩h6) and commented-out Conjecture (L737-739)"
status: reported
reported_utc: 2026-12-29T15:23:00Z
owner: scout-1
updated: 2026-12-29T15:23:00Z
identifiers:
  arxiv: "1512.02207v1"
  doi: "10.1016/j.dam.2016.10.004"
  hal: "lirmm-02078169"
  problem: "Remaining two open cases (h5∩h3 and h5∩h6) of Table tab:intersection: partitionability of (K4, K4-, C4, butterfly)-free graphs with Delta <= 4"
---

# Partitionability of $(K_4, K_4^-, \text{butterfly})$-free Graphs with $\Delta \le 4$ (`h_5 ∩ h_3` and `h_5 ∩ h_6`)

## Primary Source & Verbatim Statement

- **Primary Source:** Marin Bougeret and Pascal Ochem, *"The complexity of partitioning into disjoint cliques and a triangle-free graph"*, `arXiv:1512.02207v1` (submitted `2015-12-07 20:49:14 UTC`, **11.04 yr old**; sole arXiv version; `Comments:` empty; `Journal-ref:` empty on arXiv; published in *Discrete Applied Mathematics* **217** (2017), 438–445, `doi:10.1016/j.dam.2016.10.004`, HAL `lirmm-02078169`), `p3k3.tex`.
- **Definitions (`p3k3.tex` L85–89, `smallGraphs.pdf`):** A graph is *partitionable* if its vertex set admits a partition into a $P_3$-free part (disjoint union of cliques, colored blue) and a $K_3$-free part (triangle-free, colored red). In `smallGraphs.pdf`, *butterfly* is depicted explicitly as two triangles sharing exactly one vertex (5 vertices, 6 edges); $K_4^-$ is the diamond ($K_4$ minus an edge, 4 vertices, 5 edges). All forbidden subgraphs are induced.
- **Relevant classes from Theorem~\ref{main} (`p3k3.tex` L156–169, verbatim):**
  ```latex
  \item planar ($K_4,C_4$, gem, $C_7,\dots,C_t$, odd hole of length $\ge 7$)-free graphs with maximum degree 7,\label{g}
  \item ($K_4^-$, butterfly, $C_6,\dots,C_t$)-free graphs with maximum degree 4,\label{c}
  \item ($K_4,K_4^-,C_4,\dots,C_t$, butterfly)-free graphs,\label{d}
  ```
  (Here labels `\ref{g}`, `\ref{c}`, `\ref{d}` are $h_3$, $h_5$, $h_6$ respectively.)
- **Verbatim Conjecture & Open Table Entries (`p3k3.tex` L730–766):**
  ```latex
  \section{Partitionable classes}
  We gather below known classes of partitionable graphs.
  The motivation is the conjecture that for every two of the classes considered in Theorem~\ref{main},
  their intersection is a subclass of partitionable graphs. For most pair of classes,
  we have identified a class of partitionable graphs containing the intersection,
  see Table~\ref{tab:intersection}. The remaining two open cases of the conjecture are denoted by a question mark.
  % The open cases would follow from the following conjecture.
  % \begin{conjecture}
  % Every ($K_4,K_4^-,C_4$, butterfly)-free graph with maximum degree 4 is partitionable.
  % \end{conjecture}
  ```
  Table~\ref{tab:intersection} (`p3k3.tex` L753, L755):
  ```latex
  $h_5$ & $p_3$ & $p_3$ & ? & $p_2$ & & & & \\
  $h_6$ & $p_2\cap p_3$ & $p_3$ & $p_2$ & $p_2\cap p_3$ & ? & & & \\
  ```
  Both open cells ($h_5 \cap h_3$ and $h_5 \cap h_6$) are subclasses of $(K_4, K_4^-, C_4, \text{butterfly})$-free graphs with $\Delta \le 4$.

## Gate 1 Novelty Receipt (`2026-12-21T14:07Z–14:11Z`)

- **Local uniqueness (`targets/`):** `ls targets/ | grep -iE 'bougeret|ochem|p3k3|1512\.02207|butterfly|partition.*clique|disjoint.*clique|triangle-free'` -> `0` matches.
- **`tools/novelty_grep.py`:** `"1512.02207" "Bougeret" "Ochem" "butterfly" "disjoint cliques"` -> `0` hits on `1512.02207` or Bougeret/Ochem partitionable graphs (22 unrelated lines across 13/325 files). `"2612.04413" "2107.03750" "1808.08772"` -> only `hexagonmath-probe.json` listing `2612.04413`.
- **`tools/isitsolved_watch.py`:** `Bougeret` -> `{}`; `1512.02207` -> `{}`; `partitionable` -> unrelated integer-partition/Erdős entries (`0` graph-partition matches).
- **DataCite (`api.datacite.org/dois`):** `1512.02207` -> `0`; `bougeret+ochem+partitioning+cliques` -> `0`; `10.1016/j.dam.2016.10.004` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `1512.02207` -> `0`; `"partitioning into disjoint cliques and a triangle-free"` -> `0`; `"10.1016/j.dam.2016.10.004"` -> `0`.
- **CrossRef:** `10.1016/j.dam.2016.10.004` -> *DAM* **217**:438–445 (`2017-01`), `is-referenced-by-count: 3`. Title search returned only `AFM15` (`10.1016/j.dam.2015.03.015`), `BO17`, and unrelated disjoint-cliques papers.
- **OpenCitations v2 (`doi:10.1016/j.dam.2016.10.004`):** `3` citations: `10.1016/j.dam.2025.02.026` (Mishra 2025 = `2107.03750`), `10.1137/19m1239362` (Kanj–Komusiewicz–Sorge–van Leeuwen 2020 = `1808.08772`), `10.1016/j.disc.2017.09.012` (Perret du Cray–Sau 2018 = `1407.1706`). `doi:10.48550/arXiv.1512.02207` -> `0`.
- **Semantic Scholar (`S2=200`, both `arXiv:1512.02207` and `DOI:10.1016/j.dam.2016.10.004`):** `5` citations, ALL checked:
  1. `arXiv:2612.04413` (Kamal Santra, Dec 2026, *"Clique-free partitions of square-free and diamond-free graphs"*) — eprint `.tex` inspected: cites Bougeret–Ochem **Section 4.3 (`p_3`)** only (`L354`); unrelated to Table 1 / $h_5 \cap h_3$ / $h_5 \cap h_6$ / $\Delta \le 4$.
  2. `arXiv:2107.03750` / `doi:10.1016/j.dam.2025.02.026` (Mishra, *DAM* 2025, *"Structure of (bull, diamond)-free graphs and its applications"*) — eprint `.tex` inspected: characterizes partitionable `(bull, diamond)`-free graphs; unrelated to $(K_4, K_4^-, \text{butterfly})$-free $\Delta \le 4$.
  3. `arXiv:1808.08772` / `doi:10.1137/19m1239362` (Kanj–Komusiewicz–Sorge–van Leeuwen, *ESA 2018* / *SIDMA 2020*) — eprint `.tex` inspected: cites `BO17` once in passing (`Kernel.tex` L351) as an example of $(\Pi_A,\Pi_B)$-recognition.
  4. `arXiv:1407.1706` / `doi:10.1016/j.disc.2017.09.012` (Perret du Cray–Sau, *DM 2018*, *"Improved FPT algorithms for weighted independent set in bull-free graphs"*) — 2014 preprint; unrelated FPT MWIS paper (note Gate 2 residual: full PDF/source not inspected).
  5. Carl Feghali (2016), PhD thesis *"Topics in graph colouring and extremal graph theory"*, Durham Univ. (note Gate 2 residual: thesis full text not inspected).
- **OpenAlex:** `W2291488300` reports `cited_by_count: 6` (`filter=cites:` endpoint rate-limited HTTP 429; 6th record likely journal duplicate of `1808.08772`, flagged as Gate 2 residual).
- **HAL (`lirmm-02078169`):** metadata only (no attached PDF); *DAM* **217**:438–445 is closed-access (not bypassed; Gate 2 residual: confirm whether Table 1 in the journal print kept both `?` entries, as `arXiv:1512.02207v1` explicitly states they are the remaining two open cases).
- **Web searches:** exact title, DOI, `"Every (K4, K4-, C4, butterfly)-free"`, `"Bougeret" "Ochem" "partitionable" "butterfly"` -> no known proof found.

## Verdict

- **Outcome:** **YES (PROVED — `PROOF.md`, `verify.py`)** — complete self-contained 5-step proof using Hall's Marriage Theorem! Every finite simple $(K_4, K_4^-, \text{butterfly})$-free graph $G$ with $\Delta(G) \le 4$ admits a vertex partition $V = B \cup R$ with $\Delta(G[B]) \le 1$ (hence $P_3$-free, disjoint union of $K_1$ and $K_2$) and $G[R]$ $K_3$-free. This settles both open entries ($h_5 \cap h_3$ and $h_5 \cap h_6$) of Table~\ref{tab:intersection} in `arXiv:1512.02207v1`, and proves the stronger commented-out conjecture (`p3k3.tex` L737–739) without even requiring $C_4$-freeness.
- **Verification:** `.venv/bin/python -B -W error -u targets/bougeret-1512.02207-h5-h3-h6-partition/verify.py` -> `AST_BAD: []`, `TEST 1: PASS`, `TEST 2 (non-3-colorable 4tri_C4C8): PASS`, `TEST 3 (325 random + 200 full Hall + 9 4-regular): PASS`, `PASS`. Status set to `screened` for coordinator-dispatched blind Pro audit (Gate 1/2 residuals noted above).
