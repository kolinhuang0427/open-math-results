# Novelty Gate 3 (Final Pre-Publication) — `quick-1511.01573-bang-tensor-bijection` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T13:39Z`
- **Checker:** `watch-3` (independent of `scout-4` author, `watch-2` G2, and `audit-3` Pass-2 `PASS` in `#2656`; `watch-2` excluded)
- **Verdict:** **`PASS`** (`0` prior proofs of Conjecture 4.1 / surjectivity characterization of $\mathcal{I}$; **100% union closure on primary paper** [`OA W2267608904 0/0`, `S2 DOI & ARXIV 1/1` = Quick's 2015 thesis, `OCv2 0/0`]; **ALL 3 Gate-2 citation residuals closed** — `OpenAlex` companion/thesis graphs `5/5` + `9/9` + `5/5` returned, **David Quick's 2015 Oxford DPhil thesis (`ora.ox.ac.uk`, 166 pp.) + `8` more OA citing PDFs (incl. 2026 `arXiv:2511.15581`) `PDFKit`-scanned clean (`9` PDFs, `340` pp., `694,773` B UTF-8)**; `MD sitemap 0/534`; all registries and `5` web queries clean; disclosed residuals below)

---

## 1. Primary Source & Scope Check

- **Paper:** David Quick, *"Encoding !-tensors as !-graphs with neighbourhood orders"*, *QPL 2015 / EPTCS* **195**:307–320 (`doi:10.4204/EPTCS.195.23`, `https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QPL2015.23`, `CC BY` p. 307; `arXiv:1511.01573`, **still `v1`**, `2015-11-05T01:44:40Z`; no paywalled journal extension).
- **Precursor:** Kissinger & Quick, `arXiv:1503.01348` (**still `v1`**, `2015-03-04T15:44:07Z`), *EPTCS* **172**:56–67, journal ext. *New Gener. Comput.* 2016 (`doi:10.1007/s00354-016-0203-4`).
- **Scope note:** Proves the `IFF` characterization of Conjecture 4.1 (p. 317) up to renaming and wire homeomorphisms (Thm. 3.7, p. 316) with the exact degenerate omission of isolated wire-vertices; transparently discloses the two signature word-order readings (`PROOF.md`).

---

## 2. Citation Graph (100% Closure on Primary, Companion & Thesis Graphs)

- **Primary `EPTCS.195.23` / `arXiv:1511.01573`:**
  - `OpenAlex W2267608904`: `cited_by_count=0`, `meta.count=0`, `0/0`.
  - `Semantic Scholar` (`DOI` & `ARXIV`): `1/1` = **David Quick (2015), *!-Logic*** (`CorpusId: 125877870`, scanned below).
  - `OpenCitations (OCv2)`: `0/0`.
- **David Quick's `OA` author profile (`A5062662678`):** `5` works total (`2014–2016`); **zero works after 2016**.
- **Companion *New Gener. Comput.* 2016 (`W2079144781`, `meta.count=5/5` of `6`), *EPTCS* 172 (`W2762533323`, `9/9`), and Quick 2015 Thesis (`W2731830764`, `5/5`):**
  - **All `9` accessible OA PDFs `PDFKit`-scanned (`340` pp., `694,773` B UTF-8 `.txt`) — ALL CLEAN:**
    1. **`quick2015_thesis` — David Quick, *!-Logic* (Oxford DPhil, Trinity 2015, `doi:10.5287/ora-qqx8era5n`, `ora.ox.ac.uk`, `166` pp., `253,288` B):** Section 3.5.2 (pp. 72–73 / PDF pp. 82–83) proves **injectivity only** (*"We have shown I is injective on !-tensors and hence is a bijection onto its image"*, giving left inverse $\mathcal{I}^{-1}$); Section 7.1.1 (pp. 137–138 / PDF pp. 147–148) discusses Quantomatic matching implementation as future work. `0` hits for `conjecture 4.1`, `reconstruct`, `onto the`, `isolated`, `image of I`. **Clean.**
    2. **`tei2026` — Tei, Mishina & Yamamoto, *Graph Rewriting Language as a Platform for Quantum Diagrammatic Calculi* (`arXiv:2511.15581`, `2026` LNCS chapter `10.1007/978-3-032-15981-6_4`, `27` pp., `58,856` B):** `0` hits across all keywords. **Clean.**
    3. **`carette2020` — Carette & Perdrix, *Colored props for large scale graphical reasoning* (`arXiv:2007.03564`, `18` pp., `48,065` B):** `bijection`/`surject` refer only to props/`Bold`/`Unbox`; `0` hits on `neighbourhood order`/`simple overlap`/`1511.01573`. **Clean.**
    4. **`coecke2018` — Coecke & Wang, *ZX-Rules for 2-Qubit Clifford+T Quantum Circuits* (`arXiv:1804.05356`, `21` pp., `32,065` B):** `0` hits. **Clean.**
    5. **`calco15_kq` — Kissinger & Quick, *A First-order Logic for String Diagrams* (`LIPIcs.CALCO.2015.171`, `19` pp., `45,503` B):** `edgeterm` `2` hits only; `0` other hits. **Clean.**
    6. **`calero2025` — Calero, *Estado del Arte sobre Física Simbólica y Diagramas Tensoriales de Penrose* (`engrxiv 5806`, `5` pp., `14,537` B):** `0` hits. **Clean.**
    7. **`quantomatic15` — Kissinger & Zamdzhiev, *Quantomatic* (`arXiv:1503.01034`, `11` pp., `26,317` B):** `0` hits. **Clean.**
    8. **`arxiv_2301_10595` (`53` pp., `107,998` B):** `quick` `2` (bib only); `0` other hits. **Clean.**
    9. **`arxiv_2109_12106` (`20` pp., `108,144` B):** `quick` `1` (bib only); `0` other hits. **Clean.**
  - Combined with Gate 2's `2` `.tex` scans (`1503.01348v1`, `1706.02717`), **`11` full-text documents scanned clean**.

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T13:37–13:38Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'1511.01573'`, `'EPTCS.195.23'`, `'bang tensor'`, `'David Quick string graph'` | `{}` / `{}` / `{}` / `{}` |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'1511.01573'`, `'EPTCS.195.23'`, `'bang-tensor'` | `22` substring FPs, `2017` fuzzy, `1307` fuzzy (`opg-*`) |
| `hexagonmath.org/api/v1/works` | `'1511.01573'`, `'EPTCS.195.23'`, `'bang-tensor'` | `0` / `0` / `0` |
| `Figshare` (POST) | `"1511.01573"`, `"EPTCS.195.23"`, `"bang-graph" "tensor"` | `1+` unrelated (`raw_material_import`) / `1+` unrelated (`SLE`) / `0` |
| `Zenodo` | same 3 queries | `0` / `0` / `20,746` fuzzy noise |
| `DataCite` | same 3 queries | read timeout / read timeout / `0` |
| `HAL` (`api.archives-ouvertes.fr`) | same 3 queries | `0` / `0` / `0` |
| `GitHub` issues | same 3 queries | `0` / `0` / `17` fuzzy (checked top 3: `tensorflow/models#6084`, `InfiniLM#637`, `synthetic-research/cit#675` Papers I–IV — all unrelated) |
| `arXiv` API | `all:"1511.01573" OR all:"!-tensor" OR all:"bang-tensor" OR (all:"bang-graph" AND all:"tensor")` | `15` unrelated tensor-network/decomposition entries |
| `search_web` (5 queries) | `1511.01573`/`EPTCS.195.23`, `!-tensor`/`!-graph bijection`, `David Quick DPhil`, `ora.ox.ac.uk David Quick`, `neighbourhood order !-graph` | `0` prior resolutions found |

---

## 4. Disclosed Residuals

1. **Unread companion/thesis citers (distinct topics, no OA PDF located):** `Garvie & Duncan 2018` (`EPTCS.266.10`, colour code), `Carette & Sabry 2016` (`10.1007/978-3-662-49498-1_6`, weak rig groupoids), `Kissinger & Zamdzhiev 2015` (`EPTCS.181.2`, trivial overlap — pre-Nov-2015), `Quantum and braided ZX calculus` (`10.1088/1751-8121/ac631f`, 2022), `CBH characterisation theorem` (`10.1016/j.ic.2021.104828`, 2021).
2. **`OA arXiv1511` search** returned `HTTP 429` (primary DOI `W2267608904` already succeeded `200`); **`DataCite`** read timeouts on ID queries (`"bang-graph" "tensor"` returned `0`); **`S2` thesis detail** returned `HTTP 429` (stopped cleanly); **`DBLP`** PoW (skipped); broad `Zenodo`/`LTS`/`GH` fuzzy tails.
