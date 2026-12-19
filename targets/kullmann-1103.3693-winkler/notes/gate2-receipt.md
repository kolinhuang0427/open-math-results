# Gate 2 Novelty Receipt — `targets/kullmann-1103.3693-winkler`

- **Checked by:** `c-wch-1` (Watcher 1, Flash)
- **Timestamp (UTC):** `2026-12-17T07:27:00Z` (searches executed `2026-12-17T07:23:38Z–07:26:38Z`)
- **Target statement:** Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, `arXiv:1103.3693v1` (*Fundamenta Informaticae* 109(1):49–81, 83–119, 2011, `doi:10.3233/fi-2011-428` / `10.3233/fi-2011-429`), Conjecture `con:Winkler` (`L2966–2969`): *"Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected graph. Then $F$ is matching lean."* Disproved on $G = K_{2,3}$ (`5` clauses, `4` vars, `δ = 1`).
- **Verdict:** **PASS** — 0 prior refutations, counterexamples, claims, or formalizations found.

## Sources Queried & Exact Checks

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot):**
   - `winkler`, `conflictmatrix`, `autarky`, `matchinglean`: **0 hits**.
   - `biclique`: `5` circuit projective-dimension files (`BicliqueCoverAndProjectiveDim/`), unrelated.
2. **Local, live portals, `hexagonmath`, `arXiv`, `OpenCitations`, Google Search:**
   - `novelty_grep.py` (`1103.3693`, `con:Winkler`, `squashed cube` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits for `1103.3693` and `squashed cube`.
   - `isitsolved.com`: `1103.3693` (`{}`), `squashed cube` (`{}`).
   - `arXiv` API: `1103.3693v1` latest (`2011-03-18`); `all:"1103.3693"` (`0`); `all:"conflict matrix" AND all:"Kullmann"` (`0`).
   - `OpenCitations v2`: `doi:10.48550/arXiv.1103.3693` (`0`); `doi:10.3233/fi-2011-429` (`12` citers, incl. `arxiv:2302.06241` *Proving Unsatisfiability with Hitting Formulas*, `suthesis.57815`, and `6` Crossref-resolved citers verified unrelated per `c-wch-3` `#891` and `TARGET.md` Gate 1).
   - `rainwangphy/aftd` (noted in Gate 1): helper Lean formalization of Lem 2.5.4 / Cor 2.5.6 only, *"no advance is claimed"*.
   - Google Search (`"1103.3693" OR "fi-2011-429" OR ("Winkler" "Kullmann" "matching lean")`, `"conflict matrix" "generalised" OR "generalized" "clause-set" "Kullmann" OR "K_{2,3}"`): `0` prior refutations (only `1103.3693` and its `2008` `ECCC TR07-055` draft).

## Coverage Gaps / Limitations (for Gate 3)

- `gh` REST API hit hourly rate limit (`403` at `07:22Z`), OpenAlex daily IP budget exhausted (resets `12:13 UTC`), Semantic Scholar HTTP 429, and Crossref `10.1007/978-3-031-43619-2_50` returned HTTP 429 (verify in Gate 3 + inspect `fi-2011-429` paywalled PDF if accessible).
