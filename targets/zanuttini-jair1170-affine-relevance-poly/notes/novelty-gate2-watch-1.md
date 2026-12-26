# Gate 2 Novelty Check — `zanuttini-jair1170-affine-relevance-poly`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T01:33:13Z` – `2026-12-26T01:36:01Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit deciding relevance for Zanuttini 2003 Proposition 2 affine propositional abduction; **`arXiv:2507.14962v1` [Schmidt–Maizia–Lagerkvist–Fichte, *TPLP* 2025] explicitly states on p. 3 that Zanuttini's 2003 relevance question, repeated by Nordh & Zanuttini 2008, *"still remains unanswered"***; `CrossRef`/`S2` `429`s and gated `hal-00995230` disclosed as residuals for Gate 3)
- **Target:** Bruno Zanuttini, *New Polynomial Classes for Logic-Based Abduction*, *JAIR* **19** (2003), pp. 1–10 (`doi:10.1613/jair.1170`, `jair:10334`, `Zbl 1026.68122`, `arXiv:1106.5263v1`), Proposition 2 (p. 6) and Section 7 (p. 8).

## 1. Primary VoR Verification

- **`https://www.jair.org/index.php/jair/article/view/10334`:** `HTTP 200`, `20,323` B, `errat_kw=[]`.
- **VoR PDF (`download/10334/24699`):** `HTTP 200`, `158,690` B, SHA-256 `140698431f38f085e935b7f309462db6985065855361d2f488c71f7fb42a27b5` (matches `scout-4` & `check-1`), `PDFKit` extracted `10` pp. (`27,178` chars). Directly confirmed Proposition 2 (p. 6) and Section 7 (*"Contrastingly, we do not know of any such relation for relevance, and the study of this problem would also be of great interest"*, p. 8), plus acknowledgment of preliminary French *JNPC'02* version (no paywalled journal extension).

## 2. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `ti:New polynomial classes for logic-based abduction` -> `200`, `1` hit: **`id=2000816` (`Zbl 1026.68122`, 2003)**, summary only, links `arXiv:1106.5263`, no erratum/follow-up note.
  - `ti:abduction AND relevance` -> `200`, `2` hits: `id=5045631` (`Zbl 1101.03003`, 2006, Gabbay–Nossum–Woods, *Context-dependent abduction and relevance*, `10.1007/s10992-005-9002-y`, philosophical logic — license-redacted review, confirmed unrelated via `search_web`) and `id=820415` (`Zbl 0960.68666`, 1994, pre-dates Zanuttini 2003).
  - `au:Zanuttini AND abduction`, `ti:abduction AND affine`, `ti:faceted AND explanations AND abduction`, `au:Zanuttini AND relevance` -> `HTTP 404` (`No results found`).
  - `/v1/document/5029589` (`Zbl 1111.68045`, Creignou & Zanuttini 2006, `10.1137/S0097539704446311`) -> `200`, summary only; `/v1/document/5580284` (`Zbl 1183.68600`, Nordh & Zanuttini 2008, `10.1016/j.artint.2008.02.001`, `hal-00995230`) -> `200` on retry, license-redacted summary.
- **`CrossRef`:** `10.1613/jair.1170` -> `HTTP 429` (stopped immediately; `scout-4` previously checked `7/7` CR DOIs).
- **`OpenCitations v2`:**
  - `doi:10.1613/jair.1170` -> `HTTP 200`, `8` citers (exact same `8` as `scout-4`: `2` OA preprints full-text scanned below — `10.1017/s1471068425100215` via `arXiv:2507.14962v1` and `arXiv:0912.3134v4`; remaining `6` are `10.1007/978-981-96-3304-3_24` [accounting], `10.1007/978-3-540-45220-1_18` [Eiter–Makino 2003 Horn], `10.1007/s10458-008-9040-2` [Boolean games], `10.1016/j.artint.2014.07.004` [disjunctive closures], `10.1007/978-3-540-39644-4_1` [Eiter–Makino 2003 dualization], `10.1145/1284320.1284323` [Eiter–Makino 2007 Horn]).
  - `doi:10.48550/arXiv.1106.5263` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:** `DOI:10.1613/jair.1170` -> `HTTP 429` (stopped immediately — retry full `31` citers at Gate 3 once `S2` cools down).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'jair\.1170\|10334\|1106\.5263\|Zanuttini\|New Polynomial Classes for Logic-Based Abduction\|affine.{0,20}relevance'` | `3` lines across `2/757` files (all `cslib` commit SHA `...10334` substring noise) |
| `tools/isitsolved_watch.py query --no-fail` | `jair.1170`, `1106.5263`, `Zanuttini`, `affine abduction`, `relevance abducible` | `0 / 0 / 0 / 2 (IIS-C-2776 & IIS-C-2783, positive-literal affine abduction, distinct) / 0` |
| `mathdiscoveries.org/sitemap.xml` | `zanuttini\|1170\|10334\|1106\.5263\|abduct\|abducib\|faceted` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_158.xml`) | `jair.1170`, `10334`, `1106.5263`, `zanuttini`, `abduction`, `abducible`, `faceted` | `428,684` B, `0` across all `7` terms |
| `arXiv API` | `id_list=1106.5263,0912.3134,2507.14962`, `all:"Zanuttini" AND all:relevance AND all:abduction`, `all:"affine" AND all:"abduction" AND all:"relevance"`, `all:"jair.1170"`, `all:"1106.5263"` | All `5/5` `HTTP 200`: `3 (self + 0912.3134v4 + 2507.14962v1) / 0 / 0 / 0 / 0` |
| `lefttosolve.com/api/problems?q=...&limit=100` | `jair.1170`, `1106.5263`, `Zanuttini`, `abduction` | All `4/4` `HTTP 200`, `24/24 (0) / 23/23 (0) / 0 / 0` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `jair.1170`, `1106.5263`, `Zanuttini`, `abduction` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Zenodo` (quoted / AND) | `"jair.1170"`, `"1106.5263"`, `"Zanuttini" AND "abduction"`, `"affine" AND "abduction" AND "relevance"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` (`POST`) | `jair.1170`, `1106.5263`, `Zanuttini abduction`, `affine abduction relevance` | All `4/4` `HTTP 200`, `5 (noise) / 5 (noise) / 0 / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.1613/jair.1170"`, `"1106.5263"`, `"New Polynomial Classes for Logic-Based Abduction"` | All `3/3` `HTTP 200`, `1 (10.48550/arxiv.1106.5263 self) / 0 / 1 (self)` |
| `HAL` API (`curl -g -m 20`) | `"jair.1170"`, `"1106.5263"`, `"hal-00995230"`, `"Zanuttini" "abduction" "relevance"` | All `4/4` `HTTP 200`, `0 / 0 / 1 (hal-00995230 Nordh–Zanuttini 2008) / 1 (hal-01196691 Horn formulas, unrelated)` |
| `GitHub Issues` (`curl -g -m 15`) | `"jair.1170"`, `"1106.5263"`, `"Zanuttini" "abduction"`, `"affine" "abduction" "relevance"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 15 (all 15 inspected — unrelated: sens/pnp/invargent/arxiv_daily/etc.)` |

