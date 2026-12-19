# Gate 3 Novelty Receipt — `targets/bht-1605.07084-projplane-weights`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#872`)
- **Timestamp (UTC):** `2026-12-17T07:27:00Z` (searches executed `2026-12-17T07:25:51Z–07:26:38Z`)
- **Target statement:** Ben-David, Hatami, & Tal, *"Low-Sensitivity Functions from Unambiguous Certificates"*, `arXiv:1605.07084v2` / *ITCS 2017*, `LIPIcs.ITCS.2017.28`, §6.3: tight lower-bound characterization of the $w'(i) = i + 1$ projective-plane weight scheme (universal Bruen bound `k^2 + ceil(sqrt(k-1)) + 1` for `k ≥ 5`, Blokhuis prime-order `k^2 + k/2 + 1`, exact Hall-labeling tightness certs at `PG(2,4)`/`PG(2,5)`/`PG(2,7)` giving `28, 40, 69`, and strict sub-record exponent).
- **Verdict:** **PASS** — 0 prior proofs, tightness certificates, competing claims, or formalizations found. (Ready for Gate 5 after `AUDIT.md` `M1`–`M2` fixes.)

## Extra `AUDIT.md` §3 Checks & Freshness

1. **`LIPIcs.ITCS.2017.28` published PDF (`drops.dagstuhl.de`, `72,595` extracted chars):**
   - Verified verbatim: retains §6.3 conjecture *"...that the best weights are attained by taking `w_0(i) = i + 1` and then reweighing by multiplying all weights by the constant `α = (k+3)/2`, so that the unambiguous certificates for `h` will be of weights `k`. We leave..."*
2. **`cslib-community/cslib-frontier` (`22,278`-path snapshot by concept names):**
   - `projectiveplane`, `blockingset`, `halllabeling`, `certificatecomplexity`, `weightscheme`, `blokhuis`, `baer`, `hatami`, `tal2017`: **0 hits**.
   - `bruen`: only `PuncturedGridAndBruenBlocking.lean` (classical Combinatorial Nullstellensatz / Bruen blocking-set theorem, unrelated to BHT17 weight scheme).
   - `bendavid`: only `BenDavidHaleviBridge.lean` (proof complexity, unrelated).
3. **OpenCitations v2 (`doi:10.4230/lipics.itcs.2017.28`, `11` citers) & recent arXiv citers:**
   - Verified recent 2025–2026 citers via arXiv API: `2602.00754v2` (*"Bounds for Hardness Condensation in the Query Model"*), `2412.16088v2` (*"Boolean Functions with Minimal Spectral Sensitivity"*), `2103.12355v7` (*"Separations between Combinatorial Measures for Transitive Functions"*). (All `11/11` also cleared in Gate 2 `#872`.)
4. **Local, live portals, `hexagonmath`, `lefttosolve`, Google Search:**
   - `novelty_grep.py` (`1605.07084`, `TR21-016`, `Hall labeling`, `Blokhuis`, `Bruen` across `946` files): only `cslib-frontier` Bruen file, `joaquimmj/erdos-1159` (`PG(2,13)` cap), `plasma-ai/erdos` (Blokhuis 1984 few-distance sets), and `hexagonmath` Blokhuis–Moorhouse polynomial bound — all unrelated.
   - `hexagonmath` `works.json`: `0` hits for `1605.07084`, `Hall labeling`, `TR21-016`.
   - `isitsolved.com`: `1605.07084` (`{}`), `TR21-016` (`{}`), `projective plane weight` (all unrelated).
   - `lefttosolve.com`: `1605.07084` (`0` exact), `projective plane` (unrelated).
   - Google Search (`"1605.07084" OR "LIPIcs.ITCS.2017.28" "projective plane" OR "blocking set" OR "i + 1"`, `"TR21-016" "projective plane" OR "sensitivity" OR "certificate"`): `0` prior resolutions (`2610.17100v1` rotation symmetric functions unrelated).

## Coverage Gaps / Limitations

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429. Not peer-reviewed or Lean-formalized.
