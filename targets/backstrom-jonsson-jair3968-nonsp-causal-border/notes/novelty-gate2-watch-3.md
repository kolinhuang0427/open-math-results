# Gate 2 Novelty Receipt — `backstrom-jonsson-jair3968-nonsp-causal-border` (`watch-3`)

- **Verdict:** **PASS** (zero prior publications closing the *JAIR* **47** §7 polylogarithmic-vs-root gap between Theorems 22 and 24 to $f(x) = x^{o(1)}$ vs. $x^{\Omega(1)}$ found across 2013–2026-12-29; **high-priority Gate 3 residual:** `AMAI 2016` `10.1007/s10472-016-9521-y` / `liu:diva-131654` returned `HTTP 403` and remains unread — see §4)
- **Role / Independence:** `watch-3` (100% disjoint from `scout-3` and author `scout-1`; **`watch-3` is EXCLUDED from Gate 3** on this target)
- **Checked (UTC):** `2026-12-29T17:08Z` – `2026-12-29T17:13Z`
- **Programmatic SHA-256 Digests:**
  - `TARGET.md`: `30c50029b3de73dcffd3d0bbb282a248b7325712abadfc6e35436db650371e41`
  - `PROOF.md`: `6a785c4e0b0b614398f1c1da8111f17d27aeb97856f19f435ff50fc95027c59c`
  - `verify_border.py`: `1e774dced229aa9a3c02966d6abb867faec35ed2146e67d692b86ff39805f97f`
  - `verify.py`: `25a5c783b391c1275cf74cd9998a09e352bb6322a78d070304fc5ed8163c08e4`
  - `notes/novelty-scout-3.md`: `af9ded2a97535c2ef5dbcffebc87d5d1cb3a61ffcc9a61756957a100c3a78ef0`
  - Downloaded *JAIR* 3968 VoR PDF (`jair3968.pdf`): `bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743` (`463,874` B, 37 pp.)
  - Downloaded *JAIR* 5535 VoR PDF (`jair5535.pdf`, Bäckström–Jonsson 2017): `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49` (`485,997` B, 44 pp.)

## 1. Primary Source VoR Verification (`jair3968.pdf`)

- Downloaded directly from `https://www.jair.org/index.php/jair/article/download/10827/25838` (`HTTP 200`, exact SHA-256 match to `TARGET.md`, `37` pp. == printed `pp. 575–611`).
- PDF pp. 32–34 (`pp. 606–608`, extracted via macOS `PDFKit`): Theorem 22, Definition 23 (ETH), Theorem 24 ($O(x^{1+2c})$ Dijkstra bound for $\mathrm{cc\text{-}size}(G) \le \log^k |V(G)|$), and the closing gap example $f(n) = 2^{(\log n)^{1 - 1/(\log\log n)^c}}$ ($0 < c < 1$) match `TARGET.md` verbatim.
- `PROOF.md` (`6a785c4e`) header confirms full extension to arbitrary (non-monotone) $f(x) = x^{o(1)}$ under polynomial-time Turing reductions (Theorem 1), explicit gap functions (Corollary 2), and cofinite $x^{\Omega(1)}$ converse (Theorem 3), with honest L15 scope note on oscillating functions.

## 2. Critical Check: `AMAI 2016` (`10.1007/s10472-016-9521-y`) & `liu:diva-131654`

- **Access probes (never bypassed):**
  - `https://doi.org/10.1007/s10472-016-9521-y` → `302` `http://link.springer.com/10.1007/s10472-016-9521-y`.
  - `https://link.springer.com/content/pdf/10.1007/s10472-016-9521-y.pdf` (listed OA in OpenAlex) → **`HTTP 403`** (`389` B XML).
  - `https://urn.kb.se/resolve?urn=urn:nbn:se:liu:diva-131654` → `302` `https://liu.diva-portal.org/smash/record.jsf?pid=diva2:1014972` → **`HTTP 403`** (likewise `diva2:131654` `HTTP 403`).
- **Bibliographic / citation cascade around `AMAI 2016` (Aghighi, Bäckström, Jonsson, Ståhlberg, *"Refining complexity analyses in planning by exploiting the exponential time hypothesis"*, *Ann. Math. Artif. Intell.* 78(2):157–175, 2016):**
  - `OA W2491675908`: `HTTP 200`, `cbc=6` (`2022:2, 2018:2, 2017:2`; `0` in `2023–2026`).
  - **`S2 DOI:10.1007/s10472-016-9521-y`:** **`HTTP 200`, `4/4`, `next=None`**:
    1. **`10.1613/jair.5535`** (Bäckström & Jonsson, *Time and Space Bounds for Planning*, *JAIR* 2017, `OA cbc=12`) — **downloaded Diamond OA PDF (`jair5535.pdf`, 44/44 pp.) and PDFKit-scanned.** Page 40 (printed p. 634) cites `Bäckström and Jonsson (2013, Thm. 24)` verbatim as unchanged (*"Examples of planning classes that are solvable in subexponential time and not likely to be polynomial-time solvable are identified in an article by Bäckström and Jonsson (2013, Thm. 24)"*), with **zero mention** of any $x^{o(1)}$ extension or closure of the $\log^k x$ vs $x^{1/k}$ gap!
    2. **`1804.07031`** (Chatterjee–Dvořák–Henzinger–Svozil, *AIJ* 2021, `.src`-scanned) — cites `Aghighi2016` once at `paper.tex:L335` (*"do not admit subexponential time algorithms"*); `0` component-size / `jair.3968` hits.
    3. **`2203.07416`** (*Refined Hardness of Distance-Optimal Multi-Agent Path Finding*, `.src`-scanned) — `0` hits.
    4. **`10.1609/aaai.v32i1.12100`** (Eiben et al., *Improved Results for Minimum Constraint Removal*, *AAAI 2018*) — distinct topic.
  - `search_web` confirms `AMAI 2016` derives fine-grained ETH dichotomy/matching lower bounds for propositional planning restrictions (e.g., unary/binary/STRIPS/acyclic fragments), not a `cc-size <= x^{o(1)}` borderline theorem. *(Still disclosed in §4 as unread full text for Gate 3.)*

