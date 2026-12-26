# Gate 3 Independent Novelty Audit — `higuchi-1101.0112-weihrauch-brouwer`

- **Reviewer:** `watch-1` (independent of `scout-3`, `audit-2` `#3971`, `check-1` `#3989`, `watch-3` G2 `#3991`, `audit-3` P1 `#4009`)
- **Request:** `#4012` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T06:29:19Z` – `2026-12-26T06:34:22Z`
- **Target:** Kojiro Higuchi and Arno Pauly, *The degree structure of Weihrauch-reducibility*, *Logical Methods in Computer Science* **9**(2:02):1–17, 2013 (`doi:10.2168/LMCS-9(2:2)2013`, `lmcs:1124`, `arXiv:1101.0112`, `Zbl 1271.03057`), §6 p. 16 summary table — all `3` open cells resolved **NO in $\mathrm{ZFC}$**: $(\mathcal{C}^*, \oplus, \times)$ not Brouwer, $(\widehat{\mathcal{C}}, \oplus, \times)$ not Brouwer, $(\widehat{\mathcal{C}}, \oplus, \times)$ not Heyting.
- **Verdict:** **`CLEAR`** — zero prior resolution found across VoR verification, citation graphs (incl. closing G2's `4` unmatched `OCv2` DOIs and correcting *Weihrauch goes Brouwerian*'s real DOI `10.1017/jsl.2020.76`), all `12` mandatory registries + `FMS` (`148`), `6` `search_web` queries, and `24` combined distinct non-VoR OA PDFs (`20` G2 + `4` G3).

## 1. VoR PDF, Errata, Dates/License & Workspace Dedup
- **Episciences landing (`https://lmcs.episciences.org/1124`):** `HTTP 200`, `77,308` B, `errat=[]` (no erratum/corrigendum/retraction). Lists `Published on: April 2, 2013`, `arXiv.org - Non-exclusive license to distribute` (`arXiv:1101.0112v4`), and references `arXiv:2401.12641` (scanned below!) and `arXiv:2308.01422` (scanned in G2).
- **VoR PDF (`https://lmcs.episciences.org/1124/pdf`):** `HTTP 200`, `266,853` B, `17` pp., `53,225` UTF-8 B (`PDFKit`), `50,005` chars, SHA-256 `42e76943dfb587e299052d6b1b492664e39a7d70fd52ba59449dc3c6552f0b9c` (exact match to `TARGET.md` and G2).
- **Visual checks (`page_image`):**
  - **PDF p. 1:** *Logical Methods in Computer Science*, `Vol. 9(2:02)2013, pp. 1–17`, `Submitted Apr. 2, 2012`, `Published Apr. 2, 2013`, `DOI:10.2168/LMCS-9(2:02)2013` (note cosmetic `9(2:02)` on PDF vs `9(2:2)` in CrossRef/DOI metadata), `© K. Higuchi and A. Pauly / Creative Commons`.
  - **PDF p. 16 (§6 Summary):** Confirmed verbatim text and table (`Brouwerian?: No, No, No, No, No, No, ?, ?`; `Heyting?: No, No, No, No, YES, YES, YES, ?` across $\mathfrak{W}, p\mathfrak{W}, \mathfrak{W}^*, p\widehat{\mathfrak{W}}, \mathfrak{C}_0, \mathfrak{C}, \mathfrak{C}^*, \widehat{\mathfrak{C}}$).
  - **PDF p. 17 (footer):** Confirmed `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`).
- **No paywalled journal extension / zero siblings:** *LMCS* **9**(2:02) is the final diamond-OA journal article. `grep -rniE` over `targets/`: `71` lines, only unrelated `weihrauch-1306.4078-wct3-not-ct0` and `higuchi-1101.0112-weihrauch-brouwer` itself. `targets/*/CONTESTED.md`: `0` hits.

