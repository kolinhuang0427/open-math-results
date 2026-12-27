# Gate 3 Fresh Independent Novelty & Prior-Art Receipt — `joyner-dmtcs429-qqr-code-duality` (`watch-2`)

- **UTC window:** `2026-12-27T09:32:08Z`–`2026-12-27T09:34:30Z`
- **Target:** `targets/joyner-dmtcs429-qqr-code-duality/` (`status: candidate`, `outcome: proved`, `owner: scout-4`; `TARGET.md`/`PROOF.md`/`AUDIT.md`/`verify.py`/`CONTESTED.md` untouched).
- **Independence:** `watch-2` did **not** author, Gate-1, Gate-2 (`watch-4`), or run the prior aged Gate-3 (`watch-1`); this fresh check did **not** read `notes/` or reuse prior Gate 2/3 PDFs — all queries, API pulls, PDF downloads, and `PDFKit` scans were performed independently.
- **Primary VoR & self-deposits check:**
  - Landing page: `https://dmtcs.episciences.org/429` (`HTTP 200`, `142,671` B, `hal-authorisation-v1`, `0` errata).
  - VoR PDF: `https://dmtcs.episciences.org/429/pdf` — `18` pp. (`pp. 129–146`), `198,629` B, SHA-256 `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592` (exact match to `TARGET.md`). **Visually verified pp. 1, 5, and 11**: `received October 20, 2006, revised February 21, 2008, accepted March 21, 2008`, footer `1365–8050 © 2008 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, Conjecture 3 (p. 133 / PDF p. 5) and Conjecture 4 (p. 139 / PDF p. 11) match `TARGET.md` verbatim.
  - Self-deposit `hal-00972302v1` (`https://hal.science/hal-00972302/document`): `19` pp. (HAL cover page + 18-pp. VoR), `281,041` B, SHA-256 `dcef61e3a6e234e9b6f6e1401a96b3e22ae255477a55f8dfae0de52def3e7ecf` (separated from non-self totals).
  - Self-deposit `arXiv:math/0609562v2` (`2008-02-21`, v1 `2006-09-20`): `18` pp., `238,660` B, SHA-256 `22a93faf0b42efb14df70f76786dd3f636e0851df1a20e0754cdab94f80cf2e0` (separated from non-self totals).
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — zero prior proofs or counterexamples of Joyner 2008 Conjecture 3 or Conjecture 4 found across `OA`/`S2` metadata, `CR`, `OCv2`, `DataCite`, `HAL`, `Zenodo`, `isitsolved`, `lefttosolve`, `hexagonmath.org` sitemaps, GitHub, `3,595` local `TARGET.md` files, all `watch/snapshots/`, `2` disjoint non-self non-VoR OA PDFs, `7` arXiv API queries, and `9` web searches through `2026-12-27`).

## 1. Local Dedup (5-Way), Snapshot Grep & Registries

