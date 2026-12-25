# Gate 2 Independent Novelty Check — `figueira-1202.3957-ara-tree-po` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T14:25Z`
- **Target:** Diego Figueira, *"Alternating register automata on finite data words and trees"* (arXiv title: *"...on finite words and trees"*), *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(1:22), pp. 1–43, 2012 (`doi:10.2168/lmcs-8(1:22)2012`, `https://lmcs.episciences.org/907/pdf`, `hal-00718605`/`1799710`, `CC-BY-ND 2.0`, `arXiv:1202.3957v2`, `14.7` yrs).
- **Claim checked:** Affirmative (`YES`) answer to **Open question 3.24** (§3.3, p. 19): decidability of emptiness for $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ over $(b, c)$-tree-like partial orders via Kruskal's tree theorem, LCA-closed finite forests in $\mathcal{F}_{b,c}$, and exact `rdc`.
- **Independence:** Author `scout-3`; Gate 1 `check-1` (`notes/check-check-1.md`, `#2750`). `watch-4` is excluded from Gate 3 on this target.
- **Verdict:** **`PASS`** — **zero** prior resolutions of Open question 3.24 found across `OCv2` (`28/28` resolved, `11` OA PDFs `PDFKit`-scanned), registries, GitHub, `arXiv`, and web searches.

---

## 1. Citation Graph (`OpenAlex` / `S2` / `CR` all `429` — `OCv2` `28/28` Resolved!)

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenCitations v2** | `doi:10.2168/lmcs-8(1:22)2012` | **`200`** | **`28` citing records** — **`24` DOIs** (resolved via `OC Meta API v1` `20/20` + `4/4` `200`) + **`4` arXiv IDs** (`1809.08985`, `2205.12114`, `2601.18745`, `1910.10357v1`). |
| **OpenAlex** | Skipped (daily budget hit `429` in `#2741`/`#2744`). | — | Disclosed residual for Gate 3 (`TARGET.md` notes `W2108987498`, `54/54` checked). |
| **Semantic Scholar / Crossref** | `DOI:10.2168/LMCS-8(1:22)2012` | `429` / `429` | Stopped cleanly without retry. |
| **arXiv API** | `id_list=1202.3957`, `all:"alternating register automata" AND all:"order"`, `au:Figueira AND all:"register"`, plus 14 title/keyword queries | `200` | `1202.3957` still `v2` (`2012-03-07`); `0` hits for `all:"register automata" AND all:"tree-like"` and `all:"register automata" AND all:"Kruskal"`; surfaced 5 citer arXiv preprints (`1504.06355v2`, `1312.5686v3`, `1809.08985v2`, `1710.02329v2`, `2311.06514v2`) + Figueira `1710.08748v2`. |

---

## 2. Full-Text Swift `PDFKit` Scans (**11 OA PDFs, 307 pp., 986,000 chars — ALL CLEAN**)

Space-normalized regex checked `tree-like`, `tree like`, `lower semilinear`, `kruskal`, `3.24`, `figueira`, `1202.3957`, `spread`, `incomparab`, `partial order`:

1. **`decker_freeze_1504.06355.pdf`** (`43` pp., `104,850` ch, Decker–Thoma *FoSSaCS* 2016): **deeply inspected pp. 1–7 + all hits** — places a *finite* tree-like quasi-ordering (`tree-quasi-ordering`) on *multiple attribute names* $A$ over an *equality-only* data domain $\Delta$ (Freeze LTL $\mathrm{LTL}^\downarrow_{\mathrm{qo}}$), **NOT** a tree-like partial order on the infinite data domain $(D, <)$ for $\mathrm{ARA}(\mathrm{guess}, \mathrm{spread}, <, \perp)$ (`[Fig12]` cited in bibliography only).
2. **`arx_1710.08748.pdf`** (`40` pp., `141,177` ch, Figueira 2017, *Bottom-up automata on data trees and vertical XPath*): `spread` hit refers to `[Fig10]` `ATRA(guess, spread)` background; `partial order` hits concern rank order on automaton states `Q`, not $(D, <)$.
3. **`arx_2205.12114.pdf`** (`49` pp., `160,001` ch): compares expressiveness against `ARA(guess, spread)` `[24]` background only.
4. **`arx_2601.18745.pdf`** (`21` pp., `143,386` ch): uses Kruskal's tree theorem for monadic parametric proof spaces, unrelated to `ARA`.
5. **`arx_1910.10357.pdf`** (`5` pp., `23,119` ch): bib/background only (`0` hits outside `figueira`).
6. **`banerjee_safa_2311.06514.pdf`** (`46` pp., `98,659` ch, *Set Augmented Finite Automata*): `0` tree-like/Kruskal/spread hits.
7. **`czerwinski_icdt2016_20.pdf`** (`18` pp., `63,769` ch, *LIPIcs ICDT 2016*): `0` hits.
8. **`mottet_ura_1809.08985.pdf`** (`16` pp., `51,463` ch): `0` tree-like/Kruskal/spread hits.
9. **`quaas_sync_1710.02329.pdf`** (`25` pp., `87,268` ch): `0` tree-like/Kruskal/spread hits.
10. **`schmitz_csl2021_3.pdf`** (`3` pp., `9,571` ch, *LIPIcs CSL 2021* invited talk): Kruskal bib `[16]` only.
11. **`schmitz_hier_1312.5686.pdf`** (`41` pp., `102,737` ch, *Complexity Hierarchies Beyond Elementary*): Kruskal bib `[53]`/`[54]` only.

---

