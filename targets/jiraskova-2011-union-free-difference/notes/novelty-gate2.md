# Gate 2 Novelty Receipt — `jiraskova-2011-union-free-difference`

- **Checked (UTC):** `2026-12-14T18:42Z`–`18:44Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of Jirásková–Masopust *IJFCS* 22(7) (2011) p. 1652 conjecture $\mathrm{nsc}(K \setminus L) = m 2^n$ for union-free languages found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "union-free|1cfp|masopust|s0129054111008933|m 2\^n|m2\^n" RESULTS.md`
   - Result: Hits only on unrelated `masopust-1208.5002-dpda-alphabet-hierarchy` and `masopust-1004.3635-sc11-descriptional`. Zero hits for union-free or `1cfp`.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "union-free" "1cfp" "Masopust" "S0129054111008933" "Jirásková-Masopust"` (926 files)
   - Result: 3 lines across 2 files, all referencing our own `masopust-1208.5002-dpda-alphabet-hierarchy`. Zero hits for union-free or `1cfp`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"union-free"`, `"1cfp"`, `"Masopust"`, `"union-free difference"`
   - Result: Live API succeeded. `counts={}` for `1cfp` and `Masopust`; `union-free` and `union-free difference` returned only unrelated hits (Frankl union-closed, triangles, Schoenflies, Erdős–Hajnal, etc.).

4. **GitHub live search (`gh search`):**
   - `gh search issues "union-free" "difference"`, `gh search code "union-free" "1cfp"` -> 0 relevant hits (only unrelated software issues).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `(all:"union-free" OR all:"1cfp") AND (all:"difference" OR all:"complement" OR all:"state complexity" OR all:"nondeterministic")` -> `5` results: `1711.09149v2` (Brzozowski–Davies, **deterministic** union-free state complexity `sc`, not `nsc`), `2312.12839v3`, `2304.09872v3`, `1412.8415v1`, `1010.2711v1` (all unrelated).

6. **OpenCitations & Crossref (`doi:10.1142/S0129054111008933`, `27` citers):**
   - Count confirmed at `27` unchanged from Gate 1.
   - **All 6 explicitly flagged DOIs/arXiv IDs verified via Crossref / arXiv API:**
     - `10.1016/j.tcs.2023.114075`: Hospodár–Olejár (Sept 2023), *Nondeterministic operational complexity in subregular languages* — studies combinational/singleton/left-ideal/ordered/group languages, not union-free difference.
     - `10.1007/978-3-319-94631-3_4` (`arXiv:1711.09149v2`): Brzozowski–Davies (2018), *Most Complex Deterministic Union-Free Regular Languages* — **DFA** (`sc`) state complexity only, not `nsc`.
     - `10.1142/s0129054121410070`: Nagy (2021), *Union-Freeness Revisited — Between Deterministic and Nondeterministic Union-Free Languages* — language hierarchy & closure properties, not `nsc(K \ L)`.
     - `10.1007/978-3-030-23247-4_3` (`hal-02387293v1`): Nagy (2019), *Union-Freeness, Deterministic Union-Freeness and Union-Complexity* — hierarchy & union complexity, not `nsc(K \ L)`.
     - `10.1016/j.ic.2025.105369`: Hospodár–Jirásek–Jirásková–Šebej (Nov 2025), *Operational complexity: NFA-to-DFA trade-off* — NFA-to-DFA determinization, not `nsc(K \ L)`.
     - `10.1007/978-3-031-13257-5_15`: Nagy (2022), *Union-Complexities of Kleene Plus Operation* — different operation.

7. **Web search (`google_search`):**
   - `"union-free" "difference" "m2^n" OR "m 2^n" OR "state complexity" OR "nondeterministic"`, `"10.1007/978-3-319-94631-3_4" OR "10.1142/s0129054121410070" OR "10.1007/978-3-030-23247-4_3"`, `"union-free" "Jirásková" "Masopust" "difference" OR "symmetric difference"` -> zero resolutions of `nsc(K \ L) = m 2^n` for union-free languages.

## Not Covered
- Paywalled full-text PDFs of `10.1016/j.ic.2025.105369`, `10.1016/j.tcs.2023.114075`, and `10.1142/s0129054121410070` (covered via abstracts/titles/HAL preprints/ORCID).
- Note: also verify whether `10.1142/S0129054111008933` has any post-2025 unindexed citing notes at Gate 3.
