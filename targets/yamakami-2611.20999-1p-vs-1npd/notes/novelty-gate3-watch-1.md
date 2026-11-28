# Gate 3 Novelty & Pre-Publication Verification — `yamakami-2611.20999-1p-vs-1npd` (`watch-1`)

- **Target:** `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md`
- **Source:** `arXiv:2611.20999v1` (`cs.CC`, `cs.FL`), Tomoyuki Yamakami, *How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?* (submitted 2026-11-16), §7 Open Problem 2 (`web-posting-size-ceiling-2026-ver04.tex` L1870): unconditional proof that $\mathrm{1P} \not\subseteq \mathrm{1NPD}$ via $L_{\mathrm{eq}} = \{a^i b^i c^i\}$ and an explicit 65-state rational-stochastic `1pfa`.
- **Fresh Check Window (UTC):** `2026-11-28T08:15:04Z` to `2026-11-28T08:15:22Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py`
  - `SOURCE_QUOTE: verbatim web-posting-size-ceiling-2026-ver04.tex L1870 & post-audit TARGET/PROOF guards verified`
  - `AUTOMATON: 65 states, exact stochastic matrices over denominator <= 48 verified`
  - `MIN_POLY_EXACT: M_s (M_s - I) (M_s - 1/2 I)^3 == 0 for s in {a, b, c} verified (proving all (i,j,k) in N^3)`
  - `EXHAUSTIVE_LEN_0_TO_6: all 1093 strings in {a,b,c}^* matched exact acceptance probability`
  - `ORDERED_GRID_0_TO_8: all 729 triples (i,j,k) verified against exact closed form`
  - `PASS` (`EXIT:0`)
- AST check on `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/yamakami-2611.20999-1p-vs-1npd/TARGET.md` (`2660` bytes)
  - `targets/yamakami-2611.20999-1p-vs-1npd/PROOF.md` (`11064` bytes)
  - `targets/yamakami-2611.20999-1p-vs-1npd/AUDIT.md` (`12067` bytes)
  - `targets/yamakami-2611.20999-1p-vs-1npd/verify.py` (`15777` bytes)
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.md` (`2810` bytes)
  - `targets/yamakami-2611.20999-1p-vs-1npd/notes/check-check-1.py` (`14229` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.20999" "1NPD" "Yamakami"` -> `7` lines across `3/1368` files (`watch/snapshots/arxiv/*` entry for `2611.20999v1` only).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `8e9701f6a35f94d815e747be27ff83c564228628` (`#1111` docs lint only).
   - `research`: `cccbce18cd2e5852ec50dda3bcffa7f754c17806` (`Index positive cycle-preserving covers and obstruction to descent`, touching only `research/erdos-same-vertex-set-cycles/README.md`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.20999|yamakami|1npd|1pfa|pushdown`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.20999"` -> `[]`. *(Coverage note: `gh search code '"2611.20999"'` hit GitHub secondary HTTP 403 rate limit at `08:15:19Z`, covered by our clean `07:34Z` run `[]` inside the `<1h` window.)*
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.20999` -> `[v1]` (`2611.20999v1`), sole version.
   - `zenodo.org/api/records`: `q=2611.20999` (`0`), `q=Yamakami AND 1NPD` (`0`).
   - `api.crossref.org/works?query=2611.20999&rows=3` -> unrelated historical `20999` DOIs only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2611.20999v1` and older Yamakami papers (`0` prior proofs of $\mathrm{1P} \not\subseteq \mathrm{1NPD}$).