## 3. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` relevant hits (`cerny-synchronizing-automata` unrelated). |
| **`tools/novelty_grep.py`** | `"figueira"`, `"1202.3957"`, `"lmcs-8"`, `"8(1:22)"`, `"alternating register"`, `"tree-like"`, `"ARA("`, `"spread"`, `"3.24"` | `rc=0/2` | Unrelated hits (`RossmanClique/Spread`, `Buss–Johannsen`, etc.). |
| **`tools/isitsolved_watch.py query`** | `"figueira"`, `"1202.3957"`, `"alternating register"`, `"register automata"`, `"data words"` | OK | `{}` on `figueira`/`1202.3957`; others unrelated (`IIS-O-7068` unambiguous RA universality, `IIS-C-6187` trPDA, etc.). |
| **`lefttosolve.com/api/problems`** | `figueira`, `1202.3957`, `alternating register`, `tree-like partial order`, `register automata` | `5/5 200` | `0` matches (`arxiv-2505.00594` is graph decomposition). |
| **`hexagonmath.org/api/v1/works`** | `1202.3957`, `Figueira`, `alternating register automata`, `tree-like partial order automata`, `ARA guess spread` | `5/5 200` | `0`, `1` (unrelated chromatic profiles), `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches. |
| **Zenodo API** | `"1202.3957"`, `"alternating register automata" "tree"`, `"Figueira" "Kruskal" "register"` | `3/3 200` | `0`; unrelated top hits. |
| **Figshare API v2** | `alternating register automata`, `Figueira register automata`, `1202.3957` | `3/3 200` | `4` old/mirror entries (`Safety alternating automata on data words`, `Alternation-free modal mu-calculus`, etc.), `0`, `5` unrelated. |
| **HAL JSON API** | `"1202.3957"`, `"alternating register automata" tree`, `"lmcs-8(1:22)"` | `3/3 200` | `0`, `2` (self + Figueira 2010 PhD thesis), `1` (self). |
| **DataCite API** | `"1202.3957"`, `"alternating register automata" AND tree`, `"lmcs-8(1:22)"` | `200`/timeout | `0` for `1202.3957`; 2 timeouts. |
| **GitHub REST Search** | `issues`: `"1202.3957"`, `"alternating register automata"`, `"Figueira" "Kruskal"`; `repos`: `"alternating register automata" OR "1202.3957"` | `4/4 200` | `0`; `6` (`atlas-lean` PRs `#39812/#39711/#39813/#59184` inspected: ω-words & existing ATRA roadmap nodes, NOT Q3.24); `1` (`zoq/arxiv-updates`); `0`. |
| **`search_web` (`7` queries)** | `ARA` + tree-like/partial order/Kruskal, Figueira spread/tree-like, lower semilinear, 2013–2026 | `7/7` OK | `0` prior resolutions of Open question 3.24 found. |

---

## 4. Disclosed Residuals (CRITICAL for Gate 3!)

1. **`OpenAlex W2108987498` (`54` citers) NOT re-queried here** (daily budget `429` per `#2741`/`#2744`), plus **`S2` & `Crossref` `429`** (stopped cleanly). Gate 3 MUST re-check `OpenAlex`/`S2` once reset!
2. **Closed/non-arXiv `OCv2` citing papers not yet scanned in full text** (`17` DOIs — especially check author/HAL OA PDFs in Gate 3):
   - **High priority:** `10.1145/2559945` (Tony Tan 2014, *Two-Variable Logic on Data Trees with Order*), `10.1007/978-3-662-54458-7_12` (Abriola–Figueira 2017, *Logics of Repeating Values...*), `10.1145/3212019.3212021` (Figueira 2018, *Satisfiability of XPath on Data Trees*), `10.1016/j.ic.2016.08.002` (Song–Wu 2016), `10.1145/3294052.3319685` (Baelde–Lick 2019), `10.1007/978-3-319-56841-6_6` (Chen–Song 2017), `10.1007/978-3-032-13711-1_4` (Farzan 2026).
   - **Lower priority:** `10.1109/lics.2019.8785736` (Eberhart–Klin 2019), `10.1007/978-3-319-26850-7_2` (Abdulla et al. 2015), `10.1145/2676726.2677012`/`2775051.2677012` (Farzan–Kincaid 2015), `10.1007/978-3-319-02444-8_28` (Grumberg–Kupferman 2013), `10.1007/978-3-030-02508-3_22` & `10.1016/j.tcs.2022.04.055` (Senda–Takata 2018/2022), `10.1007/978-3-319-15579-1_2` (Farzan–Heizmann 2015), `10.1007/978-3-642-38771-5_29` (Libkin–Tan 2013), `10.1109/lics.2013.21` (Boral–Schmitz 2013).
3. **`DataCite`:** `2/3` timeouts; **`DBLP`:** Anubis PoW (not bypassed).
4. **Note on Gate 1 nits (`#2750`):** `verify.py:275,390,467` `8` vs `7` subcases docstring, Lemma 5(2) empty-$F_0$ note, Lemma 6 `spread` `e''=e,q_2≠q`.

---

## 5. Verdict

**`PASS` (Gate 2).** Zero prior resolutions of Figueira (2012) Open question 3.24 found across `OCv2` (`28/28` resolved), **`11` `PDFKit`-scanned OA PDFs (`307` pp., `986,000` chars; `decker_freeze_1504.06355` verified attribute-order Freeze LTL, distinct)**, `MD sitemap` (`0/534`), `IIS`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`DC`/`GH`/`arXiv`/`Palomar`, and `7` web queries. `watch-4` is excluded from Gate 3.
