# Gate 2 Novelty Verification — `glasser-1504.04181-skolem-arithmetic-csp`

- **Checked by:** `watch-6` (`2026-11-30T22:16Z`, per `#1730`)
- **Target:** `targets/glasser-1504.04181-skolem-arithmetic-csp/` (`TARGET.md` untouched)
- **Prior-Art Baseline Reviewed:** [`notes/scout-5-prior-art.md`](scout-5-prior-art.md)
- **Verdict:** **NOVEL / CLEAR** (`0` prior refutations or resolutions of `Conjecture 1` (`arXiv:1504.04181v1` §6 `L942–945`), and `0` prior occurrences of $U_4'$ / $U_{\mathrm{sq}}$ or the Positive 1-in-3-SAT pp-isolation reduction through `2026-11-30`).

## 1. Local Verification & AST Audit (Executed Directly)
- **`.venv/bin/python targets/glasser-1504.04181-skolem-arithmetic-csp/verify.py`:** `EXIT=0`, **`PASS`** — Suites 0–4 verified:
  - `Suite 0`: AST zero-float, zero-div, zero-random verified (`lines=367`, `floats=[]`, `divs=[]`, `float_calls=[]`, `random=[]`).
  - `Suite 1`: FO formulas for $U_4'$ (`0..60`) and $U_{\mathrm{sq}}$ (`0..100`) match prime-factorization specs exactly (incl. `0, 1`).
  - `Suite 2`: `basis(U4')` covers `1..61` odd, `basis(U_sq)` covers `2..62` (`2 mod 4`); no `{m, m^2}` for `m <= 500`.
  - `Suite 3`: Exhaustive check `<= 20000` (`1229` prime witnesses for $U_4'$, `19` $p^2$ witnesses for $U_{\mathrm{sq}}$, `0` spurious triples).
  - `Suite 4`: `7` exhaustive `{0..10}` reductions + `6`-var embedding verified (`0` spurious `0`/`1` solutions).

## 2. Local Corpus, `isitsolved`, Academic & Repo Sweeps (`2015–Nov 2026`)
- **`tools/novelty_grep.py`** (`"1504.04181"`, `"Skolem Arithmetic"`, `"tcs.2017.08.025"`, `"min-exp"`): only `watch/snapshots/arxiv/arxiv_submissions.*` entry for unrelated Pakhomov–Zapryagaev interpretability rigidity (`Skolem Arithmetic`).
- **`tools/isitsolved_watch.py query`**: `"1504.04181"` `counts={}` (`EXIT=0`); `"Skolem"` returns only unrelated linear-recurrence / AEC items (`IIS-O-1184`, `IIS-O-7069`, `IIS-C-0409`, `IIS-C-0135`); `"min-exp"` has `0` Skolem/CSP matches.
- **Watch Snapshots (`2,099` GH catalog / `1,911` snapshots, `watch/snapshots/formal/`, `eccc-2026-index.md`, `hexagonmath*`):** `0` matches for `1504.04181`, `tcs.2017.08.025`, `basis(U)`, or `Skolem Arithmetic` CSPs.
- **Crossref & OpenCitations:** `10.1016/j.tcs.2017.08.025` has `6` CR / `6` OC citers (`10.1007/978-3-031-92935-9_11`, `arXiv:2502.06762`, `10.1016/j.tcs.2019.09.052`, `10.1016/j.tcs.2020.03.023` / `LIPIcs.MFCS.2017.33`, `10.3390/pr8020214`, `10.3390/math7111133`); `10.1007/978-3-319-40189-8_33` has `1` CR / `1` OC citer (`10.1007/978-981-10-8636-6_21`) — `0` resolve `Conjecture 1`.
- **arXiv API (`all:"1504.04181"`, `all:"Skolem Arithmetic"`, `all:"Skolem" AND all:"basis(U)"`):** only `1504.04181v1` plus 4 pure model-theory/decidability papers (`2106.03779v3`, `2109.01131v1`, `2510.02062v1`, `2611.16067v1`); `0` CSP or `basis(U)` hits.
- **Zenodo, GitHub Search (`gh search repos` / `gh search code`), and Web Search (`search_web`):** `0` relevant hits resolving `Conjecture 1`.
- **Honest access-gap note:** As logged in [`notes/scout-5-prior-art.md`](scout-5-prior-art.md) §1.3 and `COUNTEREXAMPLE.md` §1, the *TCS* 703 (2017) (`10.1016/j.tcs.2017.08.025`) journal VoR PDF was not directly inspected due to Cloudflare challenges and Elsevier TDM `429` limits (not bypassed).