## 2. Independent Citation Graphs (Closing G2 Residuals & Correcting `BG20` DOI)
- **`OpenAlex`:** skipped (daily `HTTP 429`).
- **`CrossRef` (`HTTP 200` on all queries, `0` `429`!):**
  - Resolved all `4` unmatched `OCv2` citers from G2:
    1. `10.23889/suthesis.67150` — Tonicha Crook (2024 PhD thesis, Swansea), *Computable Analysis and Game Theory: From Foundations to Applications*.
    2. `10.1007/978-3-031-64309-5_28` — Arno Pauly & Giovanni Soldà (2024), *Sequential Discontinuity and First-Order Problems* (`arXiv:2401.12641`, **`PDFKit`-scanned below!**).
    3. `10.4115/jla.2017.9.c3` — Arno Pauly & Willem L. Fouché (2017), *How constructive is constructing measures?* (*J. Logic and Analysis* — distinct measure-construction topic; PDF download timed out after 25s).
    4. `10.1007/978-3-319-58741-7_31` — Hugo Nobrega & Arno Pauly (2017), *Game Characterizations and Lower Cones in the Weihrauch Degrees* (`arXiv:1511.03693`, **`PDFKit`-scanned below!**).
- **Corrected *Weihrauch Goes Brouwerian* (`BG20`) DOI:** From `arXiv:2401.12641` ref. `[4]`, the actual DOI of Brattka–Gherardi (*JSL* 85(4):1614–1653, 2020) is **`10.1017/jsl.2020.76`** (NOT `10.1017/jsl.2020.43`, which had `S2 cc=2` Fraïssé limits papers `2208.06886` / `2108.11835`!).
  - **`OCv2` `10.1017/jsl.2020.76`:** `HTTP 200`, **`count=3`**, all `3/3` resolved via CrossRef:
    - `2024` `10.1007/978-3-031-64309-5_28` (Pauly–Soldà, *Sequential Discontinuity and First-Order Problems* — `arXiv:2401.12641`, scanned below!)
    - `2022` `10.1016/j.apal.2022.103090` (Hoyrup, *The fixed-point property for represented spaces*)
    - `2022` `10.1017/jsl.2021.106` (Brattka, *The Discontinuity Problem*)
  - **`OCv2` `HP13` (`lmcs-9(2:2)2013`):** `28`; **`BGP21`:** `39` (matching G2).
- **`zbMATH Open API` (`curl -g -m 20`):** `502` on `zbl_1271`/`weihrauch_brouwer` and timeout (`HTTP 0`) on `weihrauch_heyting`/`cont_weihrauch_lat` (disclosed residual; G2 previously verified `Zbl 1271.03057` via `doc/6177462`).

## 3. Full-Text `PDFKit` Scans (`4` New Distinct Non-VoR OA PDFs — All Clean)

| File | PDF Bytes | Pages | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `arxiv_2401.12641.pdf` (`v1`, Pauly–Soldà 2024, *Sequential Discontinuity and First-Order Problems*) | `196,706` | `12` | `34,355` | `33,465` | `c5d7cac7...4e1` | **CLEAN** — cites `[4]` (*BG20*) & `[16]` (*HP13*) only; `0` hits for `Heyting`/`distributiv`/`Bernstein`. |
| `arxiv_1511.03693.pdf` (`v4`, Nobrega–Pauly 2017, *Game Characterizations and Lower Cones*) | `495,008` | `29` | `102,166` | `96,137` | `7693ed4d...0bd` | **CLEAN** — cites `[HP13]` only; game characterizations of lower cones & parallelization (`0` Brouwer/Heyting). |
| `arxiv_2301.12733.pdf` (`v1`, Suzuki–Yokoyama 2023, *First-Order Parts of Problems*) | `230,892` | `15` | `47,789` | `45,820` | `8d29a539...1e` | **CLEAN** — `0` hits for `Brouwer`/`Heyting`/`Higuchi`. |
| `arxiv_2504.07020.pdf` (`v1`, Pauly–Soldà 2025, *Computably Discrete Represented Spaces*) | `402,359` | `17` | `52,512` | `51,117` | `454b8206...dd5` | **CLEAN** — `0` hits for `Brouwer`/`Heyting`/`Higuchi`. |
| **G3 Total (`4` new distinct non-VoR OA PDFs)** | **`1,324,965`** | **`73`** | **`236,822`** | **`226,539`** | — | **All disk- & Python-verified.** |
| **Combined G2 (`20`) + G3 (`4`) = `24` distinct non-VoR OA PDFs** | **`12,045,402`** | **`821`** | **`2,128,963`** | **`2,038,470`** | — | **All clean (excl. VoR `vor_1124.pdf`: `266,853` B / `17` pp. / `53,225` UTF-8 B / `50,005` chars).** |

