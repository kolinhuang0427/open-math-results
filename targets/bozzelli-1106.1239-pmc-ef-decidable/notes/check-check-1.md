# Gate 1 Independent Check — `bozzelli-1106.1239-pmc-ef-decidable` (`check-1`)

**Verdict:** **`PASS`** (zero blocking defects; 3 tiny non-blocking prose nits noted below)

---

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **arXiv source verified (`tools/.arxiv_cache/abs/1106.1239.html` + `eprint/1106.1239/GandalfPaper31.tex`, 659 lines):**
  - `arXiv:1106.1239v1`, Title: *New results on pushdown module checking with imperfect information*, Submitted `7 Jun 2011`, Subject: `Logic in Computer Science (cs.LO)`, `Comments:` empty (API comment `"In Proceedings GandALF 2011, arXiv:1106.0814"`).
  - Verbatim definitions confirmed against `GandalfPaper31.tex` L175–311: tree/path (L176, allowing finite maximal paths and terminal states), strategy-tree axioms (L211–217), `CTL(EF, AG)` (`EF := E(true U ·)`, `AG := ¬EF ¬·`, L238–241), `vis(q)`, `vis(γ)`, visible stack content depth (`vis(γ) ≠ ε` for all `γ ∈ Γ`, L279), singleton labels (L308), and all three stability bullets (L297–303, Remark 1 L305).
  - Verbatim open problem & conjecture at `GandalfPaper31.tex` L649–650 matches `TARGET.md` L25 and `PROOF.md` L8 word-for-word.
- **CrossRef DOI verification (all 5 DOIs in `PROOF.md` L247–251):**
  - `10.4204/EPTCS.54.12`: *EPTCS* **54**:`162-177` (`2011-06-04`) — match.
  - `10.1006/inco.2000.2893`: *Information and Computation* **164**(2):`322-344` (`2001-01`) — match.
  - `10.1007/978-3-540-74407-8_31`: *CONCUR 2007*, LNCS 4703, pp. `460-475` — match.
  - `10.1016/j.ic.2012.11.005`: *Information and Computation* **223**:`1-17` (`2013-02`) — match.
  - `10.1007/978-3-540-74407-8_32`: *CONCUR 2007*, LNCS 4703, pp. `476-491` — match.
- **`CHARTER.md` L15:** Completely settles the open problem and disproves Bozzelli's decidability conjecture (`UNDECIDABLE`, indeed `coRE`-hard in program complexity for a single fixed 14-proposition `CTL(EF, AG)` formula `φ_fixed = ¬Φ`, via polynomial-time PCP reduction).

---

## 2. Independent Clean-Room Exact-Arithmetic Verification (run before reading `verify.py`)

Script `<appDataDir>/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_bozzelli.py`, run with `.venv/bin/python -B -W error -u` (exit **`0`**):
- Built `S(I)` directly from `PROOF.md` §3.2 (`|Q| = 15 + 7(|P_1|+|P_2|)`, zero `♭` push/pop, visible stack depth `vis(γ) ≠ ε`, exhaustive stability across all non-terminal pairs sharing `(vis_q, vis_gamma)`).
- `FULL_SOLUTION_TREES_PASS (2-tile: 79 nodes, nt=396; 4-step: 430 nodes, nt=882)` — full Phase-1 + Phase-2 concrete strategy trees checked against Bozzelli's Axioms 2–3 (explicitly confirming the sole `all_by_u` difference is terminal `q_end2(0)` vs `q_end2(1)`) and evaluated via literal recursive `CTL(EF, AG)` (`ST |= Φ`, `ST |/= ¬Φ`).
- `EXHAUSTIVE_PHASE2_AND_MUTATIONS_PASS (trees: yes1=145, no1=63, no2=63; C3-C6 all necessary)`:
  - `C3` mutation (`ut=["a","b","ab"], seq=[1,2,3], w="ab"`): cheats without `C3`, rejected with `C3`.
  - `C4` mutation (`ut=["a","a"], seq=[1,2], w="aaa"`): cheats without `C4`, rejected with `C4`.
  - `C5` mutation (`ut=["a","b"], seq=[1,2], w="aba"`): cheats without `C5`, rejected with `C5`.
  - `C6` mutation (`ut=["a","a"], seq=[1,2], w="a"`): cheats without `C6`, rejected with `C6`.
- `CLEANROOM_BOZZELLI_PASS`.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

