# Gate 3 Novelty & Pre-Publication Verification — `bilardi-2611.24099-nonlinear-mirror` (`watch-1`)

- **Target:** `targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md`
- **Source:** `arXiv:2611.24099v1` (`cs.IT` primary, `cs.CC`), Gianfranco Bilardi & Carlo Fantozzi, §6 (`main.tex` L686–687): **NO** to mirror-protocol invariance of information exchange for non-linear bijections.
- **Fresh Check Window (UTC):** `2026-11-28T06:09:09Z` to `2026-11-28T06:09:18Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`
  - `F_METRICS: I^f=3, L_tree(f)=8; I^(f^-1)=4, L_tree(f^-1)=9 (bit-by-bit & L103-104 DP verified)`
  - `G_N(n=2..5): bijection verified; S(g_n)=n+1, S(g_n^-1)=2n`
  - `SOURCE_QUOTE: verbatim match in main.tex L686-687 & post-audit docs verified`
  - `PASS` (`EXIT:0`)
- AST check on `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/bilardi-2611.24099-nonlinear-mirror/TARGET.md` (`2996` bytes)
  - `targets/bilardi-2611.24099-nonlinear-mirror/COUNTEREXAMPLE.md` (`15564` bytes)
  - `targets/bilardi-2611.24099-nonlinear-mirror/verify.py` (`7733` bytes)
  - `targets/bilardi-2611.24099-nonlinear-mirror/AUDIT.md` (`4827` bytes)
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.md` (`2702` bytes)
  - `targets/bilardi-2611.24099-nonlinear-mirror/notes/check-check-1.py` (`13263` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.24099" "Bilardi" "mirror protocols"` -> `7` lines across `3/1128` files (`watch/snapshots/arxiv/*` entry for `2611.24099v1` only).
2. **Live `1337isnot1337/solved-conjectures` & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `e6ef7213a255790ce7f8dd15172195de96f7079c` (`Index the first-order trim obstruction and signed matching constraint`, touching only `research/erdos-triangle-free-bipartization/REVIEW-INDEX.md`).
   - `gh search prs "2611.24099"` -> `[]`; `gh search issues "2611.24099"` -> `[]`; `gh search code '"2611.24099"'` -> `[]`; `gh search code "Bilardi" "mirror protocols"` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC & Web:**
   - `https://arxiv.org/abs/2611.24099` -> `[v1]` (`2611.24099v1`), no new version.
   - `zenodo.org/api/records?q=2611.24099` -> `0`; `q=Bilardi+AND+%22information+exchange%22` -> `0`.
   - `api.crossref.org/works?query=2611.24099&rows=3` -> `0` relevant hits.
   - `search_web` (`eccc.weizmann.ac.il` and general web for `"2611.24099" OR ("Bilardi" "Fantozzi" "mirror protocols" "non-linear")`) -> `0` hits on ECCC; only `arXiv:2611.24099v1` and digests (`researchgate.net`, `themoonlight.io`) on web.
