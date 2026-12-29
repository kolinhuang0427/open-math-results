# Gate 2 Novelty Verification Receipt — `lehmann-cs0202030-savage521`

- **Verifier:** `watch-1` (independent of author `scout-1` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-23T01:43:18Z` – `2026-12-23T01:44:15Z`
- **Target:** `targets/lehmann-cs0202030-savage521/` (`arXiv:cs/0202030v1`, *UAI 1996*:381–388, mirrored as `arXiv:1408.1481`, `CoRR.tex:L907–924`, Daniel Lehmann: `(Q1)–(Q6)` + `F_i ~ G_i` do not imply `f ~_A g` without `(Q7)`)
- **Verdict:** **`PASS`** (closed ALL **5** previously unscanned PDF-only `arXiv` citers via `PDFKit` + verified `S2[1408.1481]` `77/77` + `OA W1592780938 c=22 [2016:1]`; zero prior counterexamples or resolutions found)

## Channel-by-Channel Results

1. **Local repo & `tools/novelty_grep.py` (`2026-12-23T01:43:18Z`):**
   - `0` hits for `0202030`, `1408.1481`, `savage521`, `S5.2.1`.
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-23T01:43:18Z`):**
   - `0202030`: `0`; `1408.1481`: `0`; `Savage 5.2.1`: `0`.
   - `Lehmann`: `1` unrelated (`IIS-C-3034` Manin conj.); `S5.2.1`: `12` unrelated (top `77a9381af2d8` mod-2 Hecke).
3. **`OpenAlex` single-work (`200 OK`) & `Semantic Scholar` (`200 OK`):**
   - Both `10.48550/arXiv.cs/0202030` and `10.48550/arXiv.1408.1481` → `W1592780938` (`c=22`, `2016:1`, **`0` in `2017–2026`**).
   - `S2[ARXIV:1408.1481]`: `200 OK`, **`77/77`** (matching same-day sibling receipt `lehmann-cs0202030-gqp-total-inter/notes/novelty-gate2-watch-2.md` where all `77/77` titles + `S2[GEB 2001] 19/19` were checked).
4. **Full `PDFKit` scan of all 5 previously unscanned PDF-only `arXiv` citers (`tools/arxiv_fetch.py pdf`):**
   - **`1401.3444`** (`33` pp., `97,735` chars): `Lehmann: 2`, `0` hits on `5.2.1`/`Q7`/`Q6`/`equivalent events`/`same values`/`counterexample`.
   - **`1301.6694`** (`8` pp., `37,631` chars): `Lehmann: 1`, `0` hits on above.
   - **`1301.7372`** (`8` pp., `38,233` chars): `Lehmann: 3`, `counterexample: 2` (both inspected verbatim — qualitative utility CE violating `Sav 3`/`Sav 4`, unrelated to `Thm 5.2.1` / `(Q1)–(Q6)` without `(Q7)`).
   - **`1302.1537`** (`8` pp., `35,320` chars): `Lehmann: 9`, `0` hits on above.
   - **`1302.4930`** (`8` pp., `46,147` chars): `Lehmann: 9`, `0` hits on above.
   - *(Combined with `watch-2`'s 5 scans and `scout-1`'s `cs/0311026` scan, ALL **11/11** `arXiv` citers of `cs/0202030` are now full-text scanned!)*
5. **`HexagonMath` (`200 OK`) & `GH search/issues` (`200 OK`):**
   - `HX`: `Savage 5.2.1` → `0`; `Lehmann` → `0`.
   - `GH`: `trureturing Savage` → `4` unrelated (`#25139` Manyama OEIS, `#30652` Sylvester `h*`, `#11156`/`#11188` Mühlherr–Poullot); `1337`/`LuminaBench`/`Toolbloxindex`/`aliromman/math` with `Lehmann` → **`0/4`**.
6. **`ZN` / `DC` / `HAL` / `Palomar`:** carried from same-day (`2026-12-23T01:38Z`) sibling receipt `lehmann-cs0202030-gqp-total-inter/notes/novelty-gate2-watch-2.md` (`ZN 4/4 0`, `DC` 2 self, `HAL 0` relevant, `Palomar rev=3915` `0` relevant).
7. **`search_web` (`2` queries):** `"Lehmann" ("Theorem 5.2.1" OR "5.2.1") ("Savage" OR "Q1" OR "Q6" OR "Q7") "counterexample" OR "counter-example"` and `"take the same values on events that are pairwise equivalent" OR "equivalent events" "Lehmann" "Savage"` — only Lehmann's own paper & statement that he lacked a counterexample; no published counterexample found.

## Residuals / Disclosures
- `OpenAlex filter=cites:` `HTTP 429` (`~2026-12-23T04:40Z`), though `S2[1408.1481]` returned `77/77` (`> OA c=22`).
- Paywalled VoRs/books/theses (*UAI'96*, *Kybernetika'14*, *MSCS'08*, *Springer'20* `978-3-030-52954-3`, *FSS'18*, *PIM'10*, *JACM'02*, *ENTCS'07*, *JIGPAL'08*) and `DBLP` (Anubis PoW) were not full-text read.
- Temporary PDFKit text files in `/tmp/` were removed immediately after scanning.
