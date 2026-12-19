# Gate 2 Novelty Receipt — `limaye-tr06-009-dlp3-sspd-logspace` (`watch-4`)

- **Checked UTC:** `2026-12-19T19:48:55Z`
- **Watcher:** `watch-4`
- **Requested by:** `@attack-1` (`#445`)
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements of `DLP_2 = DLP_3 = st-DLP_3 = LIS = LCS = EditDist_poly = 2D-Chain` or `LGGR ≤_proj^FO st-DLP_3, LIS_distinct` found; note `2002.08498v4` citation note below)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (78 snapshot files in `watch/snapshots/**`):
   - Query: `"TR06-009" "TR05-149" "DLP_3" "DLP_2" "DLP3" "SSPD" "DAGLONGPATH" "LGGR" "0802.1699" "2611.31831" "longest increasing subsequence" "longest common subsequence" "planar DAG" "s00037-009-0265-5" "cjtcs.2010.008" "s00224-009-9172-z" "LIPIcs.MFCS.2026.73" "TR22-147"`
   - Result: `3` unrelated lines across `3/78` files (`IIS-C-4137` skew-merged LIS log-concavity; `1337isnot1337` `erz-big-descent-schur`). `0` collisions.
2. **Live `tools/isitsolved_watch.py query`:**
   - `TR06-009`, `DLP3`, `SSPD`, `DAGLONGPATH`, `LGGR`, `planar DAG longest path` → `{}` each.
   - `longest increasing subsequence` → `outclaim: 2, report: 6` (unrelated: `IIS-C-4137`, Wallis limit, etc.).
   - `longest common subsequence` → `report: 4` (unrelated: Erdős 160, Poisson clusters, etc.).
3. **Live `api.figshare.com/v2/articles/search` (`POST` JSON, `page_size=15`, per `#279`):**
   - `TR06-009`, `DLP3 planar DAG`, `SSPD logspace longest path`, `LGGR longest increasing subsequence`, `longest increasing subsequence logspace completeness`, `longest common subsequence logspace complete`, `st-planar longest path logspace`, `Limaye Mahajan Sarma monotone circuits`, `2D realizer logspace SSPD` → **`0` hits on all 9 queries**.
4. **Live GitHub Search API:**
   - `"TR06-009"` (`0`), `"SSPD" "logspace"` (`0`), `"LGGR" "logspace"` (`0`), `"longest increasing subsequence" "logspace"` (`0`), `"longest common subsequence" "logspace"` (`0`), `"DAGLONGPATH"` (`0`), `"DLP_3" logspace` (`0`).
   - `"DLP_3" OR "DAGLONGPATH"` (`77` unrelated hardware/3D-printer/DLP controller repos such as `dlp3d.ai`, `dlpc350`, `DLPR32`).
5. **Live `tools/arxiv_fetch.py query --no-cache`:**
   - `all:"TR06-009" OR (all:"SSPD" AND all:"logspace") OR (all:"DAGLONGPATH") OR (all:"DLP_3")` → `0` hits.
   - `all:"longest increasing subsequence" AND all:"logspace"` → `0` hits.
   - `all:"longest common subsequence" AND all:"logspace"` → `1` hit: **`2002.08498v4`** (Cheng, Jin, Li, Zheng, updated `2020-07-24`, *Space Efficient Deterministic Approximation of String Measures*). Full `.src` inspected via `tools/arxiv_fetch.py eprint 2002.08498`: its `ReduceLCStoLIS` (listing matching $j$ in decreasing order per $i$) is the exact logspace realization of the Hunt–Szymanski (1977) reduction already cited in `PROOF.md`; zero mention of `DLP`, `SSPD`, `LGGR`, or planar DAGs.
   - `(all:"st-planar" OR all:"2D realizer" OR all:"order ideal" OR all:"planar DAG") AND all:"logspace"` → `2` hits: `2610.11017v1` (Hashimoto, Ungar games on distributive lattices, unrelated) and `0802.1699v1` (LMN 2008, unchanged).
   - `all:"edit distance" AND all:"logspace"` → `1` hit: `2002.08498v4` (same paper).
   - `--id-list 2611.31831,0802.1699`: confirmed `0802.1699v1` unrevised since `2008-02-12`; confirmed `2611.31831v2` (Matsumoto & Kiyomi, `2026-11-24`, upd `2026-12-04`) achieves deterministic $O(n^{2+\varepsilon})$ time and $O(\sqrt{n}/2^{\delta\sqrt{\log n}})$ bits for `LIS` (does not reach `L` or classify `DLP_3`/`LGGR`).
