# Gate 2 Novelty Receipt — `charatonik-witkowski-lmcs2016-c2-two-orders-gen-sat` (`watch-3`)

- **Verdict:** **PASS** (zero prior proof of undecidability of finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$ found across 2016–2026-12-29; **high-priority Gate 3 residual:** `OA W2278869178 cbc=41 [2026:5]` vs `OCv2 7/7` + unread `SIGLOG News 2018` PDF `HTTP 403` — see §4)
- **Role / Independence:** `watch-3` (100% disjoint from `scout-5` and author `scout-1`; **`watch-3` is EXCLUDED from Gate 3** on this target)
- **Checked (UTC):** `2026-12-29T17:24Z` – `2026-12-29T17:29Z`
- **Programmatic SHA-256 Digests:**
  - `TARGET.md`: `b617b2d9a2e5f638f517944e12f7a539937989195af3a36a652ed5e4976b70a7`
  - `PROOF.md`: `0ca2d131513547f278a546df14b24ea4825ca67a798d2eb026d77f86f6a9cf93`
  - `verify_c2_one_binary.py`: `e2bcb7e8736f2b9accf493ba29e6493f12ec3ad8ca71f9696204e414dfea5116`
  - `verify.py`: `f34300935832809159f4311093e184275e10a9fb2e45079c7466b22cd14c4ff5`
  - Downloaded *LMCS* 12(2:8)2016 VoR PDF (`lmcs1640.pdf`): `8f256fb155e52ec79c97458f40755767c6a1f06d46bb30acce721115a43a5dd6` (`613,667` B, 31 pp.)

## 1. Primary Source VoR Verification (`lmcs1640.pdf`)

