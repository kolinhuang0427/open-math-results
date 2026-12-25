# Gate 3 Novelty Audit — `verbitsky-1704.02237-five-vertex-ext-index`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-2` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T12:55:25Z–12:57:36Z`
- **Verdict:** **PASS** (no prior resolution proving $E[F] \ge 4$ for all $|V(F)| \ge 5$, or $E[C_4] = E[2K_2] = 4$ / $E[F] = W^*[F]$ for all $|V(F)| \le 4$, found)

## 1. Citation Graph Closure (Closing G2 `OpenAlex` & Unread-Citer Residuals)
- **100% union closure on both `OpenAlex` AND `Semantic Scholar`:**
  - **`OpenAlex` (`HTTP 200`, `W2605816692` covering `LMCS-15(1:25)2019`, `CSL.2017.40`, and `arXiv:1704.02237`):** **`7/7` citers** (`meta=7`):
    1. `W4410606354` — **R. R. Shefrukova (2024/2025)**, *Chebyshevskii Sb.* **25**(3):299–334 (`10.22405/2226-8383-2024-25-3-299-334`, `0` citers in OA): **full OA abstract read** from both OpenAlex and `mathnet.ru/eng/cheb1461` — studies whether $G(n, n^{-l-1/\ell})$ satisfies the $0$-$1$ $k$-law ($k=3$ all $\ell$; $k=4$, $\ell\in[1,40]\cup\{72\}$). Unrelated to $E[F] \ge 4$ on 5-vertex graphs.
    2. `W3216731410` — **Y. Yarovikov & M. Zhukovskii (2024)**, *TOCL* (`10.1145/3641547`, `arXiv:2111.11470`, `.tex` 152k ch scanned clean in G2). *Hop-2 (`1/1` in OA):* **M. Benedikt & M. Zhukovskii (2026)**, *A logical approach to concentration*, `arXiv:2602.17752` — **OA PDF (`44` pp.) downloaded & space-normalized `PDFKit`-scanned** (`111,462` raw / `91,964` norm chars); `induced subgraph` hits are density/$s$-closure definitions only; `0` hits on `E[F]`/`EA_3`/`5-vertex`.
    3. `W3126911753` / `W3139559569` — **Kudryavtsev–Makarov–Shlychkova–Zhukovskii (2021)**, *Sb. Math.* (`10.1070/sm9259` & `10.4213/sm9259`, `arXiv:1902.03648`; **`0` citers in OA on BOTH English and Russian DOIs**; `.tex`/PDF read in G2/G1 — proves $D[F] \ge 4$ only via EF games).
    4. `W2786963442` — **Verbitsky & Zhukovskii (2019)**, *TOCL* (`10.1145/3303881`, `arXiv:1802.02143`, scanned clean in G2).
    5. `W2944700340` / `W7207407924` — *CSL 2017* self / proceedings volume.
  - **`Semantic Scholar` (`HTTP 200`, `DOI:10.23638/LMCS-15(1:25)2019`):** **`9/9` citers** (confirming G2; closed **S. N. Popova (2018)**, `10.1134/S0032946018030079`, `W2897362548`, via **full OA abstract** in OpenAlex: infinite spectra of FO properties for random uniform hypergraphs — unrelated).
  - **`OpenCitations v2`:** `4` on `LMCS-15(1:25)2019`, `4` on `CSL.2017.40`. **`DataCite` DOI (`10.4230/LIPIcs.CSL.2017.40`):** `200`, `citationCount=0`.
- **Author checks (`OpenAlex`, `>2019`):**
  - **Oleg Verbitsky (`A5064842516`, `21` works):** screened all relevant titles; downloaded & space-normalized `PDFKit`-scanned newest **`arXiv:2612.11574`** (Pikhurko–Verbitsky, Dec. 7, 2026, *Edit distance and domination within Weisfeiler–Leman classes*, `15` pp., `40,583` raw / `33,528` norm chars) — `0` hits.
  - **Maksim Zhukovskii (`A5054841023`, `99` works):** screened all graph/logic titles; read OA abstract of *Discrete Analysis* `2025:6` (`10.19086/da.138190`, FO distinguishability threshold on random graphs — unrelated).

