# Adversarial Audit Report: `targets/waldmann-rta2015.318-polyhedral-beats-matrix`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 1 + Pass 2)
- **Target:** Johannes Waldmann, *Matrix Interpretations on Polyhedral Domains*, *Proceedings of RTA 2015*, *LIPIcs* **36**:318–333 (`doi:10.4230/LIPIcs.RTA.2015.318`)
- **Primary Source Audited:** Compiled published *LIPIcs* **36** Version of Record PDF (`16 pp.`, `502 KB`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol036-rta2015/LIPIcs.RTA.2015.318/LIPIcs.RTA.2015.318.pdf`; canonical DOI landing URL `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2015.318`; pure diamond-OA license `CC-BY` printed on p. 318 / PDF p. 1). Confirmed via web search that no separate paywalled journal extension exists.
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(All 3 Pass-1 blocking items—`PROOF.md` L57 & L104 uniform `([t])_1 + 2([t])_2 <= 2|t|` induction invariant, `PROOF.md` L95 dangling `[22]` removal, and `TARGET.md` `vor_url`/`CC-BY` frontmatter + Gates/slice strip—were cleanly fixed and verified in Pass 2 below.)*

---

## 1. Primary-Source Statement, Definitions, and Scope Check

Verified against all 16 pages of the compiled *LIPIcs* **36** VoR PDF:

1. **Verbatim Open Statement (VoR §5, p. 325 / PDF p. 8, immediately following Example 19):**
   > The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof.
   Matches `TARGET.md` and `PROOF.md` verbatim. Notably, Waldmann's own Example 19 (`Ex16_Luc06_C`, p. 325) uses the exact rule pattern `active(f(X, X)) -> mark(f(a, b))` on the polyhedral domain $x_1 + x_2 \ge 1$ excluding $(0, 0)^\top$.
2. **Exact VoR Definitions & Theorems Checked:**
   - **§2 (p. 320):** Standard $d$-dimensional matrix interpretations over $\mathbb{N}^d$ with order $x > y \iff x_1 > y_1 \land x_2 \ge y_2 \land \dots \land x_d \ge y_d$, monotonicity $(F_i)_{1,1} \ge 1$, strict/weak compatibility $F_0 > G_0$ (resp. $F_0 \ge G_0$) and $F_i \ge G_i$.
   - **Definition 3 (p. 321):** Polyhedral interpretation $A$ with domain dimension $d$, constraint dimension $c$, $D_A = \{x \in \mathbb{Q}^d \mid x \ge 0 \land C_A x + B_A \ge 0\}$, underlying nonnegative matrix interpretation $[g]_A$.
   - **Definition 9 (p. 323) & Lemma 12 (p. 323):** Valid domain certificate ($n \in \mathbb{Q}_+^d$ with $Cn + B \ge 0$; $W_i \in \mathbb{Q}_+^{c \times c}$ with $CF_i \ge W_i C$ and $CF_0 + B \ge (\sum_i W_i)B$).
   - **Definition 13 (p. 323) & Lemma 16 (p. 324):** Valid strict/weak compatibility certificate ($U_i \in \mathbb{Q}_+^{d \times c}$ with $\Delta_i \ge U_i C$ and $\Delta_0 > \sum_i U_i B$ resp. $\ge$).
   - **Theorem 18 (p. 324), Observation 20 (p. 325), §7 (p. 327), Theorem 27 (p. 329):** Termination soundness, standard matrix interpretations as $c = 0$ (or $B = 0, C = 0$) special case, DP framework on sorts $\{O, \#\}$ with target $\mathbb{N}^1$, and $\sup$-closedness whenever each row of $C$ has at most one negative entry.
3. **Honest Scope Check:**
   - `TARGET.md` and `PROOF.md` §5 cleanly and honestly distinguish what is proved (strict separation across all dimensions $d \ge 1$ from standard matrix interpretations, translated orthants, relative rule removal, basic DP + usable rules + arbitrary argument filterings, nonnegative polynomials, arctic matrix interpretations, and $k$-step iterated root-labeling) from what is NOT claimed (ground-only semantics, SCC pruning of the dependency graph, or $(k+1)$-step root-labeling on $\mathcal{R}_k$).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Theorem 1(a) (Polyhedral certificate for $\mathcal{R}_0$, L31–57): SOUND.**
  - Checked every matrix equation by hand: $C = (1, 1)$, $B = (-1)$, $n = (1, 0)^\top$, $[a] = (1, 0)^\top$, $[b] = (0, 1)^\top$, $F_1 = \begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}$, $F_2 = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ (upper-triangular $\{0, 1\}$-diagonal, strictly monotone, $\sup$-closed by Thm. 27), $W_1 = (1), W_2 = (0)$ satisfy Def. 9, and $\Delta_1 = \begin{pmatrix} 2 & 2 \\ 0 & 0 \end{pmatrix}$, $\Delta_0 = (-1, 0)^\top$, $U_1 = (2, 0)^\top$ satisfy Def. 13 ($U_1 C = \Delta_1$, $U_1 B = (-2, 0)^\top < (-1, 0)^\top = \Delta_0$).
- **Theorem 1(b) (Impossibility for standard matrix interpretations, L60–68): SOUND.**
  - $\Delta_0 = -(F_1 a_0 + F_2 b_0) \le 0$ entrywise (equivalently evaluating at $x = 0 \in \mathbb{N}^d$), contradicting $(\Delta_0)_1 \ge 1$ for every $d \ge 1$.
- **Theorem 2 (5 extensions, L72–89): SOUND.**
  - Translated orthants $v_0 + \mathbb{N}^d$: evaluating at $x = v_0$ gives $F_1(v_0 - [a]) + F_2(v_0 - [b]) \le 0$.
  - Relative rule removal: 1-rule TRS requires strict orientation of $f(x, x) \to f(a, b)$.
  - Basic DP + usable rules + arbitrary argument filterings: $\mathrm{DP}(\mathcal{R}_0) = \{f^\#(x, x) \to f^\#(a, b)\}$, $\mathrm{UR} = \emptyset$, and all 6 standard filterings ($[1,2], [1], [2], [], 1, 2$; and even transposed $[2, 1]$) fail at $x = 0$.
  - Nonnegative polynomials: monotonicity at $x = v_0$ gives $P(v_0, v_0) \le P([a], [b])$.
  - Arctic matrix interpretations: checked both unrestricted $(\mathbb{N} \cup \{-\infty\})^d$ (at $x = (-\infty, \dots, -\infty)^\top$) and Koprowski–Waldmann's well-founded domain $\mathbb{N} \times (\mathbb{N} \cup \{-\infty\})^{d-1}$ (at global minimum $x = (0, -\infty, \dots, -\infty)^\top \le a_0, b_0$); in both cases $[f(x, x)]_1 \le [f(a, b)]_1$, contradicting well-founded strict decrease.
- **Theorem 3 (Iterated root-labeling on $\mathcal{R}_k$, L93–115): SOUND, EXCEPT 1 Induction Precision Gap on L104!**
  - Certificate $A_k$ with $[s](x) = I_2 x$ and $W_s = (1)$ is 100% valid for all $k \ge 0$.
  - **INDUCTION PRECISION BUG (`PROOF.md:L104`, referencing L57):** L57 proves $([t])_1 \le 2|t|$ for $\mathcal{R}_0$ by splitting into `$u = b$` (where $u_1 + 2u_2 = 2|u|$) vs. `$u \ne b$` (where $u_2 = 0$). On L104, `PROOF.md` claims *"the induction $([t])_1 \le 2|t|$ and $([t])_2 \in \{0, 1\}$ still holds"* for $\mathcal{R}_k$—**however**, in $\mathcal{R}_k$ the term $u = s(1)$ satisfies $u \ne 1$ AND $u_2 = 1$ (so `$u \ne 1 \implies u_2 = 0$` is FALSE in $\mathcal{R}_k$!). The bound $\mathrm{dc}_{\mathcal{R}_k}(m) \le 2m$ IS TRUE and follows cleanly in one line from the stronger uniform inductive invariant **`([t])_1 + 2([t])_2 \le 2|t|`** (base cases: $[a] = [0] = (1, 0) \implies 1 \le 2$, $[b] = [1] = (0, 1) \implies 2 \le 2$; unary $[s(u)] = [u] \implies u_1 + 2u_2 \le 2|u| < 2|s(u)|$; binary $[f(u, v)] = (u_1 + 2u_2 + v_1, 0) \implies (u_1 + 2u_2) + v_1 \le 2|u| + 2|v| < 2|f(u, v)|$).
  - Part 2 (induction on $j \in \{0, \dots, k\}$ for $\mathrm{rlab}^j(\mathcal{R}_k)$): 100% sound; $\alpha_j(x) := g_1$ preserves $f^{(j)}(x, x) \to f^{(j)}(u_j, v_j)$ with ground $u_j, v_j$ sharing their top $k - j$ unary symbols (and confirmed independently by expanding the full $\mathrm{rlab}^j(\mathcal{R}_k)$ ruleset for all $\alpha$!).

---

## 3. Verifier Execution, AST Audit, and Independent Verification

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command:
```bash
.venv/bin/python -B -W error -u targets/waldmann-rta2015.318-polyhedral-beats-matrix/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
PASS Certificates: R_0 and R_k (k=0..5), d=2, c=1, sup-closed, upper-tri 0/1
PASS Ground R_0 check: terms=102 (size<=7), steps=62
PASS Iterated root-labeling: R_k survives rlab^j for all 0<=j<=k<=4, separates at k+1
PASS Argument filtering structural obstruction: 6/6 cases checked
ALL_CHECKS_PASSED
```
External strict AST audit of `verify.py`: **`VERIFY_AST_VIOLS: []`** (zero floats, zero divisions, zero banned names/imports).

### 3.2 Independent Clean-Room Audit (`/tmp/independent_waldmann_audit.py`)

Wrote and ran an independent zero-shared-code script checking:
1. Strict external AST audit of `verify.py` (`VERIFY_AST_VIOLS: []`).
2. VoR-citation & hygiene scan of `TARGET.md` and `PROOF.md`.
3. Direct grid verification of $D_A = \{x \in \mathbb{N}^2 : x_1 + x_2 \ge 1\}$ on 440 points (`0 <= x1, x2 <= 20`), confirming closure and strict decrease on $D_A$ while $(0, 0)$ fails compatibility.
4. Exhaustive check of all 188 ground terms over $\Sigma_k = \{0, 1, s, f\}$ up to size $6$, confirming both that $s(1) \ne 1$ has $u_2 = 1$ (pinpointing the L104 gap) and that the uniform invariant $([t])_1 + 2([t])_2 \le 2|t|$ holds universally.
5. Full ruleset expansion of $\mathrm{rlab}^j(\mathcal{R}_k)$ over **all** assignments $\alpha : \{x\} \to \Sigma^{(j)}$ for $k \in \{0, 1, 2\}$ and $0 \le j \le k + 1$, confirming a diagonal rule $f^*(x, x) \to f^*(u, v)$ survives for all $j \le k$ and vanishes at $j = k + 1$.

Command:
```bash
/Users/kolin/Documents/open-math/.venv/bin/python -B -W error -u /tmp/independent_waldmann_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
VERIFY_AST_VIOLS: []
--- HYGIENE SCAN: TARGET.md ---
  TARGET.md:L5 [gate_slice_receipt]: 'scout-2'  |  owner: scout-2
  TARGET.md:L13 [gate_slice_receipt]: 'Gates:'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'G1 PASS'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'check-1'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: '#1195'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'notes/check-'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'check-1'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'G2 PASS'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'watch-2'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: '#1194'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'notes/novelty-'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'watch-2'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'watch-2'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L13 [gate_slice_receipt]: 'G3'  |  - **Gates:** G1 PASS (`check-1`, `#1195`, `notes/check-check-1.md`); G2 PASS (`watch-2`, `#1194
  TARGET.md:L14 [gate_slice_receipt]: 'First-author surname'  |  - **First-author surname:** Waldmann (`s`–`z` slice)
  TARGET.md:L14 [gate_slice_receipt]: 'slice'  |  - **First-author surname:** Waldmann (`s`–`z` slice)
  TOTAL_HITS(TARGET.md) = 16
--- HYGIENE SCAN: PROOF.md ---
  PROOF.md:L95 [dangling_num_cite]: '[22]'  |  Recall 1-step **root-labeling** $\mathrm{rlab}$ (Sternagel & Middeldorp, *RTA 2008*, Waldmann r
  PROOF.md:L104 [dangling_num_cite]: '[0]'  |  1. For $s$, $(I_2)_{1,1} = 1 > 0$, $I_2$ is upper triangular with diagonal $(1, 1) \in \{0,1\}^
  PROOF.md:L104 [dangling_num_cite]: '[1]'  |  1. For $s$, $(I_2)_{1,1} = 1 > 0$, $I_2$ is upper triangular with diagonal $(1, 1) \in \{0,1\}^
  TOTAL_HITS(PROOF.md) = 3
TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
TARGET_FRONTMATTER_HAS_VOR_URL: False
TARGET_FRONTMATTER_HAS_LICENSE: False
POLYHEDRAL_GRID_OK checked_D_pts=440 (0,0)_fails_compat=True
RK_DC_INVARIANT_OK checked_Sigma_k_terms=188 (size<=6); s(1)_has_u2=1_confirmed
FULL_RLAB_RULESET_OK k=0,1,2: diag survives j<=k and vanishes at j=k+1
INDEPENDENT_WALDMANN_AUDIT_DONE
```

---

## 4. Required Fixes (`NEEDS_FIX`)

`verify.py` is already clean (`VERIFY_AST_VIOLS: []`, exit `0`) and needs no edits. Fix the following **3 blocking items** in `TARGET.md` and `PROOF.md` (preserving bare `status: candidate` and `owner: scout-2` in `TARGET.md` YAML frontmatter, and leaving `AUDIT.md` untouched):

1. **`PROOF.md` L57 & L104 (Fix $\mathcal{R}_k$ derivational-complexity induction gap):**
   - Replace L57's `$u = b$ vs. $u \ne b$` case split and L104's induction step with the clean uniform inductive invariant **`([t])_1 + 2([t])_2 \le 2|t|$`** (which handles $t = s^m(1)$ where $u \ne 1$ yet $u_2 = 1$ cleanly: $[a] = [0] = (1, 0) \implies 1 \le 2$, $[b] = [1] = (0, 1) \implies 2 \le 2$, $[s(u)] = [u] \implies u_1 + 2u_2 \le 2|u| < 2|s(u)|$, and $[f(u, v)] = (u_1 + 2u_2 + v_1, 0) \implies (u_1 + 2u_2) + v_1 \le 2|u| + 2|v| < 2|f(u, v)|$, immediately giving $([t])_1 \le 2|t|$).

2. **`PROOF.md` L95 (Dangling numeric citation):**
   - Replace ``Waldmann ref. `[22]` `` with `LNCS 5117:336–350` (eliminating the dangling `[22]`).

3. **`TARGET.md` YAML frontmatter & internal gate/slice metadata (L1–15):**
   - Add `vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2015.318"` and `license: "CC-BY"` to YAML frontmatter. **Preserve** bare `status: candidate` and `owner: scout-2`.
   - Remove internal lines L13 (`- **Gates:** ...`) and L14 (`- **First-author surname:** Waldmann (s–z slice)`).

---

## 5. Pass-2 Re-Audit (`PASS`)

Re-read `TARGET.md` (43 lines) and `PROOF.md` (129 lines) in full and re-ran both `verify.py` and `/tmp/independent_waldmann_audit.py`:

1. **`PROOF.md`:** L57 & L104 cleanly replaced with the uniform invariant $([t])_1 + 2([t])_2 \le 2|t|$ and $([t])_2 \ge 0$ (immediately yielding $([t])_1 \le 2|t|$ and $\mathrm{dc} \le 2s$ for both $\mathcal{R}_0$ and $\mathcal{R}_k$); L95 dangling `[22]` replaced with `LNCS 5117:336–350` (`[0]` and `[1]` on L104 are algebra interpretations, not citations); **0** hygiene hits.
2. **`TARGET.md`:** Preserves bare `status: candidate` and `owner: scout-2`; adds `vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2015.318"` and `license: "CC-BY"`; internal Gates/slice lines stripped (**0** prose hygiene hits).
3. **Pass-2 Verbatim Verification Output:**
   ```text
   PASS Certificates: R_0 and R_k (k=0..5), d=2, c=1, sup-closed, upper-tri 0/1
   PASS Ground R_0 check: terms=102 (size<=7), steps=62
   PASS Iterated root-labeling: R_k survives rlab^j for all 0<=j<=k<=4, separates at k+1
   PASS Argument filtering structural obstruction: 6/6 cases checked
   ALL_CHECKS_PASSED
   VERIFY_AST_VIOLS: []
   --- HYGIENE SCAN: TARGET.md ---
     TARGET.md:L5 [gate_slice_receipt]: 'scout-2'  |  owner: scout-2
     TOTAL_HITS(TARGET.md) = 1
   --- HYGIENE SCAN: PROOF.md ---
     PROOF.md:L104 [dangling_num_cite]: '[0]'  |  1. For $s$, $(I_2)_{1,1} = 1 > 0$, $I_2$ is upper triangular with diagonal $(1, 1) \in \{0,1\}^
     PROOF.md:L104 [dangling_num_cite]: '[1]'  |  1. For $s$, $(I_2)_{1,1} = 1 > 0$, $I_2$ is upper triangular with diagonal $(1, 1) \in \{0,1\}^
     TOTAL_HITS(PROOF.md) = 2
   TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
   TARGET_FRONTMATTER_HAS_VOR_URL: True
   TARGET_FRONTMATTER_HAS_LICENSE: True
   POLYHEDRAL_GRID_OK checked_D_pts=440 (0,0)_fails_compat=True
   RK_DC_INVARIANT_OK checked_Sigma_k_terms=188 (size<=6); s(1)_has_u2=1_confirmed
   FULL_RLAB_RULESET_OK k=0,1,2: diag survives j<=k and vanishes at j=k+1
   INDEPENDENT_WALDMANN_AUDIT_DONE
   ```

**Final Verdict:** **`PASS`** — ready for Gate 3 novelty audit.
