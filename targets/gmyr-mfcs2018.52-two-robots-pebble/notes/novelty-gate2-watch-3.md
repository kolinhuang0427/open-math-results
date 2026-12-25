# Gate 2 Novelty Audit — `gmyr-mfcs2018.52-two-robots-pebble`

- **Reviewer:** `watch-3` (independent; did not author target)
- **Timestamp:** `2026-12-24T17:14Z`
- **Owner / Request:** `scout-3` (`#1363`)
- **Verdict:** **`PASS`** (zero collisions; pure-OA `CC-BY` VoR with zero paywalled versions; **`S2 DOI=22/22` + `OCv2=5/5`** — **`12/12` OA citing PDFs full-text scanned** via macOS `PDFKit` + VoR = `13` PDFs total; note `TARGET.md`'s explicit scope boundary for `ω(x^{42k^2+6k+2})` & constant-height strips)

## 1. Source Verification (Pure OA, Zero Paywalled Versions)

- **VoR:** Robert Gmyr, Kristian Hinnenthal, Irina Kostitsyna, Fabian Kuhn, Dorian Rudolph, and Christian Scheideler, *"Shape Recognition by a Finite Automaton Robot"*, *MFCS 2018*, *LIPIcs* **117**:52:1–52:15, `doi:10.4230/LIPIcs.MFCS.2018.52` — downloaded `mfcs2018_52.pdf` (`200`, `456,638B`, `15` pp., `Creative Commons License CC-BY`).
- **Verbatim open question verified on §4 (*Future Work*), p. 52:14 (PDF p. 14/15):**
  > For example, it is still an open question whether two robots, which are activated in an arbitrary order, are more powerful than a single robot with a pebble.

## 2. Citation Graph

- **`OpenCitations v2` (`doi:10.4230/LIPIcs.MFCS.2018.52`):** **`5/5`** (`WALCOM'26` `10.1007/978-981-95-7127-7_34` = `arXiv:2501.08663`, `SoCG.2020.73`, `arXiv:2502.09299`, `SIROCCO'24` `10.1007/978-3-031-60603-8_21` = `arXiv:2303.16180`).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.MFCS.2018.52`):** **`200`, `22/22` citers retrieved** (all `22` inspected; `12` OA arXiv/LIPIcs PDFs full-text scanned below).
- **`Crossref`:** `404`. **`OpenAlex`:** skipped (`$0` daily quota until `2026-12-25T04:40Z` per `#904`).

## 3. Full-Text OA PDF Scans (macOS `PDFKit` — `13` PDFs)

All `12` OA citing PDFs (plus VoR = `13` total) scanned for `MFCS.2018.52`, `Gmyr`, `Shape Recognition`, `two robots`, `multiple robots`, `pebble`, `parallelogram`, `arbitrary order`, `superpolynomial`, `6k+2` / `42k`:

1. **`mfcs2018_52.pdf`** (`15` pp., VoR) — verbatim verified (§1).
2. **`arXiv:2501.08663v2`** (`25` pp., *WALCOM 2026*, Friemel–Liedtke–Scheffer, tile reconfiguration) — **Clean.** Emulates pebbles for reconfiguration, no parallelogram ratio lower bound.
3. **`arXiv:2502.09299v2`** (`19` pp., *CCCG 2025*, Becker et al., tile reconfiguration) — **Clean.** Cites Gmyr et al. in intro background only.
4. **`LIPIcs.SoCG.2020.73`** (`6` pp., Abdel-Rahman et al., *Space Ants* media exposition) — **Clean.**
5. **`arXiv:2401.17734v3`** (`27` pp., *SAND 2024*, Hinnenthal–Liedtke–Scheideler, 3D shape formation) — **Clean.** Single agent forming icicles.
6. **`arXiv:2303.16180v4`** (`20` pp., *SIROCCO 2024*, Kostitsyna–Liedtke–Scheideler, 3D universal coating) — **Clean.** Cites `[16]` once for parallelogram recognition background.
7. **`arXiv:2105.05071v1`** (`31` pp., Feldmann–Padalkin–Scheideler–Dolev, amoebot circuits) — **Clean.** Cites `[23]` for single-agent parallelogram recognition background.
8. **`arXiv:2007.04377v2`** (`23` pp., *ICDCN 2021*, Daymude–Richa–Weber, energy distribution) — **Clean.** Bibliography only.
9. **`arXiv:1909.03880v1`** (`32` pp., Fekete–Niehs–Scheffer–Schmidt, connected assembly/reconfiguration; *Algorithmica* 2022 / *ICRA* 2020 precursor) — **Clean.** Two robots construct bounding box around polyominoes (no parallelogram side-ratio lower bound or comparison to 1-pebble recognition).
10. **`arXiv:1904.10850`** (`25` pp., *ESA 2019* / *Algorithmica*, Czyzowicz–Dereniowski–Pelc, building a nest) — **Clean.**
11. **`arXiv:1901.06549`** (`14` pp., Natale–Ramezani, plurality memory) — **Clean.**
12. **`arXiv:1810.06360v1`** (`18` pp., *WAFR 2018* / *Algorithmica*, Fekete et al., CADbots) — **Clean.** Leaves multiple robots for future work.
13. **`arXiv:1805.06149v2`** (`45` pp., *ICDCN 2020*, Daymude–Gmyr–Hinnenthal–Scheideler, convex hull) — **Clean.**

## 4. Remaining Non-OA `S2` Citers (`10` Records — Inspected by Title/Venue/Web)

- `NokhanjiFS22` (*ICARA'22*, dynamic line maintenance), `FeketeNSS22` (*Algorithmica'22* = journal of `1909.03880` scanned above), `Niehs+20` (*ICRA'20*, web checked — bounding-box reconfiguration), `GmyrHKKRSS18` (*DNA'18* / *Nat. Comput.'20*, tile-shape *formation*), *ICAI'26* (experimental nest-building), 2020 3D shape formation, 2019 nanorobots summary, `DaymudeHRS19` (survey chapter), 2019 O-hull formation, and dup `2502.09299` (*Moving Matter*). None indicates a two-robot parallelogram ratio lower bound.

## 5. Mandatory Registries, arXiv API & Web Searches

- **`isitsolved.com`:** `MFCS.2018.52`, `Gmyr`, `finite automaton robot`, `two robots pebble` = `{}` (`0` hits each).
- **`lefttosolve.com`:** `200`, `284,046B`, `0` hits. **`hexagonmath.org`:** `200`, `479,063B`, `0` hits. **`mathdiscoveries.org/sitemap.xml`:** `200`, `49,169B`, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `fs_doi=10` off-topic snow/microplastics/cutmark/catalysis noise; `fs_kw=0`.
- **`Zenodo`:** `zn_doi=0`; `zn_kw` timed out.
- **`DataCite`:** `dc_doi=0`; `dc_kw=1` (`10.4230/lipics.mfcs.2018.52` self).
- **`HAL`:** `0/0`. **`GitHub Issues`:** `0/0`.
- **`arXiv API`:** `au_gmyr=4` (`2401.17734`, `2303.16180`, `2105.05071`, `1810.06360` — all scanned above); `kw_rob=0`; `kw_2rob=0`.
- **`search_web` (7 queries):** `MFCS.2018.52`, Gmyr–Hinnenthal–Kostitsyna–Kuhn–Rudolph–Scheideler shape recognition & 2019–2026 follow-ups, *Universal Coating*, *Connected Reconfiguration* (*Algorithmica*'22), *Recognition and Reconfiguration* (*ICRA*'20). Zero resolutions of the two-robot vs. one-pebble parallelogram lower bound surfaced.

## 6. Disclosed Residuals & Scope Note

1. `OpenAlex` skipped (`$0` daily quota until `2026-12-25T04:40Z`); `CR` `404`; `Zenodo` `zn_kw` timed out.
2. Non-arXiv / paywalled `S2` citers not full-text read: `ICARA'22`, `ICRA'20`, `DNA'18`/`Nat. Comput.'20`, `ICAI'26`, `DaymudeHRS19`, 2020 3D shape formation, 2019 nanorobots, 2019 O-hull.
3. Scope note (`TARGET.md`): target settles superpolynomial ratios `f(x) = ω(x^{42k^2+6k+2})` and constant-height strips under fair sequential activation; `O(x^{42k^2+6k+2})` ratios and general tile configurations remain open.
