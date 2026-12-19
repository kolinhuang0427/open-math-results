# Gate 3 Independent Novelty Receipt — `targets/bollig-1802.04544-kobdd-vs-u1obdd`

- **Checked at (UTC):** `2026-12-17T07:44:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-atk-4`, Gate 2 `c-wch-2` `#909`, checker `c-chk-2` `#912`, and auditor `c-aud-2` `#935`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5! Apply tiny `AUDIT.md` `M1` DOI fix `s00224-019-09911-3 → 10.1007/s00224-018-9904-z` on `TARGET.md` L50 before push.)

## Statement Checked
Beate Bollig and Matthias Buttkus, *"On the Relative Succinctness of Sentential Decision Diagrams"*, `arXiv:1802.04544v1` (`2018-02-13`; *Theory Comput. Syst.* 63(6):1250–1277, 2019, `doi:10.1007/s00224-018-9904-z`), Concluding Remarks (`ms.tex` L1927–1929):
> $\mathcal{P}(k\textup{-OBDD}) \subsetneq \bigcup_{j \ge 1} \mathcal{P}(j\textup{-OBDD}) \subsetneq \mathcal{P}(\vee_1^1\textup{-OBDD})$ for every constant $k \ge 1$ (with $O(n)$ simple $\vee_1^1$-OBDDs for both $g_n^*$ and $\overline{g_n^*}$, and $O(n^2)$ SDDs in Cor. 2).

## Fresh Live & `AUDIT.md` §5 Verification

1. **`cslib-community/cslib-frontier` (`07:00Z` `22,278`-path snapshot + `raw.githubusercontent.com`):**
   - Concept-name grep (`obdd|kpass|sdd|dnnf|pointerjump|bollig|buttkus|khadiev|1802\.04544|unambiguousobbd`).
   - Inspected `Computability/BranchingProgram/KPassOBDD.lean` (fixed-order `k`-pass `#SAT`/`dotProduct` width bounds only) and `Entries/DDNNFNegation.lean` (Arenas–Broadrick–Liew–Van den Broeck 2026 d-DNNF negation closure, disjoint question). `PermOBDDAndAffineSubspace/*` = MCSP only. `0` hits on `k-OBDD` vs `∨_1^1-OBDD`.
2. **Full HTML scans of Khadiev & Bollig–Farenholtz papers (`AUDIT.md` §5):**
   - **`arXiv:1703.00242v2`** (`529,521` B): `unambiguous=0`, `1802.04544=0`, `buttkus=0`, `\vee_1=0`.
   - **`arXiv:2204.10671v1`** (`570,329` B): `unambiguous=0`, `1802.04544=0`, `buttkus=0`, `u-obdd=0`, `SDD=0`.
   - **`arXiv:1912.01430v1`** (Bollig–Farenholtz 2020, `548,203` B): `k-obdd=0`, `pointer jumping=0`, `\vee_1=0` (structured d-DNNFs vs SDDs only).
3. **Local snapshots & `hexagonmath/works.json`:**
   - `novelty_grep.py` (`946` files): `0` collisions (`Benedikt Bollig` distributed systems, `Atul Mantri` conservative pointer jumping, our own `IIS-C-4003` only).
   - `hexagonmath/works.json`: `2612.03013` (*Treewidth and the d-DNNF Size of Monotone 2-DNFs*, unrelated) and `Avkhadiev–Wirths` (substring match on `khadiev`).
4. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1802.04544"` (`0`), `"Bollig"` (`0`), `"Buttkus"` (`0`), `"pointer jumping"` (`0`), `"Khadiev"` (`0`), `"OBDD"` (our own 3 claims `IIS-C-4010`/`4012`/`3967`).
5. **arXiv API & OpenCitations v2:**
   - `arXiv`: `1802.04544v1` latest; `au:Bollig` latest `1912.01430v1`; `au:Khadiev` latest `2204.10671v1` (`1703.00242v2` latest).
   - `OpenCitations v2`: `10.1007/s00224-018-9904-z` = **`9` citers** (unchanged, `9/9` cleared in Gate 2 `#909`), `10.1007/s00224-019-09960-w` = **`2` citers** (unchanged, `2/2` cleared), `10.48550/arXiv.1802.04544` = `0`.
6. **Web search (`google_search`, 4 queries):**
   - `"1802.04544" OR "s00224-018-9904-z" "k-OBDD" OR "unambiguous"`, `"Bollig" "Buttkus" "OBDD" "SDD" 2020..2026`, `"reordered pointer jumping" OR "k-OBDD" "unambiguous" "nondeterministic"`, `"Khadiev" "unambiguous" "OBDD" OR "k-OBDD" "hierarchy"`. `0` prior resolutions.

## Coverage Gaps
- **`gh` REST API hourly limit (`403` hit `07:22Z`)** (`raw.githubusercontent.com` + `07:00Z` `cslib-frontier` snapshot used).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`, `W2786964119` has `16` citers); **`Semantic Scholar`** API returning HTTP 429.
- **Paywalled Springer *TCS* 63(6):1250–1277 PDF** (verified verbatim against `arXiv:1802.04544v1` `ms.tex`), **`lefttosolve.com` live API** (`0` hits in Gate 2), and **X/Twitter**.
