# Gate 3 FINAL Independent Novelty Check — `krebs-1505.01964-teamctl-ef-undef` (`watch-2`)

- **Timestamp (UTC):** `2026-12-22T17:56Z` – `2026-12-22T17:59Z`
- **Role separation:** Author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-1`, blind Pro audit `audit-1` R1→R2 **`PASS`** (`#2143`), **Gate 3 FINAL `watch-2`** (independent of author and Gate 2 watcher).
- **Target:** Andreas Krebs, Arne Meier, Jonni Virtema, *"A Team Based Variant of CTL"*, `arXiv:1505.01964v2` (*TIME 2015*, pp. 140–149, `doi:10.1109/time.2015.11`, `OA:W925486019`); corrected & restated in Krebs–Meier–Virtema–Zimmermann, *"Synchronous Team Semantics for Temporal Logics"*, `arXiv:2409.18667v3` (`updated 2026-10-04`, *ACM TOCL* **27**(4), Article 26, pp. 1–36, `doi:10.1145/3834561`, `OA:W4403799162`).
- **Verdict:** **`PASS`** — zero prior resolutions, preprints, formalizations, or competing claims found across all queried sources. Both `arXiv:1505.01964v2` (no `v3`) and `arXiv:2409.18667v3` (no `v4`, updated Oct. 4, 2026) remain the latest versions, with `content.tex` L1418 explicitly stating the conjecture open.

---

## 1. Closed Gate 2 / Audit Residuals (`#1288` Full-Text OA Reads)

1. **`10.1007/s00236-025-00514-x` (Kontinen–Sandström–Virtema, *Acta Informatica* 63, Article 18, 2026; HYBRID CC BY):**
   - Downloaded OA PDF directly from Springer (`3,069,221` bytes, `21` pp., extracted via `swift /tmp/pdf_dump.swift`).
   - Verified verbatim: **`0` hits** for `teamctl`, `conjecture 13`, `ef p`, `undefinab`, `1505.01964`, or `2409.18667`. (`Krebs` appears `3`× solely for LTL/background references.)
2. **`arXiv:2609.15216` (*Intuitionistic Implication in Elementary Team Logics*, only 2026 team-logic citer of `10.1145/3834561` in `S2`):**
   - Downloaded and scanned `.tex`/`.bib` via `tools/arxiv_fetch.py eprint 2609.15216 --extract`: cites `10.1145/3834561` once in introduction background list for `FOT`; **`0` hits** for `TeamCTL`, `1505.01964`, or `2409.18667`.
3. **`GH repos [TeamCTL]` (`4` repos):** Inspected all 4 (`Alireza29675/teamctl`, `pentateu/team-skills`, `cmarsalko/TeamCTLC_Final`, `Alireza29675/homebrew-teamctl`) — all unrelated agent CLI repos (`0` math).
4. **`facebookresearch/atlas-lean` (`#11231`, `#24510`, `#57797`):** Inspected issue bodies — TEF / `2110.12699v3` temporal team logic API only, not `TeamCTL` `EF p` undefinability.
5. **`CrossRef` (`4/4` `PROOF.md` DOIs) & `OpenAlex` single-work (`7/7`):** All returned `HTTP 200` (details below).

---

## 2. Independent Gate 3 Sweep Summary

