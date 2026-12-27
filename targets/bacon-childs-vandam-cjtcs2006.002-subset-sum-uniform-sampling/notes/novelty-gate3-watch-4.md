# Gate 3 Independent Novelty Receipt — `bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling` (`watch-4`)

- **Target:** `targets/bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling/` (`status: candidate`, `outcome: proved`, `owner: scout-2`)
- **Paper:** D. Bacon, A. M. Childs, & W. van Dam, *Optimal measurements for the dihedral hidden subgroup problem*, *Chicago Journal of Theoretical Computer Science* **2006**, Article 2, pp. `1–25` (submitted June 26, 2005; published October 12, 2006; `doi:10.4086/cjtcs.2006.002`, `arXiv:quant-ph/0501044v2`, `Zbl 1117.81010`; age `20.2` years)
- **Open problem (§9, p. 20, classical intermediate question):** At Kuperberg density $k = 2^{O(\sqrt{\log N})}$, produce a binary modular subset-sum solution $b \in \{0,1\}^k$ ($b \cdot x \equiv p \pmod N$) uniformly at random (almost-uniform sampling in $\mathrm{TV} \le \varepsilon$ in expected $\operatorname{poly}_c(k, 1/\varepsilon)$ time for average-case $x$). *(Quantum sampling $|S_p^x\rangle$ remains open and is not claimed by this target.)*
- **Gate 3 UTC window:** `2026-12-27T08:14:55Z` – `2026-12-27T08:18:49Z`
- **Auditor:** `watch-4` (strictly independent of `watch-2` Gate 2; did not read `notes/novelty-g2-watch-2.md` or reuse any Gate 2 PDFs)
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR`; `0` prior proofs settling classical almost-uniform sampling of binary $\{0,1\}^k$ modular subset-sum solutions at $k = 2^{c\sqrt{\log N}}$)

## 1. VoR & Self-Deposit Verification

- **Published VoR (`vor_cj06_02.pdf`):** `https://cjtcs.cs.uchicago.edu/articles/2006/2/cj06-02.pdf` (`HTTP 200`, `%PDF-`, `25` pp. == `pp. 1–25`, `262,910` B, UTF-8 `61,403` B, `59,924` chars, SHA-256 `89574baf17f89d8cc800be99833ece0cfac50f0097c9211de424ebe3a1ace70b`).
- **Visual verification:** Checked PDF pp. **1**, **20**, and **25** as rendered images:
  - p. 1 & p. 25 print **no** copyright line (`copyright hits in vor: []`); landing page `https://cjtcs.cs.uchicago.edu/articles/2006/2/contents.html` (`HTTP 200`) states `Published by Dept. CS U. Chicago. Copyright 2006 CJTCS`.
  - p. 20 matches verbatim: *"As an intermediate step, it would be interesting simply to find an algorithm for producing a subset sum solution uniformly at random."*
- **Errata / retractions:** Crossref `update-to: None`, OpenAlex `is_retracted: False`, landing page lists `0` errata.
- **Self-deposit (`self_quantph0501044v2.pdf`, separated from non-self totals):** `https://arxiv.org/pdf/quant-ph/0501044v2` (`HTTP 200`, `%PDF-`, `24` pp., `290,425` B, UTF-8 `58,866` B, `57,434` chars, SHA-256 `36ccf7013fb191fc90946d9c7570fcaf0b2ae4a47ad9b1676481549a0acbf36c`).

## 2. Citation Graph, Registry & Local Dedup Coverage

