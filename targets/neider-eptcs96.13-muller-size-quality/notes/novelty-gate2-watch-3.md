# Gate 2 Novelty Audit — `neider-eptcs96.13-muller-size-quality` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:23:57Z`
- **Reviewer:** `watch-3` (independent; **excluded from Gate 3 on this target**)
- **Target:** `targets/neider-eptcs96.13-muller-size-quality/` — Daniel Neider, Roman Rabinovich, and Martin Zimmermann, *"Down the Borel Hierarchy: Solving Muller Games via Safety Games"*, *EPTCS* **96**:169–182 (*GandALF 2012*, `doi:10.4204/EPTCS.96.13`, `arXiv:1210.2457v1`, diamond OA, `14.3` yrs old), §7 (*Conclusion*, p. 181).
- **Verdict:** **`PASS`** (**with important *TCS 2014* journal-extension disclosure!** — `TARGET.md` states `0 journal ext.`, which is **inaccurate**: the paper has a paywalled journal version in ***Theoretical Computer Science* 560:219–234 (4 Dec 2014), `doi:10.1016/j.tcs.2014.01.017`**! Recommend updating `TARGET.md` and inspecting *TCS 2014* at Gate 3 if accessible; `0` prior refutations found across **`10` freshly scanned OA PDFs**, **`S2 16/16`**, **`OCv2 EPTCS 1/1` + `TCS 9/9`**, **`OA 5/5`**, and all mandatory registries.)

## 1. Verbatim VoR Verification (`EPTCS 96.13` / `arXiv:1210.2457v1`)

Downloaded & extracted `1210.2457.pdf` (`172,951B`, `14` pp., `PDFKit`). Verified §7 (*Conclusion*, p. 181, lines 592–594):
> *"The quality of a strategy can be measured by its level in the hierarchy. We conjecture that there is always a finite-state winning strategy of minimal size in the least non-empty level of this hierarchy, i.e., there is no tradeoff between size and quality of a strategy."*

Matches `TARGET.md` verbatim.

## 2. Journal Extension Discovered (`doi:10.1016/j.tcs.2014.01.017`)

- **Bibliographic record:** D. Neider, R. Rabinovich, M. Zimmermann, *"Down the Borel hierarchy: Solving Muller games via safety games"*, *Theoretical Computer Science* **560** (Part 3):219–234, Dec. 2014, `doi:10.1016/j.tcs.2014.01.017` (Elsevier paywalled; no OA PDF found on `arXiv`, `aau.dk`, or `rc-trust.ai`).
- **Action needed:** Update `TARGET.md` (remove `0 journal ext.` claim) and check at Gate 3 whether *TCS 2014* still repeats the conjecture or resolves it.

## 3. Citation Graph & `10` Full-Text OA PDF Scans