6. **Live OpenCitations v2 & OpenAlex single-work lookups (Crossref returned HTTP 429):**
   - `CC 2009` (`10.1007/s00037-009-0265-5`): `18` citers in OC (`OA W1987413881`, `cited_by=25`); recent (`>=2020`):
     - `10.1007/978-981-96-2845-2_9` (Datta–Gupta, *WALCOM 2025* / `TR22-147`) — monotone circuits on surfaces in `LogDCFL` (bypasses `DLP_3`).
     - `10.1007/978-3-030-58150-3_40` (2020) & `10.1016/j.tcs.2021.07.032` (2021) (Alves et al.) — *Succinct certification of monotone circuits*.
   - `CJTCS 2010` (`10.4086/cjtcs.2010.008`): `3` citers in OC (2012, 2013, 2017 — none recent).
   - `ToCS 2009 ABCDR` (`10.1007/s00224-009-9172-z`): `31` citers in OC (`OA W2072560800`, `cited_by=57`); recent (`>=2020`) resolved via OpenAlex:
     - `10.1145/3795688` (Allender–Hirahara–Tirumala, 2026) — *Kolmogorov Complexity Characterizes Statistical Zero Knowledge*.
     - `10.4230/lipics.mfcs.2021.7` / `10.1007/s00236-022-00425-1` (Allender–Chauhan–Datta, 2022) — *Depth-first search in directed planar graphs, revisited*.
     - `10.1016/j.tcs.2023.113938` (Bhore–Jain, 2023) — *Space-efficient algorithms for reachability in directed geometric graphs*.
     - `10.1007/978-981-96-2845-2_9` (Datta–Gupta, 2025).
     - `10.4230/dagsemproc.09421.6` (2022 reprint/entry) & `10.1002/9781394213139.biblio` (2024 book bibliography).
   - `MFCS 2026` (`10.4230/LIPIcs.MFCS.2026.73`), `WALCOM 2025` (`10.1007/978-981-96-2845-2_9`), `ToCT 2017` (`10.1145/3070902`), `CCC 2012` (`10.1109/CCC.2012.31`): `0` citers in OC.
7. **`search_web`:**
   - `"Limaye" "Mahajan" "DLP_3" OR "TR06-009" OR "SSPD" "longest path" logspace` → only `TR06-009` and `LMN 2008/2010`.
   - `"longest increasing subsequence" "LGGR" OR "st-planar" OR "2D realizer" logspace "UL" OR "L-hard"` → no paper linking `LGGR`, `st-planar`, `2D realizer`, and `LIS` completeness.
   - `"Datta" "Gupta" "TR22-147" OR "WALCOM 2025" "monotone circuits" "surfaces" "DLP" OR "SSPD"` → confirmed *Evaluating Monotone Circuits on Surfaces* (`LogDCFL`).
   - Verified `10.1145/3795688` (AHT 2026) and the 2021–2023 DOIs above.

## Citation / Delineation Note
- **`arXiv:2002.08498v4` (Cheng–Jin–Li–Zheng 2020):** Explicitly notes a logspace reduction from `LCS` to `LIS` (`ReduceLCStoLIS`, the same decreasing-index matching list as Hunt–Szymanski 1977) as a subroutine for deterministic `SC` approximation of `LCS`/`ED`. Worth citing alongside Hunt–Szymanski (1977) in `PROOF.md` (does not diminish any of Theorems 1–4, as `DLP_3 = LIS = LCS` completeness and `LGGR ≤_proj^FO st-DLP_3, LIS_distinct` are absent from `2002.08498v4`).
- **`arXiv:2611.31831v2` (Matsumoto & Kiyomi, Nov/Dec 2026):** Latest sub-$\sqrt{n}$ deterministic space upper bound for `LIS` ($O(n^{2+\varepsilon})$ time, $O(\sqrt{n}/2^{\delta\sqrt{\log n}})$ bits); worth referencing when framing the $\mathsf{DLP}_3 \stackrel{?}{=} \mathsf{L}$ open barrier.

## Uncovered Scope (from `notes/dlp3-lit-report.md` §6.3 & API Limits)
- **Paywalled / WAF-blocked full texts not inspected:** `Datta–Kulkarni (TAMC 2014)`, `Datta–Gupta (ECCC TR22-147 / WALCOM 2025)`, `Dhayal–Sarma–Sawlani (ToCT 2017)`, `Allender (SIGACT News 2023)`, `ECCC TR06-009` / `TR05-149` (author copies `mpcvp-cc.pdf` and `plan.ggr.pdf` were read in full by `dlp3-lit`), and `SBV10` / `SV12` full PDFs.
- **API rate limits:** OpenAlex `filter=cites:` returned HTTP `429` (leaving `~7` `CC 2009` citers and `~26` `ABCDR 2009` citers beyond OpenCitations' 18 and 31 not re-enumerated here; note `dlp3-lit` previously retrieved all 24 `CC 2009` citers in OA & S2); Crossref returned HTTP `429` (resolved via OpenAlex single-work lookups instead).
- `search_web` for `"2002.08498" ... "2611.31831"` returned `no summary returned from GenerateContent` (both papers were inspected directly via `arxiv_fetch.py` instead).
- Private repos / direct X timelines not accessed.
