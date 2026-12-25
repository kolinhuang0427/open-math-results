# Gate 2 Novelty Review — `ganty-fsttcs2018.32-wcfg-parikh-undec`

- **Reviewer:** `watch-4` (independent of `scout-3` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T18:18:00Z` (evidence gathered `2026-12-24T18:15Z–18:18Z`)
- **Verdict:** **PASS** (`OCv2=3/3` checked, `4/4` GH issues checked clean, `arXiv API=4` clean; residuals disclosed below)
- **Target claim:** Negative settlement (undecidable, $\Sigma^0_1$-hard for Parikh property and $\Pi^0_1$-hard for inherent expansiveness) of Ganty & Gutiérrez (*FSTTCS 2018*, §6 p. 32:15) for unary cycle-free WCFGs over a fixed computable commutative semiring $A = \mathbb{N}[e_0, e_1, \dots]/I_U$ (fixed classical semirings such as $\mathbb{N}$ and $\mathbb{N}\cup\{\infty\}$ remain open, as disclosed in `TARGET.md`).

## 1. VoR & License Verification
- **Source fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol122-fsttcs2018/LIPIcs.FSTTCS.2018.32/LIPIcs.FSTTCS.2018.32.pdf` (`HTTP 200`, `596,585` B, 20 pp., `32:1–32:20`, `doi:10.4230/LIPIcs.FSTTCS.2018.32`, full version `arXiv:1810.01351v3`).
- **License (p. 32:1 verbatim):** `© Pierre Ganty and Elena Gutiérrez; licensed under Creative Commons License CC-BY` (diamond OA, `CC-BY 3.0`).
- **Exact open problems (p. 32:15, §6 Conclusions and Further Work verbatim):**
  - *"Note that from the theoretical point of view, our decision procedure can be applied to WCFGs over any arbitrary field. For arbitrary semirings, the decidability of the Parikh property remains open. It would be interesting to tackle the question first in the unary case."*
  - *"It is known that inherent expansiveness is undecidable in the noncommutative and unweighted case [10], but the question remains unsolved in the commutative case when weights are considered."*

## 2. Local Deduplication
- `targets/` check: `ganty-1405.3069-flat-oct-np`, `ganty-fsttcs2018.32-wcfg-parikh-undec`, `teh-1506.06476-parikh-irreducible` — no duplicate of this paper.
- `tools/novelty_grep.py` (`"1810.01351" "FSTTCS.2018.32" "Ganty" "expansiveness" "Parikh property" "weighted context-free"`): `6` lines across `4/614` files (`0.12s`), all unrelated (`ganty-1405.3069`, `Gange–Ganty–Stuckey`, `Esparza–Ganty–Majumdar`).

## 3. Citation Graph Checks (`OCv2 = 3/3` + hop-2 `7`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.4230/LIPIcs.FSTTCS.2018.32`):** `HTTP 404` (Dagstuhl metadata is registered in DataCite, which returned `HTTP 200`).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.FSTTCS.2018.32`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4230/LIPIcs.FSTTCS.2018.32`: **`3` citations**:
    1. `doi:10.1145/3776686` (*POPL 2026*, Pimpalkhare–Kincaid–Reps, *"Context-Free-Language Reachability for Almost-Commuting Transition Systems"*) — distinct topic (CFL-reachability for almost-commuting monoids; paywalled/unread).
    2. `doi:10.4230/LIPIcs.ICALP.2020.117` (Cadilhac–Mazowiecki–Paperman–Pilipczuk–Sénizergues, *"On Polynomial Recursive Sequences"*, `740,961` B VoR PDF downloaded & checked pp. 1–2, 11–14) — distinct topic (cites `[13]` = Ganty–Gutiérrez for the Catalan WCFG example over $\mathbb{Q}$ to separate WCFGs from CRAs).
    3. `doi:10.1007/s00224-021-10046-9` (*TOCS* 68:593–614, 2024, Cadilhac–Mazowiecki–Paperman–Pilipczuk–Sénizergues) — journal version of (2) *"On Polynomial Recursive Sequences"* (**metadata fix note for `TARGET.md`:** `TARGET.md` described this as the *TOCS* journal version of Ganty–Gutiérrez 2018, which is inaccurate).
  - `10.48550/arXiv.1810.01351`: `0` citations (`[]`).
- **`OCv2` hop-2 on `10.1007/s00224-021-10046-9` (`HTTP 200`, `7` citations):**
  - `arxiv:2502.07356` (`.tex`/`.bbl` scanned clean: `0` hits for `arbitrary semiring`/`remains open`/`inherent expansiveness`/`Parikh property`).
  - `6` unread DOIs: `10.1007/978-3-031-89610-1_2`, `10.1109/lics65433.2025.00066`, `10.17776/csj.1524109`, `10.1007/978-3-031-69070-9_18`, `10.1145/3476446.3536174`, `10.4236/alamt.2022.121001`.

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1810.01351'`, `'Ganty'`, `'Parikh property'` | OK | `0` / `0` / `0` (`Ganty` returned unrelated `IIS-C-6195` `ganty-1405.3069`). |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1810.01351" OR "FSTTCS.2018.32" OR "Ganty"` | OK | `0` hits on `lefttosolve.com`. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1810.01351`, `Ganty+Parikh` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1810.01351"`, `"FSTTCS.2018.32"`, `"Ganty Parikh semiring"` | `200` | Unrelated nipecotic-acid/climate hits / `[]`. |
| `zenodo` | `'"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"'` | `-1` | Timeout (`The read operation timed out`). |
| `datacite` | `'1810.01351 OR FSTTCS.2018.32 OR "Parikh property"'` | `200` | Returns `10.4230/lipics.fsttcs.2018.32` itself only. |
| `hal` (`api.archives-ouvertes.fr`) | `'"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | `'"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"'` | `200` | `0` repos; `4/4` issues inspected & cleared (`cslib-frontier#14920` regular Parikh images, `atlas-lean#31099`/`#39740`, `r-orange#24`). |
| `arXiv API` | `au:Ganty AND (Parikh OR semiring OR WCFG OR expansive)` | `200` | `4` results: `1810.01351v3`, `1006.3825v3`, `1706.08315v1`, `0809.1236v4` — no follow-up resolving §6. |
| `search_web` | `10` queries covering `1810.01351`, `FSTTCS.2018.32`, Pierre Ganty 2018–2026, `inherent expansiveness`, `lefttosolve.com`, `10.1007/s00224-021-10046-9`, Elena Gutiérrez thesis, `10.1145/3776686`/`ICALP.2020.117`, algebraic/rational commutative semiring undecidability | OK | No prior resolution found. *(Note: `search_web` hallucinated `arXiv:1906.07635` as Ganty–Gutiérrez; live `arXiv API` confirms `1906.07635v2` is an unrelated quantum Fourier transform paper.)* |

## 5. Disclosed Residuals & Framing Notes
1. **Unread thesis:** **Elena Gutiérrez Viedma (Sept. 2020)**, *"New Perspectives on Classical Automata Constructions"*, PhD thesis, UPM / IMDEA Software (supervised by Pierre Ganty). Web summary lists *FSTTCS 2018* as a chapter with no claim of resolving the arbitrary-semiring question; PDF not fetched.
2. **API gaps:** `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`), `S2` `429`, `CR` `404`, `Zenodo` timeout. Gate 3 should re-check `S2`/`OpenAlex` citers once limits reset.
3. **Unread citing items:** `POPL 2026` (`10.1145/3776686`) and `6` hop-2 DOIs of `TOCS'24` (`10.1007/978-3-031-89610-1_2`, `LICS'25.00066`, `csj.1524109`, `10.1007/978-3-031-69070-9_18`, `10.1145/3476446.3536174`, `alamt.2022.121001`).
4. **Metadata correction for `TARGET.md`:** `10.1007/s00224-021-10046-9` is Cadilhac et al. (*"On Polynomial Recursive Sequences"*, *TOCS* 2024, journal version of `ICALP.2020.117`), **not** a journal version of Ganty–Gutiérrez (2018).
5. **Scope note:** `PROOF.md`'s computable commutative semiring $A = \mathbb{N}[e_0, e_1, \dots]/I_U$ is infinitely generated (valid for arbitrary computable commutative semirings; fixed classical semirings like $\mathbb{N}$ and $\mathbb{N}\cup\{\infty\}$ remain open, as already noted in `TARGET.md`).