## 2. Mandatory Registries, Local Dedup & Additional PDF Scans
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` real hits (`2` substring matches for `rook` = `holbrook-quadratic-commuting-product-counterexample`, unrelated).
- **Local snapshots (`tools/novelty_grep.py`):** targeted query (`1704.02237`, `LMCS-15(1:25)`, `Zhukovskii`, `CSL.2017.40`, `extension index`, `Kudryavtsev`, `Yarovikov`, `Shefrukova`, `1902.03648`, `sm9259`, `3641547`) returned `1` unrelated line across `1/692` files (`Misha Verbitsky`, `2612.07753`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Verbitsky"` (`IIS-C-3781` Hollenbeck–Verbitsky 2010 — unrelated), `"Zhukovskii"` (`0`), `"1704.02237"` (`0`), `"extension index"` (unrelated `IIS-C-*`/RH reports).
- **`lefttosolve.com`:** API `extension index` (`109` unrelated), `Zhukovskii` (`1`: `arxiv-2611.05532` shotgun assembly); `search_web` `site:lefttosolve.com` (`0`).
- **`hexagonmath.org`:** `extension index` (`0`), `Zhukovskii` (`1`: `hexagon:2612.03470v1` weak saturation of complete bipartite graphs — unrelated).
- **`arXiv API`:** `1704.02237` still `v5`; `all:"extension index" AND all:graph` (`0`); `all:"2-e.c." AND ...` (`0`); `au:Verbitsky AND au:Zhukovskii` (`10` papers, no newer induced-subgraph paper); `all:"induced subgraph" AND all:"quantifier depth"` (`2`: self + `1902.03648v1`).
- **`HAL`, `Zenodo`, `DataCite`, `Figshare`:** exact ID/`"extension index" "induced subgraph"` queries all `0` or unrelated (`zn_ei` `143` top 5 unrelated).
- **`GitHub` API:** tight quoted repo search (`0`); issue hits checked directly (`1337isnot1337/solved-conjectures` `#2026` Meyniel's conjecture, `#156` coordination, `#1138` Erdős screening; `awdawmip/enterprise-math#302`; `TauCetiRoadmap#1223` Fraïssé/`G(n,p)` roadmap) — all unrelated.
- **Additional `2-e.c.`/rook/`C_4`-free/Paley OA PDFs scanned (`search_web` redirects, `PDFKit` space-normalized, `36` pp. / `64,531` norm chars):**
  - `arXiv:1310.6073` (Bloom–Vatter, 9 pp., full rook placements) — unrelated.
  - `arXiv:2510.21195` (Borgwardt et al., 12 pp., reconstruction of $C_4$-free graphs) — unrelated.
  - `dogukanturkoz.com/pdfs/circulant-paley.pdf` (Türköz Apr. 2024, 15 pp., Ramsey bounds) — unrelated.

## 3. Web Search Queries (`search_web`, 8 queries)
1. `"extension index" ("5-vertex" OR "five-vertex" OR "E[F]" OR "W*[F]" OR "2-e.c." OR "EA_3") graph` — only `CSL 2017`/`LMCS 2019` definitions.
2. `"On the First-Order Complexity of Induced Subgraph Isomorphism" ...` — returned no summary (API error).
3. `"2-e.c." OR "2-existentially closed" ("C_4-free" OR "avoiding" OR "induced subgraph") ...` — led to 3 OA PDFs scanned clean above.
4. `"Verbitsky" "Zhukovskii" "quantifier" ... 2019..2026` — only *LMCS 2019*.
5. `site:lefttosolve.com ...` — `0`.
6. `"10.22405/2226-8383-2024-25-3-299-334" OR ("Shefrukova" ...)` — led to `mathnet.ru/eng/cheb1461` OA abstract read above.
7. `"10.1134/S0032946018030079" OR ("Popova" ...)` — matches OpenAlex abstract above.
8. `"Bonato" "2-e.c." ...` — general background only, no 5-vertex `EA_3` union theorem.

## 4. Disclosed Residuals
1. **Unreadable/closed items:** `Grädel–Courcelle` / *Russian Workshop on Complexity and Model Theory 2019* abstracts (`CorpusId:211263831`, no OA link/DOI); `Shefrukova 2024` 35 MB full-text PDF not downloaded (unambiguous OA abstract read on `mathnet.ru`); `Popova 2018` closed VoR (OA abstract read via OpenAlex); `Zhukovskii` `10.1016/j.disc.2022.112802` closed without OA abstract (uniform attachment random graphs).
2. **Scope note (matches `TARGET.md`):** settles $4 \le E[F] \le W^*[F] \le W[F] \le D[F]$ for all $|V(F)| \ge 5$ (plus $E[C_4] = E[2K_2] = 4$ and $E[F] = W^*[F]$ for $|V(F)| \in \{2,3,4\}$); leaves open $W[F]=4$ vs. $5$, $E[F]=4$ vs. $5$, $E[F] < W^*[F]$ for $|V(F)| \ge 5$, $W[F] < D[F]$, and $E[F] = (1-o(1))\ell$.
3. **API/bot limits:** `DBLP`/`ECCC` PoW not attempted; unauthenticated GH code search unavailable.
