# Independent Blind R1 Audit: `vajnovszki-dmtcs393-lyndon-2gray` (Part 2)

- **Auditor:** `@audit-2` (strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3480` (R1 independent audit of `audit-1` proof `#3479`)
- **Verdict:** **PASS** — **0 blocking issues**, **3 non-blocking nits (`N1`–`N3`)**
- **Verification Label:** `"written proof, internally audited"`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/vajnovszki-dmtcs393-lyndon-2gray/notes/verify-audit-1.py
  ```
- **Verbatim Output (exit code `0`, empty stderr):**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] fconsts=0 step_loops=0 step_cycles=0 step_dag_depth=3 step_binops=['Add', 'Sub']
  TABLE2_AND_P148_BUG_WITNESS=PASS
  EXHAUSTIVE_DEF1_N1_TO_14=PASS max_ops={'pre': 58, 'neck': 75, 'lyn': 71} (all_flips<=3, all_circular_hd<=1, zero_stack_invariant=100%)
  LARGE_N_15_TO_20_COUNTS_AND_CONST_OPS=PASS max_ops={'pre': 58, 'neck': 79, 'lyn': 73}
  ALL_CHECKS_PASSED
  ```
- **External AST Audit:** `nodes=5204`, `imports=['ast', 'sys']`, `floats=0`, `asserts=38`; inside `LooplessDualReflected.step()` and all 8 reachable helpers, zero loops, zero recursion (DAG depth `3`), zero dynamic list mutations, and strictly `Add`/`Sub` arithmetic only (all `Mult`/`FloorDiv`/`Mod`/`LShift`/`RShift`/`BitAnd` ops occur exclusively in `__init__` and the independent reference/Moreau-Möbius test harness).

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `9063d81b00b4089ea1685c10794f914bfb8f278ebba4d6f27c497af91a44b3b0` |
| `notes/audit-1-proof.md` | `a36514c675e8f137cf1d73761e4b064ab554d387609c6d67d5bd6899e45cc6e5` |
| `notes/verify-audit-1.py` | `7e65b3861e58b03317ffc52b19696acd77ab7e3d4b2ddcdf77f0171b8660426a` |
| Primary VoR PDF (`DMTCS` 9:2 (2007), pp. 145–152, `doi:10.46298/dmtcs.393`) | `95e10cc275daa0a1b3cda7dd7bd630c0852e100d4c6ae450801a984d7fee74a9` |

---

## 1. Model Fidelity vs. Primary Source (*DMTCS* 2007)

Verified verbatim against all 8 pages of the publisher VoR PDF (`95e10cc2`):
1. **Two distinct open problems in Section 4 (p. 149):**
   > *"The existence of Gray codes for necklaces or Lyndon words where successive objects differ in at most two positions and a loopless implementation ($O(1)$ in the worst case) of our algorithm remain open problems."*
   - **Part 1 (existence of 2-Gray codes)** is properly attributed to subsequent literature (Vajnovszki *IPL* 2008; Sawada–Williams–Wong *JDA* 2017, *TCS* 2022) and explicitly NOT claimed.
   - **Part 2 (loopless $O(1)$ worst-case implementation of Vajnovszki's dual-reflected-order algorithm for $\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n$)** is the exact result proved here.
2. **Hamming distance `<= 3` vs. `2-Gray` check:** By Vajnovszki's Theorem 1 (p. 148), dual reflected order $\prec$ (Definition 1, p. 146) induces a **circular $3$-Gray code** (not $2$-Gray: Table 2 p. 149 itself has Hamming distance $3$ between pre-necklaces `01101` and `01010`, necklaces hit Hamming distance $3$ at $n = 6$, and Lyndon words hit $3$ at $n = 7$). Thus `all_flips <= 3` and `all_circular_hd <= 1` (for `pre`/`neck` and `lyn` with $n \ge 3$) match Vajnovszki's Theorem 1 and Remark (p. 148) **exactly**.
3. **Printed p. 148 `gen_Gray` bug confirmed:** On p. 148 of `dmtcs393.pdf`, `gen_Gray` prints `a[t] := z; gen_Gray(1, t+1, p)` and `a[t] := 1-z; gen_Gray(0, t+1, t)`, which fails to reset period to `t` when $z = 1$ (where `a[t] = 1 > 0 = a[t - p]`). `audit-1-proof.md` proves correctness directly against **Definition 1** (p. 146), and `verify-audit-1.py` verifies exact equality against both Definition 1 and the corrected `gen_Gray`, plus verbatim Table 2 (p. 149).
4. **Word-RAM loopless model:** Standard loopless combinatorial generation model (Ehrlich 1973; Walsh 2003, ref. [21] in Vajnovszki 2007): $O(n)$ initialization time and $O(n)$ static space, with each `step()` mutating `a[1..n]` in place (at most 3 bit flips) in strict $O(1)$ worst-case time (zero loops, zero recursion, zero dynamic allocation, zero scanning/copying of `a[1..n]`).

---

## 2. Step-by-Step Mathematical & Algorithmic Audit

1. **Lemmas 1–4 & Corollary 1 (Structural Period/Alive-Set Characterization) — VERIFIED SOUND:**
   - **Lemma 1 (FKM characterization):** Standard and exact, including $n = 1$ ($\mathbf{P}_1 = \mathbf{N}_1 = \mathbf{L}_1 = (0, 1)$).
   - **Lemma 2 (All-ones suffix is Lyndon):** Verified by induction on $k = t \dots n$ ($p_t = t$, then $k - p_{k-1} = 1 \implies a_1 = 0 < 1 = a_k \implies p_k = k$).
   - **Lemma 3 (Unary-chain contraction & dead-branch criterion):** Verified completely. Since $1 \le p \le t - 1$, $j^* = \min\{i \in \{t - p + 1, \dots, t\} : a_i = 0\}$ is well-defined, $t_{\mathrm{next}} = j^* + p > t$, indices $t < k < \min(t_{\mathrm{next}}, n + 1)$ are forced to $1$ with unchanged period $p$. If $t_{\mathrm{next}} \le n$, Lemma 2 guarantees $u\,0\,1^{n-t} \in \mathbf{L}_n$ (alive in all 3 modes); if $t_{\mathrm{next}} > n$, the branch has the unique pre-necklace $u\,0\,1^{n-t}$ with period $p < t \le n$ (alive in $\mathbf{P}_n$, alive in $\mathbf{N}_n \iff p \mid n$, dead in $\mathbf{L}_n$).
   - **Lemma 4 (Alive positions along a $1$-run):** Verified completely, including $1 \le J_{\max}(u) \le n - 1$ for all $n \ge 2$ (both $z_2 \neq 0$ and $z_2 = 0$), and $p_{j-1} = j - 1$ for all $j \in \{t_s + 1, \dots, n\}$ via Lemma 2.
   - **Corollary 1 ($O(1)$ predecessor/successor queries):** Checked every boundary (`hi <= ts` including `hi == ts - 1`, `lo > n` including `lo == n + 1`, `hi > jmax >= 1 => prev_div[hi - 1] >= 1` and `cand = max(d + 1, jmax) <= hi`, `lo > jmax => next_div[lo - 1] <= n` and `cand = next_div[lo - 1] + 1 <= n` iff a divisor in `[lo - 1, n - 1]` exists). All array indices verified strictly within allocated bounds (`prev_div[0..n]`, `next_div[0..n+1]`).

2. **Lemma 5 & Root Decomposition (Dual Reflected Order) — VERIFIED SOUND:**
   - Partitioning $\mathcal{L}_{\mathcal{M}}(u, z)$ into $\{w_{\mathrm{ones}}\}$ and $\{B_j : j \in A_{\mathcal{M}}(u, t_s, p_s)\}$ and ordering via Definition 1 (`z = 1` gives $w_{\mathrm{ones}}, B_{j_m}, \dots, B_{j_1}$; `z = 0` gives $B_{j_1}, \dots, B_{j_m}, w_{\mathrm{ones}}$) is exact. Root decomposition for $n = 1$ and $n \ge 2$ matches Definition 1 verbatim.

3. **Zero-Stack Invariant, `O(1)` Period Updates, & Lemma 6 (Mutual Structural Induction) — VERIFIED SOUND:**
   - **Zero-Stack Invariant & `O(1)` $j^*$ lookup:** At every entry to `_enter_z1(ts, ps)` / `_enter_z0(ts, ps)`, `last_z = L < ts`, so `next_z[1]` is exact $z_2$, and in `_is_start_alive(ts, ps)`, `idx = ts - ps` is guaranteed in the zero list (`a[ts - ps] = 0`) so `nz if nz != 0 else ts` yields exact $j^*$ without mutating `a[ts]`. After `_push_zero(j)` (in `_enter_z0`, `DOWN`, and `UP`), `j - pj < j` is in the zero list with `j` at its tail, so `next_z[j - pj]` is guaranteed non-zero and equals exact $j^*$ (in `UP`, `j2 > cur_j >= ts` guarantees `j2 - p2 = 1`, so `next_z[1] + p2` is exact).
   - **Tail-call elimination in `DOWN` & Exit Invariants:** Checked carefully across arbitrary nesting depths. `DOWN` pops itself before entering its final child $Z_0(t_{\mathrm{next}}(j_1), p_{j_1})$; because every $Z_0$ run exits with `last_z` restored to its exact entry `last_z` (leaving zero extra zeros of its own), every `Z_1` run exits with at most ONE extra zero $j_1 > L$ (with `prev_z[j_1] = L`), which the enclosing `UP` frame (or root `emit_all_ones`) clears in $O(1)$ (`if last_z > cur_j: _pop_zero()`) before popping `cur_j`. Thus NO dead-branch scanning, NO amortized backtracking, and NO stack-unwinding loop ever occurs!
   - **Stack height bound:** Strict monotonicity $2 \le t_{s,0} < t_{s,1} < \dots < t_{s,\mathrm{sp}-1} \le n$ verified at every push (`_enter_z1`, `_enter_z0`, `DOWN`, `UP`), proving `sp <= max(0, n - 1)` unconditionally.
   - **Worst-case $O(1)$ step time & $\le 3$ bit writes:** Call graph of `step()` is a strict DAG of depth `3` with zero loops and zero recursion; every transition performs $\le 3$ bit flips (`DOWN`: $\le 1$ pop $+ 2$ pushes; `UP`: $\le 2$ pops $+ 1$ push; `emit_all_ones`: $\le 2$ pops). Base cases $n = 1$ and $n = 2$ traced explicitly across all 3 modes with exact agreement.

---

## 3. Verifier Honesty & Strict L15 Verdict

- **Verifier honesty:** `notes/verify-audit-1.py` mirrors the pseudocode in Section 4 of `notes/audit-1-proof.md` line-for-line (with a harmless defensive `if d > 0 else 0` guard in `_prev_alive_tail`), uses zero floats and zero external libraries, mechanically AST-certifies the loop-free/recursion-free/Add+Sub-only `step()` call DAG, and cross-checks exact Definition-1 sets ($n = 1 \dots 14$) and exact Moreau/Möbius/pre-necklace counts + strict $\prec$-monotonicity ($n = 15 \dots 20$).
- **Strict L15 verdict:** **PASS.** Part 2 of Vajnovszki (*DMTCS* 2007, §4 p. 149) is a self-contained, explicitly stated 21.5-year-old open problem that is completely resolved here for all $n \ge 1$ and all three families $\mathbf{P}_n, \mathbf{N}_n, \mathbf{L}_n$, while Part 1 (2-Gray code existence) is honestly attributed to prior literature and excluded from claims. (Novelty remains subject to independent Gate 2 / Gate 3 clearance, not read during this blind audit.)

---

## 4. Non-Blocking Nits (`N1`–`N3`)

- **`N1` (Harness arithmetic clarity):** Note that `Mult`/`FloorDiv`/`Mod`/bit-ops in `notes/verify-audit-1.py` appear only in `__init__` (`half`, `neck` divisor table) and the independent reference/Moreau-Möbius verification harness; `step()` and all 8 helper methods are strictly `Add`/`Sub`-only and AST-certified.
- **`N2` (Initialization divisor table):** As already transparently disclosed in Theorem 1(1), `'neck'` initialization uses a single $O(n)$ scan of `n % d == 0` (matching Vajnovszki p. 148's `p is a divisor of n` primitive); `'pre'` and `'lyn'` use no divisor table or modulo at all.
- **`N3` (Routing & promotion):** `TARGET.md` (`status: screened`, `owner: scout-4`) and top-level promotion await independent Gate 2 / Gate 3 clearance (not read during this blind audit).
