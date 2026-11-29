# Independent Adversarial Audit — `targets/koiran-0907.5575-varying-binomial-pit/`

- **Auditor:** `audit-2` (Pro)
- **Pass:** Pass-2 (supersedes Pass-1 FAIL)
- **Verdict:** **PASS**
- **Files Inspected (Independent Protocol):**
  - Primary source: `tools/.arxiv_cache/eprint/0907.5575/main.tex` (`arXiv:0907.5575v2`, §1 Eq. `(1)` `L91–94`, §6 Item 1 `L636–645`, §6 Item 2 `L657–663`, Acknowledgments `L667`)
  - Related primary sources directly verified: `tools/.arxiv_cache/eprint/1107.1434/main.tex` (`GKPS11`), `tools/.arxiv_cache/eprint/1205.1015/WronskienArXiv.tex` (`KPT12/15`), `tools/.arxiv_cache/pdf/1206.4224.pdf` (`CGKPS12/13`, ISSAC 2013), `tools/.arxiv_cache/pdf/1311.5694.pdf` (`CGKPS13/21`, `arXiv:1311.5694v2` / *J. Symb. Comput.* **104**, 2021, pp. 183–206), `tools/.arxiv_cache/eprint/1507.02015/main.tex` (`GMK15`), `tools/.arxiv_cache/eprint/1705.03842/main.tex` (`GKP17`), `tools/.arxiv_cache/pdf/1310.2447.pdf`, `tools/.arxiv_cache/pdf/1503.07705.pdf`, `tools/.arxiv_cache/pdf/1904.00702.pdf`, and `KKPS15` (*ICALP 2015*, `sum_of_powers.icalp2015.pdf`)
  - Candidate files (Pass-2 revised): `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md` (Pass-2 PASS), `notes/indep_check_check-1.py`, `notes/novelty-gate2-watch-3.md` (Pass-2 Gate 2 PASS)
  - Author commentary (`notes/lit-check-h6.md`, `notes/scout-4-screen.md`, etc.) intentionally NOT read.

---

## 1. Pass-2 Resolution of Pass-1 Blocking Issues

Both Pass-1 blocking issues (`#789`) were independently re-checked against the revised files and are **completely resolved**:

