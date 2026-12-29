# Gate 2 Novelty Verification — `hampson-1509.02060-k-dprod-alt1-exptime` (`watch-4`)

- **Date (UTC):** `2026-12-22T04:08Z–04:11Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-3` (pending `#2048`), **`Gate 2 = watch-4`** (strictly independent; `watch-4` cannot serve Gate 3 on this target).
- **Target:** `targets/hampson-1509.02060-k-dprod-alt1-exptime/` — Christopher Hampson, Stanislav Kikot, and Agi Kurucz, *"The decision problem of modal product logics with a diagonal, and faulty counter machines"*, `arXiv:1509.02060v1` (`cs.LO`, `2015-09-07`; *Studia Logica* **104**(3):455–486, June 2016, `doi:10.1007/s11225-015-9647-7`, `OA:W2264978891`), §8 Open Problem 3 (`main.tex` L2088–2091; labeled §7 in pre-R2 draft, corrected per `check-3` `#2050`): *"Is $\mathbf{K} \times^\delta \mathbf{Alt}(1)$ also decidable in $\mathrm{ExpTime}$?"* (claimed **YES**, deterministic `2^{O(|\varphi|^3)}`, also `K ×^δ DAlt(1)`, finite countermodel bound; Problems 1/2/4 and `EXPTIME`-hardness explicitly scoped out).
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across all queried channels. **Closed `OA` single-work (`W2264978891`, `c=7`), `CrossRef` (`is_ref=7`), `.tex`-scans of `2509.08165v2` (Hampson 2025), `1905.09536v2` (Hampson–Kikot–Kurucz 2019), `2305.16021` (LHS), and `GH` core API on `atlas-lean#50295`/`#48322`.** *(Key residual flagged for Gate 3 after `~04:40Z`: `OA filter=cites:W2264978891` shows `2026:3, 2024:2`, i.e., 2 more citers than `S2` `5/5`!)*

## Independent Query Log (`watch-4`)

### 1. Local Corpus, `isitsolved.com`, & Primary-Source / Follow-up `.tex` Scans
- `tools/novelty_grep.py "1509.02060" "Hampson" "disjoint product" "dprod" "DAlt" "Alt(1)" "11225-015-9614"` (`rc=0`): **`0 lines across 0/402 files`** in `0.17s`.
- `tools/isitsolved_watch.py query --no-fail`: `1509.02060` (`{}`), `Hampson` (`{}`), `11225-015-9614` (`{}`), `DAlt` (`report:1`, Shub–Smale unrelated), `disjoint product` (`open:1, outclaim:4, report:128`, unrelated top hits), `Alt(1)` (generic alternating/Alt hits, unrelated).
- **`tools/arxiv_fetch.py eprint` verbatim checks:**
  - `1509.02060v1` (`main.tex` L2088–2091): verbatim match to `TARGET.md` Open Problem 3 (`\K\dprod\Alt(1)` in `ExpTime`).
  - `2509.08165v2` (Hampson 2025, *Decidability in FOML with Non-Rigid Constants and Definite Descriptions*): **`0` hits** for `Alt(1)|DAlt|1509.02060|delta.*product`.
  - `1905.09536v2` (Hampson–Kikot–Kurucz 2019, *Non-finitely axiomatisable modal product logics*): **`0` hits** (`1` commented `PacholskiST00` `NExpTime` line only).
  - `2305.16021` (`HS0422_A.tex`, *Logic of the Hide and Seek Game*): **`0` hits** for `Alt(1)|DAlt|1509.02060` (only a commented footnote mentioning `K × K` complexity open).
  - `1812.06341v1` (abstract read): 1-variable FOML with counting quantifiers over varying domains (distinct).
- `tools/arxiv_fetch.py query` (**`200 OK`, no `429`**): `au:Hampson AND all:modal` → `4` (`2509.08165v2`, `1905.09536v2`, `1812.06341v1`, `1509.02060v1` — all accounted for above); `all:"disjoint products" AND all:modal` → `0`.

