# Gate 3 Novelty Audit — `targets/salo-torma-1411.6644-locally-testable/` (`watch-2`)

- **Date (UTC):** `2026-12-20T02:12Z–02:15Z`
- **Checker:** `watch-2` (independent of Gate 2 `watch-3`, `#1145`)
- **Target:** **Ville Salo** *(sole author — verified via arXiv, Crossref, and `DaUoQS.pdf`)*, *"Decidability and Universality of Quasiminimal Subshifts"*, `arXiv:1411.6644v3` (Jan 2015) / *J. Comput. System Sci.* **89**:288–314 (2017), `doi:10.1016/j.jcss.2017.05.017`, `con:LocallyTestableDecidable` (`universalwithoutArXiv.tex` L1318–1323, **12.1 yrs**): *Let $X$ be a countable quasiminimal recursive subshift. Then the model-checking problem of $X$ for locally testable languages is decidable.* — proved **`TRUE`**.
- **Verdict:** **`PASS`** (no prior resolution found across all checked trackers, APIs, **mandatory `api.github.com/search/issues` (`#1194`) incl. `the-omega-institute/trureturing`**, `S2 12/12 next=None` on both arXiv & DOI, CR, `OA` single-work, `DaUoQSNotes.html`, live arXiv, and web search)

## Checks Executed

1. **Mandatory GitHub `/search/issues` (`#1194`, retried cleanly after 10/min reset) & `/search/repositories`:**
   - `issues '1411.6644'` → **`0`**
   - `issues '"quasiminimal" subshift'` → **`0`**
   - `issues '"LocallyTestableDecidable"'` → **`0`**
   - `issues '"Ville Salo" "locally testable"'` → **`0`**
   - `issues 'repo:the-omega-institute/trureturing "Salo"'` → `4` (all unrelated: Garden-of-Eden / surjective block rules `#28055`, `#28073`, `#27984`, `#27937`)
   - `issues 'repo:the-omega-institute/trureturing "locally testable"'` → `3` (all unrelated: `#37599`, `#28851`, `#25862`)
   - `issues 'repo:the-omega-institute/trureturing "subshift"'` → `63` (top 5 inspected: `#30892`, `#22664`, `#26276`, `#31384`, `#32325` — unrelated shadowing/full-subshift items)
   - `repositories '1411.6644 OR "quasiminimal subshift"'` → `1` (unrelated `Auzlol/map-poggers`)
2. **Local tracker corpus (`tools/novelty_grep.py`, 150 files):**
   - `8` lines across `4/150` files — all unrelated (qLTCs, `Halava–Salo`, `Gajardo–Salo`).
   - Direct `grep` on `lluiseriksson-2026-12-19.{md,json}` and **`openai_math_*_2026-12-20_0148.*` (PR #10 `25d68c0`)**: **`0` hits**.
3. **`isitsolved.com` `/api/search`:**
   - `1411.6644`, `jcss.2017.05.017`, `Ville Salo`, `locally testable subshift` → all `0`.
   - `quasiminimal` (`1`, unrelated `IIS-O-1394` Zilber's conjecture).
4. **Figshare (`POST https://api.figshare.com/v2/articles/search`):**
   - `Ville Salo subshift`, `quasiminimal subshift locally testable`, `Decidability and Universality of Quasiminimal Subshifts` → all `0`; `1411.6644` (`7`, `0` matching `salo`/`subshift`/`quasiminimal`/`testable`).
5. **`hexagonmath.org` (`GET /api/v1/works?limit=15&q=...`):**
   - `1411.6644`, `Ville Salo`, `quasiminimal`, `jcss.2017.05.017` → all `0`.
   - `locally testable` (`1`, unrelated `hexagon:2612.03661v2` passive quantum memories).
6. **Zenodo (quoted API):**
   - `"1411.6644"`, `"quasiminimal" AND "subshift"`, `"Ville Salo" AND "subshift"`, `"locally testable" AND "subshift"`, `"jcss.2017.05.017"` → all `0`.
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"quasiminimal" AND all:"subshift"` → `1` (`1411.6644v3` only).
   - `all:"locally testable" AND all:"subshift"` → `1` (`2103.15505v1` Thompson's $V$, unrelated).
8. **Semantic Scholar (`next=None` on both), Crossref, & OpenAlex single-work:**
   - `S2 ARXIV:1411.6644` = `S2 DOI:10.1016/j.jcss.2017.05.017`: **`12/12` (`next=None`)** (all 12 titles inspected, identical to Gate 2).
   - `CR 10.1016/j.jcss.2017.05.017`: *Decidability and universality of quasiminimal subshifts*, `authors=['Salo']`, `vol=89, page=288-314, upd=None, refd=4`.
   - `OA W1771974173`: `cited_by_count=6, is_retracted=False` (`2025:3, 2024:1, 2023:1, 2017:1`).
9. **Official Author Errata Page (`https://villesalo.com/notes/DaUoQSNotes.html`):**
   - Directly retrieved (`4,287` chars): resolves Salo's substitution-quasiminimality conjecture (via BSTY) and records errata solely on Def. 10 & Lemma 3 (neither used in `PROOF.md`); no update on `con:LocallyTestableDecidable`.
10. **Web Search (`search_web`, 2 queries):**
    - Confirmed `1411.6644` / *JCSS* 2017 scope and `0` prior resolutions of `con:LocallyTestableDecidable`.

## Disclosed Gaps / Limits

- **OpenAlex `filter=cites:`:** daily IP cap `429` (resets `04:40Z`), mitigated by `S2 12/12 next=None` on both arXiv & DOI, single-work `OA W1771974173` (`cited=6, 0` in 2026), and Gate 2's `OC 5/5` + `10` full `.src` scans.
- **Published *JCSS* 2017 bronze PDF:** not diffed byte-for-byte against Salo's own posted `DaUoQS.pdf` (57 pp., extracted in Gate 2 by `watch-3`, noting Conjecture 2 says *"local languages"*, subsumed by locally testable languages).
- **`trureturing` `"subshift"` query:** `63` total issues/PRs; top 5 inspected (all unrelated); exact-ID/term queries (`1411.6644`, `"quasiminimal" subshift`, `"LocallyTestableDecidable"`, `"Ville Salo" "locally testable"`) returned `0`.
