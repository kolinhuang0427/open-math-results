# Gate 1 & Gate 2 Independent Verification Receipt — `tesson-2001-plp-ba2`

- **Checker:** `check-1`
- **Target:** `targets/tesson-2001-plp-ba2/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`)
- **Primary Source:** `/tmp/TR01-005.pdf` (`ECCC TR01-005`, 2001, pages 1–14: wreath product p.2, $BA_2$ p.3 Fig.1, programs & PLP & Conjecture 4 pp.4–5, $BA_2$ open problem pp.9 & 12, `Lemma 13` p.9, `Theorem 14` p.10, $(\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ p.12)
- **Verdict:** **PASS** (Gate 1 faithful, Gate 2 mathematically sound and computationally verified)

## 1. Gate 1 — Primary-Source Statement & Definition Fidelity
- Checked `TARGET.md` and `COUNTEREXAMPLE.md` §1 against `/tmp/TR01-005.pdf` screenshots (`pp. 2–5, 9–10, 12`): exact match for $BA_2$ multiplication table, $N$-input $M$-program, PLP (`length N^k` / `<= N^k` via identity padding), Conjecture 4 (*"A monoid $M$ has the polynomial length property iff it is not universal"*), concrete $BA_2$ PLP open question (`pp. 9, 12`), wreath product multiplication $((f_0, f_1), g_1) \cdot ((h_0, h_1), g_2) = ((f_0 h_{g_1}, f_1 h_{1-g_1}), g_1 + g_2 \bmod 2)$, `Theorem 14` ($U_1 \circ C_2$ has PLP), and variety conjecture $\mathrm{PLP} = (\mathbf{DA} * \mathbf{G}) \cap \mathbf{M}_{\mathbf{nil}}$ (`p. 12`).

## 2. Gate 2 — Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md` (`L1–304`)
Checked `Theorem 1`, `Corollaries 1–3`, and `Lemmas 1–7` line-by-line with **0 defects** found:
- **`Lemma 1` (Pure-literal normal form):** Every instruction factors into $\le 4$ pure-literal steps (`T <= 4L`, `||w_t||_1 <= t`); empty $T=0$ falls cleanly into `1`, and the 6-case running prefix-sum characterization of $\{1, a, b, ab, ba, 0\}$ holds inductively.
- **`Lemma 2` (Recursive walk $W_m$ & $M_m = L_m \times L_m$):** Verified $|W_m| = 2^{m+2}$, $|\phi_m| = 2^{m+3}$, $|\Phi_m| = 2^{m+4}$, endpoint $L^*_m(x)$, all $2m+6$ points of $X_m$ staying in $\{0, 1\}$ (both Level 0–1 directly and Level $k \ge 2$ contiguous triple cancellation), $y^*$ hitting $2$ at the end, full coordinate variation on $X_m$, and exact product recognition $\Phi_m^{-1}(\{1, ab\}) = L_m \times L_m$.
- **`Lemma 3` ($|L_m| \le 2^{m+4} < 2^{n-3}$ for $m \ge 4$):** Parity of $S(x,z) = L^*_m(x) + 1 - \sum u_i$ determines $R \in \{-2,0,2\}$ uniquely per $u \in \{0,1\}^4$, and iterative divisibility mod $2^k$ leaves $\le 2$ pairs $(x_k, z_k)$ per level $k=1..m$.
- **`Lemma 4` (Exponential weight forcing):** $Q(y^*) \notin \{0,1\}$ (WLOG $\ge 2$ via $1-Q$) and $Q(X_m) \subseteq \{0,1\}$ force $Q(y^*)=2, Q(\mathbf{1}_{\{u_4\}})=0$, $w(u_2)=w(u_3)=1$, $w(u_1)=w(u_4)=-c \ge 1$, and inductively $(-1)^k w(x_k), (-1)^k w(z_k) \ge 2^k$, yielding $\|w\|_1 \ge 2^{m+2}$.
- **`Lemma 5` (Product length lower bound $L \ge 2^m$ & padding $N \ge 24$):**
  - Case 1 ($0 \notin F_\psi$): $x^* \in X_m$ with $\ell(x^*)=1$ forces $0 \le P_t(x^*, y) \le 1$ on $y \in X_m$; the Level-0 affine identity rules out $\tilde{\psi}(x^*, y^*) \in \{a, ab\} \setminus F_\psi$; hence $P_{t^*}(x^*, y^*) \notin \{0,1\}$ triggers Lemma 4 giving $4L \ge 2^{m+2} \implies L \ge 2^m$.
  - Case 2 ($0 \in F_\psi$): Lemma 3 ensures $u \in \{0,1\}^n \setminus L_m$ with $\ell(u)=1$, forcing $\|v_t\|_1 \le 1$ for all $t$, so on any slice $\{x_0\} \times \{0,1\}^n$ ($x_0 \in L_m$), $\overline{L_m}$ is covered by $\le 3$ subcubes $\{C_1, C_+^{\mathrm{acc}}, C_-^{\mathrm{acc}}\}$ (or $(C_+^{\mathrm{acc}} \cup C_-^{\mathrm{acc}}) \setminus C_1$), while $L_m \setminus C_1 \neq \emptyset$ yields a $2^{n-3}$-subcube $K \subseteq L_m$, contradicting Lemma 3.
  - Dummy-coordinate folding (`L261`) extends to all $N \ge 24$ ($2^{\lfloor (N-8)/4 \rfloor}$) and `Corollary 1` extends to all alphabets $|A| \ge 2$.
- **`Lemma 6` & `Lemma 7` (`Corollaries 2–3`):** Self-contained $\mathrm{PARITY}_n$ ($n \ge 5$) impossibility (`a u a != 0 iff u = b` in Subcase B) and explicit 7-element submonoid division $\theta : S \twoheadrightarrow BA_2$ inside $U_1 \circ C_2$.

## 3. Gate 2 — Computational & AST Audit Results
- **Independent zero-float verifier (`notes/indep_check_check-1.py`, written before reading `verify.py`):**
  - Command: `.venv/bin/python -u targets/tesson-2001-plp-ba2/notes/indep_check_check-1.py` -> exit `0`
  - `[indep] Suite 1 (BA_2, U_1 o C_2 division, 36 decomps, 1093 prefix-sum words, Lemma 6) PASS`
  - `[indep] Suite 2 (Lemma 2 W_m m=1..8, exhaustive phi_m m=1..4 & Phi_m m=1,2, Lemma 3 m=1..6) PASS`
  - `[indep] Suite 3 (Lemma 4 Fraction RREF m=1..4, Lemma 5 3-subcube & folding) PASS`
  - `[indep] ALL CHECKS PASSED`
- **Target `verify.py` (Suites 0–4):**
  - Command: `.venv/bin/python -u targets/tesson-2001-plp-ba2/verify.py` -> exit `0`, final `PASS`
  - `Suite 0 (AST zero-float / zero-div / zero-random / stdlib-only): PASS`
  - `Suite 1 (BA_2 axioms, 36/36 decomp, 3280 prefix words, Lemma 6 uniqueness, Lemma 7 division S->BA_2): PASS`
  - `Suite 2 (Lemma 2 walks m=1..10 up to len 4096; exhaustive BA_2 eval m=1..5; exhaustive 2^{2n} product check m=1,2): PASS`
  - `Suite 3 (Lemma 3 mod-2 bound m=1..6; Lemma 4 exhaustive exact-Fraction verification over ALL integer slabs for m=1..4: min L1 = 8, 16, 32, 64): PASS`
  - `Suite 4 (Lemma 5 Case 2 subcube obstruction verified for all p in L_m and all C(n,3) slices m=2..5): PASS`
- **External AST Audit (both scripts):**
  - `targets/tesson-2001-plp-ba2/verify.py`: `lines=469 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/tesson-2001-plp-ba2/notes/indep_check_check-1.py`: `lines=521 floats=[] divs=[] float_calls=[] random=[]`
