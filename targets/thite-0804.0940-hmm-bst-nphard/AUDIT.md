# Blind Adversarial Audit (`audit-1`) — `thite-0804.0940-hmm-bst-nphard`

**Verdict: `PASS`**

## 1. Exact Primary Statement, Model Fidelity, & `CHARTER.md` L15 Match

- **Primary source:** Extracted `1introduction.tex`, `3main.tex`, and `4openconclusion.tex` from `tools/.arxiv_cache/eprint/0804.0940.src` — Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, M.S. Thesis, UIUC CSL Technical Report `UILU-ENG-00-2215 ACT-142` (November 2000); `arXiv:0804.0940v1` (`cs.DS`, 2008-04-07). **Age: 26.1 years.**
- **Verbatim conjecture (`4openconclusion.tex` L118–121, §4.2.2 *NP-hardness*):**
  > `\begin{conjecture} The problem of constructing a BST of minimum cost on the HMM with $h=\Omega(n)$ levels in the memory hierarchy is NP-hard. \end{conjecture}`
  Matches `TARGET.md` L21 and `PROOF.md` L6 verbatim.
- **Exact model fidelity (`3main.tex` L40–68, L110–175; `4openconclusion.tex` L107–128, L154–204):**
  - Confirmed `3main.tex` L66–68 imposes **no** assumption on level sizes $m_1, \dots, m_h$, and L110–113 explicitly studies *"an arbitrary memory cost function $\mu : \{1, 2, \dots, n\} \to \mathbb{N}$"* (reaffirmed at `4openconclusion.tex` L107–109: *"our algorithms do not assume any relationship between the costs $c_l$"*). Thus arbitrary polynomial-size positive integer costs $1 \le c_1 < \dots < c_h$ are part of the exact problem specification.
  - Confirmed `PROOF.md` handles **all** external-node cost conventions simultaneously: Convention A (`3main.tex` L136–157, external leaves inherit parent slot — both $\min_\phi \mathrm{cost}_A$ and heap-ordered $\phi^*$), Convention B (`4openconclusion.tex` L167–200, $2n+1$ distinct slots), and pure internal-only cost (`1introduction.tex` L137–139 lifted to HMM). All three coincide identically when $q_j = 0$, and Corollary 2 proves strong `NP`-hardness simultaneously for all three with strictly positive integer frequencies $p_i, q_j \ge 1$ (equivalently strictly positive probabilities summing to $1$) and strictly distinct costs ($h = n$ / $h = 2n+1$).
- **`CHARTER.md` L15:** Complete, unconditional, self-contained **strong `NP`-hardness** proof (`h \ge 6t + 4 > n/4 = \Omega(n)` in Theorem 1, strict `h = n` in Corollary 1, strictly positive `p_i, q_j \ge 1` under all conventions in Corollary 2).

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

Every step, sign, inequality, boundary condition, and complexity bound in `PROOF.md` (L1–275) was audited by hand; **0 blocking defects found**:

1. **Lemma 1 (`3DM <=_p Balanced Restricted-N3DM`, L50–95):**
   - When every $i \in [q]$ has $d_A(i), d_B(i), d_C(i) \ge 1$, $t \ge q \ge 1$, $r = 6t \ge 6$, $k^* = 3t$. (Degree-$0$ elements map to a constant-size $n = 11$ NO-instance.)
   - All $6q$ values $A_{\mathrm{unsel}}, A_{\mathrm{sel}}, B_{\mathrm{unsel}}, B_{\mathrm{sel}}, C_{\mathrm{sel}}, C_{\mathrm{unsel}}$ lie in disjoint intervals $[10u, 10u+2]$ ($1 \le u \le 3q$), hence are pairwise distinct in $[10, 30q+2]$.
   - With $Y_s = 1000qs$ ($30q + 2 < 1000q$ for all $q \ge 1$), both $\mathrm{Sel}_s$ and $\mathrm{Unsel}_s$ yield exact sums $(d_{s,1}, d_{s,2}, d_{s,3})$, all $3t$ values of $Y^*$ and $3t$ values of $D^*$ are pairwise distinct, and triple $s$'s 6-cycle uniquely forces $S \cap (\text{triple } s) \in \{\mathrm{Sel}_s, \mathrm{Unsel}_s\}$. Matching $X^*$ forces every $A_{\mathrm{sel}}(i), B_{\mathrm{sel}}(j), C_{\mathrm{sel}}(k)$ once across selected triples, giving an exact 3DM iff YES.