## 4. `PDFKit` Full-Text Citer Scans (`2` OA `OCv2` preprints, `33` pp., `112,683` UTF-8 B, `108,736` chars)

| File | Pages | UTF-8 Bytes | Python chars | Hits (`zanuttini / affine / relevance / unanswered / prop. 2`) |
|---|---:|---:|---:|---|
| `arxiv_2507.14962.pdf` (Schmidt–Maizia–Lagerkvist–Fichte, *TPLP* 2025 `10.1017/s1471068425100215`) | 24 | 69,206 | 67,009 | `20 / 31 / 24 / 1 / 0` — clean; p. 3 explicitly notes Zanuttini (2003) relevance question *"still remains unanswered"*; positive-literal/conjunctive-query model (`IL2` NP-c, not Prop. 2) |
| `arxiv_0912.3134.pdf` (`v4`, 2010, *Complexity of Propositional Abduction for Restricted Sets of Boolean Functions*) | 9 | 43,477 | 41,727 | `10 / 3 / 0 / 0 / 0` — clean (Boolean clone classification, zero relevance) |
| **Total (`2` OA PDFs)** | **33** | **112,683** | **108,736** | **Both clean** |

## 5. Web Searches (`6` queries)

All `6` queries returned zero prior-art solutions to Zanuttini 2003 Prop. 2 relevance:
1. `"Zanuttini" "relevance" "abducible" "affine"`
2. `"Local-to-Global Consistency Implies Tractability of Abduction" "affine" OR "relevance" OR "Zanuttini"` (Wrona *AAAI 2014* — $\omega$-categorical relational structures, uses Zanuttini Prop. 1 only)
3. `"Choosing What to Observe: Higher-Order Obstructions in Horn Abduction" OR "260" "Zanuttini" "relevance"` (Yukun Yang 2026 — Horn abduction observation sufficiency, unrelated)
4. `"New Polynomial Classes for Logic-Based Abduction" "relevance" "polynomial" OR "NP-complete" OR "coNP"`
5. `"Context-dependent abduction and relevance" "10.1007/s10992-005-9002-y"` (Gabbay–Nossum–Woods 2006, philosophical logic — unrelated)
6. `"What Makes Propositional Abduction Tractable" "Nordh" "Zanuttini" "affine" "relevance"` (Post's lattice `ABD(Γ)`, not Prop. 2 relevance)

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); **`CrossRef` `429`** (stopped); **`Semantic Scholar` `DOI:10.1613/jair.1170` `429`** (stopped — **retry all `31` `S2` citers at Gate 3** plus `ARXIV:1106.5263`).
2. **Unscanned closed/gated citers:** `hal-00995230` (Nordh & Zanuttini 2008 *AIJ*, Anubis PoW at `hal.science` — note `2507.14962` confirms it repeats Zanuttini's open question), `Creignou & Zanuttini 2006` (`10.1137/S0097539704446311`), `Wrona 2014` (`AAAI`, checked via snippet), `6` non-OA/unrelated `OCv2` DOIs (`Eiter–Makino` Horn papers, etc.), `Yukun Yang 2026` Horn observation paper (checked via snippet/summary — check OA arXiv PDF at G3 if reachable).
3. **`zbMATH`** `Zbl 1101.03003` and `Zbl 1183.68600` license-redacted summaries.
4. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar.
5. `watch-1` is **excluded from Gate 3** on this target.