- **Crossref (`10.4086/cjtcs.2006.002`):** `is-referenced-by-count = 8`, `vol = 12`, `page = 1-25`, `update-to = None`, `license = None`.
- **OpenAlex (`W2962824714`):** `cited_by_count = 91`, `is_retracted = False`, `counts_by_year`: `2026:12, 2025:5, 2024:5, 2023:1, 2022:6, 2021:3, 2020:1, 2019:3, 2018:2, 2017:1, 2016:5, 2014:2, 2013:1, 2012:2`. (`filter=cites:` skipped per known daily `429`.)
- **Semantic Scholar (`S2`):** `HTTP 200` on `DOI:10.4086/cjtcs.2006.002/citations` (`93`, `next: None`) and `ARXIV:quant-ph/0501044/citations` (`93`, `next: None`); union = **`93/93` unique citing papers** (all `93` inspected by title/metadata; relevant OA PDFs scanned below).
- **OpenCitations v2 (`OCv2`):** `13/13` retrieved (`10.1145/1857914.1857918` resolved via Crossref as Hallgren–Moore–Rötteler–Russell–Sen 2010 *Graph Isomorphism*; `arXiv:2510.07898` downloaded and scanned below).
- **zbMATH:** `Zbl 1117.81010` (`nr_total_results: 1`).
- **DataCite (`dc.json`, `25` hits):** `Multi-Slot Full-Suffix Jump-Peel` / `distinct subset sums mod 2^k+10` / unrelated Galois/random-walk items (`0` collisions).
- **Zenodo (`zen.json`, `47,340` total, top `25` inspected):** unrelated crypto/CSP/enumeration items; `zen_25329330_pgm.pdf` downloaded & scanned below. (`ZEN` initial unencoded query `400`, rerun URL-encoded `200`.)
- **Figshare (`fig.json`):** `0` hits.
- **HAL API (`hal.json`):** `5` hits (unrelated / Anubis-gated web links, `0` matches).
- **lefttosolve (`lts.html`):** `0` matches for `subset.?sum|bacon|childs|van dam|flaxman|lyubash|generalized birthday`.
- **`tools/novelty_grep.py` across `watch/snapshots/**` (`912` files):**
  - Targeted query (`"cjtcs.2006.002" "0501044" "Bacon, Childs" "Bacon–Childs" "Flaxman" "Przydatek" "Shallue" "Ducas" "Engelberts" "Vasudevan" "generalized birthday" "almost-uniform" "dihedral hidden subgroup"`): `6 lines across 3/912 files in 0.65s` — unrelated `de Boer–Ducas–Pellet-Mary–Wesolowski`, `openai/math` matrices w/ prescribed margins, and `ECCC` `Vasudevan` LPN/NLE/ZK reports.
  - `--all "subset sum" "uniform"` hit `100`-line truncation (`41/472` files); top hits checked (unrelated `Big O Speedrun` worst-case `O(2^{0.48235n})`, `openai/math` `O(2^{0.49n})`, `2612.06520` deterministic random-weight exact solver, `2612.07156` SoS refutation degree, `Four Results on Representing...`, `ECCC TR26-135` quantum worst-case Subset Sum).
- **5-way local dedup (`targets/*/TARGET.md` + `RESULTS.md`):** DOI, arXiv `0501044`, title regex, and author regex matched **only** `bacon-childs-vandam-cjtcs2006.002-subset-sum-uniform-sampling` (`RESULTS.md`: `False`); `0` sibling duplicates.
- **Web searches (`search_web`, `15` queries):** covered Ducas–Engelberts–Loyer (*CRYPTO 2025*), Lin–Vasudevan (`2410.06856`), Joux–Kippen–Loss (`JKL24`, `ePrint 2024/282`), Feng–Jin (`2410.22267`), Shallue (*ANTS 2008*), Flaxman–Przydatek (*STACS 2005*), Lyubashevsky (*TR05-007* / *RANDOM 2005*), Minder–Sinclair (*SODA 2009* / *J. Cryptol.* 2012), Howgrave-Graham–Joux (2010), Becker–Coron–Joux (2011), Dinur (2019), Esser–May (2019), Bonnetain–Naya-Plasencia / BBSS (2020), Chen–Laarhoven, Chen–Liu–Zhandry (2022), Kuperberg (2005/2013), Regev (2004), and Simon (2026) / Gupte–Ragavan–Zhandry (2026).

## 3. Closest Prior Art Assessment (Why Still `OPEN_SO_FAR`)

