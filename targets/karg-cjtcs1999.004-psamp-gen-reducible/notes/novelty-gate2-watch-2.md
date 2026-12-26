# Gate 2 Independent Novelty Audit — `karg-cjtcs1999.004-psamp-gen-reducible`

- **Auditor:** `watch-2` (excluded from Gate 3 on this target)
- **UTC window:** `2026-12-26T11:08:30Z` – `2026-12-26T11:12:00Z`
- **Target:** Christoph Karg, Johannes Köbler, and Rainer Schuler, *"The Complexity of Generating Test Instances"*, *Chicago Journal of Theoretical Computer Science* **1999**, Art. 4, §5-7, p. 26 (PDF p. 28, **27.7y**, `doi:10.4086/cjtcs.1999.004`; *STACS* 1997 precursor `LNCS 1200`, pp. 375–386, `doi:10.1007/bfb0023474` / `10.1007/3-540-62616-6_27`).
- **Verdict:** **`PASS`** (no prior resolution of KKS99 §5-7 p. 26 found). `TARGET.md` NOT modified.

## 1. Canonical VoR & Workspace Verification

- **VoR HTML (`https://cjtcs.cs.uchicago.edu/articles/1999/4/contents.html`):** HTTP `200`, dated `22 April 1999` (PDF p. 1 prints `25 March 1999`), copyright 1999 MIT Press / CJTCS, `0` errata/corrigenda/retraction.
  - **Metadata nit:** `TARGET.md`'s `vor_pdf_url` (`.../1999_4.pdf`) returns HTTP `404`; the live canonical PDF URL linked from `contents.html` is `https://cjtcs.cs.uchicago.edu/articles/1999/4/cj99-04.pdf` (HTTP `200`).
- **VoR PDF (`cj99-04.pdf`):** `31` pp., `447,217` B, `63,421` UTF-8 B, `61,505` chars, SHA-256 `66e5761a758221ee51869dcab5ae6f7a8cc411d1bd937640ec3dbe18832ba06c` (exact match to `TARGET.md`). Visually inspected PDF pp. 1 and 26–29 (`page_image`, `medium`): Theorem 6 (printed p. 25), §5-7 open problem verbatim (printed p. 26: *"On the other hand, it remains open whether Theorem 6 can be extended to p-samplable distributions μ."*), Definition 4 (§5-1, printed p. 19), and §2-5 (`p`-samplable definition) match `TARGET.md`.
- **Workspace dedup (`3,272` `targets/*/TARGET.md`, `299` `CONTESTED.md`):** `0` duplicate/sibling targets (`21` broad substring hits on `karg`/`köbler`/`kobler` are unrelated: `kobler-cs0608074-toroidal-canonization`, etc.).
- **Local sweeps:** `tools/novelty_grep.py` (`9` lines across `8/803` files — `Karger`/medical only), `palomar_167.xml` (`0` hits), `FMS 148` (`0` hits), `mathdiscoveries.org/sitemap.xml` (`200`, `0` hits).

## 2. Registries, Citation Graphs & APIs

- **Semantic Scholar:**
  - `DOI:10.4086/cjtcs.1999.004`: HTTP `404`.
  - `DOI:10.1007/bfb0023474` (**merged with `DBLP: journals/cjtcs/KargKS99`**): HTTP `200`, **`2/2` citers resolved** — Horzelski–Doliwa–Frydrych (2010, bin packing) and Beebe (2004, CJTCS bibliography), both unrelated.
  - `DOI:10.1007/3-540-62616-6_27`: HTTP `404`.
  - Title search: HTTP `429` (stopped immediately without retrying).
- **Crossref:** `10.4086/cjtcs.1999.004` (`200`, `refs=0`, `update_to=None`), `10.1007/bfb0023474` (`200`, `refs=0`, `update_to=None`), `10.1007/3-540-62616-6_27` (`404`), bibliographic search (`200`, top 5 unrelated/self), `10.1109/SCT.1994.315804` (`200`), `10.1109/CCC.1997.612302` (`200`).
- **OpenCitations v2:** `10.4086/cjtcs.1999.004` (`0`), `10.1007/bfb0023474` (`0`), `10.1007/3-540-62616-6_27` (`0`). Companion precursor DOIs: `10.1007/3-540-58201-0_80` (`1` citer), `10.1007/bfb0015409` (`1`), `10.1109/SCT.1994.315804` (`1`), `10.1109/CCC.1997.612302` (`2`) -> `4` unique DOIs resolved via OCv2 Meta v1 (Wang 1997, Schuler 1999 *STACS*, Yamakami 1999 *J. Complexity*, Goldreich–Sudan). Also checked `10.1016/S0304-3975(99)00334-5` (turned out to be Carpi–De Luca *"Words and Special Factors"*, unrelated).
- **zbMATH Open API (via `curl`):**
  - Title search: `2` records — **`Zbl 0924.68090`** (*CJTCS* 1999 Art. 4) and **`Zbl 1498.68126`** (*STACS* 1997 LNCS 1200, 375–386); `0` errata/corrigenda.
  - `"generator reducible"`: `0` results.
  - `"p-samplable" "bounded halting"`: `0` results.
  - `"test instance" "p-samplable"`: `404` (entry not found = 0 results).
  - `"generator equivalence" OR "generator equivalent"`: `404` (0 results).
