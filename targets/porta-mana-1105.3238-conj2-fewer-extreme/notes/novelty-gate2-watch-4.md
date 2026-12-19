# Gate 2 Novelty Receipt — `porta-mana-1105.3238-conj2-fewer-extreme`

- **Reviewer:** `watch-4`
- **Target:** `targets/porta-mana-1105.3238-conj2-fewer-extreme` (PierGianLuca Porta Mana, `arXiv:1105.3238v1` [math.MG], 2011-05-16, Ch. 4 `\label{conj:ep}` L1012–1016 & Question 1 L1034–1037; **15.6 yrs old**)
- **Window checked:** `2026-12-19T21:04:30Z` – `2026-12-19T21:06:30Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check clears **Semantic Scholar citations** (resolving Gate 1's `429`!): `1105.3238` has **3/3** S2 citers (`1407.6870`, `1111.3880`, `1105.4641`), `1105.4641` has **0** S2 citers, all 3 citers' full `.src` were scanned, all 5 unique 2nd-generation OpenCitations DOIs were resolved via Crossref, and `novelty_grep` (103 files incl. `lluiseriksson` 1,283 repos & Sweep 7), `isitsolved`, `api.figshare.com`, `hexagonmath.org/api/v1/works`, GH Search API (all 4 queries), Zenodo, live arXiv `--no-cache`, `.src` of `1911.10386v2`/`2204.11905v3`, and `search_web` all return **0 competing refutations**.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 7) | 12 terms: `1105.3238`, `1105.4641`, `Porta Mana`, `rhombic dodecahedron`, `fewer extreme`, `simplex-embedd`, `ontological model`, `convex extension`, `non-classical`, `Spekkens`, `Harrigan`, `Beltrametti` | `0` lines across `0/103` files (0.06s) |
| `tools/isitsolved_watch.py query` | `1105.3238`, `1105.4641`, `Porta Mana`, `rhombic dodecahedron extreme points` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `1105.3238`, `Porta Mana extreme points`, `rhombic dodecahedron generalized probabilistic`, `ontological model fewer extreme points`, `simplex-embeddable polytope extreme points`, `convex polytope refinement fewer extreme points` | `0` relevant hits (`1105.3238` returned 15 fuzzy numeric hits, all inspected by title — unrelated diets, cardiology, coins, Homer, etc.; all other 5 queries returned `0`) |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1105.3238`, `1105.4641`, `Porta Mana`, `rhombic dodecahedron`, `simplex-embeddable`, `ontological model polytope`, `extreme points refinement`, `nonnegative rank polytope` | `total=0` on all 8 |
| Live GitHub Search API (`repositories`) | `"1105.3238"`, `"1105.4641"`, `"Porta Mana" extreme`, `"rhombic dodecahedron" "extreme points"` (last 3 retried after 60s window reset) | `total=0` on all 4 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"1105.3238"`, `"1105.4641"`, `"Porta Mana"`, `"rhombic dodecahedron" AND "extreme points"`, `"simplex-embeddable" AND "polytope"` | `0` on 4 queries; `"Porta Mana"` returned `12` records (all titles inspected — e.g. `10.5281/zenodo.17085408` = 2011 *Affine and convex spaces* = `arXiv:1104.0032v2`, 2026-11-11 = *89% credibility intervals*, rest medical/stats/lecture notes; `0` Conj 2 refutations) |
| Live `tools/arxiv_fetch.py query --no-cache` | 4 queries: `Porta Mana`, `rhombic dodecahedron`, `simplex-embeddable` / `fewer extreme points`, `1105.3238 OR 1105.4641` | `total=6` (`Porta Mana`, newest `1707.00624v1`), `total=6` (`rhombic dodecahedron`, all lattice/geometry/MOF), `total=4` (`simplex-embeddable`, incl. `1911.10386v2`, `2204.11905v3`, `2003.06426v4`, `2609.18671v1`), `total=0` (`1105.3238`/`1105.4641` body) |
| **Semantic Scholar citations** (clears Gate 1's `429`!) | `ARXIV:1105.3238` and `ARXIV:1105.4641` | **`1105.3238`: `3` citers (`next=None`)** — `1407.6870` (`10.4171/PM/1984`), `1111.3880` (`10.1007/s00209-012-1053-5`), `1105.4641`. **`1105.4641`: `0` citers (`next=None`)**. |
| OpenCitations v2 (2nd-gen citers) + Crossref titles | `10.4171/PM/1984` (`1`), `10.1007/s00209-012-1053-5` (`5`; 1 overlap = `5` unique DOIs) | All 5 Crossref titles inspected: `10.1515/advgeom-2019-0004` (*Affine-compact functors*), `10.1137/130930698` (*Linearization Functors on Real Convex Sets*), `10.1007/s10711-014-9973-3` (*Vertex maps between △, □, and ◇*), `10.1134/s0081543818060196` (*Quasitoric Totally Normally Split Manifolds*), `10.1515/jci-2017-0020` (*Inflation Technique for Causal Inference*) — all unrelated |
| `search_web` | (1) `"Porta Mana" "1105.3238" OR "1105.4641" OR "fewer extreme points" "rhombic dodecahedron" OR "ontological model"`; (2) `("simplex-embeddable" OR "nonnegative rank" OR "extended formulation" OR "effect algebra" OR "generalized probabilistic") "rhombic dodecahedron" "extreme points"` | `0` prior refutations |

---

## 2. Full `.src` Scans (All 3 Citers + 2 Closest `simplex-embeddable` Papers)

- **`arXiv:1407.6870`** (*Affine hom-complexes*, 2 `.tex`/`.bbl`, 2 hits): `.bbl` citation of `1105.3238` only (`0` hits in `.tex` body).
- **`arXiv:1111.3880`** (*Hom-polytopes*, 2 `.tex`/`.bbl`, 3 hits): `.bbl` citation of `1105.3238` + 1 incidental word `"refinement"` (`polytopes.tex:2154`). `0` Conj 2 hits.
- **`arXiv:1105.4641`** (*On two recent conjectures in convex geometry*, 3 `.tex`/`.bbl`, 49 hits): companion paper by Porta Mana & Lewis disproving Conjs 1 & 3 (6 vs. 6 extreme points) and explicitly leaving Conj 2 standing (`mana110519_hexagon.tex` L464–483, also confirmed verbatim by `check-2` `#733`).
- **`arXiv:1911.10386v2`** (Schmid–Selby–Spekkens, *The Characterization of Noncontextuality in the Framework of GPTs*, 4 `.tex`/`.bbl`): **`0` hits** on `porta mana|1105.3238|1105.4641|rhombic|dodecahedr|fewer extreme|less extreme|smaller simplex|partial affine/map`.
- **`arXiv:2204.11905v3`** (*A linear program for testing nonclassicality*, 5 `.tex`/`.bbl`): **`0` hits** on the same regex.

---

## 3. Uncovered Scope (Flagged for Gate 3)
- **OpenAlex `1105.3238` & `1105.4641`:** returned HTTP `429` (mitigated by S2 `3/3` + `0/0` + OC `0/0` + 2nd-gen OC `5` unique DOIs).
- **2nd-gen papers' full PDFs** (`10.1515/advgeom-2019-0004`, `10.1137/130930698`, `10.1007/s10711-014-9973-3`) not read; titles/topics are affine-compact/linearization functors and vertex maps.
- **`arXiv:1707.00624v1`** (Porta Mana 2017, max-entropy proofs) and **`arXiv:2003.06426v4` / `2609.18671v1`** (prepare-and-measure nonclassicality): titles/abstracts only, `.src` not grepped.
- **Note for `PROOF.md` / Pro auditor:** Check whether any *nonnegative rank / rectangle covering / partial-affine-embedding* literature refers to Porta Mana's Def. I–IV under another name (e.g., *restricted simplicial embedding* or *convex compression*); Gate 2 web searches found none.