1. **Ducas–Engelberts–Loyer (*CRYPTO 2025*, `arXiv:2503.23238`, `36` pp., scanned):** Reinterprets Wagner's algorithm as an approximate discrete Gaussian sampler for $q$-ary `SIS^∞` lattices with $L_0 \subseteq \{-1,0,1\}^{m-n}$, $m = n + \omega(n/\log\log n)$, $s = q/\operatorname{polylog}(n)$, time $\exp(O(n/\log\log n))$. Does **not** sample uniformly over binary $\{0,1\}^k$ modular subset-sum solutions $S_p^x$ at $k = 2^{c\sqrt{\log N}}$.
2. **Lin–Vasudevan (`arXiv:2410.06856v2`, `70` pp., scanned):** Rigorous upper/lower bounds on success probability and complexity of Wagner's $k$-Tree algorithm to *find a single* $k$-SUM collision over integers / $\mathbb{Z}_m$ (citing `JKL24`, `Lyu05`, `Sha08`). Does **not** sample almost-uniformly over all solutions $S_p^x$.
3. **Feng–Jin (*SODA 2025*, `arXiv:2410.22267v1`, `54` pp., scanned):** $\tilde{O}(n^{1.5}\varepsilon^{-2})$ randomized $(1\pm\varepsilon)$-approximate counter/sampler for `#Knapsack` ($\sum_{i=1}^n W_i x_i \le T$, **inequality** over integers), not modular equality $b \cdot x \equiv p \pmod N$.
4. **Bonnetain–Bricout–Schrottenloher–Shen (`arXiv:2002.05276v4`, `42` pp., scanned):** Classical $\tilde{O}(2^{0.283n})$ and quantum $\tilde{O}(2^{0.236n})$ search algorithms for finding a solution to random subset-sum (density $\approx 1$), improving HGJ 2010 / BCJ 2011; no uniform sampling at $k = 2^{c\sqrt{\log N}}$.
5. **Chen–Liu–Zhandry (*Eurocrypt 2022*, `arXiv:2108.11015v2`, `42` pp., scanned) & Brakerski–Kirshanova–Stehlé (`arXiv:1710.08223v3`, Nov 2026, `34` pp., scanned):** Quantum filtering / lattice-to-EDCP reductions; neither solves classical almost-uniform subset-sum sampling.
6. **Chen–Sun (`arXiv:2106.09907v2`, `19` pp., scanned):** Survey of DHSP; §6.3–6.4 summarizes Bacon–Childs–van Dam (2006) verbatim with no resolution of uniform subset-sum sampling.
7. **Gupte–Ragavan–Zhandry (`arXiv:2609.40062v1`, `11` pp., scanned):** Proves a Fourier-label information-loss barrier refuting Simon (2026); unrelated to classical uniform subset-sum sampling.
8. **West–Visnevskyi–Grinko–Larocca (`arXiv:2612.07952v1`, `28` pp., scanned):** Efficient pretty good measurements for group orbits; cites `quant-ph/0501044` only in refs (`0` subset-sum hits).

## 4. Full Verified OA PDF Scan Table (Swift `PDFKit`)

Every PDF verified `%PDF-` magic, page-1 identity, and lowercase 64-hex SHA-256 (`33/33` pairwise unique SHAs):

