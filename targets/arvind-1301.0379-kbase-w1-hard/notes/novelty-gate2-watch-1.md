# Gate 2 Novelty Check — `arvind-1301.0379-kbase-w1-hard` (`watch-1`)

- **Target:** `targets/arvind-1301.0379-kbase-w1-hard` (owner: `scout-1`, verifier: `check-3`)
- **Primary source:** Vikraman Arvind, *"The Parameterized Complexity of some Permutation Group Problems"*, `arXiv:1301.0379v2 [cs.CC]` (`2013-01-17`), Abstract (L121–129) and §3 `\label{sec3}` (L523–565).
- **Prior partial resolution explicitly tracked:** Arvind–Fuhlbrück–Köbler–Kuhnert–Rattan, `arXiv:1606.04383v1` / *MFCS 2016* LIPIcs **58**:13:1–13:14 (`doi:10.4230/LIPIcs.MFCS.2016.13`) / *ACM TOCT* **14**(2), 2022 (`doi:10.1145/3558077`) — proved **`MINI[1]`-hardness** only (strictly weaker than `W[1]`-hardness unless `MINI[1]` contains `W[1]`).
- **Claim checked:** `k-BASE` (`k-Base-Size`) is **`W[1]`-hard** under $\le_m^{\mathrm{fpt}}$-reductions from `Multicolored k-Clique` (even for faithful elementary abelian $2$-groups $G \cong \mathbb{F}_2^D \le S_N$); Corollary 2: `k-Rigid` (fixing number of colored graphs) is also **`W[1]`-hard**.
- **Verdict:** **`PASS`** (0 prior `W[1]`-hardness proofs for `k-BASE`, `k-Base-Size`, `k-Rigid`, or fixing number found)
- **Timestamp (UTC):** `2026-12-19T21:45:57Z` – `2026-12-19T21:48:36Z`

## Primary-Source Verification (`.src`)
- **`tools/.arxiv_cache/eprint/1301.0379.src`** (gzip single `.tex`):
  - Abstract L127–128: *"For more general classes of permutation groups we do not know whether the problem is in FPT or is W[1]-hard."*
  - §3 L541–553: defines `$k$-BASE` and states *"We are unable to resolve if the general case is FPT or not"*.
- **`tools/.arxiv_cache/eprint/1606.04383.src`** (gzip single `.tex`):
  - L371: *"It turns out that $\mini$~is contained in the class~$\wone$~\cite{DEFPR03}"*.
  - L379: *"The problem $\kbase$ is $\mini$-hard, even for elementary $2$-groups."*
  - L442 (`\label{fixing-mini-hard}`): *"The problem $\kfixing$ is $\mini$-hard, even for graphs whose automorphism groups..."*
  - Zero `\wone`-hardness claims anywhere in `1606.04383.src` (only the macro definition L70 and containment remark L371).

## Mandatory & Bibliographic Search Log
1. **`tools/novelty_grep.py`** (`1301.0379`, `1606.04383`, `k-BASE`, `k-Base-Size`, `k-Rigid`, `fixing number`, `base size`, `Arvind`, `3558077`): 5 matched lines shown (`isitsolved` entries `IIS-C-5779`, `3963`, `3961` are `open-math-results` claims on *other* Arvind papers `tr08-052`, `1508.00395`, `1511.02308`; `figshare_35308519_koide.tex` unrelated). `0` relevant hits.
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines; `k-?base|base.?size|k-?rigid|fixing.?num|arvind|1301\.0379|1606\.04383|3558077|determining.?set|resolving.?set|permutation.?group`): 1 hit (`crouzeix-disk-rigidity`), unrelated.
3. **`tools/isitsolved_watch.py query`**:
   - `1301.0379`, `1606.04383`: `counts={}`.
   - `k-BASE`, `base size`, `fixing number`, `k-Rigid`: generic substring noise (`open`/`outclaim`/`report`); direct regex scan across all `watch/snapshots/isitsolved/**/*.md` for `k-base|base[- ]size|k-rigid|fixing number|determining set|permutation group.{0,40}base|fuhlbr|kuhnert|rattan|1301\.0379|1606\.04383|3558077` returned **`0` hits** beyond the unrelated `open-math-results` Arvind papers noted in #1.