All lemmas and theorem steps checked rigorously and verified sound:
- **Lemma 1 (Stability & Visible Stack Content Depth):** Every `γ ∈ Γ` has nonempty `vis(γ)`; `Env = Q × (Γ ∪ {♭})`; singleton labels over `14` fixed propositions; `q_end2(0)` and `q_leaf(r)` are terminal for all `γ`; all remaining equivalent non-terminal pairs match across all three stability bullets (including `q_idx(0)` vs `q_idx(1)`, `q_dia(t, p)` on `h` vs `(h, ♮)`, and `q_dia_idx(t, p, s, r)` on `h` vs `(h, ♮)`). Bozzelli imposes no requirement that `μ` be constant on `≅`-classes.
- **Lemma 2 (Phase-1 Synchronization):** `q_end2(1)` requires exactly one marked push `j ∈ {1, ..., k}` (`m: 0 -> 1` once), `k ≥ 1` indices, and `|w| ≥ 1` letters; Axiom 3 puts all `k` marked twins `x^{(1)}, ..., x^{(k)}` in `ST`.
- **Lemma 3 (Phase-2 Forward-Induction Extraction):** No invisible branching in Phase 2; stack reversal (`b_m ... b_1` on top of `i_k ... i_1 ♭`) aligns `ι(x) = k + 1 - d(x)` with `word(x) = u^t_{i_s}` (`d=k` matches `i_1` and leftmost block); Claim 3.1 (`C2` + `C6`) guarantees unique stopping depth; Claim 3.2 base case `r=1` (`C1` + `¬EF prev` everywhere in `T_1` + `C4`) and inductive step `r -> r+1` (`C3` at `x_r` in `T_{r+1}` + invariant (3) giving `¬EF prev` at `x_{r+1}` + `C4` forcing `x_{r+1}=y` and extending (3)) hold over arbitrarily branching trees; `C5` at `r=k` forces `suffix(x_k) = ε`. Completeness comb strategy satisfies `C1`–`C6` for all `j ∈ {1, ..., k}`.
- **Theorem 1:** `EF ⊥_1` + `AG(end_2^{good} -> (EF ⊥_1 ∧ EF ⊥_2))` + `AG(⊥_t -> Ψ_{master}^{(t)})` forces `u^1_{i_1}···u^1_{i_k} = w = u^2_{i_1}···u^2_{i_k}`; completeness places `x_end^{(0)}` (terminal `p_1`) + `k` marked twins keeping both `⊥_1, ⊥_2` and comb strategies. Notice terminal states are explicitly part of Bozzelli (2011)'s formalism (`L176`, `L197`, `L214`, `L294`).

### Minor Non-Blocking Prose Nits
1. `PROOF.md` L81 vs L148/L228: variable name `m` is reused (hidden mark bit `m ∈ {0, 1}` in §3.2 vs word length `m = |w|` in §4.1/§4.3).
2. `PROOF.md` L99–100: `"For each m ∈ {0, 1} and a ∈ A"` also precedes the `a`-independent internal transitions `q_idx(m) -> q_end1(m)` and `q_word(m) -> q_end2(m)` (`verify.py` L155–160 emits them once per `m`).
3. `verify.py` L644–649: explicitly checks `end2_confs` (`k + 1` siblings), while Axiom 3 at other depths follows from `choose_vis_actions` being a pure function of `vhist` plus `kept_vchildren_by_vhist` and `for next_conf in s_map[vk]`.

---

## 4. Author `verify.py` Audit & Execution (after clean-room check)

- **Execution:** `.venv/bin/python -B -W error -u targets/bozzelli-1106.1239-pmc-ef-decidable/verify.py` -> exit **`0`**, printed:
  - `AST_BAD: []`
  - `[Suite 1] PASS: 5/5 OPDs passed visible stack depth, singleton AP=14, Env=all, and exhaustive stability (1657 non-terminal pair checks).`
  - `[Suite 2] PASS: 3/3 full Phase-1+Phase-2 strategy trees verified (all axioms + literal Phi=True, ~Phi=False; vis_histories=[20, 37, 62]).`
  - `[Suite 3] PASS: 7/7 unpruned exhaustive strategy-tree enumerations (49345 trees) matched literal CTL(EF,AG) & exact DP.`
  - `[Suite 4] PASS: 11/11 branching traps, 2-sided unsolvable PCP sweep (1860 tuples, 0 joint SAT), and 500/500 fuzz tests (yes=167, no=333).`
  - `[Suite 5] PASS: Clause-necessity mutations verified for C3, C4, C5, C6 (DP + literal CTL(EF,AG) cheats).`
  - `ALL SUITES PASS`
- **External AST audit:**
  - `IMPORTS: [(17, ['ast']), (18, ['itertools']), (19, ['random'])]`
  - `EXT AST OPS: []`
  - `FLOAT/COMPLEX CONSTS: []`
  - `BAD NAMES: [(789, 'open'), (796, 'float')]` (both strictly inside `check_ast_clean()` itself reading `__file__` and checking `isinstance(node.value, float)`).
- Zero cheating, zero tautologies, exact integer/boolean/set arithmetic throughout.