| File | Class | pp. | PDF bytes | UTF-8 bytes | chars | SHA-256 |
|---|---|---:|---:|---:|---:|---|
| `ax_0812_0380_cvd.pdf` | nonself | 52 | 978,039 | 283,807 | 276,630 | `483f103ba1ee341bd227ec8c04af98f12886dd4f3c1092e03196dc2a5313b2de` |
| `ax_1112_3333_kup13.pdf` | nonself | 10 | 206,169 | 47,210 | 46,211 | `f1112a499386b876553846277397c33fccfd5ec3da5bf57300b49c9a9c3326bf` |
| `ax_1608_02003_ch.pdf` | nonself | 16 | 206,848 | 45,164 | 42,490 | `f07572e0a5a3151f9413f4b890f485fd1a646891d9af0d0ea94c27fb2b244a79` |
| `ax_1608_02005_rot.pdf` | nonself | 18 | 567,902 | 50,195 | 48,752 | `fe90f4d7322ee6c422f90ea5b9944f3f6a5a0bc279a0499b09083db4864d4fb7` |
| `ax_1710_08223_bks.pdf` | nonself | 34 | 540,249 | 76,876 | 72,676 | `d0a82f48ef52306875f4a3677c4b90aca53add34c98597185b2a8e53961ac466` |
| `ax_1804_10309_chs.pdf` | nonself | 23 | 741,873 | 79,078 | 75,357 | `ddef6afdf51d8c0c73429cb5febb2f84f7b73c3e3a23d4663835d63a96f71ccc` |
| `ax_2002_05276_bbss20.pdf` | nonself | 42 | 473,793 | 106,449 | 102,714 | `e382a8b1f827f1f72a7e84b2c3e92c1e09753ae7ee0267ca59c2f312e297bcc5` |
| `ax_2105_12790_dol.pdf` | nonself | 28 | 327,436 | 70,156 | 66,798 | `b6c994976e7b90f0dda7099307e61330709820cae919e163343cb5932712bb0a` |
| `ax_2106_07634_qr.pdf` | nonself | 31 | 402,951 | 79,368 | 74,580 | `68b802c436f8ca767f3c307b8ec4b494d3068b0b953236c9b89e975ee7d4308e` |
| `ax_2106_09907_cs.pdf` | nonself | 19 | 241,024 | 37,448 | 35,307 | `628fa8db31c6b4e6bb87e824bbe97044bb38d4862f97884370b17f230e837828` |
| `ax_2108_11015_clz22.pdf` | nonself | 42 | 806,552 | 90,754 | 85,887 | `317e21c9e65aaacabec76f35dd244ce2bbfcbec41bd3587020566de0d997e00a` |
| `ax_2208_07851_abd.pdf` | nonself | 39 | 489,433 | 107,696 | 103,438 | `13beb8444ecf4f489fa76a94f2f813cf0efe8abb59193c9d6b3c621ca5a2e0d7` |
| `ax_2211_16993_yww.pdf` | nonself | 34 | 2,035,770 | 93,301 | 90,373 | `f6f99dbe3b74ee718a4a1afea2bfe88962dd32bc1f8f84a79e3084f9127ec5ca` |
| `ax_2410_06856_lv.pdf` | nonself | 70 | 1,336,468 | 157,616 | 150,478 | `3215a16403a399dfa72c23384a9248e54529c02d36c72140623b461b62c8b273` |
| `ax_2410_22267_fj.pdf` | nonself | 54 | 732,737 | 153,564 | 145,462 | `9d50973d8cbf94c8a047f63d7401e5df8e23fec0db380a62cf2ed7d09040e14e` |
| `ax_2501_12376_zcc.pdf` | nonself | 24 | 802,933 | 66,355 | 63,276 | `5431bc0f98d1ce080f136a97255c02bf8b09db50807967b74d38aafff4d41302` |
| `ax_2503_23238_del25.pdf` | nonself | 36 | 457,492 | 87,062 | 82,377 | `9eb3b3ac0693e7ffe6e3e3817e7485ebe169df16639a5bbacdd0b89de44cab77` |
| `ax_2510_07898_oc26.pdf` | nonself | 42 | 2,401,721 | 192,566 | 187,658 | `dea4917976e3df11ef8a61942e3187a02835a1b316bc672c3dfbc7ad24bbe118` |
| `ax_2512_02087_dmm.pdf` | nonself | 50 | 565,106 | 109,181 | 105,749 | `7128f8b967cbf40dc46e8d1621afe82ba090fefe3f0b25b28287742ff8b7cead` |
| `ax_2608_05321_mor.pdf` | nonself | 40 | 604,850 | 104,741 | 101,045 | `983858bdde4b6e2f4c3cb2a368058a262b7f5fe141c5830d1220b9996ed93cf7` |
| `ax_2609_40062_grz.pdf` | nonself | 11 | 425,032 | 35,763 | 34,549 | `83a5596087b7d585aa478c6887e0693fd9da804b6db40e6990b95bc8b927a5f4` |
| `ax_2609_40182_zl.pdf` | nonself | 30 | 474,868 | 76,151 | 71,868 | `017c236154678080c52aecffa56fe7eb1b0336270325b48dbb5fb3c940cd8ddb` |
| `ax_2609_40310_hdk.pdf` | nonself | 33 | 677,907 | 94,447 | 91,697 | `c4d972bb97e60496b123b37c784b287ebf50e7cd5d7fab86671fce86a2376220` |
| `ax_2611_21239_pere.pdf` | nonself | 16 | 539,431 | 81,329 | 81,035 | `bb2b72d0aea4dde355c3967724fb1624fa48bcabe149a7eb75815e0a3db29cd1` |
| `ax_2612_07952_wvg.pdf` | nonself | 28 | 708,729 | 106,675 | 101,082 | `f77f5a1adbf795cf39bed9ede0e411b630ad3a74bd2f3c86a9124e74d9203584` |
| `ax_quantph_0302112_kup05.pdf` | nonself | 11 | 173,245 | 48,841 | 47,483 | `6f8e6699ddeba7d00b18ebe4e9aa38f1524e3f043c4d31cef0bef2a8aa63a728` |
| `ax_quantph_0406151_regev04.pdf` | nonself | 7 | 95,140 | 18,544 | 18,019 | `5bf9bc391e01dbbedb5be59b87ede9393e02746cc5a413f6d91582012191228a` |
| `ax_quantph_0504083_bcvd05.pdf` | nonself | 18 | 215,944 | 52,121 | 50,290 | `6e31d3d188975b9311fc51841dfa3676928f012fc03f2e9555017fe645c299fc` |
| `ax_quantph_0507190_cvd05.pdf` | nonself | 16 | 222,539 | 38,038 | 36,779 | `a2f1ef6fa3211c3818de499378ca96dff08c3a7d819b89b5abffa0730c4baf84` |
| `jstage_klg06.pdf` | nonself | 8 | 184,447 | 34,936 | 34,206 | `a62bf4d8dd7441476ce4b29e6d46f2c74b73b83fd4afa8841d4245d0b770ad43` |
| `zen_25329330_pgm.pdf` | nonself | 4 | 129,027 | 12,518 | 12,381 | `f646757f740caf765cab7366ad05c865f20a57a8780081fbb9226574939a7fe5` |
| `self_quantph0501044v2.pdf` | self | 24 | 290,425 | 58,866 | 57,434 | `36ccf7013fb191fc90946d9c7570fcaf0b2ae4a47ad9b1676481549a0acbf36c` |
| `vor_cj06_02.pdf` | vor | 25 | 262,910 | 61,403 | 59,924 | `89574baf17f89d8cc800be99833ece0cfac50f0097c9211de424ebe3a1ace70b` |