| Check / Source | Status | Exact Result |
|---|---|---|
| 5-way dedup (`3,595` `targets/*/TARGET.md` + `RESULTS.md`) | Clean | `doi:10.46298/dmtcs.429` → `1` (self), `hal-00972302`/`dmtcs.episciences.org/429` → `1` (self), `0609562` → `0`, title regex → `1` (self), `\bjoyner\b` → `1` (self); `RESULTS.md`: `0` across all 5 checks. `0` siblings. |
| `tools/novelty_grep.py` (`11` keywords across all `watch/snapshots/`) | `RC=0` | `Joyner=0`, `quasi-quadratic residue=0`, `quadratic residue code=0`, `dmtcs.429=0`, `0609562=0`, `00972302=0`, `1705.06413=0`; `QQR=11` (base64 substrings in commit JSONs), `Boston=6`, `Bazzi=4`, `Mitter=50` (all unrelated). |
| `Crossref` (`10.46298/dmtcs.429`) | `HTTP 200` | `is-referenced-by-count=0`, `update-to=None`, license `hal-authorisation-v1`. |
| `OpenAlex` single-work (`W1517204591`) | `HTTP 200` | `cb=7`, `retr=False`, `counts_by_year`: `2019:1`, `2018:1`, `2016:1`, `2014:2`, `2012:1`. (`filter=cites:` skipped; subsequent `OA` search calls returned `HTTP 429`, stopped immediately.) |
| `S2` DOI lookup + `/citations` | `200` / `429` | `CorpusId: 14448284`, `cc=7`. `S2 /citations` returned **`HTTP 429`** (stopped immediately, not retried). |
| `OpenCitations v2` | `HTTP 200` | `dmtcs.429`: `0`; `10.3934/amc.2018023` (Boston–Hao 2018): `0`; `10.1109/allerton.2016.7852318` (Boston–Hao 2016): `0`; `10.1090/conm/724/14595` (Boston–Hao 2019): `0`. |
| `zbMATH` / `HAL` / `Zenodo` / `DataCite` / `Figshare` | `502`/`200`/`200`/`200`/`404` | `zbMATH`: `502` (stopped); `HAL`: `0` docs matching `"QQR" "code"`; `Zenodo`: `138` unrelated hits; `DataCite`: `1` hit (`10.48550/arxiv.1705.06413`); `Figshare`: `404`. |
| `isitsolved.com` / `lefttosolve.com` live API | `HTTP 200` | `isitsolved`: `QQR=0`; `lefttosolve`: `QQR=0`. |
| `hexagonmath.org` sitemaps (`6` child XMLs) | `HTTP 200` | Checked `pages.xml`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`: `0` hits for `qqr\|joyner\|quadratic.?residue`. |
| GitHub repo search API | `HTTP 200` | `7` repos (all QR-code typo/web apps, `0` math). |
| `arXiv` API (`7` queries) | `HTTP 200` | `qqr`: `1705.06413v1` (downloaded & scanned) + `2610.13438v2` (unrelated RL); `qqr_full`: `1705.06413v1`; `joyner_code`: `0609562v2` (self); `lcd_qr=0`; `qqr_dual=0`; `qqr_hyper`: `1705.06413v1` + 2 unrelated `p`-adic/CM papers. |
| `search_web` (`9` queries) | Checked | Covered Joyner 2008 Conj. 3 & 4, Boston–Hao 2016/2018/2019 (`10.1090/conm/724/14595`), Bazzi–Mitter 2006, Gaborit 2001/2002, LCD / formally self-dual QQR codes, Error Correction Zoo: `0` prior proofs or counterexamples. |

## 2. Full-Text OA PDFs Scanned (Swift `PDFKit`; Self-Deposits Separated)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Relation & Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_1204_4564.pdf` | 11 | 171,765 | 26,039 | 24,958 | `39870585d8d1d5c3728f5f68b0114bbc4fbb9b1a039c175c238dfa2f5750a94e` | Javelle–Mhalla–Perdrix (2012, *S2* citer), cites Joyner `arXiv:math/0609562` Proposition 1 (Weil bound) only (`0` Conj. 3/4 hits). |
| `arx_1705_06413.pdf` | 22 | 263,178 | 49,257 | 47,733 | `04c1d12544dfd9b1e39de3d83ddedc9ebea1ae576c73c3c097144350656a7736` | Boston & Hao (2017; *AMC* **12**(2):363–385, 2018 `10.3934/amc.2018023`), studies `p ≡ 3 (mod 4)` only; asserts *"QQR codes are self-dual"* without proof (citing Joyner 2008 / Gaborit `p ≡ 3 (mod 8)` only); answers Duursma RH question in negative; `0` Conj. 3 (`p ≡ 1 (mod 4)`) or Conj. 4 hits. |
| **Subtotal (non-self, disjoint)** | **33** | **434,943** | **75,296** | **72,691** | — | `n=2` |
| `arx_0609562.pdf` (self/VoR, sep.) | 18 | 238,660 | 36,984 | 35,715 | `22a93faf0b42efb14df70f76786dd3f636e0851df1a20e0754cdab94f80cf2e0` | `arXiv:math/0609562v2` (`2008-02-21`, 18 pp., differs from VoR, sep.). |
| `hal_self.pdf` (self/VoR, sep.) | 19 | 281,041 | 38,786 | 37,535 | `dcef61e3a6e234e9b6f6e1401a96b3e22ae255477a55f8dfae0de52def3e7ecf` | HAL self-deposit `hal-00972302v1` (HAL cover page + 18-pp. VoR = 19 pp., sep.). |
| `vor.pdf` (self/VoR, sep.) | 18 | 198,629 | 37,808 | 36,581 | `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592` | Target VoR (`pp. 129–146`, visually verified pp. 1, 5, 11; footer `1365–8050 © 2008 DMTCS`). |
| **Total (all valid PDFs scanned)** | **88** | **1,153,273** | **188,874** | **182,522** | — | `n=5` |

## 3. Disclosed Residuals (for Gate 5)

1. **`S2 /citations HTTP 429`** & **`OA` search `HTTP 429`** (stopped immediately, not retried; `OA filter=cites:` skipped) + `OCv2=0` for `dmtcs.429` and all three Boston–Hao papers: `OA W1517204591` reports `cb=7` (`2019:1`, `2018:1`, `2016:1`, `2014:2`, `2012:1`) and `S2` reports `cc=7`, leaving `~5` citers unenumerated directly in this fresh run (the `2` OA arXiv citers `1705.06413` and `1204.4564` were scanned directly; `cby` shows `0` citations in `2020–2026`).
2. **Closed / unretrieved / unavailable items (not bypassed):**
   - `Boston & Hao` *Allerton 2016* (`10.1109/allerton.2016.7852318`) and *AMS Contemp. Math.* **724**:277–289, 2019 (`10.1090/conm/724/14595`) — closed; preprint `arXiv:1705.06413` scanned.
   - `Bazzi` (2003 thesis), `Bazzi & Mitter` (*IEEE TIT* 52:3210–3219, 2006), `Gaborit` (2001 *ENDM* / 2002 *JCTA*), `Joyner & Kim` (2011 book chapter) — closed/secondary.
   - API limits: `zbMATH 502`, `Figshare 404`, `S2 /citations 429`, `OA search 429`.
3. **Cleanup:** `/tmp/joyner08_g3` & `tools/__pycache__` removed after programmatic SHA/sum verification; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, `CONTESTED.md` untouched; `0` commits/pushes.
