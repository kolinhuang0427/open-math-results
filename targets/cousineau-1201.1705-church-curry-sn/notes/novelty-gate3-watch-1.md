# Novelty Gate 3 — `cousineau-1201.1705-church-curry-sn` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:52:04Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pass-2 Pro auditor `audit-3`)
- **Verdict:** **`PASS`** (`0` prior counterexamples separating Church-style and Curry-style strong normalization in confusing minimal deduction modulo; **closed Gate 2's `OpenAlex` [`LMCS` `3/3` + `RTA'12` `1/1`], `10.1145/3776703`, and `DataCite` residuals**, plus fetched official HAL JSON API abstracts for `Hermant'17` HDR `tel-01529422`, `Saillard'15` thesis `tel-01235303`, and `Cousineau'09` thesis `tel-00433165` without bypassing any bot shell)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-3.md` (`watch-3`), `novelty-gate2-oa-watch-3.md` (`watch-3`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Denis Cousineau, *"On completeness of reducibility candidates as a semantics of strong normalization"*, *LMCS* **8**(1:03):1–24 (2012, `doi:10.2168/LMCS-8(1:3)2012`, `arXiv:1201.1705`, `CC-BY-ND 2.0`), §4.3 p. 22 (after Thm. 4.14; also §1.3 p. 9). Verdict: **`NO`** — explicit 4-rule substitutive confusing theory $\mathcal{T}_2$ is Church-SN (via reduction-simulating translation to pure System F) yet Curry-non-SN ($\vdash \Omega : Q$).

---

## 2. Citation Graph (Closed Gate 2 `OpenAlex` Residual!)

- **OpenAlex *LMCS 2012* (`W2073404010`):** `HTTP 200`, `cited_by_count=3`, `meta.count=3`, **`3/3` returned** (`LMCS-15(4:6)2019` Pistone [scanned G2], `Hermant 2017` `tel-01529422` [abstract checked below], `arXiv:1501.06523` Dowek [scanned G2]).
- **OpenAlex *RTA 2012.133* (`W2247658575`):** `HTTP 200`, `cited_by_count=1`, `meta.count=1`, **`1/1` returned** (`Hermant 2017` `tel-01529422`).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`2/2`** (matches Gate 2).
- **Semantic Scholar:** not re-queried on `429` cooldown (G2 captured `S2 5/5`, incl. full 16 pp. `LIPIcs.RTA.2012.133` scan in G2 addendum).
- **Official HAL JSON API abstracts (zero bot-shell bypass):**
  1. **`tel-01529422` (Olivier Hermant, 2017 HDR, *Complétude en Logiques*):** tableau completeness, constructive cut admissibility, semantic normalization structures in Deduction Modulo Theory. No claim of separating Church vs. Curry SN in confusing theories.
  2. **`tel-01235303` (Ronan Saillard, 2015 PhD thesis, *A framework for defining computational higher-order logics*, `docid:1244592`):** functional PTS translation into $\lambda\Pi$-calculus modulo rewriting + universe cumulativity in Dedukti. Unrelated.
  3. **`tel-00433165` (Denis Cousineau, 2009 PhD thesis, *Models and proof normalization*, `docid:433165`):** LDTVAs / reducibility candidates (predates *LMCS 2012*).
- **`10.1145/3776703` (*POPL 2026*, hop-2 citer of `LMCS-15(4:6)2019`):** verified via `search_web` as Laretto, Loregiàn & Veltri, *"Di- is for Directed: First-Order Directed Type Theory via Dinaturality"* — unrelated.

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1201.1705"`, `"Cousineau"` | `0/677`, `0/677` |
| `tools/isitsolved_watch.py query --no-fail` | `1201.1705`, `minimal deduction modulo` | `1` FP (`028cefb2b74c`); `10` unrelated reports (TRIP-Stern, Letac, Lin–Singhal, etc.) |
| `lefttosolve.com` | `deduction modulo strong normalization` | `HTTP 200`; `5` fuzzy hits (`0` relevant) |
| `hexagonmath.org` | `1201.1705`, `deduction modulo` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `"1201.1705" OR "LMCS-8(1:3)2012"` | `HTTP 200`; `total=0` (**closed G2 timeouts**) |
| `zenodo.org` | `"1201.1705" OR "minimal deduction modulo"` | `HTTP 200`; `total=0` |
| `api.figshare.com` (POST) | `completeness of reducibility candidates as a semantics of strong normalization` | `HTTP 200`; `0` |
| `arXiv API` | `all:"deduction modulo" AND (all:"confusing" OR (all:"Church" AND all:"Curry"))` | `HTTP 200`; only `1201.1705v2` itself (`1`) |
| `api.github.com` | repos `1201.1705`; issues `"1201.1705" OR "minimal deduction modulo"` | `HTTP 200`; `0`; `1` FP (`xsrf/easyeda-svg-import#11`) |

- **`search_web` (`2` queries):** `"10.1145/3776703"` (*POPL 2026* confirmed directed type theory) and `"Complétude en Logiques" "Hermant"`. **0 prior counterexamples found.**

---

## 4. Disclosed Residuals

1. **Unread full texts:** `Hermant'17` HDR thesis (`tel-01529422`, HAL PDF not bypassed; official FR abstract checked above), `Saillard'15` thesis (`tel-01235303`, official EN/FR abstract checked above), `CorpusId:2466515` (*Deduction Modulo, Interopérabilité...*), unpublished `Cousineau–Miquel [7]` (non-confusing theories only per *LMCS 2012* p. 3 & p. 8).
2. **API / PoW gaps:** `S2`/`Crossref` skipped on `429` cooldown (G2 had `S2 5/5`, `CR 0`); `DBLP` PoW skipped.
