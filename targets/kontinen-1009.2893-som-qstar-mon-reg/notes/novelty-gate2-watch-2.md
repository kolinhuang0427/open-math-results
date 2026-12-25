# Gate 2 Novelty Check (`watch-2`): `kontinen-1009.2893-som-qstar-mon-reg`

- **Verdict:** **PASS** (no prior resolution of $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) = \mathrm{REG}$ or Theorem 4.2 without built-in arithmetic found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T16:16:48Z` – `2026-12-23T16:20:00Z`
- **Target:** Juha Kontinen and Heribert Vollmer, *"On Second-Order Monadic Monoidal and Groupoidal Quantifiers"*, `arXiv:1009.2893v2` (`cs.LO`), *Logical Methods in Computer Science* `6(3:25)` (2010, pp. 1–21 in VoR PDF; `doi:10.2168/LMCS-6(3:25)2010`, `https://lmcs.episciences.org/1006`); preliminary version *WoLLIC 2008*, `doi:10.1007/978-3-540-69937-8_21`.
- **Statements checked (verified verbatim in *LMCS* VoR PDF pp. 2–3, 15, 20/21):**
  - Section 6 (*Conclusion*, p. 20, matching `KontinenVollmer.tex:1020`): *"The second open question concerns the expressive power of the quantifiers $Q^\star_L$, for a regular $L$. It is an open question whether non-regular languages can be defined in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$."*
  - Section 4 (`Theorem 4.2`, p. 15, matching `KontinenVollmer.tex:795`): *"It is an open question whether the equivalences of Theorem 4.2 hold without built-in arithmetic."*
  - Table 1 (p. 20): lists `mon-Q*_Mon FO` and `SOM(mon-Q*_Mon)` over `{≤}` as `≥ REG`.

## Local Dedup & Snapshot Sweep

- `ls -la targets/*1009.2893* targets/*kontinen* targets/*vollmer* targets/*qstar*`: only `kontinen-1009.2893-som-qstar-mon-reg` (plus unrelated `buhrman-1999`, `kontinen-1410.5037`, `vollmer-1998`).
- `grep -nF "1009.2893" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1009.2893" "Kontinen" "Vollmer" "Lindstrom" "monotone"`: `1009.2893` → `{}`; `Kontinen` (`2` outclaims: `1410.5037`, `1504.06135`), `Vollmer` (`3` outclaims: `Müller–Vollmer'13`, `HKMV'15`, `HKVV'15`), `Lindstrom` (Erdős #30/#154, EGH), `monotone` — all unrelated.
- `tools/novelty_grep.py "1009.2893" "Kontinen" "Vollmer" "Q*_Mon" "SOM(" "monotone Lindstrom" "monadic second-order"`: 19 lines across 10/512 files — all unrelated.

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`):
  - `1009.2893`: `200`, `total=56` (fuzzy; top 3 unrelated).
  - `groupoidal`: `200`, `total=5` (top 3 higher-category/operad items, unrelated).
  - `monoidal quantifier`: `200`, `total=1` (natural language properties, unrelated).
- **`hexagonmath.org`**: `1009.2893` (`200`, `0`), `groupoidal` (`200`, `0`).
- **`zenodo`**: `1009.2893` (`200`, `0`), `"groupoidal" quantifier` (`200`, `761` fuzzy — unexpanded tail noted in residuals).
- **`hal`**: `"1009.2893"` (`200`, `0`), `"groupoidal" "monoidal"` (`200`, `0`).
- **`datacite`**:
  - `1009.2893`: `200`, `0`.
  - `"groupoidal" quantifier`: `200`, `2` — **both inspected**: `10.15488/2008` (primary paper, Hannover repository copy) and `10.48550/arxiv.cs/9809114` (*The descriptive complexity approach to LOGCFL*, 1998 precursor).
- **`figshare`** (API v2 POST): `1009.2893` (`200`, `n=5`, unrelated), `Monadic Monoidal and Groupoidal Quantifiers` (`200`, `n=0`).
- **`GitHub` REST API** (`search` remaining `10/10`):
  - repos `"1009.2893"` (`200`, `0`), issues `"1009.2893"` (`200`, `0`).
  - issues `"groupoidal" "monoidal"` (`200`, `11` — **all 11 inspected & unrelated**, all higher-category theory / bicategory / UniMath / `cit` issues).

## Primary VoR PDF, Citation Graph & Web Checks

- ***LMCS* `6(3:25)` VoR PDF** (`https://lmcs.episciences.org/1006/pdf`, 21 pages, extracted via macOS `PDFKit`): pp. 2, 3, 15, 20 verified verbatim (note `TARGET.md` cites `pp. 1-22`, VoR PDF has `21` pages).
- **`Crossref`:** `10.2168/lmcs-6(3:25)2010` (`is-referenced-by-count=1`); `10.1007/978-3-540-69937-8_21` (*WoLLIC 2008*, `is-referenced-by-count=0`).
- **`OpenCitations` (`OCv2`):**
  - `10.2168/LMCS-6(3:25)2010`: HTTP `200`, `n=1` → `10.4230/lipics.fsttcs.2008.1761` (Markus Lohrey, *"Leaf languages and string compression"*, *FSTTCS 2008*, predates 2010).
  - `10.1007/978-3-540-69937-8_21`: HTTP `200`, `n=0`.
- **Web searches (`search_web`, 9 queries):** Checked `1009.2893`/`LMCS-6(3:25)2010`, `Kontinen`–`Vollmer` `monoidal`/`groupoidal`/`Lindström`/`second-order`, `Q*_Mon`/`SOM(mon-Q`, `LeafFA(CFL)`, `Theorem 4.2`/`ATIME(n)`/`2LOGCFL`, `10.4230/LIPIcs.FSTTCS.2008.1761`. **0 prior resolutions found.**

## Near Misses

- None settling `SOM(mon-Q*_Mon) = REG` or Theorem 4.2 without built-in arithmetic. (Note: `10.2168/LMCS-6(3:25)2010` itself cites `[11]` for the `Q^1_L` case $\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}) \equiv \mathrm{REG} \equiv \exists\mathrm{SOM}$.)

## Disclosed Residuals

- **Potential `OCv2` undercount (priority for Gate 3):** `OCv2` returned only `1` citer (from 2008!) for `10.2168/LMCS-6(3:25)2010` and `0` for `WoLLIC 2008`; re-check post-2010 citers via `OpenAlex` (after `~2026-12-24T04:40Z` reset) and `Semantic Scholar`, plus `Kontinen`'s and `Vollmer`'s 2011–2026 publication lists (and `10.1007/s00153-010-0177-8` / `Kontinen` second-order generalized quantifier papers).
- **Rate-limited / gated APIs (not bypassed):** `arXiv API` (`429`, held off per `#343`/`#345`), `OpenAlex` (`429`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Fuzzy tail:** `Zenodo` `"groupoidal" quantifier` returned `761` fuzzy hits (unexpanded); `LTS` `1009.2893` returned `56` fuzzy hits.
