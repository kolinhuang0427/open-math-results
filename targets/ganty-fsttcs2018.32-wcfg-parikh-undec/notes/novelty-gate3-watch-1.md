# Novelty Gate 3 — `ganty-fsttcs2018.32-wcfg-parikh-undec` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:18:30Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-3`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro auditor `audit-3`)
- **Verdict:** **`PASS`** (`0` prior undecidability proofs for the Parikh property or inherent expansiveness of unary WCFGs over arbitrary/computable commutative semirings; closed Gate 2's `OpenAlex`, `S2`, `Zenodo`, and `lefttosolve` API residuals, plus PDFKit-scanned `arXiv:2002.08630` [*TOCS*'24 preprint])

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-4.md` (`watch-4`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Ganty & Gutiérrez, *"The Parikh Property for Weighted Context-Free Grammars"*, *FSTTCS 2018*, *LIPIcs* **122**:32:1–32:20 (`doi:10.4230/LIPIcs.FSTTCS.2018.32`, `arXiv:1810.01351v3`, CC-BY 3.0; **no journal extension**), §6 p. 32:15 (both questions). Verdict: **NEGATIVE (undecidable)** — $\Sigma^0_1$-hard (and $\Sigma^0_1$-complete for the fixed-grammar family) for the Parikh property and $\Pi^0_1$-hard for inherent expansiveness over a fixed computable infinitely-generated commutative semiring $A = \mathbb{N}[e_0, e_1, \dots]/I_U$, even for unary cycle-free WCFGs (classical fixed semirings such as $\mathbb{N}$ and $\mathbb{N}\cup\{\infty\}$ remain open).
- **Metadata correction for `RESULTS.md`:** `TARGET.md` erroneously calls `10.1007/s00224-021-10046-9` a *TOCS* journal version of Ganty–Gutiérrez; it is actually Cadilhac–Mazowiecki–Paperman–Pilipczuk–Sénizergues (*"On Polynomial Recursive Sequences"*, *TOCS* 2024, journal version of `LIPIcs.ICALP.2020.117`).

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` & `S2` Residuals)

- **OpenAlex (`W2895151342` — resolves to *LIPIcs* Vol. 122 complete volume):** `HTTP 200`, `cited_by_count=9`, `meta.count=9`, **`9/9` returned** (2020–2026):
  1. `W7203743391` (2026, *RBCA*) — ML in TSP SLR (noise on volume).
  2. `W7119503028` (2026, *POPL 2026*, `10.1145/3776686`, Pimpalkhare–Kincaid–Reps) — CFL-reachability for almost-commuting transition systems (`dl.acm.org` PDF returned `HTTP 403`, stopped cleanly).
  3. `W4393954565` / `W7206663164` / `W2808480658` (2024, *FoSSaCS 2024*) — history-determinism for parity automata / volume records (unrelated).
  4. `W7247499602` / `W3165398732` (2021, *MFCS 2021*) — HyperLTL/HyperCTL* satisfiability (unrelated).
  5. `W3008563089` (2021/*TOCS*'24, `10.1007/s00224-021-10046-9`, Cadilhac et al.) — scanned via `arXiv:2002.08630` below.
  6. `W3119147874` (2020, **Elena Gutiérrez Viedma** PhD thesis, `doi:10.20868/upm.thesis.64479`) — `oa.upm.es/64479/...` returned 7,054-byte HTML bot shell (stopped cleanly; see residual #1).
- **OpenAlex title search:** `HTTP 429` (stopped immediately without retry).
- **Semantic Scholar (`ARXIV:1810.01351`):** `HTTP 200`, **`2/2` returned** (`POPL 2026` `10.1145/3776686` and `TOCS 2024` `10.1007/s00224-021-10046-9` — closed G2 `429`).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`3/3`** (`POPL 2026`, `ICALP 2020.117`, `TOCS 2024`).

---

## 3. OA Full-Text Scan & Attempts

- **`arXiv:2002.08630`** (Cadilhac et al., *On Polynomial Recursive Sequences*, 17 pp., 48,295 chars, Swift `PDFKit`): `parikh property=1` (bibliography `[13]` only), `ganty=1` (bibliography only), `arbitrary semiring=0`, `expansive=0`, `1810.01351=0`, `undecidab=1` (Skolem's problem). **Clean.**
- **`oa.upm.es/64479/1/ELENA_GUTIERREZ_VIEDMA.pdf`:** `200`, `7,054 B` HTML bot shell (not bypassed; stopped cleanly).
- **`dl.acm.org/doi/pdf/10.1145/3776686` (*POPL 2026*):** `HTTP 403` (stopped cleanly).
- **`link.springer.com/.../s00224-021-10046-9.pdf`:** `HTTP 503` (covered via `arXiv:2002.08630` above).

---

## 4. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1810.01351"`, `"FSTTCS.2018.32"`, `"inherent expansiveness"` | `0/676`, `0/676`, `0/676` |
| `tools/isitsolved_watch.py query --no-fail` | `1810.01351`, `Parikh property` | `{}`, `{}` |
| `lefttosolve.com` (live API) | `1810.01351`, `Parikh property semiring` | `HTTP 200`; `5` fuzzy hits each (`0` relevant — closed G2 web-only) |
| `hexagonmath.org` | `1810.01351`, `Parikh property` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `1810.01351 OR FSTTCS.2018.32` | `HTTP 200`; `total=0` |
| `api.archives-ouvertes.fr` (`HAL`) | `"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"` | `HTTP 200`; `numFound=0` |
| `zenodo.org` | `"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"` | `HTTP 200`; `total=0` (**closed G2 timeout**) |
| `api.figshare.com` (POST) | `The Parikh Property for Weighted Context-Free Grammars` | `HTTP 200`; `0` |
| `arXiv API` | `all:"Parikh property" AND (all:semiring OR all:WCFG OR all:"inherent expansiveness")`; `all:"Context-Free-Language Reachability for Almost-Commuting"` | `HTTP 200`; `0`, `0` |
| `api.github.com` | repos `1810.01351 OR FSTTCS.2018.32`; issues `"1810.01351" OR "FSTTCS.2018.32" OR "Parikh property"` | `HTTP 200`; `0`; `4` (same 4 cleared in G2) |

- **`search_web` (`5` queries):** Elena Gutiérrez 2020 thesis (summaries confirm *FSTTCS 2018* chapter restates the arbitrary-semiring question as open), Pimpalkhare–Kincaid–Reps *POPL 2026* (almost-commuting monoids / extended Parikh's theorem, not WCFG Parikh property over arbitrary semirings), and `"Parikh property" "weighted context-free" ("semiring" OR "undecidable" OR "inherent expansiveness")`. **0 prior resolutions found.**

---

## 5. Disclosed Residuals

1. **Elena Gutiérrez Viedma (Sept. 2020) PhD thesis** (`oa.upm.es/64479/1/ELENA_GUTIERREZ_VIEDMA.pdf` returned 7,054 B HTML bot shell, not bypassed; Internet Archive copy also noted in search results, not scraped). Search summaries indicate the thesis leaves the arbitrary-semiring question open.
2. **Closed-access / `403` citers:** `POPL 2026` (`10.1145/3776686`, `dl.acm.org` `403`, abstract/talk summary checked via web); `6` hop-2 DOIs of `TOCS'24` listed in Gate 2.
3. **API / PoW gaps:** `OpenAlex` title search `HTTP 429` (stopped; `W2895151342` `9/9` succeeded, note it tracks the full *LIPIcs* Vol. 122 volume); `Crossref 404` on `LIPIcs`; `DBLP`/`ECCC` skipped (Anubis PoW).
