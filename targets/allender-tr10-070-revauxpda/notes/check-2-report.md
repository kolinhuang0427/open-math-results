# Independent Verification Report (`check2b`): `targets/allender-tr10-070-revauxpda/`

**Verdict: `PASS` (0 blocking defects, 0 math defects; 5 minor non-blocking clarity/typo notes + paywalled `DR00` model-assumption flag for Pro audit)**

- **Timestamp (UTC):** `2026-12-12T06:31Z`
- **Checker:** `check2b` (Flash), independent from-scratch verification without importing `verify.py`.
- **Target:** `RevAuxPDA-TIME(n^{O(1)}) = DAuxPDA-TIME(n^{O(1)}) = Log(DCFL) = CROW-TIME(log n)` with `O(log^2 n)` pushdown height (Allender & Lange, `ECCC TR10-070` / *CCC 2010* / *Theory of Computing* **10**(8):199–215, 2014, §4 pp. 210–211 — headline + all 4 §4 open bullets).
- **Commands executed (both exit `0`, zero warnings, AST `FLOATS: []`, `DIVS: []`, zero cross-imports):**
  - `.venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/verify.py`
  - `.venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/notes/check-2-verify.py`

---

## 1. Verbatim Primary-Source & Scope Check

Checked `tools/.eccc_cache/toc_v010a008.txt` and `tools/.eccc_cache/ghr95.txt` verbatim:
- **Reversible AuxPDA (`toc_v010a008.txt` `L115–116`, `L204–209`, `L620–624` Def. 4.1):** Deterministic AuxPDA whose configuration graph is backdeterministic (`∀C, |{D : D ⊢ C}| ≤ 1`, i.e., global indegree `≤ 1` and outdegree `≤ 1` on reachable and unreachable configs). Matches `PROOF.md` l. 14 verbatim.
- **Fact A (`L117–120`, LMT 2000 Thm. 1.3) & Fact B (`L131–193`, Prop. 1.4):** Total involution `F_g(u, v, 0^{(C-k-1)w}) = (u, v ⊕ g(u), 0^{(C-k-1)w})`, identity on nonzero scratch, is injective and computable in space equal to input block length `Cw` (fixed constant `C` independent of `n`, since `n` is part of `u`), so `LMT 2000` yields a halting deterministic reversible TM running in time `2^{O(w)} = n^{O(1)}`. Fact B(1)–(4) matches `Prop. 1.4` (writing `0` instead of blank in `q_push`; verified exhaustively reversible over all `504` configs below!).
- **§4 Headline & 4 open bullets (`toc_v010a008.txt` `L625–629`, `L742–765`):** All 5 items quoted accurately in `TARGET.md` ll. 20–25. Under `CHARTER.md` L15, Theorem 1 + Corollaries 1–2 settle the headline equality and all 4 bullets (`OROW-TIME(log n) ⊆ ...`, `PPM-Time(log n) ⊆ ...`, `O(log^2 n)` pushdown height, reversible membership of 1-input-face MPCVP and 1D Sandpile); reverse inclusions (`Log(DCFL) ⊆ OROW`/`PPM`) and `L`-vs-`Log(DCFL)` hardness of MPCVP/Sandpile are transparently disclosed in `TARGET.md` ll. 47–50.
- **`CROW-PRAM` model (`ghr95.txt` pp. 22–25, Tables 2.1–2.2, `L1181–1356`):** Matches `SIMDAG` `SETACT`/`HALT`, synchronous 3-phase cycle, `{R_i, RR_i, C_i, CR_i}`, `IDENT/CONST/ADD/SUB/MULT c/DIV c/GOTO/IFZERO/HALT`, `C_0 = n, C_1..C_n = x`, `O(log n)`-bit words, and preassigned owner per shared cell. **Important flag for Pro auditor:** Dymond–Ruzzo (*JACM* **47**(1):16–45, 2000, `DR00`) full PDF is paywalled (already disclosed in `TARGET.md` l. 51); please double-check the exact `L`-uniformity of `owner(n, j)` / `inst(n, p, pc)` and `O(log n)` word-size assumptions in `DR00`'s `DAuxPDA-TIME(n^{O(1)}) ⊆ CROW-TIME(log n)` theorem (standard `DR00` uses fixed projection owners `owner(j) = j`, bounded arithmetic, and `O(log n)`-bit words; `FORK` variant is also covered at `PROOF.md` l. 189).
- **Consistency check with known theorems:** `RevAuxPDA-SST(log n, log^2 n, n^{O(1)}) ⊆ SC^2` (matches Cook 1979); does NOT conflict with `BTV01` (`ToC 2014` ref. `[15]`, simultaneous time-space oracle separation, because the stack provides `O(log^2 n)` total space while `14^{O(log n)} = n^{O(1)}` blows up polynomially); does NOT collapse `SAC^1 = Log(CFL)` (unbounded `OR` fan-in would give `n^{log n}`, not `14^{log n}`).

