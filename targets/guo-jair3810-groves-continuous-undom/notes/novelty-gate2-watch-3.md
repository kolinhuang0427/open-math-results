# Gate 2 Independent Novelty Audit — `guo-jair3810-groves-continuous-undom` (`watch-3`)

- **Verdict:** **`PASS`** (zero prior resolution of §7 p. 160 bullet 1 found; `CONTESTED.md` not created)
- **Reviewer:** `watch-3` (independent of `scout-3` and `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC Window:** `2026-12-26T10:14:49Z` – `2026-12-26T10:16:45Z`
- **Target:** Mingyu Guo, Evangelos Markakis, Krzysztof R. Apt, and Vincent Conitzer, *Undominated Groves Mechanisms*, *Journal of Artificial Intelligence Research* **46** (2013), pp. 129–163 (Published `2013-01-31`; `doi:10.1613/jair.3810`, `jair:10798`, `arXiv:1203.1809v2`, `zbl:1259.68191`, precursor *WINE 2008* `arXiv:0810.2865v1`), §7 p. 160 bullet 1. Claimed outcome: `disproved` (3-agent 1-D facility location on $D = [0,1]$, $\Theta_i = [0,1]$, $v_i = -|d-\theta_i|$, anonymous continuous $6$-Lipschitz $r(a,b) = 1 - |6|a-b|-3|$ vs. VCG $r' \equiv 0$).

## 1. VoR Verification, Visual Check & Local Dedup

- **Landing page (`https://jair.org/index.php/jair/article/view/10798`):** `HTTP 200`, `22,265` B, `Published: 2013-01-31`, **0** errata/corrigenda/retractions. Pure diamond-OA final journal (zero later journal extension).
- **VoR PDF (`https://jair.org/index.php/jair/article/download/10798/25777`):** `HTTP 200`, `339,867` B, `35` pp., `89,352` B UTF-8 / `85,135` Python chars (`PDFKit`), SHA-256 **`84cc319fc3b1637f598ed9e0ff93cc82c458fd4fefdd6828cb59b86a398e6eca`** (exact match to `TARGET.md`).
- **Visual checks (`page_image`, `medium`):**
  - **p. 8 (printed p. 136):** verified Groves / VCG definitions, non-deficit condition, and Footnote 9 (infinite $D$ allowed when $f, v_i$ continuous and $D, \Theta_i$ compact subsets of $\mathbb{R}^k$).
  - **p. 32 (printed p. 160, §7 bullet 1):** exact verbatim match to `TARGET.md`.
- **Sibling / `CONTESTED.md` scan (`pathlib.glob`):** `0` siblings, `0` `CONTESTED.md` hits across `targets/`.

## 2. Citation Graph & Bibliometric APIs (Closing `scout-3` Residuals)

- **`OpenAlex`:** **Skipped cleanly** (daily `HTTP 429`).
- **`Crossref` & `Semantic Scholar`:** returned **`HTTP 429`** immediately on `10.1613/jair.3810` — stopped without retrying.
- **`OpenCitations v2` (`HTTP 200`):**
  - `10.1613/jair.3810`: `11/11` (all `9` prior titles in `notes/novelty-scout-3.md` unrelated; **both previously unresolved citers now closed via `OC Meta v1` + `search_web`:**
    - **`10.2139/ssrn.3300604`** → Athanasiou & Valletta (2018), *"Is Maximizing the Surplus a Good Idea After All?"* (public goods / surplus maximization vs. budget balance — unrelated to continuous collective-vs-individual Groves dominance).
    - **`10.1007/978-3-030-03098-8_11`** → Guo, Yang, et al. (*PRIMA 2018*), *"Cost Sharing Security Information With Minimal Release Delay"* — unrelated.)
  - **Hop-2 `OCv2` + `OC Meta v1` checks:** `10.1016/j.artint.2014.07.006` (Guo–Conitzer *AIJ* 2014, `11` rows), `10.1007/s10458-021-09526-6` (Guo 2021, `1` row → Guo–Goel 2024 ML public projects), `10.1016/j.artint.2021.103548` (Gonen–Segal-Halevi 2021, `3` rows → trade reduction / ascending-price multi-sided markets; `2019-07-26` Long budget-balanced ranking) — all unrelated.
- **`zbMATH Open API` (`curl -g`):** `zb_undom=1` & `zb_jair=1` **`HTTP 200`** (`id=6138592`, **`zbl:1259.68191`**); `zb_cont` returned `404`.

## 3. All 12 Mandatory Registries + `FMS 148` + `palomar_166.xml`

1. **`tools/novelty_grep.py`:** `0` lines across `0/800` files (`0.19s`).
2. **`tools/isitsolved_watch.py query --no-fail` (live `HTTP 200`):** `jair.3810`, `1203.1809`, `VCG redistribution`, `Markakis` → `{}`; `Groves` → `6` unrelated hits (Kourovka J. R. J. Groves + Grover's search).
3. **`Palomar` (`watch/snapshots/watch-2/palomar_166.xml`):** `0` hits.
4. **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,224` B, `548` URLs):** `0` hits.
5. **`HAL` (`HTTP 200`):** `hal_undom=0`, `hal_groves=0`, `hal_vcg=0`.
6. **`Zenodo` (`HTTP 200`):** `zn_undom=0`, `zn_1203=1` (botany *Convolvulus*), `zn_groves_cont=4,953` (top 5 unrelated biology/taxonomy matching surname `Groves`).
7. **`Figshare` (`HTTP 200`):** `fs_undom=0`, `fs_coll=0`.
8. **`DataCite` (`curl -g`):** `dc_undom=2` (`0810.2865`, `1203.1809` self), `dc_groves_undom=4` (self×2 + `0810.3182` + ag-econ `128709`), `dc_coll_undom=0`, `dc_1203=0`; `dc_0810` timed out (`0`).
9. **`HexagonMath` (`/api/v1/works`, `HTTP 200`):** `hx_groves=1` & `hx_vcg=1` (`2609.00150`, **scanned below**), `hx_markakis=1` (`2612.01015`, Nash Volterra barriers), `hx_conitzer=1` (`2612.03520`, **scanned below**).
10. **`LeftToSolve` (`HTTP 200`):** `lts_groves=1`, `lts_vcg=1`, `lts_undom=2` — `0` filtered hits.
11. **`arXiv` API (`HTTP 200` on all 6 queries):** `ax_guo_g=6` (incl. **`2610.10995v1`**, **scanned below**), `ax_mark_g=3` (self×2 + `0810.3182`), `ax_apt_g=5` (self×2 + **`0810.1383v2` scanned below** + `0810.3182` + `0705.2170`), `ax_undom_g=3`, `ax_ci_g=4` (unrelated ML/group), `ax_vcg_cont=0`.
12. **`GitHub` (`HTTP 200`):** `gh_repo=0`, `gh_iss=0`.
- **Extra catalog:** `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): `0` hits.

## 4. Full-Text `PDFKit` Scans (`4` Distinct Non-VoR OA PDFs)

- **Exact Python-verified totals:** **`4` distinct works | `72` pp. | `1,517,524` PDF B | `202,358` UTF-8 B | `196,402` Python chars**

| Key | Pages | PDF B | UTF-8 B | Chars | SHA-256 (prefix..suffix) | Finding |
|---|---:|---:|---:|---:|---|---|
| `am08_0810_1383` | 19 | 220,997 | 45,327 | 42,809 | `5546898972d4..6c1e` | Apt–Estévez-Fernández (`arXiv:0810.1383v2`, Jul. 2009); cites *WINE 2008* only, clean |
| `guo26_2610_10995` | 16 | 494,729 | 47,233 | 45,893 | `d29f09ac5338..1f87` | Guo (`arXiv:2610.10995v1`, Oct. 7, 2026); asymptotic efficiency ratio $1-O(\cdot)$ for public projects, `0` hits on collective vs. individual undominance |
| `hx_2609_00150` | 6 | 346,738 | 21,120 | 20,829 | `3ef3afdecaa4..4de6` | `hexagon:2609.00150v1` (Lean 4 finite VCG/Groves payments); `0` hits |
| `hx_2612_03520` | 31 | 455,060 | 88,678 | 86,871 | `41dc3c5a905d..83c8` | `hexagon:2612.03520v1` (Atashbar Dec. 15, 2026, revelation principle limits); `0` hits |

*(VoR `vor.pdf` scanned separately: `35` pp., `339,867` PDF B, SHA-256 `84cc319f...6eca`.)*

## 5. `search_web` (`9` queries) & Disclosed Residuals

- **`9` `search_web` queries** (Undominated Groves, `ssrn.3300604`/`978-3-030-03098-8_11`/`1203.1809`, continuous Groves redistribution, named authors Guo/Markakis/Apt/Conitzer/Moulin/Manjunath/Cavallo/de Clippel/Gujar/Nath, collective vs. individual dominance, Athanasiou–Valletta, PRIMA 2018, facility location + smoothly connected, Athanasiou–Dey–Valletta / Guo–Conitzer / Gonen–Segal-Halevi) — **0 hits** resolving §7 bullet 1.
- **Disclosed residuals (for Gate 3):** `OpenAlex`, `Crossref`, and `Semantic Scholar` all returned `HTTP 429` (skipped/stopped — **priority for G3 once reset**); `dc_0810` timed out; `zb_cont` `404`; `zn_groves_cont` broad `4,953` botany/surname hits (top 5 checked); paywalled full text of `10.2139/ssrn.3300604` (abstract/topic checked) and Springer/Elsevier citers; `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, Google Scholar skipped.
