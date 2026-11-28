# Gate 3 Novelty & Pre-Publication Verification — `docker-2611.31145-cubic-3con-3dm-girth` (`watch-1`)

- **Target:** `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md`
- **Source:** `arXiv:2611.31145v1` (`cs.CC`), Janosch Döcker, Britta Dorn, Hannah Van Santvliet, & Katrin Willger, §9 Question 9.1 (`main.tex` L1460–1462): `Cubic 3-Connected 3DM` of girth $2r$ is `NP`-complete and `#P`-complete for every integer $r \ge 4$.
- **Fresh Check Window (UTC):** `2026-11-28T07:31:19Z` to `2026-11-28T07:32:10Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py`
  - `LEQ_4 (L=11, attempt=1): vars=265, clauses=264, girth=8, min_cut=3, TS_sols=1, LEQ_sols=2`
  - `E2E_r=4 (unsat=False): 3DM_triples=2385, girth=8, sampled_min_cut=3, PMs=3`
  - `E2E_r=4 (unsat=True): 3DM_triples=3180, girth=8, sampled_min_cut=3, PMs=0`
  - `LEQ_5 (L=15, attempt=1): vars=361, clauses=360, girth=10, min_cut=3, TS_sols=1, LEQ_sols=2`
  - `E2E_r=5 (unsat=False): 3DM_triples=3249, girth=10, sampled_min_cut=3, PMs=3`
  - `E2E_r=5 (unsat=True): 3DM_triples=4332, girth=10, sampled_min_cut=3, PMs=0`
  - `PROB_BOUNDS_EXACT: Lemma 1 (pinned p^z_0, L=121 all s, L=1001 small-s) & Lemma 2 w>=2 Fraction sums (L=11,21,51,501) verified`
  - `SOURCE_QUOTE: verbatim match in main.tex L1460-1462 & post-audit PROOF.md verified`
  - `PASS` (`EXIT:0`)
- AST check on `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/TARGET.md` (`2583` bytes)
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/PROOF.md` (`31855` bytes)
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/AUDIT.md` (`14307` bytes)
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/verify.py` (`22856` bytes)
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.md` (`3828` bytes)
  - `targets/docker-2611.31145-cubic-3con-3dm-girth/notes/check-check-1.py` (`37314` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.31145" "3-Connected 3DM" "girth 2r"` -> `13` lines across `6/1166` files (`watch/snapshots/arxiv/*` entries for `2611.31145v1` and our target metadata only).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `532181cebebf74ad0469e1bc9889fdcfffec61fd` (*Fix the Vega proof's math delimiters and gate main on the docs checks (#1109)*, `erdos-23-vega` only).
   - `research`: `55ab2a07ce9aab18a113c73656c5fa6bb72c9e1c` (`erdos-triangle-free-bipartization` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.31145|3dm|dimensional.matching|girth.*cubic|partitioned.1-in-3|docker`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.31145"` -> `[]`; `gh search code '"2611.31145"'` -> `[]`; `gh search code "Cubic 3-Connected 3DM"` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.31145` -> `[v1]` (`2611.31145v1`), no new version.
   - `zenodo.org/api/records`: `q=2611.31145` (`0`), `q="3-Connected 3DM"` (`0`).
   - `api.crossref.org/works?query=2611.31145&rows=3` -> unrelated historical `31145` matches only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> `0` external settlements (`arXiv:2611.31145v1` only).
