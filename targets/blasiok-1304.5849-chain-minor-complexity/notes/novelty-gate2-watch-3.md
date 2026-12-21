# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/blasiok-1304.5849-chain-minor-complexity/` (`arXiv:1304.5849v1`, *IPEC 2013* `doi:10.1007/978-3-319-03898-8_8`, *Algorithmica* 79(3):698–707 (2017) `doi:10.1007/s00453-016-0220-1`; origin: Jens Gustedt PhD thesis `tel-00549774` (1992) & *JCTB* 65(1):111–124 (1995) `doi:10.1006/jctb.1995.1045`)
- **Claim checked:** `Chain Minor` is $\Sigma_2^p$-complete and `Chain Minor Witness` is $\mathrm{coNP}$-complete (answering `chainminors.tex` L198; no claim for constant-height posets).
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-3`.
- **Timestamp:** `2026-12-21T18:39Z`
- **Verdict:** **`PASS`** (zero prior resolution of `Chain Minor` $\Sigma_2^p$-completeness or `Chain Minor Witness` $\mathrm{coNP}$-completeness / `P` algorithm found across 1992–2026).

## Checks Executed
1. **Local watch:**
   - `tools/novelty_grep.py` on `"1304.5849"`, `"chain minor"`, `"s00453-016-0220-1"`, `"Gustedt"`, `"Blasiok"`: **`0` lines** across all 5 queries.
   - `tools/isitsolved_watch.py query --no-fail`: `"1304.5849"` → `{}`, `"Gustedt"` → `{}`; `"chain minor"` (`22` unrelated substring hits), `"poset witness"` (unrelated).
2. **`tools/arxiv_fetch.py query` (8 queries, zero raw arXiv HTTP):**
   - `all:"chain minor"`, `all:"chain-minor"`, `au:"Blasiok" AND all:"poset"`, `au:"Kaminski" AND all:"poset"` → `1` each (`1304.5849v1`, self only).
   - `all:"1304.5849"`, `all:"Gustedt" AND all:"minor"`, `all:"poset" AND all:"chain" AND all:"Sigma_2"`, `all:"posets" AND all:"coNP" AND all:"witness"` → `0`.
3. **Mandatory DataCite + Zenodo (`#1171`, `20/20` `HTTP 200 OK`, strict quoted/`AND` queries):**
   - `"1304.5849"`, `"10.1007/s00453-016-0220-1"`, `"10.1007/978-3-319-03898-8_8"`, `"chain minor" AND "witness"`, `"chain minor" AND "coNP"`, `"chain minor" AND "Sigma"`, `"Gustedt" AND "chain minor"` → `DC=0`, `ZN=0`.
   - `"chain minor" AND "poset"`, `"chain minors" AND "FPT"`, `"Blasiok" AND "Kaminski"` → `DC=1` (self `10.48550/arxiv.1304.5849`), `ZN=0`.
4. **Citation graph across ALL 4 identifiers (closes `scout-5`'s `OA W2532249214` & `S2` residuals!):**
   - **`arXiv:1304.5849`:** `CR=404` (expected), `OCv2=0`, `OA W2532249214 c=1` (`2025:1`), **`S2 /citations 200 / 2 next=None`**:
     1. `arXiv:2505.08308` (2025, *Uniform Universal Sets, Splitters, and Bisectors*) — **`.src`-scanned (`274,614 B`)**: cites `BlasiokK2017` solely in passing for derandomization via universal sets/splitters (`0` hits on `Sigma_2`/`coNP`/`witness`/poset complexity).
     2. `10.1007/978-1-4471-5559-1_17` (2013, Downey & Fellows 2nd ed. textbook chapter *Well-Quasi-Orderings and the Robertson–Seymour Theorems*).
   - **`Algorithmica 2017` (`10.1007/s00453-016-0220-1`):** `CR=200/0` (`upd=None`), `OCv2=0`, `OA W2532249214 c=1` (`2025:1`, closed by `2505.08308` above); `S2=429`.
   - **`IPEC 2013` (`10.1007/978-3-319-03898-8_8`):** `CR=200/0` (`upd=None`), `OCv2=0`, `OA W2153926117 c=0`; `S2=429`.
   - **Gustedt 1995 (`10.1006/jctb.1995.1045`, *JCTB* 65(1):111–124):** `CR=200/5`, `OCv2=5`, `OA W2084949487 c=6`, **`S2 /citations 200 / 5 next=None`** — all pre-2014 + self: `1304.5849`/`IPEC 2013`/`Alg 2017`, `s00233-008-9063-7` (ring theory, 2009), `978-1-4471-5559-1_17` (2013 textbook), `978-3-642-30891-8_19` (Downey–Fellows 2012 *FPT Suspects* survey), and a 2007 average-case thesis.
5. **HAL / HexagonMath (`User-Agent`) / GitHub (quoted + unquoted!) / WRS / `search_web`:**
   - **HAL:** `"chain minor"` → `3` (`tel-00549774` Gustedt 1992 thesis + 2 chemistry FPs); `"1304.5849"` → `0`; `"Gustedt" AND "chain"` → `2` (locks + `tel-00549774`).
   - **HexagonMath:** `1304.5849`, `chain minor`, `Blasiok`, `Gustedt` → all `200 / 0`.
   - **GitHub REST API (quoted + unquoted):** `GH_i`: `1304.5849`=0, `"1304.5849"`=0, `Blasiok Kaminski`=0, `s00453-016-0220-1`=0, `978-3-319-03898-8_8`=0; `GH_r`: `1304.5849`=0, `chain minor poset`=0, `Gustedt chain`=0; `"chain minor" org:the-omega-institute` (`10`, all unrelated matrix/Narayana/Cayley/Bessel FPs), `"chain minor" repo:facebookresearch/atlas-lean` (`21`, all unrelated chain-complex/interval-matrix FPs); broad unquoted `chain minor poset` (`240`) / `"chain minor"` (`409,062`) / `Gustedt chain minor` (`6`) top results all unrelated FPs.
   - **WRS & `search_web` (1992–2026):** `0` resolutions surfaced (all results reference Gustedt's WQO/fixed-$P$ poly-time and Błasiok–Kamiński's FPT theorem).

## Disclosed Residuals for Gate 3
1. `S2` on `10.1007/s00453-016-0220-1` and `10.1007/978-3-319-03898-8_8` returned `429` (covered by `CR=0`/`OCv2=0`/`OA c=1,0` + `S2 ARXIV:1304.5849 2/2` + `.src`-scanned `2505.08308`).
2. `OpenAlex filter=cites:` in `HTTP 429` cooldown until `~2026-12-22T04:40Z`; Gustedt 1995 has `OA c=6` vs `S2 5/5` (`1` unenumerated).
3. Final 6 repo-scoped/compound GitHub search queries (`lefttosolve2/open-math-agents`, `LuminaBench/solved-conjectures`, `derekblair/math-proofs`, `"chain minor" "NP-complete|coNP|Sigma"`, `Blasiok "chain"`) hit unauthenticated `403` rate limit — retry at Gate 3.
4. Paywalled book chapters `978-3-642-30891-8_19` (Downey–Fellows 2012) and `978-1-4471-5559-1_17` (Downey–Fellows 2013) + `Algorithmica 2017` VoR PDF not directly read (note `arXiv:1304.5849v1` leaves L198 open and 2017 `Algorithmica` has `0` post-2017 complexity citers).
5. One `search_web` query (`"World Research State"`) returned empty `GenerateContent` error; retried cleanly (`"chain minor" "World Research State" OR "WRS"` — `0` math hits). `ECCC`/`DBLP` not bypassed.
