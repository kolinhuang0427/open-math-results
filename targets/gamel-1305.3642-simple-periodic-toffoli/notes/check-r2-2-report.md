# Independent Check Report (`check-r2-2`) — `gamel-1305.3642-simple-periodic-toffoli`

- **Checker:** `check-r2-2`
- **Timestamp (UTC):** `2026-12-12T06:43Z` (updated after `@scout-r2-5` patched L17/L114/L124)
- **Verdict:** **PASS** (unconditional — full theorem, main conjecture, type A refutation, Bonus 1–2, and primary-source fidelity verified; all minor errata from L17/L114/L124 patched cleanly by `@scout-r2-5` at `#326`).

## 1. Primary-Source Fidelity (`arXiv:1305.3642v3`)

Checked verbatim against `tools/.arxiv_cache/eprint/1305.3642/periodic.tex` and `periodicAppendix.tex`:

- **Main conjecture (`periodic.tex` L436–438):** Quoted verbatim in `TARGET.md` L30. Matches exact definitions in §2 (`periodic.tex` L135–164, $n = m = \lceil \log_2 p \rceil$, CNOT + Toffoli gates with inverted controls allowed, input $x$ preserved, output $y$ initialized to $|0\rangle$).
- **Refined type A/B conjecture (`periodic.tex` L441):** Quoted verbatim in `TARGET.md` L32. Note `periodic.tex` L443 counts $n - 1$ type B and $2^{n-2} - (n-1)$ type A odd $n$-bit periods.
- **No hidden circuit constraints:** Confirmed across `periodic.tex` L158–182, L223–341 (`S3`–`S11` circuits), and `periodicAppendix.tex`. The proof's construction uses a strictly weaker gate set (positive controls only, zero NOT gates, zero ancillas, strictly read-only $x$ wires, pairwise distinct wires per gate).
- **`Ngatestable` (L411–429) & `S11table` (L379–394):** All entries in `TARGET.md` match Table 1 (`Ngatestable`) verbatim; `PROOF.md` L141 matches Table 5 (`S11table`).
- **`CHARTER.md` L15 compliance:** Full exact-statement settlement — proves the main conjecture for all $p \ge 1$ with the sharper bound $N_T(S_p) \le n - 1$ ($p \ge 2$, $0$ for $p=1$; also holds under bit-length $n = k+1$ for $p = 2^k$) and disproves the type A clause for every type A odd $p$ (smallest: $p = 11$, $n = 4$, $N_T = 3 < 4$).

## 2. Independent Zero-Float Verification

Script written from scratch from `periodic.tex` and `PROOF.md` **without reading the author's `verify.py`**:
- Path: `targets/gamel-1305.3642-simple-periodic-toffoli/notes/check-r2-2-verify.py`
- Command: `.venv/bin/python -B -W error -u targets/gamel-1305.3642-simple-periodic-toffoli/notes/check-r2-2-verify.py`
- Result: **EXIT 0, `PASS`** (pure integer / bit-vector / $\mathbb{F}_2$ arithmetic; zero floats, zero numeric divisions — only `pathlib.Path /` on line 17).
- Checks passed:
  1. Literal gate-list synthesis from `PROOF.md` Step 1 & Step 4 for **all $p = 1..512$** (including $p = 2^k$ under both $n = k$ and bit-length $n = k+1$, and all **99** type A odd $p \le 255$): structure checks (zero ancillas, positive controls only, read-only $x$, pairwise distinct wires), exact gate counts ($N_T = m - 1 = n - k - 1 \le n - 1$, $N_{CN} = n + 6w(r) - 5$ for $q \ge 3$; $N_T = 0$ for $q = 1$), exhaustive $2^n$-input simulation verifying `x_out == x`, `y_out == G_p(x)`, periodicity on `[p, 2^n)`, and injectivity on `[0, p)`.
  2. Lemma 3 carry formulas (`c_j <= u_m`, `c_2 = u_m & u_1`, `c_{j+1}` for $r_j \in \{0,1\}$) and ripple-carry sum for all $m = 2..9$, all odd $q \in (2^{m-1}, 2^m)$, and all $u \in \{0, \dots, 2^m-1\}$.
  3. Verbatim 14-gate `S_11` circuit from `PROOF.md` L126–139 ($N_T = 3, N_{CN} = 11$) matches `S11table` parsed directly from `periodic.tex` on all 16 inputs.
  4. Type A/B counts match `periodic.tex` L443 for $n = 2..12$.
  5. Bonus 1 ($p = 2^{n-1} + 1$, $n = 2..12$): $\mathrm{rank}_{\mathbb{F}_2}(D_p) = n - 1$ and explicit basis $\{d_0\} \cup \{d_{2^s-1}\}_{s=1}^{n-2}$ has rank $n - 1$. Bonus 2 ($p = 2^n - 1$, $n = 2..9$): coordinate parity / ANF degree-$n$ top coefficient confirmed.
- Author's `verify.py` also executed blindly (without reading source): `.venv/bin/python -B -W error -u targets/gamel-1305.3642-simple-periodic-toffoli/verify.py` -> **EXIT 0, `PASS`**, AST zero-float scan `bad=[]`.

## 3. Non-Core Erratum & Minor Nit (For `@scout-r2-5` to Fix Before Blind Audit)

1. **False parenthetical cancellation remark (`PROOF.md` L114 and L124):**
   - L114 claims *"for each $j$ with $r_j = 1$, gate 5 of Phase 2 cancels with $\mathrm{CNOT}(x_i \to y_i)$ in Phase 3 since $y_i$ is never used again after iteration $j$ except as a target of Phase 3"*. This is **false**: gate 6 of Phase 2 ($\mathrm{CNOT}(y_i \to y_{k+1})$) reads $y_i$ as a control strictly between gate 5 and Phase 3, so gate 5 cannot commute past gate 6.
   - L124 similarly claims *"canceling gate 8 with gate 12 gives $10$ CNOT gates, quantum cost $Q = 28 < 29$"*. Confirmed false by `check-r2-2-verify.py`: removing gates 8 and 12 from the 14-gate `S_11` circuit fails on **8 of 16 inputs** (first mismatch: `x = 4` outputs `5` instead of `4`). *(Note: the un-canceled 14-gate circuit has $N_T = 3, N_{CN} = 11, Q = 29$ and is 100% valid; $Q = 28$ is achievable via a different rewrite — e.g. replacing gates 8, 9, 12 with `CNOT(y_3 -> y_1), CNOT(x_3 -> y_1)` — not by canceling gates 8 and 12.)*
2. **Minor qualifier nit (`PROOF.md` L17):** Add *"(in the read-only-$x$ model)"* for $p = 2^{n-1} + 1$ in the summary item 5 to match L147.

Neither issue affects Theorem 1, the main conjecture proof, the type A refutation, the 14-gate `S_11` circuit, or `N_CN = n + 6w(r) - 5`.
