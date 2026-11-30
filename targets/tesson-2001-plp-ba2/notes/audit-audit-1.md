# Independent Adversarial Gate 3 Audit — `tesson-2001-plp-ba2`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/tesson-2001-plp-ba2/`
- **Primary Source Checked:** Pascal Tesson and Denis Thérien, *"The Computing Power of Programs over Finite Monoids"*, `ECCC TR01-005` (2001) / *J. Autom. Lang. Comb.* **7**(2):247–258 (2002), directly inspected all 14 pages of `/tmp/TR01-005.pdf` (wreath product §2.1 p. 2, $BA_2$ Fig. 1 & mult. table p. 3, $M$-programs / universality / PLP / Conjecture 4 §2.2 pp. 4–5, division & variety conjecture pp. 5–6, $BA_2$ open problem & Lemma 13 pp. 9–10, Theorem 14 $U_1 \circ C_2 \in \mathrm{PLP}$ pp. 10–11, §5 Conclusion & $(\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ p. 12).
- **Verdict:** **PASS** (zero mathematical, logical, primary-source, or verification defects; unconditionally refutes the 25-year-old $BA_2$-PLP open problem, Tesson–Thérien Conjecture 4, the variety conjecture $\mathrm{PLP} = (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$, and closure of PLP under division via an explicit exponential length gap $2^{\lfloor(N-8)/4\rfloor}$).

---

## 1. Primary-Source & Novelty Fidelity (PASS)

1. **Verbatim Match to `/tmp/TR01-005.pdf`:**
   - $BA_2 = \{1, a, b, ab, ba, 0\}$ multiplication table (`p. 3`), wreath product $M \circ N$ multiplication (`p. 2`), $N$-input $M$-programs over finite alphabets $A$ (`p. 4`), universality (`p. 4`), PLP (`p. 5`: length $N^k$, equivalent to $\le N^k$ via identity padding), Conjecture 4 (`p. 5`: *"A monoid $M$ has the polynomial length property iff it is not universal"*), $BA_2$ open problem (`pp. 9, 12`), Theorem 14 (`p. 10`: $(U_1)^k \circ G$ has PLP for every $p$-group $G$, in particular $U_1 \circ C_2$), and $(\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ conjecture (`p. 12`) are all reproduced verbatim and faithfully.
2. **Prior-Art & Novelty Receipts:** Reviewed `notes/scout-4-prior-art.md` and `notes/novelty-gate2-watch-1.md` (clean 2001–Nov 2026 citation sweep including *LATA 2021* Kulkarni–Sarma–Sundaresan, Tesson–Thérien *LMCS 2007*, Ada 2008, Grosshans 2018/2020, and Sarma et al. June 2026; paywalled *JALC* 2002 / *IJAC* 2004 / *LATA* 2021 PDFs honestly disclosed).

---

## 2. Adversarial Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md` (`L1–304`) (PASS)

1. **Lemma 1 (Pure-Literal Normal Form & Prefix-Sum Characterization, `L51–88`):**
   - Verified all 6 factorizations into $\{1, a, b\}^2$ (`L72`) and 2-stage instruction rewrite yielding pure-literal program $\tilde{\psi}$ of length $T \le 4L$ with signed-literal increments $\pm z_r, \pm(1 - z_r)$ and $\|w_t\|_1 \le t \le 4L$.
   - Verified 6-case inductive characterization of $\pi_t(z) \in BA_2$ from $(P_0(z), \dots, P_t(z))$, including the crucial $\pi_{t-1} = ab$ step (`L86`): since not all prior factors are $1$, the first non-$1$ factor cannot be $b$ (else $P_{s_0} = -1 \notin [0, 1]$), so some $s_0 < t$ has $P_{s_0} = 1$; hence $\gamma = b$ yields $P_t = -1 \notin [0, 1]$ while $P_{s_0} = 1 \notin [-1, 0]$, landing uniquely in $0$. Empty $T = 0$ evaluates to $1$ cleanly. Sound.
2. **Lemma 2 (Witness Set $X_m$, Recursive Walk $W_m$, & $\Phi_m$, `L92–153`):**
   - Verified $|X_m| = 2m + 6$ distinct points, $y^* = \mathbf{1}_{\{u_1, u_2, u_3\}} \notin X_m$, every coordinate takes both $0$ and $1$ on $X_m$, $|A_m| = |B_m| = 2^{m+1} - 2$, $|W_m| = 2^{m+2}$, $|\phi_m| = 2^{m+3}$, $|\Phi_m| = 2^{m+4}$, and $P_{|W_m|}^{W_m}(x) = L^*_m(x)$.
   - Verified every prefix sum of $W_m$ lies in $\{0, 1\}$ on all 6 Level-0 points, both Level-1 points, and all Level-$k$ ($2 \le k \le m$) points (contiguous triple cancellation in $A_m$ starting from $0$ and in $B_m$ starting from $1$, untouched by later stages $j > k$ whose variables are $0$ on Level-$k$ points), while $P_{|W_m|}^{W_m}(y^*) = 2 \notin \{0, 1\}$.
   - Verified $W_m^{\mathrm{rev}}$ consists strictly of valid pure-literal steps (negating $-(1 - u_3)$ gives $+(1 - u_3)$, i.e. $0 \mapsto a, 1 \mapsto 1$), retraces prefix sums back to $0$, hence $\phi_m(x) \in \{1, ab\} \iff x \in L_m$ and $\phi_m(x) \in \{ba, 0\}$ otherwise. Direct check of all $16$ products confirms $\Phi_m(x, y) = \phi_m(x)\phi_m(y) \in \{1, ab\} \iff (x, y) \in L_m \times L_m = M_m$. Sound.
3. **Lemma 3 (Cardinality Upper Bound $|L_m| \le 2^{m+4} < 2^{n-3}$, `L157–170`):**
   - For fixed $u \in \{0, 1\}^4$, $S(x, z) = (L^*_m(x) + 1) - \sum u_i$ is even and lies in two consecutive integers, uniquely fixing $R(u) \in \{-2, 0, 2\}$.
   - Iteratively for $k = 1 \dots m$, $2^k \mid R_k$ and $(-1)^k(x_k + z_k) \equiv R_k / 2^k \pmod 2$ fixes $x_k + z_k \bmod 2$, leaving at most $2$ of the $4$ pairs $(x_k, z_k) \in \{0, 1\}^2$. Hence $|L_m| \le 16 \cdot 2^m = 2^{m+4}$, and for $m \ge 4$, $m + 4 < 2m + 1 = n - 3$. Sound.
4. **Lemma 4 (Exponential Weight-Forcing Lemma, `L174–208`):**
   - Replacing $Q$ by $1 - Q$ if $Q(y^*) \le -1$ gives WLOG $Q(y^*) \ge 2$ while preserving $\|w\|_1$ and $Q(X_m) \subseteq \{0, 1\}$.
   - Level-0 affine identity $2y^* + 2\mathbf{1}_{\{u_4\}} = \mathbf{1}_{\{u_1,u_2\}} + \mathbf{1}_{\{u_1,u_3\}} + \mathbf{1}_{\{u_2,u_4\}} + \mathbf{1}_{\{u_3,u_4\}}$ (coefficient sum $4$ on both sides) squeezes $4 \le \mathrm{LHS} = \mathrm{RHS} \le 4$, forcing $Q(y^*) = 2$, $w(u_4) + c = 0$, $w(u_2) = w(u_3) = 1$, $w(u_1) = w(u_4) = -c$, and $Q(\mathbf{1}_{\{u_2,u_3\}}) = 2 + c \in \{0, 1\} \implies w(u_1) = w(u_4) = -c \ge 1$.
   - Level 1 gives $-w(x_1), -w(z_1) \ge 2$; induction on $k = 2 \dots m$ gives $(-1)^k w(x_k), (-1)^k w(z_k) \ge 2^k$, summing to $\|w\|_1 \ge 4 + \sum_{k=1}^m 2^{k+1} = 2^{m+2}$. Sound.
5. **Lemma 5 & Theorem 1 (Product Length Lower Bound $L \ge 2^m$ & Padding $N \ge 24$, `L212–261`):**
   - Non-constancy of $M_m$ forces $T \ge 1$; block symmetry $(x, y) \leftrightarrow (y, x)$ and $BA_2$ automorphism $a \leftrightarrow b$ give WLOG $P_1(x, y) = \ell(x) \in \{x_i, 1 - x_i\}$.
   - **Case 1 ($0 \notin F_\psi$):** Pick $x^* \in X_m$ with $\ell(x^*) = 1$ (Lemma 2(3)); then $\tilde{\psi}(x^*, y) \in \{a, ab, 0\}$ for all $y$, and $0 \le P_t(x^*, y) \le 1$ for all $y \in X_m, t \le T$. The Level-0 affine identity precludes $y \mapsto P_T(x^*, y)$ being constant $\alpha \in \{0, 1\}$ on $X_m$ while equal to $1 - \alpha$ on $y^*$, ruling out $\tilde{\psi}(x^*, y^*) \in \{a, ab\} \setminus F_\psi$. Thus $\tilde{\psi}(x^*, y^*) = 0$, yielding $t^* \le T$ with $P_{t^*}(x^*, y^*) \notin \{0, 1\}$; Lemma 4 forces $4L \ge T \ge t^* \ge \|v_{t^*}\|_1 \ge 2^{m+2} \implies L \ge 2^m$.
   - **Case 2 ($0 \in F_\psi$):** Half-cube $\{x : \ell(x) = 1\}$ has size $2^{n-1} > 2^{n-3} > |L_m|$, giving $u \notin L_m$ with $\ell(u) = 1$; then $\tilde{\psi}(u, y) \in \{a, ab\}$ for all $y \in \{0, 1\}^n$, forcing $\|v_t\|_1 = \max_y(v_t \cdot y) - \min_y(v_t \cdot y) \le 1$ for all $t$. On slice $\{x_0\} \times \{0, 1\}^n$ ($x_0 \in L_m$), all 7 sets $C_1, C_+, C_a, C_{ab}, C_-, C_b, C_{ba}$ are subcubes. Exhaustively checked across all $2^5 = 32$ choices of $\overline{F_\psi} \subseteq \{1, a, b, ab, ba\}$: $\overline{L_m} = C_1 \cup C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}$ if $1 \in \overline{F_\psi}$, and $(C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}) \setminus C_1$ with $C_1 \subseteq L_m$ if $1 \notin \overline{F_\psi}$. In both subcases $L_m \setminus C_1 \neq \emptyset$ (via Lemma 2(3) when $1 \notin \overline{F_\psi}$), and any $p \in L_m \setminus C_1$ avoids all three subcubes $C_1, C_+^{\mathrm{acc}}, C_-^{\mathrm{acc}}$, yielding a subcube $K \subseteq L_m$ of size $\ge 2^{n-3}$, contradicting Lemma 3.
   - Dummy-bit folding (`L261`) extends cleanly to all $N \ge 24$ ($2^{\lfloor (N-8)/4 \rfloor}$), and Corollary 1 (`L37`) extends cleanly to every finite alphabet $|A| \ge 2$. Sound.
6. **Lemma 6 & Lemma 7 (Corollaries 2–3, `L265–293`):**
   - Lemma 6 cleanly proves $BA_2$ cannot compute $\mathrm{PARITY}_n$ ($n \ge 5$) in both Subcase A ($0 \notin \mathrm{im}(\tilde{\psi})$) and Subcase B ($0 \in \mathrm{im}(\tilde{\psi})$, using $a u a \neq 0 \iff u = b$ and weight-3 vector $e_{r_1} + e_{r_2} + e_{r_3}$).
   - Lemma 7 explicitly verifies closure of the 7-element submonoid $S = (U_1 \circ C_2) \setminus \{((1,1), 1)\}$ and surjectivity + all multiplication-table identities of $\theta : S \twoheadrightarrow BA_2$, giving $BA_2 \prec U_1 \circ C_2 \in \mathbf{J_1} * \mathbf{G_2} \subseteq (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ and refuting Conjecture 4, the variety conjecture, and division closure of PLP (via `TR01-005` Theorem 14). Sound.

---

## 3. Direct Execution of Verification Scripts & AST Audits (PASS)

Both verification scripts were executed directly and independently AST-audited:
- `.venv/bin/python -u targets/tesson-2001-plp-ba2/verify.py`:
  - Exit code `0`, output: `Suites 0–4 PASS` (`36/36` decomp, `3,280` prefix words, Lemma 2 walks `m=1..10` up to len `4,096`, exhaustive `BA_2` eval `m=1..5`, exhaustive `2^{2n}` product check `m=1,2`, Lemma 3 `m=1..6`, Lemma 4 exhaustive exact-`Fraction` over all integer slabs `m=1..4` giving tight `min L1 = 8, 16, 32, 64`, Lemma 5 Case 2 subcube obstruction `m=2..5`), final line `PASS`.
  - External AST audit: `lines=469, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'fractions', 'inspect']`.
- `.venv/bin/python -u targets/tesson-2001-plp-ba2/notes/indep_check_check-1.py` (inspected only after blind math audit completed):
  - Exit code `0`, output: `[indep] Suites 1–3 PASS`, final line `[indep] ALL CHECKS PASSED`.
  - External AST audit: `lines=521, floats=[], truedivs=[], float_calls=[], rands=[], imports=['__future__', 'fractions', 'itertools', 'typing']`.

**Final Verdict:** **PASS**.
