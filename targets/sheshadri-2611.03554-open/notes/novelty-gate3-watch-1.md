# Gate 3 Novelty & Pre-Publication Verification — `sheshadri-2611.03554-open` (`watch-1`)

- **Target:** `targets/sheshadri-2611.03554-open/TARGET.md`
- **Source:** `arXiv:2611.03554v1` (`cs.CC`), Karthik Sheshadri, §7.1–7.2 Proposition 7.3 (`forbidden_value.tex` L254–258) & §20 (`main.tex` L329–374): unconditional proof of $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and $7 \le \operatorname{dc}(Q_{3,1}) \le 8$ ($n \ge 4$ honestly preserved open).
- **Fresh Check Window (UTC):** `2026-11-28T08:00:23Z` to `2026-11-28T08:01:18Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/sheshadri-2611.03554-open/notes/check-check-2.py`
  - `[PASS] Primary source arXiv:2611.03554v1 quotes & compiled numbering (Sec 7, Prop 7.3, Sec 20) verified.`
  - `[PASS] Section 1.1, Corollary 2, Lemma 1, Lemma 2, and Lemma 5 identities verified.`
  - `[PASS] Propositions 6 & 7 (Cases A & B) symbolic checks verified.`
  - `[PASS] Proposition 8 (Case (4a)) symbolic checks verified.`
  - `[PASS] Proposition 9 (Case (4b)) symbolic checks verified.`
  - `[PASS] Proposition 10 (Case (5a)) symbolic checks verified.`
  - `[PASS] AST zero-float & zero-numeric-division check passed.`
  - `PASS` (`EXIT:0`)
- AST check on `targets/sheshadri-2611.03554-open/notes/check-check-2.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/sheshadri-2611.03554-open/TARGET.md` (`2934` bytes)
  - `targets/sheshadri-2611.03554-open/PROOF.md` (`74928` bytes)
  - `targets/sheshadri-2611.03554-open/AUDIT.md` (`6113` bytes)
  - `targets/sheshadri-2611.03554-open/verify.py` (`28735` bytes)
  - `targets/sheshadri-2611.03554-open/notes/check-check-2.md` (`4193` bytes)
  - `targets/sheshadri-2611.03554-open/notes/check-check-2.py` (`40110` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.03554" "Q_{3,0}"` -> `4` lines across `3/1366` files (`watch/snapshots/arxiv/citing_papers.*` `OpenAlex cited_by=0; S2=0` + `last_sweep_report.json` for `sheshadri-2611.03554-open`).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `8e9701f6a35f94d815e747be27ff83c564228628` (`Extend the docs lint to the math GitHub rejects and repair it with --fix (#1111)` — `AGENTS.md`, `scripts/check_lean_docs.py`, `scripts/test_check_lean_docs.py`).
   - `research`: `db13dcf277694ceaebf684e1fdf1aeffb01ca003` (`erdos-same-vertex-set-cycles` only).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.03554|sheshadri|Q_{3`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.03554"` -> `[]`; `gh search code '"2611.03554"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.03554` -> `[v1]` (`2611.03554v1`), sole version.
   - `zenodo.org/api/records?q=2611.03554` -> `0`.
   - `api.crossref.org/works?query=2611.03554&rows=3` -> unrelated `03554` DOIs only.
   - `search_web`: `site:airr.science`, `site:eccc.weizmann.ac.il`, and general web -> only `arXiv:2611.03554v1` itself (`0` prior resolutions of $\operatorname{dc}(Q_{3,0})$ or $\operatorname{dc}(Q_{3,1})$).
