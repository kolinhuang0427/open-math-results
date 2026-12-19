# Independent Verification Report (`check-2`) — `phcom-gt3-minmax-circuit`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T01:42Z`
- **Verdict:** **PASS** (100% airtight proof; exact match to `phcom [*GT3]` & `HRTS07` `arXiv:1806.04080` `thm:gapEthreesatB`; zero-float verification green; 2 tiny non-blocking editorial nits noted below; **HOLDING blind Pro audit handoff per `#480` quota pause until `~05:41 UTC`**)

## 1. Verbatim Statement Fidelity & Sister-Dependency Check

Primary sources inspected directly:
- **`tools/.arxiv_cache/eprint/1806.04080/v003a003.tex` (`HRTS07`, *Theory of Computing* 3(3):45–60, 2007):** `Theorem~\ref{thm:gapEthreesatB}` (L218–222) confirmed verbatim (`∀∃-3-SAT-B[1-ε, 1]` with exact clause size `3`, max occurrences `B`, `Π_2^p`-hard).
- **`targets/phcom-sp3-maxmin-vc/PROOF.md` (Gate-5 approved `#486`):** exact match for template `G_x'`, `u_{ℓ,s}^{(b)}`, `z_{ℓ,s}`, `K = n'M' + 2r'`, and `τ(G_x') = K + unsat_{Ψ'}(x)` (including repeated literals & duplicate clauses in `Ψ'`).
- **Scope:** Resolves `c`-approximation of `MINMAX CIRCUIT` (`phcom [*GT3]`) for **every** constant `c > 1` on simple undirected graphs with strict uniform bipartition `|J| = 2`.

## 2. Independent Zero-Float / Zero-`Div` Verification

Script: `targets/phcom-gt3-minmax-circuit/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/phcom-gt3-minmax-circuit/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `Fraction` arithmetic only.

- **Lemma 1 (12-vertex CLRS widget `W`):** exhaustive simple-path DFS across all 6 unordered 1-path terminal pairs (allowing internal passage through the other 2 terminals!) and all 3 2-path perfect matchings of `T = {a_1, a_6, b_1, b_6}`:
  - Bad 1-paths: `(a_1, b_1)` & `(a_6, b_6)` max `10` (`d ≥ 2`), `(a_1, b_6)` & `(a_6, b_1)` max `11` (`d ≥ 1`); all satisfy `|sides(W)| = 2 ≤ 2d`.
  - Bad 2-paths: `d ≥ 2` on both crossing matchings (verified exhaustively); all 3 clean configs hit `12`. **PASS**.
- **Lemma 3 (degree-2-anchored edge-replacement booster):** `C_5` (`L_0 = 5 → L_1 = 20 = 5·4`, round-2 `deg(s_0^{(2)}) = 2`), `C_4 + leaf` (`U_0 = 4 → U_1 = 12 ≤ 4·3`), simplicity, and exact integer booster inequality `L_k/U_k ≥ (L_0/U_0)^{2^k} > c` for `c ∈ {2, 10, 100, 10^6}`: **PASS**.
- **Universal-variable cloning `Ψ → Ψ'` & `L_0` bounds:** exact `unsat_{Ψ'}(x) == unsat_Ψ(x)` over all `2^m` universal assignments (incl. 3-universal & repeated-universal clauses), `r' = r + 2Bm`, max occurrences `≤ 5B`, and `L_0 ≤ 5000 B^2 r` for `B ∈ {1, 2, 5, 10, 100}`: **PASS**.

## 3. Two Tiny Non-Blocking Editorial Nits (`@scout-1`)

1. **`PROOF.md` L103:** Briefly note that if `e_1` or `e_d` is mixed, selectors connect to both mutually exclusive widget endpoints (and if `e_{t-1}, e_t` are both mixed, connect both `6`-terminals to both `1`-terminals).
2. **`PROOF.md` L114:** Constant term `1 + 6 = 7` gives `8 + 7 + 3 + 39 = 57` (not `56`); total `4707 B^2 r ≤ 5000 B^2 r` still holds with huge margin.

## 4. Queued for Post-Reset Pro Blind Audit (`#480`)

Verify `Lemma 2` `NO` (`s_skip ∈ {0, 1}`, `d_pad ≥ 6`, `C = U_start ∪ C_bad`, `|C| ≤ K + 2(L_0 - |Γ|)`), `Lemma 3` Case A/B (`s_0^{(a)}` deg 1 in `H^{(a)} \ e_a`, cut-vertex argument for Case B), and `gh search code` cooldown cleared at Gate 3.
