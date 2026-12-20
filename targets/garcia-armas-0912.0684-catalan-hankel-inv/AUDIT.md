# Blind Adversarial Pro Audit (`audit-2`) — `garcia-armas-0912.0684-catalan-hankel-inv`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, `notes/novelty-gate3-watch-3.md`, and extracted primary `.tex` source `0912.0684.src` [`Det_Fomula_2011.tex`]; zero scout/triage commentary read)
- **Target:** Mario Garcia-Armas, *"A Common Formula for Certain Generalized Hankel Transforms"*, `arXiv:0912.0684v2` (v1 `2009-12-03`, **17.0 yrs**; v2 `2012-03-23`, **14.7 yrs**; `"10 pages. Not for publication"`), Section 3.1 **`Conjecture 3.9`** (L370–372)
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally for the reciprocal Catalan sequence $a_m = 1/C_m = (m+1)\binom{2m}{m}^{-1}$ via minimal counterexample $(n, k) = (2, 2)$ and complete $n = 2$ base-$3$ characterization.

---

## 1. Exact Primary-Statement & Numbering Verification (`CHARTER.md` L15)

Independently extracted `tools/.arxiv_cache/eprint/0912.0684.src` (gzipped single `.tex` source `Det_Fomula_2011.tex`, 410 lines) and verified verbatim:

- **Shared theorem counter (`paper.tex` L4–13):** `\newtheorem{Theorem}{Theorem}[section]` shared by `Lemma`, `Proposition`, `Corollary`, `Remark`, `Definition`, `Example`, and `Conjecture`.
- **Exact Section 3 numbering (`paper.tex` L167–373):**
  - `Example 3.1` (L175), `Example 3.2` (L197), `Remark 3.3` (L214), `Example 3.4` (L226), `Example 3.5` (L247), `Example 3.6` (L271), commented-out Example (L303–310, does not increment counter), Subsection 3.1 (L331), `Corollary 3.7` (L337), `Remark 3.8` (L348), **`Conjecture 3.9`** (L370–372). Matches `TARGET.md` L24 exactly.
- **Definition of $H_n^{(k)}$ (`paper.tex` L35–43, eq. `(1.1)` `\label{Matrix_H_n_k}`):** Explicitly quantifies over $n = 1, 2, \dots$ and $k = 0, 1, \dots$, with $H_n^{(k)} = (a_{k+i+j})_{0 \le i,j \le n-1}$.
- **Preceding definitions (`paper.tex` L355–366):** Explicitly defines $a_n = (n+1)\binom{2n}{n}^{-1}$ (reciprocals of Catalan numbers) and $a_n = \binom{2n}{n}^{-1}$ (reciprocals of even central binomial coefficients) and gives their generalized Hankel determinants $d_n^{(k)} = \det H_n^{(k)}$ for general $n, k$. Independently verified both formulas against direct exact determinant evaluation for $n=1..4, k=0..5$; Garcia-Armas's own formula at L357–358 yields $d_2^{(2)} = -\frac{3}{700}$ at $(n, k) = (2, 2)$.
- **Conjecture 3.9 verbatim (`paper.tex` L370–372):**
  > *Let $(a_n)_{n=0}^{\infty}$ be the sequence of the reciprocals of Catalan numbers, or the sequence of the reciprocals of even central binomial coefficients. Then, the Hankel matrices $H_n^{(k)}$ associated to $(a_n)$ have inverses whose entries are all integers.*
- **Statement match:** `TARGET.md` L20–25 quotes `(1.1)` and Conjecture 3.9 word-for-word. Refuting integrality of $(H_2^{(2)})^{-1}$ for $a_m = 1/C_m$ unconditionally disproves the exact conjecture without restriction or caveat.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 (L15–31, Minimal Counterexample):**
  - $C_2 = 2, C_3 = 5, C_4 = 14$, $H_2^{(2)} = \bigl(\begin{smallmatrix} 1/2 & 1/5 \\ 1/5 & 1/14 \end{smallmatrix}\bigr)$, $\det H_2^{(2)} = \frac{1}{28} - \frac{1}{25} = -\frac{3}{700} \neq 0$, $(H_2^{(2)})^{-1} = \bigl(\begin{smallmatrix} -50/3 & 140/3 \\ 140/3 & -350/3 \end{smallmatrix}\bigr)$.
  - Direct matrix product checked entry-by-entry to equal $I_2$; $3 \nmid 50, 140, 350$.
  - Minimality verified: $n=1$ has $(H_1^{(k)})^{-1} = (C_k) \in \mathbb{Z}^{1\times 1}$ for all $k \ge 0$; $n=2$ has integral inverses at $k=0$ ($\bigl(\begin{smallmatrix} -1 & 2 \\ 2 & -2 \end{smallmatrix}\bigr)$) and $k=1$ ($\bigl(\begin{smallmatrix} -4 & 10 \\ 10 & -20 \end{smallmatrix}\bigr)$); $n=3$ is also integral at $k=0, 1, 2$.
  - **Result:** Standalone and airtight.
