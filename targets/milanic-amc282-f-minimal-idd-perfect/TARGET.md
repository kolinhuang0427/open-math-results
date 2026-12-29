# Minimality of $F_{k_1,k_2,k_3}$ as forbidden induced subgraphs for IDD-perfect graphs

- **Source:** Martin Milanič, *"A note on domination and independence-domination numbers of graphs"*, *Ars Mathematica Contemporanea* 6(1) (2013), 89-97
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:56:23Z`
- **Outcome:** `proved`
- **Owner:** `scout-4`
- **Updated:** `2026-12-27T16:22:51Z`
- **Identifiers:** `doi:10.26493/1855-3974.282.71c`, `amc:282`
- **arXiv:** none
- **MSC:** `05C69`, `68Q17`
- **Age:** `14.6y` (PDF published online `2012-06-01`; Vol. 6(1) `2013`)
- **Paper URL:** `https://amc-journal.eu/index.php/amc/article/view/282`
- **VoR PDF:** `https://amc-journal.eu/index.php/amc/article/download/282/188` — `9` pages (`pp. 89–97`), `307,786` bytes, SHA-256 `f69bfb3235d3fdda7184f3406a47ca28876443e56f4cc9a07270677e86bb4e38`. (Landing page also links a 2-page English/Slovenian abstract sheet at galley `282/584`, `373,704` bytes, SHA-256 `b6743fa8608b44c561790743f630b042fdbded7f1492bca3ac2cc039326a1854`; `0` errata, corrigenda, retractions, or addenda.)
- **Dates:** received `2011-11-30`, accepted `2012-04-25`, published online `2012-06-01` (PDF p. 1), Vol. `6`(1) (`2013`). OJS landing metadata lists `DC.Date.created: 2012-04-30`, `DC.Date.issued: 2012-05-31`, `DC.Date.modified: 2023-03-14`, `citation_date: 2013`. Crossref lists `issued/published: 2012-06-01`.
- **License metadata discrepancy:** OJS landing page states `Creative Commons Attribution 4.0 International License` (`https://creativecommons.org/licenses/by/4.0/`) and `DC.Rights: Copyright (c) 2017 ARS MATHEMATICA CONTEMPORANEA`; PDF p. 1 footer states `Copyright © 2013 DMFA Slovenije`; Crossref lists `license: None`.

## Verbatim Open Problem (§4, p. 96 / PDF p. 8)

> "Problem 1. Determine whether every graph of the form $F_{k_1,k_2,k_3}$ is a minimal forbidden induced subgraph for the class of IDD-perfect graphs."

## Definitions (pp. 93–94 / PDF pp. 5–6)

- For a finite simple undirected graph $G$, $\gamma(G)$ is the domination number, $\gamma^i(G) = \max_{I \text{ indep.}} \gamma_G(I)$ is the independence-domination number (the maximum over all independent sets $I \subseteq V(G)$ of the minimum number of vertices needed to dominate $I$), and $G$ is **IDD-perfect** if $\gamma^i(H) = \gamma(H)$ for every induced subgraph $H$ of $G$.
- For positive integers $k_1, k_2, k_3 > 1$, $F_{k_1,k_2,k_3}$ is obtained from the disjoint union of three cycles $C_1, C_2, C_3$ with $|V(C_j)| = 3k_j$ and cyclic vertex orders $(v^j_1, \dots, v^j_{3k_j})$ by identifying $v^2_1 = v^1_{3k_1}$, $v^3_1 = v^2_{3k_2}$, and $v^1_1 = v^3_{3k_3}$.

## Settlement Summary

