---
source: "Olaf Beyersdorff and Oliver Kullmann, Hardness measures and resolution lower bounds (arXiv:1310.7627v2, 2014-02-17), §8.3 Conjecture con:whdephp (L3095–3097; Definition def:ephp L3058–3080)"
status: reported
owner: c-sc-4
updated: 2026-12-17T07:05:00Z
identifiers:
  - "con:whdephp"
  - "arXiv:1310.7627"
  - "1310.7627"
  - "EPHP_n"
  - "whd(EPHP_n)"
  - "hd(EPHP_n)"
  - "extended pigeon-hole formulas"
  - "Beyersdorff"
  - "Kullmann"
---

# Equality of Asymmetric Width and Tree-Hardness for Cook's Extended Pigeonhole Formulas (`con:whdephp`)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`, Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, 2014-02-17):

- **Conjecture `con:whdephp` (`§8.3`, L3095–3097):**
  > `\begin{conj}\label{con:whdephp}`
  > `  For $n \in \NN$ holds $\whardness(\ephp_n) = \hardness(\ephp_n)$.`
  > `\end{conj}`

- **Theorem `thm:hdephp` (`§8.3`, L3086–3088; marked `XXX` without proof in `1310.7627v2`, proved self-containedly in our `PROOF.md`):**
  > `\begin{thm}\label{thm:hdephp}`
  > `  For $n \in \NN$ holds $\hardness(\ephp_n) = n$ XXX`
  > `\end{thm}`

- **Definition `def:ephp` (`§8.3`, L3058–3080, with explicit clauses in Remark 1):**
  > `\begin{defi}\label{def:ephp}`
  > `  Consider $n \in \NN_0$. The \textbf{extended pigeon-hole formulas} are defined as`
  > `  \bmm{\ephp_n} := \php^{n+1}_n \cup \bc_{\substack{l \in \tb3{n+1}\\ i \in \tb 1{l-1}\\ j \in \tb 1{l-2}}} \primec_0(q^{l-1}_{i,j} \lra (q^l_{i,j} \oder (q^l_{i,l-1} \und q^l_{l,j}))),`
  > `  where`
  > `  1. for all $l \in \tb3{n}$, $i \in \tb 1{l-1}$ and $j \in \tb {1}{l-2}$ we have that $q^l_{i,j}$ is a new distinct variable;`
  > `  2. for all $i \in \tb1{n+1}$ and $j \in \tb1n$ we have that $q^{n+1}_{i,j} := p_{i,j}$.`
  > `\end{defi}`
  > Remark 1 explicitly lists the four clauses for every $l \in \{3, \dots, n+1\}$, $i \in \{1, \dots, l-1\}$, $j \in \{1, \dots, l-2\}$:
  > $\{q^{l-1}_{i,j}, \overline{q^l_{i,j}}\}$, $\{q^{l-1}_{i,j}, \overline{q^l_{i,l-1}}, \overline{q^l_{l,j}}\}$, $\{\overline{q^{l-1}_{i,j}}, q^l_{i,j}, q^l_{i,l-1}\}$, $\{\overline{q^{l-1}_{i,j}}, q^l_{i,j}, q^l_{l,j}\}$.
  > *(Note: the source also contains a draft `XXX` comment at L3067 concerning index notation, while Remark 1 gives the exact unambiguous four-clause set for every $(l, i, j)$. Notice also that the source has a minor range typo `l \in \tb3{n}` in item 1 for the newly introduced variable $q^{l-1}_{i,j}$, where $l \in \{3, \dots, n+1\}$ gives new variables $q^2, \dots, q^n$.)*

- **Definition `def:whd` (`§2.5`, L2021–2027):**
  > For a resolution tree $T$, $\mathrm{whd}(T) = 0$ if $|{\mathrm{nds}}(T)| = 1$, and otherwise for children $w_1, w_2$ with subtrees $T_1, T_2$,
  > $\mathrm{whd}(T) := \max(\mathrm{whd}(T_1), \mathrm{whd}(T_2), \min(|C(w_1)|, |C(w_2)|))$.
  > For $F \in \mathcal{USAT}$, $\mathrm{whd}(F) := \min\{\mathrm{whd}(T) \mid T : F \vdash \bot\} \in \mathbb{N}_0$.

- **Definition `def:hd` (`§2.4`, L1989–1991):**
  > For $F \in \mathcal{USAT}$, $\mathrm{hd}(F) \in \mathbb{N}_0$ is the minimal $k \in \mathbb{N}_0$ such that a resolution tree $T : F \vdash \bot$ exists whose Horton–Strahler number $\mathrm{hts}(T)$ is at most $k$.