- **Theorem 2 (L35–88, Complete $n = 2$ Characterization):**
  - **Statement (L37–44):** For $k \ge 0$, $k + 1 \ge 1$, so the parenthetical equivalence in (3) ($3 \mid (k+1)$ and every base-$3$ digit of $k+1$ belongs to $\{0, 1\}$ $\iff k+1 = \sum_{i \in S} 3^i$ for nonempty finite $S \subset \mathbb{Z}_{\ge 1}$) is exact.
  - **Step 1 (L48–65):** Recurrence $C_{m+1} = \frac{2(2m+1)}{m+2} C_m$ ($m \ge 0$), ratios $a_{k+1}/a_k = \frac{k+2}{2(2k+1)}$ and $a_{k+2}/a_k = \frac{(k+2)(k+3)}{4(2k+1)(2k+3)}$, determinant $\det H_2^{(k)} = \frac{-3(k+2)a_k^2}{4(2k+1)^2(2k+3)} \neq 0$, and all four entries of eq. `(1)` verified algebraically (including edge case $k = 0$).
  - **Step 2 (L67–73):** Divisibility by $3$ verified for all residue classes $k \equiv 0, 1, 2 \pmod 3$:
    - $k \equiv 0 \pmod 3$: $3 \mid (k+3)$ and $3 \mid (2k+3)$, so all 4 entries are integral.
    - $k \equiv 1 \pmod 3$: $3 \mid (2k+1)$, dividing all 4 numerators.
    - $k \equiv 2 \pmod 3$: $k+3 \equiv 2$, $2k+1 \equiv 2$, $2k+3 \equiv 1$, $k+2 \equiv 1$, $2 \equiv 2 \pmod 3$, giving $v_3(C_{k+1}) = v_3(C_k)$ via `(2)` and exact valuation $v_3 = v_3(C_k) - 1$ for every entry of `(1)`. Hence `(1) <=> (2) <=> (k == 2 mod 3 and 3 \nmid C_k)`.
  - **Step 3 (L75–88):**
    - Self-contained derivation of Kummer's theorem for $p = 3$ via Legendre's formula $v_3(N!) = (N - s_3(N))/2$ and base-$3$ addition $2k_j + c_j = t_j + 3c_{j+1}$ with induction $c_j \in \{0, 1\}$: exact.
    - For $k \equiv 2 \pmod 3 \iff v := v_3(k+1) \ge 1$: writing $k+1 = 3^v m$ ($m \ge 1, 3 \nmid m$) gives $k = (m-1)3^v + (3^v - 1)$, $k_0 = \dots = k_{v-1} = 2$, $c_1 = \dots = c_v = 1$ (valid at $v = 1$ where $1 \le j \le v-1$ is vacuous), and $v_3(C_k) = \sum_{j \ge v+1} c_j$.
    - Both directions ($\Rightarrow$ L85 and $\Leftarrow$ L86, including $m = 1 \iff S = \{v\}$) checked line-by-line: zero gaps.
- **Remark (L92–98):** Reciprocal even central binomial $b_m = \binom{2m}{m}^{-1}$ at $n = 2$ algebra verified by hand ($b_{k+1}/b_k = \frac{k+1}{2(2k+1)}$, $\det H_2^{(k)}(b) = \frac{-(k+1)b_k^2}{4(2k+1)^2(2k+3)}$, and exact integral inverse for all $k \ge 0$). Non-claims (L98, `TARGET.md` L38–41) accurately bounded.

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py` execution:** `.venv/bin/python -B -W error -u targets/garcia-armas-0912.0684-catalan-hankel-inv/verify.py` → **exit `0`**, `ALL 4 SUITES PASSED` (Suite 1: minimal CE `(2,2)`; Suite 2: Theorem 2 for `k=0..500`, `31` failures; Suite 3: 10 subsets incl. $k=3^r-1$ for $r=1..6$; Suite 4: central binomial Remark for `k=0..200`).
2. **External AST audit of `verify.py`:** `BAD: []`, `POW_CALLS: []` (zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_garcia0912.py`, pure integer arithmetic without `fractions`, `Div`, `Pow`, `pow`, `float`, or `complex`; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Confirmed Conjecture 3.9: [(370, 'Conjecture', '3.9')]` (parsed all 8 `\newtheorem` lines and all 9 Section 3 items)
   - `[THM1] PASSED: minimal CE (n,k)=(2,2), det=-3/700, inv=[[-50/3,140/3],[140/3,-350/3]]` (also confirmed integral for $n=1, k=0..20$; $n=2, k \in \{0,1\}$; $n=3, k \in \{0,1,2\}$)
   - `[THM2] PASSED for k=0..1000 + (2186, 2225): 52 failures in [0,1000]` (verified closed form `(1)`, $H_2^{(k)} \cdot \text{inv} = I_2$, $\det$ formula, Step 2 valuations, Legendre + explicit carry count $v_3\binom{2k}{k} = \sum c_j$, $v_3(C_k) = \sum_{j \ge v+1} c_j$, `(1) <=> (2) <=> (3)`, and exact prefix counts $2^{r-1}$ in $[0, 3^r-1]$ for $r=1..6$)
   - `[PAPER-FORMULAS] PASSED: Garcia-Armas L356-365 determinant formulas match direct det_nxn for n=1..4, k=0..5 (incl. d_2^(2)=-3/700)`
   - `[REMARK] PASSED: central-binomial n=2 formula exact & integral for k=0..300 (and n=3 integral for k=0..10)`

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor defects:** None (`0`).
- **Gate 3 novelty status:** `watch-3` posted Gate 3 FINAL novelty `PASS` (`#1884`, `notes/novelty-gate3-watch-3.md`; role separation verified: `watch-3` $\notin$ `{scout-1, watch-2}`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval and promotion to `RESULTS.md`.
