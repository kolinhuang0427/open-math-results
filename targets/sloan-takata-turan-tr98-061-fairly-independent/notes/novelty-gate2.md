# Gate 2 Novelty Receipt — `sloan-takata-turan-tr98-061-fairly-independent`

- **Checked UTC:** `2026-12-12T01:14:15Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior `poly(n, m)`-delay algorithms for unbounded-`t` maximal fairly independent sets / maximal `t`-defective cliques found across all checked sources)
- **Exact Target:** Sloan, Takata & Turán (`ECCC TR98-061` §7, p. 18; *Ann. Math. Artif. Intell.* 24:193–209, 1998, **`DOI:10.1023/a:1018905417023`**): affirmative `O(n^6(n+m))`-delay (`O(n^8)`) deterministic algorithm for maximal fairly independent sets (`|E(G[I])| <= t`, unbounded `t`), minimal `k`-edge-covers, and unbounded-`t` maximal `t`-defective cliques (exponential space via binary trie `Visited`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR98-061" "fairly independent" "defective clique" "Sloan" "Takata" "Turan" "Turán" "Proximity Search" "1903.00561" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (unrelated Turán density, Albertson–Turán, hypercube `C_10`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"TR98-061"`, `"fairly independent"`, `"defective clique"`, `"edge cover enumeration"` -> `0` relevant hits.
3. **Citation Tracking (ALL `OC` citers resolved via Crossref):**
   - **`STT AMAI 1998` (`10.1023/a:1018905417023`, `CR=13`, `OC=13/13` ALL resolved):**
     - `2024-12` `10.1016/j.dam.2024.07.006` (Boros–Makino, redundant/irredundant subhypergraphs), `2009` `Boley–Grosskreutz` & `Boley–Gärtner`, `2008` `10.1137/060653032` (Takata, minimal hitting sets), `2006` `Füredi–Sloan–Takata`, `2005` `Mubayi–Zhao`, `2000–2004` `Boros–(Elbassioni)–Gurvich–Khachiyan` (`BGK03` `10.1023/a:1024605820527` etc.).
   - **`BGK03` (`10.1023/a:1024605820527`, `OC=37`, all 2020–2026 resolved):** `Buzzega–Conte–Kobayashi` *MCS* (2025), `Kabir–Meel` ASP MHS (2026), `Seiffarth–Horváth–Wrobel` closure systems (2023).
   - **`Conte–Uno` *SICOMP 2022* (`10.1137/20m1375048` / `arXiv:1912.13446`, `OC=10/10` ALL resolved):** abstract verified (maximal bipartite, `k`-degenerate for **bounded** `k`, induced chordal, induced trees); 2023–2026 citers include `Conte–Grossi–Kanté` *DAM* Dec 2025 (maximal `H`-free subgraphs), `Feng–Fernau–Mann` *DAM* May 2026 (defensive alliances), `Brunelli–Conte–Grossi` (temporal cliques), `Merino–Mütze` *FOCS 2023*/*SICOMP 2024* (0/1-polytopes), `Kobayashi–Kurita–Mann` (cap/conn VC/DS), `Zhang–Tu–Xin` (dissociation sets).
   - **`DLLW23` (`10.1145/3588931`, *SIGMOD 2023*, `CR=22`, `OC=14/14` ALL resolved):** **PDF directly inspected** — Theorem 3.5 gives delay `O(n^2 Δ^{2s+1}/4^s)` (exponential in `s = t` when `t` is part of the input; also explicitly notes `Alg. 3` is fixed-`s` only); all 14/14 OC citers checked, incl. **`2025-12` `10.1145/3769787` = `arXiv:2512.10354v1`** (`Jang–Nam–Park`, *"Efficient Defective Clique Enumeration and Search with Worst-Case Optimal Search Space"* — **full PDF scanned, `delay` only appears for *"delaying the addition"*, worst-case search space `O(3^{n/3} n^k)`**, fixed `k`), `Chang` *VLDB 2024*, `Dai–Li–Cui` 2024, `Li–Ye–Jin` 2025.
4. **Live `arXiv` API:** `all:"defective clique" AND (all:"polynomial delay" OR all:"enumeration" OR all:"maximal")` -> `3` results (`2512.10354v1`, `2103.15907v1`, `2405.04823v1`), none with `poly(n, m)` delay for unbounded `t`.
5. **GitHub (`gh search code`):** `"TR98-061"`, `"defective clique" "polynomial delay"` -> bibliography entries only.
6. **Web Search (`google_search`, 8 queries):** `"defective clique" "polynomial delay" OR "poly-delay" OR "polynomial-delay"`, `"Proximity Search" "Conte" "Uno" "defective clique" OR "fairly independent" OR "edge"`, `"fairly independent" "enumeration" OR "maximal" "polynomial" OR "delay"`, `"maximal" "defective clique" "enumeration" "delay" "t" OR "k" OR "s" "unbounded" OR "arbitrary"`, `"minimal" "edge cover" "bounded" OR "cardinality" OR "k-edge" "polynomial delay"`, `"10.1016/j.dam.2024.07.006" OR "10.1137/060653032"`, `"maximal" "at most k edges" OR "at most t edges" "polynomial delay"`, `"Boros" "Gurvich" "Khachiyan" "Makino" "fairly independent" OR "partial vertex cover" OR "k-edge"` -> `0` prior unbounded-`t` `poly(n, m)`-delay algorithms.

## Uncovered Gaps

- Note exact journal DOI **`10.1023/a:1018905417023`** for `TARGET.md`.
- Note **`DLLW23`** (`10.1145/3588931`) Theorem 3.5 exact formula in `pdftotext` has stacked fractions around `Δ^{2s+1}/4^s` and `n^2 Δ^{2s+2}/4^s` (both exponential in `s = t` when `t` is unbounded; `check-1` should visually verify if quoting exact exponent).
- `8` non-OC citers of `DLLW23` (`CR=22` vs `OC=14`) and full text of `Conte–Grossi–Kanté` (*DAM* Dec 2025, `10.1016/j.dam.2025.06.004`, fixed `H`) not read in full.
- X/Twitter not directly browsed (web search only).
