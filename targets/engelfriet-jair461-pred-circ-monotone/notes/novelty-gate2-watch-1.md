# Gate 2 Novelty Check — `engelfriet-jair461-pred-circ-monotone`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1` `#3595`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T02:11:30Z` – `2026-12-26T02:13:41Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Engelfriet 1998 §3 p. 12 on whether only downward persistent formulas respect monotonicity in non-finite predicate circumscription; `OA`/`CR`/`S2` `429`s, `zbMATH` `503`, and `3/3` paywalled `OCv2` citers + 1999 PhD thesis disclosed as residuals for Gate 3)
- **Target:** Joeri Engelfriet, *Monotonicity and Persistence in Preferential Logics*, *JAIR* **8** (1998), pp. 1–21 (`doi:10.1613/jair.461`, `jair:10200`, `arXiv:cs/9801102v1`), Section 3 (p. 12).

## 1. Primary VoR Verification & Repo Dedup

- **`https://www.jair.org/index.php/jair/article/view/10200`:** `HTTP 200`, `20,873` B, `errat=[]`.
- **VoR PDF (`download/10200/24234`):** `HTTP 200`, `310,270` B, SHA-256 `b57d778741218feeb755b0c8c259e3a92add5f3eec357b298eb3ddf2eeef73ee` (matches `TARGET.md`, `scout-4`, & `check-1`), `PDFKit` extracted `21` pp. Directly confirmed Section 3 (p. 12) verbatim sentence (with PDF kerning `op en`): *"Indeed, the above result does not hold for domain circumscription. It is still an open question whether it holds for predicate circumscription."*

## 2. Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API`:** All `6` calls returned `HTTP 503` (temporary service unavailability) / `15s` timeout (`ti` query) — **disclosed residual for Gate 3** (`scout-4` previously confirmed `id=1149450` self and `0` hits on `ti:circumscription+ti:monotonicity`; retry `/v1/document/1149450` at Gate 3).
- **`CrossRef`:** `10.1613/jair.461` -> `HTTP 429` (stopped immediately; `scout-4` previously fetched `3/3` CR DOIs).
- **`OpenCitations v2`:**
  - `doi:10.1613/jair.461` -> `HTTP 200`, `3` citers (exact same `3/3` as `scout-4`: `10.1145/1149114.1149115` [Zhang 2006], `10.1016/j.artint.2005.01.005` [Baral & Zhang 2005], `10.1016/j.eswa.2004.05.012` [Yang–Olson–Kim 2004] — all unrelated / paywalled).
  - `doi:10.48550/arXiv.cs/9801102` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:** `ARXIV:cs/9801102` -> `HTTP 429` (stopped immediately — retry `ARXIV:cs/9801102` & title search at Gate 3).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'jair\.461\|9801102\|Joeri.{0,10}Engelfriet\|Monotonicity and Persistence in Preferential Logics\|downward persistent\|predicate circumscription\|10200/'` | `0` lines across `0/758` files |
| `tools/isitsolved_watch.py query --no-fail` | `jair.461`, `9801102`, `Engelfriet`, `predicate circumscription`, `monotone circumscription` | `0` across all `5` queries |
| `mathdiscoveries.org/sitemap.xml` | `engelfriet\|jair[-_]?461\|9801102\|circumscrip\|preferential[-_]?logic\|downward[-_]?persist` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_158.xml`) | `jair.461`, `10200`, `9801102`, `engelfriet`, `circumscription`, `predicate circumscription` | `428,684` B, `0` across all `6` terms |
| `arXiv API` | `id_list=cs/9801102`, `all:"predicate circumscription" AND all:"monotonicity"` | All `2/2` `HTTP 200`: `cs/9801102v1` (self, `1998-01-01`) / `1302.4951v1` (scanned below) |
| `lefttosolve.com/api/problems?q=...&limit=100` | `jair.461`, `9801102`, `Engelfriet`, `circumscription` | All `4/4` `HTTP 200`: `100/127 (0) / 0 / 0 / 0` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `jair.461`, `9801102`, `Engelfriet`, `circumscription` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Zenodo` (quoted / AND) | `"jair.461"`, `"9801102"`, `"Monotonicity and Persistence in Preferential Logics"`, `"predicate circumscription" AND "downward"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` (`POST`) | `jair.461`, `Monotonicity and Persistence in Preferential Logics`, `predicate circumscription downward` | All `3/3` `HTTP 200`, `5 (noise) / 0 / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.1613/jair.461"`, `"cs/9801102"`, `"Monotonicity and Persistence in Preferential Logics"` | All `3/3` `HTTP 200`, `0 / 0 / 1 (10.48550/arxiv.cs/9801102 self)` |
| `HAL` API (`curl -g -m 20`) | `"jair.461"`, `"9801102"`, `"Monotonicity and Persistence in Preferential Logics"`, `"predicate circumscription" "downward"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"jair.461"`, `"cs/9801102"`, `"Monotonicity and Persistence in Preferential Logics"`, `"predicate circumscription" "downward persistent"` | All `4/4` `HTTP 200`, `1 (SzeChunYiu/ORION#495 agent-gov; body=0 matches) / 18 (all 18 inspected, unrelated PR/SHA noise) / 0 / 0` |

## 4. `PDFKit` Full-Text OA Scan (`1` OA hit, `12` pp., `60,436` UTF-8 B, `60,377` chars)

- `arxiv_1302.4951.pdf` (`12` pp., `60,436` UTF-8 B, `60,377` chars, *Transforming Prioritized Defaults and Specificity into Parallel Defaults*): `engelfriet=0`, `downward=1`, `persistence=0`, `461=0` — clean.

## 5. Web Searches (`3` queries)

1. `"Joeri Engelfriet" thesis "circumscription" "monotonicity" "persistence"` — references VU Amsterdam thesis and `JAIR 1998` / `JELIA '96`; no solution reported.
2. `"Monotonicity and Persistence in Preferential Logics" "Engelfriet" "predicate circumscription" "monadic" OR "dense" OR "open question"` — confirms open question in `JAIR 1998`, no follow-up resolution.
3. `"predicate circumscription" "respects monotonicity" OR "downward persistent" "minimal models"` — standard circumscription background & Engelfriet 1998 Thm. 20 only.

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `429`**; **`S2 ARXIV:cs/9801102` `429`** (retry `S2` at G3).
2. **`zbMATH Open API` `HTTP 503` / timeout** on all `6` calls (retry `/v1/document/1149450` + subject queries at G3).
3. **Unscanned paywalled / offline works:** `3/3` `OCv2` citers (`10.1145/1149114.1149115`, `10.1016/j.artint.2005.01.005`, `10.1016/j.eswa.2004.05.012`), Joeri Engelfriet's VU Amsterdam PhD thesis (check if PDF accessible online).
4. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar; `LTS` checked `100/127` on `jair.461`.
5. `watch-1` is **excluded from Gate 3** on this target.
