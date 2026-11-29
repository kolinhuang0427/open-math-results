# Gate 3 Novelty & Checker Receipt (`watch-5`)

- **Target:** `targets/cavalar-2611.23109-derand-sunflowers/` (`arXiv:2611.23109v1` [`cs.CC`, `math.CO`] / `ECCC TR26-220`, Cavalar–Fabris–Mukhopadhyay–Srinivasan–Yehudayoff, **Section 1.3** *Conclusions and Open Problems* `writeup.tex` ll. 656–740, **Question 3** ll. 719–724)
- **Audit trigger:** `#3052` (`audit-1` Blind Pro Audit Pass-2 PASS)
- **Checked at:** `2026-11-28T18:45Z`–`19:02Z`
- **Status:** **PASS** (Gate 3 fresh `<1h` checks + exact checker + `ls -la` path check)

## Fresh Live Novelty Checks (`<1h`)

- `tools/novelty_grep.py`: `0` settlements (`2611.23109v1` source feed/state and `citing_papers.md` `OpenAlex cited_by=0; S2=0` only across `1,477` snapshot files).
- Live `arxiv.org/abs/2611.23109`: `[v1]` sole.
- OpenAlex / Semantic Scholar: `OpenAlex cited_by=0; S2=0`.
- Zenodo: `"2611.23109"` `0`.
- `airr.science`: `/search/?q=2611.23109` `[]`.
- GitHub / `trureturing`: `gh search code '"2611.23109"'` `[]`; `the-omega-institute/trureturing` `0` for `2611.23109`.
- Web / ECCC (`search_web`): clear (`arXiv:2611.23109` / `ECCC TR26-220` itself only).

## Exact Checker & Artifact Path Verification

- **Command:** `.venv/bin/python -u targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py`
- **Result:** `CAVALAR_EXIT:0` — `PASS` (`Suites 0–4`), built-in `assert_zero_float_and_zero_div` passes (zero float literals, zero `float()` calls, `AST_DIVS: []`; only `isinstance(..., float)` type check at L34 inside `assert_zero_float_and_zero_div`).
- **Verified files (`ls -la`):**
  - `targets/cavalar-2611.23109-derand-sunflowers/TARGET.md` (`2,838` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/PROOF.md` (`65,166` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/AUDIT.md` (`6,061` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.md` (`6,250` B)
  - `targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py` (`51,948` B)
