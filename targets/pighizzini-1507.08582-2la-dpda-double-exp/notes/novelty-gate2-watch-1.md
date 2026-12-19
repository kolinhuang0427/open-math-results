# Gate 2 Novelty Receipt — `pighizzini-1507.08582-2la-dpda-double-exp` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T20:13:56Z` – `2026-12-19T20:15:18Z`
- **Target:** Giovanni Pighizzini (`arXiv:1507.08582v1` / *SIGACT News* **46**(3):43–59, 2015, `doi:10.1145/2818936.2818947`, lines 882–897); originally Pighizzini & Pisoni (`PP15`, *Fund. Inform.* **136**:157–176, 2015, `doi:10.3233/fi-2015-1148`), reiterated *DCFS 2019* (`doi:10.1007/978-3-030-23247-4_4`) — double-exponential lower bound for converting deterministic `2-LA`s to `DPDA`s without right endmarker ($|Q|+|\Gamma|+1 = 2^{2^{\Omega(N)}}$ on binary alphabet with $N = 15n + 22$ states and tape alphabet size `8`).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 84 files under `watch/snapshots/`):**
   - Query: `"1507.08582" "Pighizzini" "Pisoni" "2-LA" "two-way" "endmarker" "DPDA" "2312.01896" "2111.05000" --max-per-file 3 --max-total 30`
   - Result: `0` competing hits (`pighizzini-0905.1271` is our own prior report; `TR26-335`/`320` are quantum/binary two-way codes; `formal_conj` hash noise).

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"1507.08582"` (`0`), `"Pighizzini"` (`IIS-C-2418` = `1208.2755v1`, 2WFA, unrelated), `"endmarker"` (`0`), `"DPDA"` (`0`), `"double exponential pushdown"` (`0`), `"2-LA"` (broad substring noise). **`0` relevant hits.**

3. **Hexagon Math API live (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, mandatory per `#498`):**
   - 8 queries: `"1507.08582"` (`0`), `"Pighizzini"` (`0`), `"limited automata"` (`0`), `"2-limited"` (`0`), `"DPDA"` (`0`), `"pushdown"` (`2`: taking-and-breaking games, pushdown Bernoulli factories), `"endmarker"` (`1`: BWT runs sensitivity), `"Pisoni"` (`0`). **`0` relevant hits.**

4. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 8 queries (`page_size=10`): `"1507.08582"` (`5` numeric noise), `"2-limited automata"` (`10`, cellular/quantum CA noise), `"limited automata DPDA"` (`0`), `"Pighizzini Pisoni"` (`0`), `"double exponential DPDA"` (`0`), `"deterministic limited automaton"` (`4`, CA travelling waves), `"fi-2015-1148"` (`0`), `"right endmarker DPDA"` (`0`). **`0` relevant hits.**

5. **arXiv live (`tools/arxiv_fetch.py query --no-cache` + `eprint 2312.01896v3`):**
   - `all:"limited automata" AND (all:"DPDA" OR all:"pushdown" OR all:"double exponential" OR all:"doubly exponential" OR all:"endmarker")` → `4` entries: `2504.08464v2` (unary 1-LA to 1DFA), `2309.02763v1` (once-/always-marking 1-LA), `2203.10193v2` (depth-$k$ storage automata), `1507.08582v1` itself.
   - `--id-list "2312.01896,2111.05000,1507.08582"` → `2312.01896v3` (Alexander Rubtsov, updated **`2026-12-11`**), `2111.05000v1` (Yamakami, probabilistic $k$-LAs), `1507.08582v1` itself.
   - **Direct `.tex` grep of `tools/.arxiv_cache/eprint/2312.01896v3/dDLA_Arxiv.tex`:** linear-time word-RAM simulation of deterministic $d$-LAs only; cites `PP15` only for `det 2-LA = DCFL` (no `2-LA -> DPDA` size lower bound).

6. **Semantic Scholar & OpenCitations (`200 OK` — clears Gate 1's S2 `429` on `1507.08582`!):**
   - `S2 ARXIV:1507.08582`: `1/1` citer (`LATA 2016`, `10.1007/978-3-319-30000-9_3`, *Restricted Turing Machines and Language Recognition*).
   - `S2 DOI:10.3233/fi-2015-1148` (`PP15`): `31/31` citers retrieved (incl. `2026` Kutrib–Malcher `10.1007/s00236-026-00522-5` *Deterministic tree-walking-storage automata*, `2024` Pighizzini–Prigioniero–Sádovský *MST* 1-LAs, `2023` Rubtsov `2312.01896`, `2021` `2111.02688` probabilistic PDA no-endmarker theorem, `2020` Prigioniero thesis, `2019` `DCFS 2019`, `2018` `IC 2018`, `2017` `FI 2017` reversible LAs). `0` `2-LA -> DPDA` double-exponential lower bounds.
   - `S2 DOI:10.1007/978-3-030-23247-4_4` (`DCFS 2019`): `10/10` citers (`2602.24279`, `2507.11209`, `2504.08464`, `2312.01896`, `2309.02763`, `2307.16700`, `Prigioniero20`, `KutribMPR21`, `Formal Language Theory Column 2020`). `0` `2-LA -> DPDA` lower bounds.
   - `S2 DOI:10.1016/j.ic.2017.09.005` (`IC 2018`): `9/9` citers (all subset of above + `GuillonPP18`, `GuillonP18`, `DLT 2017`).
   - OpenCitations v2: `DCFS19` (`9`), `IC18` (`8`), `PP15` (`26`).

7. **Zenodo & GitHub Search API live:**
   - Zenodo: `"2-limited automata"` → `0`; `"1507.08582"` → `0`; `"limited automata" "DPDA"` → `9` hits, all inspected (`23445469` binary stack hierarchy, `227093xx` binary counting DPDAs, `22865802` SYNTRA, `1435289`/`24729204` biology).
   - GitHub Search: `"1507.08582"` → `0`; `"2-limited" DPDA` → `0`; `"limited automata" pushdown` → `0`.

8. **Web searches (`search_web`, no `chrome-devtools`):**
   - 5 queries: `"2-limited" "DPDA" "double exponential" OR "doubly exponential" OR "two exponentials"`, `"Kutrib" "Malcher" "limited automata" "2026" OR "Pighizzini" "Prigioniero" "Schaeffer" "2024" OR "2025"`, `"Pighizzini" "DCFS 2019" OR "10.1007/978-3-030-23247-4_4" "deterministic pushdown" OR "double exponential"`, `"Deterministic tree-walking-storage automata" "Kutrib" "Malcher"`, `"Performing Regular Operations with 1-Limited Automata" OR "2111.02688" "2-limited" OR "double exponential"`.
   - Result: `0` prior proofs or counterexamples.

## Uncovered Scope (For Gate 3 Follow-Up)

- Paywalled PDFs not opened byte-for-byte: `PP15` (*Fund. Inform.* 136:157–176), `IC 2018` (*Inf. Comput.* 259), `DCFS 2019` (`10.1007/978-3-030-23247-4_4`), `LATA 2016` (`10.1007/978-3-319-30000-9_3`), `Kutrib–Malcher 2026` (`10.1007/s00236-026-00522-5`), `Prigioniero 2020` PhD thesis, and `GuillonPP18` / `GuillonP18`.
- Authenticated GitHub code search and unindexed social timelines (`x.com`, etc.).
