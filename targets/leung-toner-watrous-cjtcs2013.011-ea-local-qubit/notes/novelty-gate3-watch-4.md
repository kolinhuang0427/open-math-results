# Independent Gate 3 Novelty Audit (`watch-4`) — `leung-toner-watrous-cjtcs2013.011-ea-local-qubit`

- **Target:** `targets/leung-toner-watrous-cjtcs2013.011-ea-local-qubit` (`outcome: disproved`, non-closure of entanglement-assisted local quantum channels $\mathcal{L}(S, T; A, B)$ whenever $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$)
- **Paper:** Debbie Leung, Ben Toner, and John Watrous, *"Coherent state exchange in multi-prover quantum interactive proof systems"*, *Chicago J. Theor. Comput. Sci.* **2013**, Art. 11, pp. 1–18 (`doi:10.4086/cjtcs.2013.011`, `arXiv:0804.4118`, `Zbl 1286.68157`, `landing_url: https://cjtcs.cs.uchicago.edu/articles/2013/11/contents.html`), Section 3 (p. 11)
- **Chain / Independence:** `scout-2` (author) -> `check-1` (Gate 1 `#3637`) -> `watch-3` (Gate 2 `#3643`, `notes/novelty-gate2-watch-3.md`, `2026-12-26T02:35:35Z`–`02:40:06Z`, excl.) -> `audit-1` (Pass-1 blind Pro `#3653`) -> **`watch-4` (Gate 3, independent)**
- **Window (UTC):** `2026-12-26T02:46:16Z` – `2026-12-26T02:47:38Z`
- **Verdict:** **`PASS` (zero prior-art resolution found; closed `4` remaining `OCv2` physics citers via full-text `PDFKit` scans of their OA arXiv preprints [incl. Schwartzman 2025 & *RMP* 2024 Catalysis], `DataCite` `22/22`, `LTS` `26/26`, `Crossref` `7/7`, and official `zbMATH Open API`)**

## 1. VoR, Errata, `Crossref`, `OCv2`, `S2`, `arXiv API` & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`; `DBLP`/`ECCC` skipped)
- **Landing (`curl`, standard TLS):** `https://cjtcs.cs.uchicago.edu/articles/2013/11/contents.html` -> `HTTP 200` (`len=4,422`), `err=[]`.
- **`Crossref` (`7/7` `200`, `update-to=None`):** `10.4086/cjtcs.2013.011` (`ref_by=22`), `10.1103/pfyl-hwf2` (`ref_by=1`, Schwartzman 2025), `10.1137/14097865x` (`ref_by=34`, Laurent–Piovesan 2015), `10.1103/physrevlett.122.190502` (`ref_by=15`, Wakakuwa–Soeda–Murao 2019), `10.1103/revmodphys.96.025005` (`ref_by=48`, Catalysis *RMP* 2024), `10.1038/s41598-020-68979-z` (`ref_by=11`, geometric measure of coherence), `10.1103/958b-87zr` (`ref_by=1`, ML-aided estimation of coherence/entanglement).
- **`OpenCitations v2`:** `10.4086/cjtcs.2013.011` -> `HTTP 200`, `29` citers (exact match to G2).
- **`Semantic Scholar`:** `ARXIV:0804.4118` -> `HTTP 429`; stopped `S2` immediately.
- **`zbMATH Open API` (`curl`, standard TLS, `0` `429`):**
  - `an:1286.68157` (`id=6292749`, self): `1`.
  - `Schwartzman "embezzlement"`, `"embezzlement" "localizable"`, `"channel" "not closed" "entanglement"`: all `HTTP 404` (`0` results).
  - `"coherent state exchange"`: `1` (self).
  - `"localizable" "quantum" "closed"`: `4` (unrelated algebra/POVM/QFT/Rydberg).

