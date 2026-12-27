# Gate 3 Novelty & Prior-Art Audit — `barguno-lmcs2010-right-shallow-trs-complexity`

- **Auditor:** `watch-4` (independent Gate 3; did not author target, did not Gate-2 it, did not read `notes/` or reuse Gate 2 PDFs)
- **UTC Window:** `2026-12-27T09:40:46Z`–`2026-12-27T09:43:45Z`
- **Target:** `targets/barguno-lmcs2010-right-shallow-trs-complexity/` (`owner: scout-1`, `status: candidate`, `outcome: proved`, `TARGET.md` SHA-256 `e484631abde88204265cadeb1f493ac02d6baa7fe2b47809fcd81f890dabe045`, untouched)
- **Verdict:** **`G3_PASS` (`OPEN_SO_FAR`)** — zero prior proofs or complexity tightenings found for **(a)** right-shallow right-linear termination (`PSPACE`-complete), **(c)** shallow/flat innermost termination (`PSPACE`-complete), **(b.1)** shallow right-linear innermost termination (`PSPACE`-complete), or **(b.2)** general non-left-shallow right-shallow right-linear innermost termination (`EXPSPACE` upper bound), plain or modulo permutative theories $E$.

## 1. Version of Record (VoR) & Self-Deposit Verification

- **Paper:** Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, *Termination of Rewriting with Right-Flat Rules Modulo Permutative Theories*, *Logical Methods in Computer Science*, Vol. 6 (3:8), 2010, pp. 1–20 (submitted `2009-12-04`; published `2010-08-25`; age ~16.3 years). Precursor conference version: *RTA 2007*, `doi:10.1007/978-3-540-73449-9_16` (LNCS 4533, pp. 200–213).
- **Identifiers:** DOI `10.2168/LMCS-6(3:8)2010`, arXiv `1006.0706v3`, `lmcs:821`, LMCS landing `https://lmcs.episciences.org/821`, VoR PDF `https://lmcs.episciences.org/821/pdf`.
- **VoR PDF (`vor_lmcs821.pdf`):** `%PDF-` magic verified; `20` PDF pages matching masthead `pp. 1–20`; `261,096` bytes; `68,334` UTF-8 text bytes; `66,004` chars; SHA-256 `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6`.
- **Self-deposit (`self_1006_0706v3.pdf`):** Byte-identical to `vor_lmcs821.pdf` (same SHA-256 `cd0e1182...fae6`), tracked separately in Section 3.
- **Page, errata & license checks:** Verified p. 1 (`Submitted Dec. 4, 2009`, `Published Aug. 25, 2010`), §9 p. 19 verbatim open problem quote (*"For the decidable problems, the complexity of the given algorithms is doubly exponential, whereas we have also provided a PSPACE-hardness lower bound... As further work it would be interesting to fix the exact complexity of these problems..."*), and p. 20 printed license `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`) vs. Episciences landing page & Crossref `https://arxiv.org/licenses/nonexclusive-distrib/1.0`. Zero errata, corrigenda, or retractions (`CR update-to: None`, `CR_RTA update-to: None`, `OA is_retracted: False`, landing page `0` matches for `errat|corrig|retract`).

## 2. Citation Graph, APIs, Registries & Dedup

