# Gate 2 Novelty Receipt — `schmidt-schauss-rta2013.239-poly-seq-conservativity`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T09:39Z`–`2026-12-24T09:42Z`
- **Verdict:** **PASS** (0 prior resolutions found; **`S2=7/7`**, `OCv2=0`, **`arXiv:1502.03216` & `OASIcs.WPTE.2014.63` scanned clean**; all 7 registries clean; **top-prio G3 residual: `Frank Report 51` [Aug. 2013 extended TR, host timed out]**)
- **Target identifiers:** `doi:10.4230/LIPIcs.RTA.2013.239` (*RTA 2013*, *LIPIcs* `21:239–254`, `CC-BY 3.0`).

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LIPIcs* VoR PDF directly (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol021-rta2013/LIPIcs.RTA.2013.239/LIPIcs.RTA.2013.239.pdf`, `HTTP 200`, `630,924` B, `16` pp., `56,332` chars via `PDFKit`):
- **License:** VoR p. 1 confirms **CC-BY** (`Creative Commons License CC-BY`).
- **§1 Diagram (VoR p. 240):** confirms `AL^α_seq -> AL^α_{cc,seq}` marked **`Open`** (and `AL^α -> AL^α_cc` marked **`Open`**; `AL^τ_seq -> AL^τ_{cc,seq}` marked **`Yes`**).
- **§6 (VoR p. 253 = PDF p. 15) verbatim:**
  > "Whether adding case and constructors is conservative or not in the polymorphic case, for $\mathrm{AL}^\alpha$ as well as for $\mathrm{AL}^\alpha_{\mathrm{seq}}$ remains an open problem."

## 2. Local Dedup

- `targets/`: only `schmidt-schauss-rta2013.239-poly-seq-conservativity` (all other `*239*` hits unrelated).
- `tools/novelty_grep.py 'RTA.2013.239' 'Schmidt-Schauss' 'Schmidt-Schau'`: `0` colliding hits.

## 3. Citation Graph (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.4230/LIPIcs.RTA.2013.239`):** `HTTP 200`, **`7/7`** (all titles inspected — matches `TARGET.md`): `SCP'17`, `IFL'15`, `PPDP'15`, `TCS'15`, `LMCS 11(1:7)2015`, `OASIcs.WPTE.2014.63`, `RTA'13` proc.
- **`OCv2`:** `HTTP 200`, **`0`**.

### Direct Full-Text OA Scans by `watch-2` (2/2 CLEAN)

Regex: `conservativ|AL.{0,5}cc|RTA.{0,5}2013|239.?254|polymorphic.{0,20}case|adding\s+case`.

| Work | Type / Size | Hits / Assessment |
|---|---|---|
| `arXiv:1502.03216` (`LMCS 11(1:7)2015`, Schmidt-Schauß–Sabel–Machkasova) | `.tex`/`.bbl`, `226,057` chars | **Clean** (`9` hits: cites `[SSMS13]` for non-conservativity of full extension & `CHF` background only) |
| `OASIcs.WPTE.2014.63` (Schmidt-Schauß–Sabel 2014) | PDF (`PDFKit`), `36,955` chars | **Clean** (`3` hits: refs only) |

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `RTA.2013.239` / `Schmidt-Schauß` / `conservativity` | `{}` / `{}` / `open:5, outclaim:8, report:17` | Top `conservativity` hit unrelated (`IIS-O-6008` Ramsey's Theorem) |
| `lefttosolve.com` | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `385` / `137` | Fuzzy tails |
| `hexagonmath.org` | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `621` / `30012` | Fuzzy tails |
| `hal.science` | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `3` / `8` | All 3 `RTA.2013.239` inspected (SARS-CoV-2/cosmetics HCSP FPs) |
| `datacite.org` | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `0` / `14` | All 14 `Schmidt-Schauss` inspected (no `poly-seq` conservativity) |
| `figshare.com` (POST) | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `5` / `0` | Generic FPs |
| `GitHub` repos & issues | `RTA.2013.239` / `Schmidt-Schauss` | `200`, `0, 0` / `0, 9` | All 9 `Schmidt-Schauss` issues inspected (context unif., SHACL, FUNDIO, etc., unrelated) |

## 5. Web Searches (`search_web`, 6 queries)

Checked `RTA.2013.239`, `Schmidt-Schauß` `Sabel` conservativity/polymorphic `seq`/`case`, `LMCS 11(1:7)2015`, `Rau`/`Kutsia`, and `Frank Report` series — surfaced **`Frank Report 51`** (Aug. 2013 extended TR, see residual #1). Zero prior resolutions of `AL^α_seq ↪ AL^α_{cc,seq}` conservativity surfaced.

## 6. Disclosed Residuals (Priority Order for Gate 3)

1. **Highest priority — `Frank Report 51` (Aug. 2013 extended TR):** *Extending Abramsky's Lazy Lambda Calculus: (Non)-Conservativity of Embeddings* (Schmidt-Schauß–Machkasova–Sabel, Goethe-Universität Frankfurt). Both `ki.informatik.uni-frankfurt.de` and `ki.cs.uni-frankfurt.de` timed out (`HTTP 0`).
2. **Unread / paywalled `S2` citers:** `TCS 2015` (`10.1016/j.tcs.2015.02.027`), `PPDP 2015` (`10.1145/2790449.2790512`), `IFL 2015` (`10.1145/2897336.2897343`), `SCP 2017` (`10.1016/j.scico.2017.01.001`).
3. **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `DBLP` Anubis PoW (skipped); fuzzy `LTS`/`ZN` tails.
