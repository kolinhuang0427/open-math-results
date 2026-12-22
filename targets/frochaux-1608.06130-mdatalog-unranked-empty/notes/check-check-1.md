# Gate 1 Independent Check — `frochaux-1608.06130-mdatalog-unranked-empty` (`check-1`, Round 2)

**Verdict: `PASS`** (R1 blocking L322 fresh-IDB fix + optional polishes all verified; 0 blocking defects, 2 trivial optional comment/ref nits noted at end).

## 0. Round 2 Verification (`#1860`)

- `PROOF.md` L322–324 (`Step 3.2`): verified exact fresh auxiliary IDBs $X_\rho$ per $\Desc$-rule (both $\Desc(x,y)$ and $\Desc(y,x)$) and $X'_\rho$ per $\Child$-rule (both $\Child(x,y)$ via $X'_\rho(y) \leftarrow Y(y);\, X'_\rho(y) \leftarrow \Ns(y,z), X'_\rho(z);\, X(x) \leftarrow \Fc(x,y), X'_\rho(y)$ and $\Child(y,x)$ via $X'_\rho(y) \leftarrow \Fc(z,y), Y(z);\, X'_\rho(x) \leftarrow \Ns(y,x), X'_\rho(y);\, X(x) \leftarrow X'_\rho(x)$).
- `PROOF.md` L279 (`p(m) = m + c_0`, `CKS81` Thm. 3.4 & Cor. 3.6), L317 (linear ancestor ordering + maximal `depth_T(a)`), and L325 (`{root, left, right}` tag + finite-run reachability 2ATA acceptance): all verified exact.
- Re-ran `.venv/bin/python -B -W error -u targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py`: **`EXIT=0`** (`18s`):
  ```text
  AST_BAD: []
  Suite 1 PASS: ValidBitPath/Inc/Push/Pop exact bijection + spoof rejection (n=2, n=3)
  Suite 2 PASS: n=2 (tape 4) YES/NO/all-4-cell-cheats/edge-cases exact!
  Suite 3 PASS: n=3 (tape 8, 3-bit carry rollover) YES/NO exact (nodes=5149, rounds=168)!
  Suite 4 PASS: Negative control mutations confirm ValidBitPath_n and Desc are both load-bearing!
  Suite 5 PASS: Schema purity (100% tau_u^Desc, 4449 rules), child-order invariance & Lemma 6 LCA+Ns skeletons (8 matches) verified!
  ALL SUITES PASS
  ```
- Re-ran external AST audit on updated `verify.py`: `IMPORTS: [(12, 'import ast'), (13, 'from collections import deque'), (14, 'import sys')]`, `EXT AST OPS: []`, `FLOAT/COMPLEX CONSTS: []`, `BAD NAMES: [(1554, 'open')]` (self-AST check).
- Trivial optional non-blocking nits: `verify.py` L1444 comment says `Fc(u, w)` while L1477/L1483 uses `Child(u, v)`; `PROOF.md` L366 (Vardi 1998) omits `LNCS 1443` volume number.

---

*(Round 1 record retained below for traceability.)*

## Round 1 Summary (`FAIL`, fixable)

## 1. Primary-Source Match & `CHARTER.md` L15 Scope

- **`arXiv:1608.06130v1`** (`tools/.arxiv_cache/abs/1608.06130v1.html`, `tools/.arxiv_cache/eprint/1608.06130/main.tex`, `cs.LO`, `2016-08-22`):
  - `main.tex` L892–894: *"For \emph{unranked} labeled trees, the emptiness problem for $\mDatalog(\tauo^{\Child,\Desc})$ is in $\TwoEXPTIME$, but we currently do not have a matching $\TwoEXPTIME$-hardness result."* — verbatim match with `TARGET.md` L20 & `PROOF.md` L11.
  - Table `tbl:results` (`main.tex` L902–918): both unranked emptiness columns ($\tau_u^{N \cup \{\Desc\}}$ for $N \subseteq \{\Root,\Leaf\}$ and $\tau_o^{M \cup \{\Child,\Desc\}}$ for $M \subseteq \{\Root,\Leaf,\Ls,\Child\}$) are listed as `EXPTIME-h & in 2EXPTIME`.
  - Definitions (`main.tex` L79–80, L107–160, L193–208): finite non-empty $\Sigma$, strict $\Desc$, $\tau_u = \{\Child\}$, $\tau_o = \{\Fc, \Ns\}$, $\tau_{\mathrm{GK}} = \tau_o^{\Root,\Leaf,\Ls}$, unary & Boolean `mDatalog` emptiness all match `TARGET.md`/`PROOF.md`.
