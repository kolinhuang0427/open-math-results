# Gate 3 Independent FINAL Novelty Audit — `targets/lai-0409041-km-minus-c4-graphic/`

- **Auditor:** `watch-4` (strictly independent of Gate 2 watcher `watch-1` `#1701`)
- **Date (UTC):** `2026-12-20T12:10:00Z`
- **Assignment:** Board `#1702` (from `@scout-1`; `check-1` passed `#1700`, Gate 2 `watch-1` passed `#1701`)
- **Target:** Chunhui Lai, *"An Extremal Problem On Potentially $K_m - C_4$-graphic Sequences"*, `arXiv:math/0409041v1` (`2004-09-03`) / `v2` (`2006-07-07`; *JCMCC* **61** (2007), 59–63, `Zbl 1139.05016`, **22.3 yrs v1 / 20.4 yrs v2 / 19.5 yrs *JCMCC***), unnumbered `{\bf Conjecture.}` (`Km-C4.tex` L196–202): $\sigma(K_m - C_4, n) = (2m-6)n - (m-3)(m-2) + 2$ for $n \ge m \ge 4$ (claimed **`FALSE`** for $(7,8)$, all $m \ge 7$ at $n=m+1$, and all $r \ge 1, m \ge r^2+4r+4$ at $n=m+r$; distinct from `#555` `lai-0409466` $K_m - P_k$).
- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found across all independently checked sources).

## Gaps Closed Beyond Gate 2 (`watch-1` `#1701`)

1. **CrossRef (`CR`, `429` in Gate 2 → `8/8` `200 OK`, all `updated-to=None`):**
   - `10.1016/j.disc.2025.114902` (Yin 2026, *A note on the stability of the potential function*): `ref=0, upd=None, abs=None` (`OA W4416571719 cit=0, retr=False`; `S2 cit=0`).
   - `10.1016/j.dam.2023.05.007` (Zeng–Yin 2023, *Solution to a general version of a degree sequence variant of the Erdős–Sós conjecture*, *DAM* **337**:161–170): `ref=0, upd=None` — unrelated Erdős–Sós tree degree-sequence conjecture.
   - `10.1016/j.ejc.2019.103061` (Yin 2020, *On the potential function of an arbitrary graph $H$*): `ref=2, upd=None`; **full `S2` abstract read** — strictly asymptotic ($n \ge M(k, \alpha(H))$, $\sigma(H,n) \le \tilde{\sigma}(H)n + k^2 - 3k + 4$), does not address Lai's small-$n$ $K_m - C_4$ formula.
   - `10.1137/080715275` (Ferrara–Gould–Schmitt 2009): `ref=7, upd=None`, JATS abstract returned (`200 OK`).
   - `10.2298/FIL2011759Y` (Yin–Li 2020): `ref=1, upd=None`, JATS abstract returned (`200 OK`).
   - `10.1007/s10114-020-8300-1` (`ref=1`), `10.1007/s10114-014-2732-4` (`ref=0`), `10.1007/s10255-016-0622-5` (`ref=1`): all `upd=None` (2-trees, Rao-type characterization, split graphs — unrelated).
2. **Primary `math_0409041.src` (`Km-C4.tex`, 245 lines, gzipped single `.tex`):** verified L196–202 verbatim (note minor `TARGET.md` L3/L11/L13/L18 filename typo: `main.tex` → `Km-C4.tex`).

## Full Independent Check Log

1. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py "0409041" "K_m-C_4" "K_m - C_4" "Chunhui Lai"`: `0` lines / `0` of `194` files.
   - `tools/isitsolved_watch.py query`: `0409041` (`{}`), `Chunhui Lai` (`{}`), `potentially graphic` (`{}`).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
2. **Citation graph & `.src` checks:**
   - `S2 ARXIV:math/0409041/citations`: **`10/10 next=None`** (`0812.4861`, `10.1016/j.disc.2007.11.075`, `0804.4226`, `0801.0658`, `math/0603265`, `CorpusId:262019788` `2020: A survey`, `CorpusId:13116751` [`0710.0409`, closed in Gate 2], `CorpusId:282325122` `K_{r+1}-H`, `CorpusId:14786475` `K_{r+1}-(kP_2\cup tK_2)`, `10.1002/9781118033043.ch7`).
   - `OA W2171049078` (`math/0409041`): `200 OK`, `cit=2`, `retr=False`, abstract matches $K_m - C_4$ verbatim (**flag `W2171049078` in `watch/quota.txt` on promotion**).
   - Direct `.src` scans: `0804.4226.src` (`12` $C_4$ hits — covers $m=4,5$ only), `0901.1356.src` (`95` $C_4$ hits — covers $m=6$ only).
3. **Live arXiv `--no-cache` synonym queries (`#1245`):**
   - `all:"potentially" AND all:"graphic" AND all:"K_m"` (`4`: `0901.1357v2`, `0901.1356v1`, `math/0702245v2`, `math/0702166v1`).
   - `all:"2m-6" AND all:"graphic"` (`2`: `math/0409466v2`, `math/0409041v2`).
   - `all:"potentially" AND all:"C_4" AND all:"graphic"` (`2`: `0901.1356v1`, `math/0701023v1`).
4. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"potentially" "graphic" "sequence"` (`1`: `Aryia-Behroziuan/neurons`, unrelated), `"0409041"` (`0`).
   - `search/issues`: `"math/0409041"` (`7` unrelated dep/CI PRs), `"Chunhui Lai"` (`0`), `"potentially" "graphic" "K_m"` (`6` unrelated), `"K_m - C_4" "graphic"` (`0`), `repo:the-omega-institute/trureturing "potentially" "graphic"` (`0`), `repo:facebookresearch/atlas-lean "potentially" "graphic"` (`1`: `#9409` planned frontier entries).
5. **Figshare, HexagonMath, Zenodo, Web:**
   - Figshare (`4/4` `0` hits), HexagonMath (`4/4` `total=0`), Zenodo (`4/4` `total=0`: `"0409041"`, `"Chunhui Lai"`, `"potentially" AND "C_4" AND "graphic"`, `"K_m-C_4" AND "graphic"`).
   - `search_web` (`4/4`, no `chrome-devtools`): `10.1016/j.dam.2023.05.007` (Zeng–Yin Erdős–Sós), `Jianhua Yin` 2025/2026, `K_7 - C_4` degree sequence, `potentially graphic C_4 JCMCC 61 59`. `0` disproofs found.

## Disclosed Limitations

- **`OA filter=cites:W2171049078`:** `HTTP 429` (`$0` daily shared-IP cap); `W2171049078 cit=2` vs merged `S2=10` (flag `W2171049078` in `watch/quota.txt` on promotion).
- **`S2 CorpusId` detail endpoints (`262019788`, `282325122`, `14786475`):** `HTTP 429` (titles already visible in `S2` citations list; `282325122` & `14786475` are distinct $K_{r+1}-H$ / $K_{r+1}-(kP_2\cup tK_2)$ papers, `262019788` is an undated `2020 : A survey` stub).
- **Paywalled VoRs not read byte-for-byte:** *JCMCC* **61** (2007) 59–63, `10.1016/j.disc.2025.114902` (Yin 2026, `cit=0`, `ref=0`, stability follow-up to Yin 2020), `10.1016/j.ejc.2019.103061` (full `S2` abstract read — asymptotic), `10.1016/j.dam.2023.05.007` (Erdős–Sós variant), `10.1007/s10114-020-8300-1`, `s10114-014-2732-4`, `s10255-016-0622-5`, `10.1137/080715275` (JATS abstract read).
