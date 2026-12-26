# Gate 2 Independent Novelty Audit — `lonati-dmtcs511-dwa-scanning-relations` (`watch-4`)

- **Verdict:** **`PASS`** (no prior art resolving Open Problem #2 of Lonati–Pradella *DMTCS* **12:4**, 2010, §6 p. 92; *RAIRO-ITA* 2011 confirms it remained open and is **not** a resolving extension; `CONTESTED.md` not written; `TARGET.md` untouched).
- **Auditor:** `watch-4` (**excluded from Gate 3** on this target).
- **Audit window (UTC):** `2026-12-26T11:36:03Z` – `2026-12-26T11:38:04Z`.
- **Target:** Violetta Lonati and Matteo Pradella, *"Deterministic recognizability of picture languages with Wang automata"*, *Discrete Mathematics & Theoretical Computer Science* **12:4** (2010), pp. 73–94 (`doi:10.46298/dmtcs.511`, `dmtcs:511`, `hal-00990448`, `Zbl 1286.68291`), §6 p. 92 (PDF p. 20).

## 1. Canonical VoR, *RAIRO* 2011 Relationship & Workspace Dedup

- **DMTCS landing (`dmtcs.episciences.org/511`):** `HTTP 200` (`156,041` B); errata/corrigenda/addenda/retraction check -> `0` hits.
- **DMTCS VoR PDF (`.../511/pdf`):** `HTTP 200`, **`225,666` B**, **`22` pp.**, SHA-256 **`7929aa98747b6afb3bc55e97ba5c3c4faa0228c2375c5d79fe86e8c53040b365`** (exact match to `TARGET.md`).
- **Visually verified VoR pages (`PDFKit` @ 2x):**
  - PDF p. 1: title, authors (`Violetta Lonati`, `Matteo Pradella`), *DMTCS* **12:4**, 2010, 73–94 (received 30 Nov 2009; revised 29 Jul 2010; accepted 5 Oct 2010).
  - PDF p. 8 (journal p. 80): Def. 3.1 (`A scanning strategy is a family`).
  - PDF p. 9 (journal p. 81): **Figure 3(a–f)** (`(a) boustrophedonic snake (S)`, `(b) L-like (L)`, `(c) U-like (U)`, `(d) spiral (C)`).
  - PDF p. 20 (journal p. 92): §6 Conclusions, bullet 2 verbatim: *"Relation among $\mathcal{L}(\mathcal{C}\text{-DWA})$, $\mathcal{L}(\mathcal{S}\text{-DWA})$ and deterministic subclasses determined by the other significant scanning strategies, such as the ones of Figure 3 (b, c)."*
- **Relationship to *RAIRO-ITA* **45:1** (2011), 163–180 (`10.1051/ita/2011016`, `Zbl 1219.68100`):** distinct follow-up paper (OA PDF scanned below, `rairo11.pdf`); p. 179 explicitly confirms Open Problem #2 remained open (*"Therefore, the interesting and still open questions are about J-DREC, and U-DREC, and their relations with S-DREC and C-DREC."*).
- **zbMATH Open API (`curl -g`):** `zb_ti` `200` -> **`Zbl 1286.68291`** (`id=6292580`, author summary only, `0` errata); `zb_rairo` `200` -> **`Zbl 1219.68100`** (`id=5907103`); `zb_511` timed out (`000`).
- **Workspace dedup:** `3,281` `targets/*/TARGET.md` and `300` `targets/*/CONTESTED.md` scanned via `pathlib.glob` — `0` siblings (sole `pradella` hit is unrelated `alur-lmcs2008-caret-fo-completeness`); `CONTESTED.md` absent.

## 2. Citation APIs (`S2` Residuals Closed!) & Mandatory Registries (`12/12` + `FMS` + `palomar` + `WATCHLIST`)

- **OpenAlex:** skipped (daily IP budget exhausted at `HTTP 429`).
- **Crossref (`HTTP 200`):** `10.46298/dmtcs.511` -> `refby=0`, `update-to=None`; `10.1051/ita/2011016` -> `refby=6`, `update-to=None`.
- **OpenCitations v2 (`HTTP 200`):** `10.46298/dmtcs.511` -> `0` records.
- **Semantic Scholar (`S2`, `HTTP 200` — closed `scout-4` residual across ALL 3 works!):**
  - `DOI:10.46298/dmtcs.511` (`count=10, ret=10`): `Mráz–Průša–Wehar` (TCS 2020/21), `Anselmo–Giammarresi–Madonia` (*Fund. Inf.* 2019/20), `Fernau–Paramasivan–Schmid` (*JCSS* 2018), `Krtek–Mráz` (*Fund. Inf.* 2016), `Anselmo–Giammarresi–Madonia` (*SOFSEM* 2013), `Cécé–Giorgetti` (*DLT* 2011 & 2010), `Lonati–Pradella` (*CIAA* 2011, `10.1007/978-3-642-22256-6_21`), `Rajaselvi–Kalyani–Dare` (*SocProS* 2013), `Lonati–Pradella` (*RAIRO* 2011, scanned below).
  - `DOI:10.1051/ita/2011016` (`count=9, ret=9`): subset/overlap plus `AGM` *TCS* 2019, `AGM` *SOFSEM* 2018, `Kari–Kopecki–Simjour` *IJFCS* 2013 (scanned below).
  - `DOI:10.1007/978-3-642-11266-9_48` (*SOFSEM* 2010, `count=17, ret=17`): adds `Thomas–Immanuel` 2017, `Otto–Mráz` 2015, `Ijma–Dersanambika` 2014, `Anselmo–Madonia` *DMTCS* 599 (scanned below), `Průša–Mráz–Otto` *DLT* 2013, `Průša–Mráz` *IJFCS* 2012, `Giammarresi` *IJFCS* 2011 / *JAC* 2010 (scanned below) / *DLT* 2010, `Anselmo–Madonia` *CAI* 2011, `Simjour` thesis 2017, `Průša–Mráz` 2012.
- **`tools/novelty_grep.py`:** `0/808` files (`dmtcs.511`/`Lonati`/`Pradella`/`Wang automata`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query` live `200`):** `Lonati`, `Wang automata`, `scanning strategy` -> `0/0/0`.
- **`LeftToSolve` (`HTTP 200`):** `Lonati` -> `0`; `Wang automata` -> `220` (generic token noise).
- **`palomar_168.xml` / `FMS` / `WATCHLIST.md`:** `0/0/0`.
- **`HAL` (`HTTP 200`):** `hal_lp` -> `1` (self `hal-00990448`); `hal_511` -> `3` (self + 2 unrelated); `hal_dwa` -> `10` (rose genetics noise).
- **`Zenodo` (`HTTP 200`):** `dmtcs.511` (`12839` noise), `"Wang automata" "scanning"` (`32575` noise), `Lonati Pradella "Wang"` (`163983` noise).
- **`Figshare` (`HTTP 200`):** `"Wang automata"` (`0`), `dmtcs.511` (`5` unrelated noise).
- **`DataCite` (`curl -g`, `HTTP 200`):** `10.46298/dmtcs.511` -> **`0`**; `"Wang automata"` -> **`1`** (`10.48550/arxiv.1302.2840`, scanned below); `Lonati AND Pradella` -> **`3`** (`1012.2321`, `1204.4639`, `1301.2476` — all operator-precedence/Floyd languages, unrelated).
- **`arXiv` API (`HTTP 200`):** `ax_wang=1` (`1302.2840v1`), `ax_lp=3` (operator-precedence/Floyd), `ax_drec=0`, `ax_call=1` (`2609.26047v2`, scanned below).
- **Web searches (`search_web`, `6` queries):** checked `Lonati–Pradella` *RAIRO*/*DMTCS*, `S-DWA`/`U-DWA`/`C-DWA`/`L-DWA`/`J-DWA`, `J-DREC`/`U-DREC`, `CIAA 2011`, `AGM` *Fund. Inf.* 2020, `Cécé–Giorgetti` *DLT* 2011, `Callard–Romashchenko–Terrier–Vanier` 2026 (`2609.26047`). `0` hits resolving Open Problem #2.

## 3. Full-Text `PDFKit` Scans of Non-VoR OA PDFs (`5` Distinct Works)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `rairo11.pdf` (Lonati–Pradella, *RAIRO-ITA* 2011, `10.1051/ita/2011016`) | 18 | 258,444 | 46,295 | 44,976 | `7e854e55dcdae79280d7665119ee1ff14b066be6403ae7e742fed413856a0ada` | p. 179 confirms `J-DREC`/`U-DREC` vs `S-DREC`/`C-DREC` still open |
| `am13_dmtcs599.pdf` (Anselmo–Madonia, *DMTCS* 599, 2013) | 18 | 203,673 | 50,257 | 49,029 | `0b09c51e9aaa5b5dedad7eb58363d44cf9e851bcd9adc01c1834f3f9f48b9917` | Necessary conditions only; `0` DWA/strategy comparison hits |
| `giam10_1012.pdf` (Giammarresi, *JAC* 2010, `arXiv:1012.0672`) | 5 | 102,898 | 15,920 | 15,824 | `b9959ef0670a2be0883f00866e521cec619eb43ba62e8814c31671d1588348eb` | Survey; `0` DWA comparison hits |
| `kks13_1302.pdf` (Kari–Kopecki–Simjour, `arXiv:1302.2840`) | 25 | 490,954 | 63,390 | 61,702 | `8071a16257d9b674b0da3d54efcf003ad2fa7723a80157040689f540dd593083` | Hypergraph automata; `0` DWA comparison hits |
| `crtv26_2609.pdf` (Callard–Romashchenko–Terrier–Vanier, `arXiv:2609.26047`) | 18 | 725,257 | 55,200 | 54,433 | `abb53eaa18f3f0b1b4879f6bead3ef893fb7b7d97a2c2c33d8810aa47189c090` | Separates `UREC` vs `coUREC` only (`0` hits on Lonati/Pradella/Wang/DWA/scanning; `dmtcs`/`511` are `dmtcs.599` & `CBO9780511574948`) |
| **Total (`5` distinct works)** | **84** | **1,781,226** | **231,062** | **225,964** | — | **`0` resolving hits** |

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` daily IP budget exhausted (`429`, skipped); `zb_511` timed out (`000`).
- Unfetched paywalled/non-OA S2 citers (especially `Lonati–Pradella` *CIAA 2011* LNCS 6807, `AGM` *Fund. Inf.* 2020 / *TCS* 2019 / *SOFSEM* 2013 & 2018, `Fernau–Paramasivan–Schmid` *JCSS* 2018, `Mráz–Průša–Wehar` *TCS* 2021, `Cécé–Giorgetti` *DLT* 2011, `Krtek–Mráz` *Fund. Inf.* 2016, `Otto–Mráz` *Acta Inf.* 2015, `Giammarresi` *IJFCS* 2011, `Průša–Mráz` *IJFCS* 2012, `Simjour` 2017 thesis).
- `HexagonMath` direct API skipped (`403` on bare `urllib`); `Zenodo` broad-text tail entries not paged; `DBLP`/`ECCC`/`MSN`/`GS` not queried.
