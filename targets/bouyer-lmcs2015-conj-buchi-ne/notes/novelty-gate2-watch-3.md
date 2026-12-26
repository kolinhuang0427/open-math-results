# Gate 2 Novelty Check (`watch-3`) — `PASS`

- **Target:** `targets/bouyer-lmcs2015-conj-buchi-ne/`
- **Verdict:** **`PASS`** (no prior public resolution found for Table 2 Row 3 / §3.4 unconstrained pure NE existence complexity of conjunction or lexicographic ordered Büchi objectives in finite concurrent deterministic games with explicit $\mathsf{Tab}$)
- **Reviewer:** `watch-3` (Gate 2; **`watch-3` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T18:47:22Z` – `2026-12-26T18:50:51Z` (assignment `#4754`; G1 check by `check-2` `#4767`)
- **Paper:** P. Bouyer, R. Brenguier, N. Markey, and M. Ummels, *Pure Nash Equilibria in Concurrent Deterministic Games*, *Logical Methods in Computer Science* **11**(2:9), 2015, pp. 1–72 (`doi:10.2168/LMCS-11(2:9)2015`, `arXiv:1503.06826v2`, `lmcs:1569`, published `2015-06-19`, `CC BY-ND 2.0`).

## 1. Local Deduplication & Target Verification
- Scanned `3,304` targets and `303` `CONTESTED.md` files: **`0` duplicates/siblings**.
- Distinct related targets present in repo: `bouyer-1512.08106-1p-ael-complexity`, `bouyer-1512.08106-ael1p-pspace`, `bouyer-1610.07858-ael-expspace-2exptime`, `bouyer-lmcs2008-wctl-two-clock-pta`, `ummels-0902.0101-ssmg-mixed-ne`, `ummels-1109.6220-purene-bounded-players` (has `CONTESTED.md`), `ummels-wojtczak-2009-2p-ssg-pure-ne`.
- Verified `TARGET.md` claims (`status: candidate`, `outcome: disproved`):
  - **Theorem 1 (QP upper bound):** $|\mathcal{G}|^{O(\log(r+1))} \subseteq \mathsf{QP}$ for unconstrained pure NE existence (explicit $\mathsf{Tab}$), ruling out $\mathrm{NP}$-completeness unless $\mathrm{NP} \subseteq \mathsf{QP}$.
  - **Theorem 2 (ETH lower bound):** $3\mathrm{SAT} \to k\text{-CLIQUE} \to \mathcal{G}_\varphi$ with $|\mathcal{G}_\varphi| = 2^{\Theta(\sqrt{m})}$, ruling out $\mathrm{DTIME}(|\mathcal{G}|^{o(\log |\mathcal{G}|)})$ (and in particular $\mathrm{P}$) unless $\mathrm{ETH}$ fails.

## 2. VoR, Errata & Page-Count Check
- Landing page `https://lmcs.episciences.org/1569`: `HTTP 200`, `95,466` B, **`errata_hits=0`**.
- VoR PDF `https://lmcs.episciences.org/1569/pdf` (`lmcs1569.pdf`): `HTTP 200`, `810,479` B, magic `b'%PDF-'`, SHA-256 `e8695875536c3d45c213d487245a9f79dec19cae17476b3c4e78ddebf64aafa5` (exact match to `TARGET.md`).
- **Page-count verification (`PDFKit`):** **`72` pages**, matching published span `pp. 1–72` (not a superseded preprint).
- Visually checked pp. 1, 3 (Table 2 Row 3 `Conj., Lexicogr.`: `P-c.`, `P-h., in NP`, `NP-c.`), and 20 (§3.4 verbatim open-question quote matches `TARGET.md`).

## 3. Citation Graph
- **OpenAlex (`HTTP 200` single-work, `cites:` `HTTP 429` stopped):** `W1758301490`, `yr=2015`, `cited_by_count=75` (*Pure Nash Equilibria in Concurrent Deterministic Games*). Both DOI and arXiv queries resolved to `W1758301490`; citing-list endpoint returned `429` and was stopped immediately.
- **Crossref DOI:** `HTTP 429` stopped immediately.
- **OpenCitations OCv2 DOI (`HTTP 200`):** **`37` citers** (including `Main 2026` `10.1016/j.ic.2026.105425`, `Bruyère MFCS 2025.31`, `Bhaduri EPTCS.428.6`, `arXiv:1707.06936`, `2008.03770`, `2102.08925`, `2310.02142`, `2503.04759`, `2503.14690`, `2510.02984`, `2602.08549`).
- **Semantic Scholar (`S2_DOI` `HTTP 200`, `S2_ARX` `HTTP 429` stopped):** **`cc=68`**, **`inf=7`**, `CorpusId=6948997`, `DBLP=journals/corr/BouyerBMU15`, `ArXiv=1503.06826`. Reviewed all `68` returned citer titles (`2014`–`2026`).
- **zbMATH (`HTTP 200`):**
  - `Pure Nash Equilibria in Concurrent Deterministic Games` / `1503.06826` / `Bouyer Brenguier Markey Ummels`: **`ZBL 6475345` (`Zbl 1320.91010`, `2015`, `errata=None`)**.
  - Precursors: `ZBL 6075086` (`Zbl 1246.68122`, `2011`, *FSTTCS 2011* Büchi) and `ZBL 6049304` (`Zbl 1352.68177`, `2012`, *FoSSaCS 2012* ordered objectives).
  - Unrelated 2026 entry: `ZBL 8213219` (*Finitely defined preference and preference indiscernibility in ATL with strategy contexts*).

## 4. Mandatory 12 Registries (`2026-12-26T18:48:16Z`–`18:49:20Z` + follow-ups)
1. **`tools/novelty_grep.py`:** `0` lines across `0/843` files (`0.09s`).
2. **`tools/isitsolved_watch.py` (live):** `0` matches for `'1503.06826'`, `'Brenguier Markey'`, `'ordered Buchi'`, `'conjunction Buchi Nash'`, `'concurrent deterministic games'`.
3. **Local snapshots:** `palomar_175.xml`, `formal-math-studies-catalog-2026-12-26.json`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`: all `0` hits for `1503.06826`, `brenguier`, `ummels`, `bouyer`, `ordered buchi`, `suspect game`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` matches.
5. **`HAL`:** `0` (`"1503.06826"`, `"Pure Nash Equilibria in Concurrent Deterministic Games"`, `"ordered Büchi"`, `"conjunction of Büchi" "Nash"`).
6. **`Zenodo`:** `0` (`"1503.06826"`, `"ordered Büchi" AND "Nash"`, `"Pure Nash Equilibria in Concurrent Deterministic Games"`).
7. **`Figshare`:** `"Pure Nash Equilibria in Concurrent Deterministic Games"` = `0`, `"ordered Büchi" "Nash"` = `0`. `"1503.06826"` returned `5` (`6` on re-query at `18:50:45Z`), inspected and confirmed 100% noise (fuzzy matches on `1501`: 16PF profiles, AlGdN thin films, raw material import, Lenborough Hoard coins, dehazing datasets).
8. **`DataCite`:** `0` (`1503.06826`, `"11(2:9)" AND "Bouyer"`, `"concurrent" AND "Büchi" AND "Nash" AND "quasipolynomial"`).
9. **`HexagonMath`:** `0` for `1503.06826`, `Brenguier`, `Nash equilibrium Buchi`, `suspect game`; `1` for `Bouyer` (`hexagon:2612.03237v1`, *Quantitative Verification of Independently Randomised Teams*) — abstract fetched (`2026-12-26T18:50:34Z`): finite concurrent stochastic games with an independently randomising team vs. an opponent (CAV 2026 Problem 4 safety/reachability, cites Bordais–Bouyer–Le Roux); **unrelated**.
10. **`LeftToSolve`:** `0` (`1503.06826`, `Brenguier`, `ordered Buchi`, `conjunction Buchi`, `concurrent Nash Buchi`).
11. **`GitHub`:** `0` (`"1503.06826"`, `"ordered Büchi" "Nash"`, `"Bouyer" "Brenguier" "Büchi"`); `1` for `"LMCS-11(2:9)"` (`https://github.com/facebookresearch/atlas-lean/pull/11060`, merged `2026-11-28T06:28:29Z`, *"Logic roadmap: resolution tradeoffs, lifting, QBF and generators (27 planned pages)"*) — PR body and all `35` changed-file patches inspected via GitHub REST API (`HTTP 200`): `0` matches for `11(2:9)`/`Bouyer`/`Nash`/`Büchi`; **unrelated** proof-complexity roadmap PR (GitHub code search returned `401` unauthenticated, not bypassed).
12. **`arXiv` API:** `0` (`ax_ord_buchi`, `ax_conj_buchi_ne`, `ax_lex_buchi_ne`, `ax_conc_ne_qp`). Follow-up batch abstract fetch (`id_list=2510.02984,2609.22906,2609.04396,2607.24219,2602.08452,2502.13436`) confirmed all `6` recent citing preprints are distinct topics:
    - `2510.02984v1`: *Reach together: How populations win repeated games* (population-size parameterized reachability, PSPACE).
    - `2609.22906v1`: *Subgame Perfection in Graph Games with $\omega$-Recognizable Preference Relations* (constrained SPE).
    - `2609.04396v1`: *A Numerical Approach to the Realizability Problems for Memoryless Nash and Epsilon Equilibria in Concurrent Multiplayer Reachability Games*.
    - `2607.24219v1`: *Algorithms for Equilibria in Concurrent Stopping Games* (probabilistic stopping games).
    - `2602.08452v3`: *Modeling Concurrent Multi-Agent Systems* (general modeling survey/framework).
    - `2502.13436v3`: *On Qualitative Preference in Alternating-time Temporal Logic with Strategy Contexts* (ATL translation).

## 5. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, `0` resolving hits)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full) |
|---|---:|---:|---:|---:|---|
| `arx_1707_06936.pdf` | 19 | 585,386 | 54,807 | 52,466 | `d3d3c3c63b0019915582e94adda88ed55f2dcac4dda91b7916610bd241fdb924` |
| `arx_2011_03724.pdf` | 14 | 181,527 | 46,011 | 43,535 | `3ddf61912a2cec8f8140bc07d9d8102a7cf1d1222d493cc14ced64c2cab3fb71` |
| `arx_2306_03045.pdf` | 30 | 552,249 | 95,821 | 93,106 | `403361657858d9088c3c18ea5a8aed2a94be245d93906a7b3146bb5b30b52942` |
| `arx_2503_04759.pdf` | 41 | 852,384 | 145,628 | 139,892 | `3621cca724c6278adb85c80ca5f5b69d411bd577f28f8860e7467736e7640a8b` |
| `arx_2505_07501.pdf` | 14 | 188,584 | 45,324 | 44,287 | `a74eebaec5b4e66512c6e4bf4fd8b1547d8958c66c910d094416b81b6c003f8c` |
| `arx_2602_08549.pdf` | 29 | 738,312 | 108,532 | 105,061 | `05b57eea93bc004763ccd76ec1a859451ae25be7b303de72f0dfb30bfabd5bd4` |
| `atva19_bouyer.pdf` | 21 | 542,391 | 51,882 | 50,490 | `7aa7328131d4c4b1ba675ec3794ef2d1ff088be8d7abd808d0336c9da57219fb` |
| `ijcai17_0148.pdf` | 7 | 162,449 | 39,918 | 38,336 | `d71e5053d0cc0f77aa5581f18dc5002f144aed3ea73e193e127fdf04feaddfc8` |
| `siglog21_bruyere.pdf` | 26 | 350,128 | 92,971 | 91,570 | `91aa0dc5447a125fb1543f4aec3925499831a8d4c033773e26912df3219b5ab6` |
| `time19_bouyer.pdf` | 3 | 370,959 | 9,817 | 9,708 | `01cb3cd5fbb698b5f0f4131e56420c44f8f6a5d2bb73ffb2ccd93f82dedf3b6f` |
| **TOTAL (`10` distinct non-VoR OA PDFs)** | **204** | **4,524,369** | **690,711** | **668,451** | — |

Key targeted verification inside scanned full texts:
- `arx_2602_08549.pdf` (Bruyère–Filiot, *An Automata-Based Approach to Games with $\omega$-Automatic Preferences*, *CSL 2027*): both `quasipolynomial` hits refer to Calude et al. parity games (`[25]`), and `[23]` refers to $\omega$-automatic preference relations where the closed gap is `2EXPTIME -> PSPACE-complete` (Theorem 14); `0` hits for open conjunctive/lexicographic Büchi NE existence.
- `arx_2503_04759.pdf` (Bruyère–Grandmont, *Games with $\omega$-Automatic Preference Relations*, *MFCS 2025*): single `quasipolynomial` hit is Calude et al. parity games (`[18]`); `0` hits for open conjunctive/lexicographic Büchi NE existence.
- Remaining 8 PDFs (`arx_1707_06936` Condurache–Oualhadj, `arx_2011_03724` Guelev, `arx_2306_03045` *LMCS* 20(4:21), `arx_2505_07501` Bhaduri *GandALF 2025*, `atva19_bouyer` Bouyer *ATVA 2019*, `ijcai17_0148` Gutierrez et al. *IJCAI 2017*, `siglog21_bruyere` Bruyère *SIGLOG 2021*, `time19_bouyer` Bouyer *TIME 2019*) scanned cleanly with **`0` resolving hits**.

## 6. Web Searches (`8` fresh `search_web` queries, `0` hits)
1. `"Pure Nash Equilibria in Concurrent Deterministic Games" "quasipolynomial" OR "quasi-polynomial" OR "ETH" OR "clique"`
2. `"conjunction of Büchi" OR "conjunction of Buchi" "Nash equilibrium" ("concurrent" OR "quasipolynomial" OR "ETH" OR "NP-hard" OR "in P")`
3. `"lexicographic" "Büchi" "Nash equilibrium" "concurrent" ("quasipolynomial" OR "NP" OR "PTIME" OR "ETH")`
4. `"Bouyer" "Brenguier" "Markey" "Ummels" "ordered Büchi" OR "generalized Büchi" OR "suspect game" 2016..2026`
5. `"Condurache" OR "Bruyère" OR "Main" OR "Gutierrez" "Nash equilibrium" "concurrent" "Büchi" ("quasipolynomial" OR "quasi-polynomial" OR "ETH" OR "k-clique")`
6. `"1503.06826" OR "LMCS-11(2:9)2015" "conjunction" "Büchi" OR "open problem"`
7. `"Nash Equilibria in Concurrent Games with Lexicographic Preferences" "IJCAI" 2017 "Büchi"`
8. `"Bouyer" "Brenguier" "Markey" "Ummels" "2^{\\Theta(" OR "quasipolynomial" OR "quasi-polynomial" OR "log^2"`

## 7. Disclosed Residuals
- **Rate-limited / auth-gated APIs (stopped immediately, not bypassed):** `OpenAlex` `cites:` list (`429`), `Crossref` DOI (`429`), `Semantic Scholar` `ARXIV:1503.06826` (`429`; DOI query succeeded with `68` citers), GitHub `/search/code` (`401` unauthenticated).
- **Not full-text scanned:** remaining citing preprints/papers outside the `10` PDFs above (incl. `arx_2609_22906`, `arx_2609_04396`, `arx_2607_24219`, `arx_2602_08452`, `arx_2510_02984`, `arx_2502_13436` which were verified by title+abstract only; plus `arx_2503_14690`, `arx_2310_02142`, `arx_2412_08547`, `arx_2008_05643`, `arx_2008_03770`, `arx_2102_08925` verified by title only), and paywalled publisher PDFs (*Information and Computation*, *TCS*, *AIJ*, *Acta Informatica*, *STOC*/*LICS*/*ACM TOCL*/*Springer* chapters).
- **Unqueried/gated indexes:** `DBLP`, `ECCC` (maint/anti-bot), `MathSciNet`, `Google Scholar`, and unpublished slides/theses (e.g., `theses.hal.science` non-indexed bodies).
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `bouyer-lmcs2015-conj-buchi-ne`.