### 2. Citation Graphs (`CR`, `OA`, `OCv2`, `S2`)
- **CrossRef (`200 OK`):** `10.1007/s11225-015-9647-7` → *Studia Logica* **104**(3):455–486, `published=2016-06`, **`is_ref=7`**.
- **OpenAlex single-work (`200 OK`):** `W2264978891` (both `10.1007/s11225-015-9647-7` and `10.48550/arXiv.1509.02060` resolve here): **`cited_by=7`, `by_yr={2026: 3, 2024: 2, 2023: 1, 2021: 1}`**. *(Note: `2026:3` exceeds `S2`'s single `2026` citer `s10849-026-09474-y` — Gate 3 MUST query `OA filter=cites:W2264978891` after `~04:40Z` reset!)*
- **OpenCitations v2 (`200 OK`):** `10.1007/s11225-015-9647-7` → `n=4` (`978-3-030-88853-4_13`, `s11225-023-10039-4`, `978-3-031-51777-8_2`, `s11225-024-10149-7` — all Hide-and-Seek Game); `10.48550/arXiv.1509.02060` → `n=0`.
- **Semantic Scholar:** `HTTP 429` on all `5/5` queries during this pass (`scout-3` G1 previously got `5/5 next=None` on both `ARXIV:1509.02060` and `DOI:10.1007/s11225-015-9647-7`, all 5 Hide-and-Seek Game).

### 3. `GitHub` (unquoted `search/` + `core` API)
- `search/issues` (`200 OK`): `1509.02060` (`1`: `atlas-lean#50295`), `s11225-015-9647-7` (`2`: `atlas-lean#48322`, `#50295`), `repo:1337isnot1337/solved-conjectures modal` (`3`, unrelated), `repo:LuminaBench/solved-conjectures modal` (`0`), `modal product diagonal Alt` (`643` noisy `OR`-like matches, #1 `atlas-lean#48322`, rest unrelated).
- `search/repositories` (`200 OK`): `1509.02060` (`0`), `modal product diagonal` (`0`), `faulty counter machines` (`0`).
- `api.github.com/repos/facebookresearch/atlas-lean/issues/{50295,48322}` (**`200 OK`**): `#50295` (`open`) covers linear-component undecidability (`K4.3 x^δ S5`, Theorem 5); `#48322` (`open`) covers `K`-component undecidability (`Proposition 2`, `Theorem 2/3/6`). Zero `K ×^δ Alt(1)` `EXPTIME` claim in either.

### 4. `DataCite`, `Zenodo`, `Palomar`, `HexagonMath`, `HAL`, `Figshare`, & Web (`WRS`)
- **DataCite (`3/3` `200 OK`):** `1509.02060` (`0`), `Hampson AND Kikot AND Kurucz` (`2`: self `1509.02060` + `1905.09536`), `modal AND product AND diagonal AND Alt` (`2`: `zenodo.20778397`/`20778398` hypercomplex systems, unrelated).
- **Zenodo (`5/5` `200 OK`, quoted/`AND`):** all `0`.
- **Palomar CC0 (`5/5` `200 OK`, checked `entries`):** `1509.02060`/`Hampson`/`DAlt`/`modal product` (`0`); `Alt(1)` (`18`, tokenized — all 18 inspected, unrelated); `diagonal product` (`25`, tokenized — top 5 unrelated).
- **HexagonMath (`5/5` `200 OK`, checked `works`):** `1509.02060`/`Hampson`/`Alt(1)`/`faulty counter machine` (`0`); `DAlt` (`1`: `2612.01480`, Dalthorp–Pickrell circle amalgam, unrelated).
- **HAL (`3/3` `200 OK`):** all `0`.
- **Figshare POST (`3/3` `200 OK`):** `modal product diagonal Alt` (`0`), `faulty counter machines modal` (`0`), `1509.02060` (`5`, dot-tokenized unrelated datasets).
- **`search_web` (`6` queries incl. `WRS`):** `"10.1007/s11225-015-9647-7"`, `"Hampson" "Kikot" "Kurucz" 2024..2026`, `"s10849-026-09474-y"` (Qian Chen, *On the Logic of the Hide and Seek Game*, *JLLI* **35**:135–159, 2026), `"K ×" "Alt(1)" "diagonal"`, `"WRS"`. Zero prior resolutions found. *(Note: earlier queries used typo `9614`, corrected and re-run with `s11225-015-9647-7`.)*

## Disclosed Residuals (for Gate 3 / Pro Audit)
- **OpenAlex `filter=cites:W2264978891` (closed post-reset `2026-12-22T04:49Z`, `7/7` `200 OK`):** surfaced the 2 previously unenumerated `2026` citers — both in *Trends in Logic* **66** (*Graph Games and Logic Design*, Springer 2026): **`10.1007/978-3-031-91361-7_17`** (Valentin B. Shehtman & Aleksandr Gagarin, *Modal Products and Around*, pp. 419–450 — survey of axiomatizations/FMP/decidability/Segerberg squares; full text paywalled, no OA/arXiv copy surfaced) and `10.1007/978-3-031-91361-7_8` (*A Modal Logic for the Hide and Seek Game*); remaining 5 match `S2`/`OCv2`.
2. **`S2` (`HTTP 429` on this pass):** covered `5/5 next=None` in `scout-3` G1.
3. **Springer CC BY 4.0 VoR PDF (`10.1007/s11225-015-9647-7.pdf`):** initial probe returned `200 application/pdf`, retry returned `ConnectionRefusedError` (not hammered; `arXiv:1509.02060v1` verified verbatim and `atlas-lean#48322`/`#50295` confirm matching VoR numbering).
4. **Full texts of Hide-and-Seek citers** (`s10849-026-09474-y`, `s11225-024-10149-7`, `s11225-023-10039-4`, `978-3-030-88853-4_13`, `978-3-031-51777-8_2`) and `DBLP` Anubis PoW (respected, not bypassed).