| Source | Status / Count | Key Notes |
| --- | --- | --- |
| Crossref LMCS (`10.2168/lmcs-6(3:8)2010`) | `HTTP 200`, `refby: 0` | `update-to: None`; `am`/`vor`/`tdm` list `nonexclusive-distrib/1.0`. |
| OpenAlex LMCS (`W2128802602`) | `HTTP 200`, `cb: 1` | `is_retracted: False`; `counts_by_year`: `2025:1`. `filter=cites:` skipped (daily `429`). |
| OpenCitations v2 LMCS (`OC_LMCS`) | `HTTP 200`, `0` rows | No indexed citing DOIs for LMCS version. |
| Semantic Scholar LMCS (`S2_DOI`) | `HTTP 200`, `1` citer (`next: None`) | `10.1016/j.jsc.2025.102474` (Vágvölgyi, JSC 2025/2026, *Tail reduction free term rewriting systems revisited*, closed). |
| Semantic Scholar arXiv (`S2_ARX`) | `HTTP 429` | Stopped immediately without retrying. |
| Crossref RTA'07 (`10.1007/978-3-540-73449-9_16`) | `HTTP 200`, `refby: 8` | `update-to: None`. |
| OpenAlex RTA'07 (`W1521422367`) | `HTTP 200`, `cb: 13` | `counts_by_year`: `2023:1, 2012:2`. `filter=cites:` skipped. |
| OpenCitations v2 RTA'07 (`OC_RTA`) | `HTTP 200`, `7` DOIs | `1` self (LMCS) + `6` non-self DOIs (all `6` resolved below). |
| DataCite (`DC`) | Timeout (`HTTP 000`, `20s`) | Residual noted below. |
| Zenodo (`ZEN`) | `HTTP 200`, `7` hits | Unrelated (Kang–Jäger permutative lifts, procountable groups, verbal collaging, etc.); `0` target hits. |
| Figshare (`FIG`) | `HTTP 200`, `0` hits | No matching records. |
| HAL (`HAL`) | `HTTP 200`, `5` hits | `4` OA PDFs downloaded & scanned (`hal_ggj08_inn`, `hal_jks15_prefix`, `hal_bcgjv10_lics`, `hal_bcgjv13_lmcs`); `lirmm-00650603` is unrelated graph-DB paper (`ParallelGDB`). |
| zbMATH (`ZBL`, `ZBL2`) | `404` / timeout (`15s`) | Residual noted below. |
| `isitsolved` (`claims.md` snapshot) | Local grep, `0` matches | `IIS-C-7052` is `boudet-dmtcs270-permuted-term-undec` (different problem); `crypto-notes` shallow cipher entries unrelated. |
| `lefttosolve.com` (`LTS`) | `HTTP 200`, `279,820` B | `0` hits for `barg`, `shallow`, `permut`. |
| `hexagonmath.org` (`HX`) | `HTTP 200`, `6` sitemaps | `pages.xml`, `2609-0.xml`, `2610-0.xml`, `2611-0.xml`, `2612-0.xml`, `2612-1.xml` (via `curl`); `0` hits. |
| GitHub repo search (`GH`) | `HTTP 200`, `total_count: 0` | `"right-shallow" OR "LMCS-6(3:8)2010" OR "permutative termination"`. |
| Local `novelty_grep.py` | `0` lines across `0/918` files (`0.52s`) | Exact query set: `"Barguno" "Barguñó" "right-shallow" "right-flat" "permutative" "1006.0706" "LMCS-6(3:8)2010" "Huntingford" "73449-9_16" "innermost termination"`. |
| Local 5-way dedup | `3,595` `TARGET.md` / `918` snapshots | Hits: `barguno-lmcs2010-right-shallow-trs-complexity` (self), `barguno-1302.6960-fo2-subterm-data` (FO2 data trees), `creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np` (pattern matching). `0` duplicate siblings. |

### Resolved Citing DOIs (`S2_DOI` + `OC_RTA` Non-Self = `7` Distinct DOIs)

1. `10.1016/j.jsc.2025.102474` (2025/2026, Vágvölgyi — *Tail reduction free term rewriting systems revisited*, closed/ScienceDirect; residual)
2. `10.1007/978-3-642-02348-4_5` (2009, Godoy, Jacquemard — *Unique Normalization for Shallow TRS*, **scanned**: `hal_gj09_unflat.pdf`)
3. `10.1007/978-3-642-27375-9_10` (2012, Jacquemard, Lozes, Treinen, Villard — *Multiple Congruence Relations, First-Order Theories on Terms...*, closed; residual)
4. `10.1007/s00200-009-0097-1` (2009, Godoy, Hernández — *Undecidable properties of flat term rewrite systems*, closed; residual)
5. `10.1007/s10817-023-09661-7` (2023, Middeldorp, Lochmann, Mitterwallner — *First-Order Theory of Rewriting for Linear Variable-Separated Rewrite Systems...*, Springer `503` / PMC JS shell `1,816` B; residual)
6. `10.1109/lics.2009.9` (2009, Creus, Godoy, Massanes, Tiwari — *Non-linear Rewrite Closure and Weak Normalization*, closed/IEEE; residual)
7. `10.1587/transinf.e93.d.953` (2010, Uchiyama, Sakai, Sakabe — *Decidability of Termination and Innermost Termination for Term Rewriting Systems with Right-Shallow Dependency Pairs*, **scanned**: `jstage_uss10.pdf`)

### Targeted Web Searches (`14` queries)

Searched Google/web index across exact phrases combining `Barguñó`/`Barguno`, `Godoy`, `Huntingford`, `Tiwari`, `Jacquemard`, `Uchiyama`/`Sakai`/`Sakabe`, `Middeldorp`/`Lochmann`/`Mitterwallner`, `Vágvölgyi`, `right-shallow`, `right-flat`, `flat TRS`, `permutative`, `innermost termination`, `PSPACE-complete`, `EXPTIME-complete`, `EXPSPACE`, `2-EXPTIME`, `2011–2026`, `thesis`/`dissertation`, and `uibk.ac.at`/`hal.science`. Zero subsequent determinations of exact complexity for Barguñó et al. (2010) §9 surfaced.