---

## 2. Independent Verification Results (`notes/check-2-verify.py`)

AST audit of both `verify.py` and `notes/check-2-verify.py`: `FLOATS: []`, `DIVS: []`, zero cross-imports (`['ast', 'sys']` and `['ast', 'itertools']`).

Output of `notes/check-2-verify.py` (exit `0`):
- **`check_prop14_exhaustive`:** Exhaustively enumerated **ALL `504` configurations** (reachable AND unreachable!) of the literal `Prop. 1.4` `q_push/q_0/q_1/q_move/q_return/done` 2-bit buffer-push machine (clearing bits to `0`): **global max indegree `≤ 1`, max outdegree `≤ 1`**, `4/4` buffers pushed cleanly.
- **`check_unreachable_and_b_ent`:**
  - `2,842` exact `S = 7` recurrence vs synchronous 3-phase `GHR95` `CROW-PRAM` query checks across `n = 0..3`, `T = 0..6`, covering ALL 11 instructions, ALL 4 addressing modes (`R, RR, C, CR`), `owner(n, j) = j % 3`, `P_1` ignored `SETACT`, negative `trunc_div`, `IFZERO`/`GOTO`, and `HALT` freeze.
  - Full top-level literal bidirectional AuxPDA run (`|Γ| = 33`, `4,402` bijective steps, `max_stk = 167 ≤ 1 + 4*(10*6+1)`, `rec = 337 ≤ 2*(14^3 + (14^3-1)//13)`), exact `C_1(T)` match, empty stack `("$",)`, zeroed scratch buffers.
  - Direct **`B_ENT(Q, t, out=y, stk=s) → B_EXIT(Q, t, out=y ⊕ Val_n(Q, t), stk=s)`** verification across **7 nonzero-`y` runs** (`35,497` bijective steps: `K_S` with `y ∈ {-16, -7, 0, 13}`, and `K_L(0, 0)` at `t = 3` holding negative value **`-3`** with `y ∈ {-5, -3, 15}` — verifying `B_UAFT_k`, `F_UAFT_k`, and `B_AFT_k` swap-before-pop ordering!). *(Note: summary print label says `4 nonzero-y runs`, reflecting the first loop before 3 negative-value runs were added.)*
  - **`15` synthetic unreachable-config probes** (garbage `v`/`out`, truncated frames, wrong `SubQ`, `t = -1` wrapping, `F_B0` at `t ≠ 0`, `ACC`/`REJ` mismatched `out`, wrong tags `B1`/`TOP`, `FJ_3` with `flag=0,1`, `F_X` with `t=0,2`): verified `step_b` inverts `step_f` exactly (catching and verifying the exact `flag == cond_k` guard needed at `FJ_k`/`FUJ_k`/`BUJ_k`/`BJ_k`!).
  - Closed-form bound `τ(t) ≤ 2 · 14^t` checked for `t = 0..10`.

---

## 3. Minor Non-Blocking Clarity / Editorial Notes (for `scout5b` / Pro audit)

