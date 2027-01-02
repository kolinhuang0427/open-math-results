# Gate 3 Independent Novelty and Pre-Promotion Check: `eguia-soulignac-dmtcs2015-disimplicial-elim`

- **Checked (UTC):** `2027-01-02T00:29:30Z`
- **Verdict:** **`G3_PASS`** (fresh independent Gate 3 check; zero citers, zero errata, zero duplicates, and zero competing resolutions found for the $\mathrm{NP}$-completeness of recognizing perfect disimplicial elimination digraphs)
- **Target:** `targets/eguia-soulignac-dmtcs2015-disimplicial-elim/`
- **Source:** Martiniano Eguía and Francisco J. Soulignac, *"Disimplicial arcs, transitive vertices, and disimplicial eliminations"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **17**(2):101–118, `2015-09-15` (`doi:10.46298/dmtcs.2131`, `arXiv:1403.1628v1`, `2014-03-07`)
- **OpenAlex credits:** `1` billed query (`filter=cites:W1854104494&include_xpac=true&per-page=200`); `x-ratelimit-remaining: 696` (down from `697` after `0`-credit single-DOI lookups on both `10.46298/dmtcs.2131` and `10.48550/arXiv.1403.1628`)

## 1. Artifact, VoR, License & Local Dedup Verification

- **`verify.py` SHA-256:** `d9fce94d0bfc74fe1288bdff4a04925ebf283cda35335d61516d554cf7498935` (prefix `d9fce94d`, exact match to `TARGET.md` and blind Pass-1 audit).
- **Live VoR PDF:** `https://dmtcs.episciences.org/2131/pdf` (`HTTP 200`, `349,757` B, `18` pp., `56,507` chars, SHA-256 `c952377e545c53c2b05af3d59a3d310c3ca65abaeab5464db98890115195f649` — exact match to `TARGET.md`).
- **License disclosure:** VoR p. 1 footer reads `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Crossref and Episciences landing page list `https://about.hal.science/hal-authorisation-v1`; OpenAlex `W1854104494` records `license: cc-by` (`oa_status: diamond`). Regular *DMTCS* journal article (`0` FPSAC markers).
- **Errata / retractions:** Crossref `update-to: None`, `dmtcs.episciences.org/articles/2131` (`HTTP 200`) has `0` errata, corrigenda, or retraction notices, OpenAlex `is_retracted: False`.
- **Verbatim VoR check:** Section 6, p. 116 (PDF p. 16) verified verbatim (*"So, the recognition of perfect disimplicial elimination remains open."*, including printed `G\V(S)` for `D\V(S)` and Fig. 3 caption).
- **`arXiv:1403.1628v1`:** Sole/latest version (`2014-03-07`, `cs.DM`), merged in OpenAlex into the same work `W1854104494`.
- **Local dedup:** `RESULTS.md` (`0` collisions; distinct entries `gst-1210.7269-star-chordal` and `eguia-dmtcs626-dom-arboricity-bound`), `targets/*/TARGET.md` (`0` collisions; same two distinct targets), `../open-conjectures` (`0`), `watch/snapshots/*.md` (`1` unrelated Soulignac hit: `2612.39929v1` on the Minimum Latency Problem), `hexagonmath/works.json` (`0`), `eulersolve.org` (`0` hits in snapshot; currently serves Project Euler solutions).

## 2. Citation Graph (Fresh Pull, `2015–2027`)

| Source | Count / Status | Notes |
| --- | --- | --- |
| OpenAlex (`W1854104494`, DMTCS + arXiv merged) | `0/0` (`1` billed cr, `rem=696`) | `meta.count=0`, `cited_by_count=0` |
| Crossref (`10.46298/dmtcs.2131`) | `0` | `is-referenced-by-count: 0`, `update-to: None` |
| OpenCitations v2 (`doi:10.46298/dmtcs.2131` & `doi:10.48550/arXiv.1403.1628`) | `0` / `0` | `[]` on both (`arxiv:` prefix returned `400`, queried via `doi:10.48550/...`) |
| Semantic Scholar (`DOI:10.46298/dmtcs.2131`) | `0/0` | `citationCount: 0` (`ARXIV:1403.1628` returned `429`, not bypassed) |
| HAL API (`disimplicial`) | `1` | `hal-01349046v1` (this 2015 paper itself) |
| Zenodo API (`disimplicial`) | `0` | `hits.total: 0` |
| arXiv API (`tools/arxiv_fetch.py`) | `1` / `17` / `4` | `all:disimplicial` = `1403.1628v1` only; all `17/17` `au:Soulignac` and `4/4` `au:Eguia` entries inspected (none follow up on PDED recognition; post-2015 Soulignac papers cover routing/TSP, difference constraints, UCA models, domination, and circular-arc graphs) |

## 3. Web & Thesis Checks (`2015–2027`)

Four web queries checked:
- `"disimplicial"` digraph / `"perfect disimplicial elimination"`
- `"Francisco J. Soulignac"` / `"Soulignac"` (`2015..2027`) `"disimplicial"` or `"elimination"`
- `"Eguía"` / `"Eguia"` (`2015..2027`) `"digraph"`, `"elimination"`, or `"disimplicial"`
- `"disimplicial elimination"` / `"bisimplicial arc"` `"NP-complete"` or `"polynomial"` digraph

Only Eguía–Soulignac (2015) and its `lawcg.mat.br` slide listing appeared; no post-2015 paper, thesis, or preprint resolving PDED recognition surfaced. As noted in `TARGET.md` and Gate 2, Soulignac's 2010 PhD thesis (UBA) and Eguía's 2013 Licentiate thesis (UBA) predate the 2015 paper, and undirected perfect elimination bipartite graph recognition is in $\mathrm{P}$ (Golumbic–Goss 1978, Goh–Rotem 1982, Bomhoff 2011), which does not resolve the directed case (where Fig. 3 breaks greedy elimination).

## 4. Honest Residuals

- **Semantic Scholar `ARXIV:1403.1628`:** Returned `HTTP 429` (not bypassed; `DOI:10.46298/dmtcs.2131` returned `200`, `0/0`).
- **DBLP / zbMATH:** Not queried (known Anubis bot gate on DBLP; self-signed TLS cert on zbMATH recorded in Gate 2).
- **Unfetched minor items:** `lawcg.mat.br` slide deck, pre-2015 UBA theses (predate paper), and any non-citing literature using non-standard terminology.
