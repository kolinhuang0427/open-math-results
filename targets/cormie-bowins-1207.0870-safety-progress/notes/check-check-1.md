# Gate 1 Independent Verification — `cormie-bowins-1207.0870-safety-progress`

**Verdict:** **PASS**

Checked `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` (no `CONTESTED.md`), local dedup (`targets/`, `INDEX.md`, `RESULTS.md` — clean), and verbatim primary source downloaded from `https://arxiv.org/e-print/1207.0870` (`final.tex`, 1,564 lines, `eptcsdata.tex`; *QAPL 2012*, *EPTCS* 85, pp. 33–47, `doi:10.4204/EPTCS.85.3`, `\documentclass[final,copyright]{eptcs}`).

## 1. Source Restatement Check
- Verbatim conjecture (`final.tex` §3, L599–602) matches `TARGET.md` and `COUNTEREXAMPLE.md`: *"We conjecture that the reverse implication does hold for safety properties (see, for example, [BK08, Definition 3.22] for a formal definition of safety property). However, so far we have only been able to prove it for invariants."*
- Verified exact definitions from `final.tex`: PTS (outgoing probability sum `1`, `prob : T -> (0, 1]`), search `T ⊆ T_S`, `S'` extends `T` of `S` (fixing `s_0`, `source`, `target`, `prob`, `label(source(t))`, `label(target(t))` for all `t ∈ T`), `trace_S`, `B_S^e`, `ℬ_{S'}^{¬φ}(T) = ⋃ {B_{S'}^e | e ∈ T^* ∧ ∀e' ∈ B_{S'}^e: e' ⊨_{S'} ¬φ}`, `prog_S(T, ¬φ)`, and `def:violation` (`T` has not found a violation of `φ` iff `∃ S'` extending `T` s.t. `∀ e ∈ Exec_{S'}: e ⊨_{S'} φ`).

## 2. Proof Audit (`COUNTEREXAMPLE.md`)
- **Primary counterexample (§1–§2):** 6-state, 8-transition PTS `S` (all probabilities in `{1/2, 1}`, summing to `1` at every state), connected 4-transition BFS search `T = {t_{01}, t_{02}, t_{13}, t_{23}}` with pairwise distinct labels on `{s_0, s_1, s_2, s_3}`, and `φ = □(a → ○○ a) ∧ □(b → ○○ b) ∧ □¬(a ∧ b)` over `AP = {a, b, c}`.
  - **(A) Safety:** Every word violating `φ` fails at some index `i`, giving a bad prefix of length `i + 1` (for `{a, b}`) or `i + 3` (for `a → ○○ a` / `b → ○○ b`) with no extension in `φ`. Exact per `[BK08, Def. 3.22]`.
  - **(B) Violation found (`def:violation`):** Any `S'` extending `T` has `∑_{source(t)=s_3} prob(t) = 1`, hence some transition `t` leaving `s_3` and infinite continuation `t_4 t_5 ...`, yielding both `e_1 = t_{01} t_{13} t t_4 t_5 ...` (`∅ {a} {c} L ...`) and `e_2 = t_{02} t_{23} t t_4 t_5 ...` (`∅ {b} {c} L ...`) in `Exec_{S'}`. All 4 cases of `L ∩ {a, b}` (even with arbitrary extra propositions `AP_{S'} ⊇ {a, b, c}`) violate `φ`. Airtight.
  - **(C) `prog_S(T, ¬φ) = 0`:** `S` itself extends `T`. The 5 execution prefixes in `T^* ∩ pref(Exec_S)` are `{ε, t_{01}, t_{02}, t_{01} t_{13}, t_{02} t_{23}}`; `e_1^* = t_{01} t_{13} t_{34} t_{44}^ω` (`∅ {a} {c} {a}^ω ⊨ φ`) lies in `B_S^ε, B_S^{t_{01}}, B_S^{t_{01} t_{13}}`, and `e_2^* = t_{02} t_{23} t_{35} t_{55}^ω` (`∅ {b} {c} {b}^ω ⊨ φ`) lies in `B_S^{t_{02}}, B_S^{t_{02} t_{23}}`. Every other `e ∈ T^*` gives `B_S^e = ∅`. Thus `ℬ_S^{¬φ}(T) = ∅`, `μ_S(ℬ_S^{¬φ}(T)) = 0`, and `prog_S(T, ¬φ) = 0`. Airtight.
- **1-AP variant (§3):** `AP = {a}`, `φ_1 = □(a ↔ ○○ a)`, `t_{43}: s_4 -> s_3`, `t_{53}: s_5 -> s_3`. `e_1^*` (`∅ {a} (∅ {a})^ω`) and `e_2^*` (`∅^ω`) both satisfy `φ_1` and cover all 5 prefixes; any `t` leaving `s_3` forces `e_1` (`a ∉ L`) or `e_2` (`a ∈ L`) to violate `φ_1`. Airtight.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** ([check_cb12.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_cb12.py)), written independently before reading `verify.py`, run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `PRIMARY_OK prefs=5 label_subsets=16 prog=0` (exhaustive over `T^*` of length `≤ 5` and all `2^4` subsets of `{a, b, c, d}`)
  - `ONE_AP_OK prog=0`
  - `CLEANROOM_CB12_ALL_OK`
- **Finder's `verify.py` audit:**
  - Read in full (231 lines). AST audit: `imports: ['ast', 'builtins', 'fractions:Fraction']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Executed `.venv/bin/python -B -W error -u targets/cormie-bowins-1207.0870-safety-progress/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`AST_CLEAN lines=231`, `PRIMARY_COUNTEREXAMPLE_OK prefixes=5 label_cases_violated=8 prog=0`, `ONE_AP_VARIANT_OK prefixes=5 label_cases_violated=2 prog=0`).

## 4. Nits
None.

## 5. Gate 2 Residuals
- Check `S2` / `OA` citers of `10.4204/EPTCS.85.3` once unthrottled, `10.1109/gas.2013.6632584`, `10.4204/EPTCS.312.1` (Aldini 2020), and any York University MSc thesis / follow-up papers by Cormie-Bowins, Zhang, or van Breugel on progress measures for probabilistic LTL model checking.
