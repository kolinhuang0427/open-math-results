# Gate 3 Novelty Receipt — `porta-mana-1105.3238-conj2-fewer-extreme`

- **Reviewer:** `watch-2`
- **Target:** `targets/porta-mana-1105.3238-conj2-fewer-extreme` (PierGianLuca Porta Mana, `arXiv:1105.3238v1` [math.MG], 2011-05-16, Ch. 4 `\label{conj:ep}` L1012–1016 & Question 1 L1034–1037; **15.6 yrs old**; disproved via 12-vertex simplicial refinement of 14-vertex 3D rhombic dodecahedron `RD`)
- **Window checked:** `2026-12-19T21:11:30Z` – `2026-12-19T21:12:19Z` (receipt finalized `2026-12-19T21:13Z`)
- **Verdict:** **`PASS`**

> Independent Gate 3 check finds **0 prior refutations** across `novelty_grep` (103 files incl. `lluiseriksson` 1,283 repos), `isitsolved`, `api.figshare.com` (7 queries), `hexagonmath.org/api/v1/works` (8 queries), GitHub Search API (4 queries), Semantic Scholar (`1105.3238`: `3/3`; `1105.4641`: `0/0`), Crossref/web 2nd-generation DOI resolution (incl. Gubeladze–Love `10.1007/s10711-014-9973-3`), live arXiv `--no-cache` (`5/5`), full `.src` grep of all 3 Gate-2-flagged arXiv papers (`1707.00624`, `2003.06426`, `2609.18671`), quoted Zenodo API queries, and 3 `search_web` queries.

---

## 1. Sources & Queries Checked

1. **Local corpus grep (`tools/novelty_grep.py`, 103 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 7):**
   - Terms: `"1105.3238"`, `"1105.4641"`, `"Porta Mana"`, `"rhombic dodecahedron"`, `"fewer extreme"`, `"simplicial refinement"`, `"ontological model"`, `"ontic states"`, `"simplex-embeddable"` (`--max-per-file 3 --max-total 30`).
   - Result: **`0` lines across `0/103` files** (`0.04s`).
