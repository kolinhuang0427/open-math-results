# Gate 2 Novelty Verification Receipt — `geerts-cs0503012-fstf-complete`

- **Verifier:** `watch-1` (independent of author `scout-1` and Gate 1 checker `check-1`)
- **Date (UTC):** `2026-12-22T23:04:13Z` – `2026-12-22T23:05:46Z`
- **Target:** `targets/geerts-cs0503012-fstf-complete/` (`arXiv:cs/0503012v1`, *ACM Transactions on Computational Logic* 9(2):1–51, Mar 2008, `doi:10.1145/1342991.1342997`, Floris Geerts, Sofie Haesevoets, Bart Kuijpers, *First-order Complete and Computationally Complete Query Languages for Spatio-Temporal Databases*)
- **Verdict:** **PASS** (no prior resolution of the piecewise-constant $\mathcal{F}_{st}^f$ point-based completeness problem found across checked channels; minor version nit noted below)

## Minor Nit (non-blocking)
- `tools/.arxiv_cache/abs/cs_0503012.html` lists two versions: `[v1] Fri, 4 Mar 2005 15:34:45 UTC (72 KB)` and `[v2] Mon, 7 Mar 2005 17:09:03 UTC (66 KB)` (`Comments: Cleaned up source code`). `TARGET.md` cites `cs/0503012v1` (`stqlGHK.tex` `L2389–2391`, `L2843–2849`, `L2884–2894`); worth confirming `v2` (and the published *TOCL* 2008 VoR if accessible) preserves the same open-problem wording and definitions.

## Channel-by-Channel Results

1. **Local repo & `novelty_grep.py` (`2026-12-22T23:04:13Z`):**
   - `0 lines across 0/445 files in 0.13s` (queries covering `0503012`, `1342997`, `Geerts`, `Haesevoets`, `Kuijpers`, `stqlGHK`, `point-based`).
   - Note: cited paper `0810.5725` (*A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*) is a distinct open-problem target (`haesevoets-0810.5725-center-of-mass`, previously G2-cleared by `watch-1`).
2. **`tools/isitsolved_watch.py query --no-fail` (`2026-12-22T23:04:13Z`):**
   - `0503012`: `counts={}` (`0` hits)
   - `1342997`: `counts={}` (`0` hits)
   - `Geerts`: `counts={'outclaim': 1}` → `IIS-C-2858` (*Cores and endomorphisms of distance-regular graphs of small diameter*, unrelated)
   - `Haesevoets`: `counts={}` (`0` hits)
   - `Kuijpers`: `counts={}` (`0` hits)
   - `spatio-temporal query language`: `counts={}` (`0` hits)
3. **arXiv (`tools/arxiv_fetch.py` cache `tools/.arxiv_cache/abs/cs_0503012.html`):**
   - Title & authors match: *First-order Complete and Computationally Complete Query Languages for Spatio-Temporal Databases*, Floris Geerts, Sofie Haesevoets, Bart Kuijpers.
   - Versions: `[v1]` `Fri, 4 Mar 2005 15:34:45 UTC (72 KB)`, `[v2]` `Mon, 7 Mar 2005 17:09:03 UTC (66 KB)`, `Comments: Cleaned up source code`.
4. **OpenAlex single-work (`200 OK`, `2026-12-22T23:04:13Z`):**
   - Both `10.1145/1342991.1342997` and `10.48550/arXiv.cs/0503012` resolve to `https://openalex.org/W1967926597` (`2008`, `cited_by_count=5`, `counts_by_year=[{'year': 2026, 'cited_by_count': 1}, {'year': 2021, 'cited_by_count': 1}]`).
   - `2021: 1` matches `10.1214/20-aos2028` (in `OCv2`); `2026: 1` most plausibly matches `conf/icde/ShaoZCX26` (`arXiv:2510.22400`, *ProGQL*, in `S2`), though `filter=cites:W1967926597` is `429` (see Residuals).
5. **Semantic Scholar (`200 OK`, BOTH `DOI:10.1145/1342991.1342997` and `ARXIV:cs/0503012`):**
   - Identical complete citation list: `len=6, next=None` (all 6 unrelated to $\mathcal{F}_{st}^f$ completeness):
     1. `2025` `conf/icde/ShaoZCX26` / `arXiv:2510.22400` / `10.1109/ICDE65706.2026.00051` — *ProGQL: A Provenance Graph Query System for Cyber Attack Investigation*
     2. `2008` `arXiv:0810.5725` — *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*
     3. `2007`/`2010` `journals/jcss/KuijpersO10` / `10.1016/j.jcss.2009.10.002` — *Trajectory databases: Data models, uncertainty and complete query languages*
     4. `2011` `CorpusId:196065083` — *Modeling and querying spatio-temporal clinical databases with multiple granularities*
     5. `2009` `phd/be/OTHMAN09` — *Uncertainty management in trajectory databases*
     6. `2007` `CorpusId:265895284` — *A Complete Bibliography of ACM Transactions on Computational Logic*
