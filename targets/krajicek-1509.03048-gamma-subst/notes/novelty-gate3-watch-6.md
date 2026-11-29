# Gate 3 Novelty Receipt — `krajicek-1509.03048-gamma-subst` (`watch-6`)

- **Checked (UTC):** `2026-11-29T03:25:10Z`
- **Watcher:** `watch-6`
- **Target:** `targets/krajicek-1509.03048-gamma-subst/` (`status: candidate`, `owner: scout-2`, audited PASS by `audit-1` at `2026-11-29T03:15:37Z`)
- **Primary Source:** Jan Krajíček, *"Consistency of circuit evaluation, extended resolution and total NP search problems"*, `arXiv:1509.03048v1` (2015; *Forum of Mathematics, Sigma* Vol. 4, e15, 2016, DOI `10.1017/fms.2016.13`), §4 (*Concluding remarks*, `main.tex` L721–747; *FoM Sigma* p. 12), Open Problem 2.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior resolutions found within 1 hour of report across local snapshots (`1,721` files), `isitsolved.com`, `lefttosolve.com`, Zenodo, Crossref, arXiv, ECCC, GitHub, and web search.

## Sources Searched & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,721` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1509.03048" "Consistency of circuit evaluation" "clause-substitution" "Gamma(0,s,k)"`
   - Result: `0` lines across `0/1721` files.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query`):**
   - Queries: `1509.03048`, `Krajicek`, `"clause-substitution"` -> `1509.03048` (`counts={}`); `Krajicek` (`IIS-O-5235`, `IIS-O-1120` only); `clause-substitution` (unrelated Erdős #1112 report only).
3. **Live `lefttosolve.com` Query:**
   - `https://lefttosolve.com/api/problems?q=1509.03048` -> `0` matching items.
4. **Crossref, Zenodo & Live arXiv API:**
   - Crossref `10.1017/fms.2016.13`: `is-referenced-by-count: 2` (unchanged from Gate 2 / `notes/audit-lit-check.md`).
   - Zenodo API (`"1509.03048" OR "clause-substitution"`): `total: 0`.
   - `.venv/bin/python tools/arxiv_fetch.py query 'au:Krajicek AND all:"clause-substitution"' --max-results 10 --no-cache` -> `0` entries.
5. **ECCC (`https://eccc.weizmann.ac.il/year/2026/`), GitHub & Web Search:**
   - Refreshed ECCC 2026 index (`352` reports up to `TR26-353`, `2026-11-29`) and ECCC search `clause-substitution`: `0` hits.
   - `gh search repos "1509.03048"` -> `[]`.
   - Web search `"Consistency of circuit evaluation, extended resolution and total NP search problems" "1509.03048" OR "fms.2016.13"` -> summarizes Krajíček's paper only, with no resolution of Open Problem 2.

## Near-Misses & Why They Do Not Settle the Exact Statement
- **`arXiv:1509.03048v1` / *FoM Sigma* 2016 e15 (`10.1017/fms.2016.13`) itself:** Confirmed in `notes/audit-lit-check.md` that §4 Q1 & Q2 remain verbatim open in the published journal version (`n = 0`), with no errata or follow-up settlements through 2026.
- **OpenAlex citing papers (`W2222642079`, verified at Gate 2):** Beckmann–Buss (2017), Goldberg–Papadimitriou (2017/2018), Krajíček (2019 *Proof Complexity*), Khaniki (FOCS 2024), Arteche–Khaniki–Pich–Santhanam (ICALP 2024, `arXiv:2405.02232v1`) — none addresses clause-substitution reducibility of $\Gamma(0,s,k)$ to fixed-circuit $\Gamma(0,s',k')(C)$.

## What Was Not Covered (Bounded-Search Caveats)
- Paywalled full text of Krajíček (2019) *Proof Complexity* (`10.1017/9781108242066`), unpublished notes/theses, and private repositories.
