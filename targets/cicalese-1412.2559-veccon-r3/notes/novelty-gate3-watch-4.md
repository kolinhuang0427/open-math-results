# Gate 3 Final Novelty Receipt — `watch-4`

- **Target:** `targets/cicalese-1412.2559-veccon-r3/`
- **Primary Source:** Cicalese, Milanič, Rizzi, *"On the complexity of the vector connectivity problem"*, `arXiv:1412.2559v1` / *Theor. Comput. Sci.* **591** (2015):60–71 (`doi:10.1016/j.tcs.2015.04.032`), §5 Question 4 (L951–952): complexity of `VecCon` when $R(V(G)) = 3$
- **Watcher:** `watch-4` (fresh vs author `scout-3`, checker `check-2`, Gate 2 `watch-2`, and auditor `audit-2`)
- **Checked (UTC):** `2026-12-20T19:10:16Z` – `2026-12-20T19:11:55Z`
- **VERDICT:** **PASS (0 prior settlements found; residuals disclosed below)**

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1412.2559" "1410.8819" "veccon" "vector connectivity" "tcs.2015.04.032" "net.21545" "s00453-016-0231-y"` -> `0 lines across 0/236 files`.
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `1412.2559`: `counts={}`
   - `1410.8819`: `counts={}`
   - `veccon`: `counts={}`
   - `vector connectivity`: `counts={'open': 10, 'outclaim': 7, 'report': 61}` (top 20 returned all unrelated: vector fields, 3-flow, zero-forcing, matroids, projective geometry).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - `--id-list 1412.2559,1410.8819`: `1412.2559` still `v1` (`2014-12-08`); `1410.8819` still `v2` (`2015-06-23`).
   - `all:"vector connectivity"` (`total=64`, top 15 inspected): unrelated ML/neuroscience/physics papers.
   - `all:"VecCon" OR all:"hitting 2-cuts" OR all:"k-linked hitting"`: `1` hit (`1412.2559v1`).
4. **Semantic Scholar (recovered `200 OK`!):**
   - `CMR15` (`10.1016/j.tcs.2015.04.032`): `4/4` citers retrieved (`KS17` `1410.8819`, Sorge 2017 thesis `10.14279/depositonce-5635`, 2x 2014 workshop abstract entries `CorpusId:18208702` / `267899389`).
   - `BHHM14` (`10.1002/net.21545`): `5/5` citers retrieved (`CMR15`, `KS17`, Sorge 2017 thesis, 2x 2014 workshop entries).
   - `KS17` (`10.1007/s00453-016-0231-y`): `3/3` citers retrieved (`Lokshtanov–Panolan–Zehavi` SODA 2022 representative weight functions, `CMR15`, Sorge 2017 thesis).
   - `KS15_IPEC` (`10.4230/LIPIcs.IPEC.2015.377`): HTTP `404` on S2.
5. **CrossRef & OpenCitations v2:**
   - `CMR15`: CR `1`, OC `1` (`10.4230/lipics.ipec.2015.377`).
   - `BHHM14`: CR `2`, OC `2` (`CMR15`, `KS15_IPEC`).
   - `KS17`: CR `0`, OC `1` (`CMR15`).
   - `KS15_IPEC`: CR `404`, OC `1` (`CMR15`).
6. **OpenAlex:** HTTP `429` (still rate-limited until `~2026-12-21T04:40Z`).
7. **HexagonMath / Zenodo / Figshare / GitHub:**
   - HexagonMath: `vector connectivity` (`0`), `VecCon` (`0`), `1412.2559` (`0`).
   - Zenodo: `"vector connectivity"` (`0`), `"VecCon"` (`0`), `"1412.2559"` (`0`).
   - Figshare: `VecCon` (`0`), `vector connectivity graphs` (`5` unrelated), `1412.2559` (`5` unrelated ID hits).
   - GitHub repos: `"vector connectivity" graph` (`0`), `1412.2559` (`0`), `VecCon` (`3` unrelated: `shuo-git/VecConstNMT`, `Arfa-hali/vecconsultants`, `mypublidigital/veccon-copiloto`).
   - GitHub issues: `1412.2559` (`0`), `"vector connectivity"` (`2215`, top 5 unrelated neuroimaging/electrical/vectorizer), `VecCon` (`153`, top 5 unrelated `vecCons`/Lean/symplectic).
8. **`search_web` (4 queries incl. synonym shifts):**
   - `"vector connectivity" OR "VecCon" "maximum requirement" OR "R(V(G)) = 3" OR "r(v) <= 3" OR "d = 3" 2015..2026`
   - `"Cicalese" "Milanič" "Rizzi" "vector connectivity" OR "Kratsch" "Sorge" "vector connectivity" thesis OR paper`
   - `"hitting 2-cuts" OR "minimum cut-hitting set" OR "vector 3-connectivity" OR "Vector 3-Connectivity"`
   - `"Manuel Sorge" "Vector Connectivity" dissertation OR thesis OR "SPQR"`
   - Checked DepositOnce landing page `doi:10.14279/depositonce-5635` (Sorge 2017 thesis abstract confirms only randomized FPT in $k$, no poly kernel in $k+d$, and vertex-linear kernel for constant $d$).
   - **0** papers, preprints, or repos settle `VecCon` with $R(V(G)) = 3$.

## Disclosed Residuals / Not Covered

- **OpenAlex HTTP `429`** (until `~2026-12-21T04:40Z`): 2 unenumerated `BHHM14` and 1 unenumerated `KS15` OpenAlex-only citers (note `4/4` CMR15 and `3/3` KS17 S2 citers were fully retrieved and matched).
- **Unread full-text PDFs:** *TCS* **591** (2015) VoR (`10.1016/j.tcs.2015.04.032`, paywalled), *Algorithmica* (2017) VoR (`10.1007/s00453-016-0231-y`, paywalled), Sorge (2017) full thesis PDF (`doi:10.14279/depositonce-5635`, abstract verified), and 2014 workshop abstract entries (`CorpusId:18208702` / `267899389`).
- `KS15_IPEC` (`10.4230/LIPIcs.IPEC.2015.377`) returned `404` on CrossRef and S2 (`OC` returned 1 citer: `CMR15`).