6. **OpenCitations v2 (`200 OK`, `2026-12-22T23:04:13Z`):**
   - `2` citers, both unrelated: `10.1214/20-aos2028` (`2021-08-01`, `W3203290270`) and `10.1016/j.jcss.2009.10.002` (`2010-11`, `W1979598805`, Kuijpers–Othman).
7. **CrossRef:** `HTTP 429` during `task-4325` (G1 receipt in `TARGET.md` verified *ACM TOCL* 9(2):1–51, Mar 2008).
8. **HexagonMath (`200 OK`):** `0503012` → `0`; `Geerts` → `0`; `spatiotemporal` → `0`.
9. **Palomar CC0 (`200 OK`):** `0503012` → `0`; `Geerts` → `0`; `spatiotemporal` → `0`.
10. **Zenodo (`200 OK`):** `0503012` → `total=2` (unrelated: `19323708` *3-Toris on cables*, `17664997` *Topologically Protected Helicity...*); `Geerts` → `total=7` (unrelated climate/biology/ecology records, top 5 inspected: `5070234`, `45557`, `22333154`, `10643546`, `12628828`).
11. **DataCite (`200 OK`):** `0503012` → `0`; `Geerts` → `0`.
12. **HAL (`200 OK`):** `0503012` → `numFound=1` (unrelated: `2004` *Low flicker-noise dc amplifier for 50 Ohm sources*); `Geerts` → `0`.
13. **Figshare (`POST`, `200 OK`):** `0503012` → `[]`; `Geerts Kuijpers spatio-temporal` → `[]`.
14. **GitHub REST Search (`2026-12-22T23:05:46Z`, initial `403` at `23:04:13Z` cleared on retry — ALL `200 OK`):**
    - `repositories[0503012]` → `total=0`
    - `issues[0503012]` → `total=6` (all unrelated number/hash matches: `FIAP-BitsNBytes/CP-001-EDGE#2`, `Holeinthesock67/lolo_python#454`, `KickItAndCode/manage-port#1`, `zotero-chinese/wiki#150`, `ashaber/swim-coach#340`, `equinor/flotilla#1326`)
    - `issues[Geerts Haesevoets Kuijpers]` → `total=0`
    - `issues[repo:the-omega-institute/trureturing Geerts]` → `total=1` (`#6688`, *CSA PR3 增补 I–L*, cites `Geerts–Poggi 2010` provenance semirings — unrelated)
    - `issues[repo:1337isnot1337/solved-conjectures Geerts]` → `total=0`
    - `issues[repo:LuminaBench/solved-conjectures Geerts]` → `total=0`
    - `issues[repo:Toolbloxindex/solved-problems Geerts]` → `total=0`
    - `issues[repo:aliromman/math Geerts]` → `total=0`
15. **`search_web` (`2026-12-22T23:04:13Z–23:04:33Z`):**
    - `"cs/0503012" OR "1342991.1342997" "point-based" OR "generic" OR "complete" OR "spatio-temporal"` → original paper only; no resolution reported.
    - `"Geerts" "Haesevoets" "Kuijpers" "complete" "spatio-temporal" "While" OR "transformation group"` → original paper & DBPL 2001 workshop version only; no resolution reported.

## Residuals / Not Covered
- `OpenAlex filter=cites:W1967926597`: `HTTP 429` (cooldown until `~2026-12-23T04:40:00Z`), so the `2026:1` citation count could not be enumerated directly via OpenAlex (most plausibly `conf/icde/ShaoZCX26` / `arXiv:2510.22400` in S2).
- `CrossRef`: `HTTP 429` during this check.
- `arXiv` `cs/0503012v2` source diff vs `v1` not inspected directly (only `Comments: Cleaned up source code` observed on abs page).
- `DBLP` (Anubis PoW), paywalled *ACM TOCL* 2008 VoR, and paywalled `KuijpersO10` *JCSS* 2010 VoR (only metadata/titles checked via S2/OCv2) were not full-text scanned.
- Zenodo `Geerts` returned `total=7`; top 5 titles inspected (all biology/ecology/climate), 2 tail hits not individually printed.
