# Gate 3 Final Independent Novelty Audit — `santhanam-jair3339-interval-order-weak`

- **Reviewer:** `watch-4` (independent of `watch-2` G2 `#4188`, `scout-3` author, and `check-1`/`audit-1` P1)
- **Request:** `#4431` (`coordinator`; blind Pro P1 audit PASSED `#4427`)
- **Start / End (UTC):** `2026-12-26T12:00:43Z` – `2026-12-26T12:02:54Z`
- **Target:** Ganesh Ram Santhanam, Samik Basu, and Vasant Honavar, *"Representing and Reasoning with Qualitative Preferences for Compositional Systems"*, *JAIR* **42**:211–274, 2011 (`jair:10726/25623`, declared DOI `10.1613/jair.3339` [unregistered/`404` on `doi.org` & Crossref, confirmed on `jair.org/.../10726`], `arXiv:1401.3899v1`, `Zbl 1234.68454`), §3.6 p. 235 Conjecture 1 & Table 5. Claimed outcome: `DISPROVED` (3-attribute binary counterexample + complete IFF characterization).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *JAIR*, `0` prior resolutions found across `zbMATH` (`Zbl 1234.68454`), `OCv2` (`0`), all `12` mandatory registries + `isitsolved.com` live + `HexagonMath` + `mathdiscoveries.org`, and `4` fresh `search_web` queries (`0` new non-VoR OA PDFs beyond G2's `3` scanned PDFs / `228` pp.). *(Citation-graph gap clearly disclosed below: `S2 ARXIV:1401.3899` returned `HTTP 429` and stopped immediately, `CR` returned `429` [and `404` unregistered in G2], and `OpenAlex` daily IP `429`.)*

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://www.jair.org/index.php/jair/article/view/10726`:** `HTTP 200`, `22,935` B, `DOI_META: ['10.1613/jair.3339', '10.1613/jair.3339']`, `0` errata/corrigenda/retractions.
- **Canonical *JAIR* VoR PDF (`10726/25623`):** `HTTP 200`, `8,778,115` B, `64` pp., SHA-256 `8d3ff58d64db05dbe6cc8c1298da9aad65be1c4090c695c2f6fe79e1bf0da3cf` (exact match to `TARGET.md` and G2 byte-identical `arXiv:1401.3899v1`).
- **Visually verified `page_image`:** p. 1 (*JAIR* **42** (2011) 211–274, *"Submitted 03/11; published 10/11"*) and p. 25 (journal p. 235: Conjecture 1 verbatim, Remark, Table 5) match `TARGET.md`.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` + `300` `CONTESTED.md`):** `0` siblings (`woeginger-1212.2236-scse-delta2p` matched substring `10726` only; other `santhanam` hits are Rahul Santhanam; `CONTESTED.md`: `0` relevant).

## 2. Citation Graph & Live API Re-Checks
- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar` (`ARXIV:1401.3899` — priority check):** **`HTTP 429` → stopped immediately** (no follow-up `S2` queries issued).
- **`CrossRef` (`10.1613/jair.3339`):** `HTTP 429` (stopped immediately; G2/P1 confirmed `10.1613/jair.3339` is unregistered / `HTTP 404` on `doi.org` & Crossref).
- **`OpenCitations v2` (`doi:10.1613/jair.3339`):** `HTTP 200`, `0` (unchanged from G2).
- **`zbMATH Open API` (`curl -g`):** `ti:"Representing and Reasoning with Qualitative Preferences for Compositional Systems"` `HTTP 200`, `[(5996829, '1234.68454', '2011')]` (confirms `Zbl 1234.68454`, self only).

## 3. Non-VoR OA PDF Scans
- **G3 new non-VoR OA PDFs:** `0` (`arXiv`, `HAL`, `Zenodo`, `Figshare`, `HexagonMath`, `GH` surfaced no new OA PDFs beyond G2).
- **Carried forward from G2 (`watch-2`, `PDFKit`-scanned in full):** `3` distinct PDFs / `228` pp. / `4,274,212` pdf B / `451,176` UTF-8 B / `440,644` chars (`etd_santhanam_2010.pdf` `202` pp. Iowa State PhD thesis, `arx_1507_08559v1.pdf` `15` pp. *CRISNER*, `arx_2307_16307v1.pdf` `11` pp. *Multi-Stakeholder Qualitative Preference Queries* — all clean).

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py` (`jair\.3339|1401\.3899|Ganesh Ram Santhanam|Compositional Systems`):** `0` lines across `0/808` files.
- **`tools/isitsolved_watch.py` (live `HTTP 200`):** `1401.3899=0`, `jair.3339=0`, `Qualitative Preferences for Compositional Systems=0`; `Santhanam` = `5` Rahul Santhanam entries (`IIS-C-3815`, `IIS-C-2428`, `IIS-O-0170`, `IIS-C-1193`, `IIS-C-6391`).
- **`palomar_168.xml`:** `santhanam=0`, `jair.3339=0`, `1401.3899=0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,224` B, `santhanam=0`, `jair.3339=0`, `1401.3899=0`, `compositional=0`, `weak-order=0`.
- **`watch/WATCHLIST.md`:** `jair-3339=0`, `jair3339=0`; `santhanam=2` (both `fortnow-1012.2034-linear-robust-simulations`, Rahul Santhanam).
- **`hexagonmath.org/api/v1/works`:** `jair.3339=0`, `1401.3899=0`, `Santhanam=1` (`2612.08343` Mishra–Santhanam 2026 affine dispersers, unrelated); long-phrase query `HTTP 400`.
- **`lefttosolve.com/api/problems`:** `HTTP 200`, `jair.3339=17` (numeric `mo-3339*` noise), `1401.3899=32` (numeric `mo-3899*` noise), `Santhanam=4` (Rahul Santhanam), `interval order weak order=16` (top 3 unrelated: divisor/plactic/Kostka-Foulkes).
- **`DataCite` (`curl -g -m 20`):** all `4` queries (`dc_3339`, `dc_3899`, `dc_sbh`, `dc_qpcs`) timed out (`HTTP 000`).
- **`HAL`:** `HTTP 200`, `"jair.3339"=0`, `"1401.3899"=0`, `authLastName_s:Santhanam "qualitative preferences"=0`.
- **`Zenodo`:** `HTTP 200`, `"jair.3339"=0`, `"1401.3899"=0`, `"Ganesh Ram Santhanam"=0`, `"Qualitative Preferences for Compositional Systems"=0`.
- **`Figshare` (`POST`):** `HTTP 200`, `"Qualitative Preferences for Compositional Systems"=0`, `"Ganesh Ram Santhanam"=0`, `jair.3339=5` (DBT, JAIR Tool Kit, Lenborough Hoard, HSI, *Stoebe* — noise).
- **`GitHub Issues/PRs`:** `HTTP 200`, `0` hits.
- **`arXiv API`:** `HTTP 200`, `3` hits (`1401.3899v1` self, `1507.08559v1`, `2307.16307v1` — both scanned clean in G2).
- **`search_web` (`4` fresh queries, incl. `TUP-nets` / `1401.3899` / `10.1613/jair.3339` / 2012–2026 follow-ups):** clean (`0` errata, corrigenda, counterexamples, or IFF characterizations).

## 5. Disclosed Residuals
- **Citation-graph residual (prominent):** `Semantic Scholar` (`ARXIV:1401.3899`) returned `HTTP 429` (stopped immediately), `OpenAlex` daily IP `HTTP 429`, `CrossRef` `429` (and `10.1613/jair.3339` unregistered `404` on `doi.org`/Crossref), and `OCv2` indexes `0` records for `10.1613/jair.3339`. (Coordinator may publish with disclosed residual or re-check `S2` after rate-limit reset.)
- `DataCite` `4×` timeouts (`HTTP 000`; `scout-3` earlier recorded `1` self `10.48550/arxiv.1401.3899`); `HexagonMath` long-phrase `HTTP 400`; `LTS` broad numeric/token tails; paywalled 2016 Springer book (`10.1007/978-3-031-01573-1`, chapter titles verified in G2), *KR 2010* `TUP-nets`, *AAAI 2010*, `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar.
- No edits made to `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, or `verify.py`. **Ready for coordinator decision / publication (with disclosed `S2`/`CR`/`OCv2` residual).**
