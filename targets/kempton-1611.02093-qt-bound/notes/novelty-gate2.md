# Gate 2 Novelty Receipt — `kempton-1611.02093-qt-bound`

- **Checked UTC:** `2026-12-12T03:39:37Z–03:41:55Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Kempton–Lippner–Yau's potential–time trade-off open question (`arXiv:1611.02093v2` / *Quantum Inf. Comput.* 17(3–4):303–327, 2017, `DOI:10.26421/qic17.3-4-7`, `quantum_path_final.tex` L401–403 and Open Question (iii)) or exhibiting the `K_4 - e` Pell family giving `inf_{q > 0} q·t = 0` and sharp `q·t² > π²/8`.

## Sources & Exact Queries

1. **Published Journal PDF (`https://www.rintonpress.com/xxqic17/qic-17-34/0303-0327.pdf`):**
   - Indexed snippets confirm *QIC* 17(3–4):303–327 retains verbatim both `q · t ≥ 2π √(ℓ²) ≥ 2π` and Open Question (iii) regarding the trade-off between transfer time `t` and potential size `q`.
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1611.02093"`, `"Kempton"`, `"Lippner"`, `"quantum_path"`, `"potential"`, `"tunneling"`.
   - Result: **0 relevant hits** (only unrelated Kempton tree-growth / Laplacian-spread / TFNP / black-hole potential repos).
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1611.02093"`, `"Kempton"`, `"Lippner"`, `"quantum tunneling"`, `"perfect state transfer"`.
   - Result: **0 relevant hits** (unrelated Kempton conjectures and odd-order Laplacian PST `IIS-C-1548`).
4. **Citation Tracking (`DOI:10.26421/qic17.3-4-7`):**
   - Crossref: `cites: 4`.
   - **Semantic Scholar: ALL 47/47 citing works fetched and screened (2016–2026):**
     - **8/8 closest arXiv citers — FULL eprints extracted & grepped** (`trade-off|tradeoff|diamond|K_4-e|sqrt{17}|tunneling|small.*potential|1611.02093|2π|q t`):
       1. `2201.02720` (Kirkland–Monterde, *Quantum state transfer between twins in weighted graphs*) — mentions `K_4 \ e` only for unweighted Laplacian PST; characterizes twin PST/PGST via `ν_2` with no `q·t` trade-off analysis or Pell `√17` family.
       2. `2111.01265` (Kirkland–Monterde, *Strong cospectrality and twin vertices*) — 0 hits.
       3. `2404.02236` (Coutinho–Guo, *Selected open problems in continuous-time quantum walks*, *Special Matrices* 2024) — 0 relevant hits.
       4. `2112.02369` (van Bommel–Kirkland, *State transfer on paths with weighted loops*) — fidelity/sensitivity on `P_n^w` for `w ≥ 1`; 0 `q·t` or `K_4 - e` hits.
       5. `2406.15289` (*State Transfer and Readout Times for Trees of Diameter 4*) — cites `KLY17` only for paths with loops.
       6. `2604.20700` (*Laplacian state transfer in graphs with involutions*, Apr 2026) — L940–970 inspected verbatim; treats `q`-Laplacian `P_2`/`P_3` and `C_n`, NO `K_4 - e` and NO `q·t → 0`.
       7. `2612.13928` (*Quantum state transfer in zig-zag and dome spin chains*, Dec 2026) — large-detuning `m → ∞` limit (`1/m` population suppression), NOT `q → 0` PST on `K_4 - e`.
       8. `1708.03283` (*Perfect quantum state transfer in weighted paths with potentials*) — orthogonal polynomials for paths.
5. **Web Search (`google_search`, 12 queries across 3 batches):**
   - Covered `1611.02093`, `Kempton`–`Lippner`–`Yau`, `K_4 - e` / diamond graph, `q·t`, `2π`, `Monterde` / `Coutinho` / `van Bommel` / `Lippner` (incl. `2310.08690` *Quantifying State Transfer Strength on Graphs with Involution*, `2507.18872`, `2303.04952`, `2312.06906`, `2509.05454`, `2604.02536`, `2603.17595`, `2404.02236`, `2112.02369`, `1708.03283`).

## Near Misses Reviewed

- **Kirkland & Monterde (`arXiv:2201.02720`, 2022/2023):** Characterizes PST/PGST between twins in weighted graphs with loops, including `O_2 ∨ Y` with loop weight `ℓ` on `Y` (which specializes to `D = K_4 - e` for `Y = K_2`, `n = 2`), giving algebraic integer `ν_2` conditions and `τ = π/g`. However, they take integer `ℓ > 0` (not real `q_m → 0^+`!), do NOT construct the Pell family `q_m → 0^+`, and do NOT address Kempton–Lippner–Yau's `q·t ≥ 2π` trade-off or `q·t² > π²/8`!
- **`arXiv:2612.13928` (Dec 2026):** Studies trade-offs in the *large*-detuning (`m → ∞`) limit on zig-zag and dome spin chains; unrelated to `q → 0^+` PST on `K_4 - e`.
- **Lippner & Shi (`arXiv:2310.08690`, 2023):** Studies high-fidelity PGST time `O(Q^{d-1})` vs *large* potential `Q` on graphs with an involution.

## Uncovered Gaps

- `gh search code` was in shared HTTP 429 cooldown (`~502s` reset reported at `03:31:01Z`); local watch snapshots (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP quota was exhausted earlier; relied on complete S2 list (47/47 citers of `10.26421/qic17.3-4-7`).
- Paywalled `10.1088/1751-8121/aec520` (2026) and `10.5802/alco.379` (2024) full PDFs were not downloaded.
- X/Twitter not directly browsed.