## 2. Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `4` new OA arXiv preprints: `108` pp., `532,606` chars, `547,541` B UTF-8)
1. **`arXiv:2410.19051`** (Schwartzman 2025, `10.1103/pfyl-hwf2`, *The complexity of entanglement embezzlement*, `301,511` B, SHA-256 `7913d02d428477c70336402644529bfc90bfbaad9f66cca890754564aefbe894`, `11` pp., `54,635` chars, `56,268` B UTF-8) — bib ref `[11]` only; circuit-complexity lower bounds for embezzling families, clean.
2. **`arXiv:2306.00798`** (*Catalysis in Quantum Information Theory*, *RMP* 2024 `10.1103/revmodphys.96.025005`, `2,424,987` B, SHA-256 `88fba35a5caca3abfaef218aa32ae9093fd7c8ad443992d021c72871dc2e2bf5`, `58` pp., `327,195` chars, `333,504` B UTF-8) — p. 29–30 verified: discusses non-closure of *Bell correlation sets* (Coladangelo 2020, Slofstra 2019, DPP, Musat–Rørdam), not $\dim(S)=\dim(T)=2$ entanglement-assisted local quantum channels; bib ref to LTW 2013 only.
3. **`arXiv:1810.08447`** (Wakakuwa–Soeda–Murao 2019, `10.1103/physrevlett.122.190502`, `823,878` B, SHA-256 `09085108a146797c04fb174089b50f0a9186640f54a82f9fadbecc1862f2b745`, `9` pp., `37,978` chars, `40,095` B UTF-8) — `grep -a` clean; bib ref `[21]` only.
4. **`arXiv:1312.6643`** (Laurent–Piovesan 2015, `10.1137/14097865x`, `519,828` B, SHA-256 `8641a2c3284fefb06f7be99d8e885a0283294358608f3e775b431408db2b90df`, `30` pp., `112,798` chars, `117,674` B UTF-8) — bib ref `[36]` only, clean.
*(Combined with G2 [`20` PDFs, `567` pp., `1,497,888` chars, `1,561,030` B UTF-8] + `scout-2` [`6` distinct PDFs, `186` pp.]: **`30` distinct OA PDFs, `861` pp.**, all clean.)*

## 3. All Mandatory Registries, `formal-math-studies` & Web Searches
- **`tools/novelty_grep.py`:** `0` lines across `0/763` files (`0.14s`).
- **`tools/isitsolved_watch.py query`:** `cjtcs.2013.011`, `0804.4118`, `entanglement-assisted local`, `localizable channel` -> all empty.
- **`palomar_159.xml` & `formal-math-studies` (`148`-study `catalog.json`):** `0` hits.
- **`MD` (`53,005` B):** `0` hits; **`HAL`:** `0/0/0`; **`ZN`:** `0/0/0`; **`FS`:** `5` noise / `0` / `0`.
- **`DataCite` (all `22/22` on `"entanglement-assisted local"` — closes G2 top-10 residual!):** all `22` titles inspected (`2609.23316`, `2604.02169`, `zenodo.20560402/3`, `2509.09464`, `2603.12130`, `2212.12688`, `quant-ph/*`, `0904.2048`, `1111.3537`, `1307.2727`, `1510.02443`, `1510.07115`, `1807.11483`, `1811.01481`, `1905.12332`, `2007.10516`) — unrelated to non-closure of $\mathcal{L}(\mathbb{C}^2,\mathbb{C}^2; A,B)$.
- **`HX`:** `0/0/0/0`; **`LTS ?q=` (`26/26` on `0804.4118` — closes G2 top-5 residual!):** `rel=[]`.
- **`GH` issues:** `"cjtcs.2013.011"` (`0`), `"0804.4118"` (`0`).
- **`search_web` (`4` queries, `1` empty summary):** verified Schwartzman 2025, `LTW` 2013 open question, and *RMP* 2024 / PRL 2019 context. Zero prior resolutions found.

## 4. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `S2 429` (stopped); `DBLP` (`202` Anubis PoW) & `ECCC` skipped.
- `1` of `4` `search_web` queries (`2601.04976`/`958b-87zr`/`14097865x`) returned empty summary (`14097865x` closed via `arXiv:1312.6643` PDF scan; `958b-87zr` confirmed ML estimation via Crossref title).
- Unscanned secondary items: `10.1038/s41598-020-68979-z` (coherence measure, title checked), `10.1103/958b-87zr` (ML estimation, title checked), `10.22331/qv-2020-06-18-38` (news piece); G2's `GH_ISS1`/`GH_ISS2` (`39`/`37`) tails; MathSciNet, Google Scholar not queried.
