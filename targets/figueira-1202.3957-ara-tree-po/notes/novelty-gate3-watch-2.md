# Gate 3 Novelty Audit — `figueira-1202.3957-ara-tree-po`

- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1`, `watch-4`, and `audit-4`; `watch-4` excluded)
- **UTC timestamp:** `2026-12-25T14:36:03Z` (evidence gathered `2026-12-25T14:35:46Z`–`2026-12-25T14:37Z`)
- **Verdict:** **PASS (with disclosed `OpenAlex` 54-citer re-check residual)**
  - Closed **3 of the 7 high-priority non-arXiv `OCv2` citing papers** via full-text `HAL` OA PDFs (`111` pp.) + `arXiv:2607.20183` (`17` pp.) = **`4` new OA PDFs / `128` pp. clean** (combined with Gate 2's `11` OA PDFs / `307` pp.: **`15` OA PDFs / `435` pp. scanned clean**), plus all 4 remaining high-priority DOIs verified distinct via `CR` abstract / `search_web`.
  - `OpenAlex` remained in daily quota cooldown (`Retry-After=50958` from `14:30Z`, ~`2026-12-26T04:40Z`), so `W2108987498` (`54` citers, noted checked in `TARGET.md` during authoring) was **not** re-queried here; `S2` returned `HTTP 429`.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `51,741` B, `534` URLs, **`0` hits** for target identifiers.
- **`tools/novelty_grep.py`:** `6` lines across `2/702` files (`0.13s`, truncated; unrelated Santiago/Diego Figueira entries in `arxiv-recent.md` and `oa-recheck-batchA-2026-12-21.md`: `MFCS'23`, `STACS'19`, `ICALP'18`, `FCT/Fund. Inf.'14`, `LMCS'13`).

## 2. Citation Graph & Newly Scanned OA PDFs (`4` PDFs, `128` pp. — ALL CLEAN)
- **`OpenAlex`:** Not queried (`HTTP 429 Retry-After=50958` observed at `14:30:42Z` on `tuczynski`, ~`04:40Z` reset).
- **`Semantic Scholar` (`ARXIV:1202.3957`):** `HTTP 429` (`Retry-After=None`) — stopped cleanly without retrying.
- **`Crossref` (`CR`):** `10.2168/lmcs-8(1:22)2012` `HTTP 200`, `is-referenced-by-count=19`; `10.48550/arXiv.1202.3957` `HTTP 404`.
- **`OpenCitations` (`OCv2`):** `lmcs-8(1:22)2012` `HTTP 200`, `n=28` (all 28 resolved in Gate 2); `arXiv.1202.3957` `HTTP 200`, `n=0`.

### 2a. Full-Text Swift `PDFKit` Scans (New vs. Gate 2)
Regex: `(tree-?like|kruskal|3\.24|open\s+question|1202\.3957|lower\s+semilinear|incomparab|lmcs.{0,10}8\(1|ARA\s*\(guess|partial\s+order.{0,25}data)`
1. **`hal-01686713` — Abriola, Figueira, Figueira (2017)**, *"Logics of Repeating Values on Data Trees and Branching Counter Systems"* (*FoSSaCS 2017*, `10.1007/978-3-662-54458-7_12`; `https://hal.science/hal-01686713/document`, `1,093,228` B, **`47` pp.**): `1` hit (p. 9, `MVASS` vs `EBVASS` incomparable). **Clean.**
2. **`hal-01670363` — Diego Figueira (2018)**, *"Satisfiability of XPath on Data Trees"* (`10.1145/3212019.3212021`; `https://hal.science/hal-01670363/document`, `658,782` B, **`16` pp.**): `6` hits (pp. 4, 6, 7 incomparable XPath fragments/subtrees; p. 14 bib `LMCS-8(1:22)2012`). **Clean.**
3. **`hal-01852475` — Baelde, Lick, Schmitz (2019)**, *"Decidable XPath Fragments in the Real World"* (*PODS 2019*, `10.1145/3294052.3319685`; `https://inria.hal.science/hal-01852475/document`, `1,273,421` B, **`31` pp.**): `3` hits (pp. 11–12 incomparable XPath fragments; p. 13 bib `[20]` `LMCS-8(1:22)2012`). **Clean.**
4. **`arXiv:2607.20183v1` (Jul. 2026)**, *"Basic Model Theory for Path Predicate Modal Logic"* (`303,796` B, **`17` pp.**): `1` hit (p. 2 `tree-like model property`). **Clean.**

