# Gate 2 Novelty Receipt — `mancinska-1506.07080-approx-commute`

- **Checked UTC:** `2026-12-12T02:57:33Z–02:59:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found resolving Laura Mančinska's open question (`arXiv:1506.07080v1`, Jun 23, 2015, `MaxEnt.tex` L442 — approximate version of `lem:Commute`) via the exact 5-term Frobenius/projectivity/agreement identity `2 ∑ tr(D²(E_i - E_i²)) + ∑ ‖[D, E_i]‖_F² + 2 ∑ tr(D²(F_i - F_i²)) + ∑ ‖[D, F_i]‖_F² + 2 ∑ ‖D^{1/2}(E_i - F_i^T)D^{1/2}‖_F² = 4ε`, or its sharp commutator/Wigner–Yanase/pinching corollaries.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1506.07080"`, `"lem:Commute"`, `"2609.24349"`, `"2610.06512"`.
   - Result: **0 hits across 632 files**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1506.07080"`, `"pseudo-telepathy"`.
   - Result: **0 hits** (`{}`).
3. **Direct Eprint Inspection of Closest 2026 Preprints:**
   - **`arXiv:2609.24349` (Ranyiliu Chen, Sep 21, 2026, *"Robust self-testing of nonmaximal entanglement from a reduced inner product game"*):** Full tar extracted and grepped (`main.tex` L299–315 & all refs). Eq. `eq:exact-agreement` uses only the 2-effect identity `⟨Ω, [E(I-F)+(I-E)F]Ω⟩ = ‖(E-F)Ω‖² + ⟨Ω, (E-E²+F-F²)Ω⟩` (does NOT decompose `‖(E-F)Ω‖²` into `‖[D, E_i]‖_F²`, `‖[D, F_i]‖_F²`, and `2‖D^{1/2}(E_i-F_i^T)D^{1/2}‖_F²`; 0 mentions of `[D, E_i]`, Wigner–Yanase skew information, or pinching).
   - **`arXiv:2610.06512` (Laura Mančinska, Oct 5, 2026, *"The right entanglement for perfect nonlocality and zero-error communication"*):** Full eprint extracted and grepped for `lem:Commute|1506\.07080|\[D,|skew|Wigner|approximate.*commut|almost.*commut|Frobenius` -> **0 hits**.
4. **arXiv (`tools/arxiv_fetch.py`):**
   - Metadata fetched for `2610.40571`, `2610.06512`, `2608.05378`, `2604.26605`, `2103.02468`, `1905.09867`.
5. **Citation Tracking (`DOI:10.48550/arXiv.1506.07080`):**
   - **Semantic Scholar: ALL 21/21 citing works fetched and screened (2017–2026):**
     - `2026 | On the Quantum Chromatic Gap II` (`2610.40571`) — super-exponential `χ_q` vs `χ` gap.
     - `2026 | The right entanglement for perfect nonlocality and zero-error communication` (`2610.06512`) — full eprint checked above.
     - `2026 | Robust self-testing of nonmaximal entanglement from a reduced inner product game` (`2609.24349`) — full eprint checked above.
     - `2026 | Maximally entangled states are not complete for pseudo-telepathy` (`2608.05378`, Lalonde) — counterexample game for *exact* pseudo-telepathy.
     - `2026 | All pure entangled states can lead to fully nonlocal correlations` (`2604.26605`) — antidistinguishability & full nonlocality.
     - `2021 | Almost synchronous quantum correlations` (`2103.02468`, Vidick) — rounds almost-synchronous correlations to convex combinations of projective measurements on maximally entangled states (dimension-independent, different statement — no `[D, E_i]` / Wigner–Yanase identity).
     - Remaining 15/21 (2017–2025): DIQKD, randomness accumulation, blind QC, self-testing review (`1904.10042`), magic pentagram rigidity (`1705.06649`), hyperlinear groups (`1711.10676`), infinite-dim separation (`1708.06522`), face nonsignaling (`2310.10600`), lifted Bell inequalities (`1905.09867`), etc. — none claim the approximate `lem:Commute` identity.
6. **Web Search (`google_search`, 3 queries):**
   - Covered `"1506.07080"`, `"Maximally entangled states in pseudo-telepathy games"` + `approximate` / `commute` / `Wigner-Yanase`, `2609.24349`, `2103.02468`, and `2610.06512`.

## Near Misses Reviewed

- **Ranyiliu Chen (`arXiv:2609.24349`, Sep 2026):** Proves the 2-effect identity `⟨Ω, [E(I-F)+(I-E)F]Ω⟩ = ‖(E-F)Ω‖² + ⟨Ω, (E-E²+F-F²)Ω⟩` (used only at `ε = 0` for exact agreement!). Note: the *algebraic step* decomposing `‖(E_i - F_i)Ω‖²` via `D` to get `‖[D, E_i]‖_F² + ‖[D, F_i]‖_F² + 2‖D^{1/2}(E_i - F_i^T)D^{1/2}‖_F²` does NOT appear in `2609.24349`.
- **Thomas Vidick (`arXiv:2103.02468v3`, *J. Math. Phys.* 2021, `10.1063/5.0056512`):** Shows almost-synchronous correlations in `ℓ_1` are well-approximated by convex combinations of projective strategies on maximally entangled states (via spectral rounding), NOT approximate commutation `[D, E_i]` or exact 5-term identity.
- **Note on simplicity:** The 5-term Frobenius identity is a very short Hilbert–Schmidt calculation (closely related to Wigner–Yanase skew information `I(D², E_i) = 1/2 ‖[D, E_i]‖_F²`); check `audit-1` carefully assesses originality & value alongside standard quantum-information inequalities.

## Uncovered Gaps

- Full text of `2103.02468` (Vidick 2021), `1904.10042` (self-testing review), and `2310.10600` were not full-text grepped (screened via abstracts/snippets).
- `gh search code` was in shared HTTP 429 cooldown; local `watch/snapshots/` (632 files) and live `isitsolved.com` were queried.
- OpenAlex free daily IP budget was exhausted earlier; relied on complete S2 citer list (21/21).
- Wigner–Yanase skew-information literature (outside citers of `1506.07080`) was not exhaustively swept for the 5-term identity itself.
