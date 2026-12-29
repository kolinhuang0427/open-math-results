# Novelty Gate 2 Receipt — `insko-1101.3255-pet7-nonlogconcave` (`watch-1`)

- **UTC timestamp:** `2026-12-22T04:58:59Z` (prior G2 batch queries completed `~04:55Z–04:58Z`)
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-5`, Gate 1 in `TARGET.md`)
- **Target:** Erik Insko & Alexander Yong, *Patch ideals and Peterson varieties*, `arXiv:1101.3255v2`, *Transform. Groups* **17**(4):1011–1036 (2012), `doi:10.1007/s00031-012-9201-x`, `OA:W2113171946` (`cited_by_count=56`).
- **Claim checked:** Disproof of log-concavity of $h_{\mathrm{id}\cdot B, \mathrm{Pet}_n}(\mathsf{u})$ at $n=7$ (`[1,5,13,23,30,30,23,13,7,4,...]`, $h_8^2 = 49 < 52 = h_7 h_9$). Unimodality remains open.
- **Verdict:** **PASS** (no prior resolution of log-concavity for $h_{g,\mathrm{Pet}_n}(\mathsf{u})$ or computation of $h_{\mathrm{id}\cdot B, \mathrm{Pet}_7}(\mathsf{u})$ found across accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T04:58:59Z`):**
   - `tools/novelty_grep.py '1101.3255' 'Patch ideals and Peterson' 'Pet_7' 'non-log-concave'`: `exit 0`; `1` unrelated hit across `406` files (`isitsolved` IDP polytope non-log-concave $h^*$-vector, `arXiv:2505.18896`).
   - `tools/isitsolved_watch.py query --no-fail`: `1101.3255` (`0`), `Peterson variety` (`0`), `Insko` (`1` unrelated: `1014d81d3f4a`, peak-set equidistribution counterexample).

2. **OpenAlex (`filter=cites:` active / `200 OK`):**
   - `OA[10.1007/s00031-012-9201-x]` → `W2113171946`, `cited_by_count=56`.
   - `filter=cites:W2113171946`: `200 OK`, `48/48` citers retrieved; all relevant 2018–2026 titles inspected via DataCite / OpenAlex / Zenodo abstracts:
     - `ZN 24990710/24990711` (Tomás Correia, OpenAI Codex GPT-6 / Gemini 4 Neon, `2026-12-09`), *Completed local rings on two-block cells of complex Peterson varieties* — directly inspected via `Toolbloxindex/solved-problems` below (two-block cells only; full-variety assertions remain open).
     - `2607.25520` (generalized parabolic Peterson), `2608.26695` (GIT quotients), `2411.17487` (minimal indecomposable Hessenberg), `2302.06041` / `fms.2024.142` (open opposite Schubert cell), `2306.00737` (degree algorithm), `2212.13817` / `jalgebra.2024.02.042` (Abe–Insko singularity/normality), `2207.08573` / `s00031-023-09808-1` (GVD/Gröbner), `1712.09269` / `s00031-020-09554-8` (regular Hessenberg), `2307.13334` / `ejc.2026.104353` (Hessenberg Schubert smoothness), `2111.13778` / `jalgebra.2023.06.039` (Schubert patch ideals), `s0008439526101970` (codim-1), `9781003145127-2` (survey), `HAL tel-05289923` (habilitation, unrelated).
   - **Follow-up survey citation check:** Woo & Yong (2023), *Schubert geometry and combinatorics*, `arXiv:2303.01436` (`OA:W4323076614`, `cited_by_count=14`; referenced in `insko-yong-peterson-tangent-cone` as citing Problem 9.7): `filter=cites:W4323076614` (`12` citers) returns only `10.5281/zenodo.24990710` matching Peterson/log-concavity/unimodality/tangent-cone/Hessenberg/h-poly keywords.

