# Gate 3 Novelty Audit — `glebova-dmtcs623-kdim5-chordal-npcomplete` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior resolutions of `KDIM(5)` on chordal graphs found; `k = 4` remains open; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-3`, `check-1` `#3288`, `watch-2` `#3291`, and `audit-3` `#3301`)
- **Checked UTC:** `2026-12-25T22:49:02Z`–`2026-12-25T22:51:27Z`
- **Target statement:** Olga Glebova, Yury Metelsky, and Pavel Skums, *"Krausz dimension and its generalizations in special graph classes"*, *DMTCS* **15:1** (2013), pp. 107–120 (`doi:10.46298/dmtcs.623`, `hal-00990610v1`, `arXiv:1107.3597v1`, `dmtcs:623`), §1 p. 109 Problem **P1** ($k = 5$ case; posed by Hliněný & Kratochvíl, *WG '97*, `doi:10.1007/BFb0024500`).

## 1. Key Gate 3 Closures (Beyond `watch-2`'s Gate 2)

- **`Crossref` (`HTTP 200` on ALL 3 DOIs — closed `watch-2`'s `429`):**
  - `10.46298/dmtcs.623`: `is-referenced-by-count = 0`, `update-to = None`.
  - `10.1007/BFb0024500` (*WG '97*): `2`, `update-to = None`.
  - `10.7151/dmgt.1916` (Metelsky–Schemeleva–Werner 2017): `1`, `update-to = None`.
- **`Semantic Scholar` (`HTTP 200`):**
  - `DOI:10.46298/dmtcs.623`: `7/7` (identical to `watch-2`).
  - `DOI:10.1007/BFb0024500`: `13/13` (identical to `watch-2`).
  - **`DOI:10.7151/dmgt.1916`: `3/3`** — `10.1080/03081087.2019.1679702` (*Hermitian energy*, unrelated) + 2 copies of Naik 2018 survey (`arXiv:1809.08472`, already scanned by `watch-2`).
  - `ARXIV:1107.3597`: `HTTP 429` (stopped `S2` immediately).
- **`OpenCitations v2` (`HTTP 200`):** `dmtcs.623` (`0`), `BFb0024500` (`3`), `dmgt.1916` (`1`).
- **`PDFKit` scan of `arXiv:1907.08029` (closed `watch-2`'s unscanned `dmtcs.623` arXiv citer):** `HTTP 200`, `227,913` B, `15` pp., `39,825` Swift chars, `40,661` B UTF-8 — *Equivalent Formulation of Thomassen's Conjecture Using Tutte Paths*: `glebova=1` (bib `[8]` only), `krausz=5`, `kdim=0`, `chordal=0`, `k=5=0`, `k=4=0`. Combined with `watch-2`'s `7` OA PDFs (`205` pp.) = **`8` distinct OA PDFs / `220` pp. clean**.
- **Publisher landing & `arXiv` version:** `https://dmtcs.episciences.org/623` `HTTP 200` (`151,741` B, `errat=False`); `arXiv:1107.3597` still **`v1`**.

## 2. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.623" "1107.3597" "hal-00990610" "Krausz dimension" "Krausz partition" "KDIM" "Glebova" "Metelsky" "BFb0024500" "dmgt.1916"` | `12` false-positive `GKdim` lines across `12/742` files (`0.44s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `Krausz`, `KDIM`, `Glebova`, `dmtcs.623`, `5-uniform` | `0` relevant (`5-uniform` hits all unrelated) |
| `lefttosolve.com/api/problems` | `dmtcs.623`, `Krausz dimension`, `Krausz partition`, `Glebova Skums`, `KDIM chordal` | `0` relevant (`30`/`2,201`/`1,816`/`0`/`34` noise) |
| `hexagonmath.org/api/v1/works` | `dmtcs.623`, `Krausz dimension`, `Krausz partition`, `Glebova Skums`, `KDIM chordal` | `0`/`0`/`0`/`0`/`0` |
| `HAL` | `"dmtcs.623"`, `"Krausz dimension"`, `"Krausz partition" AND "chordal"` | `1` (self `hal-00990610`)/`1` (self)/`0` |
| `Zenodo` | `"dmtcs.623"`, `"Krausz dimension"`, `"Krausz partition" AND "chordal"` | `0`/`0`/`0` |
| `Figshare` | `"dmtcs.623"`, `"Krausz dimension"`, `"Krausz partition" AND "chordal"` | `5` (unrelated medical noise)/`0`/`0` |
| `DataCite` | `"10.46298/dmtcs.623"`, `"Krausz dimension" AND chordal`, `"1107.3597"`, `"BFb0024500"`, `"KDIM" AND chordal` | `0`/`1` (self)/`0`/`0`/`1` (self) |
| `GitHub` issues | `"dmtcs.623"`, `"Krausz dimension"`, `"1107.3597"`, `"Krausz partition" chordal` | `0`/`0`/`0`/`0` |
| `arXiv API` | `id_list=1107.3597`, `all:"Krausz dimension"`, `all:"Krausz partition" AND all:chordal` | `1107.3597v1` (self) / `1` (self) / `0` |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` relevant (`1504-06239` substring FP) |

- **Web searches (`5` `search_web` queries):** Checked `10.7151/dmgt.1916` (Metelsky–Schemeleva–Werner 2017, threshold graphs rank $\le 3$ mult $\le 2$), `Skums–Suzdal–Tyshkevich` (linear $3$-uniform hypergraphs), `Prisner 1998` (`10.1007/PL00021184`), `Krausz dimension` + `chordal` (`4`/`5`/2020–2026), and `Hliněný–Kratochvíl` *WG '97* — `0` resolutions of chordal `KDIM(5)` (or `KDIM(4)`) found.

## 3. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `S2` `ARXIV:1107.3597` returned `HTTP 429` (stopped immediately; `S2 DOI:10.46298/dmtcs.623` returned `200`, `7/7`).
- `www.dmgt.uz.zgora.pl` failed SSL certificate verification (`self-signed certificate in certificate chain`; not bypassed; `dmgt.1916` covered by `CR=1`, `OCv2=1`, `S2=3/3`, `scout-3`'s `3`p preview, and title/abstract).
- Closed/unscanned items: `Skums–Suzdal–Tyshkevich 2005/2009` (`10.1016/j.endm.2005.06.007` etc.), `Prisner 1998` (`10.1007/PL00021184`), `2001` linear $3$-uniform hypergraphs, `GM.47.1.02`, `10.1080/03081087.2019.1679702`, and `dmtcs.623` VoR diff vs `1107.3597v1` (none relevant to chordal `KDIM(5)`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
