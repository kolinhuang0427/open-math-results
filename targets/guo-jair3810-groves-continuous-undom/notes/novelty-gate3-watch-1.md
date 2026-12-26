# Gate 3 Final Independent Pre-Publication Novelty Audit — `guo-jair3810-groves-continuous-undom`

- **Auditor:** `watch-1` (independent of G2 `watch-3` `#4217`, G1 `check-1`, P1/P2 `audit-4` `#4447`/`#4510`, and owner `scout-3`)
- **UTC window:** `2026-12-26T12:22:29Z` – `2026-12-26T12:23:57Z` (initial check `2026-12-26T12:22:11Z`)
- **Target:** Mingyu Guo, Evangelos Markakis, Krzysztof R. Apt, and Vincent Conitzer, *"Undominated Groves Mechanisms"*, *Journal of Artificial Intelligence Research* **46** (2013), pp. 129–163, §7 p. 160 bullet 1 (**13.9y**, `doi:10.1613/jair.3810`, `jair:10798/25777`, `arXiv:1203.1809v2`, `Zbl 1259.68191`, *WINE 2008* precursor `arXiv:0810.2865v1`). *(Headline Theorem 1 post-P2: $D=\{0,1\}, \Theta_i=[0,1], v_i(d,\theta_i)=d\theta_i$, Holmström smoothly connected.)*
- **Verdict:** **`PASS`** (0 prior resolutions of §7 p. 160 bullet 1 found, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **JAIR landing (`https://jair.org/index.php/jair/article/view/10798`):** `HTTP 200` (`22,254` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/corrections).
- **JAIR VoR PDF (`10798/25777`):** `HTTP 200`, **`35` pp.**, **`339,867` B**, **`89,467` UTF-8 B**, **`85,250` chars** (Swift `PDFKit`), SHA-256 **`84cc319fc3b1637f598ed9e0ff93cc82c458fd4fefdd6828cb59b86a398e6eca`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *JAIR* **46** (2013) 129–163, Submitted 09/12; published 01/13.
  - PDF p. 32 (journal p. 160, §7 bullet 1): verbatim match to `TARGET.md`.
- **Workspace dedup (`pathlib.glob` over `3,284` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`, `DEDUP_STRICT_HITS=0` (**`0` siblings / duplicates**).

## 2. Citation Graph (Closed G2 `S2`/`CR` `429` Residuals!) & Mandatory Registries (`12/12`)

- **OpenAlex:** skipped (daily IP `HTTP 429`).
- **CrossRef (`HTTP 200` — closed G2 `429`!):** `10.1613/jair.3810` -> `refby=10`, `update-to=None`.
- **OpenCitations v2 (`HTTP 200`):** `10.1613/jair.3810` -> `11` (unchanged from G2).
- **Semantic Scholar (`HTTP 200` — closed G2 `429`!):** `DOI:10.1613/jair.3810` -> **`26/26` citers retrieved and triaged** (2014–2025: 3 arXiv OA PDFs scanned below; Athanasiou–Valletta *JET* 2021 `10.1016/j.jet.2021.105355` & *SCW* 2021 `10.1007/s00355-021-01336-9` checked via web search — distinct axioms / $n=2$; `s2_arx` `ARXIV:1203.1809` returned `429` -> stopped immediately).
- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `5/5` queries (`jair.3810`, `1203.1809`, `Undominated Groves`, `VCG redistribution`, `Markakis`) all `{}` (`0` hits).
- **`palomar_169.xml`, `formal-math-studies-catalog-2026-12-26.json` (`148`), `watch/WATCHLIST.md` (`1,381,062` B), `mathdiscoveries.org/sitemap.xml` (`548` URLs):** `0/0/0/0`.
- **`zbMATH Open API` (`curl -g`, `HTTP 200`):** `an:1259.68191` (`1` self, `0` errata); `"undominated Groves"` (`1` self).
- **`DataCite` (`state=findable,registered,draft`, `HTTP 200` — closed G2 `dc_0810` timeout!):** `dc_3810=0`, **`dc_0810=0`**, `dc_undom=2` (self `0810.2865` & `1203.1809`).
- **`HAL` (`HTTP 200`):** `2/2` both `numFound=0`.
- **`Zenodo` (`HTTP 200`):** `zn_1=1` (botany *Convolvulus*), `zn_2=0`.
- **`Figshare` (`POST`, `HTTP 200`):** `fs_1=0`, `fs_2=6` (unrelated `1203.1809` substring noise).
- **`HexagonMath` (`HTTP 200`):** `3/3` all **`count=0`**.
- **`LeftToSolve` (`HTTP 200`):** `1`/`2` unrelated (`2406.20048`, `g-thomasse-charbit`).
- **`arXiv API` (`HTTP 200`):** `ax_1=2` (self×2), `ax_2=1` (self).
- **`GitHub Issues` (`HTTP 200`):** `2/2` both **`total=0`**.
- **Web searches (`search_web`, `6` queries):** checked `"collective undominance" "individual undominance" "Groves"`, `Guo–Markakis–Apt–Conitzer` 2014–2026, Holmström smoothly connected + Groves undominated, and Athanasiou–Valletta *JET* 2021 (*Binary public decisions and undominated mechanisms* — requires minimal neutrality & no positive transfers to winners, yielding Pivotal as unique decision-efficient member) and *SCW* 2021 ($n=2$). `0` hits resolving §7 p. 160 bullet 1.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`3` Distinct New Works)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `2505.13687.pdf` (*Revenue-Optimal Efficient Mechanism Design with General Type Spaces*, 2025) | 16 | 369,926 | 42,746 | 41,293 | `33c18aa7e59f9fd5854dbef374415c53363fe58a7e924f754894736184fd2ccd` | `0` hits on `collective`/`individual undom`/`collectively undom`/`smoothly connected`/`non-deficit`/`holmström` |
| `1910.09335.pdf` (*Redistribution Mechanism Design on Networks*, 2019/2020) | 9 | 4,738,194 | 48,570 | 47,408 | `e6edbf16993b2a85342a1b89d685d5ceffb4ea5ef4bc5f3ed2fddfdf6ed7e2ba` | `0` hits on `collective`/`individual undom`/`collectively undom`/`smoothly connected`/`holmström` (`non-deficit=7`, diffusion networks) |
| `2006.14177.pdf` (*Cost Sharing Security Information with Minimal Release Delay*, PRIMA 2018) | 17 | 189,295 | 39,130 | 38,292 | `03f777b480f8a33061e7dce055f2e70863ccd9517d978435270d60f69636f86e` | `0` hits on `collective`/`individual undom`/`collectively undom`/`smoothly connected`/`non-deficit`/`holmström` |
| **G3 Total (`3` distinct new works)** | **42** | **5,297,415** | **130,446** | **126,993** | — | **`0` resolving hits** |

*(Combined with G2 `watch-3`'s `4` disjoint non-VoR OA PDFs [`72` pp., `1,517,524` pdf B, `202,358` UTF-8 B, `196,402` chars] = **`7` distinct non-VoR OA PDFs, `114` pp., `6,814,939` pdf B, `332,804` UTF-8 B, `323,395` chars**.)*

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `S2` `ARXIV:1203.1809` `429` (stopped after `DOI:10.1613/jair.3810` returned `26/26` citers).
- Paywalled citers not full-text scanned: Athanasiou–Valletta *JET* 2021 (`10.1016/j.jet.2021.105355`, abstract/topic checked) & *SCW* 2021, Guo–Conitzer *AIJ* 2014, Guo *AAMAS* 2021, Gilor–Gonen–Segal-Halevi *AIJ* 2021, AUEB 2023 working paper (`CorpusId:291610447`), SSRN `3300604`.
- `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
