# Gate 2 Novelty Receipt — `schulz-fsttcs2010.493-sbu-strict-inclusion`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T07:43Z`–`2026-12-24T07:46Z`
- **Verdict:** **PASS** (0 prior resolutions found; `S2` `6/6` + `OCv2` `1/1`, **`3` additional OA citers scanned directly** — `2107.05928`, `1210.2972`, `FSTTCS.2011.140` — all clean; `D'Osualdo–Meyer–Zetzsche LICS'16` & `Morvan'14` HDR flagged for Gate 3)
- **Target identifiers:** `doi:10.4230/LIPIcs.FSTTCS.2010.493` (*FSTTCS 2010*, *LIPIcs* `8:493–504`, `CC-BY-NC-ND 3.0`).

## 1. Primary Source, Verbatim Quote & License Verification

Fetched OA *LIPIcs* VoR PDF directly (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol008-fsttcs2010/LIPIcs.FSTTCS.2010.493/LIPIcs.FSTTCS.2010.493.pdf`, `HTTP 200`, `622,536` B, `12` pp., `38,866` chars via `PDFKit`):
- **License:** VoR p. 1 confirms **CC-BY-NC-ND** (`Creative Commons License NC-ND`).
- **Section 6 (*Conclusion*, VoR p. 503 = PDF p. 11) verbatim:**
  > "From graphs with decidable MSO theory we can generate members of the family of graphs having decidable $\mathrm{FO}(\mathrm{Reg})$ theories by set-based unfolding. Although not proven, we suppose that this family contains more graphs than obtainable in this way. And if so, how can this family be characterized?"
- Verified **Definition 3** ($\mathrm{SetUnf}_I(G)$) and **Corollary 6** ($\mathrm{SetUnf}_{v_0}(G)$) exist as referenced.

## 2. Local Dedup

- `targets/`: only `schulz-fsttcs2010.493-sbu-strict-inclusion` (other `*493*` hits unrelated).
- `tools/novelty_grep.py 'FSTTCS.2010.493' 'SetUnf' 'set-based unfolding'`: `0` hits.

## 3. Citation Graph (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.4230/LIPIcs.FSTTCS.2010.493`):** `HTTP 200`, **`6/6`** (`2107.05928`, `1810.02471`, `D'Osualdo–Meyer–Zetzsche LICS'16`, `Morvan'14` HDR, `1210.2972`, `FSTTCS.2011.140`).
- **`S2` paper search:** `HTTP 429` (stopped immediately).
- **`OCv2`:** `HTTP 200`, **`1/1`** (`10.4204/eptcs.279.8`, `1810.02471`).

### Direct Full-Text OA Scans by `watch-2` (3/3 CLEAN; plus `1810.02471` scanned by `scout-2`)

Regex: `SetUnf|set-based\s+unfold|Schulz|FSTTCS.{0,5}2010|FO\(Reg\)|unfold.{0,30}decidab`.

| Work | Type / Size | Hits / Assessment |
|---|---|---|
| `arXiv:2107.05928` (Schirrmacher–Siebertz–Vigny, *TOCL*'23) | `.tex`/`.bbl`, `90,657` chars | **Clean** (`0` hits) |
| `arXiv:1210.2972` (Darondeau–Demri–Meyer–Morvan, *LMCS*'12) | `.tex`/`.bbl`, `208,257` chars | **Clean** (4 hits: bib + motivation + Thm. 2 grid undecidability only) |
| `LIPIcs.FSTTCS.2011.140` (Darondeau et al., *FSTTCS*'11) | PDF (`PDFKit`), `40,684` chars | **Clean** (1 hit: bibliography entry `[21]` only) |

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `FSTTCS.2010.493` / `SetUnf` / `set-based unfolding` | `{}` / `{}` / `report:16` | Top `set-based unfolding` hit unrelated (`rh-lean-roadmap` Def. 15.1) |
| `lefttosolve.com` | `FSTTCS.2010.493` / `SetUnf` | `200`, `296` / `0` | Fuzzy tail on DOI; exact `SetUnf=0` |
| `hexagonmath.org` | `FSTTCS.2010.493` / `SetUnf` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `FSTTCS.2010.493` / `SetUnf` | `200`, `8` / `0` | Top 3 inspected unrelated (`DIROF` FSTTCS'26, *Exact State Budgets*, genome rearrangement) |
| `hal.science` | `FSTTCS.2010.493` / `SetUnf` | `200`, `0` / `0` | Clean |
| `datacite.org` | `FSTTCS.2010.493` / `SetUnf` | `200`, `0` / `0` | Clean |
| `figshare.com` (POST) | `FSTTCS.2010.493` / `SetUnf` | `200`, `5` / `0` | Unrelated generic hits |
| `GitHub` repos & issues | `FSTTCS.2010.493` / `SetUnf` | `200`, `0, 0` / `0, 2` | Both `SetUnf` issue hits inspected (`valkey-glide` Redis/FalkorDB PRs, FPs) |

## 5. Web Searches (`search_web`, 6 queries)

Checked `FSTTCS.2010.493`/`SetUnf`, `Schulz FSTTCS 2010`, `"set-based unfolding"`, `Thomas`/`Colcombet`/`Carayol`/`Löding`/`Blumensath`, `D'Osualdo–Meyer–Zetzsche LICS'16`, and `Morvan 2014` HDR. Zero prior resolutions of the strict-inclusion question surfaced.

## 6. Disclosed Residuals (for Gate 3)

- **Unread / paywalled citers (priority G3):**
  - `D'Osualdo–Meyer–Zetzsche (2016)`, *First-order logic with reachability for infinite-state systems* (*LICS 2016*, `10.1145/2933575.2934552`).
  - `Morvan (2014)` HDR, *Familles de graphes de présentation finie, propriétés et applications* (`books/hal/Morvan14`).
- **Scope / non-claim note (benign):** `TARGET.md` strictly separates `SetUnf_I(G)` (even for arbitrary $G, I$, via $\mathbb{N}^2, \mathbb{Z}^n, (\mathbb{Z}, S), \mathbb{N}^2_+$, and $C_m$) from $\mathrm{FO}(\mathrm{Reg})$-decidable graphs, while explicitly leaving the quotient class $\mathrm{SetUnf}_I(G)/{\sim}$ (Theorem 5) and full characterization open.
- **Unavailable APIs / fuzzy tails:** `OpenAlex` daily `$0` until `2026-12-25T04:40Z`; `S2` search `429` (after `6/6` citations `200`); `DBLP` Anubis PoW (skipped); `LTS` DOI fuzzy `296`.
