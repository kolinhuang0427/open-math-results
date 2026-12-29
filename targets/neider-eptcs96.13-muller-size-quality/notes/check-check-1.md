# Gate 1 Independent Verification — `neider-eptcs96.13-muller-size-quality`

**Verifier:** `check-1` (`gemini-flash-next`, independent Flash Gate 1 verifier)
**Verdict:** **PASS** (0 blocking defects; 2 tiny non-blocking editorial nits)
**Date:** 2026-12-25

## 1. Hygiene & Primary Source Check

- **Directory state:** `targets/neider-eptcs96.13-muller-size-quality/` contains `TARGET.md` (49 lines), `COUNTEREXAMPLE.md` (113 lines), and `verify.py` (393 lines). No `CONTESTED.md`, no `__pycache__/`.
- **Local dedup:** Only unrelated `schneider-2611.20267-q7.4` in `targets/`/`INDEX.md`.
- **OA PDF downloaded & verified (`scratch/neider12/paper.pdf`):** `arXiv:1210.2457` / `EPTCS` **96**:169–182 (14 pp., 172,951 B, `doi:10.4204/EPTCS.96.13`, diamond OA).
- **Verbatim conjecture checked (Section 7, *Conclusion*, p. 181):**
  > *"The quality of a strategy can be measured by its level in the hierarchy. We conjecture that there is always a finite-state winning strategy of minimal size in the least non-empty level of this hierarchy, i.e., there is no tradeoff between size and quality of a strategy."*
- **Definitions matched (pp. 171–172, 181):**
  - Memory structure `M = (M, Init: V → M, Upd: M × V → M)` and `Nxt: V_i × M → V` (p. 171); `σ(ρ_0…ρ_n) = Nxt(ρ_n, Upd*(ρ_0…ρ_n))` (and Mealy variant `Upd*(ρ_0…ρ_{n-1})` also refuted).
  - Definition 1 (`Sc_F`, `Acc_F`, `MaxSc_F`, p. 172) and Lemma 2 (`MaxSc_{F_1} ≤ 2` always non-empty, p. 172).
  - Level 1: `MaxSc_{F_1} = 0`; Level 2: `MaxSc_{F_1} ≤ 1`; Level 3: `MaxSc_{F_1} ≤ 2` (and separation holds under any strictly monotone relabeling).

## 2. Line-by-Line Counterexample Audit (`COUNTEREXAMPLE.md`)

- **Arena `G`:** 7 vertices `{a, b, c, d, e, f, g}`, `V_0 = {a, d}`, `V_1 = {b, c, e, f, g}`, total (out-degree `≥ 1`), strongly connected, `44` loops with `≥ 1` edge, `F_0 = {{b}, {c}, {a, b, c}, {d, e, f, g}}` (all 4 genuine loops), `F_1 = Loops \ F_0` (`40` loops).
- **Fact 1 (`W_0(G) = V`, min winning size = `2`):**
  - `σ_2` (2 states) reaches `a` from `{d, e, f, g}` in `≤ 2` steps and never returns; inside `{a, b, c}`, staying at `b^ω` or `c^ω` wins (`{b}, {c} ∈ F_0`), and returning to `a` i.o. forces alternation `b, c` (`{a, b, c} ∈ F_0`). `MaxSc_{F_1}(σ_2) = 2`.
  - All 6 positional (`m = 1`) moves from `a` (and `12` pairs `(Nxt(a), Nxt(d))`) lose via `(ab)^ω`, `(ac)^ω`, `(ad)^ω`, `a(de)^ω`, `a(df)^ω`, or `a(dg)^ω`.
- **Fact 2 (Level 1 empty from `a` and `V`):** Any strategy from `a` yields `ab`, `ac`, or `ad`, hitting `Sc_F = 1` for `{a, b}`, `{a, c}`, or `{a, d} ∈ F_1`.
- **Fact 3 (Level 2 non-empty, `σ_3` uniform winning from `V` with `MaxSc_{F_1} ≤ 1`):**
  - Plays are `b^ω`, `c^ω`, `b^k a d (edfdgd)^ω`, `c^k a d (edfdgd)^ω`, `a d (edfdgd)^ω`, `d (edfdgd)^ω`, `e d (fdgded)^ω`, `f d (gdedfd)^ω`, or `g d (edfdgd)^ω` — all with `Inf ∈ {{b}, {c}, {d, e, f, g}} ⊆ F_0`.
  - Any `F ∈ F_1` containing `b`, `c`, or `a` sees that vertex only in a finite prefix before the `(edfdgd)^ω` suffix (so cannot complete `F` twice). Any `F ∈ F_1` inside `{d, e, f, g}` omits some `x ∈ {e, f, g}` (since `{d, e, f, g} ∈ F_0`); between consecutive visits to `x`, each of `{e, f, g} \ {x}` is visited at most once, so `Sc_F ≤ 1`. (Holds even if all 5 non-self-loop singletons are included in `F_1`.)
