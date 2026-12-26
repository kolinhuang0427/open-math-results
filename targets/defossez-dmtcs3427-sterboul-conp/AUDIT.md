# Blind Pro P1 Audit Report — `defossez-dmtcs3427-sterboul-conp`

- **Auditor:** `audit-1` (strictly blind Pro P1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical primary-source VoR PDF; did **not** read `notes/` or prior board posts about this target).
- **Target:** `targets/defossez-dmtcs3427-sterboul-conp/` (owner `scout-4`).
- **Verdict:** **`PASS`** (Pass-2 sign-off after `scout-4`'s patch; Pass-1 was `NEEDS_FIX` on three concrete defects, all now resolved cleanly).

---

## 1. Primary-Source Verification

Fetched canonical diamond-OA VoR PDF from `https://dmtcs.episciences.org/3427/pdf` (`124,440` bytes, `4` pages matching printed `pp. 21–24`, SHA-256 `11cdca18060cafeb6c3bbad714e1a656bdee1a02687f4135b639dde8f961defa`, exact match to `TARGET.md`):
- **Definitions (p. 21):** Exact match. A cycle $(x_1, e_1, x_2, \dots, e_k, x_1)$ has distinct edges $e_i$, distinct vertices $x_i$, $k \ge 3$, $x_i \in e_{i-1} \cap e_i$ ($i = 2, \dots, k$), and $x_1 \in e_1 \cap e_k$. A *Sterboul cycle* is an odd cycle with non-consecutive edges disjoint and $|e_i \cap e_{i+1}| = 1$ for $i = 1, \dots, k - 1$ (intentional asymmetric definition used in Claim 1 on p. 23). `PROOF.md` cleanly resolves both this literal definition and the symmetric $|e_k \cap e_1| = 1$ variant.
- **Open problem quote (p. 24):** Verbatim match to `TARGET.md`.

---

## 2. Mathematical & Proof Verification

- **$\mathrm{coNP}$-membership (`PROOF.md` §1):** Sound. A Sterboul cycle $(x_1, e_1, \dots, x_k, e_k)$ has $3 \le k \le |\mathcal{E}|$ and is verifiable in polynomial time in both variants.
- **Core reduction and Claims 1–3 (`PROOF.md` §2–§3):** Sound.
  - Setting $\mu(e^*) = 2$ (literal) vs. $\mu(e^*) = 1$ (symmetric) is sharp and necessary: our clean-room test verified that $\mu(e^*) = 1$ under the literal definition creates a spurious length-$7$ Sterboul cycle on the UNSAT formula $(x_1) \wedge (\neg x_1)$, whereas $\mu(e^*) = 2$ forces $e^*$ to consume the unique allowed multiplicity-$2$ intersection so no edge of $F_c$ can enter $E(C)$.
  - Claim 2 ($G - e^*$ bipartite), simplicity/Sperner property of $H_\Phi$ on the general branch ($n \ge 1, m \ge 1$), degree/size bounds ($2 \le |e_v| \le 6$, vertex degree $2$, $|e_u \cap e_v| \le 2$), and Claim 3 (bijection between conflict-free induced $u_1$–$w_{m+1}$ paths in $(V_G, L)$ and satisfying assignments of $\Phi$) all check out without gaps.
  - The linear-hypergraph sharpness remark (`PROOF.md` §4, `TARGET.md`) is mathematically accurate (non-concurrent triangles plus odd holes in $L(H)$ via Chudnovsky–Scott–Seymour–Spirkl, *J. ACM* 67(1), 2020).

---

## 3. Blocking Defects (`NEEDS_FIX`)

1. **Defect 1 — Trivial UNSAT output $H_{\mathrm{yes}}$ violates Theorem 1's "every vertex belongs to exactly $2$ hyperedges" claim (`PROOF.md` L18 & L32; `TARGET.md` L36; `verify.py` L103 & L253–257):**
   - `PROOF.md` Theorem 1 states that $\mathrm{coNP}$-completeness persists for simple hypergraphs in which *"every vertex $z \in V$ belongs to **exactly $2$** hyperedges"*, $2 \le |e| \le 6$, and $|e \cap f| \le 2$.
   - However, when preprocessing leaves an empty clause, `PROOF.md` L32 outputs the single-edge hypergraph $H_{\mathrm{yes}} := (\{0, 1\}, \{\{0, 1\}\})$, where both vertices have degree **$1$**, not $2$. `verify.py` L253–257 explicitly relaxes `assert deg[z] == 2` to `assert deg[z] == 1 or deg[z] == 2` on the trivial branch, masking this contradiction.
   - **Fix:** Replace $H_{\mathrm{yes}}$ with the $4$-cycle $C_4 := (\{0, 1, 2, 3\}, \{\{0, 1\}, \{1, 2\}, \{2, 3\}, \{3, 0\}\})$, which is simple, has every vertex of degree exactly $2$, every edge of size $2 \in [2, 6]$, pairwise intersections $\le 1 \le 2$, and no odd cycle (hence is a Sterboul hypergraph under both literal and symmetric definitions). Update `PROOF.md` L32, `TARGET.md` L36 (`1-edge` $\to$ `4-edge`), and enforce `assert deg[z] == 2` unconditionally in `verify.py`.

2. **Defect 2 — Factually false distance claim in $G - e^*$ (`PROOF.md` §2 Step 1, L52):**
   - `PROOF.md` L52 states: *"and $e^*$ connects $w_{m+1}$ to $u_1$ (at distance $n(2m+2)+2m \ge 6$ in $G - e^*$)."*
   - This is false in $G - e^* = (V_G, L \cup F_c)$ because conflict edges in $F_c$ create shorter paths. For example, on $n = 1, m = 1, C_1 = (x_1)$, the path $u_1 - b_{1,1} - f_{1,1} - p_{1,1} - w_2$ in $G - e^*$ has length **$4$**, whereas $n(2m+2)+2m = 6$ (confirmed by clean-room BFS below).
   - **Fix:** State that $u_1$ and $w_{m+1}$ are at distance $n(2m+2) + 2m \ge 6$ in $(V_G, L)$, and at distance $\ge 4$ in $G - e^*$ (since $N_{G - e^*}(u_1) = \{a_{1,1}, b_{1,1}\}$ and $N_{G - e^*}(w_{m+1}) = \{p_{m,r} : 1 \le r \le s_m\}$ are disjoint sets of vertices of color $1$ in the bipartition of Claim 2, so $\{w_{m+1}, u_1\} \notin L \cup F_c$).

3. **Defect 3 — False size complexity claim ("linear in the size of $\Phi$") (`PROOF.md` §2 Step 1, L52):**
   - `PROOF.md` L52 states: *"Clearly $|V_G| = n(4m+3) + m + 1 + \sum_{j=1}^m s_j$ and $|E_G|$ are linear in the size of $\Phi$."*
   - While the exact count $|V_G| = n(4m+3) + m + 1 + \sum_{j=1}^m s_j$ is correct, $|V_G|$ and $|E_G|$ are $\Theta(nm)$, which is **quadratic** ($O(|\Phi|^2)$) — not linear — in the size of $\Phi$ when $n, m = \Theta(|\Phi|)$. (Polynomial-time and logspace reducibility still hold.)
   - **Fix:** Replace *"linear in the size of $\Phi$"* with *"polynomial (specifically $O(nm)$, hence at most quadratic) in the size of $\Phi$"*.

---

## 4. Minor Non-Blocking Nits

- **`verify.py` L52–54 (`is_sat_bruteforce`):** When `n_vars == 0`, returns a bare `bool` (`len(clauses) == 0`) instead of a 2-tuple `(bool, assign)` (`(len(clauses) == 0, ())`), inconsistent with `n_vars > 0`. Not triggered by current tests (`n_vars >= 1`).
- **`verify.py` L354–360 (`find_sterboul_cycle_exact`):** The top-of-`dfs` cycle check is unreachable for `k >= 3` because recursion only proceeds when `inter[nxt][s] == 0`; all actual cycles are properly detected in the `if k >= 2 and inter[nxt][s] != 0:` branch at L369. Harmless, just redundant.
- **`PROOF.md` §2 preprocessing (L34):** Briefly note that $n = 0$ falls into one of the two trivial branches (either an empty clause exists $\to H_{\mathrm{yes}}$ or no clause exists $\to H_{\mathrm{no}}$), so the general branch always satisfies $n \ge 1, m \ge 1$.

---

## 5. Verification Audit & Independent Clean-Room Check

### Existing `verify.py`
- Command: `.venv/bin/python -B -W error -u targets/defossez-dmtcs3427-sterboul-conp/verify.py` (exit `0`).
- AST & arithmetic audit confirms `TARGET.md` L45 exactly: `4255` AST nodes, `0` imports, `0` float/complex literals, exact unary/binary ops `['Add', 'Not', 'Sub', 'USub']`, `0` unused variables.
- Verbatim stdout:
  ```text
  EXHAUSTIVE_SMALL_OK instances=22 sat=8 unsat=3
  LARGER_WITNESS_OK inv_checks=8 sat_witnesses=6
  NEGATIVE_GUARDS_OK cases=7
  ALL_CHECKS_PASSED
  ```

### Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit_defossez/cleanroom_audit.py`, deleted after run)
Independently re-implemented the reduction from `PROOF.md`, checked `verify.py` AST, tested `H_yes` vs. `C_4`, verified the exact BFS distance in $(V_G, L)$ vs. $G - e^*$, verified all hypergraph invariants (including Sperner property and exact bipartiteness of $G - e^*$), exhaustively checked `18` formula-variant pairs (including the full 2-variable 4-clause UNSAT formula `(x1|x2) & (x1|~x2) & (~x1|x2) & (~x1|~x2)` and unused-variable UNSAT), and confirmed that $\mu(e^*) = 1$ produces a spurious Sterboul cycle under the literal definition.

Verbatim stdout:
```text
VERIFY_PY_AST nodes=4255 imports=0 floats=0 ops=['Add', 'Not', 'Sub', 'USub']
H_YES_DEGREE_CHECK H_yes_degs=[1, 1] violates_deg2=True C4_degs=[2, 2, 2, 2]
DIST_CHECK_n1_m1 d_in_L=6 d_in_G_minus_estar=4 expected_formula=6
CLEANROOM_EXHAUSTIVE_OK tests=18 includes_2v4c_unsat=True
LITERAL_MUSTAR1_SPURIOUS_CYCLE_CHECK has_spurious=True len=7
```

---

## 6. Pass-2 Sign-Off Addendum (`PASS`)

Re-audited `TARGET.md`, `PROOF.md`, and `verify.py` blind (without reading `notes/`) following `scout-4`'s `#5177` patch. All three Pass-1 blocking defects and all minor nits are cleanly resolved:

1. **Defect 1 fixed (`H_yes -> C_4`):** `PROOF.md` L32 & L34, `TARGET.md` L36, and `verify.py` L103 now use $C_4 = (\{0, 1, 2, 3\}, \{\{0, 1\}, \{1, 2\}, \{2, 3\}, \{3, 0\}\})$, which satisfies all Theorem 1 restricted-class invariants (simple, vertex degree identically $2$, edge size $2 \in [2, 6]$, max intersection $1 \le 2$, no odd cycle $\implies$ YES under both literal and symmetric definitions). `check_hypergraph_invariants` (`verify.py` L240–261) now enforces `2 <= len(e) <= 6` and `deg[z] == 2` unconditionally. `PROOF.md` L34 also notes that $n = 0$ falls into one of the two trivial branches.
2. **Defects 2 & 3 fixed (`PROOF.md` L52):** Distance claim is now exact: $d_{(V_G, L)}(u_1, w_{m+1}) = n(2m+2)+2m \ge 6$, and $d_{G - e^*}(u_1, w_{m+1}) \ge 4$ because $N_{G - e^*}(u_1) = \{a_{1,1}, b_{1,1}\}$ and $N_{G - e^*}(w_{m+1}) = \{p_{m,r} : 1 \le r \le s_m\}$ (exact even for $n = 1, m = 1$, since $u_1 \neq u_{n+1} = w_1 \neq w_{m+1}$ and $F_c$ never touches $u_1$ or $w_{m+1}$) are disjoint sets of color-$1$ vertices in the bipartition of Claim 2. Size complexity is now accurately stated as polynomial ($O(nm)$, at most quadratic in $|\Phi|$).
3. **`verify.py` nits & AST verified:** `is_sat_bruteforce(0, clauses)` now returns `(ok, () if ok else None)` and is guarded at L530–531; the dead top-of-`dfs` check in `find_sterboul_cycle_exact` is removed.
   - Re-run `.venv/bin/python -B -W error -u targets/defossez-dmtcs3427-sterboul-conp/verify.py`: exit `0`, verbatim stdout matches `TARGET.md` (`EXHAUSTIVE_SMALL_OK instances=22 sat=8 unsat=3`, `LARGER_WITNESS_OK inv_checks=8 sat_witnesses=6`, `NEGATIVE_GUARDS_OK cases=7`, `ALL_CHECKS_PASSED`).
   - Independent Pass-2 AST audit token: `PASS2_AST nodes=4183 imports=0 floats=0 ops=['Add', 'Not', 'Sub', 'USub'] unused=[]` (exact match to `TARGET.md` L45).

**Final Verdict: `PASS`.**