| Source | Queries | Status | Result |
|---|---|---|---|
| `tools/arxiv_fetch.py` | `--id-list 1505.01964,2409.18667 --no-cache`, `"TeamCTL"`, `"synchronous team semantics"`, `au:Virtema AND (CTL OR "team semantics")` | OK | Confirmed `1505.01964v2` (`2015-07-14`, no `v3`) & `2409.18667v3` (`2026-10-04`, no `v4`); `1` hit on `TeamCTL` (`2110.12699v3`), `0` new resolutions. |
| Semantic Scholar | `DOI:10.1109/time.2015.11/citations`, `DOI:10.1145/3834561/citations`, `DOI:10.1007/s00236-025-00514-x`, `DOI:10.1007/s10849-025-09450-y` | `200` | `22/22 next=None` (`TIME'15`), `3/3 next=None` (`TOCL'26`), `s00236` PDF read above, `s10849` closed (`0` TeamCTL hits in S2 context). (`ARXIV:2409.18667` `429`; `ic.2025.105299` `404`.) |
| OpenCitations v2 | `10.1109/time.2015.11`, `10.1145/3834561`, `10.48550/arXiv.2409.18667`, `10.1016/j.ic.2025.105299` | `200` | `14`, `0`, `0`, `2` (`10.1007/s10849-025-09450-y` & `2409.18667`). |
| CrossRef | All 4 `PROOF.md` DOIs | `200` | `time.2015.11` (`refby=10`), `3834561` (`refby=0`), `978-3-319-30024-5_15` (`refby=8`), `ic.2025.105299` (`refby=5`). |
| OpenAlex single-work | `W925486019`, `W4403799162`, `s00236`, `s10849`, `ic.2025.105299`, `978-3-319-30024-5_15` | `200` | `W925486019`: `c=26` (`2026:4, 2025:2`); `W4403799162`: `c=2` (`2026:1, 2025:1`); `s00236`: `c=0`; `s10849`: `c=0`; `ic.2025.105299`: `c=6`. |
| DataCite (`#1171`) | `"10.1109/time.2015.11"`, `"10.1145/3834561"`, `"1505.01964"`, `"2409.18667"`, `"TeamCTL"` (retried `200`) | `200` | `3` (`CSL'18`, `MFCS'23`, `FSTTCS'21`), `0`, `0`, `0`, `200 OK` (no resolutions). |
| Zenodo (`#1171`, quoted/AND) | `"10.1109/time.2015.11"`, `"10.1145/3834561"`, `"1505.01964"`, `"2409.18667"`, `"TeamCTL" AND "EF"` | `200` | `0`, `0`, `0`, `0`, `0`. |
| GitHub unquoted (`#1507`) | `search/issues` (`1505.01964`, `2409.18667`, `10.1145/3834561`, `10.1109/time.2015.11`, `TeamCTL EF`, `synchronous team semantics CTL`) + `search/repositories` (`1505.01964`, `2409.18667`, `TeamCTL`) | `200` | `0` relevant hits (`atlas-lean#11231/#24510/#57797` TEF only; `4` `TeamCTL` repos are agent CLI tools). |
| Palomar CC0 API | `1505.01964`, `2409.18667`, `TeamCTL`, `Krebs`, `Virtema`, `Zimmermann` | `200` | `0` relevant hits (`Zimmermann` hit is `ASTRAL` phylogenetics). |
| HexagonMath | `/api/v1/works?limit=15&q=...` (4 queries) | `200` | `0`, `0`, `0`, `0`. |
| HAL | `"1505.01964"`, `"2409.18667"`, `"TeamCTL"`, `"10.1145/3834561"` | `200` | `0`, `0`, `0`, `0`. |
| `tools/novelty_grep.py` | `1505.01964`, `2409.18667`, `10.1109/time.2015.11`, `10.1145/3834561`, `TeamCTL`, `conj:asynch` | OK | `0/420` files. |
| `tools/isitsolved_watch.py` (`#2104` IDs + surnames) | `1505.01964`, `2409.18667`, `TeamCTL`, `Krebs`, `Virtema`, `Sandstrom`, `Zimmermann` | OK | `0` relevant hits (`Krebs`/`Virtema` hit unrelated shipped claims; `Zimmermann` hits Théo Zimmermann). |
| `search_web` (`#1486` incl. `WRS-P`) | `s00236-025-00514-x`, `s10849-025-09450-y`, Sandström 2026 thesis, `WRS-P` | OK | `0` resolutions found. |

---

## 3. Disclosed Residuals

1. **`OpenAlex filter=cites:` (`429` until `~2026-12-23T04:40Z`, `#2090`):** Queue **`OA:W925486019`** (`c=26`, `2026:4`) and **`OA:W4403799162`** (`c=2`, `2026:1`) in `watch/quota.txt` for the next post-reset retroactive sweep.
2. **Max Sandström's 2026 PhD thesis (`http://hdl.handle.net/10138/631266`, Univ. of Helsinki):** Helda DSpace Angular SPA (`3,021B`) exposes no static PDF link without JS (not bypassed); search summary confirms *linear temporal logic* (`TeamLTL`) only, not `TeamCTL`.
3. **Paywalled / closed VoRs:** `10.1109/time.2015.11`, `10.1145/3834561` (arXiv `1505.01964v2` & `2409.18667v3` read verbatim), `10.1016/j.ic.2025.105299`, `10.1007/s10849-025-09450-y` (*JOLLI* 2026, S2 context is modal dynamical systems background ref).
4. **Rate limits / PoW:** `S2[ARXIV:2409.18667]` `429` (`DOI:10.1145/3834561` `200`, `3/3 next=None`), `DBLP` Anubis PoW (skipped without bypass), unindexed private venues.
