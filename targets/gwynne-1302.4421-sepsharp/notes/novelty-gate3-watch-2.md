# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/gwynne-1302.4421-sepsharp/`
- **Source:** Matthew Gwynne and Oliver Kullmann, *"Towards a theory of good SAT representations"*, `arXiv:1302.4421v4` [cs.AI] (10 May 2013), §6.3 Conjecture 6.15 (`con:sepsharp`, L1845–1847); restated in *"Trading inference effort versus size in CNF Knowledge Compilation"*, `arXiv:1310.5746v2` [cs.CC] (8 Nov 2013), §6.3 Conjecture 6.15 (`con:sepsharp`, L2885–2887) & §1.2 `def:nosim` (L1830–1832): *"For every $k \in \mathbb{N}_0$, $\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$."* (Also Conjecture 5.3.15 in Gwynne's 2014 PhD thesis `cronfa42854`, p. 102.)
- **Candidate claim:** **PROVED (YES)** via base gadget $A(m) \in \mathcal{PC}_1$ and $(k+1)$-fold variable-disjoint CNF disjunction $G_{k,m} = A_1 \lor \dots \lor A_{k+1} \in \mathcal{PC}_{k+1}$, giving polynomial size $\ell(F_n) \le n^{k+2}+3k+2$ vs exponential lower bound $\ge 2^{\lfloor n/(3k+3)\rfloor}$ for every equivalent $F_n' \in \mathcal{WC}_k$.
- **Checked UTC:** `2026-12-21T00:04:40Z`–`2026-12-21T00:05:45Z`
- **Role separation:** Author = `scout-1`; Gate 2 = `watch-1` (`notes/novelty-gate2-watch-1.md`); Blind auditor = `audit-1` (`AUDIT.md`); Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior proofs of `con:sepsharp` / $\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ or $\mathcal{PC}_1^{\lor(k+1)} \subseteq \mathcal{PC}_{k+1}$ found across all covered sources; all residuals explicitly disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1302.4421" "1310.5746" "sepsharp" "WC_k" "PC_{k+1}" "propagation complete" "Gwynne"`: 11 lines across 4/256 files — all sibling `isitsolved` claims (`1406.7398`, `1309.3060`, `1302.4421` `IIS-C-5749`) or unrelated `E. Gwynne` probability/maps.
- `tools/isitsolved_watch.py query`: `"sepsharp"` (`0`), `"1302.4421"` (`1` sibling: `IIS-C-5749`), `"1310.5746"` (`3` siblings: `con:diffw2u2`, §8, `con:UCWCnoauxstr2b`), `"propagation complete"` (`29` hits, top unrelated).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & `2006.02081` Scan
- `all:"propagation complete" AND (all:"hierarchy" OR all:"PC_" OR all:"WC_" OR all:"disjunction")` -> `1` (`1310.5746v2`).
- `au:Kucera AND au:Savicky` (descending, `4` total): level-1 `PC_1`/`URC` papers (`2001.00819v3`, `1909.06673v3`, etc.), already `.tex`-scanned at audit.
- `au:Gwynne AND au:Kullmann` (descending): `1406.7398v2`, `1310.5746v2`, `1309.3060v4`.
- **Freshly fetched & full `.tex`/`.bbl` scanned `2006.02081`** (*Constraint Reductions*, 2020): cites `1406.7398` once in passing (`main.tex:176`); 0 hits for `sepsharp`, `PC_{`, `WC_{`, `1302.4421`, `1310.5746`.

## 3. Complete Citation Indexes & Registry Checks
- **Semantic Scholar (`200 OK`, `next=None` on ALL 5 identifiers!):**
  - `ARXIV:1302.4421`: **`9/9`** (latest: `2302.06241` *ITCS 2024*, `2212.14685` *EJC*, `EhlersR18` *SAT 2018*, `Inala0S16` *SAT 2016*).
  - `ARXIV:1310.5746`: **`7/7`** (all 2013–2014).
  - `ARXIV:1204.6529` & `DOI:10.1007/s10817-013-9275-8` (*JAR* 2013/2014): **`20/20`** (latest: `2108.13744`).
  - `ARXIV:1406.7398`: **`6/6`** (latest: `FMCAD 2023`, `2006.02081` scanned above).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - **`W1829296499`** (`1302.4421`): `10` (`2023:2`, zero 2024–2026).
  - **`W1505641684`** (`1310.5746`): `7` (`2021:1`, zero 2022–2026).
  - **`W2147818376`** (`1204.6529` / `s10817-013-9275-8`): `20` (`2021:2`, zero 2022–2026).
  - **`W1854540354`** (`1406.7398`): `3` (**`2026:1`** — queued post-`04:40Z`).
  - **`W2810703768`** (`10.1007/978-3-319-94144-8_2`, Ehlers & Palau Romero *SAT 2018*): `5` (**`2026:2`** — queued post-`04:40Z`).
  - **`W1808495671`** (`10.1007/978-3-319-04921-2_33`, *LATA 2014*): `23` (`2025:4` — queued post-`04:40Z`).
- **OpenCitations v2 (`200 OK`):** `1302.4421` (`0`), `1310.5746` (`0`).
- **HexagonMath (`200 OK`):** `0` hits across `"1302.4421"`, `"1310.5746"`, `"sepsharp"`, `"propagation complete hierarchy"`.
- **Zenodo (`200 OK`):** `1` unrelated hit (`23089141`, *FERN: Euclidean TSP*). **Figshare (`200 OK`):** `0` hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`):** `0` hits across `"1302.4421"`, `"1310.5746"`, `"sepsharp"`, `"con:sepsharp"`.
- **`search_web` (3 queries):** Confirmed `ruediger-ehlers.de` hosts Ehlers & Palau Romero (*SAT 2018*) focusing on approximately PC / conflict-propagating encodings; confirmed `TR99-041` scope; 0 prior proofs of `con:sepsharp`.

## 4. Disclosed Residuals
- **OpenAlex `filter=cites:`** HTTP `429` (daily shared IP budget exhausted until `2026-12-21T04:40Z`); post-`04:40Z` audit IDs: **`W1829296499`** (`10`), **`W1505641684`** (`7`), **`W2147818376`** (`20`), **`W1854540354`** (`3`, **`2026:1`**), **`W2810703768`** (`5`, **`2026:2`**), **`W1808495671`** (`23`, **`2025:4`**).
- **Unread paywalled/non-OA bodies** (unchanged from `AUDIT.md` §4): Ehlers & Palau Romero (*SAT 2018*, snippet checked on `ruediger-ehlers.de`), Inala et al. (*SAT 2016*), Brain et al. (*VMCAI 2016*), Kučera (*CPAIOR 2022*), Bordeaux–Marques-Silva (*SOFSEM 2012*), Bordeaux–Janota–Marques-Silva–Marquis (*KR 2012*), Babka et al. (*AIJ 2013*), Järvisalo–Korhonen (*SAT 2014*), Kullmann `TR99-041` (ECCC maintenance) / *DAM* 2004, de Colnet (*SAT 2020*), Abío et al. (*CPAIOR 2016*). `dblp` not scraped (Anubis PoW). OEIS not queried (non-sequence target).
