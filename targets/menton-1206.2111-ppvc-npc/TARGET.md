---
source: "Curtis Menton and Preetjot Singh, 'Manipulation and Control Complexity of Schulze Voting', arXiv:1206.2111v4 (24 May 2013; cf. IJCAI 2013, pp. 286–292), schulze.tex lines 2234–2247; also Cynthia Maushagen, David Niclaus, Paul Nüsken, Jörg Rothe, and Tessa Seeger, 'Toward Completing the Picture of Control in Schulze and Ranked Pairs Elections', arXiv:2405.08956v1 (6 May 2024; IJCAI 2024, pp. 2940–2948, doi:10.24963/ijcai.2024/326), ijcai-supplementary.tex lines 1472–1492 and 1554"
status: reported
reported_utc: 2026-12-29T10:07:33Z
owner: scout-4
updated: 2026-12-22T22:39:08Z
identifiers:
  - arXiv:1206.2111
  - arXiv:1206.2111v4
  - arXiv:2405.08956
  - arXiv:2405.08956v1
  - doi:10.24963/ijcai.2024/326
  - Menton
  - Singh
  - Maushagen
  - Niclaus
  - Nüsken
  - Rothe
  - Seeger
  - path-preserving vertex cut
  - PPVC
  - MIPPVC
  - Maximum-Inclusion Path-Preserving Vertex Cut
  - Colored Path-Preserving Vertex Cut
  - Schulze voting
  - NP-complete
---

# `menton-1206.2111-ppvc-npc` — NP-Completeness of Path-Preserving Vertex Cut (`arXiv:1206.2111v4`)

## Primary Source & Verbatim Statements

- **Primary source (`tools/.arxiv_cache/eprint/1206.2111.src`, `v4`, Fri 24 May 2013, SHA-256 `a6457e0502628ee68e5df9346d021f48335ec8565c786a9a8139fcfb127e6260`):**
  Curtis Menton and Preetjot Singh, *"Manipulation and Control Complexity of Schulze Voting"*, `arXiv:1206.2111v4` (conference version: *Control Complexity of Schulze Voting*, IJCAI 2013, pp. 286–292), `schulze.tex` lines 2232–2247:
  > We define path-preserving vertex cut as follows.
  >
  > **Given** A directed graph $G = (V,E)$, distinct vertices $s,t \in V$, and a deleting limit $k \in \mathbb{N}$.
  >
  > **Question** Is there a set of vertices $V'$, $||V'|| \leq k$, such that the induced graph on $G$ with $V'$ removed contains a path from $t$ to $s$ but not any path from $s$ to $t$?
  >
  > We note that the standard vertex cut problem is well-known to be solvable in polynomial time, but to the best of our knowledge the complexity of this variant is unknown (other than that it is clearly in NP). Given this result, Schulze voting will be vulnerable to each of these control cases if this problem is found to be in P.

