# Gate 2 Independent Novelty Audit — `kitaev-ejc88-mobius-factor-cfg` (`watch-3`)

- **Verdict:** **`PASS`** (zero prior resolution of §8.5 found; `CONTESTED.md` not created)
- **Reviewer:** `watch-3` (independent of `scout-4` and `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC Window:** `2026-12-26T10:02:13Z` – `2026-12-26T10:05:22Z`
- **Target:** Sergey Kitaev, Jeffrey Liese, Jeffrey Remmel, and Bruce E. Sagan, *Rationality, irrationality, and Wilf equivalence in generalized factor order*, *Electron. J. Combin.* **16**(2) (2009), `#R22` (`26` pp., published `2009-12-02`, `doi:10.37236/88`, `arXiv:0806.3469v1`, `zbl:1187.05010` / `zbl:1392.68269`), §8.5 p. 23. Claimed outcome: `proved` (in ordinary factor order on $P^*$, $\mathcal{M}(u) = \{w : \mu(u, w) \neq 0\}$ is finite/CFG iff $|P| \le 1$, and not context-free for every $u \in P^*$ when $|P| \ge 2$).

## 1. VoR Verification, Visual Check & Local Dedup

- **Landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i2r22`):** `HTTP 200`, `21,595` B, `Published: 2009-12-02`, **0** errata/corrigenda/retractions. Pure diamond-OA final journal (zero later journal extension).
- **VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v16i2r22/pdf`):** `HTTP 200`, `256,443` B, `26` pp., `55,796` B UTF-8 / `53,957` Python chars (`PDFKit`), SHA-256 **`8a5d4f69d3488223625774e4e8ccc27257ba7a0f5d98b2ccb848db19bcd475f4`** (exact match to `TARGET.md`).
- **Visual checks (`page_image`, `medium`):**
  - **p. 19 (Theorem 7.1 Björner & Theorem 7.3):** confirmed slash on `u ≤ o(w) ≰ i(w)` (dropped in PDF text layer) and non-regularity of $\mathcal{M}(a)$ over $P=\{a,b\}$.
  - **p. 23 (§8.5 *The language $\mathcal{M}(u)$*):** verbatim match to `TARGET.md` (*"Is $\mathcal{M}(u)$ a CFG or not?"*).
- **Sibling / `CONTESTED.md` scan (`pathlib.glob`):** `0` siblings, `0` `CONTESTED.md` hits across `targets/`.

## 2. Citation Graph & Bibliometric APIs (Closing `scout-4` Residuals)

- **`OpenAlex`:** **Skipped cleanly** (daily `HTTP 429`).
- **`Crossref` (`HTTP 200`):** `10.37236/88` → `is-referenced-by-count = 4`.
- **`OpenCitations v2` (`HTTP 200`):**
  - `10.37236/88`: `5/5` (Elizalde 2016 `1504.07265`, FGMPX 2018 `1612.09003`, Bloom–Saracino 2019 `1808.04221`, Bloom–Saracino 2016 `1511.00192`, and **`10.1007/s10801-008-0140-5`** resolved via `OC Meta v1` as Sagan, *Compositions Inside A Rectangle And Unimodality*, online `2008-05-24` — pre-dates `0806.3469v1`).
  - `10.1016/j.disc.2012.11.002` (Willenbring *DM* 2013): `0`.
- **`Semantic Scholar` (`HTTP 200` on BOTH!):**
  - **`ejc88` (`10.37236/88`), `citationCount=18`, ALL `18/18` retrieved:** scanned OA items incl. `2102.07269` (`remmel21_2102`), `1808.04221` (`bs18_1808`), `1803.08818` (`ms18_1803`), `1710.04107` (`al17_1710`), `1612.09003` (`fgmpx16_1612`), `1611.04014` (`hms16_1611`), `1511.00192` (`bs15_1511`), `1504.07265` (`eliz15_1504`), `1403.5014` (`pv14_1403`), `1005.4372` (`llr10_1005`), plus `0707.1052` (Sagan 2008 pre-dates). Remaining 6 non-OA/older items are bargraphs (`MAT-1803-113`, `2019` thesis/paper), interval embeddings (`Chamberlain et al. AJC 2016`, `2013`), *The Rearrangement Conjecture* (`2014`), and *Wilf equivalence for generalized factor orders modulo k* (`2013`).
  - **`will13` (`10.1016/j.disc.2012.11.002`), `citationCount=5`, ALL `5/5` retrieved:** `1507.02983` (`eh15_1507_02983`), `1107.3262` (`sw12_1107`), `1107.5070` (`ms12_1107_5070`), duplicate `s10801-012-0347-3`, and 2011 thesis/talk *Discrete Morse Theory and Generalized Factor Order*.
