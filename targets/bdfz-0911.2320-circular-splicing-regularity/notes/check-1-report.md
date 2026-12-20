# Independent Mechanical & Statement Check — `bdfz-0911.2320-circular-splicing-regularity`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (5 minor non-blocking notes below)
- **Target:** `targets/bdfz-0911.2320-circular-splicing-regularity/`
- **Primary sources verified verbatim (cached `.src`):**
  - `tools/.arxiv_cache/eprint/0911.2320.src` (`circjDCM09proc.tex` L1–45, L310–490; Bonizzoni–De Felice–Zizza, *EPTCS* **9**(3):25–37, 2009): exact Păun circular splicing definition (L328–343), no self-splicing (L350–351), `C(Fin, Fin)` (L369–373), non-reflexivity (L386), WLOG symmetry (L387–404), and open problem (L474–477: *"We do not even know if, given $L$ in $C(Fin,Fin)$, it is decidable whether $L$ is regular."*).
  - `tools/.arxiv_cache/eprint/1510.01574.src` (single gzipped `.tex`, L1–60, L200–240, L790–890; Boasson–Bonizzoni–De Felice–Fagnot–Fici–Zaccagnino–Zizza, Oct 2015): non-reflexive, no self-splicing (L801–804), Problem `[P1]` (`\label{P1}`, L824–828), summary table (`alphabetic`: `?`, `Card(A)=1`/`marked`/`complete`: `yes`, L858–864).
  - `tools/.arxiv_cache/eprint/1102.0947.src` (`splicing.tex` L240–340, L430–500, L615–725; Berstel–Boasson–Fagnot, *TCS* **436**:2–22, 2012): Theorem `\ref{theodecidable}` (L626–630, circular extension L706–708) and open-problem Remark (L710–716).

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** `PROOF.md` settles the full decision problem of `0911.2320v1` L476–477 and Problem `[P1]` of `1510.01574` L824–828 (plus the circular half of `1102.0947v1` Remark L710–713): deciding regularity (and simultaneously finiteness) of $L(S) \in C(\mathrm{Fin}, \mathrm{Fin})$ is **$\Sigma^0_1$-complete** (hence undecidable), with hardness holding for a fixed finite alphabet $\hat{\Sigma}$ and fixed finite symmetric non-reflexive rule set $\hat{R}$ (and identical generated language whether self-splicing is forbidden or allowed).
- **Model fidelity:** Exact match on `0911.2320v1` L335–338 ($w' = u_2 x u_1, w'' = u_4 y u_3 \implies w = u_2 x u_1 u_4 y u_3$), explicit symmetry (WLOG by L387–399; so hardness holds for both symmetric and arbitrary finite systems), non-reflexivity (L386), no self-splicing (L350–351; and Lemma 4(2) also rules out self-splicing matches), and `Lin(L)` regularity (L313–316). Problems P2 and P3 of `1510.01574` are explicitly excluded.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bdfz.py`  
Command: `.venv/bin/python -B -W error -u .../check1_bdfz.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]`

1. **Lemma 4 (Zero-Cross-Splicing Circular Lift) on independent non-2CM system + negative controls:**
   - Toy cyclically stutter-free flat system (`|L_F_br|=36`, `|D|=7`, 6 rules incl. boundary rules at `[` and `]`): full unshortcutted symmetric Păun circular BFS gives `|L_C|=43`, exact equality `L_C == {~phi(w)} U D_circ`, `0` self-splicing matches, `0` multi-bracketed words, exact `Lin(L_C) ∩ K_pin == phi(L_F_br)`.
   - Negative control 1 (stuttered `cc` word under Lemma 4): cross-splices immediately (`max_brackets=5`).
   - Negative control 2 (un-lifted raw rule `a#b $ eps#c` on stutter-free word): cross-splices immediately (`raw_cross_splice=True`).
2. **Lemma 1 (6-prime deterministic 2CM wrapper `U'`):**
   - Independent implementation of `COPY_2_TO_1`, `MUL(p)`, `DIV_IF_EXACT(p)`, `DIV_OUT(p)`, `CONVERT(p, q)`, `COPY_3_TO_5_13`, and `wrap_2cm`.
   - Verified `M_halt0` (`n=0,1,2`), `M_halt1` (`INC1, INC2, DEC1(+), DEC2(+), HALT`, `n=0`, exact sums `{2,4,8,16}` and `(2^k,2^k)` for `k=0..3`), `M_zero` (`DEC1(0), DEC2(0), HALT`, `n=0`, exact sums `{2,4}`), and `M_even` (`n=0` halts, `n=1` diverges visiting `(3,3)` and `(6,6)`, `n=2` halts), plus `(2^i+2^j)*3^n = 2^m*3^n (m>=1) <=> i==j` for `0<=n<=4, 0<=i,j<=6`.
3. **Lemma 2(3) & Theorem 1 global parse uniqueness:**
   - Independently reconstructed `C_1`, `C_2`, and all 13 `CTRL` token classes from `PROOF.md` §4 (`Ms=4`): `|C1_t|=50`, `|C2_t|=50`, `|CTRL_t|=1589`; all internally stutter-free; exact `First`/`Last` sets match `PROOF.md` L114–116 verbatim; all 4 boundary intersections strictly empty.
   - Enumerated **all** parses (not first-match) across `36 × 4 = 144` representative `u_i v_j` shapes over all 13 `CTRL` kinds: exactly `1` parse (`a_main(s_eq)` at `len(c1_body)`) in every case (`0` competing parses).

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=1357 floats=[] divs=[] pows=[] imports=[(44, ['ast']), (45, ['deque'])] bad_names=[1346]` (L1346 is `isinstance(node.value, float)` inside `ast_hygiene_check()`).
- **Run:** `.venv/bin/python -B -W error -u targets/bdfz-0911.2320-circular-splicing-regularity/verify.py` → **exit `0`** (42s), `ALL VERIFICATION CHECKS PASSED.`
- **Code review of `run_true_paun_circular_bfs` (L861–965) & `check_sf_word_state` (L710–737):**
  - `run_true_paun_circular_bfs` genuinely checks all ordered pairs `(W', W'') ∈ L × L` (including `(W, W)`), all cyclic rotations indexed losslessly by `(u1[-1], u2[0])` and `(u3[-1], u4[0])` (all handles non-empty), explicit symmetric rule pairs, `multi_br`, `donor_donor`, and `self_sp` counters, with `require_exhaust=True` for all 6 halting machines (`M_d1z`, `M_d2z`, `M_d1p`, `M_i1d1`, `M_i2d2`, `M_i2i2`).
  - `build_stutter_free_flat` rule macros (`J`, `B`, `S1`, `D1`, `S2`, `D2`, `I`), `build_cell_tables`, `allowed_ctrl_templates`, and `stale_fe_count_c1/c2` align with `PROOF.md` §4–5; all reported counts (`72,152` `psi_checks`, `M_loop_d1_c1` `18,249` flat words / `63,700` checks, etc.) match raw output verbatim.

## 4. Minor Non-Blocking Notes (for Audit Awareness)

1. **Bracket shorthand (`PROOF.md` L99, L104, L143, L146, L164):** Prose writes `$w = [s]$` with `$s \in D^*$` (meaning literal `[` + `s` + `]`, consistent with L84, L100, L120 `]–[`, and L164 `][`).
2. **Handle-order convention in cited `1102.0947v1` Thm `\ref{theodecidable}` (`PROOF.md` L31):** `1102.0947v1` `splicing.tex` L486–489 writes `v~ = (γ y δ)~` instead of `(δ y γ)~` as in `0911.2320v1` L336–338; swapping `u_3 ↔ u_4` converts between the two conventions without changing `L(S)`, so Thm `\ref{theodecidable}` applies verbatim (and `ε` is handled separately at `1102.0947v1` L634–636; neither paper allows self-splicing).
3. **`(I3)` phrasing & `B3` omission in L180 (`PROOF.md` L100, L180):** In `(I3)`, *"with zero $\mathsf{A}$ cells"* attaches to `E^m P^r` (not `W P^r`, where `W` may contain `A` cells). In L180, noting explicitly that `B3_0`/`B3_B1B2` always omit `b_{t+1}` (`k >= 1`) immediately excludes matching `a_{s_eq} u_b` across `CTRL`–`C_2`.
4. **`verify.py` L994–995 & L1346:** In `M_halt1(n=0)`, `eq_visits=34` (`3+5+9+17`) visits `(8,8)` too, though L994–995 only asserts/prints `k=0,1,2`; L1346 hits `bad_names` solely due to `isinstance(node.value, float)` in `ast_hygiene_check()`.
5. **Unfetched VoR PDFs:** `EPTCS 9(3)` and `TCS 436` publisher PDFs were not downloaded; primary statements/definitions were verified against the cached arXiv `.src` tarballs (`0911.2320.src`, `1102.0947.src`, `1510.01574.src`).