- **Verdict:** **YES** — complete self-contained proof in [PROOF.md](PROOF.md) showing that every $F_{k_1,k_2,k_3}$ ($k_1, k_2, k_3 > 1$) is a minimal forbidden induced subgraph for the class of IDD-perfect graphs.
- **Method:** Theorem 10 of the paper establishes $\gamma^i(F_{k_1,k_2,k_3}) = k_1 + k_2 + k_3 - 2 < k_1 + k_2 + k_3 - 1 = \gamma(F_{k_1,k_2,k_3})$, and by additivity over connected components it suffices to show $\gamma^i(H) = \gamma(H)$ for every connected proper induced subgraph $H \subsetneq F_{k_1,k_2,k_3}$. Forests are chordal, hence IDD-perfect by Theorem 9. Every non-forest connected proper induced subgraph satisfies the stronger equality $\rho(H) = \gamma(H)$ ($\implies \gamma^i(H) = \gamma(H)$), proved via two 6-line reduction lemmas (3-vertex pendant-path removal preserves $\gamma - \rho$; 3-subdivision preserves $\rho = \gamma$) collapsing all cases up to $S_3$ symmetry to `122` base graphs (Case A: `6`, Case B: `54`, Case C: `56`, Case D: `6`), each given an explicit equal-size dominating set and $2$-packing certificate $(D, I)$ tabulated in [PROOF.md](PROOF.md).
- **Scope limits:** Answers **only** Problem 1 of §4 (p. 96). Problems 2 and 3 (determining the full set of minimal forbidden induced subgraphs and the recognition complexity of IDD-perfect graphs) are not addressed.
- **Prior-art audit summary:** `0` local siblings in repository targets and index files. External citation counts: Crossref `3`, OpenCitations v2 `2`, Semantic Scholar `4`. Both open-access non-self citers were full-text scanned (`25` pages total): `arXiv:1304.6450` (Hon–Kloks–Liu–Poon–Wang, *FCT 2013*, cites `[44]` in introduction for NP-hardness on weakly chordal graphs only) and `arXiv:2511.05674v4` (Bešter Štorgel et al., *LAGOS 2025* extension on $\{k\}$-Roman graphs, cites `[27]` in introduction only). Closed residuals: `doi:10.1016/j.dam.2020.03.056` (Brešar & Henning, *DAM* **284**:416–422, 2020, Vizing's conjecture $3/4$-approximation for claw-free graphs) and `doi:10.1016/j.dam.2026.12.016` (*DAM* 2027-03, journal extension of scanned `arXiv:2511.05674v4`). `arXiv` API returned `0` hits for `"IDD-perfect"`, and no published paper, erratum, or registry entry was found resolving Problem 1.
- **Disclaimer:** This proof and verification script are **not externally peer-reviewed and not formalized in Lean 4**.

## Verification Script

- **File:** [verify.py](verify.py) (`518` lines, `18,035` bytes, SHA-256 `13c6954b39931dffa03a5b221805fd229ceaf23497bfdaac32b3cf1fe43288ae`).
- **Command:** `.venv/bin/python -B -W error -u targets/milanic-amc282-f-minimal-idd-perfect/verify.py` (exit `0`, wall time `0.027s`).
- **Keyword scan (`KW_HITS`):** `{'eval': 2, 'exec': 2, 'compile': 1, 'open': 2, 'float': 2, 'complex': 2, 'round': 1, 'pow': 1, 'divmod': 1, 'Fraction': 1, 'Decimal': 1, '__import__': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'globals': 1, 'locals': 1, 'vars': 1, 'system': 1, 'popen': 1, 'from_float': 1, 'math': 1, 'fractions': 1, 'decimal': 1, 'numpy': 1, 'scipy': 1, 'sympy': 1}` — every occurrence is a string literal inside `ast_self_audit()`'s denylist except the single `open(__file__, "r", encoding="utf-8")` call reading the script itself for self-auditing.
- **Verbatim stdout:**

```text
AST_OK imports=['ast', 'sys'] binops=['Add'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1
CERTS_122_OK A=6 B=54 C=56 D=6 total=122
LEMMAS_1_2_OK pendant_ext=4 subdiv3_ext=4
F222_THM10_OK n=15 gamma=5 pack_witness=4 no_dom4=True
ALL_CHECKS_PASSED
```
