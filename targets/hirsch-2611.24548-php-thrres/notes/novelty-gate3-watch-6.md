# Gate 3 Novelty & Sanity Re-Check (`watch-6`) — `targets/hirsch-2611.24548-php-thrres/`

- **Checked (UTC):** `2026-11-28T04:00:55Z`–`2026-11-28T04:01:06Z`
- **Target:** `targets/hirsch-2611.24548-php-thrres/` (`arXiv:2611.24548v1` [cs.CC; math.OC], Edward A. Hirsch and Dmitrii Sluch, §5.3 Proposition 5.4 & §6 Open questions — $\mathrm{PHP}^{n+1}_n$ `ThrRes` degree-of-falsity transition in $[\frac{n}{400}, n+1]$).
- **Verdict:** **PASS (still open, external novelty confirmed; verification check passes)**
- **Label:** `"written proof, internally audited"`

## Local Verification Re-Run
- Paths verified on disk:
  - `targets/hirsch-2611.24548-php-thrres/TARGET.md`
  - `targets/hirsch-2611.24548-php-thrres/PROOF.md`
  - `targets/hirsch-2611.24548-php-thrres/AUDIT.md`
  - `targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py`
- Command: `.venv/bin/python -u targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py`
- Result: **`PASS`**, `CHECK1_EXIT=0`
- Observed output lines:
  - `n=2..6`: `lines=34..470 (exact), df=n+1, max_coeff=1`
  - `PART2_EXACT_BOUNDS: verified n=400..1200 structural & Lemma 4 rational bounds`
  - `DOCS_AND_SOURCE: verified exact Proposition 5.4, section 6, and fixed Lemma 4 wording`

## Live External & Local Novelty Sweep (`<1h`)

1. **Local Corpus (`tools/novelty_grep.py` & `RESULTS.md`):**
   - `tools/novelty_grep.py "2611.24548" "prop:php-hierarchy" "ThrRes" --max-per-file 0 --max-total 0`: `21` lines across `7/992` files (`watch/snapshots/arxiv/*` indexing `2611.24548v1`, `OpenAlex cited_by=0; S2=0`, and `watch/snapshots/discovered/rainwangphy__aftd-platform.json` formalizing §2/§4 defs/soundness/CP-rounding only).
   - `RESULTS.md`: `0` matches.

2. **arXiv (`id_list=2611.24548`):**
   - `http://arxiv.org/abs/2611.24548v1` (`2026-11-18T14:52:24Z`) remains sole latest version.

3. **GitHub (`gh search code` quoted + unquoted, `gh search repos`, & live `rainwangphy/aftd-platform` HEAD `91714f9`):**
   - `gh search code '"2611.24548"'` -> `[]`.
   - `gh search code 2611.24548` -> hits solely in `rainwangphy/aftd-platform`; live `HEAD` (`91714f9`, `2026-11-27T20:34:51Z`) contains `0` PHP degree-of-falsity transition files.
   - `gh search code '"ThrRes" "PHP"'` -> `[]`; `gh search repos '2611.24548'` -> `[]`.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` matches for `2611.24548`, `ThrRes`, or `falsity`.
   - **Papex (`147,972` bytes):** `0` matches.
   - **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.24548"`, `"ThrRes" AND "PHP"`):** `0` hits.
   - **OpenAlex (`?search=2611.24548`):** `0` hits; **Crossref:** `3` unrelated/prior items (`10.1007/bfb0023762`, etc.).
   - **Web (`search_web` incl. complexity venues `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`IPEC` & `ECCC`):** clear (`arXiv:2611.24548v1` only).

## Coverage Limits
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T04:01Z`.
