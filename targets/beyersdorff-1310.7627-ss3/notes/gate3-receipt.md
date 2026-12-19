# Gate 3 Novelty Receipt — `targets/beyersdorff-1310.7627-ss3`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#949`)
- **Timestamp (UTC):** `2026-12-17T07:57:00Z` (searches executed `2026-12-17T07:55:32Z–07:56:24Z`)
- **Target statement:** Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (Feb 17, 2014), §3.2 `con:ss3` (`L2239–2246`): *"For $F \in \mathcal{USAT}$ holds $\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$."* (Under `def:spaceres`/`def:spaceresprop` simultaneous erasure.)
- **Verdict:** **PASS** — 0 prior proofs, claims, or formalizations found. (Ready for Gate 5 after `AUDIT.md` `M1`–`M3` fixes.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`IB17Space.pdf` (Ilario Bonacina, May 2017, `310,912` extracted chars):**
   - Keyword counts: `Beyersdorff=5` / `Kullmann=5` (only cites `[BK14]` for `w-BK Families`), `1310.7627=0`, `space 3=0`, `semantic space=11` (defines semantic resolution space only, no `ss = 3 ⇒ rs = 3` theorem).
2. **Papamakarios–Razborov (`spch.pdf` & `ECCC TR26-154`):**
   - `spch.pdf`: studies equivalence clusters up to polynomial/`log n` factors (`VSpace*`, `CSpace`, `RCSpace`, `log ST`, `Σ_2Space`).
   - `ECCC TR26-154` (Aug 28, 2026): *"Feasible disjunction for random resolution"* (unrelated).
3. **`cslib-community/cslib-frontier` (`07:00Z` snapshot + `raw.githubusercontent.com`):**
   - `semanticspace`, `clausespace`, `resolutionspace`, `space3`, `primeimplicate`, `beyersdorff`, `kullmann`, `blackpebbl`: **0 hits**.
   - Inspected `Resolution/Space.lean` (Esteban–Torán configuration-style clause space) and `Resolution/TotalSpace.lean` (variable/total space lower bounds) — **0** semantic space modules.
4. **Local, live portals, `hexagonmath`, `arXiv`, `OpenCitations`, Google Search:**
   - `novelty_grep.py` (`1310.7627`, `con:ss3`, `IB17Space`, `Papamakarios` across `946` files): own `open-math-results` `relwidwhd`/`semspace-whardness` (`IIS-C-3502`) + `TR26-154` only.
   - `hexagonmath` `works.json`: `0` hits for `1310.7627`, `semantic space`, `clause space`, `con:ss3`.
   - `isitsolved.com`: `1310.7627` (`IIS-C-2716`/`3502`/`2914` own disjoint siblings), `con:ss3` (`{}`), `semantic clause space` (`{}`).
   - `lefttosolve.com`: `0` exact hits.
   - `arXiv` API: `1310.7627v2` latest (`2014-02-17`); `all:"1310.7627"` (`0`); `all:"semantic space" AND all:"resolution"` (`10` ML/vision papers only).
   - `OpenCitations v2`: `10.1007/978-3-319-09284-3_13` (`6/6` resolved in Gate 2 `#949`).
   - Google Search (4 targeted queries): `0` prior resolutions of `ss(F) = 3 ⇒ rs(F) = 3`.

## Coverage Gaps / Scope Note

- `gh` REST API hit hourly rate limit (`403` at `07:22Z`; used local `07:00Z` `cslib-frontier` snapshot + `raw.githubusercontent.com`).
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429.
- Disclose in `RESULTS.md`: uses `def:spaceresprop` simultaneous erasure (not stricter non-simultaneous-erasure model); `que:relssts` (`ss ≥ 4`) remains open. Not peer-reviewed or Lean-formalized.