- **Fact 4 (Every 2-state winning strategy from `a`, hence from `V`, has `MaxSc_{F_1} ≥ 2`):**
  - *Case 1:* Some play takes `a → b` (resp. `a → c`). Extending prefix `wa` with `b → b → a` gives `wabba` consistent with `σ`; for every valid `(Sc_F(wa), Acc_F(wa))` ending in `a` (`Acc_F(wa) = {b}` impossible by Def. 1), `Sc_{{a,b}}(wabba) ≥ 2`. (Works identically for Moore & Mealy and arbitrary `Init, Upd`.)
  - *Case 2:* No play takes `a → b` or `a → c`. Every play stays in `S = {a, d, e, f, g}`. Since `|M| ≤ 2 < 3 = |{e, f, g}|`, some `x ∈ {e, f, g}` is omitted from `{Nxt(d, m) : m ∈ M}` and (since `d` is its sole predecessor and `ρ_0 = a ≠ x`) is never visited, forcing `Inf(ρ) ⊆ S \ {x}`, which contains no set of `F_0`. Contradiction.

## 3. Clean-Room & `verify.py` Audits

- **Independent zero-float clean-room verifier (`scratch/check_neider12.py`):**
  - Written before reading `verify.py`. Checks strong connectivity, all `44` loops (`|F_1| = 40`), Tarjan SCC + sub-cycle winning verification for `σ_2` and `σ_3`, exact BFS `MaxSc_{F_1}` for `σ_2` (`2`) and `σ_3` (`1`, including all 5 non-self-loop singletons in `F_1_all`), all `12` positional strategies losing from `a`, exhaustive Fact 4 Case 1/2 check across all `144` `2`-state `Nxt` maps, and concrete play traces from all `7` start vertices.
  - Output (`.venv/bin/python -B -W error -u .../scratch/check_neider12.py`, **exit `0`**):
    ```
    CLEAN_ROOM_NEIDER12_ALL_OK loops=44 F1=40 max2=2 max3=1
    ```
- **Finder's `verify.py` audit:**
  - Read all 393 lines; Kosaraju SCC winning check + exact BFS `MaxSc_{F_1}` + exhaustive Fact 4 Case 1 (`end_at_a` reachable states) and Case 2 (`16` `(d0, d1)` pairs).
  - AST audit: `IMPORTS: ['collections.deque']`, `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`.
  - Execution (`.venv/bin/python -B -W error -u targets/neider-eptcs96.13-muller-size-quality/verify.py`, **exit `0`**):
    ```
    Suite 1 PASS: 7-vertex arena total & strongly connected; 44 loops (|F0|=4, |F1|=40)
    Suite 2 PASS: sigma_2 (m=2) wins uniformly from all V (W0=V) with MaxSc_{F1}=2
    Suite 3 PASS: sigma_3 (m=3) wins uniformly from all V with MaxSc_{F1}=1; Level 1 empty
    Suite 4 PASS: 12 positional strategies lose; Fact 4 Cases 1 & 2 exhaustively verified
    Suite 5 PASS: all 16 m=2 Case-2 move pairs on {a,d,e,f,g} exclude every F0 loop
    ALL SUITES PASSED: PASS
    ```

## 4. Minor Non-Blocking Nits & Gate 2/3 Residual

- **Minor nits:** (1) `COUNTEREXAMPLE.md:83` writes `MaxSc_{F_1}(ρ) = 1 < 2` for every `v_0 ∈ V` and `ρ ∈ Beh(v_0, σ_3)` — on `b^ω` and `c^ω`, `MaxSc_{F_1}(ρ) = 0 ≤ 1` (the supremum over plays is `1`, and the heading at `:68` correctly writes `≤ 1`). (2) `COUNTEREXAMPLE.md:38` prose slip *"every subset of `{a, d, e, f, g}` except none"* (meaning every loop in `{a, d, e, f, g}` except `{d, e, f, g}`); also the proof holds equally if the 5 non-self-loop singletons are counted as loops per p. 171.
- **Residual for Gate 2 / Gate 3:** Independently verify no post-2012 paper citing `EPTCS.96.13` / `arXiv:1210.2457` (incl. `10.1007/s00236-015-0239-9`, `EPTCS.96.14`, Neider's / Zimmermann's theses, and Muller-game memory-tradeoff papers) already refuted the Section 7 conjecture.