*(Also note: $\mathbb{N} = \{1, 2, 3, \dots\}$ and $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ in `1310.7627v2`. For $n = 0$, $\mathrm{EPHP}_0 = \mathrm{PHP}^1_0 = \{\bot\}$, so $\mathrm{whd}(\mathrm{EPHP}_0) = \mathrm{hd}(\mathrm{EPHP}_0) = 0$ holds as well.)*

## Resolution Summary

**TRUE.** For every $n \in \mathbb{N}_0$, $\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n$ (completely settling `con:whdephp`, as well as giving a self-contained proof of `thm:hdephp`). See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T06:45:42Z`
- **Local repo (`targets/`, `RESULTS.md`):** `grep -rn -iE 'ephp|unbhd2xc|whd2ss|relssts|whdephp|1310\.7627' targets/ --include='TARGET.md'` (excluding `semspace-whardness` and `relwidwhd`) returned `0` targets covering `con:whdephp` or `EPHP_n`. Sibling resolved targets `beyersdorff-1310.7627-semspace-whardness` (`con:improvesslb`, `con:ss3`, `que:spacephp`), `beyersdorff-1310.7627-relwidwhd` (`con:relwidwhd`), and `kullmann-tr99-041-wk-doubleprime-ptime` (`§5.1`) are disjoint.
- **`tools/novelty_grep.py`:** Queries `whdephp`, `unbhd2xc`, `whd2ss`, `ephprmbl2`, `"con:whdephp"`, `"con:unbhd2xc"` returned `0` lines across `0/942` files in `1.19s`. Subsequent query `"EPHP"` returned only `beyersdorff-1310.7627-semspace-whardness` in `watch/snapshots/discovered/sweep7_report.json`.
- **`tools/isitsolved_watch.py query`:** Queries `whdephp`, `unbhd2xc`, `"whd(EPHP"`, `"EPHP"` returned `counts={}`. Query `"1310.7627"` returned 3 claims, all inspected via `https://isitsolved.com/api/claims/{id}`:
  - `IIS-C-2716`: `Unified characterisations of resolution hardness measures (arXiv:1310.7627): proved` (corresponds to `beyersdorff-1310.7627-semspace-whardness`).
  - `IIS-C-3502`: `Hardness measures and resolution lower bounds (arXiv:1310.7627): disproved` (corresponds to `beyersdorff-1310.7627-relwidwhd`).
  - `IIS-C-2914`: `Section 8.1, Section 5.1 of an open problem (arXiv:1310.7627): proved` (corresponds to `kullmann-tr99-041-wk-doubleprime-ptime`).
- **GitHub code search (`gh search code`):** `"con:whdephp"` and `"whd(EPHP"` returned `0` matches.
- **OpenCitations / Semantic Scholar / Crossref:**
  - `https://api.opencitations.net/index/v2/citations/doi:10.48550/arXiv.1310.7627`: `[]` (`0` citers).
  - `https://api.semanticscholar.org/graph/v1/paper/ARXIV:1310.7627/citations`: `0` citers.
  - `https://api.opencitations.net/index/v2/citations/doi:10.1007/978-3-319-09284-3_13` (*SAT 2014* LNCS 8561): `6` citers, titles retrieved via Crossref:
    1. `10.23889/suthesis.57815` — *The combinatorics of minimal unsatisfiability: connecting to graph theory* (minimal unsatisfiability thesis, not `EPHP_n` asymmetric width).
    2. `10.1145/3157053` (2017) — *Are Short Proofs Narrow? QBF Resolution Is Not So Simple* (QBF resolution).
    3. `10.1007/978-3-319-15579-1_38` (2015) — *A Game Characterisation of Tree-like Q-resolution Size* (tree-like Q-Res).
    4. `10.1145/2840728.2840740` (2016) — *Lower Bounds* (QBF/circuit lower bounds).
    5. `10.1145/3381881` (2020) — *Frege Systems for Quantified Boolean Logic* (QBF Frege).
    6. `10.23638/lmcs-13(2:7)2017` (2017) — *Feasible Interpolation for QBF Resolution Calculi* (QBF interpolation).
- **Web search (`google_search`):** Queries `"Beyersdorff" "Kullmann" "EPHP" "width" OR "w-hardness"`, `"extended pigeonhole" "asymmetric width" OR "k-resolution" OR "w-hardness"`, `"Hardness measures and resolution lower bounds" "EPHP"`, `"con:whdephp" OR "whd(EPHP" OR "extended pigeon-hole" "resolution width" "Cook"` returned only `arXiv:1310.7627v2` itself (no prior proof or disproof of `con:whdephp`).
- **Not covered:** Paywalled publisher PDFs (e.g., Springer LNCS 8561, *SAT 2014*), DBLP, and private/unindexed preprints. Gate 2 & Gate 3 watch checks and independent blind audit are still required before reporting.