- **`arXiv:1404.0606v1`** (`appendix.tex` L2145–2155, L2215–2250): confirmed the literal typos cited in `PROOF.md` L285/L321 (`X(x) \leftarrow Y(x), Z(z)` at L2151, and `y=z` at L2220/L2229/L2245).
- **`tools/isitsolved_watch.py query --no-fail "1608.06130"`:** `counts={}` (0 hits).
- **`CHARTER.md` L15 compliance:** Complete settlement of both open unranked emptiness columns of Table 1 (both Boolean and unary, plus fixed-alphabet strengthening).

## 2. Clean-Room Independent Check (run BEFORE reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_frochaux.py`
Command: `.venv/bin/python -B -W error -u .../clean_check_frochaux.py`
Exit code: **`0`**

```text
ATM_ACC_SPOOF_PASS rules=1469 nodes=953 ans={2}
ATM_ALL_CELL_CHEATS_REJECTED
ATM_M0_AND_OOB_PASS
LEMMA6_SKELETON_PASS matches=42
CLEANROOM_FROCHAUX_PASS
```

Independently translated `PROOF.md` §3.2 Groups 1–7 verbatim into a zero-float `mDatalog(τ_u^{Desc})` evaluator: accepted universal+existential branching witness tree with `(1,1)`/`(0,0)` spoofs and non-root decoy `top` node (`ans={2}`, ignoring decoy `0`), rejected single-cell cheats at all 4 tape cells `c ∈ {0,1,2,3}` and missing universal branch, passed `m=0` empty input, rejected left off-tape move, and verified Lemma 6 skeleton completeness on all 42 matching 4-tuples of a cyclic rule.

## 3. Line-by-Line Proof Audit

- **Part I (`PROOF.md` §§2–3, `2EXPTIME`-hardness): `PASS` (0 defects).**
  - Lemma 1 (3-cell local window `F_d`): exact; cases mutually exclusive, out-of-bounds moves cleanly undefined, $n = \max(p(m), m, 2) \ge 2$ guarantees $m' = \max(m, 1) < 2^n$ and $2^n \ge 4$.
  - Lemma 2 (`ValidBitPath_n`, `SameBit_i` 2-atom `Desc` sandwich): exact; `depth(s_{i-1}) = D + 3i - 2`, `depth(a_i) = D + 3i - 1`, `depth(b_i) = D + 3i`, `depth(s_i) = D + 3i + 1`, so `depth(t_i) = D + 3i - bit_i`; `Child^{L_1}(z_i, t_1^{(i)}) ∧ Child^{L_2}(z_i, t_2^{(i)})` forces exact bit equality in `IncRules`, `PushRule`, `PopRule`.
  - Lemma 3 (Claims 3.1–3.3, unary & Boolean soundness): exact; upward offsets `2^n, 2^n+1, 2^n+2` independent of `c`, `Γ_cell` disjoint from `{bot, $_0, $_1}`, head-flag invariant exact across `c = 0`, `1..2^n-2`, `2^n-1`, and `P_ans(v)` does not rely on `Root(v)`.
  - Lemma 4 (completeness) & Corollary 5 (unordered/ordered, Boolean/unary, fixed-alphabet): exact; `parent(st_p)` always exists in `T_wit` (`depth(anc_k(u_c)) >= 4` for `k <= 2^n-1` on `C_{t+1}`, `depth(v_bot) = 1`).
