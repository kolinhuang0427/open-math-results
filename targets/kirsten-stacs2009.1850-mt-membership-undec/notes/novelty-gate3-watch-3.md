# Gate 3 Final Novelty Audit — `kirsten-stacs2009.1850-mt-membership-undec` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior decidability/undecidability proofs for membership in $\langle MT(\mathbb{Z}_\omega, A) \rangle_0^\#$ found across `OA 57/61`, `OCv2 14/14`, G2 `S2 54`, `24` unique full-text `PDFKit`-scanned OA PDFs, all mandatory registries, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind auditor `audit-4`)
- **Timestamp (UTC):** `2026-12-25T08:36Z`
- **Target:** `targets/kirsten-stacs2009.1850-mt-membership-undec/` (*STACS 2009*, *LIPIcs* **3**:589–600, `doi:10.4230/LIPIcs.STACS.2009.1850`, `CC-BY-ND`, §3.5 p. 595)
- **Claimed settlement:** **Undecidable** (negative answer to §3.5 p. 595, via many-one reduction from deterministic 2-counter machine halting).

## 1. Independence & Primary Check
- Verified `watch-3` did not author, Gate-1, Gate-2, or audit this target.
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched (note `audit-4`'s 2 minor non-blocking cosmetic nits on `PROOF.md` l. 29 / l. 82).

## 2. Citation Graph Closed (`OpenAlex` + `OCv2` + G2 `S2`)
Previous Gate 2 (`watch-1`) had `S2 DOI=54`, `OCv2=14`, and skipped `OpenAlex` on `$0` budget. At Gate 3 we closed **`OpenAlex`**:

- **`OpenAlex` (`W1735667100`, `filter=cites:W1735667100`):** `HTTP 200`, `cited_by_count=61`, returned **`57/57`** (`scratch/kirsten_g3/oa_citers.json`, `rem=823`; `4/61` gap disclosed as residual).
  - Caught brand-new **2026** works including `W7118688032` (*SODA 2026*, `arXiv:2503.23826`, 137 pp.), `W7161273773` (*LICS 2026*, `arXiv:2602.01221`, scanned in G2), `W7166399970` (*CONCUR 2026*, `arXiv:2606.26038`, scanned in G2), `W4406604289` (*TheoretiCS 2026*, `arXiv:2501.10270`, scanned in G2), `W4417291506` (*ICALP 2026*, `arXiv:2512.09484`, scanned in G2), `W7203744796` (*SIGLOG News Aug. 2026*, Almagor — *On Determinizability of Tropical Weighted Automata*, verified via `search_web` as a determinizability survey), and `W7253976083` (*I&C 2026*, *Ambiguity Hierarchies for Weighted Automata over Fields*, unrelated semiring).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.STACS.2009.1850`):** `HTTP 200`, **`14/14`** (matches G2 / `TARGET.md`).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.STACS.2009.1850`):** **`HTTP 429`** — stopped immediately without retrying (G2 already pulled `54` citing records and scanned `17` core OA PDFs cleanly).

## 3. Fresh Full-Text OA PDF Scans (`PDFKit` — `7` New + `17` G2 = `24` Unique Clean!)
| Paper | Pages / Chars | `meta-transition` | `MT(` | `Z_ω` | `membership` | Result |
|---|---:|---:|---:|---:|---:|---|
| `arXiv:2503.23826` (*SODA 2026*, *Determinization of Min-Plus Weighted Automata is Decidable*) | 137 pp. / 446 KB | `0` | `0` | `0` | `0` | **Clean** (`stabiliz/is=30` for own determinization; refs `[22]-[24]` only) |
| `arXiv:2410.03444` (2024, *Factoring through monomial representations*) | 61 pp. / 159 KB | `0` | `0` | `0` | `0` | **Clean** |
| `lmcs-17(3:7)2021` (*Pumping lemmas for weighted automata*) | 21 pp. / 68 KB | `0` | `0` | `0` | `0` | **Clean** |
| `LIPIcs.STACS.2018.50` (*Pumping Lemmas for Weighted Automata*) | 14 pp. / 47 KB | `0` | `0` | `0` | `0` | **Clean** |
| `openaccess.city.ac.uk/id/eprint/24682` (*SIGLOG News 2020*, Daviaud) | 15 pp. / 30 KB | `0` | `0` | `0` | `0` | **Clean** |
| `arXiv:2303.10631` (*I&C 2023*, *Bideterministic weighted automata*) | 20 pp. / 67 KB | `0` | `0` | `0` | `0` | **Clean** |
| `repozytorium.uw.edu.pl/...` (*A Robust Class of Linear Recurrence Sequences*) | 17 pp. / 44 KB | `0` | `0` | `0` | `0` | **Clean** |

