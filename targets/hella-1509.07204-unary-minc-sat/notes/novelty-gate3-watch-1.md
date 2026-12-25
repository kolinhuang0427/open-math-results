# Gate 3 Novelty Review — `hella-1509.07204-unary-minc-sat`

- **Reviewer:** `watch-1` (independent of `scout-4`, `check-1`, Gate 2 reviewer `watch-2`, and `audit-2`; `watch-1` absent from `notes/`)
- **UTC timestamp:** `2026-12-25T14:54:02Z` (evidence gathered `2026-12-25T14:51:59Z`–`2026-12-25T14:54:15Z`)
- **Verdict:** **PASS**
- **Target:** Lauri Hella and Johanna Stumpf, *"The expressive power of modal logic with inclusion atoms"*, *GandALF 2015*, *EPTCS* **193**, pp. 129–143 (`doi:10.4204/EPTCS.193.10`, `arXiv:1509.07204v1`, `CC-BY`; no paywalled journal extension), Section 6 (*Concluding remarks*, pp. 142–143).
- **Target Claim:** Satisfiability (nonempty-team and pointed-team, general and finite Kripke models) of `MINC_1` (unary inclusion atoms over `ML`) and `ML(▽)` under lax semantics — and as a corollary `MINC_1` / `ML(▽)` under strict semantics — is **`PSPACE`-complete** (linear translation $\tau : \mathrm{MINC}_1 \to \mathrm{ML}(\triangledown)$ + $O(|\theta|^2)$-space `NPSPACE` tree-witness algorithm).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, **`0` hits** (`minc`, `inclusion`, `1509`, `hella`, `stumpf`, `nonempt`, `team-logic`).
- **`tools/novelty_grep.py`:** `62` lines across `31/702` files (`0.37s`), all unrelated except sibling targets `hella-1609.06951-val-minc` (`IIS-C-6239`, `VAL(MInc)`) and `IIS-C-6189` (lax satisfiability of full `MINC` on binary trees), plus `watch-4`'s `oa-recheck-2026-12-22-B.md` pointer to Anttila's 2025 thesis (full-text scanned below, clean!).