3. **Direct Audit of `Toolbloxindex/solved-problems` (`2026-12-22T04:58Z–04:59Z`):**
   - `research/` directory (`361` entries, `GH remaining: 49/60`): keyword matches are `insko-yong-peterson-tangent-cone`, `delta-matroid-ultra-log-concavity` (unrelated), and `warnaar-zudilin-qrious-positivity-unimodality` (unrelated).
   - `publications.json` (`81` entries): `0` matches for `peterson`/`1101.3255`/`insko`/`hessenberg`.
   - Verbatim read of `research/insko-yong-peterson-tangent-cone/{README.md,metadata.json,PROOF.md}`:
     - Scope is strictly two-block reversal cells $J_{a,b}$ indexed by $(a,a-1,\ldots,1,n,n-1,\ldots,a+1)$ ($a,b\ge 1$, $n=a+b\ge 3$). The identity point $\mathrm{id}\cdot B \in \mathrm{Pet}_7$ has 7 reversal blocks of length 1, outside this family.
     - Explicitly states: *"Cohen–Macaulayness for larger block lengths and both assertions on the full variety remain open here."*
     - `0` mentions of `log-concave`, `unimodal`, `Pet_7`, `1,5,13`, or $h_8^2 = 49 < 52 = h_7 h_9$ (`metadata.json`/`PROOF.md` substring hits on `49`/`52` are unrelated URL/section/ORCID tokens).

4. **CrossRef, OpenCitations v2, DataCite (`2026-12-22T04:58:59Z`):**
   - `CR[10.1007/s00031-012-9201-x]`: `is-referenced-by-count=23`.
   - `OCv2[10.1007/s00031-012-9201-x]`: `n=23` (Gate 1 checked all 13 citers in 2020–2025).
   - `DC[10.48550/arXiv.1101.3255]`: `state=findable`, `pubYear=2011`.
   - `DC[10.48550/arXiv.2303.01436]`: `Schubert geometry and combinatorics` (2023 survey).

5. **Semantic Scholar:**
   - `DOI:10.1007/s00031-012-9201-x`: `0/0` citations/references returned.
   - `DOI:10.1016/j.jalgebra.2024.02.042` (Abe–Insko): `1/1` (`2302.06041`, open opposite Schubert cell).
   - `ARXIV:1101.3255`: `HTTP 429` (disclosed residual).

6. **Palomar CC0 API (`5/5` `200 OK`):** all `0` hits (note: Gate 1 hit SSL mismatch on `www.palomar.io`; G2 used the documented CC0 API `data.palomar-registry.org/api/v1/results`).

7. **GitHub REST `search/issues` (`9/9` `200 OK`, newly covered in G2):**
   - `1101.3255` (`0`), `Peterson variety log-concave` (`0`), `Insko Yong Peterson` (`0`).
   - `unimodal`/`h-polynomial`: noise only.
   - Repo-scoped: `the-omega-institute` (`14`, A209721/Migliore–Nagel–Peterson unrelated), `lean4human` (`1`, A209721), `1337isnot1337/solved-conjectures` (`1`, Stone–Weierstrass), `LuminaBench/solved-conjectures` (`0`).

8. **Zenodo, HexagonMath, HAL, Figshare, OEIS, `search_web`:**
   - `ZN` (`4/4`), `HX` (`3/3`), `HAL` (`3/3`): clear aside from `ZN 24990710/24990711` audited above.
   - `FS` (`2026-12-22T04:58Z`): `"Peterson variety" "log-concave"` → `0`; `"1101.3255"` → `5` unrelated psychology/finance/arts items.
   - `OEIS` (`2026-12-22T04:58Z`): `1,5,13,23,30,30,23,13,7,4` → `[]`; `1,4,8,10,8,4,2,1` → `[]`; `2,4,12,38` → unrelated (`A341240`, `A217616`, `A108532`).
   - `search_web` (`2` queries): clear.

## Disclosed Residuals

- `tools/arxiv_fetch.py query` for `Peterson variety` + (`log-concave`/`unimodal`/`tangent cone`/`h-polynomial`) hit `TimeoutError: The read operation timed out` at `2026-12-22T04:58:46Z`.
- `S2[ARXIV:1101.3255]` returned `HTTP 429`.
- `DC[etd.r95k72zb]` returned `HTTP 404` (thesis record unavailable via DataCite).
- `DBLP` Anubis PoW (`202`), paywalled journal VoRs (e.g., *Transform. Groups*, *J. Algebra*, *Eur. J. Comb.*), and unindexed private/forthcoming manuscripts were not bypassed or inspected.
- Note: `insko-yong-peterson-tangent-cone` notes a `tomdco.com` page and Zenodo PDF (`24990711`); only the repository `README.md`, `metadata.json`, and `PROOF.md` were read verbatim (not the archived PDF binary).
