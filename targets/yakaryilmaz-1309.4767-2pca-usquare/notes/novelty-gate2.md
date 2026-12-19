# Gate 2 Novelty Receipt — `yakaryilmaz-1309.4767-2pca-usquare`

- **Checked UTC:** `2026-12-12T05:02:34Z–05:04:10Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found constructing an unbounded-error (or bounded-error / nondeterministic / alternating) `2PCA` (`2P1CA`) recognizing `USQUARE = {a^{m^2} | m ≥ 1}`, resolving Abuzer Yakaryılmaz (`arXiv:1309.4767v2`, Sept 2013, §4 L352: *"Moreover, `USQUARE` is a nonstochastic language [Tur81], not recognizable by 2PFAs with unbounded-error. Indeed, it is not known whether using a counter can help for 2PFAs."*) and De Biasi & Yakaryılmaz (`arXiv:1311.0849v2` / *CIAA 2014*, LNCS 8587, `DOI:10.1007/978-3-319-08846-4_11`, §1: *"up to our knowledge, there is not any known nondeterministic, alternating, or probabilistic one-counter automaton for it."*).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files) & `isitsolved.com` Live Query:**
   - Terms: `"1309.4767"`, `"1311.0849"`, `"USQUARE"`, `"Yakaryılmaz"`, `"Yakaryilmaz"`, `"2PCA"`.
   - Result: **0 relevant hits**.
2. **Live GitHub Code Search (`gh search code "1309.4767"`):** Succeeded (`5` unrelated CSV/MD numeric hits; `0` relevant hits).
3. **Citation Tracking:**
   - Crossref located the published venue of `1311.0849v2`: *CIAA 2014* (`DOI:10.1007/978-3-319-08846-4_11`).
   - **ALL 2/2 S2 citers of `DOI:10.1007/978-3-319-08846-4_11` — FULL eprints extracted & grepped** (`USQUARE|1309\.4767|1311\.0849|2PCA|2P1CA|unbounded-error|counter.*square|square.*counter`):
     1. `2410.22845` (Almagor–Cadilhac–Yeshurun, *CSL 2025*, *Two-Way One-Counter Nets Revisited*) — 0 hits.
     2. `1411.7647` (Say–Yakaryılmaz, *Magic coins are useful for small-space quantum machines*) — only defines unused preamble macros `\pca`, `\PCA`, `\usquare`, 0 body hits.
4. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"USQUARE" AND all:"counter"` -> **0 hits**.
5. **Web Search (`google_search`, 8 queries across 2 batches):**
   - Covered `USQUARE` + `probabilistic`/`counter`/`2PCA`/`2POCA`/`2-head`/`two-head`/`multihead`, `1309.4767`, `1311.0849`, `1207.3880`, `unbounded-error` + `one-counter` + `unary`/`nonstochastic`, `De Biasi` + `Yakaryılmaz` `2015..2026`, `Macarie` + `Seiferas`, and `a^{n^2}` + `probabilistic` + `counter`/`two-head`.
   - Result: **0 prior constructions** (confirmed `1311.0849v2` states `2D1CA`+quantum or realtime private alternating 1CA were the only known models; `1207.3880v1` mentions `USQUARE` only for `2QCCA`).

## Near Misses Reviewed

- **De Biasi & Yakaryılmaz (`arXiv:1311.0849v2` / *CIAA 2014*):** Shows unbounded-error `2P1CA`s recognize doubly-exponential unary encodings `{a^{2^{|w|}} : w ∈ L}` for `L ∈ PL`, NOT `USQUARE = {a^{m^2}}`.
- **Yakaryılmaz & Say (`arXiv:1207.3880v1`):** Introduces `2PCA`s and proves bounded-error `2PCA` simulates `2NCA`, leaving `USQUARE` open (only solved with fixed-size quantum register `2QCCA`).
- **Yakaryılmaz (`arXiv:1309.4767v2`):** Uses a `2D1CA` with a constant-size quantum register (`2QCCA`) for `USQUARE` (exponential expected time); leaves classical `2PCA` open at L352.

## Uncovered Gaps

- Semantic Scholar returned `null`/empty on `ARXIV:1309.4767`, `ARXIV:1311.0849`, `ARXIV:1207.3880`, and `10.22364/bjmc.2016.4.4.22`; OpenAlex free daily IP quota was exhausted. Compensated via published *CIAA 2014* DOI (`10.1007/978-3-319-08846-4_11`, 2/2 S2 citers full-eprint grepped), `gh search code`, arXiv API, and 8 web queries.
- `gh search code "1311.0849"` hit a brief 78s HTTP 429 cooldown at `05:02:49Z`.
- X/Twitter not directly browsed.