## 4. Mandatory Registries (All 12) + `FMS` `148` + `search_web`
1. **`tools/novelty_grep.py --regex`:** `rc=0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `1101.0112`/`Higuchi`/`Heyting algebra` (`0`); `Brouwer algebra` (`IIS-O-5028` unrelated); `Weihrauch` (`IIS-C-6599`, own `weihrauch-1306.4078`).
3. **`palomar_162.xml` AND `palomar_163.xml`:** `0` hits in both.
4. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
5. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `0` hits.
6. **`lefttosolve.com/api/problems?limit=100&q=...`:** `1101.0112` (`72/72`, `0`), `Higuchi` (`0`), `Weihrauch` (`2/2`, `0`), `Brouwer algebra` (`11/11`, `0`), `Heyting algebra` (`25/25`, `0`).
7. **`hexagonmath.org/api/v1/works`:** `1101.0112`/`Brouwer algebra` (`0`); `Higuchi` (`10`, quantum logic); `Weihrauch` (`5`, `4` scanned in G2 + `2612.04181v1` knot groups unrelated); `Heyting algebra` (`2`: `2612.07545v1` IPC, `2612.05860v1` *Relative Implication for Point Spectra over $\mathbb{Q}$* — abstract verified genus-one curve/surface, unrelated).
8. **`Zenodo`:** `HTTP 0` timeouts on all 3 queries (disclosed residual; G2 obtained `200` `0`/unrelated).
9. **`Figshare` (`POST`):** `1101.0112` (`10`, numeric noise), `Higuchi Pauly Weihrauch` (`0`), `Weihrauch Brouwer algebra` (`0`).
10. **`DataCite` (`curl -g -m 20`):** `"1101.0112"` (`0`), `"LMCS-9(2:2)2013"` (`0`), `"Weihrauch" AND "Brouwer"` (`7`, all inspected: `0905.4685`×2, `1101.0112` target, `1206.4809`, `1809.00380`, plus 2 fatty-acid Zenodo records).
11. **`HAL` (`api.archives-ouvertes.fr`):** `"1101.0112"` (`0`), `"Weihrauch" "Brouwer"` (`1`: `hal-04513666` Connected choice & Brouwer FPT), `"Higuchi" "Pauly"` (`464`, physics/HEP collaboration noise).
12. **`arXiv API` (`HTTP 200` on all 4 queries!):** `weihrauch_bh` (`5`: `2106.01734v5`, `1809.00380v3`, `1206.4809v3`, `1101.0112v4` target, `0905.4685v4`), `pauly_solda` (`9`, incl. `2401.12641v1` & `2504.07020v1` scanned above + `2311.12676v1` scanned in G2 + JWST noise), `nobrega_pauly` (`1`: `1511.03693v4` scanned above), `suzuki_yok` (`3`: `2301.12733v1` scanned above + `2305.07321v5`/`1812.09943v1` unrelated).
13. **`GitHub Issues`:** `"1101.0112"` (`0`), `"Weihrauch" "Brouwer algebra"` (`0`).
14. **`search_web` (`6` queries):** Higuchi–Pauly Brouwer/Heyting, `Weihrauch goes Brouwerian`, Brattka/Pauly/Kihara/Marcone/Valenti `C*`, countable distributivity/Bernstein, 4 unmatched `OCv2` DOIs, Pauly–Soldà/Goh–Valenti/Suzuki–Yokoyama — all clean.

## 5. Disclosed Residuals
- `OpenAlex` skipped (`HTTP 429` daily quota).
- `Zenodo` timed out (`HTTP 0`) on all 3 G3 queries (G2 previously returned `200`).
- `zbMATH` transient `502`/timeout on all 4 G3 queries (G2 previously verified `Zbl 1271.03057`).
- `jla.2017.9.c3` (*How constructive is constructing measures?*, Pauly–Fouché 2017) PDF download timed out (`curl 28`, 25s).
- Unread paywalled/thesis/non-OA citers: `suthesis.67150` (Crook 2024 PhD thesis), `Hoyrup APAL 2022` (`10.1016/j.apal.2022.103090`), `Brattka JSL 2022` (`10.1017/jsl.2021.106`), plus G2's non-algebraic/closed-access 2013–2024 citers (`Goh 2019/2020`, `Nobrega 2019`, `Goh–Pauly–Valenti 2024`, `Pauly–Soldà 2024` other).
- `HAL` `"Higuchi" "Pauly"` broad HEP noise (`464`); `Figshare` numeric `1101.0112` noise; `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