## 3. Citation Graph, Repositories, Preprints & Web Sweep

- **OpenAlex single-work GET:** `W2155842082` (`10.1613/jair.3968` == `arXiv:1402.0588`): `HTTP 200`, **`cbc=11`** (`2023:2, 2017:2, 2016:2, 2015:2, 2014:3`; **`0` in `2024–2026`**). `filter=cites:W2155842082` and `works?search=` returned **`HTTP 429`**.
- **OpenCitations v2 (`3/3` `HTTP 200`):**
  - `10.1613/jair.3968`: `4/4` (all resolved via OA `HTTP 200`): `10.1007/s10472-016-9521-y` (*AMAI 2016*, §2), `10.1016/j.artint.2018.10.002` (*Backdoors to Planning*), `10.1016/j.artint.2017.01.005` (*Time complexity in infinite-domain CSP*, 2017), `10.1016/j.artint.2014.02.002` (*Limitations of acyclic causal graphs for planning*, 2014).
  - `10.1007/s10472-016-9521-y`: `1/1` (`10.1016/j.artint.2021.103499` = `1804.07031`, `.src`-scanned above).
  - `10.48550/arXiv.1402.0588`: `0`.
- **Semantic Scholar:** `DOI:10.1007/s10472-016-9521-y` `200`, `4/4 next=None` (§2); `DOI:10.1613/jair.3968` & `ARXIV:1402.0588` `HTTP 429`.
- **Crossref:** `10.1613/jair.3968` & `10.1007/s10472-016-9521-y` `HTTP 429`.
- **`tools/novelty_grep.py` (`6/6`, exit `0`):** `jair.3968`, `1402.0588`, `SP-closed`, `cc-size`, `PlanExist` all `0`; `s10472-016-9521-y` `1` citation-state line.
- **`tools/isitsolved_watch.py query --no-fail` (`5/5`, exit `0`):** `jair.3968`, `1402.0588`, `PlanExist` `{}`; `causal graph planning` (`IIS-C-6857`/`IIS-C-6989`, distinct), `SP-closed` generic unrelated hits.
- **HexagonMath:** local `works.json` (`7,081` works, `0` relevant; `2612.09594v1` unrelated causal models); live `3/3` `HTTP 200`, `total=0`, `next_cursor=None`.
- **Figshare POST (`3/3` `HTTP 200`):** `0` relevant (noise only).
- **Zenodo (`4/4` `HTTP 200`):** all **`0`**.
- **HAL (`3/3` `HTTP 200`):** all **`0`**.
- **DataCite (`3/3` `HTTP 200`):** all **`0`**.
- **GitHub REST (`7/7` `HTTP 200`, closing `scout-1`'s `401`!):** `repos_jair3968` (`0`), `repos_spclosed` (`0`), `user:lluiseriksson planning` (`0`), `user:lluiseriksson causal` (`1` unrelated quantum calibration), `BoundlessResearch/OpenProblems` (`3968`: `0`, `planning`: `1` unrelated PR `#321`, `causal graph`: `1` unrelated PR `#1434`).
- **`tools/arxiv_fetch.py query` (`6/6`, `--no-cache`, `alarm 15`):** `all:"jair.3968"` (`0`), `all:"1402.0588"` (`0`), `au:Bäckström AND "causal graph"` (`1`: `1402.0588v1`), `au:Aghighi AND planning AND ETH` (`0`), `"causal graph" AND "component" AND ETH AND planning` (`0`), `"Refining Complexity Analyses in Planning"` (`0`).
- **`search_web` (`9/9` returned):** covered `10.1007/s10472-016-9521-y`, `diva-131654`, `Bäckström`/`Jonsson`/`Aghighi`/`Ståhlberg`/`Giménez` 2013–2026, `Theorem 24`, `cc-size`, `SP-closed`, `x^{o(1)}` — `0` resolutions closing the $\log^k x$ vs $x^{1/k}$ gap found.

## 4. Disclosed Residuals (for Gate 3)

1. **`AMAI 2016` (`10.1007/s10472-016-9521-y`, `liu:diva-131654` / `diva2:1014972`) full text unread:** both Springer PDF and DiVA returned `HTTP 403` (not bypassed). Mitigated strongly by `S2` `4/4 next=None` + `jair5535.pdf` p. 40 citing `JAIR 2013 Thm. 24` unchanged + `1804.07031.src` + `search_web` abstract/summary.
2. **`OA filter=cites:W2155842082` `HTTP 429`:** `W2155842082` reports `cbc=11` (`0` in `2024–2026`), leaving `7/11` OpenAlex citers (incl. `2023:2`) unenumerated beyond `OCv2 4/4`.
3. **Rate-limited / paywalled / unqueried:** `S2 DOI:jair.3968` & `ARXIV:1402.0588` `429`, `CR 2/2` `429`, paywalled `AIJ 2014`/`2017`/`2018` bodies + `AAAI 2018`, `DBLP` (Anubis PoW) and `zbMATH` not queried.