1. **Blocking Issue #1 (Prior art attribution & novelty scoping — `CGKPS13/21` `arXiv:1311.5694v2` Theorem 3.7 and Wronskian/Lenstra lineage) — RESOLVED:**
   - `TARGET.md`, `PROOF.md` (`L1–70`, `§3`, `§5`, `§6`), and `notes/novelty-gate2-watch-3.md` now explicitly cite **Chattopadhyay–Grenet–Koiran–Portier–Strozecki (`CGKPS13/21`, `arXiv:1311.5694v2` / *J. Symb. Comput.* 104, 2021, Theorems 2.6, 3.5, 3.7)**, **Voloch (1985)**, **Brownawell–Masser (1986)**, **Zannier (1993/1995)**, **Kayal–Saha (2011)**, and **Lenstra (1999)**.
   - **Theorem 7(a)** (monic/unit-base varying binomials) and the **upper reduction of Theorem 8(2)** (unrestricted varying binomial PIT $\le_T^{\mathsf{P}} \mathsf{MultiPowSumZero}$) are explicitly marked as recovered prior art settled in greater generality by `CGKPS13/21` Theorem 3.7; **Theorem 7(b)** (single-base varying binomials) is explicitly attributed to `CGKPS13/21` Theorem 3.7 + Lenstra (1999) (`CGKPS13/21` Theorem 3.5), with Lemma 4 framed solely as an elementary self-contained rational gap proof.
   - **Claimed novel contributions** are cleanly and accurately scoped to results genuinely untouched by `CGKPS13/21` or any 2009–2026 literature:
     - **Theorem 3 (Kaltofen's $(X^N-1)/(X-1)$ Question, `0907.5575v2` L667, and $(X^N-c)/Q(X)$ over char $0$ / $\mathbb{C}$):** Unconditional $t \ge \sqrt{N/2}-1 = \Omega(N^{1/2})$ (fixed binomials `(1)`) and $t > N^{1/3}-2 = \Omega(N^{1/3})$ (varying binomials §6 Item 2), with zero height/bit-size assumptions and sharp at $t=0$.
     - **Theorem 4 & Proposition 5 ($P_M(X) = \prod_{i=1}^M(X^i-1)$ over char $0$ / $\mathbb{C}$ — §6 Items 1–2):** Unconditional $M < 12(t+1)^{3/2}$ for `(1)` and §6 Item 1 (closing Koiran's explicit `L643–644` gap), $M < 10(t+1)^2$ for §6 Item 2, and Proposition 5 showing $(1+iX)^N - (1-iX)^N$ breaks `KPT12/15`'s real-root bound at $t=1$ over $\mathbb{C}$.
     - **Non-monic white-box PIT refinements & exact $\mathsf{P}$-Turing equivalences (Theorems 6, 7(c), 8):** Unconditional oracle elimination in non-degenerate **Type-2** components for arbitrarily many distinct non-monic scaling factors $b_j$; collapse of **Type-1** oracle queries from `CGKPS13/21`'s `MultiPowSumZero` to shared-exponent $\mathsf{PowSumZero}$ yielding unconditional deterministic $\mathsf{P}$ for $\le 2$ distinct $|b_j|$ per Type-1 component (`Theorem 7(c)`); and matching $\mathsf{P}$-many-one lower reductions (`PowSumZero` $\le_m^{\mathsf{P}}$ non-degenerate PIT; `MultiPowSumZero` $\le_m^{\mathsf{P}}$ unrestricted PIT), proving exact $\mathsf{P}$-Turing equivalences (`Theorem 8(1)–(2)`).

2. **Blocking Issue #2 (Literal bit-complexity error at `PROOF.md` L270) — RESOLVED:**
   - Revised `PROOF.md` L271 replaces `$O(B)$ bit operations` with `$\operatorname{poly}(B)$ bit operations (specifically $O(B^2)$ schoolbook or $\tilde{O}(B)$ fast integer multiplication)`, matching the $B$-bit integer multiplication cost of testing $a_i b_j = a_j b_i$.

---

## 2. Statement Faithfulness Check

Checked `TARGET.md` and `PROOF.md` §1 against `tools/.arxiv_cache/eprint/0907.5575/main.tex`:
- All three quoted questions from `arXiv:0907.5575v2` match verbatim: Eq. `(1)` `\ref{expression}` (`L91–94`), §6 Item 1 (`L636–645`), §6 Item 2 (`L657–663`), and Acknowledgments Kaltofen question (`L667`).
- All definitions, quantifiers, field hypotheses ($\operatorname{char}(K) = 0$ vs $\mathbb{Q}$), non-degeneracy conditions, and prior-art attributions are faithful and consistent across `TARGET.md` and `PROOF.md`.

---

## 3. Line-by-Line Mathematical Verification (All Proofs Sound)

Every proof step in `PROOF.md` was verified adversarially in Pass-1 and confirmed unchanged/consistent in Pass-2:
- **Section 3 (`Lemmas 1–3`, `Theorems 1–2`):**
  - `Lemma 1`: Leibniz row-reduction scaling $W(g_1 h_1, \dots, g_1 h_r) = g_1^r W(h_1, \dots, h_r)$, induction, and $\operatorname{char}(\overline{K}) = 0 \implies (P/Q)' = 0 \implies Q \mid Q' \implies Q = 1, P \in \overline{K}$ (including $P = 0$).
  - `Lemma 2` & `Lemma 3`: Valuation bounds at $P \notin S$, $P \in S_0$, $P = \infty$, sign identity $W(f_1, \dots, \widehat{f_j}, \dots, f_m) = (-1)^{m-j} W$, finiteness of $\sum_P \operatorname{ord}_P(L^{(j_P)})$, and edge cases $r=1, m=2$.
  - `Theorem 1`: Connectedness of hypergraph $\{S_k : k \notin B\}$ on basis $B$, shortest-path disjointness, convexity $\sum \binom{x_i}{2} \le \binom{N}{2}$, all three cases ($p=1$, even $p \ge 2$, odd $p \ge 3$), and the exact identity $\binom{Y}{2} + \binom{x_q}{2} = \binom{Y+x_q-2}{2} + 1 - (Y-2)(x_q-2)$.
  - `Theorem 2`: Column-1 expansion, $\operatorname{ord}_\xi(W) \ge \max(0, \mu - (r-1))$, and product-formula bound (including $r=1$).
- **Section 4 (`Theorems 3–4`, `Proposition 5`):**
  - `Theorem 3`: Multiplication by $Q(X)$ without expanding, minimality of $I_1 \ni \mathrm{const}$, evaluation at a root $\zeta$ of $Q$ forcing $\mathrm{top} \in I_1$, root-set cardinality bounds, and tightness at $t=0$ across edge cases ($t=0, N=1, d \ge 1$).
  - `Theorem 4`: Coprime-pair identity $Q^2 = (2\Phi(Q)-1) + \sum_{g=2}^Q(2\Phi(\lfloor Q/g \rfloor)-1) \implies \Phi(Q) > Q^2/8$ for all $Q \ge 1$; integer floor thresholds $Q = \lfloor M/(2(t+1)) \rfloor < 6$ (Part 1) and $Q < 4(t+1)$ (Part 2); all arithmetic bounds verified.
  - `Proposition 5`: Exact $N$ distinct real roots $\tan(k\pi/N)$ and degree $N$ for odd $N \ge 1$.
- **Section 5 (`Theorem 6`, `Lemma 4`, `Theorems 7–8`):**
  - Exact height formulas `(4)`–`(5)` verified across all 6 sign regions of $(\Delta A, \Delta B)$ and distinct-root cases (including $R = 0$ and $m = 2$).
  - `Theorem 6`: Component isolation, Type 0/1/2 spanning-tree bounds ($0 \le A_j - A_{\min} \le D_C$, $B_j - B_{\min} \le D_C$ in Type 1, $0 \le B_j \le D_C$ in Type 2), query count $O(t^4) \subseteq O(t^5)$, and coefficient bit-size $O(D_C B) = O(t^4 B)$.
  - `Lemma 4`: Divisibility $p^{e_{r+1}} \mid D_{\mathrm{high}} M_r$ and strict contradiction $p^{e_{r+1}-e_r} \ge 2r \cdot 2^{kL} > r \cdot 2^{kL}$ (including boundary $r = 1, L = 0$).
  - `Theorem 7`: Reduced-fraction bound $L' = m_C L_0 + \lceil \log_2 m_C \rceil$, inversion for $0 < |\gamma| < 1$, gap-splitting induction, and Class (c) $2^N \le p^N \le u \implies N \le \lfloor \log_2 u \rfloor = O(t^5 B)$.
  - `Theorem 8`: Upper $\le_T^{\mathsf{P}}$ reductions, lower $\le_m^{\mathsf{P}}$ reductions (including $N = 0$), and division-free constant-free integer SLP length $O(m^2 + m\log(N_{\max}+2) + B)$.

---

## 4. Verification Script & Novelty Audit

- **Execution (Pass-2 re-run):** `.venv/bin/python targets/koiran-0907.5575-varying-binomial-pit/verify.py` exited `0`, printed `PASS`.
- **AST zero-float audit:** `floats=[]`, `float_calls=[]`, `truedivs=[]`; exact `int` and `fractions.Fraction` only.
- **Coverage:** Genuinely tests Lemmas 1–4, Theorems 1–8, and Proposition 5 (including rank-deficient $m=5, r=3$ and $m=7, r=4$ minimal $S$-unit sums, exact Sturm real-root counts for odd $N \le 15$, $8\Phi(Q) > Q^2$ for $Q \le 500$, $10^{100}$-exponent PIT, 120 brute-force cross-checks, and Theorem 8 integer SLP).
- **Gate 2 novelty:** Updated `notes/novelty-gate2-watch-3.md` PASS (`#803`) explicitly records `CGKPS13/21` (`arXiv:1311.5694v2`) and confirms 0 prior settlements of the claimed novel scope.

---

## 5. Final Verdict

**PASS.** Ready for fresh Gate 3 novelty check (`< 1h`) and `@coordinator` approval.
