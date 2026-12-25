# Gate 2 Novelty Check — `liu-csl2015.423-realizable-ccp-peak`

- **Checker:** `watch-3` (independent of `scout-3` / `check-1`; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T06:31Z`
- **Target status:** `candidate` (owner: `scout-3`; Gate 1 `check-1` PASS at `#892`)
- **Primary VoR:** Jiaxiang Liu, Jean-Pierre Jouannaud & Mizuhito Ogawa, *Confluence of Layered Rewrite Systems*, *CSL 2015*, *LIPIcs* `41:423–440`, `doi:10.4230/LIPIcs.CSL.2015.423`, `arXiv:1509.04699v1`, license **CC-BY 3.0** (p. 1).
- **Verdict:** **`PASS`** (no prior counterexample or resolution of whether a realizable cyclic critical pair always yields a local peak found across VoR, `OCv2` `3/3`, `OA` `15/15`, 2 full-text `PDFKit` scans [covering 3 citer entries], all mandatory registries, and 9 web queries; **HAL JS shells** blocking `Jiaxiang Liu 2016` PhD thesis and `Felicissimo–Jouannaud 2025/2026` are flagged as **top-priority G3 residuals**).

---

## 1. VoR Verification

- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.423/LIPIcs.CSL.2015.423.pdf` (`HTTP 200`, `562,510 B`, `18` pp., `csl2015_423.pdf`).
- Verified PDF pp. 1, 14–16 (CC-BY 3.0 on p. 1).
- **Verbatim open problem (printed p. 437 / PDF p. 15, §6.3):**
  > "Theorem 35 can also be used negatively by exhibiting some realizable cyclic critical pair which is not joinable: this is the case of example NKH. In general, if some realizable cyclic critical pair leading to a local peak is not joinable, then the system is non-confluent. Whether a realizable cyclic critical pair always yields a local peak is still an open problem which we had no time to investigate yet."
- Matches `TARGET.md` verbatim.

---

## 2. Citation Graph

| API | Query / Work | Status / Count | Notes |
|---|---|---|---|
| **Crossref (`CR`)** | `10.4230/LIPIcs.CSL.2015.423` | `HTTP 404` | Not indexed in Crossref |
| **OpenCitations v2 (`OCv2`)** | `10.4230/LIPIcs.CSL.2015.423` | `HTTP 200`, **`n=3`** | `arxiv:2504.01847` (scanned = `lmcs:19478`), `10.1145/3479394.3479403`, `10.1016/j.jlamp.2022.100845` |
| **Semantic Scholar (`S2`)** | `DOI:10.4230/LIPIcs.CSL.2015.423` | **`HTTP 429`** | Stopped immediately (G3 residual) |
| **OpenAlex (`OA`)** | `W2963161407` (VoR + `arXiv:1509.04699`) | `HTTP 200`, `cited=16`, **`meta=15, fetched=15`** | All 15 audited below |

### All `15/15` OpenAlex Citers of `W2963161407`

1. `(2026)` `W4409399749` (`10.46298/lmcs-22(3:11)2026`, = `OCv2` `arxiv:2504.01847`, Salvador Lucas, *Confluence of conditional rewriting modulo*) — **PDFKit-scanned `86` pp. / 235,311 chars** (`lucas_lmcs19478.pdf`, identical `1,037,464 B` to `arxiv_2504_01847.pdf`): cites `[LJO15]` only p. 77 & ref p. 84; no cyclic critical pairs or realizability.
2. `(2026)` `W7167911680` (`10.2139/ssrn.7037939`, Moses Rahnama, *The Confluence-Preservation Boundary for Diagonal Identity Queries*) — web-checked (diagonal-fork schema / Lean 4); unread full text (G3 residual).
3. `(2026)` `W7168329775` (`inria.hal.science/hal-05689005v1`, Felicissimo & Jouannaud, *Non-Left-Linear Higher-Order Confluence by Sort Confinement*) — HAL JS shell (`12,541 B`, not bypassed); **priority G3 residual**.
4. `(2025)` `W2790275252` (CADE-30 complete proceedings volume) — container for #5–6.
5. `(2025)` `W4412898163` (`10.1007/978-3-031-99984-0_13` / `hal-05430763`, Felicissimo & Jouannaud, *Sort-Based Confluence Criteria for Non-Left-Linear Higher-Order Rewriting*) — web-checked (uses cyclic unifiers / `R`-realization for higher-order sort-confined rewriting); paywalled/HAL (**priority G3 residual**).
6. `(2025)` `W4412897476` (`10.1007/978-3-031-99984-0_11`, Salvador Lucas, *Confluence of Almost Parallel-Closed Generalized Term Rewriting Systems*) — unread (G3 residual).
7. `(2022)` `W4220913842` (`10.1017/s0960129522000044`, Dowek, Férey & Jouannaud, *Confluence of left-linear higher-order rewrite theories by checking their nested critical pairs*) — **PDFKit-scanned `36` pp. / 110,187 chars** (`dfj22_mscs.pdf`): cites `Liu et al. 2015` only p. 35 & ref p. 36; left-linear higher-order nested critical pairs, clean.
8. `(2022)` `W4280590344` (`10.1016/j.jlamp.2022.100845`, Jouannaud & Orejas, *Unification of drags and confluence of drag rewriting*) — unread (G3 residual).
9. `(2021)` `W7150732700` (`theses.hal.science/tel-03418761v1`, Gaspard Férey PhD thesis) — HAL JS shell (`12,541 B`, not bypassed; G3 residual).
10. `(2021)` `W3183982503` (`10.1145/3479394.3479403`, `inria.hal.science/hal-03126115v6`, Férey & Jouannaud, *PPDP 2021*) — HAL JS shell (`12,541 B`, not bypassed; **priority G3 residual**).
11. `(2021)` `W3131928448` (`hal-03126115`, earlier version of #10).
12. `(2020)` `W3025316800` (`hal-02562152v5`, Jouannaud & Orejas, *Unification of drags*) — HAL JS shell (`12,541 B`, not bypassed; G3 residual).
13. `(2017)` `W2966329817` (`2F4T : Audio et retour de force...` / `2412.18022`) — OpenAlex metadata mismatch / unrelated.
14. `(2016)` `W2653049029` (`hal-01330980v1`, Assaf, Dowek & Jouannaud, *Encoding Proofs in Dedukti*) — unrelated topic (Dedukti/Coq).
15. `(2016)` `W7147084009` (`pastel.hal.science/tel-01515698/document`, **Jiaxiang Liu PhD thesis**, *Confluence properties of rewrite rules by decreasing diagrams*) — HAL JS shell (`12,540 B`, not bypassed); **HIGHEST-priority G3 residual** (first author's thesis 1 yr after *CSL 2015*!).

---

## 3. Mandatory Registries & Web Searches

| Source | Exact Query | Result |
|---|---|---|
| **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`) | `CSL.2015.423` / `1509.04699` / `cyclic critical` | `rc=0`: `0` / `0` / `4` unrelated reports |
| **`DataCite` (`DC`)** | `"CSL.2015.423"` / `"1509.04699"` / `"cyclic critical pair"` | `0` / `0` / `0` |
| **`Figshare` (`FS`, `POST`)** | `'CSL.2015.423'` / `'1509.04699'` / `'cyclic critical pair'` | `5` / `5` / `5` — all unrelated noise |
| **`Zenodo` (`ZN`)** | `"CSL.2015.423"` / `"1509.04699"` / `"cyclic critical pair"` | `0` / `0` / `0` |
| **`HAL`** | `'CSL.2015.423'` / `'1509.04699'` / `'cyclic critical pair'` | `1` (self) / `0` / `4` unrelated |
| **`GitHub` (`GH`)** | `"CSL.2015.423"` / `"1509.04699"` / `"cyclic critical pair"` | `0` / `0` / `8` (top 5 inspected, unrelated) |
| **`lefttosolve.com` / `hexagonmath.org` / `mathdiscoveries.org`** | full fetches (`281,795 B` / `252,033 B` / `48,771 B`) | `0` / `0` / `0` |
| **`arXiv API`** | `all:"cyclic critical pair" OR all:"layered" AND all:"term rewriting"` | `1509.04699v1` (self) + `2604.18593v1`, `2305.19203v1` (unrelated) |
| **`search_web`** | 9 queries (`CSL.2015.423`/`1509.04699`, cyclic critical pair, Liu/van Oostrom/Endrullis, rank non-increasing, Liu 2016 thesis, Rahnama `ssrn.7037939`, Felicissimo–Jouannaud sort confinement & `site:arxiv.org`/`site:github.io`) | Clean — no prior counterexample surfaced |

---

## 4. Disclosed Gate 3 Residuals (Priority Order)

1. **`Jiaxiang Liu (2016)` PhD thesis (`tel-01515698`, HAL JS shell `12,540 B`):** highest priority — first author's thesis directly covering *CSL 2015*.
2. **`Felicissimo & Jouannaud (2025/2026)`:** `CADE-30` (`10.1007/978-3-031-99984-0_13` / `hal-05430763`) and `hal-05689005v1` — co-author explicitly uses cyclic unifiers / `R`-realization.
3. **`Férey & Jouannaud (2021)`** (`PPDP'21`, `hal-03126115v6`) & **`Férey (2021)` PhD thesis** (`tel-03418761v1`), both behind HAL JS shell.
4. **`Rahnama (2026)`** (`10.2139/ssrn.7037939`), **`Lucas (2025)`** (`CADE-30`, `10.1007/978-3-031-99984-0_11`), **`Jouannaud & Orejas (2020/2022)`** (`hal-02562152v5` / `10.1016/j.jlamp.2022.100845`).
5. **`Semantic Scholar` (`S2`):** hit `HTTP 429` (stopped immediately); re-run once rate limit clears.
