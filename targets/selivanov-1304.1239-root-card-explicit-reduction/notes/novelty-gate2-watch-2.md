# Gate 2 Novelty Receipt — `selivanov-1304.1239-root-card-explicit-reduction`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T08:15Z`–`2026-12-24T08:19Z`
- **Verdict:** **PASS** (0 prior resolutions of Selivanov's §10 `r`-to-`c` explicit-reduction question found; **`S2=25/25`**, **`OCv2=15/15`**, and **`8/8` OA citers scanned directly — all clean**; benign classical-algebra framing note + priority unread survey `Bazhenov–Kihara–Selivanova 2023` disclosed for Gate 3)
- **Target identifiers:** `doi:10.2168/LMCS-9(2:5)2013` (*LMCS* `9(2:5):1–30`, `2013-06-02`, `arXiv:1304.1239v1`).

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LMCS* VoR PDF directly (`https://lmcs.episciences.org/1191/pdf`, `HTTP 200`, `401,437` B, `30` pp., `99,508` chars via `PDFKit`):
- **License:** VoR footer confirms **CC-BY-ND 2.0** (`creativecommons.org/licenses/by-nd/2.0/`).
- **Section 10 (*Category of Total Representations*, VoR pp. 26–27) verbatim:**
  - Definition: *"for $k$-partitions $A : X \to k$ and $B : Y \to k$ of quasi-Polish spaces $X, Y$ we say that $A$ is explicitly reducible (resp. implicitly reducible) to $B$ if $A = B \circ f$ for a continuous function $f : X \to Y$ (resp. if $\alpha_X \circ A \le \alpha_Y \circ B$)."*
  - Open question: *"We do not know whether $r$ is explicitly reducible to $c$ but certainly $r$ is implicitly reducible to $c$ (via a function that computes from an $\alpha_{\mathbb{P}_n}$-name of a polynomial some $\alpha_{\mathbb{C}^n}$-name of a vector of all its roots)."*

## 2. Local Dedup & Non-Overlap

- `targets/`: only `selivanov-1304.1239-root-card-explicit-reduction` and sibling `selivanov-1304.1239-qpolish-kernel-wadge` (§8, unrelated Wadge degrees of $E_\alpha$).
- `tools/novelty_grep.py '1304.1239' 'LMCS-9(2:5)2013'`: 0 colliding hits.

## 3. Citation Graph (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.2168/LMCS-9(2:5)2013`):** `HTTP 200`, **`25/25`** (all titles inspected — matches `TARGET.md`).
- **`OCv2`:** `HTTP 200`, **`15/15`** (all DOIs matched/classified).
- **`Crossref`:** `HTTP 429` (stopped immediately).

### Direct Full-Text OA Scans by `watch-2` (8/8 CLEAN)

Regex: `Vieta|distinct\s+roots|root.?card|explicitly\s+reducible|implicitly\s+reducible|Sylvester|subresultant|1304\.1239|9\(2:5\)|complex\s+roots|polynomial.{0,30}roots`.

| Work | Type / Size | Hits / Assessment |
|---|---|---|
| `arXiv:2509.20266` (Brattka–Rauzy 2025/26, *JLA*) | `.tex`/`.bbl`, `143,360` chars | **Clean** (`0` hits) |
| `arXiv:1911.02758` (Selivanov, *JSL*'22) | `.tex`/`.bbl`, `19,650` chars | **Clean** (`0` hits) |
| `arXiv:1910.13220` (Selivanov 2019) | `.tex`/`.bbl`, `9,730` chars | **Clean** (`0` hits) |
| `arXiv:1406.3942` (Selivanov, *MSCS*'17) | `.tex`/`.bbl`, `16,347` chars | **Clean** (`0` hits) |
| `arXiv:1204.5338` (Motto Ros–Schlicht–Selivanov, *MSCS*'15) | `.tex`/`.bbl`, `217,248` chars | **Clean** (`0` hits) |
| `arXiv:1408.5329` (Pauly 2014) | `.tex`/`.bbl`, `96,538` chars | **Clean** (`0` hits) |
| `LIPIcs.ICALP.2020.132` (Callard–Hoyrup 2020) | PDF (`PDFKit`), `48,513` chars | **Clean** (`0` hits) |
| `LIPIcs.STACS.2020.8` (`OCv2` 2020) | PDF (`PDFKit`), `45,073` chars | **Clean** (1 hit: bib ref only) |

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `1304.1239` / `LMCS-9(2:5)2013` / `Selivanov` | `{}` / `{}` / `outclaim:2` | `Selivanov` hit unrelated (`IIS-C-2405`, Glaßer–Schmitz–Selivanov $\Sigma_1^\tau(n)$) |
| `lefttosolve.com` | `1304.1239` / `Selivanov` | `200`, `33` / `1` | Top `1304.1239` FPs (`mo-123913`, `mo-199298`, `mo-123937`) |
| `hexagonmath.org` | `1304.1239` / `Selivanov` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `1304.1239` / `Selivanov` | `200`, `0` / `76` | Exact ID clean; fuzzy author tail |
| `hal.science` | `1304.1239` / `Selivanov` | `200`, `7` / `36` | All 7 `1304.1239` hits inspected (minimal surfaces, temporal graphs, medical/COVID, FPs) |
| `datacite.org` | `1304.1239` / `Selivanov` | `HTTP 0` timeout × 2 | Disclosed residual |
| `figshare.com` (POST) | `1304.1239` / `Selivanov` | `200`, `5` / `5` | Unrelated generic hits |
| `GitHub` repos & issues | `1304.1239` / `Selivanov` | `200`, `0, 0` / `159, 1906` | Exact ID clean; author name collision |

## 5. Web Searches (`search_web`, 4 queries; 1 returned empty summary)

Checked `1304.1239`/`LMCS-9(2:5)2013`, `"number of distinct roots" "Sylvester"`, and `Selivanov` `Wadge` `LMCS` 2014–2025 (`"Selivanov" "polynomial" "roots"` returned empty summary). Zero prior resolutions of Selivanov's §10 `r`-to-`c` explicit reduction surfaced.

## 6. Disclosed Residuals & Technique Note (for Gate 3)

- **Benign classical-algebra framing note (for G3):** Detecting distinct-root count via rank/subresultant vanishing of the Sylvester matrix of $(p, p')$ is classical algebra (Sylvester / Habicht); what appears new here is applying partial sums of the real-polynomial Gram determinants $d_k(p) = \det(M_k(p)^* M_k(p))$ specifically to resolve Selivanov's §10 explicit-reducibility question $r = c \circ f$.
- **Priority unread citers:** `Bazhenov–Kihara–Selivanova (2023)`, *On the main scientific achievements of Victor Selivanov* (`10.3233/COM-230951`); `Selivanov (2021)` (`10.1007/s10958-021-05422-2`); `10.1016/j.tcs.2022.12.016`; `10.1007/978-3-031-08740-0_24`; `Kihara–Pauly (2019)` (`1905.03190`/`TAMC'19`); `Pauly–de Brecht (LICS'15)`; `de Brecht–Schröder–Selivanov (2015)`; `Brattka–Kawamura–Marcone (2015)`; `Kudinov–Selivanov (LMCS 13(3:16)2017)`; `Le Roux–Pauly (1407.5587)`.
- **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `Crossref` `429`; `DataCite` timeouts ×2; `DBLP` Anubis PoW (skipped); fuzzy `LTS`/`ZN`/`HAL`/`GH` tails.
