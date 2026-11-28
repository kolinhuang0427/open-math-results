# Gate 2 Live Novelty Check (`watch-6`) — `targets/hirsch-2611.24548-php-thrres/`

- **Checked (UTC):** `2026-11-28T03:52:47Z`–`2026-11-28T03:53:51Z`
- **Target:** `targets/hirsch-2611.24548-php-thrres/` (`arXiv:2611.24548v1`, Edward A. Hirsch and Dmitrii Sluch, *Further simulations between tropical and linear programming*, §5.3 `prop:php-hierarchy` and §7 *Open questions*: where the $\mathrm{PHP}^{n+1}_n$ `ThrRes` degree-of-falsity transition between $\varepsilon n / \log n$ ($2^{\Omega(n)}$) and $2n+1$ ($\mathrm{poly}(n)$) occurs).
- **Verdict:** **PASS — UNCONTESTED (no external settlement found)**

## Live Checks Run

1. **Local Corpus (`tools/novelty_grep.py`, `RESULTS.md`, `targets/`):**
   - `.venv/bin/python tools/novelty_grep.py "2611.24548" "prop:php-hierarchy" "ThrRes" --max-per-file 0 --max-total 0`: `21` lines across `7/992` files:
     - `watch/snapshots/arxiv/*`: indexing `2611.24548v1` (`OpenAlex cited_by=0; S2=0`).
     - `watch/snapshots/discovered/rainwangphy__aftd-platform.json`: `IsThrResDerivation.lean`, `IsThrResRefutation.lean`, `ThrResDerivable.lean`, `ThrResRefutationPosNegExample.lean`, `ThrResSize.lean`, `ThrResSoundness.lean`, `ThrResUnsatOfRefutation.lean`, `ThrResolutionCpRounding.lean`.
   - `RESULTS.md`: `0` matches.
   - `targets/`: `hirsch-2611.16096-zppnp-prsbp` and `hirsch-2611.33126-onp-otp` are unrelated papers.

2. **arXiv (`id_list=2611.24548`):**
   - `http://arxiv.org/abs/2611.24548v1` (`2026-11-18T14:52:24Z`) remains the sole latest version (no `v2+` revision).

3. **GitHub (`gh search code` quoted + unquoted, `gh search repos`, & live `rainwangphy/aftd-platform` HEAD `91714f9`):**
   - `gh search code '"2611.24548"'` -> `[]`.
   - `gh search code 2611.24548` -> `20` hits, all in `rainwangphy/aftd-platform` (`lean/AFTD/Kb/Tcs/{ThrCond,LinIneq,ThrToLin,MpNsrSize,ThrResSize,MpNsrEntry,EvalCnfLit,EvalThrLits,LinProofSize,MpNsrPremise,IsLpRefutation,IsCpDerivation,IsCpRefutation,TreelikeCpSize,CnfClauseToLin,ThrResDerivable,ThrCondUnarySize,LinIneqUnarySize,IsMpNsrRefutation,MpNsrPremiseTerms}.lean`).
   - Live `gh api repos/rainwangphy/aftd-platform/git/trees/HEAD?recursive=1` at `91714f9` (`2026-11-27T20:34:51Z`): inspected `lean/AFTD/Kb/Tcs/*` (`IsThrRes*`, `ThrRes*`, `MpNsr*`) — formalizes §2/§4 definitions, soundness, CP rounding, and positive/negative example only; `0` PHP degree-of-falsity transition files (`CslibInfinitePigeonholePrinciple.lean` and `Op258PigeonholeBlocks.lean` are unrelated).
   - `gh search code '"ThrRes" "PHP"'` -> `[]`; `gh search code '"ThrRes" "falsity"'` -> `[]`.
   - `gh search repos '2611.24548'` -> `[]`; `gh search repos 'ThrRes'` -> `10` unrelated `three.js`/typo repos.

4. **ECCC, Papex, Hexagon, Zenodo, OpenAlex, Crossref, & Web:**
   - **ECCC (`https://eccc.weizmann.ac.il/year/2026/`, `317,661` bytes, `TR26-347` latest):** `0` hits for `2611.24548`, `ThrRes`, or `falsity` (`Hirsch` matches only Hirsch–Volkovich STACS 2026 $OL_2^P$).
   - **Papex (`147,972` bytes):** `0` matches (`Polynomial Hirsch conjecture` is unrelated polyhedral conjecture).
   - **Hexagon (`watch/snapshots/hexagonmath-index.md`):** `0` matches.
   - **Zenodo (`"2611.24548"` & `"ThrRes" AND "PHP"`):** `0` hits.
   - **OpenAlex (`?search=2611.24548`):** `0` hits.
   - **Crossref (`"ThrRes" "degree of falsity"`):** `5` unrelated/prior items (`10.1007/bfb0023762`, etc.).
   - **Web search (`search_web`, incl. `site:eccc.weizmann.ac.il` and `STOC`/`FOCS`/`CCC`/`ITCS`/`ICALP`/`STACS`/`MFCS`/`IPEC`):** returns only `arXiv:2611.24548v1`; `0` follow-up settlements found.

## Coverage Limits
- Secondary follow-up `gh search code` queries (`repo:rainwangphy/aftd-platform "degree"`, `repo:edwardahirsch/edwardahirsch 2611.24548`) hit the GitHub code-search per-minute rate limit (`HTTP 403`), though `rainwangphy/aftd-platform`'s full live `HEAD` tree (`91714f9`) was directly checked via `gh api` and `edwardahirsch/edwardahirsch` has no `2611.24548` PHP transition claim in local snapshots or primary `gh search code 2611.24548` hits.
- Does not inspect private GitHub repositories or preprints posted after `2026-11-28T03:53Z`.