## 3. Full-Text PDF Scans (`PDFKit` / Swift)

All `8` PDFs passed `%PDF-` magic check, page-count extraction, and page-1 identity verification.

### Non-Self Disjoint OA PDFs (`6` PDFs, `6/6` unique SHAs)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `hal_bcgjv10_lics.pdf` | non-self | 11 | 259,160 | 55,056 | 53,304 | `4554f90e25284127034d7b95d25b0ed3f4fd7b842be2743c30f23b17428b4c42` | LICS'10 tree automata w/ global constraints (`NEXPTIME`/`EXPTIME`); no TRS termination complexity. |
| `hal_bcgjv13_lmcs.pdf` | non-self | 40 | 546,592 | 135,842 | 129,097 | `bcb2f11b8b8ad6d3a101fd39d3cd0ba013b08bc7496a27b0e1a38136ffe5e412` | LMCS'13 tree automata w/ local & global constraints mod flat theories; no TRS termination complexity. |
| `hal_ggj08_inn.pdf` | non-self | 22 | 357,334 | 67,402 | 63,495 | `48539bdc131fbc6643778c31556293752bae07f8a48de25d73f93de3880c5381` | Closure of TA languages under innermost rewriting (2008); `0` complexity hits on Barguñó §9. |
| `hal_gj09_unflat.pdf` | non-self | 16 | 278,849 | 45,097 | 42,931 | `d092b83bfcd912bd379ccb95352dbba865eb82e61309e19a119555feaaa20b3a` | RTA'09 unique normalization for shallow TRS (`EXPTIME` ground reducibility ref. only); no termination bounds. |
| `hal_jks15_prefix.pdf` | non-self | 21 | 488,773 | 57,373 | 53,484 | `981fb05a6560c49cef28846ef20e8e24bb6e56a0aabb19ada7bfaf5782304e57` | Prefix-context CTRSs (2015): reachability `PSPACE`-complete (left-flat non-collapsing) / `EXPTIME` (right-shallow linear); no termination/innermost-termination bounds. |
| `jstage_uss10.pdf` | non-self | 10 | 507,579 | 47,856 | 44,638 | `fde8ce8b8430f919165a1945b4fad202c8078ad40a735ecfe9060bcfaaf164a2` | IEICE May 2010 (`USS10`): decidability for right-shallow DPs; zero complexity upper/lower bounds (`PSPACE`/`EXPSPACE`/`EXPTIME`). |
| **Subtotal (non-self)** | **6 PDFs (`6` uniq)** | **120** | **2,438,287** | **408,626** | **386,949** | — | — |

### VoR & Self-Deposit PDFs (`2` PDFs, `1` unique SHA — byte-identical pair)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `vor_lmcs821.pdf` | VoR | 20 | 261,096 | 68,334 | 66,004 | `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` | Canonical LMCS VoR (`pp. 1–20`); §9 p. 19 open problem verified verbatim. |
| `self_1006_0706v3.pdf` | self_dup | 20 | 261,096 | 68,334 | 66,004 | `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6` | Byte-identical `arXiv:1006.0706v3` self-deposit. |
| **Grand Total (incl. VoR + self)** | **8 PDFs (`7` uniq)** | **160** | **2,960,479** | **545,294** | **518,957** | — | — |

## 4. Disclosed Residuals

- **Rate-limited / unavailable APIs:** `S2_ARX` returned `HTTP 429` (stopped immediately, not retried); OpenAlex `filter=cites:` skipped (daily `429`); DataCite timed out (`20s`); zbMATH REST returned `404` / timeout (`15s`).
- **Unretrieved / closed-access citing DOIs (`5` DOIs):** `10.1016/j.jsc.2025.102474` (Vágvölgyi, JSC 2025/2026 — tail-reduction-free TRSs, closed ScienceDirect), `10.1007/s10817-023-09661-7` (Middeldorp–Lochmann–Mitterwallner 2023 — linear variable-separated FORT, Springer `503` & PMC `1,816` B HTML/JS shell, not bypassed), `10.1007/978-3-642-27375-9_10` (Jacquemard et al. 2012, closed), `10.1007/s00200-009-0097-1` (Godoy–Hernández 2009, closed), `10.1109/lics.2009.9` (Creus et al. 2009, closed). Note: `OA_RTA` counts `13` citers (`7` indexed in `OC_RTA`, leaving `~6` older/unindexed RTA'07 citers unenumerated due to `OA filter=cites:` skip and `S2_ARX 429`).
- **Unchecked indices:** MathSciNet, Google Scholar, DBLP full-text, and non-English repositories.
