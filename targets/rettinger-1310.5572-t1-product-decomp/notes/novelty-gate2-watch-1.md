# Gate 2 Novelty Audit — `rettinger-1310.5572-t1-product-decomp`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T07:54:38Z`
- **Verdict:** **PASS** (no prior resolution of Rettinger–Weihrauch §4 `L695`/`L829` / Theorem 4.6 on $\mathcal{T}_1$ found; VoR verbatim & Creative Commons *LMCS* verified; disclosed residuals below)
- **Target status:** `candidate` (owner `scout-4`)

## 1. Source / VoR Verification

- **DOI:** `10.2168/LMCS-9(4:14)2013` (*LMCS* **9**(4:14):1–21, submitted `2011-06-01`, published `2013-11-14`)
- **VoR PDF:** `http://lmcs.episciences.org/1053/pdf` (21 pp., 271,816 bytes; pure OA *LMCS*, PDF p. 1 `CC Creative Commons`; Crossref `HTTP 200`, `is-referenced-by-count: 8`).
- **arXiv preprint:** `arXiv:1310.5572v2` (`2013-11-14` matches VoR; minor nit: `TARGET.md` cites `v1`, but both quoted sentences are identical in `v2` and VoR).
- **Statement check:**
  - VoR p. 11 (`1310.5572v2` L695): `"However, we do not know whether decomposition of the product is computable for non-empty effective topological spaces."` — matches `TARGET.md` verbatim.
  - VoR p. 12 (`1310.5572v2` L829): `"We do not know whether Theorem 4.6 remains valid for spaces from T1 where base elements may be empty."` — matches `TARGET.md` verbatim.

## 2. Local Dedup

- `ls targets | grep -iE 'rettinger|5572|t1-product|product-decomp'`: only this target.
- `grep -rliE '1310\.5572|LMCS-9\(4:14\)2013|rettinger.*product' targets/`: only this target.
- `tools/novelty_grep.py "rettinger" "1310.5572" "LMCS-9(4:14)2013"`: `1` unrelated hit (`Rettinger and Verbeek`, `fortnow_Results.md`).
- `tools/isitsolved_watch.py query "Rettinger"` & `query "1310.5572"`: `{}`.

## 3. Citation Graph Checks

- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `9` citers (all subset of `S2` below).
- **`Crossref` (`HTTP 200`):** `is-referenced-by-count: 8`.
- **`Semantic Scholar` (`S2`, `HTTP 200`):** **`13` citations returned (13/13 classified)** (note #9 & #10 are the same Pauly paper, #12 is the *TAMC 2019* proceedings volume containing #11/#2).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called).

### OA Full Texts Independently Downloaded & Scanned Clean (7 distinct S2 works covered, incl. #9+#10)

1. `Barbieri–Carrasco-Vargas–Rojas` (`2401.07973` / *ETDS 2024*, `10.1017/etds.2024.79`) — uses computable Tychonoff only.
2. `Aguilar–Conde` (`1703.04075`, 2017) — cites `RettingerW13` in intro + remark on ignoring empty base elements only.
3. `Franklin–McNicholl–Rute` (`1603.01778` / *ToCS 2019*, `10.1007/s00224-018-9888-8`) — clean.
4. `Pauly–Fouché` (`1409.3428` / *JLA 2017*, `10.4115/jla.2017.9.c3`) — clean.
5. `Gregoriades–Kispéter–Pauly` (`1403.7997` / *MSCS 2016*, `10.1017/S0960129516000128`) — clean.
6. `Pauly` (`1204.3763`, revised = `10.3233/COM-150049` *Computability 2015*, covers S2 #9 & #10) — mentions `rettinger2` only in closing remarks on multi-representations/Tychonoff.
7. `Franklin–Neumann–Pauly–Pradic–Valenti` (*CiE 2025*, `cronfa.swan.ac.uk` PDF, `10.1007/978-3-031-95908-0_4`) — ref `[17]` only (compact Polish bundles).

## 4. Mandatory 7 Registries (all `HTTP 200`)

- **`isitsolved.com`:** `0` hits (`Rettinger+product`, plus CLI checks above).
- **`lefttosolve.com`:** `0` hits mentioning `rettinger` or `tychonoff`.
- **`hexagonmath.org`:** `total: 0` for `Rettinger OR 1310.5572`.
- **`zenodo.org`:** `total: 41` unrelated (top 5: Bloch's constant, LODinG, BreXLiMe, etc.).
- **`datacite.org` (`curl -g`):** `total: 4` unrelated atmospheric/Sentinel-5P datasets.
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 5` (all atmospheric/greenhouse-gas retrieval FPs: `insu-03717107`, `insu-03717138`, `obspm-03991894`, `hal-03020825`, `hal-03954271`).
- **`figshare.com` (POST):** `0` hits.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:** `au:rettinger AND (cat:cs.LO OR cat:math.LO OR cat:math.GN)` → `2` entries (`1310.5572v2`, `1006.0402v1`); `au:weihrauch` → `13` entries (no post-2013 product-decomposition paper).
- **`search_web` queries (8 targeted queries):**
  - `"1310.5572" OR "LMCS-9(4:14)2013" Rettinger`
  - `"Rettinger" "product" "represented space" OR "admissible representation" "T_1" OR "T1"`
  - `"represented spaces" "product" "decomposition" OR "unique" OR "factor" "T1" "computable" OR "Weihrauch"`
  - `"Products of Effective Topological Spaces and a Uniformly Computable Tychonoff Theorem"`
  - `"Weihrauch" "effective topological space" "decomposition" OR "empty base" OR "Tychonoff" 2014..2026`
  - `"Rettinger" "Weihrauch" "effective topological spaces" "product" 2014..2026`
  - `"Effective Riemann mappings of multiply connected domains" Rettinger 2017 "product" OR "decomposition" OR "Tychonoff"`
  - `"Computability on measurable functions" Weihrauch "product" OR "decomposition" OR "empty base"`

## 6. Disclosed Residuals

1. **`OpenAlex` daily `$0.10` budget exhausted** until `2026-12-25T04:40Z` (not called).
2. **Paywalled / unreachable `S2` citers (4 distinct papers, titles/abstracts checked):**
   - `Rettinger 2017` (*MSCS*, `10.1017/S0960129516000153`, Riemann mappings).
   - `Weihrauch 2017` (*Computability*, `10.3233/COM-160058`, measurable functions).
   - `Hirvonen–Kontinen–Pauly 2019` (*TAMC*, `10.1007/978-3-030-14812-6_16`, continuous team semantics; S2 #12 is the proceedings volume).
   - `Dillhage 2012` PhD thesis (`phd/dnb/Dillhage12`, computable Banach spaces).
3. **Minor scope/version note:** `TARGET.md` cites `arXiv:1310.5572v1` (latest is `v2`, identical quoted lines). `TARGET.md` properly disclaims the homeomorphism-class relaxation (fixed 4-tuple $\mathbf{X}_i = (X_i, \tau_i, \beta_i, \nu_i)$ only) and the separate $\mathcal{T}'$ remark in §3.
