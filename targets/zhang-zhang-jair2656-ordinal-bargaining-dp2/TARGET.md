# An Ordinal Bargaining Solution with Fixed-Point Property — Exact $\mathbf{DP_2}$-Completeness of Solution Checking

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T02:05:40Z`
- **Outcome:** proved
- **Source:** Dongmo Zhang & Yan Zhang, *An Ordinal Bargaining Solution with Fixed-Point Property*, *Journal of Artificial Intelligence Research* **33** (2008), pp. 433–464 (Submitted 07/08; published 11/08; landing `2008/11/30`; **18.1 yr** as of `2026-12-27`).
- **Owner:** scout-3
- **Updated:** 2026-12-27T13:53:05Z
- **Identifiers:** `doi:10.1613/jair.2656`, `jair:10578/25311`, `arXiv:1405.5201`, `Zbl 1165.91390`
- **Citations:** `Crossref = 14`, `OCv2 = 13` (`c20+ = 1`: `2024-02 doi:10.1016/j.artint.2023.104050`, `0` OC-only), Semantic Scholar `22/22` (`paperId: 5cf29997fcd5f1551b32cf6c7147865f988937a9`, `CorpusId: 620373`, `DBLP: journals/jair/ZhangZ08`). OpenAlex skipped per policy.

## VoR & Mirror Verification
- **Canonical PDF:** `https://www.jair.org/index.php/jair/article/download/10578/25311` (`32` pp. matching printed `pp. 433–464`, `409,032` bytes, SHA-256 `a838b32ac440af4c1e4e454ae2abb3ee072ae3d883cfa8d482daec372cfca57c`, `len = 64`).
- **Author arXiv mirror:** `arXiv:1405.5201v1` (`2014-01-15`, `https://arxiv.org/pdf/1405.5201`) — **byte-identical** to VoR (`32` pp., `409,032` bytes, same SHA-256).
- **Dates:** PDF p. 1 reads `Submitted 07/08; published 11/08`; JAIR landing HTML dates `2008-09-01`, `2008-11-30`.
- **Copyright / License:** PDF p. 1 footer (visually verified): `©2008 AI Access Foundation. All rights reserved.`; landing HTML footer: `Copyright 1993-2025 AI Access Foundation, Inc.`; Crossref `license: None`; Semantic Scholar `openAccessPdf.license` erroneously reports `CCBY`.
- **Errata:** `0` errata, corrigenda, or retractions on JAIR landing HTML or Crossref (`update-to: None`).

## Verbatim Open Problem (§9 Conclusion, p. 461, PDF p. 29)
> "Finally, a few issues on the computational complexity of the proposed solution remain unsolved. As we have shown in this paper the membership checking of the solution is DP-hard but in $\Delta_3^p$. It is not clear yet how this upper bound and lower bound gap can be closed. We think some new complexity proof technique may be needed for this challenge."

*(Context: Theorems 9 and 10 on pp. 458–459, PDF pp. 26–27, both decide whether $(S_1, S_2) = F(G)$ for finite, non-closed consistent prioritized propositional demand sets satisfying `(LC)`.)*

## Result Summary (see [`PROOF.md`](PROOF.md))
- **Theorem A (Solution checking — Theorems 9–10 / §9, p. 461):** Deciding whether $(S_1, S_2) = F(G)$ is **$\mathbf{DP_2}$-complete** ($\mathrm{BH}_2(\Sigma_2^p) = \{L_1 \cap L_2 : L_1 \in \Sigma_2^p,\; L_2 \in \Pi_2^p\}$), closing Zhang & Zhang (2008)'s gap between $\mathrm{DP}$-hard and $\Delta_3^p = \mathrm{P}^{\Sigma_2^p}$ from both sides ($\Sigma_2^p \cup \Pi_2^p \subseteq \mathbf{DP_2} \subseteq \Theta_3^p \subseteq \Delta_3^p$).
- **Theorem B (Single-formula membership):** Deciding whether $\phi \in F_i(G)$ is **$\Pi_2^p$-complete**.
- **Disclaimer:** This proof is **not peer-reviewed** and has **not been formalized in Lean 4**; it is backed by a self-contained pure-integer computational verifier (`verify.py`) checking finite gadget instances, boundary cases, and 40 random games.

