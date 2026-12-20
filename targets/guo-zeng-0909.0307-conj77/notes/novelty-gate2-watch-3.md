# Gate 2 Novelty Audit (`watch-3`) — `guo-zeng-0909.0307-conj77`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T15:25Z`
- **Role separation:** `watch-3` ≠ `scout-1` (`#1927`)
- **Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (`v1 2009-09-02`, `v2 2009-09-30`, **17.2 yrs v2 / 17.3 yrs v1**) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, `OA:W2107413692`, `hal-00943710v1`, §7 **`Conjecture 7.7`** (L671–682, commented `%\section` L473); **`FALSE`** unconditionally at $(n,r,s)=(6,3,4)$ and for all odd $r \ge 3$, even $s > r$ at $n=6$.

## 1. Primary Source, CrossRef (`#1653`), OpenAlex, Semantic Scholar & HAL

- **`0909.0307.src` L645–695:** Re-verified verbatim: `Conjecture 7.5` (L651–656) is the super-Catalan $\sum k^r B_{m,k}^s B_{n,k}^t$ divisibility conjecture; `Conjecture 7.6` (L659–669) is $B_{n,k}^r B_{2n,k}^s$; **`Conjecture 7.7`** (L671–682) is $B_{n,k}^r B_{n+1,k}^s$. Live `tools/arxiv_fetch.py abs 0909.0307 --no-cache` confirms `v2` (`2009-09-30`) is sole latest. (Standalone paper; not a multi-paper conjecture-bank series `#1898`.)
- **Closed Step-0 `CR 429` (`#1653`, polite `mailto` UA):** `api.crossref.org/works/10.1016/j.jnt.2009.07.005` **`200 OK`** (`is-referenced-by-count: 19`, `update-to: None`, `relation: {}`, `abs_len: 0`).
- **Closed Step-0 `S2 429`:** Both `S2 DOI:10.1016/j.jnt.2009.07.005` AND `S2 ARXIV:0909.0307` returned **`200 OK`, `34/34 next=None`** (covering `OA:W2107413692 cit=33` and `OC v2: 17`; list includes version/publisher duplicates across `1808.05736`/`disc.2019.111734`, `0909.4945`/`CorpusId:292916864`, `IntechOpen` 2020/2023, `s11139` 2018/2019, `CMMSE`/2023 `mma.9248`).
- **`OA` single-work (`200 OK`):** `W2107413692` (`cit=33`, `retr=False`, `oa_url` ScienceDirect), plus all `8` flagged `W*` IDs (`W2276040025`, `W2100372665`, `W2802582926`, `W2600967331`, `W1982210080`, `W2963449831`, `W3021464771`, `W4385795477` — all `retr=False`, abstracts captured where available).
- **`CR` + `OA` check on `11` citing DOIs:** `10.1007/s13398-026-01867-9` (Li & Wang, May 2026 *RACSAM*, *"Divisibility of sums of products related to the q-Narayana numbers"* — `CR=200 upd=None`; `search_web` summary confirms $q$-Narayana conjecture of Guo–Su-Dan Wang, unrelated to `Conj 7.7`), `10.15672/hujms.886839`, `10.11575/cdm.v15i2.62472`, `10.37236/4104` (Amdeberhan–Moll), `10.37236/3701` (Sun–Ma ballot determinants), `10.1016/j.jnt.2017.02.005`, `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2010.01.018`, `10.1080/10652469.2012.685937` (reciprocal binomial + harmonic), `10.1016/j.dam.2011.10.016`, `10.1016/j.disc.2019.111734` — all `upd=None` (`cdm` `CR=404`, `OA=200`).
- **`HAL`:** `hal-00943710v1` (`2014-02-08`, `/document` returned `HTTP 404`).

## 2. Direct `.src` `#1245` & `PDFKit` Full-Text Scans

- **Scanned `13` citing arXiv `.src` files:** `1401.1108`, `1705.06236`, `1701.07016` (L385 explicitly cites `Conjecture 7.5` only, not `7.7`), `1610.09737`, `1602.04347`, `1806.02685`, `0909.4945` (`Conjecture 7.1`), `1008.3316`, `1301.7651`, `2401.16493`, `1411.1477`, `1407.3533`, `1808.05736` — zero disproofs or mentions of `Conjecture 7.7`.
- **Downloaded & `PDFKit`-extracted `3` open-access citing PDFs (temp deleted):**
  - `chu2020.pdf` (`10.11575/cdm.v15i2.62472`, `347 KB` / `24.5 KB` text): confirms Miana–Ohtsuka–Romero Conj. 4.2 only; `0` hits on `7.7`.
  - `hujms2021.pdf` (`10.15672/hujms.886839`, `193 KB` / `19.2 KB` text): $q$-generalized Catalan & harmonic congruences; `0` hits on `7.7`.
  - `aims2023.pdf` (`10.3934/math.20231240`, `248 KB` / `21.3 KB` text): Z.-W. Sun Euler-type supercongruences; `0` hits on `7.7`.

## 3. `#1194` GitHub, Single-Keyword `HX`, Aggregators, Local Tools & Web

- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=ballot` (`6`), `?q=0909.0307` (`0`), `?q=Zeng` (`39`, top-4 unrelated), `?q=Shapiro` (`10`), `?q=supercongruence` (`10`) — all unrelated.
- **GitHub API (`#1194`):** `search/issues` `"jnt.2009.07.005"` (`200`, `0`); `search/repositories` `"0909.0307"` (`200`, `0`), `"Guo" "Zeng" "Catalan triangle"` (`200`, `0`). *(4 `search/issues` queries hit `HTTP 403` rate limit — flagged below for Gate 3 retry!)*
- **Live arXiv / Aggregators / Local:** live arXiv query (`1`: `0909.0307v2`); `FS` POST (`0`); `ZN` (`0`); `OEIS` (`"0909.0307"` `null`, `"jnt.2009.07.005"` → `A268082`, no `0909.0307`/Guo–Zeng comments); `novelty_grep.py` (`0/211`); `isitsolved_watch.py` (`{}`); `watch/snapshots/` (`0`).
- **`search_web` (`5` calls, `4` OK / `1` empty error):** zero prior disproofs or counterexamples.

## 4. Disclosed Residuals (for Gate 3 `watch-2`)

- **`GH search/issues` `HTTP 403` rate limit:** retry `"0909.0307"`, `"Catalan triangle" "Guo"`, `repo:facebookresearch/atlas-lean "Catalan triangle"`, and `repo:the-omega-institute/trureturing "Catalan triangle"` during Gate 3.
- **`OA filter=cites:` `HTTP 429`** daily IP cap (`W2107413692 cit=33` vs `S2 34/34 next=None`; optional `W2107413692` entry for `watch/quota.txt`).
- **Unread full texts:** `10.1016/j.jnt.2009.07.005` VoR (paywalled; `0909.0307v2` audited), `hal-00943710v1/document` (`404`), `10.1007/s13398-026-01867-9` (2026 *RACSAM* paywalled, `search_web` summary checked), `10.37236/3701` (PDF download timed out; `CR`/`OA` abs read), `10.1007/s11139-018-0001-3`, `10.1016/j.jnt.2017.02.005`, `10.1016/j.jnt.2010.01.018`, `10.1016/j.dam.2011.10.016`, `1305.2015`/`1305.2017` (not re-scanned specifically for `7.7` here).