### 2b. Remaining High-Priority Non-arXiv `OCv2` DOIs (Abstract / Metadata Verified Distinct)
- **`10.1145/2559945` — Tony Tan (2014)**, *"Extending two-variable logic on data trees with order on data values and its automata"* (*ACM TOCL* 15(1):8): `CR` abstract (`1,692` chars) confirms **linearly ordered** data domain (`ODTA`, 3-NExpTime). Distinct.
- **`10.1016/j.ic.2016.08.002` — Song & Wu (2016)**, *"On temporal logics with data variable quantifications: Decidability and complexity"* (*I&C* 251:104–139): no `HAL` OA PDF; distinct scope.
- **`10.1007/978-3-319-56841-6_6` — Chen, Song & Wu (2017)**, *"Formal Reasoning on Infinite Data Values: An Ongoing Quest"* (*SETSS 2016*, LNCS 10215): tutorial/survey; no `HAL` OA PDF.
- **`10.1007/978-3-032-13711-1_4` — Farzan & Kincaid (2026)**, *"The Beauty of Predicate Automata"* (*LNCS* 14765:54–74): web summary confirms predicate automata over $\Sigma \times \mathbb{N}$ (equality / parameterized concurrency), no `HAL` OA PDF.
- **Also checked titles via `CR`:** `10.1016/j.tcs.2022.04.055` (*Complexity results on register context-free grammars*), `10.1109/lics.2013.21` (*Model-Checking Parse Trees*).

## 3. Mandatory Registries, GitHub, arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1202.3957'`, `'lmcs-8(1:22)'`, `'Figueira'` | `rc=0` | `0` / `0` / `0`. |
| `hexagonmath.org` | `1202.3957`, `Figueira tree-like` | `200` | `0` / `0`. |
| `zenodo` | `"1202.3957"`, `"alternating register automata" "tree-like"` | `200` | `0` / `387` (top 5 checked: pipeline scheduling, foraging, botany, microchannels — unrelated). |
| `hal` | 10 queries covering all high-priority `OCv2` papers + `1202.3957` | `200` | Surfaced `hal-01686713`, `hal-01670363`, `hal-01852475` (all 3 PDFKit-scanned clean above); `0` for `song16`/`chen17`/`farzan26`/`senda22`/`1202.3957`. |
| `GitHub` repos & issues | `"1202.3957"`, `"tree-like partial order" "register automata"` | `200` | `0/0` / `0/0`. |
| `arXiv API` | `au:Figueira AND (register OR data OR order OR XPath OR Kruskal)` (`15`), `ara_po` (`0`) | `200` | Surfaced `2607.20183v1` (scanned clean above); `0` hits for `ara_po`. |
| `search_web` | 7 queries (the 7 high-priority DOIs, `ARA` + tree-like/partial order/Kruskal, `Figueira` + `Open question 3.24` / `1202.3957`, `register automata` + `Kruskal` 2012–2026, `Abriola–Figueira`, `Chen–Song–Wu`, `Farzan–Kincaid 2026`) | OK | Zero prior resolutions of Open question 3.24 found. |

*(Gate 2 also confirmed `LTS` `5/5` `0`, `FIG` `3/3` unrelated, `DC` `1202.3957=0` / 2 timeouts, `Palomar local 0`.)*

## 4. Disclosed Residuals
1. **`OpenAlex W2108987498` (`54` citers) not re-queried** (daily quota cooldown `Retry-After=50958` ~`2026-12-26T04:40Z`; `TARGET.md` records `54/54` checked during initial authoring) and **`S2` `HTTP 429`**.
2. **Unread closed full texts:** `Tan 2014` (`10.1145/2559945`, `CR` abstract checked), `Song–Wu 2016`, `Chen–Song–Wu 2017`, `Farzan–Kincaid 2026` (web summary checked), plus the 10 lower-priority `OCv2` DOIs listed in Gate 2.
3. **`DBLP` PoW:** not bypassed. No CAPTCHA, paywall, or `403`/`429` was bypassed.