### Separated Totals (Python-verified, `33/33` unique SHAs)

| Subset | PDFs | pp. | PDF bytes | UTF-8 bytes | chars |
|---|---:|---:|---:|---:|---:|
| Disjoint non-self (`nonself`) | `31` | `886` | `18,765,655` | `2,637,950` | `2,536,647` |
| Self-deposit (`self`: `quant-ph/0501044v2`) | `1` | `24` | `290,425` | `58,866` | `57,434` |
| Published VoR (`vor`: `cj06-02.pdf`) | `1` | `25` | `262,910` | `61,403` | `59,924` |
| **Total (incl. VoR + self)** | **`33`** | **`935`** | **`19,318,990`** | **`2,758,219`** | **`2,654,005`** |

*(Deleted wrong-paper catch: `ax_0806_3768_fp.pdf`, `astro-ph` cosmic acceleration returned by a search result.)*

## 5. Disclosed Residuals

1. `eprint.iacr.org` returned `HTTP 403` (not bypassed): `JKL24` (`2024/282`), `HGJ10`, `BCJ11`, `Dinur19`, and `Esser–May` were checked via `search_web` and `LV24` (`arXiv:2410.06856`) / `BBSS20` (`arXiv:2002.05276`); `Ducas–Engelberts–Loyer` (*CRYPTO 2025*) was fetched cleanly from `arXiv:2503.23238`.
2. `eccc.weizmann.ac.il/report/2005/007/` served an anti-bot SVG/JS HTML shell (deleted, not bypassed); Lyubashevsky 2005 (`TR05-007` / *RANDOM 2005*) and `TR26-135` were checked via `LV24`, snapshots, and `search_web`.
3. `digitalcommons.iwu.edu` (Shallue *ANTS 2008*) returned `HTTP 403`, and `people.eecs.berkeley.edu/~sinclair/papers/ktree.pdf` returned `HTTP 404` (both checked via `LV24` and `search_web`).
4. `OpenAlex filter=cites:` was skipped (known daily `429`).
5. Closed/paywalled citers and S2 entries lacking OA PDF URLs (Springer, IEEE, APS, De Gruyter, SSRN `10.2139/ssrn.7797260`, HAL `tel-02400328`, `2505.20447`, `2608.00265`, `2602.14732`) were checked at title/metadata level only.
6. Local `novelty_grep.py --all "subset sum" "uniform"` hit the `100`-line truncation limit across `41/472` files; `2612.06520`, `2612.07156`, and *Four Results on Representing...* were reviewed at snapshot-abstract level only.
7. Scope reminder: **quantum sampling** $|S_p^x\rangle$ remains open.

## 6. Hygiene

- `/tmp/bcvd06_g3` deleted (`SCRATCH_EXISTS=NO`).
- `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and `CONTESTED.md` untouched (`CONTESTED.md` absent).
- Zero commits/pushes; `0` `__pycache__`/`.pyc` created.