2. **Section 4 Parameters & Cost Monotonicity (L98–150):**
   - $U = \max(\{x_j, y_j, x_j+y_j\} \cup Y^* \cup D^*) \ge 2$ bounds all $x_j, y_j, d_j, d^*_{(t)}, \bar{v}^*_{(t)}, h^*_{(t)}$.
   - $C_1 = r^2 + 2 \ge 6$, $R = 10(U + C_1) \implies C_1 < 0.1 R$ and $2U < 0.2 R$, guaranteeing strict separation across all 6 segments of $\mu$ and $h \ge 6t + 4 > n/4 = \Omega(n)$ when coming from Lemma 1.
   - $\Lambda \ge \max(\max_j \tilde{\ell}_j, C_{3A} U)$ bounds every micro-offset $\tilde{\ell}_j, C_{3A} x_j, C_{3A} y_j, C_{3A}(x_j+y_j) \in (0, \Lambda]$, and $\tilde{M} = (r+10)\Lambda + 1 > 12\Lambda$.
3. **Lemma 2 (Separator Decoupling, L156–169):**
   - Any non-separator-clean BST has at least $r$ internal nodes with subtree weight $\ge H$, so $\mathrm{cost}(T) \ge \mu(r) H = C_1 H = (r^2+2)H$.
   - Any separator-clean tree with optimal top separator tree (and in particular $\tau + C_{3A}$) has cost $< (r-1)^2 H + (r+3C_4)\sum W(B_j) + H < ((r-1)^2+2)H < (r^2+2)H = C_1 H$ for all $r \ge 2$ (verified using Lemma 5's non-circular algebraic identity for $\tau_{\mathrm{nr}} \le \mathrm{cost}_{\mathrm{nr}}(S_0)$).
   - Every separator-clean BST decomposes uniquely into an upward-closed prefix $T_{\mathrm{sep}}$ on $\{S_1, \dots, S_{r-1}\}$ (occupying slots $1..r-1$, cost $1$) and $r$ independent 3-key BSTs $T_1, \dots, T_r$ (whose roots have weight $> 300\tilde{M} > 201\tilde{M} > \max$ non-root weight, occupying slots $r..2r-1$ at flat cost $C_1$).
4. **Lemma 3 (Block Dominance, L170–179):** Checked all $C_3 = 5$ BST shapes on $(a_j < b_j < c_j)$: `T3`, `T4`, `T5` are each strictly componentwise greater than `ZIG-R` in their sorted non-root weight pairs, so strict monotonicity of $\sum \mu(k) w_{(k)}$ eliminates `T3, T4, T5` from every optimal BST.
5. **Lemma 4 (Cardinality Enforcement $|S| = k^*$, L180–206):** Verified slot-by-slot $\alpha(k)$ differences:
   - $k = k^* + \delta$: $M(k) - A_{\mathrm{macro}} \ge (60 C_{3A} - 20 C_{3B})\delta\tilde{M} = 40000 R \delta\tilde{M}$.
   - $k = k^* - \delta$: $M(k) - A_{\mathrm{macro}} \ge (-60 C_2 + 20(C_4 - 2U))\delta\tilde{M} \ge 39996 R \delta\tilde{M}$.
   - Micro-offset slack $\tau_{\mathrm{nr}} - A_{\mathrm{macro}} \le 2r C_4 (2\Lambda) = 20000 r R \Lambda$, yielding $\mathrm{cost}_{\mathrm{nr}}(S) - \tau_{\mathrm{nr}} > 399960 R \Lambda > 2000 R = C_{3A}$.
6. **Lemma 5 (Completed-Squares Identity, L208–230):** Verified every term and sign of the cancellation of $C_2 \sum_{j \in S} d_j$, $-C_{3B} \sum_{j \in S} x_j$, and $C_4 \sum_{j \in S} y_j$, plus $-\sum_{j \in S} x_j^2 = -\sum_{j=1}^r x_j^2 + \sum_{j \notin S} x_j^2$, giving $\mathrm{cost}_{\mathrm{nr}}(S) = \tau_{\mathrm{nr}} + C_{3A}[\sum (d_{(t)}-d^*_{(t)})^2 + \sum (\bar{x}_{(t)}-\bar{v}^*_{(t)})^2 + \sum (y_{(t)}-h^*_{(t)})^2]$ verbatim. Zero circularity with Lemmas 2 and 4.
7. **Strong Polynomiality & Corollaries 1–2 (L232–266):** All integers (including $H = O(n^8)$, $Q = O(n^{11})$, $K_q = O(n^{15})$, $\tau'' = O(n^{37})$) are polynomially bounded in $n$ ($O(\log n)$ bits), and Knuth's DP computes $\mathrm{OPT}_{\mathrm{sep}}$ in $O(r^3)$ integer operations. Perturbation bounds $0 < \sum k w_{(k)} \le Q - 1$ (Corollary 1) and pointwise $[0, K_q - 1]$ excess (Corollary 2, holding for Convention A $\min_\phi$, Convention A heap-ordered $\phi^*$, pure internal-only cost, and Convention B) cleanly separate YES ($\le \tau''$) from NO ($\ge \tau'' + 1$).

*(Minor non-blocking note: `PROOF.md` L64 refers to *"Section 6"* for the exhaustive $n = 11$ verification; it is summarized in Section 7 L273 and implemented in `verify.py` L292 `N11_NO`. Also note `TARGET.md` remains `status: open` per brief until Gate 3 sign-off.)*

---

## 3. Independent Verification & External AST Audit

- **Author `verify.py` execution:** `.venv/bin/python -B -W error -u targets/thite-0804.0940-hmm-bst-nphard/verify.py` → **exit `0`** (`ALL VERIFICATION CHECKS PASSED`).
- **Independent clean-room zero-float verifier** (`/Users/kolin/.gemini/antigravity/brain/6a0b33da-53df-44dd-bc47-1924674259d3/scratch/audit1_thite.py`, implemented from `PROOF.md` and `4openconclusion.tex` alone), executed with `.venv/bin/python -B -W error -u` → **exit `0`**:
  - External AST audit of `verify.py`: `lines=564`, stdlib-only (`collections.Counter`, `functools.lru_cache`, `itertools.{combinations,product}`), `bad=0` (zero floats/complex/`ast.Div`/`ast.Pow`/`eval`/`exec`).
  - Re-verified Thite's $n = 3$ thesis example verbatim (`(983, 16752)` and `(990, 16730)`).
  - Re-verified exhaustive ALL $C_{11} = 58,786$ BSTs on YES and NO instances under Theorem 1 ($q=0$), Corollary 1 ($h = n$), and Corollary 2 under **all three** $q = 1$ interpretations (pure internal-only, Convention A `3main.tex`, and Convention B `4openconclusion.tex`).
  - Re-verified end-to-end `3DM -> Balanced Restricted-N3DM -> HMM-BST` up to **`n = 119, h = 51` ($> n/4$)** including an additional tricky 3-way-coverable NO instance.
- **Brief `search_web` check:** Confirmed zero prior `NP`-hardness proofs of Thite's HMM-BST conjecture (`h = \Omega(n)`).
