# Extremal triangle increase $T' = T + \Delta' - 2$ in triangle randomization

- **Source:** Ljiljana Brankovic, Nacho López, Mirka Miller, Francesc Sebé, *"Triangle randomization for social network data anonymization"*, *Ars Mathematica Contemporanea* 7(2) (2014), 461-477
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:36:52Z`
- **Outcome:** `proved`
- **Owner:** `scout-4`
- **Updated:** `2026-12-27T16:38:50Z`
- **Identifiers:** `doi:10.26493/1855-3974.220.34c`, `amc:220`, `CorpusId:53067350`
- **arXiv:** none
- **MSC:** `68R10`
- **Age:** `12.5y` (PDF published online `2014-06-27`; OJS landing `2014-06-18`)
- **Paper URL:** `https://amc-journal.eu/index.php/amc/article/view/220`
- **VoR PDF:** `https://amc-journal.eu/index.php/amc/article/download/220/424` — `17` pages (`pp. 461–477`), `664,808` bytes, SHA-256 `2d84558e7b41ce972fbbb7c81a9c6dc7b34eabf0f52b7fce2392a07e1d633594`. (Landing page also links a 2-page English/Slovenian abstract sheet at galley `220/643`, `291,560` bytes, SHA-256 `62944a05d3b3d2830c5841c0d6566ddc87c8def8c3664438d1aa1ea9cb631fbd`; `0` errata, corrigenda, retractions, or addenda.)
- **Dates:** received `2011-07-25`, accepted `2012-08-29`, published online `2014-06-27` (PDF p. 1). OJS landing metadata lists `Published: 2014-06-18` (`DC.Date.created: 2014-06-18`, `DC.Date.issued: 2013-04-19`, `DC.Date.modified: 2023-03-06`). Crossref lists `published: 2014-06-27`.
- **License metadata discrepancy:** PDF p. 1 prints a CC BY logo and footer `This work is licensed under http://creativecommons.org/licenses/by/3.0/` (`CC BY 3.0`); OJS landing page states `Creative Commons Attribution 4.0 International License` (`https://creativecommons.org/licenses/by/4.0/`) and `DC.Rights: Copyright (c) 2017 ARS MATHEMATICA CONTEMPORANEA`; Crossref lists `license: None`.

## Verbatim Open Problem (§2, p. 465 / PDF p. 5)

> "Problem 2.2. Is there a family of graphs $G$ with arbitrarily large values of $T$ that can be perturbed to graphs $G'$ such that $T' = T + \Delta' - 2$?"

Here $G'$ is obtained from $G$ by an execution of Algorithm 1 (p. 464 / PDF p. 4), $T \ge 1$ and $T'$ are the numbers of triangles in $G$ and $G'$, respectively, and $\Delta'$ is the maximum degree of $G'$.

## Settlement Summary

- **Verdict:** **YES** — complete self-contained proof in [PROOF.md](PROOF.md) constructing an explicit infinite family $\{G_k\}_{k \ge 3}$ of finite, simple, $2$-connected graphs with $\delta(G_k) = 2$, $|V(G_k)| = 3k$, $|E(G_k)| = 5k - 2$, and $T = k - 1$ triangles ($K_{2, k}$ plus a chain of $k - 1$ triangles $\Delta_i = (a_{i-1}, a_i, b_i)$ closing at $w_2$), for which Algorithm 1 returns with strictly positive probability the simple connected graph $G'_k = (G_k - \{a_{k-1} b_{k-1}\}) + uv$ with $|E(G'_k)| = 5k - 2$, $\Delta' = k + 1$, and $T' = 2k - 2 = T + \Delta' - 2$ (realizing every extremal equality $T'' = T - 1$ and $T^{uv} = |N''(u) \cap N''(v)| = |N''(u)| = |N''(v)| = \Delta' - 1 = k$). A $2$-connected variant $H_k$ ($k \ge 4$, adding $k - 2$ degree-$2$ paths between $w_2$ and $w_3$) also satisfies $\Delta(H_k) = \Delta(H'_k) = k + 1$ (already achieved by $G_3$ at $\Delta = \Delta' = 4$).
- **Prior-art audit summary:** `0` local siblings in repository targets and index files. External citation counts: Crossref `6`, OpenCitations v2 `6`, Semantic Scholar `6` (exact same `6` DOIs across OpenCitations v2 and Semantic Scholar). The sole open-access citer (`arXiv:1409.2112v1`, Alfalayleh & Branković 2014, *Quantifying Privacy*, `20` pages) was full-text scanned (bibliography reference only, `0` hits on Problem 2.2). Closed/non-OA residuals: Nandy et al. 2020 (`doi:10.1109/3ICT51146.2020.9312024`, VANET anonymization), Kelarev et al. 2018 (`doi:10.1016/j.jda.2018.11.008`, statistical databases), Kelarev et al. 2017 (`doi:10.1007/978-3-319-78825-8_31`, *IWOCA* version of above), Badía–Pérez-Rosés–Ryan 2018 (`doi:10.1007/s11786-018-0370-4`, eulogy for Mirka Miller), and Ryan 2018 (`doi:10.1007/s11786-018-0343-7`, statistical database survey); Zenodo search timed out. No published paper, erratum, or registry entry was found resolving Problem 2.2.
- **Disclaimer:** This proof and verification script are **not externally peer-reviewed and not formalized in Lean 4**.

## Verification Script

- **File:** [verify.py](verify.py) (`283` lines, `8,400` bytes, SHA-256 `e4561b3cb3220aa6c9dedcd18c377fa19a3eb81edcdf1b48c8a81c6c14848d69`).
- **Command:** `.venv/bin/python -B -W error -u targets/brankovic-lopez-miller-sebe-amc220-triangle-rand/verify.py` (exit `0`, wall time `0.071s`).
- **Keyword scan (`KW_HITS`):** `{'eval': 2, 'exec': 2, 'compile': 1, 'open': 2, 'float': 2, 'complex': 2, 'round': 1, 'pow': 1, 'divmod': 1, 'Fraction': 1, 'Decimal': 1, '__import__': 1, 'getattr': 1, 'setattr': 1, 'delattr': 1, 'globals': 1, 'locals': 1, 'vars': 1, 'system': 1, 'popen': 1, 'from_float': 1, 'math': 1, 'fractions': 1, 'decimal': 1, 'numpy': 1, 'scipy': 1, 'sympy': 1}` — every occurrence is a string literal inside `ast_self_audit()`'s denylist except the single `open(__file__, "r", encoding="utf-8")` call reading the script itself for self-auditing.
- **Verbatim stdout:**

```text
AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 cconsts=0 open_calls=1
FAMILY_GK_OK k=3..25 count=23 T=k-1 delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
FAMILY_HK_OK k=4..25 count=22 delta_in=delta_prime=k+1 T_prime=2k-2 in_2conn=True out_conn=True
ALL_CHECKS_PASSED
```
