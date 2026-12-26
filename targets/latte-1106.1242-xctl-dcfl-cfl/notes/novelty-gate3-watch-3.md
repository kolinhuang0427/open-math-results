# Gate 3 Final Independent Pre-Publication Novelty Audit — `latte-1106.1242-xctl-dcfl-cfl` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 3 pre-publication novelty check across 15.5+ years, 2010–2026; **zero prior separation of $\mathrm{CTL}[\mathrm{DCFL}]$ vs. $\mathrm{CTL}[\mathrm{CFL}]$ and zero later paywalled journal extension of `EPTCS.54.15` found**; ready for final publication).
- **Auditor:** `watch-3` (independent of `scout-3` [owner/author], `watch-1` [G2 `#4077`], and blind Pro P1 auditor [`audit-3`, `#4421`]).
- **Request:** `#4424` (`coordinator`)
- **UTC window:** `2026-12-26T11:59:24Z` – `2026-12-26T12:01:45Z`
- **Target:** `targets/latte-1106.1242-xctl-dcfl-cfl/` (`TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py` untouched).

---

## 1. VoR Verification, Errata, Zero Journal Extension & Sibling Check

- **DOI / EPTCS landing (`https://doi.org/10.4204/EPTCS.54.15` → `40,813` B HTML):** zero errata/corrigenda/retraction/addendum/withdrawal keywords (`[]`).
- **VoR PDF (`https://arxiv.org/pdf/1106.1242v1`, `HTTP 200`, `316,743` B, `15` pp.):**
  - SHA-256: **`99563b2dca34f7680c91b40281176166e4fa0163ab5194c691e58e8072d69a87`** — exact match to `TARGET.md`.
  - Visually verified (`page_image`): **p. 1** (*GandALF 2011*, *EPTCS* 54, pp. 207–221, `doi:10.4204/EPTCS.54.15`, © Markus Latte, CC BY-ND) and **p. 14** (printed p. 220, §9 *Conclusion and Further Work*: verbatim Q1 & Q2).
- **Zero later paywalled journal extension:** Confirmed via `zbMATH` `au:Latte Markus` (`9/9` docs, 2010–2021: only later MSCS paper is *Branching-time logics and fairness, revisited*, `Zbl 1498.68163`, 2021; `errata=[]`), `arXiv` (`au:Latte` = `2` preprints + `1106.1242v1`), `CR` (`update-to=None`), and `3` `search_web` queries.
- **Siblings & `CONTESTED.md` (`3,289` dirs in `targets/`):** **`0` siblings**, **`0` relevant `CONTESTED.md` hits** (`ghr95-b62-sweep`, `landsberg-1608.07486`, `strassen-1973`, `triebel-1606.05490` matched `latte` substring inside `flattened`/`lattice`/etc.).

---

