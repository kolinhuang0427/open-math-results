---
source: "V. Rutenburg, Complexity of generalized graph coloring, MFCS 1986, LNCS 233, pp. 573–581 (DOI:10.1007/BFb0016284); Marcus Schaefer and Christopher Umans, Completeness in the Polynomial-Time Hierarchy: A Compendium (ACM SIGACT News 33(3), 2002; updated Oct 5, 2008), Problem [*GT10] GENERALIZED NODE DELETION (p. 11)"
status: reported
owner: sc-1
updated: 2026-12-14T18:25:00Z
identifiers:
  - phcom
  - "[*GT10]"
  - Rutenburg1986
  - Rutenburg1994
  - GENERALIZED-NODE-DELETION
  - "10.1007/BFb0016284"
---

# `phcom-gt10-generalized-node-deletion` — $\mathsf{\Sigma_2^p}$-Hardness of Approximating `GENERALIZED NODE DELETION`

## Source & Verbatim Statement (`Schaefer–Umans phcom.pdf`, Oct 5, 2008, p. 11)

> **`[*GT10]` GENERALIZED NODE DELETION**
> - **Given:** Graphs $F, G$, integer $k$.
> - **Question:** Can we remove at most $k$ vertices from $F$ such that the resulting graph does not contain $G$ as a subgraph?
> - **Reference:** $\mathsf{\Sigma_2^p}$-completeness is claimed in Rutenburg [64] without proof.
> - **Comments:** *"$\mathsf{\Sigma_2^p}$-complete even if $G$ is restricted to be complete. **No nonapproximability results are known.**"*
> - **Age:** 40 years (1986–2026).

## Main Result (Resolved: Affirmative — $\mathsf{\Sigma_2^p}$-Hard for Every Constant $c > 1$, and Polynomial Factor $|V(F)|^{1/2-\varepsilon}$)

