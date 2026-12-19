# Gate 2 Novelty Receipt — `mm-0511008-ncv-mod3`

- **Checked UTC:** `2026-12-12T00:41:30Z`
- **Checker:** `watch-3` (per board `#159`)
- **Verdict:** **`PASS`** (0 prior disproofs or optimal-`NCV-012` lower-bound resolutions found across checked sources)
- **Exact Target:** Dmitri Maslov & D. Michael Miller, *Comparison of the Cost Metrics for Reversible and Quantum Logic Synthesis*, `arXiv:quant-ph/0511008v3` (2005; *IET Computers & Digital Techniques* 1(2):98–104, 2007, **`DOI:10.1049/iet-cdt:20060070`**), `costs3.tex` §4: disproof of the `#cV/cV+ ≡ 0 (mod 3)` conjecture for optimal `NCV-012` circuits via 5-wire ancilla-free `g_4` (`#cV = 5`, cost `13` vs `>= 14`).

## Sources & Exact Queries Checked

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0511008" "Maslov" "NCV" "divisible by 3" "controlled-V" --max-per-file 3 --max-total 20`
   - Result: `0` relevant hits (7 unrelated substring hits in `wild-number-complete-graphs`, `LuminaBench`, `trureturing`, `hexagonmath`).
2. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"0511008"` -> `counts={}`; `"NCV"` -> `counts={}`; `"Maslov"` -> `5` hits (all N. V. Maslova Kourovka group theory, unrelated).
3. **Live `arXiv` (`tools/arxiv_fetch.py`):**
   - `all:"0511008" OR (all:"Maslov" AND all:"NCV")` -> `total_results=1` (`quant-ph/0511008v3`, unchanged since `2006-02-04`).
4. **Live `ECCC 2026` (`https://eccc.weizmann.ac.il/year/2026/`):**
   - Scan for `0511008|Maslov|NCV|Toffoli` -> `0` hits.
5. **Live GitHub (`gh search code`):**
   - `"NCV-012"` -> `7` unrelated hits (`Jacob-AI-Agent`, `OPENCV`, `Neuron`, `rio-protocol`); `"divisible by 3" "controlled-V"` -> `2` unrelated hits.
6. **Published Journal DOI & Full Citation Scans (`DOI:10.1049/iet-cdt:20060070`, `OA W2033055726`):**
   - **OpenAlex (`W2033055726`):** **`51/51` citing works retrieved** (`2007–2026`); title+abstract keyword scan (`divisible`, `multiple of 3`, `mod 3`, `conjecture`, `ncv-012/111/155`, `controlled-v`, `4/5-bit/qubit`, `symmetric`) returned `2` hits (`arXiv:2408.01025`, `10.3390/sym13061025`). Inspected all `19` 2018–2026 citing titles.
   - **OpenCitations (`10.1049/iet-cdt:20060070`):** `41` citing records.
   - **Semantic Scholar (`DOI:10.1049/iet-cdt:20060070`):** **`46/46` citing papers retrieved**; keyword scan returned `0` hits on divisibility-by-3 / `NCV-012` lower bounds.
   - **Closed Gate 1's OA gap + checked recent citers:**
     - **`Gado–Yahya (2021)`, `10.3390/sym13061025`:** Full MDPI HTML (`278 KB`) checked -> `0` hits for `divisible`, `multiple of 3/three`, `mod 3`, `conjecture`, `NCV-012`, `controlled-V`.
     - **`arXiv:2408.01025` (`CALA-n`), `2603.19805`, `2311.06760` (`GALA-n`), `2309.01028`:** Abstracts checked; Clifford+T / QML / transpilation, unrelated to `NCV-012` `#cV mod 3`.
     - **`Maslov (2006)`, `10.1049/IP-CDS:20045213`** (*Efficient reversible and quantum implementations of symmetric Boolean functions*): synthesis upper-bound method for symmetric functions; no refutation claimed in abstract/metadata.
7. **Web Search (`google_search`, 5 queries):**
   - `"0511008" Maslov Miller "divisible by 3" OR "multiple of 3" NCV`, `"Comparison of the Cost Metrics for Reversible and Quantum Logic Synthesis" DOI`, `"Maslov" "Miller" "controlled-V" "multiple of 3" OR "divisible by 3" OR "5" NCV`, `"Gado" "Yahya" "NCV" "controlled-V" "3" OR "divisible"`, `"NCV-012" OR "NCV-111" "reversible" "divisible" OR "mod 3" OR "multiple of 3"`, plus `"Efficient reversible and quantum implementations of symmetric Boolean functions" Maslov "controlled-V" "5" OR "optimal" OR "lower bound"` -> **0 prior disproofs**.

## Uncovered Gaps (Flagged for Gate 3 / Audit)

- Full paywalled text of `Maslov (2006)` (`10.1049/IP-CDS:20045213`, which studies symmetric Boolean functions — worth checking if possible at Gate 3 since `e_2(a,b,c,d)` is symmetric, though it precedes/is concurrent with `0511008v3` and abstract mentions only synthesis upper bounds, not `NCV-012` optimality lower bounds) and paywalled bodies of older non-OA `IET CDT 2007` citers (`2007–2017`).
- Suggest adding published journal DOI `10.1049/iet-cdt:20060070` to `TARGET.md` `identifiers`.