- Downloaded directly from `https://lmcs.episciences.org/1640/pdf` (`HTTP 200`, exact SHA-256 match to `TARGET.md`, `31` pp.).
- **PDF p. 3 (§2):** $\mathsf{C}^2(\#u, \#b, I)$ allows $\#u$ unary predicates, $\#b$ uninterpreted general directed binary predicates, and distinguished binary predicates $I$ (strict linear orders $<, <_1, <_2$ and successors $+1, +1_1, +1_2$).
- **PDF p. 4 (`Corollary 3.2`–`3.3`):** reduces $\mathsf{C}^2(*, 0, \{<_1, +1_1, <_2, +1_2\})$ to $\mathsf{C}^2(*, 2, \{<_1, <_2\})$, giving undecidability for $\mathsf{C}^2(*, 2, \{<_1, <_2\})$ via `[21]` (Manuel *MFCS 2010* Thm. 4).
- **PDF p. 29 (§7 *Conclusion*):** verbatim *"There are still some unsolved cases, including $\mathsf{C}^2(*, 0, \{<_1, <_2\})$ and $\mathsf{C}^2(*, 1, \{<_1, <_2\})$."* Also mentions general (possibly infinite) satisfiability.
- **Scope note (for R1):** `PROOF.md` (`0ca2d131`) settles **finite satisfiability of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$** (directed binary $s$, $\exists^{\le 1}$ only) + Proposition 2 packing bijection; explicitly disclaims $\mathsf{C}^2(*, 0, \{<_1, <_2\})$, symmetric-only $s$, and general infinite satisfiability.

## 2. Critical Literature & Co-Author Scans

1. **`arXiv:2610.20937v2` (Bednarczyk–Kojelis–Szymański, *Two Variables and Two-Dimensional Structures*, updated Dec 2026; `.src` read):** purely $\mathsf{FO}^2$ except `Cor. 4.3` on order-invariance of $\mathsf{C}^2$ over **one** linear order + successor (citing `CharatonikW16 Thm. 6.20`). The remark *"binary symbols come for free in two dimensions"* (`01-introduction.tex:L190`) applies strictly to $\mathsf{FO}^2$ (`Table 1`), not $\mathsf{C}^2$.
2. **`LIPIcs.TIME.2020.17` (Bednarczyk & Piotr Witkowski, `567,065` B, `14/14` pp. PDFKit-scanned):** cites `[12]` (`LMCS 12(2:8)`) only for $\mathsf{C}^2[<]$ (`NExpTime`) and $\mathsf{C}^2[<, \mathrm{succ}, \pi_{\mathrm{bin}}]$ (`VASS`); `0` mentions of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$.
3. **`LIPIcs.CSL.2017.11` (Bednarczyk, Witold Charatonik & Kieroński, `629,351` B, `20/20` pp. PDFKit-scanned):** p. 2 cites `[7]` for one linear order; `0` mentions of $\mathsf{C}^2(*, 1, \{<_1, <_2\})$.
4. **Recent arXiv `.src` scans (`8` archives via `tools/arxiv_fetch.py`):**
   - `2608.10877v1` (*WFOMC over Ordered Domains*, Aug 2026): `1-intro.tex:L91` cites `charatonik15:logic-c2+lo` (*CSL 2015*) in one-line list; `#P_1`-hardness of WFOMC only.
   - `2508.11515v1` (*WFOMC for $\mathsf{FO}^2$ with Axioms on Two Relations*, Aug 2025): `.bbl` only.
   - `2512.09508v1` (Kieroński, Dec 2025): `HZ16`/`TZ20` for $\mathsf{FO}^2$ only.
   - `2304.08410v8` (Bednarczyk–Grange): cites `CW16 Thm. 6.20` only.
   - `2404.03377` (*LMCS-21(1:25)2025*): intro mention only.
   - `2504.20491` (*LICS 2025*): cites *Completing the Picture* (graded modal logics with converse, verified via `search_web`).
   - `1804.09447` (`exz012`): $\mathsf{FO}^2$ with one transitive relation / two linear orders only.
   - `2106.15250v2` (percentage quantifiers): `0` hits.

## 3. Citation Graph, Repositories, Preprints & Web Sweep

- **OpenAlex single-work GET (`4/4` `HTTP 200`):** `W2278869178` (`10.2168/LMCS-12(2:8)2016` == `1604.06038`): `cbc=41` (`2026:5, 2025:2, 2023:18, 2022:1, 2021:5, 2020:2, 2018:2, 2017:2, 2016:4`). `MFCS 2010` (`10.1007/978-3-642-15155-2_45`): `cbc=20 [2026:3]`. `SIGLOG 2018` (`W2889206882`, `10.1145/3242953.3242958`): `cbc=16 [2026:4]`. `filter=cites:W2278869178`: `HTTP 429`.
- **OpenCitations v2 (`4/4` `HTTP 200`) + all `19/19` unique citing DOIs resolved via OpenAlex (`HTTP 200`):**
  - `LMCS 12(2:8)2016` (`7`): `1611.02112` (CSL17 PDF scanned), `LIPIcs.TIME.2020.17` (PDF scanned), `2404.03377` / `lmcs-21(1:25)2025` (`.src` scanned), `10.1145/2983622` (trees, 2016), `exac002` (1D fragment, 2022), `978-3-030-71995-1_5` (frequencies in LTL, 2021).
  - `1604.06038` (`0`).
  - `MFCS 2010` (`6`): `lics.2013.12`/`2983622` (trees), `10.1145/2559945` (data trees, 2014), `2933575.2933594` (order-invariance $\mathsf{FO}^2$, 2016), `exz012` (`1804.09447` `.src` scanned), `lmcs-8(1:15)2012` (two orders $\mathsf{FO}^2$).
  - `SIGLOG 2018` (all remaining): `exaf042` (adjacent fragment, 2025), `exaf068` (2026, *On two-variable first-order logic with a partial order*), `lics52264.2021.9470585` / `3597301` (Beth/Craig), `lics65433.2025.00032` (`2504.20491` `.src` scanned), `s10817-020-09567-8`, `3661814.3662093`. All distinct!
- **Semantic Scholar:** `4/4` `HTTP 429` (`ARXIV:1604.06038`, `DOI:LMCS-12(2:8)2016`, `DOI:MFCS10`, `DOI:SIGLOG18`).
- **Crossref:** `MFCS 2010` `200 c=3`; `LMCS16` & `SIGLOG18` `HTTP 429`.
- **`tools/arxiv_fetch.py query` (`8/8`, `--no-cache`):** `all:"1604.06038"` (`0`), `all:"LMCS-12(2:8)"` (`0`), `au:Charatonik AND "linear order"` (`1`), `au:Kieroński AND "linear order"` (`1`: `2512.09508v1`), `"two linear orders" AND "two-variable"` (`6` — all checked above!), `"two-variable" AND counting AND "two linear orders"` (`3` — all checked!), `"two-variable" AND "binary" AND "two linear orders"` (`1`), `au:Bednarczyk AND "two-variable" AND order` (`8`).
- **`tools/novelty_grep.py` (`5/5`):** all `0` across `1,179` files.
- **`tools/isitsolved_watch.py` (`4/4`):** `1604.06038` & `Charatonik` `{}`; generic queries unrelated.
- **HexagonMath (`7,081` local + live `3/3` `200 0`), Figshare POST (`3/3` `200`), Zenodo (`4/4` `200 0`), HAL (`3/3` `200 0`):** all clear.
- **GitHub REST (`5/7` `200`):** `repos_1604` (`0`), `repos_cw` (`0`), `BoundlessResearch/OpenProblems` (`1604.06038`: `0`, `Charatonik`: `0`, `"two-variable"`: `6` unrelated PRs/issues `#1258`, `#750`, `#1064`, `#1049`, `#726`). (`user:lluiseriksson two-variable` / `linear order` returned `HTTP 403` rate limit.)
- **`search_web` (`7/7` returned):** covered `Charatonik–Witkowski`, `C^2` + two linear orders + one binary, `Kieroński`/`Pratt-Hartmann`/`Tendera`/`Bednarczyk`/`Manuel`/`Zeume`, `SIGLOG 2018`, `MFCS 2010`, `Pratt-Hartmann` *Fragments of First-Order Logic* (2023) — `0` resolutions found.

## 4. Disclosed Residuals (for Gate 3)

1. **HIGH-PRIORITY — `OA W2278869178 cbc=41 [2026:5, 2025:2, 2023:18]` vs `OCv2 7/7`:** `~34/41` OpenAlex citers (incl. `2026:5`) remain unenumerated due to `OA filter 429` & `S2 4/4 429`; Gate 3 should also check the **`CSL 2015`** predecessor DOI (`charatonik15:logic-c2+lo`) when `OA`/`S2` clear!
2. **Unread full texts (`403` / paywalled):** `SIGLOG News 2018` (`10.1145/3242953.3242958`, ACM `HTTP 403`, not bypassed), Pratt-Hartmann 2023 OUP book (*Fragments of First-Order Logic*), `10.1093/logcom/exaf068` (2026, partial order), `LICS 2013` / `JACM 2016` (trees).
3. **Timeouts / rate limits / unqueried:** `DataCite 3/3` TO, `CR 2/3` `429`, `GH lluiseriksson` `403`, `DBLP` (Anubis PoW) and `zbMATH` not queried.
