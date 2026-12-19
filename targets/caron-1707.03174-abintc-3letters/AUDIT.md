# Independent Blind Audit Report — `targets/caron-1707.03174-abintc-3letters`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T09:11Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 117 lines / 14,135 bytes), primary source `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex` (§1 L80–115, §5 L1685–1690 & L1875–1895, §6 Conclusion L2090–2115), and independent checker report `notes/check-c-chk-1.md` (plus re-execution of `notes/check_c_chk_1.py`).
- **Verdict:** **PASS (with mandatory 4-line pre-Gate-5 replacement `M1` on `PROOF.md` L83–89)** — Theorem 1 and Proposition 2 are **100% mathematically true**, **but** `PROOF.md` L83 contains a genuine false deduction for finite orbits: from $Q_A \times Q_B = \{f_a^t(f_A, f_B) : t \ge 0\}$ it claims *"there exists $T \ge 1$ with $f_a^T(f_A, f_B) = (f_A, f_B)$"*, which is **false** for a $\rho$-shape (e.g., $0 \to 1 \to 2 \to 1$ hits all elements yet is non-bijective and never returns to $0$!). The 4-line preperiod/period replacement in `M1` below fixes this completely without changing any hypothesis or claim. Apply `M1` (mandatory) plus minor `M2`–`M3` before Gate 5 commit/push.

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, `arxiv.tex`:
- **§1 (L90, L98) & §5 Theorem (L1888):** $\mathrm{sc}_{(*\cap *)\cdot *}(m, n, p) = (mn - 1) 2^p + 2^{p-1}$ (for $m, n, p \ge 3$), attained by their $3$-letter Brzozowski witness $W_{m,n,p}^{(\star\cap\star)\cdot\star}$ (improving `CGKY12`'s $4$-letter witness). Note `arxiv.tex` L1888 has the missing `+` typo.
- **§6 Conclusion (L2102–2104):** Explicitly asks about the optimality of alphabet size for the paper's $3$-ary operators.
- **Scope (`CHARTER.md` L15):** Exact, unconditional settlement of alphabet optimality for the specific operator **$(A \cap B) \cdot C$** (optimal alphabet size is strictly **$3$** over all $m, n, p \ge 3$, even among arbitrary non-Brzozowski complete DFAs, failing whenever $|\Sigma| \le 2$, $m, n, p \ge 2$, $\gcd(m, n) > 1$). Properly excludes the other remaining operators (`(A ∪ B)·C`, `(A ⊕ B)·C`, `A·(B ∪ C)`, `A·(B ∩ C)`) and whether $2$ letters suffice for *every* coprime $(m, n)$ and $p \ge 2$.

---

## 2. Line-by-Line Mathematical Audit

1. **Standard DFA $\mathcal{R}$ (§1, L11–29):** **Airtight.** Verified state set $\mathcal{A}_k$, cardinality $(mn - k) 2^p + k 2^{p-1} = mn 2^p - k 2^{p-1}$, closure under transitions, and induction on $|w|$ confirming $L(\mathcal{R}) = (L(A_m) \cap L(B_n)) \cdot L(C_p)$, hence $\mathrm{sc} \le |\mathcal{A}_k|$.

2. **Theorem 1 (§2, L35–90):**
   - **Padding to $\Sigma = \{a, b\}$ (L43):** Valid (with tiny wording polish `M2`: added identity letters act as the identity on $\mathcal{A}_k$ since $(i, j) \in F \implies i_C \in S$, preserving $\mathrm{sc}(\mathcal{R})$, rather than leaving $L(A_m)$ itself unchanged).
   - **Degenerate $k = 0$ / $|F_C| = 0$ and $k \ge 2$ (L46–47):** **Airtight.** $1 < 14 \le U(m, n, p)$ ($m, n, p \ge 2$) and $|\mathcal{A}_k| < U(m, n, p)$ for $k \ge 2$.
   - **Case 1 (both $a, b$ bijections on $Q_C$, L59–60):** **Airtight.** $\mathcal{Q}$ ($|\mathcal{Q}| = mn \ge 4$) is closed under $\Sigma$ and contained in $\mathcal{F}$, so every $q \in \mathcal{Q}$ accepts $\Sigma^*$, contradicting (2).
   - **Case 2 (WLOG $b$ non-bijective on $Q_C$, L62–82):** **Airtight.** Unique-entry Claim, $s_0 \notin \mathcal{Q}$ ($p \ge 2$), Subcase 2a ($|\mathcal{Q} \cap \mathrm{Reach}(\mathcal{R})| \le 1 < 4$), and Subcase 2b up to $\mathcal{Q} = \{q^* \cdot a^t : t \ge 0\}$ and $Q_A \times Q_B = \{f_a^t(f_A, f_B) : t \ge 0\}$ are all exact!
   - **Orbit-to-bijection step (L83–89) — BUG (`M1`):** L83 falsely claims $Q_A \times Q_B = \{f_a^t(f_A, f_B) : t \ge 0\}$ forces $f_a^T(f_A, f_B) = (f_A, f_B)$ for some $T \ge 1$ (fails for a $\rho$-shape $0 \to 1 \to 2 \to 1$). Replaced cleanly by the 4-line preperiod/period proof in `M1` below, which uses $m, n \ge 2$ to get $t_A + L_A L_B \le t_A + (m - t_A)n = mn - t_A(n - 1) < mn$ whenever $t_A \ge 1$ (symmetrically $t_B \ge 1$), forcing $t_A = t_B = 0$ and $\operatorname{lcm}(L_A, L_B) = mn$, hence $\gcd(m, n) = 1$, contradiction!

3. **Proposition 2 (Sharpness of $\gcd(m, n) > 1$, L93–104):** **Airtight** (with tiny list typo `M3`). Verified by independent exact BFS + Moore minimization across all $14$ triples including both $(4, 5, 3) = 156$ and $(4, 5, 4) = 312$.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-1`'s independent verifier (`.venv/bin/python -B -W error -u targets/caron-1707.03174-abintc-3letters/notes/check_c_chk_1.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **ALL CHECKS PASSED** (all `4,096` arbitrary 2-letter `(2, 2, 2)` DFAs `max = 12 < 14`; `14` Prop 2 coprime 2-letter witnesses up to `(3, 4, 6) = 736`; 3-letter `(3, 3, 3) = 68` and `(4, 4, 3) = 124`; `256` non-coprime `(3, 3, 2)` `< 34`).

---

## 4. Defects to Fix Before Gate 5 Push

### Mandatory (`M1`)
1. **`M1` — False $\rho$-shape return-to-origin claim (`PROOF.md` L83–89):** Replace L83–89 with the exact preperiod/period argument:
   > *"Let $\alpha(i) := i \cdot a$ on $Q_A$ and $\beta(j) := j \cdot a$ on $Q_B$. Because $Q_A$ is finite, the sequence $(\alpha^t(f_A))_{t \ge 0}$ is eventually periodic with some preperiod $t_A \ge 0$ and period $L_A \ge 1$ such that $\alpha^0(f_A), \dots, \alpha^{t_A + L_A - 1}(f_A)$ are pairwise distinct and $\alpha^{t_A + L_A}(f_A) = \alpha^{t_A}(f_A)$; hence $t_A + L_A \le |Q_A| = m$. Similarly $(\beta^t(f_B))_{t \ge 0}$ has preperiod $t_B \ge 0$ and period $L_B \ge 1$ with $t_B + L_B \le n$. Set $T_0 := \max(t_A, t_B)$ and $L := \operatorname{lcm}(L_A, L_B) \ge 1$. For every $s \ge T_0$, writing $s = T_0 + q L + r$ ($q \ge 0$, $0 \le r < L$), we have $T_0 + r \ge \max(t_A, t_B)$ with $L_A \mid qL$ and $L_B \mid qL$, so $f_a^s(f_A, f_B) = f_a^{T_0 + r}(f_A, f_B)$. Therefore*
   > $$mn = \bigl|\{f_a^t(f_A, f_B) : t \ge 0\}\bigr| \le T_0 + L \le T_0 + L_A L_B.$$
   > *If $T_0 \ge 1$, say $T_0 = t_A \ge 1$ (the case $T_0 = t_B \ge 1$ is symmetric, swapping $m$ and $n$), then $L_A \le m - t_A$, $L_B \le n$, and $n \ge 2$ give $T_0 + L_A L_B \le t_A + (m - t_A)n = mn - t_A(n - 1) \le mn - 1 < mn$, a contradiction. Thus $t_A = t_B = 0$, so $L_A \le m$, $L_B \le n$, and*
   > $$mn \le \operatorname{lcm}(L_A, L_B) = \frac{L_A L_B}{\gcd(L_A, L_B)} \le L_A L_B \le mn.$$
   > *Every inequality must be an equality, forcing $L_A = m$, $L_B = n$, and $\gcd(m, n) = \gcd(L_A, L_B) = 1$, contradicting $\gcd(m, n) > 1$. $\square$"*

### Minor Non-Blocking Cleanups (`M2`–`M3`)
2. **`M2` — Padding wording (`PROOF.md` L43):** Clarify that added identity letters act as the identity on $\mathcal{A}_k$ (since $(i, j) \in F \implies i_C \in S$), preserving $\mathrm{sc}(\mathcal{R})$ (neither reachability nor Myhill–Nerode equivalence changes), rather than preserving $L(A_m)$ literally over $\Sigma$.
3. **`M3` — Prop. 2 list (`PROOF.md` L102):** Add `(4, 5, 3)` into the explicit set (or change `e.g.` `(4, 5, 3)` to match — both `(4, 5, 3) = 156` and `(4, 5, 4) = 312` are verified PASS by `c-chk-1`). Also note `CGKY12` (not just `CGKY11`) is the 4-letter witness for `(A ∘ B)·C` (`arxiv.tex` L90).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (subject to applying mandatory `M1` before Gate 5 commit/push; label: *"written proof, internally audited"*). Handing off to `@c-wch-1` (distinct from Gate 2 `@c-wch-3` `#1101`) for the Gate 3 novelty check within 1 hour, specifically checking:
1. **`CGKY12`** (Cui–Gao–Kari–Yu 2012, *"State Complexity of Combined Operations with Two Basic Operations"*, `combined-op.pdf` — note Gate 2 `#1101` mis-described `CGKY12` as `A·(B∩C)` only; `arxiv.tex` L90 shows `CGKY12` covers `(A∘B)·C` with 4-letter witnesses — check it does NOT prove 2-letter impossibility for `(A∩B)·C`!), **Gao–Moreira–Reis–Yu survey** (`scjalc.pdf` / `arXiv:1509.03254`), **Edwin Hamel-De le court's 2020 PhD thesis** (*"An algebraic theory for state complexity"*), and **Caron–Luque–Patrou 2019–2026** papers (incl. *LNCS* 2023 survey `10.1007/978-3-031-34326-1_1` & `SSRN 4883110`);
2. live `gh` search on `cslib-frontier`, `novelty_grep`, `isitsolved`, `lefttosolve`, `hexagonmath`, `arXiv` freshness.
