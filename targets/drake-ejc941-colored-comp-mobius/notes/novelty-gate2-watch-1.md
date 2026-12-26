# Gate 2 Novelty Audit — `drake-ejc941-colored-comp-mobius`

- **Reviewer:** `watch-1` (**excluded from Gate 3 on this target**)
- **Request:** `#4246` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T10:35:15Z` – `2026-12-26T10:37:34Z`
- **Target:** Brian Drake and T. Kyle Petersen, *"The $m$-colored composition poset"*, *The Electronic Journal of Combinatorics* **14** (2007), #R23 (`14` pp.; submitted Oct 4, 2006; accepted Feb 13, 2007; published Feb 27, 2007; MSC 06A07, 05A99, 52B22; `doi:10.37236/941`, `arXiv:math/0512369v1`, `ejc:v14i1r23`), §4 p. 11 (explicit non-recursive Möbius-function formula for arbitrary intervals $[\alpha, \beta]$ in $\mathcal{C}^{(m)}$). Claimed outcome: `PROVED`.
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` errata, `0` prior resolutions found across **`S2` (`DOI` + `arXiv`: `4/4` citers!)**, `OCv2` (`0`), `zbMATH` (`1`, self), `4` full-text `PDFKit`-scanned OA PDFs (`86` pp.), all `12` mandatory registries, and `8` `search_web` queries.