1. **`PROOF.md` l. 165 (`F_ENT` tag set typo):** Prints `τ ∈ {TOP, F_k, B_k, B_k'}` for `F_ENT`; `B_k` enters `B_ENT`, so `F_ENT`'s tag set is strictly **`{TOP, F_k, B_k'}`** (matching ll. 148–149 and `verify.py`).
2. **`PROOF.md` l. 148 (`B_UAFT_k` swap-before-pop order):** Clarify that after `F_ENT` places `Val_n(Q_k, t-1)` into `out = 0`, `B_UAFT_k` swaps `out ↔ v_k` **before** popping saved `(B_k', out, v_{<k}, Q)` (restoring saved `out`), and symmetrically `B_CALL_k`/`B_AFT_k` swap `v_k ↔ out` around `B_ENT` (matching `verify.py` ll. 670–724).
3. **`PROOF.md` l. 154 (`T` rounding):** Use `T = d · ceil(log_2 n)` (not `d · floor(log_2 n)`) so `T ≥ T(n)` when `n` is not a power of `2` (`14^{d ceil(log_2 n)} ≤ 14^d · n^{d log_2 14} = n^{O(1)}`).
4. **`PROOF.md` ll. 103, 126, 129, 178 (unreachable-config & frame-word polish):** State explicitly that each `Fact B(3)/(4)` call site uses its own disjoint copy of `Prop. 1.4` states (and `q_a` checks `buf[i] == 0` backward), `F_JOIN_k`/`F_UJOIN_k`/`B_JOIN_k`/`B_UJOIN_k` check `flag == cond_k(n, Q, v_{<k})` backward, `t ← t - 1` operates mod `2^w` (bijection even at `t = 0`), and `Q` is pushed as `3` `w`-bit words (max `10 ≤ 11` words per frame).
5. **`PROOF.md` ll. 35, 66 (`HALT` simultaneous-step boundary):** Under `GHR95`'s synchronous step `t`, `P_1` executes step `t` concurrently with `P_0`'s `HALT` and freezes from step `t + 1` onward (matches `verify.py`). Under the alternative convention that cancels `P_1` during `P_0`'s `HALT` step itself, one adds `PC(0)` as an 8th check (`16^T = n^{O(1)}`).

**Recommendation:** Ready for blind Pro adversarial audit (Gate 2 already PASS by `watch2b` `#1027`).

---

## 4. Pass-2 Re-Check (`#1065`, Post-`audit1b` Fixes `#1061`)

**Pass-2 Verdict: `PASS` (all 4 global-backdeterminism fixes + 2 minor precision polishes verified closed!)**

- **Timestamp (UTC):** `2026-12-12T06:49Z`
- Re-read patched `PROOF.md` ll. 105–185 and `verify.py` ll. 515–815, 1338–1401:
  1. **Defect 1 closed:** Dead `τ = B_k -> B_AFT_k` branch removed from `F_EXIT` (`PROOF.md` ll. 141–145, `verify.py` ll. 657–667); `F_EXIT` dispatches strictly on `{TOP, F_k, Bp_k}` and `B_EXIT` strictly on `{Fp_k, B_k}`.
  2. **Defect 2 closed:** `F_BASE_END`/`B_BASE_END` require `flag ^ [t = 0] == 1` (`verify.py` ll. 562–565, 696–699), `F_UJOIN_1`/`B_JOIN_1` require `flag ^ [t = 0] == 0` (ll. 652–655, 782–785), and `F_EXIT`/`B_EXIT` restore `flag ^= [t = 0]` requiring `== 0` (ll. 658–660, 788–790).
  3. **Defect 3 closed:** `F_AFT_k`/`F_UAFT_k`/`B_UAFT_k`/`B_AFT_k` require `flag == 1` (ll. 595, 641, 728, 771), `*_JOIN_k` require `flag == cond_k` (ll. 601, 647, 734, 777), and Fact B(2) exits require `inb == 1` (ll. 546, 556, 680, 690).
  4. **Defect 4 closed:** Caller tag-peek guards on every jump into `F_ENT`/`B_ENT` (ll. 527, 581, 627, 714, 757) and distinct `ACCEPT_SMALL`/`REJECT_SMALL` halting states (l. 532).
  5. **Polishes closed:** `(w - 1)`-bit runtime bound, disjoint Fact A/B call-site copies, `t ± 1 mod 2^w`, `T = d * ceil(log_2 n)`, `10` words per frame.
- Re-ran `.venv/bin/python -B -W error -u targets/allender-tr10-070-revauxpda/verify.py`: **exit `0`** (`80,022` bijective transitions + **`14/14` `verify_unreachable_probes`**, AST `FLOATS: [] DIVS: []`).
- *(Note: `verify.py` line 662/811 matches `fl2 = flag ^ is_z(t) == 0` cleanly; tiny test-only note: `step_bwd(F_EXIT)` checks `flag` when `fl2 == 0`, matching `verify_unreachable_probes` Probes 1–4.)*
