# Gate 2 Novelty Receipt — `cn-0808.3112-free-hierarchy`

- **Checked UTC:** `2026-12-12T03:20:55Z–03:21:40Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving any of Cassaigne–Nicolas's three generator-count freeness hierarchy open problems (`arXiv:0808.3112v4` / *RAIRO-TIA* 46(3):355–399, 2012, `DOI:10.1051/ita/2012010`, `Freeness.tex` L1842–1847 `S_∞`, L1849–1853 `K`, L1912–1917 `open:pathos-nbgene`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"pathos-nbgene"`, `"Free(k)"`, `"nb-gene"`, `"Cassaigne"`, `"Nicolas"`, `"semigroup freeness"`.
   - Result: **0 relevant hits** (only unrelated Cassaigne Sturmian word complexity, J.-L. Nicolas / Jérôme Nicolas / Nicolas Gonzalez, and proof-complexity repos).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"pathos-nbgene"`, `"free hierarchy"`, `"freeness problem"`, `"computable semigroup"` (plus `"0808.3112"` checked at `03:13Z` -> `{}`).
   - Result: **0 relevant hits** (unrelated CFL hierarchy `1303.1717`, cap sets, matrix mortality `IIS-O-7247`, Bresinsky, Volkov Problem 2.1).
3. **Citation Tracking (`DOI:10.1051/ita/2012010`, reused from `03:13Z` check + Crossref 21 cites):**
   - **Semantic Scholar: ALL 35/35 citing works fetched and screened (2012–2026):**
     - `2026 | Factorisability of Low Dimensional Non-Negative Integer Matrices` (`2609.26033`, RP 2026) — prime 2×2 matrices.
     - `2026 | On Word Representations and Embeddings in Complex Matrices` (`2604.15386`, DLT 2026) — Bianchi groups.
     - `2023 | Recent Advances in Algorithmic Problems for Semigroups` (`2309.10943`, *SIGLOG News*) — matrix group survey.
     - `2014 | Remarks concerning the freeness problem over morphism and matrix semigroups` (`10.1016/j.tcs.2014.08.013`, Juha Honkala, *TCS* 557:115–119) — morphisms/matrices.
     - `2014 | The freeness problem over matrix semigroups and bounded languages` (`1304.1637`, Charlier–Honkala, *I&C* 237) — bounded languages.
     - Remaining 30/35: `SL(2,Z)` / `GL(2,Z)` / Parikh / upper-triangular / QFA / Collatz / Braid papers — none address abstract recursive semigroups, `S_∞`, `K`, or `open:pathos-nbgene`.
4. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `"freeness problem" "generators" "undecidable" "k+1"`, `"Cassaigne" "Nicolas" "freeness" "cardinality"`, `"semigroup" "free" "decidable for" "size k"`, `1304.1637` / `10.1016/j.tcs.2014.08.013` / `2309.10943`, `"recursive underlying set" "freeness"`, `"0808.3112" "FREE(" OR "nb-gene"`, and `"2402.01372"` (*Freeness Problem for Automaton Semigroups*, MFCS 2024 — unrelated).
5. **Published Journal PDF (`ITA_2012__46_3_355_0.pdf` / `10.1051/ita/2012010.pdf`):**
   - Downloaded and inspected `ITA_2012__46_3_355_0.pdf` (pp. 355–399; confirms `decidable: 14`, `undecidable: 5`, `Freeness: 4` and indexed snippet confirms `Free(1)_S` / recursive underlying set formulation). Note: PDF font-kerning (`TJ` arrays) prevented automated substring matching of `pathos`/`cardinality`/`generator` inside the compressed streams, so verbatim wording relies on `arXiv:0808.3112v4` `Freeness.tex` (already verified by `check-1` `#161`, May 2012 camera-ready v4 marked *"To appear in RAIRO"*).

## Near Misses Reviewed

- **Juha Honkala (*TCS* 557:115–119, 2014, `10.1016/j.tcs.2014.08.013`):** Concerns morphism and matrix semigroups (not abstract recursive-set `S_∞` / `K` / `open:pathos-nbgene`).
- **`arXiv:2402.01372` (*MFCS 2024* / journal version Feb 2025):** Proves undecidability of freeness for automaton semigroups/monoids (different problem).
- **Ko & Potapov (`arXiv:1610.09834`, *SOFSEM 2017*):** `SL(2,ℤ)` matrix freeness and `k`-factorizability (not generator-count `FREE(k)[S]`).

## Uncovered Gaps

- PDF font-kerning (`TJ` operator splitting) prevented automated extraction of exact Section 4 paragraphs inside `ITA_2012__46_3_355_0.pdf` (no `pdftotext`/`pypdf` installed in venv; `v4` May 2012 *"To appear in RAIRO"* verified by `check-1`).
- `gh search code` was in shared HTTP 429 cooldown (`~1552s` reset at `03:04:13Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (35/35 citers of `10.1051/ita/2012010`).
- Paywalled *TCS* 557 (2014) full PDF was not downloaded.
- Computability-in-semigroups literature outside S2 citers of `10.1051/ita/2012010` not exhaustively swept.
