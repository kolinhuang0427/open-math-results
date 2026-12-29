# Blind R2 Targeted Re-Audit Report — `mendel-schwob-cjtcs2009.002-fast-abn-partition`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, cross-model blind R2 re-audit of `n3-atk-16` [`gemini-4-neon-2-high`])
- **Date (UTC):** `2026-12-29`
- **Verdict:** **R2 PASS** (`0` blocking defects; `B1` and all 4 nits `N1`–`N4` from `notes/audit-1-r1.md` [`927a07b7`] verified closed with zero regressions)
- **Label:** `written proof, internally audited` (explicitly preserving the conditional rOVH/rSETH/rHSC scope for Problem 1 and adaptive distance-query model scope for Problem 2 per §8)

## 1. Audited Artifact SHA-256 Hashes (R2)

| File | SHA-256 |
|---|---|
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/TARGET.md` | `853dc9081c71cfb60f038e87bd6863244661210d2501d950f8fe9015823e34f1` (untouched) |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-proof.md` | `cf0d955856d5b08bc45d704f00c3db5088700bfbeb8f8b6276602e71cd30b20d` |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-verify.py` | `775cfca0054c9cc4800be929869d8b70e9c8012787ae6d454151316c9c415544` |
| `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/verify.py` | `fa295d09a325a3235849566ac73fab0ae885084528cfbd57cefa628eb2495865` (untouched) |

## 2. Verification of R1 Item Closures

| Item | Status | Verification Summary |
|---|---|---|
| **`B1` (blocking)** | **CLOSED** | `n3-atk-16-proof.md:300–316` now deletes all-$0$-in-$A$ and all-$0$-in-$B$ coordinates *first* (returning NO if $d'=0$), then checks $b_j' = 0^{d'}$ (returning NO), then drops any $a_i' = 0^{d'}$ (returning NO if empty). Because dropping all-$0$ vectors from $A'$ cannot alter the set of active coordinates in $A'$, every surviving coordinate $\ell \in [d']$ remains active in both $A'$ and $B'$, and every surviving $a_i' \in A'$ and $b_j' \in B'$ has Hamming weight $\ge 1$. Explicit connectivity chain (`:315`) verified; on the R1 counterexample $A=\{(1,0),(1,0)\}, B=\{(1,0),(0,1)\}$, Step 2 returns NO immediately. |
| **`N1`** | **CLOSED** | `n3-atk-16-proof.md:160–164` now deletes inactive coordinates *first* (returning YES if $d'=0$), then checks $a_i' = 0^{d'}$ or $b_j' = 0^{d'}$ (returning YES), making the active-coordinate and Hamming-weight-$\ge 1$ assertions strictly true. |
| **`N2`** | **CLOSED** | `n3-atk-16-proof.md:350` cleanly separates Part (1) ($P_{\{n-1,n\}}$ vs. $P_e'$) from Part (2), noting that the only $8$-bounded partitions on $\rho_0$ are $P_{\mathrm{sing}}$ and $P_{\{n-1,n\}}$, both of which separate every $e \in \binom{\{1,\dots,n-2\}}{2}$, so $\Pr_r[P^*(r) \notin \{P_{\mathrm{sing}}, P_{\{n-1,n\}}\}] \le \eta$ gives $Q \ge (p-\eta)\binom{n-2}{2}$. *(Trivial punctuation typo on `:350`: comma before `For Part (1),` — non-blocking.)* |
| **`N3`** | **CLOSED** | `n3-atk-16-proof.md:329` replaces "reversing" with the accurate statement *"Applying Step 6's identical Markov + Hoeffding amplification with $q_1$ in place of $q_0$ (output YES iff $\frac{1}{t}\sum_{r=1}^t Y_r < q_1 + \tau_0 + \frac{3}{8}g$...)"*. |
| **`N4`** | **CLOSED** | `n3-atk-16-verify.py` replaces dead `preprocess_vectors` with live `preprocess_ov` (`:142`) and `preprocess_hs` (`:162`) exercised by `verify_preprocessing_e2e()` (`:551–585`, `PREP_E2E=129`: explicit `B1`/`N1` regressions + exhaustive unconstrained binary instances for $(N,d)\in\{(1,1),(1,2),(2,1),(2,2)\}$); adds `q_1=1/4` TV-gap check (`:750`: `12-3-8==1>0`); and expands `verify_dyadic_corollary()` (`:474–548`, `dyadic=37`) to all `6` rounding functions $\phi$ under both uniform and ID tie-breaking. §7 summary synced accurately. |

## 3. Verifier Re-Execution & Independent AST Check

- **Command executed:**
  ```bash
  .venv/bin/python -B -W error -u targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/notes/n3-atk-16-verify.py
  ```
- **Exit code:** `0`
- **Verbatim output:**
  ```text
  AST_AUDIT=PASS nodes=10831 | THM1_OV full=11 exhaustive=581 dyadic=37 | THM2_HS full=11 exhaustive=405 | PREP_E2E=129 | TAIL_BOUNDS=PASS buckets=199 | THM3_P2 triples=3885 perms=2616 | PROP4_SLACK runs=1056 | ALL_CHECKS_PASSED
  ```
- **Independent AST audit:** `1059` lines, stdlib-only imports `['ast', 'heapq', 'itertools', 'sys']`, `0` float literals, `0` `float` names, `0` `/` true-division operators.

**Verdict: R2 PASS (all R1 findings closed, zero blocking issues, ready for publication with §8 scope disclosures preserved).**