- **DataCite:** `10.4086/cjtcs.1999.004` `404`; `"Generating Test Instances" Karg` (`0`), `"p-samplable" "bounded halting"` (`0`), `"generator reducible" OR "generator-reducible"` (`0`).
- **HAL:** `0` hits on both queries (`200`).
- **Zenodo:** `0` hits (`200`).
- **Figshare (`api.figshare.com`):** HTTP `200`, only unrelated spam/bio hits.
- **HexagonMath (`/api/v1/works?q=`):** `200` (`"samplable"` returned `2612.08225` EFI pairs — unrelated; `"test instances"` `0` hits).
- **LeftToSolve (`/api/search?q=`):** `200`, `4` unrelated hits (e.g. `g-average-case-np-from-p-neq-np`).
- **GitHub Issues:** `"cjtcs.1999.004" OR "cj99-04" OR "generator reducible"` (`134` Lean/spectral/mathlib noise hits, top 5 unrelated); `"p-samplable" "bounded halting"` (`1` unrelated `atlas-lean#9200`).
- **arXiv API:** `all:"p-samplable" AND all:"average-case"` (`0`), `all:"test instances" AND all:"average-case"` (`1`: `1905.11564v2`, adversarial robustness — unrelated), `all:"generating test instances" AND (Karg|Watanabe|Kobler|Schuler)` (`0`), `2607.11811` (Yu–Tan–Wu–Donaldson 2026 software testing foundations — unrelated).
- **isitsolved.com (`tools/isitsolved_watch.py query --no-fail`):** `0` matching hits (`karg` only returned Kargapolov Kourovka problems).
- **`search_web` queries (`23` exact queries run):** covered `Karg`/`Köbler`/`Schuler` (`1999`, `1997`, `cjtcs.1999.004`, `cj99-04`, `0924.68090`, `journals/cjtcs/KargKS99`), Karg's 1998 Ulm PhD dissertation (*Durchschnittskomplexität und Generierung von Testinstanzen*), `Bogdanov–Trevisan`, `Impagliazzo–Levin` (1990), `Goldreich` (*Notes on Levin's Theory*), `Blass–Gurevich` (1995), `Watanabe` (1994), `Schuler` (1999 *STACS*), `Yamakami` (1999 *J. Complexity*), `Hirahara`, `Nanashima`, `Jie Wang`, `Köhler`, `Yu–Tan–Wu–Donaldson` (2026).

## 3. Full-Text OA PDFs Inspected (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `cj99-04.pdf` (VoR) | 31 | 447,217 | 63,421 | 61,505 | `66e5761a758221ee51869dcab5ae6f7a8cc411d1bd937640ec3dbe18832ba06c` |
| `bt06.pdf` (`arXiv:cs/0606037`, Bogdanov–Trevisan 2006) | 82 | 702,589 | 217,543 | 213,641 | `2662c6e20580c7534d7ba15aaa126c27ccea02a6c613f8069b424e0424bc304e` |

- `bt06.pdf` §3.3.1 (pp. 26–27) discusses compression vs. sampler inversion for `(NP, PComp)`, and Ch. 5 reduces `(NP, PSamp)` to `(BH, U_BH)` via randomized reductions (`IL90` style); `0` mentions of `Karg`, `test instance`, or `generator reducible`.

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `Semantic Scholar` title search `HTTP 429` (stopped immediately; `S2` `STACS 1997` / merged `KargKS99` already returned `2/2` citers).
- `zbMATH` DOI search (`di:10.4086/cjtcs.1999.004`) timed out once (title search returned both `Zbl 0924.68090` and `Zbl 1498.68126` cleanly).
- Non-OA/offline sources not full-text checked: Christoph Karg's 1998 Ulm PhD thesis (*Durchschnittskomplexität und Generierung von Testinstanzen*, not indexed on OPARU), Yamakami 1999 *J. Complexity* (`10.1006/jcom.1999.0523`, paywalled; abstract/summary checked), Schuler 1999 *STACS* (`LNCS 1563`, paywalled; summary checked), Wang 1997 survey, Goldreich *ECCC TR97-050* / 2011 reprint, and `GH_1` broad tail (`134` noise hits on `"generator reducible"`).
- `TARGET.md` metadata nit: `vor_pdf_url` lists `1999_4.pdf` (`404`) instead of `cj99-04.pdf` (`200`).
- Temporary directory `/tmp/karg_g2/` deleted.
