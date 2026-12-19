# Independent Blind Audit Report — `targets/rey-rothe-2013-nbi-split-nppp`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T08:04Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md` (all 111 lines / 13,044 bytes), sibling Report `#444` (`targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md`, previously audited in `#915`), primary source `tools/.arxiv_cache/eprint/1303.1691/main.tex` (L500–520, L1488–1498), published *JAIR* **50**:573–601 (July 2014, DOI `10.1613/jair.4293`, §6 p. 598 L1421–1422), and independent checker report `notes/check-c-chk-1.md` (plus re-execution of `notes/check_c_chk_1.py`).
- **Verdict:** **PASS (with mandatory 2-line pre-Gate-5 patch `M1` on `PROOF.md` L100–101)** — the construction and Theorem 1 are 100% mathematically sound (0 construction defects), **but** `PROOF.md` L100–101 omits the tie case $\Delta_{\mathrm{BI}}(u) = 0$ (which genuinely occurs when $c(\mathrm{bits}(t - 1)) = \theta = 2^{\ell - 1}$ in a NO instance of `E-MAJ-3SAT`!), where (2) and (5) alone do not rule out (2) unless one adds the 2-line proof that $E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} > 0$ at $u = (2S - t, 2S + t, 8S)$. Apply `M1` (mandatory) plus tiny `M2`–`M3` before Gate 5 commit/push.

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Checked directly against both `arXiv:1303.1691v1` (`main.tex` L506–515, L1491–1494) and the published *JAIR* **50**:573–601 (2014, `10.1613/jair.4293`) PDF (§6 p. 598):
- **Normalized Banzhaf index (`main.tex` L506–515):** $\beta(\mathcal{G}, h) = \mathrm{rawBI}(\mathcal{G}, h) / \sum_{j=1}^n \mathrm{rawBI}(\mathcal{G}, j)$ (strictly positive denominator whenever $0 < q \le w(N)$). Exact match.
- **§4 / §6 Open Question:** *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the normalized Banzhaf index [JAIR: or other power indices]."* Exact match.
- **Scope (`CHARTER.md` L15):** Exact match for both `NBI-3-BeneficialSplit` (binary weights, $m = 3$) and `NBI-BeneficialSplit` (unary $m \ge 2$ part of input, outputting $m = 3$), with strictly positive weights, valid whether split weights are required to be $\ge 0$ or $\ge 1$. Together with Report `#444` (`BI`/`SSI` splitting) and Report `#449` (`NBI-BeneficialMerge`), resolves all three named power indices (`BI`, `SSI`, `NBI`) for beneficial merging and splitting on WVGs in Rey–Rothe (2013/2014). Properly excludes fixed $m \ge 4$, `NBI-2-BeneficialSplit`, and binary-encoded $m$ (also note in `M3` that *JAIR* 50:598's *"other power indices"* and non-WVG simple games remain outside scope).

---

## 2. Line-by-Line Mathematical Audit

1. **Membership in $\mathsf{NP}^{\mathsf{PP}}$ (§2, L18–24):** **Airtight.** Since $0 < q \le w(N)$, $I_{\mathrm{old}} + E_{\mathrm{old}} > 0$ and $I_{\mathrm{new}}(u) + E_{\mathrm{new}}(u) > 0$; cross-multiplying cancels $I_{\mathrm{new}}(u) I_{\mathrm{old}}$ cleanly to give $I_{\mathrm{new}}(u) E_{\mathrm{old}} > I_{\mathrm{old}} E_{\mathrm{new}}(u)$. All four raw counts lie in $\mathsf{\#P}$ (for unary $m$), closure under addition/multiplication puts both products in $\mathsf{\#P}$, and comparing two $\mathsf{\#P}$ functions lies in $\mathsf{PP}$.

2. **Step 1 — Core $A$ (L31–38):** **Airtight.** Matches Report `#444` §4–§5 verbatim. Verified $\sum_{a \in A} w_a \le M_A - 1 < M_A$, $W_0 < B_0 < q_{\mathrm{core}} \le M_A - B_0 < M_A$, and $w_a \ge B_0 > W_0$ for all $a \in A$.

3. **Step 2 — Amplifier, mandatory players, and quota (L40–51):** **Airtight.** Verified $r_{\mathrm{amp}} = 2n_0 + 12$, $K_p = r_{\mathrm{amp}} + 2 = 2n_0 + 14$, $\sum_{z \in Z} w(z) = w(p_{\mathrm{big}}) - M_A$, $n_{\mathrm{env}} = 2c + r_{\mathrm{amp}} + K_p + 2 = 5n_0 + 28$, all weights $\ge B_0 > W_0$, $0 < q = w(d) < w(N)$, and bit-length $O(V + K + r_{\mathrm{amp}}) = \mathrm{poly}(|\phi|)$.

4. **Step 3 — Exact $\rho(r)$ on $[1, W_0]$ (L53–65):** **Airtight.** Checked all $5$ exhaustive, mutually exclusive cases for $C \subseteq N_{\mathrm{env}}$ (including $M_p = 2 w(p_{\mathrm{big}}) \implies (K_p - 1) M_p + 2 w(p_{\mathrm{big}}) - 1 = K_p M_p - 1 < q - W_0$ and Eq. (1)). Gives $\rho(j + 1) = \rho_0(j)$ supported on $[1, 4S]$, exact $|C| = K_p + 1 + c$ for every $C \in \mathcal{V}$, and $|\mathcal{V}| \le 2^{n_0}$. Note $|C| - (n_{\mathrm{env}} - |C|) = (K_p + 1 + c) - (c + r_{\mathrm{amp}} + 1) = K_p - r_{\mathrm{amp}} = 2$.

5. **Step 4 — Equivalence for every $3$-split $u$ (L67–103):**
   - **Eq. (2) & Type L/U decomposition (L68–79):** **Airtight.** Because $w_j \ge B_0 > W_0$, $C' \in \mathcal{V}$ and $C' \cup \{j\} \in \mathcal{V}$ are mutually exclusive, and outside Type L / Type U the difference is identically $0$ ($0 - 0$ or $8 - 4 \cdot 2$). Checked Type L (`#\{T : u(T) < r\} - 4`) and Type U (`#\{T : u(T) \ge r\} - 4 = -\text{Type L}`), accounting for $T' \in \{\emptyset, \{i\}\}$ giving $1$ pivotal old coalition each (times $4$).
   - **Case 1 ($u = (0, 0, W_0)$, L83):** **Airtight.** Both sides of (2) equal $0$ (FALSE).
   - **Case 2 ($u = (0, u_2, W_0 - u_2)$, $1 \le u_2 \le 6S$, L85–91):** **Airtight** (with tiny intermediate typo `M2` on L88). Gives $E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} = 4 \sum_{r=1}^{u_2} \rho(r) \ge 4 \rho(1) > 0$ (since $\rho(r) = 0$ for $r > 4S$ and $u_2 \ge 1$) and $I_{\mathrm{old}} = |\mathcal{V}| \ge \rho(1) > 0$, so LHS $= 0 <$ RHS (FALSE).
   - **Case 3 ($u_1 \ge 1$, L93–101):** Eqs. (3)–(5) are **airtight** (verified $4(5n_0 + 28) < 2^{n_0 + 13}$ for all $n_0 \ge 0$, $E_{\mathrm{old}} \ge 2 \cdot 2^{n_0 + r_{\mathrm{amp}}}$ via player $d$). For $\Delta_{\mathrm{BI}}(u) \ge 1$, (5) gives LHS $\ge E_{\mathrm{old}} >$ RHS (TRUE); for $\Delta_{\mathrm{BI}}(u) \le -1$, (5) gives LHS $\le -E_{\mathrm{old}} <$ RHS (FALSE). **However, L100–101 misses $\Delta_{\mathrm{BI}}(u) = 0$ (`M1`):** this case genuinely occurs in a NO instance whenever $c(\mathrm{bits}(t - 1)) = \theta = 2^{\ell - 1}$ at $u = (2S - t, 2S + t, 8S)$! Adding the verified 2-line proof in `M1` below closes it completely without changing the construction.

---

## 3. Independent Mechanical Check

Re-ran `c-chk-1`'s independent verifier (`.venv/bin/python -B -W error -u targets/rey-rothe-2013-nbi-split-nppp/notes/check_c_chk_1.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread): **ALL CHECKS PASSED** (`Type L/U` on `W_0 = 24`, ineq. (5) for `n_0 = 0..300`, real `n_env = 16` constant-cardinality WVG prefix/suffix DP across all 3-splits of `W_0 = 6`).

---

## 4. Defects to Fix Before Gate 5 Push

### Mandatory (`M1`)
1. **`M1` — Missing tie case $\Delta_{\mathrm{BI}}(u) = 0$ (`PROOF.md` L100–101):** Eqs. (2) and (5) alone settle $\Delta_{\mathrm{BI}}(u) \ge 1$ (LHS $\ge E_{\mathrm{old}} >$ RHS, TRUE) and $\Delta_{\mathrm{BI}}(u) \le -1$ (LHS $\le -E_{\mathrm{old}} <$ RHS, FALSE), but do **not** settle $\Delta_{\mathrm{BI}}(u) = 0$, which genuinely arises on a NO instance of `E-MAJ-3SAT` when $c(\mathrm{bits}(t - 1)) = \theta = 2^{\ell - 1}$! Insert the 2-line exact proof:
   > *"If $\Delta_{\mathrm{BI}}(u) = 0$ (with $u_1 \ge 1$), then by Report `#444` Lemma 2 we must have $u = (2S - t, 2S + t, 8S)$ for some $t \in \{1, \dots, D\}$ with $c(\mathrm{bits}(t - 1)) = \theta$ (since $F_H(u) \le -1$ gives $\Delta_{\mathrm{BI}}(u) < 0$ and $t = 0$ gives $\Delta_{\mathrm{BI}}(u) = -\theta < 0$). For every $r \in [1, 4S]$, all five subsets $T \in \{\{1,2\}, \{3\}, \{1,3\}, \{2,3\}, \{1,2,3\}\}$ satisfy $u(T) \ge 4S \ge r$, so $\#\{T : u(T) \ge r\} - 4 \ge 1$ (and $\#\{T : u(T) < r\} - 4 = -(\#\{T : u(T) \ge r\} - 4)$). Since $|C| - (n_{\mathrm{env}} - |C|) = K_p - r_{\mathrm{amp}} = 2$ for every $C \in \mathcal{V}$, we get $E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} = 2 \sum_{r=1}^{4S} \rho(r)(\#\{T : u(T) \ge r\} - 4) \ge 2|\mathcal{V}| \ge 2\rho(1) > 0$; combined with $I_{\mathrm{old}} = |\mathcal{V}| \ge \rho(1) > 0$, the LHS of (2) is $0$ while the RHS is strictly positive, so (2) is FALSE."*

### Minor Non-Blocking Cleanups (`M2`–`M3`)
2. **`M2` — Intermediate typo (`PROOF.md` L88):** Change `2(1 + \mathbf{1}[u_2 \ge r]) - 4` to `2(2 + \mathbf{1}[r \le u_2]) - 4` (since both $W_0 - u_2 \ge r$ and $W_0 \ge r$ hold, 2 subsets each; final `+2 \mathbf{1}[r \le u_2]` is exact). Also on L96/L100 write $I_{\mathrm{old}} = |\mathcal{V}| \le 2^{n_0}$ (strict equality).
3. **`M3` — Cross-references & exclusions (`TARGET.md` L23, L48; `PROOF.md` L14, L109):** Update *"candidate `rey-rothe-2013-nbi-merge-pp`"* to **Report `#449`**; note *JAIR* 50:598's *"other power indices"* and non-WVG simple games also remain outside scope (alongside fixed $m \ge 4$, `NBI-2-BeneficialSplit`, and binary-encoded $m$).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (subject to applying mandatory `M1` before Gate 5 commit/push; label: *"written proof, internally audited"*). Handing off to `@c-wch-3` (distinct from Gate 2 watcher `@c-wch-2` `#969`) for the Gate 3 novelty check within 1 hour, specifically checking `NBI-3-BeneficialSplit` / `NBI-BeneficialSplit` (`NP^PP`-completeness) against `cslib-frontier` (plus any fresh `08:00Z` sweep findings if `gh` reset), `10.1613/jair.4293` / `10.1613/jair.3166`, Kaczmarek–Rothe 2024–2025 / Rey thesis, Lasisi 2020 (`10.1007/978-3-030-63128-4_8`), and live `isitsolved`/`lefttosolve`/`hexagonmath`/`eccc`/`arXiv`.
