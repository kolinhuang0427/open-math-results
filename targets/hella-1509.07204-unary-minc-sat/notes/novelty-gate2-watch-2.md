# Gate 2 Novelty Review — `hella-1509.07204-unary-minc-sat`

- **Reviewer:** `watch-2` (independent of `scout-4` and `check-1`; **`watch-2` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T14:41:52Z` (evidence gathered `2026-12-25T14:40:54Z`–`2026-12-25T14:43Z`)
- **Verdict:** **PASS**
- **Target:** Lauri Hella and Johanna Stumpf, *"The expressive power of modal logic with inclusion atoms"*, *GandALF 2015*, *EPTCS* **193**, pp. 129–143 (`doi:10.4204/EPTCS.193.10`, `arXiv:1509.07204v1`, `CC-BY`; no paywalled journal extension), Section 6 (*Concluding remarks*, pp. 142–143).
- **Target Claim:** Satisfiability (nonempty-team and pointed-team, general and finite Kripke models) of `MINC_1` (unary inclusion atoms over `ML`) and `ML(▽)` under lax semantics — and as a corollary `MINC_1` / `ML(▽)` under strict semantics — is **`PSPACE`-complete** (linear translation $\tau : \mathrm{MINC}_1 \to \mathrm{ML}(\triangledown)$ + $O(|\theta|^2)$-space `NPSPACE` tree-witness algorithm).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `20` lines across `15/702` files (`0.22s`), all unrelated except **`watch/snapshots/watch-4/oa-recheck-2026-12-22-B.md:33`** noting **Anttila (2025) PhD thesis** *"Not nothing: Nonemptiness in team semantics"* (`hdl.handle.net/11245.1/2fe80942-...`, flagged prominently for Gate 3 below).

## 2. Citation Graph & Full-Text OA PDF Scans (`6` PDFs, `210` pp. — ALL CLEAN)
- **`OpenAlex`:** Not queried (`HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`).
- **`Semantic Scholar` (`DOI:10.4204/EPTCS.193.10`):** `HTTP 200`, `citationCount=33`, **`33/33` returned**.
- **`Crossref` (`CR`):** `10.4204/EPTCS.193.10` `HTTP 200`, `is-referenced-by-count=8`; `10.48550/arXiv.1509.07204` `HTTP 404`.
- **`OpenCitations` (`OCv2`):** `EPTCS.193.10` `HTTP 200`, **`n=12`** (all 11 non-`exz008` entries overlap `S2 33/33`; `10.1093/logcom/exz008` verified as journal version of `arXiv:1609.06951`, scanned below!); `arXiv.1509.07204` `HTTP 200`, `n=0`.

### Full-Text Swift `PDFKit` Scans (All `6` Highest-Risk `S2` Citers)
Regex: `(PSPACE|satisfiabilit.{0,20}complex|MINC.?1|unary\s+inclusion|1509\.07204|EPTCS\.193|hella.{0,12}stumpf|non-?emptiness\s+operator|ML\s*\(▽\)|\b▽\b)`
1. **`arXiv:2312.02285` — Anttila, Häggblom, Yang (2023/2025)** (*AML* `10.1007/s00153-024-00957-y`, `499,923` B, **`38` pp.**): `3` hits (p. 3 expressive completeness background, p. 36 bib `[17]`). **Clean.**
2. **`arXiv:2305.11777` — Aloni, Anttila, Yang (2023/2024)** (*NDJFL* `10.1215/00294527-2024-0027`, `630,998` B, **`46` pp.**): `1` hit (p. 43 bib `[25]`). **Clean.**
3. **`arXiv:2503.21850` — Anttila, Knudstorp (2025)** (*Convex Team Logics*, `540,965` B, **`41` pp.**): `1` hit (p. 38 bib `[35]`). **Clean.**
4. **`arXiv:2603.05501` — Matilda Häggblom (2026)** (*Capturing dual team properties with inclusion atoms*, `438,807` B, **`21` pp.**): `1` hit (p. 21 bib `[4]`). **Clean.**
5. **`arXiv:1709.05253` — Martin Lück (2017/2019)** (*LMCS* 15(2:2), `790,278` B, **`45` pp.**): `2` hits (pp. 3, 36 classical `ML` PSPACE-hardness `[Lad77]`). **Clean.**
6. **`arXiv:1609.06951` — Hella, Kuusisto, Meier, Virtema (2016/2017)** (*MFCS 2017*, `312,124` B, **`19` pp.**): `15` hits (complexity tables for full `MINC` EXP/coNEXP-h and `ML` PSPACE, QBF, bib `[18]`). **Clean.**

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1509.07204'`, `'EPTCS.193.10'`, `'Stumpf'`, `'MINC_1'` | `rc=0` | `0` / `0` / `0` / `0`. |
| `lefttosolve.com` (`?q=`) | `1509.07204`, `stumpf`, `modal inclusion logic` | `200` | `stumpf`: `0`; others fuzzy (`18`/`2413`, top 5 checked unrelated). |
| `hexagonmath.org` | `1509.07204`, `Stumpf Hella`, `unary inclusion modal` | `200` | `0` / `0` / `0`. |
| `zenodo` | `"1509.07204"`, `"EPTCS.193.10"`, `"unary inclusion" "modal"` | `200` | `0` / `0` / `13240` (unquoted broad). |
| `figshare` | `"1509.07204"`, `"unary inclusion" "modal"` | `200` | `5` fuzzy / `0`. |
| `datacite` | `"1509.07204"`, `"EPTCS.193.10"` | `-1`/`-1` | Both timed out. |
| `hal` | `"1509.07204"`, `"Hella" "Stumpf"` | `200` | `0` / `0`. |
| `GitHub` repos & issues | `"1509.07204"`, `"EPTCS.193.10"`, `"MINC_1" "PSPACE"` | `200` | `0/0` / `0/0` / `0/0`. |
| `arXiv API` | `minc_unary`, `nonempt_modal`, `hella_stumpf` | `200` | `0` / `5` (unrelated) / `1` (`1509.07204v1`, still `v1`). |
| `search_web` | 8 queries (`MINC1`/unary inclusion + PSPACE, nonemptiness/BSML + modal + PSPACE, Hella–Stumpf 2016–2026, Häggblom/Anttila/Yang/Lück, BSML satisfiability, `Axiomatizing Modal Inclusion Logic`, `Rönnholm 2018`, `Lück 2020`, `Anttila 2025`, `10.1093/logcom/exz008`) | OK | Zero prior `PSPACE`-completeness proofs for `MINC_1` or `ML(▽)` satisfiability found. |

## 4. Disclosed Residuals (HIGH-PRIORITY for Gate 3)
1. **Unscanned theses & recent papers (must download/PDFKit-scan in Gate 3):**
   - **Aleksi Anttila (2025) PhD thesis**, *"Not nothing: Nonemptiness in team semantics"* (UvA ILLC, `hdl.handle.net/11245.1/2fe80942-...`, flagged from `watch-4` snapshot; web summary cites propositional `PL(NE)` NP/coNP/P complexity via Anttila–Kontinen–Yang, check modal chapters in full!).
   - **Raine Rönnholm (2018) PhD thesis**, *"Arity Fragments of Logics with Team Semantics"* (Tampere, *Acta Electronica Universitatis Tamperensis* 1955).
   - **Martin Lück (2020) PhD thesis**, *"Team logic: axioms, expressiveness, complexity"* (`doi:10.15488/9376`).
   - Remaining `S2` OA citers not yet PDFKit-scanned (e.g., `1903.02344`, `1608.04301`, `1606.05140`, `1810.05395`, `2503.20647`, `2512.15680`, `2410.08413`, `2304.03354`, `2105.14887`, `2008.10324`, `1606.03984`).
2. **`OpenAlex` daily cooldown** (`Retry-After=50958` ~`2026-12-26T04:40Z`), **`DataCite` timeouts**, **`DBLP` PoW**.
3. **Minor G1 nits (`#2816`):** `PROOF.md:54` `4|θ|` vs `5|θ|`, `TARGET.md` nested `vor_url`/`license` & `Step-0` heading, `verify.py` docstring `Six` vs `7/7` & `AugAssign`/`Pow` audit.
4. **Independence:** `watch-2` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