We give an elementary, **exact value-preserving** polynomial-time reduction from `MONOTONE MINIMUM WEIGHT WORD` (`MMWW`, `phcom.pdf` `[*L3]`, Umans FOCS 1999; Ta-Shma–Umans–Zuckerman STOC 2001) to `GENERALIZED NODE DELETION` with simple, connected, undirected host graph $F'$ (diameter $\le 2$) and complete forbidden subgraph $G = K_{r'}$:
$$\mathrm{OPT}(F', K_{r'}) \;=\; \min_{x \in L(C)} |x|, \qquad |V(F')| < 4(n + g)^2.$$

1. **Theorem 1 (All constant factors $c > 1$, $\mathsf{\Sigma_2^p}$-complete promise problem):** For every constant $c > 1$, approximating $\mathrm{OPT}(F, G)$ to within a multiplicative factor of $c$ is $\mathsf{\Sigma_2^p}$-hard (and the corresponding promise gap problem is $\mathsf{\Sigma_2^p}$-complete), even when $F$ is restricted to simple connected undirected graphs of diameter $\le 2$ and $G$ is restricted to complete graphs $K_r$. This follows unconditionally from `Gapped-MMWW` (`arXiv:2211.02257`, Theorem 3, citing Ta-Shma–Umans–Zuckerman STOC 2001, and `phcom.pdf` `[*L3]`).
2. **Corollary 2 (Polynomial-factor inapproximability):** Under the circuit-size formulation of `[*L3]` in `phcom.pdf` (p. 3: $\mathsf{\Sigma_2^p}$-hard to approximate `MMWW` within $|C|^{1-\varepsilon'}$ for every $\varepsilon' > 0$), for every constant $\varepsilon \in (0, 1/2)$, approximating `GENERALIZED NODE DELETION` (with $F$ simple, connected, diameter $\le 2$, and $G = K_r$) within $|V(F)|^{1/2 - \varepsilon}$ is $\mathsf{\Sigma_2^p}$-hard (and hence within $(|V(F)| + |E(F)|)^{1/4 - \varepsilon/2}$). (Remark: under only the input-length formulation of `arXiv:2211.02257` Theorem 3, if $|C| \le n^d$, one still obtains $\Omega(|V(F)|^{(1-\varepsilon)/(2d)})$.)
3. **Honest scope:** Completely resolves the open nonapproximability question in `phcom [*GT10]` for the exact problem stated (where $G = K_r$ is part of the input). Note that for a *fixed* constant clique $G = K_r$ (e.g., $K_3$), the problem drops to $\mathsf{NP}$ and admits a trivial $r$-approximation; also note the primary paywalled PDFs of `TSUZ01` (`doi:10.1145/380752.380790`) and `Umans 1999` (`doi:10.1109/SFFCS.1999.814619`) were not directly inspected (we verified `Gapped-MMWW`'s exact statement via `phcom.pdf` `[*L3]` and `arXiv:2211.02257` eprint `intro.tex` lines 174–195).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-14T17:46:00Z`–`17:49:30Z`
- **Local repo & snapshots:**
  - `targets/`: checked for `gt10`, `rutenburg`, `node-del`, `interdiction`, `clique-del`, `mmww` — 0 matching folders (atomic claim via `mkdir targets/phcom-gt10-generalized-node-deletion`).
  - `tools/novelty_grep.py "Rutenburg" "GT10" "Generalized Node Deletion" "clique interdiction"`: `0` lines across `0/866` snapshot files.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `Rutenburg`: 0 hits (`counts={}`).
  - `Generalized Node Deletion`: 20 unrelated report hits (Calderbank–Fishburn caps, antipodal agreement, asymmetric depth, etc.; note sub-endpoint returned HTTP 500 during query).
- **Live arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"node deletion" AND (all:"Sigma" OR all:"polynomial hierarchy" OR all:"approxim")`: 9 total, top results are hypergraph edge-colored clustering (`2611.41816`, `2305.17598`) and dynamic graph regression (`1905.11963`) — 0 matches.
  - `all:"clique interdiction" AND (all:"approxim" OR all:"inapproxim")`: 0 results.
  - `all:"generalized node deletion"`: 1 unrelated physics paper (`2009.04249`).
  - `all:"monotone minimum weight word"`: 0 results.
  - `all:"node deletion" AND all:"inapproximability"`: 0 results.
- **OpenCitations & Crossref citation sweep:**
  - All 9 OpenCitations citing works of Rutenburg 1986 (`doi:10.1007/BFb0016284`): resolved via Crossref (`10.1145/3584372.3588664`, `10.1109/rtss52674.2021.00040`, `10.1007/s00453-024-01220-9`, `10.1007/s11432-020-2917-1`, `10.1145/3034786.3056114`, `10.1007/978-3-031-43587-4_18`, `10.1145/3287285`, plus `arXiv:2504.14390` / `LIPIcs.MFCS.2025.35` Defensive Domination). **Near miss:** `arXiv:2504.14390` reduces *exact* $K_t$-deletion to Defensive Domination to prove $\mathsf{\Sigma_2^p}$-completeness, with no approximation hardness.
  - All 23 OpenCitations citing works of Umans 1999 (`doi:10.1109/SFFCS.1999.814619`): resolved via Crossref / arXiv (`2211.12519` / `CCC 2023.34` quantum VQA depth, Boolean formula minimization, VC dimension, Horn formula minimization, TAMC 2006 survey, extractors, Stackelberg–Pareto synthesis, DNF exception, quantum problems, bilevel discrete optimization). None study `GENERALIZED NODE DELETION` or clique deletion/interdiction inapproximability.
- **Web search (`google_search`):**
  - Queried `GENERALIZED NODE DELETION` + `Rutenburg` + `approxim`/`inapproximability`, `clique interdiction`, `clique transversal`, `vertex blocker clique`, `MMWW` + `graph`/`clique`, `Rutenburg 1991/1994`, `arXiv:2502.05348` (Grüne–Wulf 2025), `arXiv:2105.08540` (Fitzsimmons–Hemaspaandra 2021).
  - **Near misses:** Grüne–Wulf (`2502.05348`, TCS 2026) prove *exact* $\mathsf{\Sigma_2^p}$-completeness of `Min Cardinality Interdiction-Clique` (no approximation hardness); Fitzsimmons–Hemaspaandra (`2105.08540`, IJCAI 2021) prove optimal-solution recognition for GND is $\mathsf{\Pi_2^p}$-complete (no approximation hardness); Furini–Ljubić–Martin–San Segundo (EJOR 2019) study exact branch-and-cut for Maximum Clique Interdiction.
- **Not covered:** Paywalled ACM/IEEE/Elsevier full texts (`doi:10.1145/380752.380790`, `doi:10.1109/SFFCS.1999.814619`, Rutenburg 1994 full text), OpenAlex bulk listing (HTTP rate limit after metadata check), and non-indexed private preprints.

## Verification

- Exact zero-float, zero-`ast.Div` verifier [`verify.py`](verify.py) checks `OPT(F', K_{r'}) == min_{x in L(C)} |x|` via an independent blind clique finder and exact hitting-set solver across adversarial cases (constant-1, single-wire, unused `x_i`/`y_j`, repeated-input gate, non-monotone circuits accepting monotone languages, Set-Cover-style co-nondeterministic circuits, and random monotone co-nondeterministic circuits), plus graph simplicity, connectedness, diameter $\le 2$, $|V(F')| < 4(m+g)^2$, and exact integer gap inequalities.