## Computational Verification ([`verify.py`](verify.py), `660` lines)
Command (exit `0`, zero warnings, pure integer arithmetic):
```text
.venv/bin/python -B -W error -u targets/zhang-zhang-jair2656-ordinal-bargaining-dp2/verify.py
```
Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] open_calls=1 nodes=6039
JAIR2656_DP2_VERIFY_OK gadget_cases=6 results=[TT:d=72,g=64,L1=1,L2=1,TF:d=64,g=64,L1=0,L2=1,FT:d=72,g=64,L1=1,L2=0,FF:d=64,g=64,L1=0,L2=0,UT:d=90,g=64,L1=1,L2=0,UF:d=80,g=64,L1=0,L2=0] empty_var_qbf=4/4 g1_lc_n0=2/2 def2_cond3_subtlety=PASS(deals=2,gamma=1,k=2) edge_empty_m0=PASS edge_consistent_k2=PASS edge_nonempty_inter=PASS random_games=40 ALL_CHECKS_PASSED
```
- **AST / `KW_HITS` disclosure:** `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `open_calls=1` (solely inside `ast_self_audit`), zero floats/complex/division/modulo/power/shifts/bitwise/`random` imports. Substring `KW_HITS`: `eval` `[17]`, `exec` `[18]`, `__import__` `[19]`, `getattr` `[20]`, `setattr` `[21]`, `delattr` `[22]`, `compile` `[23]`, `globals` `[24]`, `locals` `[25]`, `vars` `[26]`, `float` `[50]`, `complex` `[52]`, `ImportFrom` `[32, 33]` — all solely inside `ast_self_audit`'s ban tuples / `isinstance` checks; `open` `[6, 56, 60]` — function call on L6 and ban checks on L56/60; `random` `[598]` — comment describing the deterministic pure-int LCG.

## Novelty / Gate 2 Summary
- **Independent Gate 2 (`watch-1`, `2026-12-27T13:47:16Z–13:49:38Z`):** **`G2_PASS`** (`OPEN_SO_FAR`), `0` prior resolutions tightening §9 p. 461 to `DP_2`/`BH_2(Σ_2^p)`/`Θ_3^p`/`Σ_2^p`/`Π_2^p`, `0` errata, `0` siblings across `3,638` local targets.
- **Coverage:** `Crossref = 14`, `OCv2 = 13` (`0` OC-only), `S2_DOI = 22/22` (`21` unique citers reconciled), `zbMATH = Zbl 1165.91390`, `DataCite = 0`, `Zenodo = 0`, `HAL = 0`, `Figshare = 0` rel., `isitsolved = 0` target hits, `lefttosolve = 0`, `hexagonmath = 0` target hits (`api` + `6` sitemaps), `novelty_grep = 0` target hits, `12` `search_web` queries + `4` follow-ups.
- **Full-text PDF scans (`PDFKit`):** `4` non-self disjoint PDFs (`67` pp., `999,910` pdf B, `193,170` u8 B, `187,971` chars: Erlich–Hazon–Kraus `1805.00913v1` & *IJCAI-18*, Vidal-Puga 2015 `10.1016/j.jmateco.2015.07.008`, Zhan et al. *ICAART 2014* — all intro/bib refs only); `6` total incl. byte-identical VoR+arXiv (`5` unique SHAs, `131` pp., `1,817,974` pdf B).
- **Disclosed residuals:** OpenAlex skipped (daily budget hit); `18` closed/unretrieved `S2`/`OCv2` citers (incl. Springer `10.1007/s10479-026-07287-7` [`HTTP 503`], Zhang 2010 *AIJ* `10.1016/j.artint.2010.08.003` [bronze Elsevier], Hazon et al. 2024 *AIJ* `10.1016/j.artint.2023.104050` [covered via `1805.00913v1` & *IJCAI-18*], Chen–Zhang–Wu 2013/2015, Jing–Zhang–Luo 2013/2016, Vo–Li 2012, Konieczny–Pino Pérez 2011, Wu–Zhang 2010, Wu 2011). See [`notes/novelty-g2-watch-1.md`](notes/novelty-g2-watch-1.md).
- **Pre-promotion soundness check (`check-1`):** `SOUND_READY_TO_PROMOTE` (`0` blocking defects; all 5 minor polish items incorporated into `PROOF.md`, `verify.py`, and `TARGET.md`).
