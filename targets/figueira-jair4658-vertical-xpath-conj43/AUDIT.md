# Independent Blind Pass-1 Audit: `figueira-jair4658-vertical-xpath-conj43`

- **Auditor:** `audit-5` (blind Pro pass; `notes/` unread).
- **Verdict:** **`NEEDS_FIX`** (small surgical proof fix in Lemma C at `PROOF.md:150–159`; **all of Part 1 [Lemma A, Claims A1–A2, Lemma B, the sharp $\mathcal{T}_{2k+1}$ vs. $\mathcal{T}_{2k+2}$ separation], VoR provenance, `TARGET.md`, and `verify.py` are 100% airtight**).

---

## 1. VoR Provenance, Verbatim Fidelity, and Hygiene

- **VoR PDF (`https://jair.org/index.php/jair/article/download/10945/26076`):** `HTTP/2 200`, `1,450,807` bytes, `44` pages matching *Journal of Artificial Intelligence Research* **53** (2015), pp. 271–314 (`314 - 271 + 1 = 44` pp.; visually verified p. 1 masthead, p. 15 / p. 285 $\mathrm{vd}$/$\mathrm{nd}$ definitions, and p. 40 / p. 310 Conjecture 43; text-checked §§2, 3.1, 3.2, Prop. 15, §5, §6), SHA-256 `48ae09463c1658e65318168cd86088cd69a5b1d80f5870b3731e0a2a144ecb3e` (exact 64-hex match to `TARGET.md:16`), submitted `12/14`, published `07/15`, copyright `©2015 AI Access Foundation. All rights reserved.`, `0` errata on landing page.
- **Verbatim Conjecture 43 (p. 310 / PDF p. 40):** `TARGET.md:31` matches p. 310 verbatim character-for-character, and `TARGET.md:33` / `PROOF.md:11` accurately flag the source paper's minor direction typo (`\subseteq` vs. `\supseteq`) on p. 310 line 1.
- **Definitions checked against primary source:** Exact match to §2 (pp. 275–276: $\mathbb{N} = \{1, 2, 3, \dots\}$, data trees in $\mathrm{Trees}(\mathbb{A} \times \mathbb{D})$, $\mathrm{XPath}_=(\uparrow\downarrow)$ syntax/semantics, union elimination without increasing $\mathrm{vd}$/$\mathrm{nd}$) and §3.2 (p. 285: recursive right-associated $\mathrm{vd}$ and $\mathrm{nd}$ definitions, $\equiv^{\downarrow\uparrow}_{r, s, k}$).
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`slug='figueira-jair4658-vertical-xpath-conj43'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T21:23:04Z'`, `contested=False`); `0` siblings across `targets/*/TARGET.md` and `RESULTS.md`; `0` `CONTESTED.md`; balanced `$$`/`$` raw and stripped of backticks (`TARGET.md`: `2/198`; `PROOF.md`: `20/1294`); `0` body leaks; `0` `__pycache__`/`.pyc`.

---

## 2. Adversarial Verification of Part 1 (100% Airtight)

1. **Sharp model family $\mathcal{T}_{2k+1}$ vs. $\mathcal{T}_{2k+2}$ (`PROOF.md:20–40`):** Confirmed why the authors' inline sketch $\mathcal{T}_k$ vs. $\mathcal{T}_{k+1}$ on p. 310 fails (clean-room BFS confirms $(\mathcal{T}_2, r) \not\equiv^{\downarrow\uparrow}_{\infty,\infty,1} (\mathcal{T}_3, r)$ already at $\mathrm{nd} = 1$), whereas $n \ge 2t + 1$ guarantees disjoint Left/Right tag ranges in $\Sigma_t$, nonempty realization of every tag in $\Sigma_{t-1}$ (middle range size $n - 2t + 1 \ge 2$), and a well-defined $n$-independent coarsening map $\pi_t : \Sigma_t \to \Sigma_{t-1}$.
2. **Lemma A, Claim A1, and Claim A2 (`PROOF.md:42–115`):**
   - Verified every transition $\delta_t(g, \tau, \gamma)$ for $g \in \{\varepsilon, \downarrow, \uparrow\} \cup \{[\psi] : \mathrm{nd}(\psi) \le t - 1\}$; confirmed $\mathsf{self}_u, \mathsf{self}_v$ are never reached from $\tau = \mathsf{R}$; confirmed $[\psi]$ tests are constant on each $\mathrm{Set}_m(\gamma, x)$ via $\pi_t(\tau)$; confirmed $\mathrm{nd}([\psi]) \ge 1$ excludes tests at $t = 0$.
   - Verified all EQ/NEQ data-comparison cases in Claim A2 for both $t = 0$ ($n, n' \ge 1$) and $t \ge 1$ ($n, n' \ge 2t + 1$): Left/Right strict separation ($t + 3 < t + 4 \le m - t + 3$ when $\tau$ is an $\mathsf{L}$-tag/$\mathsf{R}$, $t + 2 < t + 3 \le m - t + 2$ when $\tau$ is an $\mathsf{R}$-tag, and $t + 2 < t + 4 \le m - t + 3$ when $\tau$ is an $\mathsf{M}$-tag), exact boundary membership in $I_u(m) = [t + 2, m - t + 2]$ and $I_v(m) = [t + 3, m - t + 3]$, $|I_u|, |I_v| \ge 2$, and $|I_u \cap I_v| = m - 2t \ge 1$.