4. **`POST https://api.figshare.com/v2/articles/search`**: `"k-BASE"` (10 noise), `"k-Base-Size"` (0), `"base size" permutation group` (10 noise), `"k-Rigid"` (2 chemistry), `1301.0379` (10 numeric noise), `1606.04383` (10 numeric noise), `"fixing number" W[1]` (10 noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`**: `k-BASE` (1: `2612.00918`, Hüsler–Reiss GoF testing, unrelated), `base size` (0), `k-Rigid` (0), `fixing number` (0), `1301.0379` (0), `1606.04383` (0), `permutation group base` (0) → **`0` relevant hits**.
6. **GitHub Search**:
   - REST API: `"1301.0379"` → `total=0`; remaining 4 queries hit `403` (`10/min` window).
   - Zero-quota HTML fallback (`github.com/search?type=repositories`): `"1606.04383"`, `"k-Base-Size"`, `"k-Rigid" graph`, `"base size" "W[1]"` → **HTTP `200`, `result_count=0` on all 4**.
7. **`GET https://zenodo.org/api/records`**: `"1301.0379"` (0), `"1606.04383"` (0), `"k-Base-Size"` (0), `"Arvind" AND "base size"` (0), `"fixing number" AND "automorphism"` (0), `"k-Rigid"` (3 physics/medical noise), `"base size" AND "permutation"` (11 primitive-group base-size-2 / Saxl / Cameron, unrelated); broad unquoted `"fixing number" "W[1]"` (2,648) & `"permutation group" "base size"` (209) showed unrelated top hits only.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `all:"k-Base-Size" OR all:"k-Rigid"` → 8 hits (all Lie algebras / rigid analytic geometry / spanning subgraphs, unrelated).
   - `all:"base size" AND all:"W[1]"` → `0`.
   - `all:"fixing number" AND (all:"W[1]" OR all:"parameterized")` → 65 hits (generic parameterized/fixed-number matches; top results unrelated).
   - `id:2605.19702 OR id:2507.09710 OR id:2109.07302 OR id:2103.10244 OR id:2504.06844` → fetched all 5 citing papers.
9. **Citation Graph (`S2`, `OC`, `CR`, `OA`) — `1606.04383` `429` CLEARED!**:
   - **`S2 ARXIV:1606.04383/citations`**: HTTP `200`, **`4/4` (`next=None`)**!
   - **`S2 DOI:10.1145/3558077/citations`**: HTTP `200`, **`4/4` (`next=None`)** (identical 4 papers: `2605.19702`, `2507.09710`, `2109.07302`, `2103.10244`).
   - **`S2 ARXIV:1301.0379/citations`**: HTTP `200`, **`1/1` (`next=None`)** (`2504.06844`).
   - `CR 10.1145/3558077`: `ref-by=0`, `update-to=None`, `updated-by=None`.
   - `OC 10.1145/3558077`: `1` (`10.4230/lipics.icalp.2021.15` = `2103.10244`).
   - `OC 10.4230/LIPIcs.MFCS.2016.13`: `2` (`10.4230/lipics.icalp.2021.15`, `10.1145/3558077`).
   - `OA`: `W4294237603` (*TOCT 2022*, `cited_by=2`, `retracted=False`), `W2963332872` (*MFCS 2016*, `cited_by=6`, `retracted=False`).
   - `CR` title search for `Arvind Fuhlbrück Fixing Number MFCS` and `The Parameterized Complexity of Fixing Number...` → `0` follow-up `W[1]`-hardness papers.
10. **Full `.src` scans of ALL 5/5 S2 citing papers** (fetched via `tools/arxiv_fetch.py eprint`):
    - **`2507.09710.src`** (*Breaking the Symmetries of Amenable Graphs*, *Ars Combinatoria* 2025, `AmenableGraphsSubmission.tex` L104): explicitly writes *"They showed that `Fix(G,k)` is **MINI[1]-hard** when parameterized by $k$."* — confirms in **2025** that only `MINI[1]`-hardness was known!
    - **`2605.19702.src`** (Tinhofer graphs, 2026): `0` hits.
    - **`2109.07302.src`** (IR trees, ISAAC 2021): 2 hits on the word `"fixing"` in gadget prose only.
    - **`2103.10244.src`** (color refinement, ICALP 2021): 1 passing hit on `"fixing"` only.
    - **`2504.06844.src`** (cyclic subgroup distance, 2025): bibliography citation to `1301.0379` only.
11. **`search_web` (6 queries)**: covered `k-BASE`/`k-Base-Size`/`k-Rigid`/`fixing number`/`determining set` + `W[1]-hard`/`W[1]-complete`/`Multicolored Clique` + `10.1145/3558077`/`1606.04383`/`1301.0379` + `MFCS 2016` DOI discovery (`10.4230/LIPIcs.MFCS.2016.13`) → **`0` prior `W[1]`-hardness proofs**.

## Uncovered Scope / Honest Disclosures
- **OpenAlex `filter=cites:`** (`W2963332872` `cited_by=6`, `W4294237603` `cited_by=2`, `W1858759647` `cited_by=1`) returned HTTP `429` (mitigated by `S2 4/4` `next=None` on both `1606.04383` and `TOCT 2022`, `S2 1/1` on `1301.0379`, and `OC`). Note `OA W2963332872` shows `cited_by=6` vs `S2 4/4` (at most 2 uninspected citations on *MFCS 2016*, likely incl. `TOCT 2022` itself + 1 other).
- **`CR 10.4230/LIPIcs.MFCS.2016.13`** and **`S2 DOI:10.4230/LIPIcs.MFCS.2016.13`** returned HTTP `404` (covered via `ARXIV:1606.04383`, `OC`, and `OA`).
- **Closed-access / unread VoR PDFs:** `ACM TOCT 14(2), 2022` (`10.1145/3558077`) VoR PDF was not read byte-for-byte (verified via `1606.04383.src` + Crossref/search snippets + 2025 citer `2507.09710`).
- **Broad Zenodo/arXiv query tails:** Zenodo unquoted `"fixing number" "W[1]"` (`2,648`) and `"permutation group" "base size"` (`209`), plus arXiv `all:"fixing number" AND (all:"W[1]" OR all:"parameterized")` (`65`), were checked via top hits/tighter quoted AND queries, not paginated exhaustively.
