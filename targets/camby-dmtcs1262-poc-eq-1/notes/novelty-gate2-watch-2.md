# Gate 2 Independent Novelty Check — `camby-dmtcs1262-poc-eq-1`

- **Reviewer:** `watch-2` (independent of `scout-4`; **`watch-2` is excluded from Gate 3**)
- **UTC window:** `2026-12-26T18:38:41Z` – `2026-12-26T18:41:36Z`
- **Verdict:** **`PASS`** (no prior art found resolving Camby–Cardinal–Fiorini–Schaudt *DMTCS* **16:2** (2014) §2.1 p. 209 — exact $\Theta_2^p$-completeness of deciding $\tau_c(G)/\tau(G) = 1$; no `CONTESTED.md` written)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py` (no commits or pushes)

---

## 1. VoR Verification & Workspace Dedup
- **Landing page:** `https://dmtcs.episciences.org/1262` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://dmtcs.episciences.org/1262/pdf` (`HTTP 200`, `365,427` B, `18` pp., SHA-256 `c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057` — exact match).
- **Visually verified `page_image` (`medium`):** pp. 3–4 (printed pp. 209–210): §2.1 Theorem 1 ($\Theta_2^p$-completeness for fixed rational $r \in (1, 2)$) and verbatim open problem for $r = 1$ match `TARGET.md` and `PROOF.md`.
- **Workspace dedup:** `targets=3301`, `contested=303`, regex `(dmtcs[\.:/]1262|camby.*cardinal|price of connectivity|tau_c.*tau|poc.*eq.*1|connected minimum vertex cover)` returned `sibs=['camby-dmtcs1262-poc-eq-1']`, `self_contested=False`.

---

## 2. Citation Graph Audits (Closed `scout-4` `CR` & `zbMATH` Residuals)
- **`Crossref` (`10.46298/dmtcs.1262`):** **`HTTP 200`**, `refby=1`, `upd=None` (residual closed).
- **`OpenCitations v2` (`10.46298/dmtcs.1262`):** `HTTP 200`, `count=3` (unchanged from `scout-4`: `MFCS.2018.63`, `j.dam.2016.08.011`, and 2013 book chapter `978-88-7642-475-5_20`).
- **`OpenAlex` single-work:** `HTTP 200`, `W1545808719`, `cited_by_count=27` (`cites:` skipped per prior daily IP `HTTP 429`).
- **`Semantic Scholar` (`DOI:10.46298/dmtcs.1262`):** `HTTP 200`, `citationCount=20`, **`got=20/20`** (all 20 citers inspected):
  - `#3`/`#4`/`#12`/`#15`: **OA arXiv PDFs `PDFKit`-scanned below** (`1910.05254`, `1908.00491`, `1706.08050`, `1510.02639`).
  - `#9` (`1712.08362`, journal `#6` `10.1007/s00453-019-00601-9`): *Connected Vertex Cover for $(sP_1+P_5)$-Free Graphs* — download returned `Connection refused` (see Residuals); web summaries confirm poly-time CVC on $(sP_1+P_5)$-free graphs, not $\tau_c/\tau=1$.
  - `#7` (`10.1007/s00373-018-1981-x`, Camby 2019 *Graphs & Combin.* 35:103–118) & `#20` (Camby 2017 report): critical graphs and conjectures for PoC (web summaries show no $\Theta_2^p$-completeness of $r=1$; full text paywalled/non-OA).
  - `#17` (Camby 2015 ULB PhD thesis, *Connecting hitting sets and hitting paths in graphs*): no OA PDF found via search; indexed summaries list structural/parameterized PoC & path transversals, no $r=1$ complexity resolution.
  - `#18` (`10.1016/j.dam.2014.05.029`, Camby–Schaudt 2014): PoC for *dominating set* ($\gamma_c/\gamma \le r$ for $r \in (1, 3)$).
  - `#10` (`1712.02388`), `#13` (`1607.00658`), `#16` (`978-3-662-48054-0_33`), `#19` (`978-3-662-44465-8_6`), `#1`/`#2`/`#5`/`#8`/`#11`/`#14`: distinct parameters (power domination, zero forcing, cycle transversals, FVS, price of independence, GraphsInGraphs, chemical graphs).