## 1. VoR & Visual Verification
- **`doi.org/10.37236/941`:** `HTTP 302` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r23`.
- **Canonical *E-JC* VoR PDF (`.../v14i1r23/pdf`):** `HTTP 200`, `144,782` B, `14` pp., `33,681` UTF-8 B, `32,006` chars, SHA-256 `498f197da526a964f0ae3d71b0d8338e8666d7a0329d325cc6e07ea01b816088` (exact match to `TARGET.md`).
- **Visually verified `page_image`:**
  - **p. 1:** Header *"the electronic journal of combinatorics 14 (2007), #R23"*, *"Submitted: Oct 4, 2006; Accepted: Feb 13, 2007; Published: Feb 27, 2007"*.
  - **p. 9 (§4):** Urn-and-ball model, move types (1)–(3), labeling $\lambda_r(c) = (i, t) \in \mathbb{N} \times \{1, 2, 3\}$.
  - **p. 10:** Theorem 4.1 (*"Intervals in $\mathcal{C}^{(m)}$ are dual CL-shellable and hence Cohen-Macaulay"*) and Proposition 4.2 ($\mu_{\mathcal{C}^{(m)}}(\emptyset, \alpha)$).
  - **p. 11:** Verbatim open question (*"Although the Möbius function of lower intervals is either $-1$, $0$, or $1$, this is not the case for arbitrary intervals. Proposition 4.3 provides an example. We would like to have an explicit formula for the Möbius function of an arbitrary interval (perhaps in terms of counting 'embeddings' as in [2]), but such a formula has eluded us so far."*) + Proposition 4.3 ($\mu_{\mathcal{C}^{(m)}}((1), \omega_n) = 2^n - 1$).
  - Bibliography `[2]` confirmed: A. Björner, *The Möbius function of subword order*, IMA Vol. 19, 1990, pp. 118–124.
- **Workspace dedup (`pathlib.glob` over `3,257` `targets/*/TARGET.md` + `297` `CONTESTED.md`):** `0` siblings (`TARGET.md` matched target itself only; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`S2 4/4` DOI + arXiv, `OCv2 0`, `zbMATH`, `CR 429`)
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`CrossRef` (`10.37236/941`):** `HTTP 429` (stopped immediately; `scout-4` earlier logged `refby=0`).
- **`OpenCitations v2` (`doi:10.37236/941`):** `HTTP 200`, `0` citing DOIs.
- **`Semantic Scholar` (`DOI:10.37236/941` AND `ARXIV:math/0512369`):** **BOTH `HTTP 200`, `cc=4`, `fetched=4/4` (identical 4 records — closed `scout-4`'s `S2 429` residual!):**
  1. `2014` `10.1016/j.disc.2014.06.026` / `arXiv:1409.6454` (Abrate–Barbero–Cerruti–Murru, *Colored compositions, Invert operator and elegant compositions with the "black tie"*, *Discrete Math.*) — **OA PDF scanned below (`0` Möbius/interval/shellability hits; only `poset` in bib).**
  2. `2010` `arXiv:1012.3892` (*Generalized compositions with a fixed number of parts*) — **OA PDF scanned below (`0` Möbius/interval/shellability hits; only `poset` in bib).**
  3. `2010` `10.1017/S0017089511000322` / `arXiv:1009.3341` (*Friezes, strings and cluster variables*, *Glasgow Math. J.*) — **OA PDF scanned below (`0` Drake/Petersen/colored/composition-poset hits).**
  4. `2006` Munarini–Poneti–Rinaldi, *Matrix compositions* (*FPSAC 2006* / *J. Integer Seq.* 2009, enumerative matrix compositions — verified via `search_web`, unrelated).
- **`zbMATH Open API` (`curl -g -m 20`):** `dp_mcol` `HTTP 200` (`1` hit, self, `zbl_id=None` in search payload); `mcol_poset` `HTTP 200` (`1` hit, self).

## 3. Full-Text `PDFKit` Scans of OA Citing & Related PDFs (`4` PDFs)
Python-verified totals: **`4` non-VoR OA PDFs, `1,076,509` pdf B, `86` pp., `200,767` UTF-8 B, `193,895` chars** (`0` prior resolutions of $\mu_{\mathcal{C}^{(m)}}(\alpha, \beta)$):

| File | Source / Paper | pdf B | pp. | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1409.6454.pdf` | Abrate et al., *Discrete Math.* 2014 (`1409.6454`) | 143,120 | 13 | 24,635 | 24,071 | `09e97204…c43d` | Enumeration/Invert only (`poset`=1 in bib, `0` Möbius/interval) |
| `ax_1012.3892.pdf` | *Generalized compositions...* (`1012.3892`) | 142,205 | 12 | 21,112 | 20,484 | `286cfddb…669e` | Enumeration only (`poset`=1 in bib, `0` Möbius/interval) |
| `ax_1009.3341.pdf` | *Friezes, strings and cluster variables* (`1009.3341`) | 467,863 | 32 | 82,439 | 79,851 | `ddbeb2d9…7d8` | `0` Drake/Petersen/colored/composition-poset hits |
| `ax_1107.5070.pdf` | McNamara–Sagan, *Adv. Math.* 2012 (`1107.5070`) | 323,321 | 29 | 72,581 | 69,489 | `1fd660f4…c06e` | Generalized subword order $P^*$; `0` Drake/Petersen/colored/`0512369`/`37236` hits |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py --regex`:** `0` lines across `0/803` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `0512369`=`0`, `37236/941`=`0`, `colored composition`=`8` unrelated, `Drake`=`2` unrelated (Drake Conj. 15, 231-avoiding paths), `Petersen`=`107` unrelated (Petersen graph/coloring/Petersen–Zhuang).
- **`palomar_166.xml` & `palomar_167.xml`:** `0/0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `drake/petersen/0512369/colored`=`0`; `composition`=`3` (all `fence-lattice-chain-decompositions`).
- **`lefttosolve.com/api/problems?limit=100&q=...`:** `colored composition`=`4` (colored operads, fertilitopes, reparametrizations), `composition poset`=`7` unrelated, `Drake`=`1` (Pauli words), `0512369`=`0`.
- **`hexagonmath.org/api/v1/works?q=...`:** `0/0/0/0/0` (closed `scout-4`'s `403` residual!).
- **`Zenodo`:** `0/0/0/0`.
- **`Figshare` (`POST`):** `0512369`=`0`, `37236/941`=`0`, `colored composition poset`=`0`, `m-colored composition`=`5` chemistry/biology noise.
- **`DataCite` (`curl -g -m 20`, incl. `state`):** `"10.37236/941"` `HTTP 0` (timeout); `"math/0512369"`=`0`, `"colored composition poset"`=`1` (self `10.48550/arxiv.math/0512369`, `findable`), `"m-colored composition"`=`1` (self `findable`).
- **`HAL` (`api.archives-ouvertes.fr`):** `"0512369"`=`1` (astronomy noise), `"37236/941"`=`0`, `"colored composition poset"`=`0`, `"m-colored composition"`=`0`.
- **`arXiv API`:** `mcol_comp`=`15` (top 10 astronomy/QCD/CV noise), `drake_mob`=`0`, `petersen_comp`=`1` (self `math/0512369v1`), `comp_mob`=`0`.
- **`GitHub Issues/PRs`:** `"37236/941"`=`1` (`apache/cloudstack/issues/4342` noise), `"0512369"`=`7` (top 5 unrelated PRs), `"colored composition poset"`=`0`.
- **`search_web` (`8` queries):** Checked `m-colored composition poset` + Möbius/CL-labeling/shellable/urn/block embedding, Drake–Petersen follow-ups, Sagan–Vatter (`math/0507485`, predates Drake–Petersen), McNamara–Sagan, Brignall/Jelínek/Clayworth/Jason Smith/Hultman/Hersh/Wachs, Munarini–Poneti–Rinaldi (`Matrix compositions`), and `1012.3892`/`1409.6454`/`1009.3341` (`0` prior resolutions found).

## 5. Disclosed Residuals
- `OpenAlex` (daily IP `HTTP 429`); `CrossRef` (`HTTP 429`, stopped immediately; `scout-4` earlier logged `refby=0`); `DataCite` `"10.37236/941"` (`HTTP 0` timeout); `arXiv [mcol_comp]` entries 11–15 and `GH ["0512369"]` entries 6–7 not individually printed; `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- Note: `TARGET.md` was NOT edited.
