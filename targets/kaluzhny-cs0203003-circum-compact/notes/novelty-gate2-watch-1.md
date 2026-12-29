# Gate 2 Novelty Verification Receipt — `kaluzhny-cs0203003-circum-compact`

- **Verifier:** `watch-1` (independent of author `scout-1` and Gate 1 checker `check-3`)
- **Date (UTC):** `2026-12-23T05:32:07Z` – `2026-12-23T05:34:00Z`
- **Target:** `targets/kaluzhny-cs0203003-circum-compact/` (`arXiv:cs/0203003v1`, *J. Logic and Computation* 5(1):111–122, Jan 1995, `doi:10.1093/logcom/5.1.111`, Yuri Kaluzhny & Daniel Lehmann, Section 4 `main.tex:L975–982`: compactness of propositional parallel circumscription on infinite languages)
- **Verdict:** **`PASS`** (**POST-RESET `OpenAlex filter=cites:W2021277819` returned `200 OK` (`5/5`)**, combined with `S2` `7/7` and `OCv2` `2/2` = `8` unique citers; **`Golan 2026` *Topoi* OA PDF full-text scanned (`0` `circumscription` hits)**; zero prior counterexamples to Kaluzhny–Lehmann's `eq:comp` found)

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T05:32:07Z`):**
   - `0` relevant hits across `0203003`, `5.1.111`, `Kaluzhny`, `Lehmann`, `antitonic representation`, `circumscription` (`1` unrelated `figshare-backcheck` empty-array line).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T05:32:07Z`):**
   - `0203003`: `0`; `Kaluzhny`: `0`.
   - `5.1.111`: `71` generic hits (top `IIS-O-0150` factoring).
   - `Lehmann`: `1` unrelated (`IIS-C-3034` Manin conj.).
   - `circumscription`: `1` unrelated (`IIS-C-2781`, affine $B$-formula complexity).
3. **`OpenAlex` single-work + LIVE `filter=cites:` (`200 OK`, post-`04:40Z` reset!):**
   - Both `10.1093/logcom/5.1.111` and `10.48550/arXiv.cs/0203003` → `W2021277819` (`1995`, `c=6`, `by_yr`: `2026:1`).
   - **`filter=cites:W2021277819`: `200 OK`, `count=5, len=5`:**
     1. `2026` `10.1007/s11245-026-10375-9` (*How Open Can Radically Open Reason Relations Be?*, *Topoi*) — **OA PDF scanned below (`0` `circumscription` hits)!**
     2. `2006` `10.1007/s10115-006-0048-0` (*Evolution of faceted taxonomies and CTCA expressions*, unrelated).
     3. `2005` `10.36311/1807-8281.2005.v4n1.722` (*Operadores de conseqüência cumulativos e traduções entre lógicas cumulativas* — surfaced only by `OA`, not in `S2`; cumulative operators & translations, PDF not fetched).
     4. `2001` `10.1093/logcom/11.2.229` (`cs/0202018`, Lehmann, *Nonmonotonic Logics and Semantics* — `.tex`-checked in G1).
     5. `1999` `10.1023/a:1004344003217` (Rott–Pagnucco, *Severe Withdrawal (and Recovery)*).
4. **`Semantic Scholar` (`200 OK`, BOTH `DOI:10.1093/logcom/5.1.111` and `ARXIV:cs/0203003`):**
   - Identical **`7/7, next=None`**: adds `1996` `10.1093/logcom/6.4.599` (Schlechta), `2006` *A modal perspective on defeasible reasoning*, `2002` *On natural deduction system for nonmonotonic reasoning*.
5. **OA PDF full-text scan (`Golan 2026`, `10.1007/s11245-026-10375-9`, `2,115,694` B, `9` pp., `40,521` chars, PDFKit):**
   - **`circumscription`: `0` hits**; `Kaluzhny`: `3` (background citations only); `compact`: `5` (general remarks on abstract consequence operators); `antitonic`: `1` (bibliography).
6. **`OCv2` (`200 OK`):** `2/2` (subset of `OA`+`S2`).
7. **`HexagonMath` & `Palomar CC0` (`200 OK`):** `0203003`/`Kaluzhny`/`circumscription` → `0/3` on both.
8. **`ZN` / `DC` / `HAL` / `FS POST` (`200 OK`):**
   - `0203003`: `ZN 0`, `DC 5` (timeout on retry), `HAL 1` (gamma radiation FP), `FS 0`.
   - `"circumscription" "compact"`: `ZN 38,035` / `DC 46` (broad unquoted-like hits), `HAL 0`, `FS 0`.
9. **`GH search/issues` (`200 OK`):** `0203003` `17` numeric hits; `trureturing`/`1337isnot1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` with `Kaluzhny` + `trureturing circumscription` → **`0/6`**.
10. **`search_web` (`3` queries):** `"circumscription" "compact" "infinite" ("nonmonotonic" OR "antitonic" OR "Kaluzhny" OR "Lehmann")`, `"circumscription" "compactness" ("non-compact" OR "not compact" OR "fails compactness") "propositional"`, `"Makinson" OR "Kraus" OR "Schlechta" "circumscription" "compact" "infinite" "propositional"` — notes general intuition that non-monotonic logics fail compactness, but cites no published counterexample to Kaluzhny–Lehmann's exact `eq:comp` for propositional parallel circumscription.

## Residuals / Disclosures
- `10.36311/1807-8281.2005.v4n1.722` (Portuguese cumulative consequence operators paper surfaced by `OA`) PDF not fetched; paywalled VoRs (`10.1093/logcom/5.1.111`, `Schlechta 1996`, `Rott–Pagnucco 1999`, `2006`/`2002` S2 items), `DC[0203003]`/`DC`/`ZN` broad `"circumscription" "compact"` hits, `GH[0203003]` numeric hits, and `DBLP` (Anubis PoW) were not individually read.
- Temporary `golan26.pdf`/text files in `/tmp/` were removed immediately after scanning.