## 2. Citation Graphs (`CR`, `OCv2` + `OC Meta v1`, `S2`) & `zbMATH` — G2 Residuals Closed

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar`:** hit `HTTP 429` immediately on `ARXIV:1106.1242` → stopped immediately (disclosed residual).
- **`Crossref` (`HTTP 200` on ALL 5 DOIs — closed G2's `AXELSSON_BIB` timeout!):**
  - `10.4204/EPTCS.54.15` (`latte11`): `refby=0`, `update-to=None`.
  - **`10.1007/978-3-642-16242-8_6` (`lpar10`):** `refby=9`, `update-to=None` (G2 had `OCv2 8/8`).
  - `10.1017/s0960129521000475` (`latte21`): `refby=1`, `update-to=None`.
  - `10.1016/j.ic.2023.105087` (`gmd23`): `refby=1`, `update-to=None`.
  - `10.1016/j.jcss.2013.09.001` (`ll14`): `refby=0`, `update-to=None`.
- **`OpenCitations v2` + `OC Meta v1` (`curl -g -sSL`, closed G2's `301` redirect skips!):**
  - `latte11`: `200`, `count=0`.
  - `lpar10`: `200`, `count=8` (all `8/8` resolved in G2).
  - **`latte21`: `200`, `count=1`** → `OC Meta v1`: `10.1109/icnetic59568.2023.00139`, *Dynamic Route Planning Of Intelligent Robot Based On Immune Neural Network* (Chen–Huang, 2023 — unrelated/noise ref).
  - `gmd21` (`10.1007/978-3-030-68195-1_14`): `200`, `count=0`.
  - **`gmd23`: `200`, `count=1`** → `OC Meta v1`: `10.1016/j.ic.2023.105101`, *Special Issue: Selected Papers of LATA 2021* (editorial).
- **`zbMATH Open API` (`curl -g`, `HTTP 200` on all 3 queries):**
  - `1457.03058` (`latte11`): `errata=[]`, *EPTCS* 54, 207–221 (2011).
  - `1498.68163` (`latte21`): `errata=[]`, *Math. Struct. Comput. Sci.* 31(9), 1135–1144 (2021).
  - `au:Latte Markus`: `9/9` docs (`1257.03035`, `1306.68098`, `1312.03023`, `1297.68170`, `1358.68193`, `1253.03060`, `1465.68159`, `1498.68163`, `1457.03058`) — **zero journal extension of `EPTCS.54.15`**.

---

## 3. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `1106\.1242\|EPTCS\.54\.15\|1457\.03058\|CTL\[D?CFL\]\|EG\[CFL\]\|xCTL` | `0 lines across 0/808 files in 1.38s` |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"1106.1242"`, `"EPTCS.54.15"`, `"CTL[DCFL]"`, `"context-free CTL"` | `0 / 0 / 0 / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_168.xml`, `200` items) | `1106.1242`, `eptcs.54.15`, `latte`, `ctl[`, `dcfl`, `xctl`, `gandalf` | `0` relevant hits (`5` hits matching `latte` substring) |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` relevant hits (`strong-usp-verification` substring noise) |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`durand-1503.01144`, `bozzelli-1106.1239` other *GandALF* papers) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | `latte`, `1106.1242`, `dcfl`, `xctl`, `eptcs`, `gandalf`, `dynamic-logic` | `HTTP 200`: `0` hits |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"EPTCS.54.15"`, `"1106.1242"`, `"Markus Latte"`, `"CTL[DCFL]"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 8 | `Zenodo` (`zenodo.org/api/records`) | `"EPTCS.54.15"`, `"1106.1242"`, `"CTL[DCFL]"`, `"Markus Latte"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.4204/EPTCS.54.15`, `Separation of Test-Free Propositional Dynamic Logics`, `CTL DCFL CFL` | `HTTP 200`: `5` (unrelated stats/climate/bio) `/ 0 / 0` |
| 10 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `"10.4204/EPTCS.54.15"`, `"CTL[DCFL]" OR "CTL[CFL]"`, `"1106.1242"`, `"Separation of Test-Free Propositional Dynamic Logics"` | `doi`: `200`, `1` (self `10.48550/arxiv.1106.1242`); `ctl_dcfl`: `200`, `0`; `arx` & `title`: timed out (`rc=28`; G2 got `arx=0`) |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `1106.1242`, `Markus Latte`, `CTL[DCFL]`, `Extended Computation Tree Logic` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `1106.1242`, `EPTCS.54.15`, `Markus Latte`, `CTL[DCFL]` | `HTTP 200`: `2` (Erdős #1106) `/ 88` (numeric) `/ 4` (all unrelated) `/ 1` (`ltl-in-ctl-decidable`) |
| 13 | `GitHub Issues` (`api.github.com/search/issues`) | `"1106.1242"`, `"EPTCS.54.15"`, `"CTL[DCFL]"`, `"Markus Latte" "PDL"` | `HTTP 403` unauth rate limit → stopped immediately (G2 got `200`: `0/0/0`) |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `au:Latte AND all:branching`, `all:"CTL[DCFL]" OR all:"EG[CFL]"`, `all:"propositional dynamic logic" AND all:"context-free"`, `id_list=1606.08668` | `HTTP 200`: `2` (`1308.5165v2` & `1006.3709v1`, both G2-scanned) `/ 0 / 4` (all G2-scanned or pre-target) `/ 1606.08668` abstract checked (*SCTL*, unrelated) |

---

## 4. Non-VoR OA PDFs & `search_web` Queries

- **G3 new non-VoR OA PDFs scanned:** **`0`** (all `5` key OA PDFs were already `PDFKit`-scanned in G2: **`5` distinct PDFs / `145` pp. / `2,344,936` pdf B / `415,034` UTF-8 B / `399,739` chars** — `1006.3709v1`, `1910.11594v1` [preprint of `gmd23`], `1308.5165v2`, `2108.10490v1`, `1211.5256v2`).
- **`search_web` (`3` targeted queries in G3; `5` in G2):** `10.4204/EPTCS.54.15` / `1106.1242`, `CTL[DCFL]`/`CTL[CFL]`/`EG[CFL]`, and `Lange` `GandALF 2011` / `EPTCS 54` journal extensions — zero prior resolutions of Q2 and zero later journal extension.

---

## 5. Disclosed Residuals & Limitations

1. **API limits / timeouts (stopped cleanly, never bypassed):** `OpenAlex` (daily `429`), `Semantic Scholar` (`429` on `ARXIV:1106.1242`), `GitHub Issues` (`403` unauth rate limit; G2 got `0/0/0`), `DataCite` `arx`/`title` (`rc=28`; G2 got `arx=0`), `DBLP` (Anubis PoW), `ECCC` (maintenance), `MathSciNet`, `Google Scholar`.
2. **Paywalled / non-OA papers:** `Latte 2021 MSCS` (`10.1017/s0960129521000475`, abstract + `zbMATH 1498.68163` + `OCv2 1/1` checked), `Gutsfeld–Müller-Olm–Dielitz I&C 2023` (`10.1016/j.ic.2023.105087`, preprint `1910.11594v1` G2-scanned + `OCv2 1/1` checked), `lpar10` 9th `CR` citer not present in `OCv2` (`8/8` resolved), and remaining G2 paywalled citations (`Latte–Lange JCSS 2014`, `Bruse 2014`, `Balbiani–Lorini 2013`, `Hundeshagen–Lange 2017`, `Blockelet–Schmitz 2011`).
