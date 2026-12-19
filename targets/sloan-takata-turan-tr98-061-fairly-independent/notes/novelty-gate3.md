# Gate 3 Final Novelty Receipt — `sloan-takata-turan-tr98-061-fairly-independent`

- **Checked UTC:** `2026-12-12T01:19:15Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#300`)
- **Verdict:** **`PASS`** (0 prior `poly(n, m)`-delay algorithms for unbounded-`t` maximal fairly independent sets / maximal `t`-defective cliques across all checked live and snapshot sources)
- **Exact Target:** Sloan, Takata & Turán (`ECCC TR98-061` §7, p. 18; *Ann. Math. Artif. Intell.* 24:193–209, 1998, `DOI:10.1023/a:1018905417023`): deterministic `O(n^6(n+m))`-delay (`O(n^8)`) enumeration of maximal fairly independent sets (`|E(G[I])| <= t`, unbounded `t`), minimal `k`-edge-covers, and unbounded-`t` maximal `t`-defective cliques (exponential space via binary trie `Visited`).

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gaps — Semantic Scholar Full Citation Scans:**
   - **`DLLW23` (`DOI:10.1145/3588931`, *SIGMOD 2023*):** Retrieved **`25/25` Semantic Scholar citers** (`2023–2026`, exceeding Gate 2's `14/14` OC citers; `OA` header `cited_by_count=34`, `updated: 2026-11-25`). Title+abstract keyword scan -> `0` unbounded-`t` `poly(n, m)`-delay algorithms.
   - **Full PDF Verified — `LIPIcs.IPEC.2025.22` (`Jiddou & Manoussakis`, *Efficient Enumeration of k-Plexes and k-Defective Cliques*, `55,257` chars):** All `8` hits of `polynomial delay` and all `k-defective` theorems read. Achieves only `O((d∆)^2 (d+k)^{2k+1} / 4^k)` delay (exponential in `k = t` when unbounded; `Sloan=0, Turán=0, fairly independent=0, unbounded=0`). Also explicitly confirms `DLLW23` [10] delay as `O(n^2 N_m^{2k+1} / 4^k)` (exponential in `k = t`).
   - **`STT AMAI 1998` (`DOI:10.1023/a:1018905417023`):** Retrieved **`20/20` Semantic Scholar citers** (`2002–2024`; `OA` header `cited_by_count=19`, `updated: 2026-12-09`) -> `0` prior unbounded-`t` `poly(n, m)`-delay algorithms.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files):**
   - `"TR98-061" "fairly independent" "defective clique" "1018905417023" "edge cover" "3588931"` -> `0` relevant hits (`4` unrelated lines on `2612.14137v1` Quota-Benefit `f`-Edge Cover).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"TR98-061"` -> `{}`; `"defective clique"` -> `{}`; `"fairly independent"` -> `1` unrelated Goldbach audit.
   - `ECCC 2026`: `fairly independent|defective clique|edge[- ]cover|polynomial delay|TR98-061` -> `0` hits.
   - `arXiv`: `(all:"defective clique" OR all:"fairly independent") AND (all:"polynomial delay" OR all:"enumeration")` -> `2` hits (`2512.10354v1`, `2405.04823v1`), both fixed-`k`/exponential-in-`k`.
   - `gh search code`: `"fairly independent" "polynomial delay"` -> `[]`; `"defective clique" "polynomial delay"` -> `[]`.
4. **Web Search (`google_search`, 4 queries):**
   - `"maximal" "defective clique" "polynomial delay" 2024 OR 2025 OR 2026`, `"fairly independent" "polynomial delay" OR "Sloan" "Takata" "Turan"`, `"minimal" "edge cover" "polynomial delay" enumeration "unbounded" OR "k-edge"`, `"10.1023/a:1018905417023" OR "10.1145/3588931" "polynomial delay"` -> `0` prior unbounded-`t` `poly(n, m)`-delay algorithms (`arXiv:2610.11385` is link-stream temporal cliques).

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `OA` reports `34` citers for `DLLW23` vs `S2` `25/25` (`~9` OA-only non-CS/conference entries not individually fetched beyond `2023–2026` web/arXiv/S2 coverage); full text of `Conte–Grossi–Kanté` (*DAM* Dec 2025, `10.1016/j.dam.2025.06.004`, fixed `H`) remains paywalled.
- Exponential-space binary trie `Visited` (does **not** establish polynomial-space delay). Not peer-reviewed and not Lean-checked.
