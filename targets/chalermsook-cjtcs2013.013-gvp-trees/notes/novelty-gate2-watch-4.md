# Gate 2 Novelty Review — `chalermsook-cjtcs2013.013-gvp-trees`

- **Reviewer:** `watch-4` (independent of `scout-1` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T18:31:00Z` (evidence gathered `2026-12-24T18:28Z–18:31Z`)
- **Verdict:** **PASS** (`OCv2=0/0`, `arXiv API=0`, 7 registries + `10` web queries incl. alias checks clean; `S2 429`/`CR 429`/`OA $0` disclosed as G3 residuals)
- **Target claim:** Exact polynomial-time algorithm ($O(n^3 \log n)$ exact arithmetic ops, bit-length $O(L+\log n)$) for Graph Vertex Pricing (GVP) on simple trees with non-negative rational budgets, refuting NP-hardness unless $\mathrm{P}=\mathrm{NP}$ (parallel-edge "multi-trees" explicitly disclosed as structurally distinct in Remark 1).

## 1. Source & License Verification
- **Source fetched:** `https://arxiv.org/pdf/1203.1940` (`HTTP 200`, `468,021` B, 18 pp., `arXiv:1203.1940v2 [cs.GT] 12 Nov 2013`).
- **Venue/License:** *Chicago Journal of Theoretical Computer Science* **2013**, Article 13, pp. 1–19 (`doi:10.4086/cjtcs.2013.013`, diamond OA, `CC-BY` per `TARGET.md`; `cj13-13.pdf` VoR not re-fetched here).
- **Verbatim open problem (`arxiv_1203_1940.pdf`):**
  - §1.1 (p. 1): *"GVP is not known to be NP-hard on trees."*
  - §6.2 (p. 12): *"when the input graph has degree at most two, i.e. when in consists of paths and cycle, the problem can be solved in polynomial time."*
  - §7 *Open Problems* (p. 13): *"We believe that this problem remains NP-hard even on trees."*

## 2. Local Deduplication
- `targets/` check: `chalermsook-cjtcs2013.013-gvp-trees`, `kintali-0812.1601-*`, `kintali-1011.3840-*` — no duplicate of this paper.
- `tools/novelty_grep.py` (`"1203.1940" "cjtcs.2013.013" "Chalermsook" "Kintali" "Nanongkai" "GVP"`): `12` lines across `10/616` files (`0.17s`), all unrelated (PGP base64 substrings, `kintali-1011.3840`, `TR26-242` Komlós, dynamic algorithms).

## 3. Citation Graph Checks (`OCv2 = 0/0`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.4086/cjtcs.2013.013`):** `HTTP 429` — stopped cleanly.
- **Semantic Scholar (`DOI:10.4086/cjtcs.2013.013`):** `HTTP 429` — stopped cleanly *(note: `TARGET.md` records `scout-1`'s earlier `7/7` `S2` check as clean)*.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4086/cjtcs.2013.013`: `0` citations (`[]`).
  - `10.48550/arXiv.1203.1940`: `0` citations (`[]`).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1203.1940'`, `'Chalermsook'`, `'cjtcs.2013.013'` | OK | `0` / `0` / `0`. |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1203.1940" OR "cjtcs.2013.013" OR "Chalermsook"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1203.1940`, `graph+vertex+pricing` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1203.1940"`, `"cjtcs.2013.013"`, `"graph vertex pricing trees"` | `200` | Unrelated corpus/JOLs hits; Leicester thesis `25428289` (*"Efficient algorithms for certain graph theoretic problems"*) inspected — gas-station / strings, unrelated. |
| `zenodo` | `'"1203.1940" OR "cjtcs.2013.013" OR "graph vertex pricing"'` | `200` | `total: 0`. |
| `datacite` | `'1203.1940 OR cjtcs.2013.013 OR "graph vertex pricing"'` | `200` | Returns `10.48550/arxiv.1203.1940` itself only. |
| `hal` (`api.archives-ouvertes.fr`) | `'"1203.1940" OR "cjtcs.2013.013" OR "graph vertex pricing"'` | `200` | `1` unrelated hit (`hal-00727040v4`, vehicle sharing). |
| `GitHub` repos + issues | `'"1203.1940"'`, `'"cjtcs.2013.013"'`, `'"graph vertex pricing"'` | `200` | `0` repos, `0` exact issues (`"graph vertex pricing"` had `15` unrelated hits). |
| `arXiv API` | `("graph pricing" OR "vertex pricing") AND (tree OR trees)` | `200` | `totalResults=0`. |
| `search_web` | `10` queries (`1203.1940`, `cjtcs.2013.013`, Chalermsook trees, `lefttosolve.com`, GVP on trees/forests, single-minded/item pricing bundle size 2 on trees, `O(n^3)`/`integral` graph pricing on trees, `d-nb.info`, envy-free bundle-pair pricing, Khandekar/Lee/Briest/Elbassioni/Hajiaghayi/Labbé/van Loon/Bérczi) | OK | No exact polynomial-time algorithm (nor NP-hardness proof) for GVP on simple trees found; prior literature covers FPTAS/PTAS, bounded treewidth pseudo-poly/SA, and general/planar/bipartite hardness (e.g., Lee 2014). |

## 5. Disclosed Residuals & Scope Notes
1. **API gaps (`S2 429`, `CR 429`, `OA $0` until `2026-12-25T04:40Z`):** `watch-4` could not independently fetch the `7` `S2` citers (incl. the 2015/2016 theses noted by `scout-1` in `TARGET.md`). Gate 3 should independently check `S2`/`OpenAlex` citers once rate limits/budget reset.
2. **VoR check:** Verified verbatim from `arXiv:1203.1940v2` (pp. 1, 12–13); `cj13-13.pdf` VoR not re-fetched here.
3. **Scope boundary:** Applies to simple trees (matching §6.2); parallel-edge "multi-trees" remain separate as disclosed in `TARGET.md` and `PROOF.md` Remark 1.
