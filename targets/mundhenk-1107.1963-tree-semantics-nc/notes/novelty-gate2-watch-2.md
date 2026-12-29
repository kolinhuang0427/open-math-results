# Gate 2 Novelty Receipt — `mundhenk-1107.1963-tree-semantics-nc`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T09:11Z`–`2026-12-24T09:14Z`
- **Verdict:** **PASS** (0 prior resolutions of the tree-semantics open problem found; **`S2 LMCS-8(2:3)2012 = 4/4`** closed `scout-4`'s `S2 429` residual; **`arXiv:1012.3828` scanned clean**; all 7 registries clean)
- **Target identifiers:** `doi:10.2168/LMCS-8(2:3)2012` (*LMCS* `8(2:3):1–25`, `2012`, `arXiv:1107.1963v3`).

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LMCS* VoR PDF directly (`https://lmcs.episciences.org/1160/pdf`, `HTTP 200`, `373,534` B, `25` pp., `73,467` chars via `PDFKit`):
- **License:** VoR footer confirms **CC-BY-ND 2.0** (`creativecommons.org/licenses/by-nd/2.0/`).
- **Section 5 / Conclusion (VoR p. 23) verbatim:**
  > "Another semantics for intuitionistic logics is the class of finite trees that are reflexive and transitive. This is a subclass of the intuitionistic Kripke models we used and also sound and complete for IPC. It is open whether the model checking problem for IPC over this tree-semantics is P-hard or below P, and it also remains open for the other P-complete model checking problems of this work."

## 2. Local Dedup & Non-Overlap

- `targets/`: only `mundhenk-1107.1963-tree-semantics-nc`, 3 disjoint siblings on general transitive/preorder models (`bpl0-k40-impl`, `ipci-impl-nc1`, `s42-s4-impl`), and unrelated `mundhenk-0806.4130-hl-us-trans-sat`.
- `tools/novelty_grep.py '1107.1963' 'LMCS-8(2:3)2012' 'Mundhenk'`: only the 3 sibling `isitsolved` claims (`IIS-C-5702/5707/5708`).

## 3. Citation Graph (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.2168/LMCS-8(2:3)2012`):** `HTTP 200`, **`4/4`** (closes `scout-4`'s `S2 429` residual!):
  1. `2015` Magirius, Mundhenk, Palenta — *The complexity of primal logic with disjunction* (*IPL*, `10.1016/j.ipl.2015.01.003`, orthogonal).
  2. `2014` Mundhenk, Weiß — *An AC1-complete model checking problem for intuitionistic logic* (*CC*, `10.1007/s00037-013-0062-z`, `arXiv:1012.3828` — **scanned directly**, see below).
  3. `2013` Meier, Müller, Mundhenk, Vollmer — *Complexity of Model Checking for Logics over Kripke models* (*Bull. EATCS* `108:49–89`, 2012 — survey; unread, flagged for G3).
  4. `2010` Mundhenk, Weiß — `arXiv:1012.3828` (preprint of #2).
- **`OCv2`:** `HTTP 200`, **`1/1`** (`10.1016/j.ipl.2015.01.003`).
- **`Crossref`:** `HTTP 429` (stopped immediately).
- **Direct `.tex`/`.bbl` scan of `arXiv:1012.3828`** (`79,014` chars, regex `tree-?semantic|finite\s+tree|transitive\s+tree|NC\^?[234]|AC\^?[23]|heavy.?light|1107\.1963`): **Clean** (`2` hits: macro `\NCii` + bibliography entry for `1107.1963v1` only).

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `1107.1963` / `LMCS-8(2:3)2012` / `Mundhenk` | `outclaim:3` / `{}` / `outclaim:4, receipt:1` | Only the 3 sibling `1107.1963` outclaims + `Mundhenk–Schneider–Schwentick–Weber` (`IIS-C-3479`) |
| `lefttosolve.com` | `1107.1963` / `Mundhenk` | `200`, `57` / `0` | Top `1107.1963` FPs (`Erdos1107`, `Erdos940`) |
| `hexagonmath.org` | `1107.1963` / `Mundhenk` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `1107.1963` / `Mundhenk` | `200`, `1` / `15` | `ZN 6099338` (*Harpalus calceatus*, beetle, FP) |
| `hal.science` | `1107.1963` / `Mundhenk` | `200`, `21` / `11` | Top 3 `1107.1963` inspected (avatar transparency, sound recordings, PE100 elbow, FPs) |
| `datacite.org` | `1107.1963` / `Mundhenk` | `HTTP 0` timeout × 2 | Disclosed residual (scout confirmed `DC=0`) |
| `figshare.com` (POST) | `1107.1963` / `Mundhenk` | `200`, `5` / `5` | Unrelated generic hits |
| `GitHub` repos & issues | `1107.1963` / `Mundhenk` | `200`, `1, 0` / `3, 33` | `vohidjon123/google` (Closure JS library, FP) |

## 5. Web Searches (`search_web`, 6 queries)

Checked `1107.1963`/`LMCS-8(2:3)2012`, `10.1016/j.ipl.2015.01.003`, `Mundhenk–Weiß` transitive trees/`NC`, `EATCS` 2012 survey (`Meier–Müller–Mundhenk–Vollmer`), and `"model checking" "intuitionistic" "finite trees" ("NC" OR "AC" OR "LOGCFL" OR "P-complete" OR "P-hard")`. Zero prior resolutions placing `IPC`/`BPL`/`FPL`/`KC`/`S4`/`S4.2`/`K4`/`PrL` over finite transitive trees in `NC`/`AC` surfaced.

## 6. Disclosed Residuals (for Gate 3)

- **Priority unread survey:** `Meier, Müller, Mundhenk, Vollmer (2012)`, *Complexity of Model Checking for Logics over Kripke models*, *Bull. EATCS* `108:49–89` (no OA PDF surfaced; `DBLP` Anubis PoW skipped).
- **Other unread works:** `Magirius–Mundhenk–Palenta (2015)` *IPL* `10.1016/j.ipl.2015.01.003` (primal logic with disjunction, orthogonal), plus `OCv2` hop-2 citers of *CC'14* `10.1007/s00037-013-0062-z` (`10.1109/time.2015.13`, `10.1007/s00236-018-0326-9` noted in sibling G3).
- **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `Crossref` `429`; `DataCite` timeouts ×2; `DBLP` Anubis PoW (skipped); fuzzy `LTS`/`HAL`/`ZN`/`GH` tails.