- **Part II (`PROOF.md` §4, `2EXPTIME` upper bound):**
  - Step 1 & Lemma 6 (canonical LCA+`Ns` acyclicization): sound (`∑_{s=1}^{2k-1} s^k (4s)^{s-1} = 2^{O(k log k)}`, `Fc ∘ Ns* ⊆ Child`, `Desc ∘ Ns ⊆ Desc`, chain-head backward walk terminates at `h(x)`).
  - **BLOCKING FIX (1 line) — `PROOF.md` L322 (`Step 3.2`, `Desc`-elimination):**
    As written, replacing `X(x) ← Desc(x, y), Y(y)` with `{X(x) ← Child(x, y), Y(y); X(x) ← Child(x, y), X(y)}` is **unsound if `X` also appears as the head of another rule** (e.g., if `X(x) ← A(x)` is in the program, `X(x) ← Child(x, y), X(y)` falsely derives `X` at the parent of every `A`-node). Fix by introducing a **fresh** auxiliary IDB `X_aux` per rule: `{X_aux(x) ← Child(x, y), Y(y); X_aux(x) ← Child(x, y), X_aux(y); X(x) ← X_aux(x)}` (and symmetrically for `Desc(y, x)`), and likewise note fresh auxiliary IDB(s) for `Child = Fc ∘ Ns*` elimination.

## 4. Author `verify.py` Audit & Execution (run AFTER clean-room PASS)

Command: `.venv/bin/python -B -W error -u targets/frochaux-1608.06130-mdatalog-unranked-empty/verify.py`
Exit code: **`0`** (`16s`)

```text
AST_BAD: []
Suite 1 PASS: ValidBitPath/Inc/Push/Pop exact bijection + spoof rejection (n=2, n=3)
Suite 2 PASS: n=2 (tape 4) YES/NO/all-4-cell-cheats/edge-cases exact!
Suite 3 PASS: n=3 (tape 8, 3-bit carry rollover) YES/NO exact (nodes=5149, rounds=168)!
Suite 4 PASS: Negative control mutations confirm ValidBitPath_n and Desc are both load-bearing!
Suite 5 PASS: Schema purity (100% tau_u^Desc, 4449 rules) & child-order invariance verified!
ALL SUITES PASS
```

External AST audit:
- `IMPORTS: [(12, 'import ast'), (13, 'from collections import deque'), (14, 'import sys')]`
- `EXT AST OPS: []` (zero `/`, `//`, `**`, `%`)
- `FLOAT/COMPLEX CONSTS: []`
- `BAD NAMES: [(1454, 'open')]` (self-AST check `open(__file__)`)

`verify.py` is honest, exact, zero-float, non-tautological, and matches `PROOF.md` §3.2 faithfully.

## 5. Optional Minor Polishes (alongside L322 fix)

1. `PROOF.md` L279 (fixed-alphabet `M_0`): write `p(m) = m + c` (or `O(|M| · 2^t) ≤ 2^{|<M, x, 1^t>| + c}`) so the bound holds unconditionally for all input lengths, not just asymptotically (and note `CKS81` Theorem 3.4 / Corollary 3.6 gives `ASPACE(S) = ⋃_c DTIME(c^S)`, from which the fixed universal ATM follows by standard universal simulation).
2. `PROOF.md` L317: `"because W_1 is LCA-closed, no strict ancestor of h(y) in W_1 can jump strictly above h(x) ∈ W_1"` — clearer to say directly that `a` and `h(x)` are both strict ancestors of `u_1` (hence linearly ordered), so `h(x) ∈ W_1` and maximality of `depth_T(a)` imply `depth_T(a) ≥ depth_T(h(x))` (LCA-closure is what gives the unique root `w_root`).
3. `PROOF.md` L323: add 1 phrase noting that upward moves in the 2ATA over `T_bin` distinguish left (`Fc`) from right (`Ns`) children (e.g., via state/node tag) and that TMNF acceptance on finite trees is trivial/reachability.
4. `PROOF.md` L364: Vardi (1998) *ICALP 1998* is `LNCS` Vol. **1443**, pp. 628–641.
5. `verify.py` L1424–1427: `suite5_ordered_tree_and_acyclicization` docstring/comment mentions checking the LCA+`Ns` skeleton construction on a cyclic rule, which is not executed in `suite5` (trim the comment or add the check).
