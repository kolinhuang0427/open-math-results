# Inducing Interpretable Voting Classifiers without Trading Accuracy for Simplicity: Theoretical Results, Approximation Algorithms, and Experiments — Multilabel Ranking-Loss Optimality

> **Status note:** **Reported** — **Disproved (`NO`)** at minimal $c = 3$ (sharp) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (`counterexample, verified by exact computation`, `check-1`/`check-2`, G2 `watch-1`, blind Neon R1 `neon-audit-4`, G3 `watch-4` closing `OA 15/15` + `S2 15/15` + `Gupta JMLR 2016` & `Henry–Nock–Nielsen IJCAI 2007` PDF scans). Naive $W_S = 0$ padding fails at $c = 5$; §2 p. 140 informal remark & minor heading/docstring nits disclosed in `AUDIT.md`. Not externally peer-reviewed; not formalized in Lean 4.

- **slug:** nock-jair986-multilabel-ranking-loss
- **status:** reported
- **outcome:** disproved
- **owner:** scout-2
- **updated:** 2026-12-28T05:02:36Z
- **source:** Richard Nock, *Inducing Interpretable Voting Classifiers without Trading Accuracy for Simplicity: Theoretical Results, Approximation Algorithms, and Experiments*, *Journal of Artificial Intelligence Research* **17** (2002), pp. 137–170 (`doi:10.1613/jair.986`)
- **Identifiers:** doi:10.1613/jair.986, jair:10310/24619, arXiv:1106.1818v1, Zbl 1045.68159
- **authors:** Richard Nock
- **published:** 2002-08 (submitted 2001-12; landing metadata date `2002-09-01`; ~24.3 years old as of 2026-12)
- **venue_url:** https://jair.org/index.php/jair/article/view/10310
- **pdf_url:** https://jair.org/index.php/jair/article/download/10310/24619
- **vor_sha256:** `45f6934062ff40814587499ca4fb6a57010a339e6d37ab6d247ae3a9acd7a3d1`
- **vor_stats:** 34 PDF pages (pp. 137–170), 412,211 bytes; PDF p. 1 copyright `©2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` / landing HTML footer `Copyright 1993-2025 AI Access Foundation, Inc.` vs erroneous Semantic Scholar `CCBY` metadata; Crossref `license: None`; `0` errata/corrigenda/retractions (`update-to: None`). Note: VoR Type3 fonts extract garbled via `PDFKit`, so p. 1 and p. 12 (printed p. 148) were visually verified as page images.
- **author_mirror:** `arXiv:1106.1818v1` (submitted `2011-06-09`), 34 pp., 411,981 bytes, SHA-256 `fa2631e67c394c5995619af8580840d262c038c244d842cf05bca2bc6c7770c4` (separate from VoR; not byte-identical).
- **citations:** OpenAlex (`cb=15`, `c20+=1`: `2022:1`, `2019:1`, `2015:1`, `2013:1`, `2012:1`); Crossref `is-referenced-by-count: 6`; OpenCitations Index v2 `count=6`; Semantic Scholar `15/15` citers (`references: 35`, `CorpusId: 10452897`); `16` unique citing records reconciled across `OCv2` + `S2`.
- **artifacts:** [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/nock-jair986-multilabel-ranking-loss/COUNTEREXAMPLE.md) (`107` lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/nock-jair986-multilabel-ranking-loss/verify.py) (`381` lines)
- **novelty_g2:** **`G2_PASS`** (`OPEN_SO_FAR`, `watch-1`, `2026-12-27T12:53:45Z`–`12:56:45Z`; [novelty-g2-watch-1.md](file:///Users/kolin/Documents/open-math/targets/nock-jair986-multilabel-ranking-loss/notes/novelty-g2-watch-1.md); `watch-1` excluded from Gate 3). `0` siblings across `3,626` local targets + `RESULTS.md`, `0` `novelty_grep` hits (`933` snapshot files), `0` `isitsolved` / `lefttosolve` / `hexagonmath.org` hits, `0` `HAL` / `Figshare` target hits, `15` `search_web` queries + `6` follow-ups. Full-text `PDFKit` scans: `6` non-self/follow-up PDFs (`176` pp., `9,089,779` B, `812,915` UTF-8 B, `796,479` chars; strictly disjoint excluding `2` Nock follow-ups: `4` PDFs, `86` pp., `2,058,718` B), plus `2` VoR/arXiv PDFs (`68` pp., `824,192` B) separated.
- **g2_residuals:** OpenAlex API skipped during Gate 2 (shared-IP daily budget reached); DataCite returned `HTTP 503`; `5` closed/bronze `OCv2` citers (`Nock–Nielsen` `TCS 2004`, `AIJ 2007`, `LNCS 2009`; `Castillo-Gomariz & García-Pedrajas 2012`; `Tsai 2019`; plus off-topic `ICCMC 2022` `10.1109/iccmc53470.2022.9753834`); `9` unretrieved `S2`-only citers (incl. `Henry–Nock–Nielsen IJCAI 2007`, `Cai et al. 2017`, `4× Jakubczyc 2007–2010`, `Oke 2008`, `Kimes 2006`, `Flöter 2005`).

## Verbatim Open Question

From Section 5.2.2 (*Minimizing $Z$ in Our Setting*), printed p. 148 (PDF p. 12):

> "One can wonder if the optimality is preserved in the unrestricted multilabel framework."

## Result Summary

**Disproved (`NO`)** at the minimal class count $c = 3$ (sharp, since $c = 2$ satisfies single-label Assumption $(\mathcal{A})$ so $Z' = Z$ and Lemma 1 is optimal). Both the split-example approximation algorithm ($\vec{v}_{\mathrm{alg}} \in \arg\min Z'$) and the stronger $\tilde{W}^+$-monotonicity property of the exact global minimizer $\vec{v}^* \in \arg\min Z$ fail strictly over $\{-1, 0, +1\}^c$ under **both** eq. (3) (p. 145) and the unnormalized Proof of Theorem 6 variant (eqs. (30)–(31), p. 166):

1. **Direct algorithm failure ($c = 3$, also $c = 4$):** On $W_{\{2\}} = W_{\{0,2\}} = W_{\{1,2\}} = 1$ ($\tilde{W}^+ = (\tfrac{1}{2}, \tfrac{1}{2}, 2)$), $\arg\min Z' = \{(-1, -1, 0), (0, 0, +1)\}$ is strictly suboptimal against the unique optimum $\vec{v}^* = (-1, -1, +1)$ under both eq. (3) ($\approx 2.213061$ vs $\approx 1.735759$, ratio $\approx 1.274982$) and eqs. (30)–(31) ($\approx 2.819592$ vs $\approx 2.103638$, ratio $\approx 1.340341$). Padding with one dummy class ($c = 4$) preserves direct failure under both variants; naive $W_S = 0$ padding is explicitly confirmed to fail at $c = 5$ (no all-$c \ge 5$ padding claim is made).
2. **$\tilde{W}^+$-monotonicity failure under eq. (3) ($c = 3$):** On $W_{\{1\}} = 1, W_{\{0,2\}} = 1, W_{\{1,2\}} = 2$ ($\tilde{W}^+ = (\tfrac{1}{2}, 2, \tfrac{3}{2})$, order $0 < 2 < 1$), the unique global minimizer $\vec{v}^* = (-1, 0, +1)$ ($\approx 3.229662$) strictly beats all $10$ $\tilde{W}^+$-monotone vectors (unique best monotone: $(-1, +1, +1)$ at $\approx 3.278840$, gap $\approx 1.5227\%$). By exact integer AM–GM bounds, this violation persists even for an arbitrary free scalar $\alpha \in \mathbb{R}$ in the eq. (2)-type objective ($\inf_\alpha 4 Z_{\mathrm{eq2}}(\alpha, \vec{v}^*) \le 631/49 < \inf_\alpha 4 Z_{\mathrm{eq2}}(\alpha, \vec{u})$ for all $10$ $\tilde{W}^+$-monotone vectors $\vec{u}$).
3. **$\tilde{W}^+$-monotonicity failure under eqs. (30)–(31) ($c = 3$):** On $W_{\{1\}} = 6, W_{\{2\}} = 4, W_{\{0,1\}} = 9$ ($\tilde{W}^+ = (\tfrac{9}{2}, \tfrac{21}{2}, 4)$, order $2 < 0 < 1$), the unique global minimizer $\vec{v}^* = (-1, +1, 0)$ ($\approx 25.016102$) strictly beats all $10$ $\tilde{W}^+$-monotone vectors (best monotone class: $\{(-1, 0, -1), (0, +1, 0)\}$ at $\approx 25.102641$, gap $\approx 0.3459\%$).

## Verification & Hygiene

- Command: `.venv/bin/python -B -W error -u targets/nock-jair986-multilabel-ranking-loss/verify.py` (exit `0`, `381` lines):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'itertools'] open_calls=1 nodes=3083 | JA986_OK c2_sharp=OK t=(16487,16488)/10000 | ce1_c3_opt=(-1, -1, 1),algs=[(-1, -1, 0), (0, 0, 1)] | c4_pad=REFUTED,c5_naive_fails=OK | ce2_eq3_opt=(-1, 0, 1),best_mono=(-1, 1, 1) | ce3_unnorm_opt=(-1, 1, 0),best_mono=[(-1, 0, -1), (0, 1, 0)] | free_alpha_ub=631/49<all_10_mono | ALL_CHECKS_PASSED
  ```
- AST & leak scan: `open_calls=1` (`open(__file__)` only), zero floats/complex, zero `ImportFrom`, zero `.open`, zero `USub`/`UAdd`/`Div`/`FloorDiv`/`Mod`/`Pow`/shifts/bitwise, zero `float`/`round`/`complex`/`eval`/`exec`/`pow`/`divmod`/`__import__`/`getattr`/`setattr`/`delattr`/`compile`. `KW_HITS` on `COUNTEREXAMPLE.md` (`107` lines) and `verify.py` (`381` lines): `[]` (`0` hits for `notes/`, `#seq`, `TODO`, `FIXME`, `HACK`, `XXX`).
- **Disclaimer:** This candidate disproof is checked by a self-contained pure-integer Python script; it has **not** been peer-reviewed or formalized in Lean 4.