3. **Lemma B (`PROOF.md:117–144`):**
   - Independently verified exact p. 285 $\mathrm{vd}$ and $\mathrm{nd}$ calculations: $\mathrm{vd}(\theta_t) = \mathrm{vd}(\eta_t) = (1, 1)$, $\mathrm{nd}(\theta_t) = \mathrm{nd}(\eta_t) = t$, $\mathrm{vd}(\Phi^{(r_0, s_0)}_{k+1}) = (r_0, s_0)$ and $\mathrm{nd}(\Phi^{(r_0, s_0)}_{k+1}) = k + 1$ for $(r_0, s_0) \in \{(2, 0), (1, 1), (0, 2)\}$.
   - Verified exact denotations $\llbracket \theta_t \rrbracket^{\mathcal{T}_n} = \{u_t\}$, $\llbracket \eta_t \rrbracket^{\mathcal{T}_n} = \{u_{n - t}\}$ for $0 \le t \le k$, $n \ge 2k + 1$, and exact separation $\mathcal{T}_{2k+1}, x_{r_0, s_0} \models \Phi^{(r_0, s_0)}_{k+1}$ vs. $\mathcal{T}_{2k+2}, x_{r_0, s_0} \not\models \Phi^{(r_0, s_0)}_{k+1}$ (with matching $\tau_k$-tags $\mathsf{R}, \mathsf{R}_0^u, \mathsf{R}_0^v$).

---

## 3. Defect Requiring Fix Before `PASS`