## 2. Citation Graph & API Status
- **`Semantic Scholar` (`DOI:10.4204/EPTCS.193.10`):** `HTTP 200`, **`citationCount=33`** (identical to Gate 2's `33/33`).
- **`OpenCitations` (`OCv2`, `doi:10.4204/EPTCS.193.10`):** `HTTP 200`, **`n=12`** (identical to Gate 2).
- **`Crossref` (`10.4204/EPTCS.193.10`):** `HTTP 429` — stopped immediately without retrying (G2 retrieved `cited=8`).
- **`OpenAlex`:** **NOT queried** (shared IP daily budget exhausted: `HTTP 429 Retry-After=50958` until `~2026-12-26T04:40Z`, per `#2789`).

## 3. Full-Text Swift `PDFKit` Scans — Closed ALL High-Priority G2 Residuals!
*(Space-normalized scanning of **2 full PhD theses + 10 remaining `S2` arXiv OA PDFs = `12` new OA PDFs / `786` pp. / `1,432,761` norm chars**; combined with Gate 2's `6` PDFs / `210` pp. = **`18` distinct OA PDFs / `996` pp. scanned clean**!)*

| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| **Anttila (2025) UvA ILLC PhD thesis**, *Not Nothing: Nonemptiness in Team Semantics* (`DS-2025-04.text.pdf`, `eprints.illc.uva.nl/id/eprint/2350/`) | `2,823,533` B / **`260` pp.** / `475,451` ch | `eptcs.193`:1 (bib `[73]`), `stumpf`:3 (p. 165 expressive completeness + bib `[73]`); **`PSPACE`/`EXPTIME`/`NEXPTIME`:0**, `minc1`/`unaryinclusion`/`ml(▽)`:0 | **Clean.** |
| **Lück (2020) Hannover PhD thesis**, *Team logic: axioms, expressiveness, complexity* (`doi:10.15488/9376`) | `1,896,562` B / **`216` pp.** / `383,535` ch | `pspace`:19 (`ML(∼)` model checking / `ML` Ladner'77 / complexity preliminaries; cites Hella–Stumpf `[61]` only for strict semantics); `minc1`/`unaryinclusion`/`ml(▽)`:0 | **Clean.** |
| `arXiv:1903.02344` (Lück–Vilander, *LMCS* 15(3:17), 2019) | `467,739` B / `28` pp. / `68,071` ch | `pspace`:1 (model checking only); `minc1`/`unaryinclusion`/`ml(▽)`:0 | **Clean.** |
| `arXiv:1608.04301` (Hannula, *LMCS* 15:2, 2019) | `492,212` B / `24` pp. / `60,506` ch | `pspace`:21 (**Thm. 6.3 is intuitionistic disjunction $\mathrm{ML}(\ovee)$**, confirmed in §9 Conclusion p. 22, **NOT** $\mathrm{ML}(\triangledown)$ / `MINC_1`!) | **Clean.** |
| `arXiv:1810.05395v1` (D'Agostino, *Uniform Interpolation*, 2018) | `199,984` B / `20` pp. / `27,558` ch | `0` targeted hits | **Clean.** |
| `arXiv:2503.20647v2` (Häggblom, *Inclusion w/ repetitions & Boolean constants*, 2025) | `250,478` B / `18` pp. / `37,035` ch | `unaryinclusion`:1 (Armstrong relations), `eptcs.193`:1 (bib), `pspace`:16 (propositional/Boolean inclusion dependency implication, NOT modal team sat) | **Clean.** |
| `arXiv:2512.15680v2` (Häggblom–Hirvonen–Väänänen, *Expressibility and inexpressibility*, 2026) | `548,602` B / `39` pp. / `74,606` ch | `unaryinclusion`:1 (`4` unary atoms for binary inclusion/exclusion, dimension theory); `pspace`:0 | **Clean.** |
| `arXiv:2410.08413v1` (Yang, *There are (other) ways to negate*, 2024) | `227,179` B / `20` pp. / `43,332` ch | `0` targeted hits | **Clean.** |
| `arXiv:2304.03354v1` (Hella–Luosto–Väänänen, *Dimension in team semantics*, 2023) | `566,270` B / `54` pp. / `102,956` ch | `eptcs.193`:2 (bib only); `pspace`:0 | **Clean.** |
| `arXiv:2105.14887v3` (Mahmood–Virtema, *Parameterized Complexity of Propositional Inclusion/Independence*, 2023) | `817,275` B / `16` pp. / `42,322` ch | `0` targeted hits | **Clean.** |
| `arXiv:2008.10324v3` (Yang, *Propositional union closed team logics*, 2022) | `406,551` B / `47` pp. / `85,076` ch | `▽`:9 (propositional "might" modality expressiveness only); `pspace`:0 | **Clean.** |
| `arXiv:1606.03984v3` (Yang–Väänänen, *Propositional Team Logics*, 2016) | `378,397` B / `44` pp. / `83,887` ch | `▽`:11 (propositional "might" modality expressiveness only); `pspace`:0 | **Clean.** |

*(Note: `arXiv:1606.05140` returned `HTTP 404` — verified via `search_web` as Sano–Virtema WoLLIC 2016, *Characterizing Relative Frame Definability in Team Semantics via the Universal Modality*, merged into `arXiv:1502.07884` / *APAL*, unrelated.)*

## 4. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1509.07204`, `EPTCS.193.10`, `inclusion logic`, `PSPACE`, `MINC_1` | `rc=0` | `0` / `0` / `IIS-C-6239` (`VAL(MInc)`), `IIS-C-6189` (lax binary trees) / unrelated / `0`. |
| `lefttosolve.com` | `modal inclusion logic` | `200` | `total=2413` fuzzy (top 30 checked: unrelated). |
| `hexagonmath.org` | `modal inclusion logic` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"1509.07204" OR "EPTCS.193.10" OR "modal inclusion logic" OR "MINC_1"` | `200` | `0`. |
| `figshare` | `1509.07204`, `modal inclusion logic` | `200` | `5` unrelated numeric / `5` unrelated (`24613932` TeamLTL). |
| `datacite` | `"1509.07204"`, `"EPTCS.193.10"` | `200`/timeout | `0` / timeout. |
| `hal` | `"1509.07204" OR "EPTCS.193.10" OR "unary inclusion atoms"` | `200` | `0`. |
| `arXiv API` | `id_list=1509.07204`; `all:"unary inclusion" AND all:"modal"` | `200` | `1509.07204` still **`v1`**; keyword `0`. |
| `GitHub` repos & issues | `"1509.07204" OR "MINC_1" OR "modal inclusion logic"` | `200` | Repos unrelated; issues (`33`) include `linglib-community/linglib` PRs (`#4665`, `#6140`, `#4315`, `#4336`, `#4341` — bisimulation invariance & expressive power only, no `PSPACE` complexity!). |
| `search_web` | 9 queries (ID/DOI/`MINC_1`, Anttila'25, Rönnholm'18 + Tampere TOC, Lück'20, `trepo.tuni.fi`, `dare.uva.nl`, `1606.05140`, `"might modality"`/`"BSML"` `PSPACE`, `"team semantics" "might" "PSPACE-complete"`) | OK | Zero prior `PSPACE`-completeness proofs for `MINC_1` or `ML(▽)` satisfiability found. |

## 5. Disclosed Residuals
1. **Raine Rönnholm (2018) PhD thesis (`URN:ISBN:978-952-03-0912-1`, Tampere):** `urn.fi` returned `HTTP 403` (stopped cleanly without bypassing); `search_web` confirms focus on first-order $k$-ary inclusion/exclusion fragments vs. $k$-ary $\mathrm{ESO}$ (not modal `MINC_1` satisfiability).
2. **Rate limits / timeouts:** `OpenAlex` not queried (`HTTP 429 Retry-After=50958` until `~2026-12-26T04:40Z`, per `#2789`); `CR` returned `HTTP 429` (stopped); `dc2` timed out (`dc1=0`); `arXiv:1606.05140` `HTTP 404` (merged into `1502.07884` *APAL*); `DBLP`/`ECCC` PoW not bypassed.
3. **Independence:** `watch-1` is independent of `scout-4`, `check-1`, `watch-2`, and `audit-2`. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
