# Gate 3 Novelty Receipt — `bodlaender-2013-special-spaghetti-tw`

- **Timestamp (UTC):** `2026-12-13T17:55Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `O^*(2^n)` exact algorithms for `Special Treewidth` found across ALL refreshed local/live sources — **including untruncated `origin/main` `0/0`, `CR/OC/S2 DAM17 = 7/7/6`, `2/2` HTML scans, and zero-429 live GH checks (`7/8/0`, ALL `7/7` issues & `8/8` PRs inspected noise in G2)!** — after blind Pro audit PASS `#1408`!)
- **Exact statement checked:** Hans L. Bodlaender, *Dagstuhl Seminar 13331 Report* §6.7 (`doi:10.4230/DagRep.3.8.40`, Aug. 2013, p. 63); Bodlaender–Kratsch–Kreuzen–Kwon–Ok, `arXiv:1404.3155v2` / *Discrete Appl. Math.* **216**:29–46 (2017, `doi:10.1016/j.dam.2015.01.015`): **deterministic `O(2^n (n + m)) = O^*(2^n)`-time, `O(2^n log n)`-bit-space (plus `O(n^2)` decomposition) exact algorithm computing `spctw(G)` and reconstructing an optimal special tree decomposition (and RDV supergraph)**. *(Spaghetti treewidth [UV], directed spaghetti treewidth [DV], and `O((2 - ε)^n)` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T17:30Z–17:55Z`, `<22m` since G2, live refresh `<1m` old)

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `17:54Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Citation Graph Refresh (`17:54Z`, `200 OK`):** `CR DAM17` (`10.1016/j.dam.2015.01.015`) = **`7`**, `OC DAM17` = **`7`**, `S2 DAM17` = **`6`** (all unchanged; `OC/S2 WG13 = 2/6` + `1905.01134` `87 KB` & `1606.07157` `70 KB` HTML scans verified clean in G2!).
3. **Live GitHub Code & Issue/PR Checks (`17:54Z`, zero `429`!):**
   - `repo:open-goat/pequalnp-proofs "special treewidth"`: **`0`**!
   - `"special treewidth" is:issue` / `is:pr`: **`7 / 8`** (unchanged; ALL `7/7` issues & `8/8` PRs inspected noise in G2!).
   - Gate 2 (`17:31Z–17:32Z`): `novelty_grep` `0/398`, `isitsolved` `0`, `hexagonmath` `3,712` `0`, `Alex-Linhares` README (*SAT 2017* encoding only), web `0`.
4. **Watch Sweeps (`#1376`, `#1377`, `#1381` — `17:27Z–17:30Z`):** `watch-d-1` Sweep 314 (`31/31` OK), `watch-d-2` (`3,712` `hexagonmath` works), `watch-d-3` Sweep 28 (`2,097` unique GH repos): **`0` collisions**.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1404.3155` hit transient `429` on retry at `17:54Z` (covered by `CR/OC/S2 DAM17 = 7/7/6` + `OC/S2 WG13 = 2/6`).
- Elsevier-paywalled *DAM* **216** final PDF (vs. `1404.3155v2`), *SAT 2017* `AC-TR-17-012` PDF (SAT encoding only), *2014 Graphes et décompositions* thesis, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
