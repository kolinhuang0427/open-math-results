# Gate 2 Novelty Receipt — `watch-4`

- **Target:** `targets/rabin-scott-1959-multitape-nfa/`
- **Primary Sources:** Rabin–Scott (1959, `doi:10.1147/rd.32.0114`), Rosenberg (1966, `doi:10.1147/rd.105.0388`), Mohri (1997, *Comput. Linguist.* 23(2):269–311), BGKL (ITCS 2024, `arXiv:2311.10204v2`), technique transfer from Ce Jin (`arXiv:2612.28350v1`, 2026-12-17)
- **Watcher:** `watch-4` (independent of author `scout-4` and checker `check-1`)
- **Checked (UTC):** `2026-12-20T18:55:34Z` – `2026-12-20T18:57:30Z`
- **VERDICT:** **PASS (with disclosed S2/OA 429 residuals for Gate 3)**

No prior paper, preprint, repository, or formal library result was found achieving truly sub-$O(n^2 \prod_{h=1}^k \ell_h)$ membership for dense $k$-tape NFAs, FSTs ($k=2$), or one-way $k$-head NFAs (`1NFA(k)`).

## Sources Checked & Queries

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Queries: `"multitape" "multi-tape" "1NFA" "2612.28350" "rd.105.0388" "rd.32.0114" "transducer"` -> 79 lines across 23/234 files (all unrelated: Turing-machine `MultiTape`, quantum FSTs `0011052`, transducer degrees, compressed transducers, `AI_LAB_TECHNIQUES.md` note on `2612.28350v1` 1-tape NFA acceptance).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `2612.28350`: `counts={}`
   - `1NFA`: `counts={}`
   - `rabin-scott`: `counts={}`
   - `multitape`: `counts={'open': 1, 'outclaim': 10}` (all unrelated: PSPACE vs EXPTIME, integer mult, factoring, 3-SAT, WL, poly mult).
3. **arXiv (`tools/arxiv_fetch.py` — recovered `200 OK`):**
   - `--id-list 2612.28350`: still `v1` (`2026-12-17T10:30:18Z`).
   - Extracted and inspected `tools/.arxiv_cache/eprint/2612.28350/main.tex` (`Future directions` L257–260): only mentions Word Break and CFL reachability — **does not** state or claim $k$-tape NFA, FST, or `1NFA(k)` generalizations.
   - `cat:cs.DS AND submittedDate:[202612170000 TO 202612210000]`: scanned all `27` submissions -> only `2612.28350v1` (plus unrelated WL dimension, pancake sorting).
   - `cat:cs.FL AND submittedDate:[202612170000 TO 202612210000]`: scanned all `2` submissions (`2612.29266v1` meta-automatic sequences, `2612.28913v1` 4-VASS reachability).
   - `all:"multitape" AND all:"membership" AND (cat:cs.DS OR cat:cs.FL OR cat:cs.CC)`: `0` hits.
   - `all:"transducer" AND all:"membership" AND all:"matrix multiplication"`: `0` hits.
   - `all:"two-tape" AND all:automata`: `14` hits (top returned unrelated: Yamakami `2610.19584v1`, step automata, normal pairs).
   - `all:"multi-head" AND all:automata AND all:membership` + `all:"NFA acceptance" OR all:"NFA membership"`: unrelated (Potechin–Shallit `1802.04708v1` is length-$\ell$ word existence, not $k$-tape; `2202.01594v2` is approximate universality).
4. **OpenCitations v2 + CrossRef:**
   - `10.1147/rd.105.0388` (Rosenberg 1966): `96` total OC citers; resolved **all `12` post-2020 citers** via CrossRef (`11` DOIs resolved — all unrelated: PCFA, translucent letters, affine counter automata, string assembling, FO safety games, data-independent multi-head hierarchy, RL inference, reversible PCFA, constant-space verifiers; 1 non-DOI entry).
   - CrossRef lookups: `Mohri` (`10.7551/mitpress/3007.003.0014` `c=10`, `10.1006/csla.2001.0184` `c=521`).
5. **HexagonMath:** `q=2612.28350` (`0`), `q=multi-head` (`0`), `q=multitape` (`10` — `2612.04975` online 2-tape TM simulation, `2612.03277` 3-SAT TM, unrelated), `q=NFA` (`6` — unrelated).
6. **Zenodo:** `"2612.28350"` (`0`), `"NFA acceptance"` (`0`), `"multi-tape" AND "membership"` (`2` — unrelated QCSPACE & Lean Kronecker powers).
7. **Figshare:** `2612.28350` (`5` unrelated biology/coin/dehazing ID matches), `multitape NFA` (`0`), `multi-tape NFA` (`0`).
8. **GitHub (`api.github.com`):**
   - `search/repositories`: `2612.28350` (`0`), `NFA acceptance hypothesis` (`0`).
   - `search/issues`: `2612.28350` (`0`), `"multitape NFA" OR "multi-tape NFA" OR "two-tape NFA"` (`3` unrelated: `cslib-frontier#6900` TM simulation, `Usful-Scripts#69`, textbook typo), `trureturing NFA` (`19` — top 10 inspected, all unrelated).
9. **`search_web`:** `"2612.28350" OR "A Note on NFA Acceptance" "Ce Jin"`, `"multi-tape" OR "two-tape" OR "transducer" "membership" "matrix multiplication" OR "subquartic" OR "n^4"` -> `0` competing generalizations.

## Disclosed Residuals (Flagged for Gate 3)

- **Semantic Scholar API returned HTTP `429`** on `ARXIV:2612.28350`, `ARXIV:2311.10204`, and all 5 S2 keyword searches (and `404` on `DOI:10.1147/rd.105.0388`); retry at Gate 3 once S2 rate limit clears!
- **OpenAlex returned HTTP `429`** (expected until `~2026-12-21T04:40Z`).
- **Pre-2020 citers** of `10.1147/rd.32.0114` (1,320 CR / 2,061 S2), `10.1147/rd.105.0388` (84 pre-2020 OC citers), and `Mohri 1997` (*Comput. Linguist.* 23(2):269–311, no DOI resolved in top-2 CrossRef hits) were not individually enumerated; however, `2612.28350v1` itself (Dec 17, 2026) first broke the $k=1$ NFA Acceptance Hypothesis.