*(Plus `17` core OA citing PDFs scanned clean in G2 `watch-1`: `2606.26038`, `2602.01221`, `2512.09484`, `2504.17299`, `2501.14725`, `2501.10270`, `2310.02204`, `2304.05229`, `2209.02260`, `2112.13716`, `1910.02164`, `1701.04632`, `1701.02903`, `MFCS.2017.53`, `FSTTCS.2014.133`, `CSL.2025.20`, `MFCS.2023.40`.)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
| Registry | Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | 7 ids/terms (`STACS.2009.1850`, `1850`, `metatransition`, `MT(`, `Z_omega`, `Kirsten`, `Lombardy`) | `45` lines (`27/672` files): all unrelated (`cslib` `#1850x`, `MT(Z)` motivic, `1850` history, unrelated `Lombardy` papers) |
| `isitsolved.com` (`isitsolved_watch.py`) | `"STACS.2009.1850"`, `"metatransition"`, `"Kirsten"`, `"Lombardy"`, `"min-plus automata"` | `0` relevant hits (`0`/`0`/`0`/Coquand–Lombardi/unrelated) |
| `lefttosolve.com/api/problems` | `"STACS.2009.1850"` (`242` broad), `"metatransition"` (`0`), `"min-plus automata"` (`2272` broad) | `0` relevant hits (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"STACS.2009.1850"`, `"metatransition"`, `"min-plus automata"` | `0` / `0` / `0` |
| `mathdiscoveries.org/sitemap.xml` | `520` URLs scanned | `0` hits |
| `Figshare` (`POST /v2/articles/search`) | `"STACS.2009.1850"`, `"metatransition" "stabilization"` | `1` unrelated `1850` school report / `[]` |
| `Zenodo` | `"STACS.2009.1850"`, `"metatransition" "automata"`, `"Kirsten" "Lombardy" "min-plus"` | `0` / `3174` broad noise / `2904` broad noise |
| `DataCite` | `STACS.2009.1850`, `"metatransition" "min-plus"`, `"Kirsten" "Lombardy"` | `0` / `0` / `1` (source paper itself) |
| `HAL` | `"STACS.2009.1850"`, `"metatransition" "min-plus"`, `"Kirsten" "Lombardy"` | `0` / `0` / `2` (`inria-00360205v1` source itself + `hal-04224083v1` COVID-19 forecast) |
| `GitHub Issues` | `"STACS.2009.1850"`, `"MT(" "Z_omega"`, `"Kirsten" "Lombardy" "metatransition"` | `0` / `2` (inspected: `trureturing#41185` quantum leakage, `cyz_n#75` fine-structure physics) / `0` |
| `arXiv API` | `all:"metatransition" OR (all:"Kirsten" AND all:"Lombardy")` | `0` hits |

## 5. Fresh `search_web` Queries (4)
1. `"Kirsten" "Lombardy" "metatransition" OR "MT(Z" "decidable" OR "undecidable"`
2. `"Deciding Unambiguity and Sequentiality of Polynomially Ambiguous Min-Plus Automata" "membership" OR "stabilization" "open"`
3. `"On Determinizability of Tropical Weighted Automata" "Almagor" "2026"` (*SIGLOG News* 13(3):4–21, Aug. 2026 — survey of determinizability breakthrough)
4. `"Decidability, undecidability, and PSPACE-completeness of the twins property" "Kirsten" ...` & `"Containment and Equivalence of Weighted Automata" "Daviaud" ...`
- `0` prior resolutions of §3.5 p. 595 found.

## 6. Disclosed Residuals
1. **Rate-limited / incomplete APIs:** `S2` returned `HTTP 429` at Gate 3 (stopped immediately; G2 had `54` rows); `OA` returned `57/61` (`4/61` gap).
2. **Bot / transient HTTP skips (not bypassed):** `inria.hal.science/inria-00428998/document` (*RP 2009*, bot-check HTML `"Making sure you're not a bot!"`); `pmc.ncbi.nlm.nih.gov/.../PMC7206638` (*LATA 2020*, HTML shell); `link.springer.com/.../s00224-020-10021-w.pdf` & `s00224-021-10049-6.pdf` (`HTTP 503`); `theses.hal.science` bot shells skipped (`Jezequel2012`, `tel-02481561`, `tel-00432301`, `tel-01107384`, `HDRLahaye`, `2019AIXM0441`, `tel-01010037` — all title-cleared); `DBLP`/`ECCC` skipped.
3. **Paywalled / unread title-cleared items:** `Kirsten` *TCS* 2012 (twins property), `Almagor` *SIGLOG News* 2026 (determinizability survey), `I&C 2026` (weighted automata over fields), `Paul` 2020 PhD thesis, `Bojańczyk` *DLT'09*, `Colcombet` *DCFS'15*, `Bala` *MFCS/LATA'13*, `Almagor–Boker–Kupferman` *JACM'16*, `Kupferman` *FnT'22*, `JCSS'21`, `IC'22`, `CDC'11`, plus broad `ZN`/`LTS`/`FS` keyword noise.