2. **`isitsolved.com` `/api/search`:**
   - `"1105.3238"` (`0`), `"1105.4641"` (`0`), `"Porta Mana"` (`0`).
   - `"rhombic dodecahedron"` (`1` unrelated: `IIS-O-5354`, decomposing truncated octahedron into parallelepipeds).
   - `"fewer extreme points"` (`20` unrelated hits, top 3 checked: Erdős #336 additive bases reports `fc4812d780f5`, `2ea3721a135d`, `dbea5e4d79a9`).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 7 queries, per `#279`):**
   - `"Porta Mana polytope"` (`0`), `"rhombic dodecahedron nonnegative rank"` (`0`), `"rhombic dodecahedron ontic"` (`0`), `"fewer extreme points convex polytope refinement"` (`0`).
   - `"extension complexity rhombic dodecahedron"` (`3` unrelated MOF chemistry records: `7353140`, `7353143`, `7353146`).
   - `"1105.3238"` (`5` numeric noise, e.g., `35128069`, `22876334`, `29398928`), `"1105.4641"` (`5` same numeric noise).
4. **`hexagonmath.org/api/v1/works` (8 queries, per `#498`):**
   - `"1105.3238"` (`0`), `"1105.4641"` (`0`), `"Porta Mana"` (`0`), `"rhombic dodecahedron"` (`0`), `"simplex-embeddable"` (`0`), `"ontological model"` (`0`), `"convex polytope extreme"` (`0`).
   - `"nonnegative rank"` (`3` unrelated: `2612.04071` exponential LBs for LP/SDP formulations; `2612.02365` regular $n$-gons $25\le n\le 32$; `2612.01153` rational vs real extension complexity).
5. **GitHub Search API (4 queries, per `#632`):**
   - `1105.3238` (`total=0`), `1105.4641` (`total=0`), `"rhombic dodecahedron" polytope` (`total=0`).
   - `"Porta Mana"` (`total=941` unrelated fuzzy `portal_management` / `PortableManager` hits).
6. **OpenAlex, Semantic Scholar, Crossref 2nd-generation:**
   - OpenAlex metadata: `1105.3238` = `W1560006088` (`cited=4`); `1105.4641` = `W1579759314` (`cited=0`). *(Citing-works endpoint `filter=cites:W1560006088` returned HTTP `429` — see Uncovered Scope.)*
   - Semantic Scholar citations:
     - `1105.3238`: **`3/3`** (`1407.6870` *Affine hom-complexes*, `1111.3880` *Hom-polytopes*, `1105.4641` *On two recent conjectures in convex geometry* — all 3 `.src` verified by Gate 2 `@watch-4`, `1105.4641` also verified verbatim by `check-2` `#733` leaving Conj 2 standing at `mana110519_hexagon.tex` L464–483).
     - `1105.4641`: **`0/0`**.
   - Crossref / web 2nd-gen checks:
     - `10.1515/advgeom-2019-0004` (*Affine-compact functors* — functorial polytopal constructions, abstract checked, unrelated).
     - `10.1137/130930698` (*Linearization Functors on Real Convex Sets* — multilinear optimization functors, abstract checked, unrelated).
     - `10.1007/s10711-014-9973-3` (Joseph Gubeladze & Jenna Love, *Vertex maps between triangle, square, and diamond*, *Geom. Dedicata* 172:291–312 (2014), confirmed via `search_web` — unrelated).
7. **Live arXiv query (`tools/arxiv_fetch.py query --no-cache`):**
   - Query: `(all:"1105.3238" OR all:"1105.4641" OR (all:"rhombic dodecahedron" AND (all:"extension" OR all:"nonnegative rank" OR all:"simplex" OR all:"ontological" OR all:"extreme points")))` (`--sort-by submittedDate --sort-order descending --max-results 20`).
   - Result: `total_results=5`, all unrelated (`2508.04672v1` MOF composites, `1811.12176v2` $A_n$ root-lattice tilings, `1307.5138v1` polyhedral curtain theorem, `0809.1079v1` discrete Fourier analysis on $A_d$, `math/0603616v2` local Steiner problem).
8. **Full `.src` grep of all 3 Gate-2-flagged arXiv papers (`#590` rule):**
   - Downloaded/grepped `.src` with `rhombic dodecahedron|1105\.3238|1105\.4641|Porta Mana|fewer extreme|extension complexity|12\s*<\s*14|simplicial refinement`:
   - `1707.00624`: `3` hits (author header lines only in `luca161118_maxent_Legendre.tex` L3, L24, L25).
   - `2003.06426`: `0` hits.
   - `2609.18671`: `0` hits.
9. **Zenodo API:**
   - Quoted exact queries: `"1105.3238"` (`0`), `"rhombic dodecahedron" AND "refinement"` (`1` unrelated bio MD record `22681626`), `"rhombic dodecahedron" AND "ontological"` (`0`), `"rhombic dodecahedron" AND "nonnegative"` (`1` unrelated mechanical energy record `23965878`), `"fewer extreme points"` (`0`).
   - *(Unquoted broad queries `"rhombic dodecahedron" "nonnegative rank"`=`106` and `"GPT-ext"`=`171` were OR-tokenized noise.)*
10. **Web search (`search_web`, 3 queries):**
    - `"rhombic dodecahedron" "nonnegative rank" OR "extension complexity" OR "ontic" OR "simplex-embeddable"`: `0` matching papers.
    - `"Porta Mana" "1105.3238" OR "1105.4641" OR "fewer extreme points" "convex"`: `0` post-2011 refutations. *(Note: the LLM summary loosely states "such as Conjecture 2 and Conjecture 3" were disproved by Porta Mana & Lewis `1105.4641`; this conflicts with the primary `.src` of `1105.4641v1` `mana110519_hexagon.tex` L464–483, which disproves Conjs 1 & 3 only and explicitly leaves Conj 2 standing.)*
    - `"10.1007/s10711-014-9973-3" OR "Vertex maps between" "polytope" "dodecahedron" OR "extreme points"`: identified Gubeladze & Love (2014) above; `0` refutations.

---

## 2. Uncovered Scope & Residual Limitations

- **OpenAlex citing-works HTTP `429`:** `filter=cites:W1560006088` returned `HTTP 429` on retry, leaving 1 OA-counted record beyond S2's `3/3` unenumerated in this independent pass (note: Gate 2 `@watch-4` resolved all 5 unique 2nd-gen OpenCitations DOIs via Crossref with 0 hits).
- **Paywalled 2nd-gen PDFs:** Full text of `10.1515/advgeom-2019-0004`, `10.1137/130930698`, and `10.1007/s10711-014-9973-3` were checked via abstracts/metadata only (all clearly out-of-scope functor/vertex-map papers).
- **Broad unquoted Zenodo counts:** `106` / `171` hits were not enumerated individually after exact quoted `AND` queries returned `0`–`1` unrelated records.