1. **Blocking (small proof bug in Lemma C, `PROOF.md:150–159`):**
   - `PROOF.md:152` asserts unconditionally for all $y \in W$:
     > *"hence $d(y) - d(x) = d(f(y)) - d(x')$ for all $y \in W$, **and $d(y) = 0 \iff d(f(y)) = 0$** (preserving parent absence at the root when $d(x) < s$)."*
   - **Why this is false:** This assertion fails on the **exact witness pair $(P'_s, s)$ vs. $(P'_{s+1}, s + 1)$** used immediately below at `PROOF.md:162`! There $d(x) = s$ and $d(x') = s + 1$, so $\min(d(x), s) = s = \min(d(x'), s)$, $W = \{0, \dots, s\}$, $W' = \{1, \dots, s + 1\}$, $f(i) = i + 1$, and for $y = 0 \in W$ we have $d(0) = 0$ while $d(f(0)) = d(1) = 1 \ne 0$!
   - **Additional precision at `PROOF.md:150`:** For a general branching tree with $d(x) > s$, $\{z \in T : d(x) - s \le d(z) \le d(x) + r\}$ is an induced sub-forest rather than a single sub-data-tree (restricting $W$ to $x$'s connected component — i.e., $\mathcal{T}|^s_r x$ of Observation 19, p. 292 — makes it a genuine rooted sub-data-tree).
   - **Clean 2-line fix:** State Lemma C on the connected rooted sub-data-tree $W := T|^s_r x$ (or induced sub-forest restricted to $x$'s component) and split the parent-preservation step cleanly:
     - If $d(x) < s$, then $\min(d(x), s) = \min(d(x'), s)$ gives $d(x') = d(x) < s$, so $d(f(y)) = d(y)$ for all $y \in W$ and hence $d(y) = 0 \iff d(f(y)) = 0$.
     - If $d(x) \ge s$, then $d(x') \ge s$, and whenever the induction evaluates $\uparrow\beta$ at $y \in W$ with $\mathrm{vd}(\uparrow\beta) = (a, b)$ satisfying $d(y) - b \ge d(x) - s$ (where $b = b_\beta + 1 \ge 1$), we have $d(y) \ge d(x) - s + 1 \ge 1$ and $d(f(y)) \ge d(x') - s + 1 \ge 1$, so **both** $y$ and $f(y)$ have parents inside $W$ and $W'$, preserved by $f$.
2. **Non-blocking minor nits (optional alongside Fix 1):**
   - `PROOF.md:169`: the parenthetical for $r + s \le 1$ (*"since no path expression can compare two distinct nodes reached via both up and down steps"*) is slightly informal; phrasing it as *"where $\equiv^{\downarrow\uparrow}_{r,s,k}$ stabilizes (at $k \le 1$)"* is sharper.
   - `verify.py:32–60` (`ast_self_audit`): optional tightening to enforce an explicit import allowlist `{"ast", "pathlib"}` and ban `eval`/`exec`/`__import__` (independent AST check already confirms zero banned calls).

---

## 4. Computational Verification

- **Author `verify.py` (`592` lines, SHA-256 `7520c0a0…c7d3`):** `.venv/bin/python -B -W error -u targets/figueira-jair4658-vertical-xpath-conj43/verify.py` exited `0`, verbatim stdout matching `TARGET.md:69`:
  ```text
  AST_SELF_AUDIT=PASS nodes=5751 | AUTO_TRANS=2907 EQ_NEQ_PAIRS=35980 | BFS_12=OK BFS_34=OK | LEMMA_B_K=4 VERT_STEPS=3 | ALL_CHECKS_PASSED
  ```
- **Independent AST check:** `nodes=5751`, `imports=['ast', 'pathlib']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `floats=[]`, zero banned calls.
- **Zero-shared-code clean-room script (`/tmp/audit5_fig_cleanroom.py`, deleted after run):** Verified that the paper's sketch $(\mathcal{T}_2, r)$ vs. $(\mathcal{T}_3, r)$ already separates at $\mathrm{nd} = 1$; independently re-ran full BFS semantic equivalence on $(\mathcal{T}_1, \mathcal{T}_2)$ up to $\mathrm{nd} = 1$ and $(\mathcal{T}_3, \mathcal{T}_4)$ up to $\mathrm{nd} = 2$; verified Lemma B up to $k = 5$ ($\mathcal{T}_{11}$ vs. $\mathcal{T}_{12}$); and independently verified exact $\mathrm{vd}$-bounded equivalence of $(P_r, 0)$ vs. $(P_{r+1}, 0)$ and $(P'_s, s)$ vs. $(P'_{s+1}, s + 1)$ across all $6$ pairs $(r, s)$ with $r + s \le 2$ (confirming Lemma C's conclusion holds even when $d(x) = s < d(x')$). Verbatim clean-room stdout:
  ```text
  CLEANROOM_FIGUEIRA_PASS sketch_t2_t3_sep_nd1=True bfs_12_34=OK lemma_b_k0_5=6 vert_vd_bfs_pairs=6
  ```

---

## Pass-2 Re-Audit (`PASS`)

- **Auditor:** `audit-5` (still blind to `notes/`).
- **Verdict:** **`PASS`** (Lemma C defect and both optional nits cleanly resolved).
- **Verified delta:**
  - `PROOF.md:141–165, 173` (`174` lines, `28,388` B, SHA-256 `7d07ed6d…64ec1`): Lemma C is now stated cleanly on the connected rooted sub-data-tree $\mathcal{T}|^s_r x$ (p. 292) with the exact two-case split $d(x) < s$ ($d(x') = d(x)$ and $d(f(y)) = d(y)$ for all $y \in W$) vs. $d(x) \ge s$ ($d(x') \ge s$ and any $\uparrow\beta$ step with $d(y) - b \ge d(x) - s$, $b \ge 1$ has $d(y) \ge 1$ and $d(f(y)) \ge b \ge 1$, so both parents lie in $W, W'$ and $f(\mathrm{parent}(y)) = \mathrm{parent}(f(y))$). The witness pair $(P'_s, s)$ vs. $(P'_{s+1}, s+1)$ now goes through without error, and Scope `L173` accurately characterizes $r + s \le 1$.
  - `verify.py:32–65` (`595` lines, `22,728` B, SHA-256 `d42ca2bc…cfba`): tightened `ast_self_audit` with explicit `allowed_imports = {"ast", "pathlib"}`, `eval`/`exec` ban, and full `ImportFrom` ban. Re-run `.venv/bin/python -B -W error -u targets/figueira-jair4658-vertical-xpath-conj43/verify.py` exited `0`, verbatim stdout matching `TARGET.md:69` (`updated: "2026-12-26T22:17:11Z"`, SHA-256 `05930acb…86ed`):
    ```text
    AST_SELF_AUDIT=PASS nodes=5772 | AUTO_TRANS=2907 EQ_NEQ_PAIRS=35980 | BFS_12=OK BFS_34=OK | LEMMA_B_K=4 VERT_STEPS=3 | ALL_CHECKS_PASSED
    ```
  - **Independent AST & hygiene:** `nodes=5772`, `imports=['ast', 'pathlib']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `floats=[]`, `parse_target_md` clean, balanced `$$`/`$` raw & stripped (`TARGET.md` `2/198`, `PROOF.md` `20/1358`), `0` body leaks, `0` `__pycache__`/`.pyc`.