- **Recent confirmation that the problem and two generalizations remain open (`tools/.arxiv_cache/eprint/2405.08956v1.src`, Mon 6 May 2024, SHA-256 `5c2570224c998dbc77edd5962a9dbaab1a99556ed54ae7045f95fc535585b4fa`):**
  Cynthia Maushagen, David Niclaus, Paul Nüsken, Jörg Rothe, and Tessa Seeger, *"Toward Completing the Picture of Control in Schulze and Ranked Pairs Elections"*, `arXiv:2405.08956v1` (IJCAI 2024, pp. 2940–2948, `doi:10.24963/ijcai.2024/326`), `ijcai-supplementary.tex` lines 1472–1476, 1490–1492, and 1554:
  > **Maximum-Inclusion Path-Preserving Vertex Cut**
  > - **Input:** A directed graph $G=(V,E)$, where $V$ contains some labeled vertices $V_l \subset V$, two vertices $s, t \in V$ with $s\neq t$, and two integers $x$ and $y$.
  > - **Question:** Is there a subset $V' \subseteq V$ such that $V'$ is a path-preserving vertex cut and $|V' \setminus V_l| \le x$ and $|V' \cap V_l| \ge y$?
  >
  > **Colored Path-Preserving Vertex Cut**
  > - **Input:** A directed graph $G=(V,E)$, where each vertex is colored by $\mathrm{col}$, two vertices $s, t \in V$ with $s\neq t$, and an integer $k$.
  > - **Question:** Is there a subset $V' \subseteq V$ such that $V'$ is a path-preserving vertex cut, $|V'| \le k$, and $V[\mathrm{col}(v)] \subseteq V'$ for each $v \in V'$?
  >
  > While we do not know the complexity of \textsc{Maximum-Inclusion Path-Preserving Vertex Cut} and \textsc{Colored Path-Preserving Vertex Cut} yet, by Propositions~\ref{prop:ccrc-min-cut} and~\ref{prop:ccdvg-min-cut} membership of these variants of vertex cut in $\mathrm{P}$ immediately gives $\mathrm{P}$ results for the control problems \textsc{DCDCG} and \textsc{DCACG} in Schulze elections.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-22T22:36Z` – `2026-12-22T22:39Z`
- **Local repo (`targets/`):** `grep -rliE "1206\.2111|menton|maushagen|path-preserving|2405\.08956|ppvc|schulze" targets/` → 9 unrelated hits (none target `1206.2111`, `2405.08956`, or `PPVC`). `ls targets/ | grep -iE 'menton|ppvc|maushagen|1206\.2111|2405\.08956'` → 0 entries.
- **`tools/novelty_grep.py "path-preserving vertex cut" "Menton Singh" "1206.2111" "2405.08956"`:** `0 lines across 0/443 files`.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1206.2111"` `{}`, `"2405.08956"` `{}`, `"Menton"` `{}`, `"Schulze"` `{}`, `"path-preserving"` (1 open + 3 outclaim + 117 reports, top hits unrelated path problems), `"vertex cut"` (10 open + 15 outclaim + 69 reports, top hits unrelated).
- **`tools/arxiv_fetch.py query`:** `'"path-preserving vertex cut"'` → `0`; `'all:"Schulze" AND all:"vertex cut"'` → `1` (`2405.08956v1`); `'ti:"Nominee Selection" AND all:"Schulze"'` → `2604.11933v1` (downloaded & `.src`-scanned: `0` hits for `path-preserving`, `ppvc`, `vertex cut`, `1206.2111`, `2405.08956`); `'all:"Maushagen" AND all:"Schulze"'` → `1` (`2405.08956v1`).
- **DataCite / Zenodo / HAL / Figshare / HuggingFace:** `DC ppvc/1206.2111/2405.08956` → `0/0/0`; `ZN ppvc/2405.08956` → `0/0`; `ZN 1206.2111` → `1` (unrelated ant taxonomy `10.5281/zenodo.7891696`, *Aphaenogaster pallida*); `HAL ppvc/2405.08956` → `0/0`; `FS ppvc` → `1` (unrelated `10.6084/m9.figshare.34866396.v2`, *Cylindrical Network Recurrences, Schur Positivity, and Minimality*); `HX path-preserving` → `0`.
- **CrossRef / OpenCitations v2:** `CR` identified `10.24963/ijcai.2024/326` (`is-referenced-by-count: 6`); `CR ppvc` → 5 unrelated hits; `OCv2` for `doi:10.24963/ijcai.2024/326` → 3 resolved citers, all unrelated (`Carleton 2025` `10.1007/978-3-031-93930-3_13`, `Horn 2025` `10.4204/eptcs.437.23`, `Karh Bet 2024` `10.1007/978-3-031-73903-3_1`).
- **Web search:** `"path-preserving vertex cut"`, `"maximum-inclusion path-preserving"`, `"colored path-preserving"`, `"2405.08956"`, `"10.24963/ijcai.2024/326"`, `"path from t to s" "no path from s to t"`, `"induced" "t-s path" "avoiding" "s to t"`, `"Schulze" "DCAC+DC" "DCDCG" "DCACG"`, `"Search Versus Search for Collapsing Electoral Control Types"` → `0` prior complexity settlements of `PPVC`, `Maximum-Inclusion PPVC`, or `Colored PPVC` (only `2604.11933v1` appeared as a 2026 Schulze citer, `.src`-verified empty).
- **Honest residuals (for Gate 2):** Semantic Scholar HTTP `429`, OpenAlex HTTP `429` (`search` and `filter=cites:`), GitHub issue search HTTP `403` (rate limit), paywalled VoRs and `IJCAI 2013` proceedings entry for `men-sin:c:control-complexity-schulze` (`v1`/`v4` checked via arXiv).

## Explicit Non-Claims

- We do **not** contest or modify Theorem `\ref{thm:ccdc-neighbors}` of `arXiv:2405.08956v1` (polynomial-time solvability of nonunique-winner `Schulze-DCDC`, where the rival candidate may be switched).
- We do **not** determine the complexity of `Schulze-DCDC` (unique-winner), `Schulze-DCAC`, `Schulze-DCAC+DC`, `Schulze-EDCAC+DC`, `Schulze-DCRC`, `Schulze-DCDCG`, or `Schulze-DCACG` (showing their target cut problems are `NP`-complete removes the proposed `P`-membership route via `PPVC`/`MIPPVC`/`C-PPVC`, without proving hardness of the election control problems themselves).

## Candidate Verdict

- **Status:** `reported` — Complete self-contained proof in [`PROOF.md`](./PROOF.md) establishing that **Path-Preserving Vertex Cut (`PPVC`) is `NP`-complete** (via a direct Karp reduction from `Clique` onto a simple **oriented** digraph with zero 2-cycles, valid for every budget $2rn - 2r \le k \le |V|$, including both the tight budget $k = 2rn - 2r$ and the vacuous budget $k = |V| - 2$), with immediate corollaries proving **`Maximum-Inclusion Path-Preserving Vertex Cut` and `Colored Path-Preserving Vertex Cut` are also `NP`-complete**. Exact pure-stdlib zero-float verification in [`verify.py`](./verify.py) (`ALL SUITES PASS`, exit `0`).