- **`zbMATH Open API` (`curl -g`, `HTTP 200` on `zb_klrs` & `zb_will`):**
  - `zb_klrs`: **`12/12` hits** (`zbl:1187.05010` & `zbl:1392.68269` self, `1393.05019` PV14, `1217.05027` LLR11, `1391.05007` FGMPX18, `1255.05002` SW12, `1299.05014` Wilf mod $k$, `1391.05009` HMS18, `1259.05009` Will13, `1432.05006` MS19, plus FPSAC 2009 & 2014 proceedings).
  - `zb_will`: `2/2` (`1255.05002`, `1259.05009`). `zb_cfg`: timed out (`0`).

## 3. All 12 Mandatory Registries + `FMS 148` + `palomar_166.xml`

1. **`tools/novelty_grep.py`:** `3` unrelated lines across `3/798` files.
2. **`tools/isitsolved_watch.py query --no-fail` (live `HTTP 200`):** `0806.3469` `{}`, `37236/88` `4` unrelated Ramsey reports, `factor order` unrelated word-sense hits.
3. **`Palomar` (`watch/snapshots/watch-2/palomar_166.xml`):** `0` hits.
4. **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,224` B, `548` URLs):** `0` hits.
5. **`HAL` (`HTTP 200`):** `hal_gfo=2` (`hal-01207582` *The Rearrangement Conjecture*, `hal-01185380` self), `hal_fo_cfg=0`, `hal_klrs=1` (self).
6. **`Zenodo` (`HTTP 200`):** `zn_gfo=0`, `zn_37236=0`, `zn_fo_cfg=377` (top 5 unrelated: synchronized CFLs, genome grammars, SKogi, Treetop C#, PCFGs).
7. **`Figshare` (`HTTP 200`):** `fs_fo_cfg=0`, `fs_klrs=0`, `fs_gfo` unrelated neural-descriptor hits.
8. **`DataCite` (`curl -g`):** **`dc_fo_p2` (`11/11`, `total=36` — closed `scout-4`'s `25/36` residual!):** self/`1108.3899`/`1403.5014`/`1612.09003` (all scanned!) + 7 perfectionism/neutrosophic/amortization spam. `dc_37236=0`, `dc_sagan_fo=3` (all scanned!). `dc_will1`/`dc_will2` → `https://d.lib.msu.edu/etd/1399` (probed: `via: go-away` anti-bot challenge shell — NOT bypassed). `dc_fo_cfg` & `dc_fo_mob`: timed out (`0`).
9. **`HexagonMath` (`/api/v1/works`, `HTTP 200`):** `hx_fo=0`, `hx_sagan=0`, `hx_mob=12` (all 12 titles inspected: unrelated Manin–Peyre/Möbius/Hankel/RH/POVM), `hx_kit=15` (all 15 titles inspected: `2612.07862` word-representable graphs + Kitaev honeycomb/SYK/toric code).
10. **`LeftToSolve` (`HTTP 200`):** `lts_fo=50` (`0` filtered), `lts_kit=16` (`0` relevant), `lts_will=1` (`0` filtered).
11. **`arXiv` API (`HTTP 200` on all 5 queries):** `ax_fo_lang=15` (self + `1107.3262` + unrelated), `ax_will=5` (`1108.3899` + `1107.3262` + Lie/wordlength), `ax_sub_mob=0`, `ax_cons_mob=1` (`2011.03171v2`, **scanned below**), `ax_sagan_fac=2` (self + `1107.3262`).
12. **`GitHub` (`HTTP 200`):** `gh_repo=63` (factory order apps), `gh_iss=27` (top 10 checked, all unrelated).
- **Extra catalog:** `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies): only `Minimum.glen_halldorsson_kitaev` (`JIS 2015`, unrelated).

## 4. Full-Text `PDFKit` Scans (`15` Non-VoR OA PDFs = `15` Distinct Works)

All `15` PDFs verified for `%PDF-` magic, first-page title, and `0` hits on `context-free`/`CFG`/`pumping`/`Ogden`/`8.5`/`M(u)`/`M(a)`/`not regular`/`non-regular`/`nonregular`/`CFL`/`pushdown`/`Chomsky`.

- **Exact Python-verified totals:** **`15` distinct works | `329` pp. | `5,093,951` PDF B | `795,507` UTF-8 B | `766,070` Python chars**

| Key | Pages | PDF B | UTF-8 B | Chars | SHA-256 (prefix..suffix) | Finding |
|---|---:|---:|---:|---:|---|---|
| `al17_1710` | 16 | 208,147 | 36,763 | 35,787 | `d1f9f2da6809..f779` | Albert–Li (`arXiv:1710.04107`); `0` hits |
| `bs15_1511` | 22 | 221,358 | 54,720 | 51,967 | `6ddd19ffe20b..01ec` | Bloom–Saracino (*DMTCS 2016*); `0` hits |
| `bs18_1808` | 11 | 148,640 | 28,691 | 27,209 | `021d38529e40..fd15` | Bloom–Saracino (*EJC 2019*); `0` hits |
| `eh15_1507_02983` | 36 | 706,513 | 72,166 | 67,147 | `9f5626e00d70..3d5b` | Engbers–Hammett (`arXiv:1507.02983v3`); `0` hits |
| `eliz15_1504` | 18 | 284,198 | 48,071 | 47,076 | `42b4d4a406ff..847e` | Elizalde survey (`arXiv:1504.07265v2`); `0` hits |
| `fgmpx16_1612` | 8 | 98,535 | 18,997 | 18,816 | `82e1b9df9785..9b59` | Fidler et al. (`arXiv:1612.09003v1`); `0` hits |
| `gj20_2011` | 8 | 386,040 | 21,052 | 20,402 | `775e4d1559d8..df0d` | Gessel (`arXiv:2011.03171v2`); `0` hits |
| `hms16_1611` | 28 | 271,897 | 61,132 | 57,883 | `592be7dd0c7f..3471` | Hadjiloucas–Michos–Savvidou (`arXiv:1611.04014v2`); `0` hits |
| `llr10_1005` | 23 | 243,230 | 48,744 | 46,702 | `731a3c48d550..bc5b` | Langley–Liese–Remmel (`arXiv:1005.4372v1`); `0` hits |
| `ms12_1107_5070` | 29 | 323,321 | 72,484 | 69,392 | `1fd660f4500e..c06e` | McNamara–Sagan (`arXiv:1107.5070v2`); `0` hits |
| `ms18_1803` | 18 | 211,725 | 47,765 | 45,817 | `7670103d9487..3f31` | Michos–Savvidou (*DMTCS 2019*); `0` hits |
| `pv14_1403` | 13 | 182,729 | 33,060 | 32,271 | `49b8defe51f1..e619` | Pantone–Vatter (`arXiv:1403.5014v2`); `0` hits |
| `remmel21_2102` | 15 | 1,021,346 | 34,229 | 33,513 | `1780c31620b0..ea9` | Kitaev–Mendes (*Jeff Remmel survey*, Feb. 2021); `0` hits |
| `sw12_1107` | 31 | 293,335 | 72,423 | 69,867 | `ef82601b02bb..9686` | Sagan–Willenbring (`arXiv:1107.3262v2`); `0` hits |
| `will11_1108` | 53 | 492,937 | 145,210 | 142,221 | `122577d73f38..fac4` | Willenbring (`arXiv:1108.3899v1`, preprint of *DM 2013*); `0` hits |

## 5. `search_web` (`9` queries) & Disclosed Residuals

- **`9` `search_web` queries** (factor order + Möbius + CFG/regular/rational/Chomsky, KLRS §8.5, Willenbring, McNamara–Sagan/Sagan–Vatter/Jason Smith/Björner/Källström/Brignall, `10.37236/88`/`0806.3469`/`v16i2r22`, substring order, consecutive subword, generating function algebraic/D-finite, `10.1007/s10801-008-0140-5` / Willenbring *DM 2013* DOI) — **0 hits** resolving §8.5.
- **Disclosed residuals (for Gate 3):** `OpenAlex` skipped (`429`); `zb_cfg`, `dc_fo_cfg`, `dc_fo_mob` timeouts; **Willenbring 2011 MSU thesis (`d.lib.msu.edu/etd/1399`) behind `go-away` anti-bot shell** (not bypassed; `arXiv:1108.3899` scanned); paywalled `Willenbring DM 2013` (`10.1016/j.disc.2012.11.002`), `MAT-1803-113`, `Chamberlain et al. AJC 2016`, `2013/2014` non-OA CorpusId items (`54207288`, `41293409`, `126022214`, `209514909`); `zn_fo_cfg` (`377` unrelated hits, top 5 checked); `Björner 1993` *TCS* 117:91–98 DOI unlocated via CR; `DBLP` (Anubis PoW), `ECCC` (maint), MathSciNet, Google Scholar skipped.
