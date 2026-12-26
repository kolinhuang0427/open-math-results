# Independent Gate 3 Novelty Audit (`watch-4`) — `su-jair2750-epistemic-realization-pspace`

- **Target:** `targets/su-jair2750-epistemic-realization-pspace` (`outcome: proved`, `PSPACE`-completeness of the realization problem for $\mathcal{L}_n^C$ and $\mathcal{PAL}_n$ on knowledge structures, all $n \ge 2$ and variable $n$)
- **Paper:** Kaile Su, Abdul Sattar, Guanfeng Lv, and Yan Zhang, *"Variable Forgetting in Reasoning about Knowledge"*, *JAIR* **35** (2009), pp. 677–716 (`doi:10.1613/jair.2750`, `jair:10619`, `arXiv:1401.3472`, `Zbl 1192.68677`, `vor_url: https://jair.org/index.php/jair/article/view/10619`), Section 6 (p. 703)
- **Chain / Independence:** `scout-4` (author) -> `check-1` (Gate 1 `#3570`) -> `watch-1` (Gate 2 `#3571`, `notes/novelty-gate2-watch-1.md`, `2026-12-26T01:48:08Z`–`01:50:38Z`, excl.) -> `audit-5` (Pass-1 blind Pro `#3575`, `2026-12-26T01:56:23Z`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T01:57:31Z` – `2026-12-26T01:59:16Z`
- **Verdict:** **`PASS` (zero prior-art resolution found; closed G2's `Crossref` `429` across `14/14` DOIs, `arXiv API` `429`, `zbMATH` `502` on `ti:realization AND ti:knowledge`, and scanned OA `10.24963/ijcai.2026/427` in full)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2`, `arXiv API` & `zbMATH Open API` (`OpenAlex` skipped — `429` cooldown `~04:40Z`; `DBLP`/`ECCC` skipped)
- **VoR (`https://jair.org/index.php/jair/article/view/10619`):** `HTTP 200` (`len=22,380`), `err=[]`.
- **`Crossref` (`HTTP 200` on all `14` unique DOIs; `update-to=None`, `updated-by=None` — closes G2 `429`!):**
  - `10.1613/jair.2750` (primary): `ref_by=14`
  - `10.1016/j.artint.2018.08.003` (`ref_by=14`, Fang–Liu–van Ditmarsch 2019 *Forgetting in multi-agent modal logics*)
  - `10.1007/s11229-026-05473-5` (`ref_by=0`, *The epistemic logic of forgetting: forgetting awareness and forgetting truth values*, 2026)
  - `10.24963/ijcai.2026/427` (`ref_by=0`, *Uniform Interpolation Closure for Branching Time Temporal Logics*, 2026 — **OA PDF scanned below!**)
  - `10.1007/s10472-022-09803-4` (`ref_by=5`, *Knowledge forgetting in propositional $\mu$-calculus*, 2023)
  - `10.1007/s10992-023-09740-5` (`ref_by=5`, *A Dynamic Logic of Data-Informed Knowledge*)
  - `10.3390/math9030252` (`ref_by=2`, *Towards a Notion of Basis for Knowledge-Based Systems—Applications*)
  - `10.1016/j.jlamp.2018.09.001` (2018, logic-algebraic KBS), `10.1016/j.ijar.2020.02.010` (2020, three-way decisions), `10.1093/jigpal/jzv049` (2015, forgetting complex propositions), `10.1007/978-3-031-56940-1_8` (2024, variable forgetting/marginalization), `10.1007/978-3-319-49493-7_2` (2017, DL ontologies survey), `10.1177/1059712315608675` (2015, incremental knowledge acquisition), `10.1007/s13218-018-0564-6` (2018, forgetting survey).
- **`OpenCitations v2`:** `10.1613/jair.2750` -> `HTTP 200`, `14` citers (exact match to G2; all `14` titles resolved across G2 OA scans + `Crossref` above).
- **`Semantic Scholar`:** `DOI:10.1613/jair.2750` -> `HTTP 429`; stopped `S2` immediately.
- **`arXiv` API (closes G2 `429`!):**
  - `id_list=1401.3472` -> `200`, `1401.3472v1` (`2014-01-15T05:29:17Z`, unchanged).
  - `all:"knowledge structure" AND all:"common knowledge" AND all:"PSPACE"` -> `200`, `1` (`1401.3472v1` self).
- **`zbMATH Open API` (`curl`, standard TLS, `0` `429`/bot gates; `7` queries + `3` doc lookups):**
  - `an:1192.68677` (`id=5644881`, self): `1`.
  - `ti:realization AND ti:knowledge` (**closes G2 `502`!**): `2` (`Zbl 1448.68397` 2018 conditional KB skeptical c-inference, `Zbl 0656.68119` 1986 hardware — both unrelated).
  - `"knowledge structure" "common knowledge" "PSPACE"`: `1` (self).
  - `"public announcement" "common knowledge" "PSPACE"`: `2` (self + `id=6600727` `Zbl 1352.03021` *Announcements to attentive agents* `ABAL`, distinct).
  - `"epistemic" "realization" "PSPACE"`: `HTTP 404` (`0` results).
  - `"SMCDEL" "common knowledge"`: `4` (`id=7801577` `Zbl 1591.03046` 2023 *Automating PAL w/ relativized CK in HOL/LogiKEy*, `id=8277046` 2026 gossip, `id=7224481` `Zbl 1437.03066` 2018 obs/comm, `id=7418669` `Zbl 1520.68184` 2021 lightweight epistemic planning — none claims Su et al. 2009 realization `PSPACE`-completeness).
  - `"variable forgetting" "epistemic"`: `2` (self + `FoIKS 2024` proc.).

## 2. Full-Text OA PDF Scan (`PDFKit` `pdf2txt`, `1` new OA PDF: `9` pp., `47,330` chars, `49,434` B UTF-8)
1. **`https://ijcai.org/proceedings/2026/0427.pdf`** (`10.24963/ijcai.2026/427`, *Uniform Interpolation Closure for Branching Time Temporal Logics*, `269,892` B, SHA-256 `2797d2d75c242ab80e2cd6cf1b9be8d7f90a59c78948e44b3932c9ffffa33733`, `9` pp., `47,330` chars, `49,434` B UTF-8) — cites Su et al. (2009) only in passing in background on forgetting; `0` hits for `common knowledge`, `realization`, `PSPACE`, `knowledge structure`, or `public announcement`. *(Note: `10.3390/math9030252` PDF URL returned `404`.)*
*(Combined with G2 [`5` OA PDFs, `92` pp., `296,221` chars, `312,418` B UTF-8, incl. `arXiv:2511.22382`]: **`6` distinct OA PDFs, `101` pp., `343,551` chars, `361,852` B UTF-8**, all clean.)*

## 3. Local, Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/757` files (`0.34s`).
- **`tools/isitsolved_watch.py query`:** `jair.2750`, `1401.3472`, `epistemic realization` -> empty; `public announcement` / `PSPACE` -> unrelated.
- **`palomar_158.xml`:** `0` hits; **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`53,005` B), `0` hits.
- **`HAL`:** `0/0/0/0`; **`Zenodo`:** `0/0/0/0`; **`Figshare`:** `5` noise / `0` / `0`; **`DataCite`:** `1` self / `0` / `1` self.
- **`HexagonMath`:** `0/0/0/0`; **`LeftToSolve` (`?q=`):** `18` / `3` / `104` fuzzy (top hits unrelated).
- **`GH` issues:** `"jair.2750"` (`0`), `"1401.3472"` (`0`), `"knowledge structure" "common knowledge" "PSPACE"` (`5` bot/daily noise).
- **`search_web` (`4` queries):** checked `10.24963/ijcai.2026/427` (confirmed actual title via Crossref), `knowledge structure + common knowledge + public announcement + PSPACE`, `SMCDEL + common knowledge + PSPACE`, `10.1016/j.artint.2018.08.003` / `10.1007/s11229-026-05473-5`, `Paul Fink` (*The Complexity of Symbolic Model Checking for Topological Evidence Models*, ILLC 2026 — distinct topological evidence model class), and `10.1007/s10472-022-09803-4`. Zero prior resolutions found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2` stopped on `HTTP 429`; `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `zbMATH` license-redacted summaries on `7801577` (`1591.03046`) and `7224481` (`1437.03066`).
- `10.3390/math9030252` PDF `HTTP 404`; unread paywalled citers (all `14/14` titles verified via `Crossref`/`OCv2`/G2): `j.artint.2018.08.003`, `s11229-026-05473-5`, `s10472-022-09803-4`, `s10992-023-09740-5`, `j.jlamp.2018.09.001`, `j.ijar.2020.02.010`, `jigpal/jzv049`, `978-3-031-56940-1_8`, `978-3-319-49493-7_2`, `1177/1059712315608675`, `s13218-018-0564-6`, plus `Paul Fink 2026` ILLC thesis PDF (distinct topological evidence models).
- Broad `LTS` (`104`) tail; MathSciNet, Google Scholar not queried.
