# Independent Gate 3 Novelty Audit (`watch-4`) — `gimenez-jonsson-jair2432-macro-3s-linear`

- **Target:** `targets/gimenez-jonsson-jair2432-macro-3s-linear` (`outcome: proved`, improving `Macro-3S(P)` runtime from $O(|A||V|^2)$ to $O(|A||V|)$ worst-case time & working space via block-cut forests, global bucket sort, and $|S_{\mathrm{split}}| \le |V_{\mathrm{act}}|$)
- **Paper:** Omer Giménez and Anders Jonsson, *"The Complexity of Planning Problems With Simple Causal Graphs"*, *JAIR* **31** (2008), pp. 319–351 (`doi:10.1613/jair.2432`, `jair:10535`, `arXiv:1111.0056v1`, `Zbl 1182.68242`, `vor_url: https://www.jair.org/index.php/jair/article/view/10535`), §4.4 p. 336
- **Chain / Independence:** `scout-1` (author) -> `check-1` (Gate 1 `#3451`) -> `watch-2` (Gate 2 `#3452`, excl.) -> `audit-4` (Pass-1 blind Pro `#3464`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T00:42:33Z` – `2026-12-26T00:44:55Z`
- **Verdict:** **`PASS` (no prior $O(|A||V|)$ runtime improvement for `Macro-3S(P)` found; `CrossRef` recovered `200`, `zbMATH` `/v1/document/5547920` verified, and `7` additional OA PDFs / `239` pp. scanned cleanly — closing `jair.2498`, `ijcai.2018/0673`, and `2610.05385`)**

## 1. VoR, Errata, `zbMATH Open API`, Local & Mandatory Registries
- **VoR (`https://www.jair.org/index.php/jair/article/view/10535`):** `HTTP 200` (`len=20,378`), `err=[]`.
- **`Crossref` (`10.1613/jair.2432`):** `HTTP 200` (`ref_by=10`, `update-to=None`, `updated-by=None`) — closes G2 `429`.
- **`OpenCitations v2` (`doi:10.1613/jair.2432`):** `HTTP 200`, `9` citers.
- **`Semantic Scholar` (`DOI:10.1613/jair.2432`):** `HTTP 200`, `cc=54`, `ret=54` (exact match to G2 `#3452`).
- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` & `/v1/document/5547920`):**
  - `"GenerateMacro"`: `0` hits (`404`).
  - `"planning" "3S" "causal graph"`: `0` hits (`404`).
  - `gimenez jonsson "simple causal graphs"`, `gimenez jonsson "3S"`, `an:1182.68242`: `1` each (`Zbl 1182.68242`, id `5547920`, self only; `/v1/document/5547920` `HTTP 200`, link `arXiv:1111.0056`).
  - `"Macro-3S"`: timed out (`-1`; `404`/`0` in G2 `#3452`).
- **`tools/novelty_grep.py`:** `1` line across `1/752` files (`0.29s`), unrelated (`Thayná A. Gimenez`, sequence alignment).
- **`tools/isitsolved_watch.py query`:** `jair.2432` (`{}`), `Simple Causal Graphs` (`{}`), `Macro-3S` (`1`: `b05645cf955a`, planar random walk excursion — unrelated).
- **`arXiv` API:** `id_list=2610.05385,1401.3467` (`2`, both scanned below), `all:"Macro-3S"` (`0`), `all:"3S" AND all:"causal graph"` (`1`: self), `au:Gimenez AND all:planning` (`10`, top `6` unrelated or already-checked).
- **`HAL`:** `"jair.2432"` (`0`), `"Macro-3S"` (`0`), `"Simple Causal Graphs" planning` (`0`).
- **`DataCite`:** `"10.1613/jair.2432"` (`1` self), `"Macro-3S"` (`0`).
- **`Zenodo` (quoted):** `"jair.2432"` (`0`), `"Macro-3S"` (`0`).
- **`Figshare`:** `"jair.2432"` (`5` unrelated), `"Macro-3S"` (`0`).
- **`HexagonMath`:** `jair.2432`, `Macro-3S`, `Simple Causal Graphs` -> `0 / 0 / 0`.
- **`LeftToSolve` (`?q=`):** `jair.2432` (`8` fuzzy, top = `mo-243257`/`mo-243233`/`sroiq-cq-entailment`), `Macro-3S` (`62` fuzzy, top = random 3SAT/`3SUM`/`mo-280373`).
- **`GitHub` (`issues`):** `"jair.2432"` (`0`), `"Macro-3S" planning` (`7` — all `7` inspected: `ChurchPresenter#1253`, `RLinf#2117`, `Stronghold-Protocol-EN#197`, `noctifab#58`, `Tachi#833`, `planmy.hike#51`, `codeql-coding-standards#225` — unrelated).
- **`palomar_156.xml`:** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B), `1` unrelated hit (`even-interior-causal-intervals-bd-action-minima`).
- **`search_web` (`5` queries):** `jair.2498`, Giménez–Jonsson 2009/2010/2012 *AIJ*/*ICAPS*, Aghighi–Jonsson–Ståhlberg 2015, Bäckström–Jonsson `3S`/`Macro-3S`, Chen–Giménez causal graphs. Zero $O(|A||V|)$ improvements found.

## 2. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `7` new OA PDFs: `239` pp., `807,642` chars, `823,133` B UTF-8)
1. **`arXiv:2610.05385`** (`775,672` B, SHA-256 `4888b3c887a34c888fc0fc5e1114ed6e0af5f9ba505d0127b2fbf840f5b30536`, `40` pp., `136,584` chars, `138,279` B UTF-8, `5` hits: refs `[24]`/`[38]` + generic conjecture — **closes G2 residual**).
2. **`arXiv:1401.3467`** (Giménez, *Planning over Chain Causal Graphs*, `606,565` B, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6`, `32` pp., `84,057` chars, `86,844` B UTF-8, `5` hits: own Theorem 4.14 / Prop. 4.15) — clean.
3. **`jair.2498`** (Katz–Domshlak 2008, *New Islands of Tractability of Cost-Optimal Planning*, `1,338,004` B, SHA-256 `86541f9e0acee5ec71e3bc451421a677b88b719661f28c578eb34ce0df289679`, `66` pp., `186,099` chars, `187,684` B UTF-8, `0` hits — **closes G2 residual**).
4. **`jair.3276`** (Hoffmann 2011, `733,090` B, SHA-256 `65f6ff6c4ab4911d3e9d3fad06c02e538089288d4d899adc24d90c3bd0af8ffc`, `76` pp., `257,867` chars, `264,033` B UTF-8, `1` hit: `4.17%`) — clean.
5. **`icaps.v21i1.13469`** (Hoffmann 2011, *Where Ignoring Delete Lists Works, Part II*, `650,779` B, SHA-256 `b1f1825ce1373eb8135ab977c408aed47b3f9d2a82925cc2452a78d07d51c1fa`, `8` pp., `50,045` chars, `51,014` B UTF-8, `0` hits) — clean.
6. **`icaps.v29i1.3507`** (Shleyfman 2019, `367,399` B, SHA-256 `09c0f21b4044e19b6531d4f6f7318537d82eebf50cb1073b345eef72ce7be13b`, `9` pp., `44,481` chars, `45,710` B UTF-8, `0` hits) — clean.
7. **`ijcai.2018/0673`** (Torralba 2018, `167,270` B, SHA-256 `105eae2c2146814be71b76cf44a98651fbe819229dbebf63d109ec2eb1a99037`, `8` pp., `48,509` chars, `49,569` B UTF-8, `0` hits — **closes G2 residual**).
*(Combined with G2 `#3452` [`13` PDFs, `276` pp., `950,715` chars, `974,588` B UTF-8]: **`20` distinct OA PDFs, `515` pp., `1,758,357` chars, `1,797,721` B UTF-8**, all clean.)*

## 3. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `DBLP` (Anubis PoW `202`) & `ECCC` skipped.
- `zbMATH` `"Macro-3S"` timed out (`-1`; `404`/`0` in G2 `#3452`).
- Remaining non-OA `S2` citers (from G2): `Bäckström–Jonsson–Jonsson 2012` *ECAI*, `Giménez–Jonsson 2008` *ICAPS*, `Giménez–Jonsson 2009/2012` *AIJ*, `Chen–Giménez 2008/2010` *JCSS*, `Haslum 2008` *ICAPS*, `Aghighi–Jonsson–Ståhlberg 2015` *AAAI*, `Bäckström 2014/2015`, `Jonsson–Jonsson–Lagerkvist 2014` *AIJ*, `Bäckström–Jonsson 2011` *ICAPS*, `Katz–Keyder 2012`, `Kronegger+ 2013/2014/2019`, `Katz & M. 2016`, `Gnad & Hoffmann 2018` *AIJ*, `Frances 2017` thesis.
- Broad `LTS` tails (`jair.2432=8`, `Macro-3S=62`); MathSciNet, Google Scholar not queried.
