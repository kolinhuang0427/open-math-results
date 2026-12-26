# Gate 3 Final Independent Pre-Publication Novelty Audit — `kitaev-ejc88-mobius-factor-cfg`

- **Auditor:** `watch-1` (independent of G2 `watch-3` `#4195`, G1 `check-1`, P1/P2 `audit-1` `#4410`/`#4427`, and owner `scout-4`)
- **UTC window:** `2026-12-26T12:00:59Z` – `2026-12-26T12:03:00Z` (initial target read `2026-12-26T12:00:42Z`)
- **Target:** Sergey Kitaev, Jeffrey Liese, Jeffrey Remmel, and Bruce E. Sagan, *"Rationality, irrationality, and Wilf equivalence in generalized factor order"*, *Electron. J. Combin.* **16**(2) (2009), `#R22`, §8.5 p. 23 (**17.1y**, `doi:10.37236/88`, `arXiv:0806.3469v1`, `ejc:v16i2r22`, `Zbl 1187.05010` / `Zbl 1392.68269`).
- **Verdict:** **`PASS`** (0 prior resolutions of §8.5, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **E-JC landing (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i2r22`):** `HTTP 200` (`21,595` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/corrections).
- **E-JC VoR PDF (`v16i2r22.pdf`):** `HTTP 200`, **`26` pp.**, **`256,443` B**, **`55,884` UTF-8 B**, **`54,045` chars** (Swift `PDFKit`), SHA-256 **`8a5d4f69d3488223625774e4e8ccc27257ba7a0f5d98b2ccb848db19bcd475f4`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: title, authors, submitted Jun 1, 2008; accepted Nov 18, 2009; published Dec 2, 2009.
  - PDF p. 19: Björner Theorem 7.1 (`u <= o(w) ≰ i(w)` slash confirmed) and Theorem 7.3.
  - PDF p. 23: §8.5 verbatim (`"Is M(u) a CFG or not?"`).
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`, `DEDUP_STRICT_HITS=0` (**`0` siblings / duplicates**).

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `0806.3469` `{}`, `v16i2r22` `{}`, `generalized factor order` (`open:4, outclaim:8, program:1, receipt:1, report:306` — unrelated Bitcoin/discrete-log/correlation-immune/Mersenne items).
- **`palomar_168.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
- **`watch/WATCHLIST.md` (`1,380,331` B):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `6` unrelated `factor` URLs (rainbow factor, Brocard–Ramanujan, affine walks).
- **`zbMATH Open API` (`curl -g`):**
  - `an:1187.05010`: `HTTP 200`, `hits=1` (self).
  - **`"factor order" "context-free"` (closed G2 timeout!):** `HTTP 404` (`0` hits).
  - `"Möbius" "factor order" "language"`: `HTTP 200`, `hits=2` (`1187.05010` and `1392.68269` — both self).
  - `au:Bjorner "Mobius function of factor order"`: `HTTP 404` (`0` hits).
- **CrossRef:** `HTTP 429` on first call (`cr_88`) — stopped immediately without retrying (G2 `watch-3` previously confirmed `CR 200`, `refby=4`).
- **OpenCitations v2 (`HTTP 200`):** `10.37236/88` (`5`), `10.1016/j.disc.2012.11.002` (`0`) — unchanged from G2.
- **Semantic Scholar:** `DOI:10.37236/88` `HTTP 200`, `citationCount=18` (unchanged from G2's `18/18` full triage!); `s2_bjorner` `HTTP 429` — stopped immediately without retrying.
- **DataCite (`state=findable,registered,draft`):** all `4` queries timed out (`HTTP 0`, `16s`) — disclosed residual (G2 already closed `dc_fo_p2` `36/36`, `dc_37236=0`, `dc_sagan_fo=3`).
- **HAL (`HTTP 200`):** `2/2` queries both **`numFound=0`**.
- **Zenodo (`HTTP 200`):** `zn_1=0`; `zn_2` (`2,679` unrelated synchronized CFL / genome grammar / MOBIUS MMV noise).
- **Figshare (`POST`, `HTTP 200`):** `fs_1=0`, `fs_2=6` (unrelated UK IPOs / Lenborough Hoard / soil / bladder cancer noise).
- **HexagonMath (`HTTP 200`):** `3/3` queries all **`count=0`**.
- **LeftToSolve (`HTTP 200`):** `20`/`15`/`10` unrelated MO/OEIS/Selberg/Bhargava items (top 4 each checked).
- **arXiv API (`HTTP 200`):** `ax_1=0`, `ax_2=1` (`1107.3262v2`, already scanned in G2), `ax_3=0`.
- **GitHub Issues (`HTTP 200`):** `gh_1=0`, `gh_2=274` (top 4 checked, incl. `the-omega-institute/trureturing-research#460` — body inspected: masked concatenation of CFLs on `arXiv:2605.08555v1`, unrelated to KLRS/Möbius/factor order).
- **Web searches (`search_web`, `3` queries):** checked Möbius function + factor order + CFG/algebraic, KLRS §8.5 (`"Is M(u) a CFG"`), and Willenbring + factor order + CFG/regular/`M(u)`. `0` resolutions found.

## 3. Non-VoR OA PDFs

- **G3 new non-VoR OA PDFs scanned:** **`0`** (all relevant OA hits — incl. `1107.3262v2` — were already covered in G2 `watch-3`'s `15` distinct non-VoR OA PDFs: `329` pp., `5,093,951` pdf B, `795,507` UTF-8 B, `766,070` chars, all `0` hits on CFG/context-free/pumping/Ogden/`M(u)`/`M(a)`).

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `429` (stopped; G2 `CR 200` `refby=4`); `S2` Björner search `429` (stopped; `10.37236/88` `cc=18` unchanged).
- `DataCite` `4/4` queries timed out (`16s`; G2 had `dc_37236=0`, `dc_fo_p2` `36/36`, `dc_sagan_fo=3`).
- `Willenbring 2011 MSU thesis` (`d.lib.msu.edu/etd/1399`) behind `go-away` anti-bot shell (not bypassed; `arXiv:1108.3899` scanned in G2); paywalled `Willenbring DM 2013` / `Chamberlain et al. AJC 2016` / `MAT-1803-113` / G2's 4 CorpusIds; broad `ZN` (`2,679`) and `GH` (`274`) noise tails; `DBLP`, `ECCC`, MathSciNet, Google Scholar.
