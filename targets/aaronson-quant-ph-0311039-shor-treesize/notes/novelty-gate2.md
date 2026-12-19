# Gate 2 Novelty Receipt — `aaronson-quant-ph-0311039-shor-treesize`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-13T00:41:51Z` – `2026-12-13T00:44:05Z`
- **Verdict:** **PASS (no prior unconditional `n^{Ω(log n)}` tree-size / MFS lower bound for Shor states `|a + pZ>` found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `696` files incl. Sweep 5 & `watch-3b` Sweep 4):**
   - `grep RESULTS.md` for `0311039|shor.*tree|multilinear.*formula.*shor|1503\.04017` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"0311039" "1503.04017" "tree size" "Shor"` → `0` competing hits.
2. **Live `isitsolved.com`:** `"0311039"` (`0`), `"1503.04017"` (`0`), `"Shor tree size"` (`19` unrelated reports).
3. **Live GitHub Search (`gh search code` spaced 7s):**
   - `"0311039"` → unrelated database lab log / XML; `"1503.04017"` → `[]`; `"Shor" "tree size" "multilinear"` → `[]`; `"f_{n,p}" "multilinear"` → `[]`.
4. **Live arXiv API:** `all:"0311039" OR (all:"tree size" AND all:"quantum" AND all:"Shor")` → `total=2`: `1503.04017v2` (2015, restates conjecture) and `quant-ph/0311039v4` (source paper).
5. **OpenCitations + Crossref Citation Sweeps:**
   - **Aaronson (*STOC 2004*, `10.1145/1007352.1007378`) — `54` total, ALL `13` post-2020 resolved (`9` DOIs + `4` arXiv):** MBQC state prep (`date54114`), topologically driven no-superposing (`2111.02391v4`/`q-2025-11-20-1916`), shallow circuits w/ feed forward (`2307.14840v5`/`q-2024-12-09-1552`), quantum gauge networks (`q-2023-09-14-1113`), LIMDD (`2108.00931v5`/`q-2023-09-11-1108`), PRL difference between states, exact CNOT synthesis (`date58400`), emergent QM (`physreva.108`), sparse state prep (`dac18074`), adaptive QC (`2509.08718v1`).
   - **`1503.04017` (*Ann. Phys.* / *Annalen der Physik*, `10.1002/andp.201400199`) — `14` total, ALL `7` post-2019 resolved:** `q-2025-11-20-1916`, `2111.02391`, `2409.15549v4` (oracle problems as communication tasks), `s0219749923500478` / `physrevresearch.2.043003` (entanglement algebraic geometry), `s41598-020-80153-z` (Grover trace speed), `aps.69.20200802`.
   - **0** hits proving an unconditional tree-size / MFS lower bound for Shor states.
6. **Web Search (`google_search`, 2 queries):** Confirmed `quant-ph/0311039v4` / `mlinstoc.pdf` and `1503.04017v2` both treat Shor-state tree-size LB as conditional on `Conjecture primes`.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Pre-2021 `STOC 2004` citers (not individually inspected; `1503.04017v2` 2015 survey confirms conditional).
- Note scope boundary: proves the full target consequence (`TS_ε(|a+pZ>) = n^{Ω(log n)}`, `MFS(f_{n,p,a}) = n^{Ω(log n)}`) unconditionally bypassing `Conjecture primes`, NOT `Conjecture primes` itself.