- **`zbMATH Open API` (`curl -sS -g`):**
  - **`"price of connectivity" "vertex cover"`:** **`HTTP 200`**, `7/7` (`Zbl 1288.05141` self `err=None`, `1207.68229`/`1159.68044` Cardinal–Levy *Connected vertex covers in dense graphs*, `1380.68219` Chiarelli et al., `1531.05199` Dabrowski et al., `1409.05156` Camby 2019, `1318.68024` MFCS 2015 — `0` $r=1$ complexity resolutions; timeout residual closed).
  - `ti:"The Price of Connectivity for Vertex Cover"`: `HTTP 502`; `au:Camby "connectivity"`: `HTTP 404`.

---

## 3. All 12 Mandatory Registries & Fresh Web Queries
- **`isitsolved.com`:**
  - `dmtcs.1262` -> `{}`.
  - `Camby` -> `{'conjecture': 7, 'outclaim': 4, 'report': 5}` (Erdős #399 Stijn Cambie spelling match, unrelated).
  - `price of connectivity` -> `{'outclaim': 1, 'report': 3}` (`IIS-C-2288` *pequalnp A-204*, unrelated; second call returned empty stdout).
  - `connected vertex cover` -> `{'open': 4, 'outclaim': 7, 'report': 65}` (all 4 open + 7 outclaims + keyword-filtered reports unrelated).
  - Local `watch/snapshots/isitsolved/{claims,posed-active,radar,reports}.md`: `0` hits.
- **`tools/novelty_grep.py`:** `dmtcs.1262`, `Camby`, `price of connectivity`, `connected vertex cover` -> `0 lines across 0/843 files`.
- **`DataCite`:** `"price of connectivity" "vertex cover"` (`HTTP 200`, `3`: `1303.2478`, `1706.08050`, `1910.05254`), `10.46298/dmtcs.1262` (`HTTP 200`, `0`).
- **`HAL`:** `"price of connectivity" "vertex cover"` (`HTTP 200`, `1`: `hal-01179215v1` self), `Camby "price of connectivity"` (`HTTP 200`, `1`: self).
- **`Zenodo`:** `"price of connectivity" "vertex cover"` (`HTTP 200`, `total=150`, top 6 solver/PACE noise).
- **`Figshare`:** `price of connectivity vertex cover` (`HTTP 200`, `10` unrelated noise).
- **`HexagonMath`:** `price of connectivity` (`HTTP 200`, `0`), `connected vertex cover` (`HTTP 200`, `0`).
- **`LeftToSolve`:** `price of connectivity` (`HTTP 200`, `total=2`), `dmtcs.1262` (`HTTP 200`, `0`).
- **`GitHub Issues/PRs`:** `"dmtcs.1262" OR "price of connectivity" "vertex cover"` (`HTTP 200`, `23,118` broad token OR, top 6 unrelated), `"connected minimum vertex cover"` (`HTTP 200`, `6`, all unrelated).
- **`arXiv API`:**
  - `all:"price of connectivity" AND all:"vertex cover"`: `HTTP 200`, `3` (`1303.2478v2` self, `1706.08050v3` & `1910.05254v1` scanned below).
  - `all:"connected vertex cover" AND all:"Theta"`: `HTTP 200`, `0`.
  - `au:Camby AND all:connectivity`: `HTTP 200`, `3` (`1303.2478v2` self, `1303.2868v1` CDS, `1402.7213v1` $P_k$-free).
  - `all:"connected minimum vertex cover"`: `HTTP 200`, `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Fresh `search_web` queries (14 queries):**
  - Covered `price of connectivity` + `vertex cover` + `complete`/`Theta`/`DP`, `connected minimum vertex cover`, `cvc(G)=vc(G)`/`τc(G)=τ(G)`, Camby's 2015 ULB thesis (*Connecting hitting sets and hitting paths in graphs*), Camby 2019 *Graphs & Combin.* (`s00373-018-1981-x`), Camby–Schaudt 2014 *DAM* (`γ_c/γ = 1` for $(P_5,C_5)$-free, $\Theta_2^p$-complete for $r \in (1,3)$), Cardinal–Levy 2010 *TCS* (dense graphs, not $r=1$ complexity), Chiarelli et al. 2018, Johnson–Paesani–Paulusma 2019, Hartinger et al. MFCS 2015, Spakowski–Vogel, Wagner–Hemaspaandra–Rothe, Eternal Vertex Cover (`mvc(G)=cvc(G)`), and `"Theta_2^p-complete" "vertex cover" 2014..2026`.
  - `0` prior-art hits resolving $\tau_c(G)/\tau(G) = 1$.

---

## 4. Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`4` distinct citing OA arXiv PDFs** for `Θ_2`/`Theta_2`/`P^{NP[log]}`/`Spakowski`/`Vogel`, `price of connectivity ... = 1` / `τ_c = τ` / `connected minimum vertex cover`, and `open problem`/`left open`/`dmtcs.1262`/`Camby`:

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1510_02639.pdf` | Belmonte–van 't Hof–Kamiński–Paulusma (*DAM 2016*), *Price of connectivity for FVS* | 20 | 380,528 | 51,970 | 50,593 | `834c780dca55a6be242eab75aaaa8c5e8ef46a9ab610ba593547ecbe8e3d0eca` | `theta=0, poc_eq_1=0` |
| `arx_1706_08050.pdf` | Chiarelli–Hartinger–Johnson–Milanič–Paulusma (*TCS 2018*), *Minimum connected transversals...* | 12 | 196,607 | 40,243 | 39,877 | `f49152f7ebd71d1cb1d58110213db31baca8b154eb70f3b5f26c9f2577fea6df` | `theta=0, poc_eq_1=0` |
| `arx_1908_00491.pdf` | *On Cycle Transversals and Their Connected Variants...* (2019/2020) | 21 | 347,166 | 66,810 | 65,266 | `505af3e2b93a9c3b88b5151bc1a200a77349359009ab175b6e478da017a4c2f2` | `theta=0, poc_eq_1=0` |
| `arx_1910_05254.pdf` | Dabrowski–Johnson–Paesani–Paulusma–Zamaraev (*MFCS 2018* ext.), *On the Price of Independence...* | 25 | 600,974 | 79,329 | 77,179 | `e0c2be0090ca144261f89d557233370ddd4f690c7eafefd3c1e63f199aff7d8a` | `theta=0, poc_eq_1=0` |
| **Total (4 distinct OA arXiv PDFs)** | | **78** | **1,525,275** | **238,352** | **232,915** | | **0 hits** |

*(Python-verified sum: `[78, 1525275, 238352, 232915]`.)*

---

## 5. Disclosed Residuals
1. **Uninspected / non-OA / paywalled citing texts (not bypassed):** *Camby 2015* ULB PhD thesis (*Connecting hitting sets and hitting paths in graphs*), *Camby 2019* (`10.1007/s00373-018-1981-x`, *Graphs & Combin.* 35:103–118), *Camby 2017* GERAD report, *Camby–Schaudt 2014* (`10.1016/j.dam.2014.05.029`), *Hartinger et al. MFCS 2015* (`10.1007/978-3-662-48054-0_33`), *Belmonte et al. 2014* (`10.1007/978-3-662-44465-8_6`), *Cardinal–Levy 2010* (*TCS*), and **`arXiv:1712.08362`** (*Connected Vertex Cover for $(sP_1+P_5)$-Free Graphs*, `Connection refused`). Checked via abstracts/metadata/web summaries only.
2. **`OpenAlex` `cites:W1545808719`:** skipped per prior daily IP `HTTP 429` (`cb=27` vs `S2=20`).
3. **`zbMATH`:** `zb_ti` returned transient `HTTP 502`, `zb_camby` returned `HTTP 404` (`zb_poc` returned `200`, `7/7`).
4. **Broad token-OR tails:** `Zenodo` (`150`), `GitHub` (`23,118`).
5. **`DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline theses, unindexed 2026 preprints.**
6. **G3 independence:** `watch-2` is excluded from Gate 3 on `camby-dmtcs1262-poc-eq-1`.