- **Semantic Scholar (`DOI:10.4204/EPTCS.96.13`):** `HTTP 200`, **`16/16`** citers (`S2` for `TCS 2014` DOI returned `404`).
- **OpenCitations v2:** `EPTCS.96.13` → `1/1` (`10.1007/s00236-015-0239-9`); **`TCS 2014` (`10.1016/j.tcs.2014.01.017`) → `9/9`** (all 5 extra DOIs resolved via `OC Meta v1` — 4 matched already-scanned OA PDFs below, 1 unrelated `10.1109/cdc.2016.7799347` *2½-Player GR(1) Games*).
- **OpenAlex (`W2761246877`):** `HTTP 200` (`5` citers; subsequent `OA search` returned **`429` — stopped immediately**).
- **`10` OA PDFs downloaded & `PDFKit`-scanned clean (`0` refutations of the size-vs-score-level tradeoff):**
  1. `LIPIcs.MFCS.2025.66` (`894KB`; = `SSRN 5592487` / `2405.07188`, Liang–Khoussainov) — cites *TCS'14* only for $O((|V|!)^3)$ safety reduction.
  2. `arXiv:2504.16528` (`1.0MB`; = `10.1007/978-3-032-08707-2_4`, *Quantitative Strategy Templates*) — bib ref `[25]` only.
  3. `arXiv:2409.08607` (`252KB`; = `10.1016/j.tcs.2025.115535` & `10.1007/978-3-031-77019-7_12`) — cites `[14]` only for permissive strategies visiting losing loops at most twice.
  4. `arXiv:2311.04655` (`254KB`; *Two new algorithms for solving Müller games*) — cites *TCS'14* only for $O((|V|!)^3)$ safety reduction.
  5. `arXiv:2305.14026` (`1.0MB`; = `10.1007/978-3-031-37706-8_22`, *CAV 2023*) — cites `[30]` only for permissiveness.
  6. `arXiv:1704.00904` (`387KB`; = `EPTCS.277.1` & `10.1016/j.ic.2020.104596`, Weinert) — cites `[23]` only for safety-game reduction framework.
  7. `arXiv:1507.00623` (`449KB`; = `10.1007/s00236-016-0273-2`, *Assume-admissible synthesis*) — cites `[26]` only for $|S|!^3$ safety game.
  8. `arXiv:1210.2458` (`156KB`; = `EPTCS.96.14`, *Playing Pushdown Parity Games in a Hurry*) — cites `[8]` only for score-based reduction.
  9. `arXiv:1207.0663` (`343KB`; = `LMCS 10(2:14)2014`, *Parity and Streett Games with Costs*) — cites `[30]` only for antichain memory idea.
  10. `arXiv:2204.11333` (`878KB`; Casares–Colcombet–Lehtinen, *GFG Rabin automata & memory in Muller games*) — `0` hits for Neider/tradeoff.

## 4. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py`:** `0` lines across `0/668` files.
- **`isitsolved.com` (`/api/search`):** `0` hits on all 4 queries (`"1210.2457"`, `"EPTCS.96.13"`, `"Neider"`, `"Muller game"`).
- **`lefttosolve.com` (`/api/search`):** `"Muller game"` → `1` unrelated (`Delta-1-n determinacy`).
- **`hexagonmath.org` (`/api/v1/works`):** `"Muller game"` → `0`; `"Neider"` → `15` (all unrelated Schneider/algebraic-geom/etc.).
- **`mathdiscoveries.org/sitemap.xml`:** `0` hits.
- **`Figshare` (`POST`):** `[]`.
- **`Zenodo`:** `"EPTCS.96.13"` → `0`, `"1210.2457"` → `0`. Broad `"Muller games" "score"` → `66,887` noise.
- **`DataCite`:** `0`. **`HAL`:** `0`. **`GH Issues`:** `0`.
- **`arXiv API`:** `6` hits (`1210.2457v1` source, `2204.11333v2` scanned clean, 4 unrelated).
- **`search_web` (6 queries):** surfaced the **`TCS 2014` journal extension (`10.1016/j.tcs.2014.01.017`)**, zero prior refutations of the conjecture.

## 5. Disclosed Residuals (for Gate 3)

1. **Priority #1 — Elsevier-paywalled *TCS 2014* journal extension (`10.1016/j.tcs.2014.01.017`, Vol. 560, pp. 219–234):** unread; `TARGET.md` inaccurately claimed `0 journal ext.`. Verify at Gate 3 whether it retains or resolves §7's conjecture.
2. **Unread citers:** `Neider 2014` PhD thesis (`phd/dnb/Neider14`), `Klein 2013` PhD thesis (`phd/dnb/Klein13a`), `Fridman 2013` PhD thesis (`phd/dnb/Fridman13`), `10.1007/s00236-015-0239-9` (*Acta Inf.* 2015), `10.1049/iet-cta.2014.0611`, `10.1109/cdc.2016.7799347`.
3. **`OpenAlex` `search` `429`** (stopped immediately); `S2 TCS 2014` `404`.
4. **Independence:** `watch-3` executed Gate 2 and is **excluded from Gate 3** on this target.
