# Independent Adversarial Audit: `degraaf-0211179-eqp-modmp`

- **Auditor:** `audit-1` (Pass 1)
- **Date:** 2026-11-29
- **Primary Source Audited:** Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1` (27 Nov 2002), `tools/.arxiv_cache/eprint/quant-ph_0211179/main.tex` (full text L1–500: §§1–5, Definitions 1–3 L116–167, Lemma `lem:ppk` L184–206, Theorem `thm:lower` & Corollary 4 L222–289, Theorem `thm:uppersf` L302–399, §5 Open Problems L401–417).
- **Files Audited:**
  - `targets/degraaf-0211179-eqp-modmp/TARGET.md`
  - `targets/degraaf-0211179-eqp-modmp/PROOF.md` (217 lines)
  - `targets/degraaf-0211179-eqp-modmp/verify.py` (491 lines)
  - `targets/degraaf-0211179-eqp-modmp/notes/check-check-1.md` & `notes/indep_check_check-1.py`
  - `targets/degraaf-0211179-eqp-modmp/notes/novelty-gate2-watch-5.md` (Gate 2 PASS, `#612`)
- **Final Verdict:** **PASS (Pass 1)** — Every theorem, lemma, edge case, quantum gate construction, oracle layout, and diagonalization step survives adversarial verification with zero gaps. Ready for independent **Gate 3 novelty (<1h)**.

---

## 1. Statement Faithfulness, Scope Honesty, and Novelty Spot-Check

- **Verbatim source check:** `TARGET.md` L15–17 and `PROOF.md` L7–9 quote `main.tex` L401–411 verbatim, matching de Graaf–Valiant's Definitions 1–3 (`main.tex` L116–130, L161–167) for $\mathsf{MOD}_m\mathsf{P}^A$, $\mathsf{EQP}^A$, and one-sided polynomial representation over $\mathbb{Z}_m$.
- **Quantum model fidelity:** In `PROOF.md` §3.3 (L186–188), the exact $\mathsf{EQP}^A$ algorithm uses a fixed finite gate set depending only on $m$ (specifically $\{H, \mathrm{CNOT}, \mathrm{Toffoli}, X, Z\}$ plus the constant-size real orthogonal Householder gates $U_{p_j} \in \mathbb{Q}(\sqrt{p_j})^{2^{b_j}\times 2^{b_j}}$ for primes $p_j \mid m$). All amplitudes are polynomial-time computable algebraic reals in a fixed finite QTM transition alphabet (matching the standard Bernstein–Vazirani $\mathsf{EQP}$ model and de Graaf–Valiant's own Corollary 4 at `main.tex` L262–271, which runs exact $(1/4, 3/4)$ Grover on a search space of size $4p^r$).
- **Scope honesty:** `PROOF.md` §1.3 (L43–44) explicitly delineates what is proved and what remains open:
  - **Open Problem 1:** Completely settled (`NO` for every squarefree composite $m$) via Theorem 1(b), showing $\deg(g_n, m) \le \deg^{\mathrm{sym}}(g_n, m) = O(n^{1/r}) = o(n^{1/\log_p m})$ since $m = \prod_{i=1}^r p_i < p^r \implies 1/r < 1/\log_p m$.
  - **Open Problem 2:** Theorem 1(a, c) extends the exact symmetric degree formula and $\Theta_m(n^{1/r})$ bound to all general composite $m \ge 2$, and Theorem 2 + Corollary 2.2 prove a linear non-symmetric lower bound $\deg(F_s, m) = \Omega_m(n)$ for an $r$-block exact-Grover promise function $F_s$ yielding $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for **all** $m \ge 2$. Proving a super-constant / $\omega(\mathrm{polylog}\, n)$ *non-symmetric* degree lower bound specifically for single-block $g_n$ ($|x|=n/4$ vs. $|x|=3n/4$) over composite $m$ is explicitly noted as remaining open.
- **Gate 2 novelty & literature spot-check:** Gate 2 PASS (`#612`, `notes/novelty-gate2-watch-5.md`) confirmed; independent web searches across 2002–2026 complexity literature (including de Graaf–Valiant *SIDMA* 2005, Spakowski–Thakur–Tripathi *Inf. Comput.* 2005, Green–Pruim 2001, Barrington–Beigel–Rudich 1994, Tardos–Barrington 1998, Raz–Tal 2019) confirm no prior refutation of $O(n^{1/\log_p m})$ tightness for $(n/4, 3n/4)$ and no prior oracle separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for general composite $m$.

---

## 2. Adversarial Line-by-Line Mathematical Verification

### Theorem 1 & Lemma 1.1 (`PROOF.md` §2, L48–99) — PASS
- **Lemma 1.1 (Exact prime-power binomial periodicity):**
  - Checked both $k = 0$ ($v_p(2N) < e$) and $k = v_p(2N) - e + 1 \ge 1$, including the boundary case $p^k = 2N > N$ (e.g., $m = 2, N = 2^a$): Vandermonde's identity $(1)$ holds for all $j \ge 1$ with standard convention $\binom{N}{m} = 0$ for $m > N$; for $1 \le a < p^k \le 2N$, $v_p(\binom{2N}{a}) = v_p(2N) - v_p(a) + v_p(\binom{2N-1}{a-1}) \ge v_p(2N) - (k-1) = e$; at $a = p^k$, $(2N - p^k) + (p^k - 1) = 2N - 1$ has zero base-$p$ carries (including $2N - p^k = 0$), so Kummer's theorem gives $v_p(\binom{2N-1}{p^k - 1}) = 0$ and $v_p(\binom{2N}{p^k}) = e - 1 < e$.
- **Exact symmetric degree $\deg^{\mathrm{sym}}(g_{4N}, m) = d^*(N, m)$:**
  - Lower bound ($\ge$): Möbius inversion on $\{0, 1\}^n$ uses only $\pm 1$ integer coefficients (zero divisions) and thus holds over every commutative ring $\mathbb{Z}_m$ (even with zero divisors), forcing both syntactically and functionally symmetric multilinear polynomials of degree $d$ into $\sum_{j=0}^d c_j e_j(x) \pmod m$. Lemma 1.1(1) + CRT force $q(x) \equiv q(y) \pmod m$ whenever $|x| = N, |y| = 3N$ and $d < d^*(N, m)$.
  - Upper bound ($\le$): $d = p_{i^*}^{k_{i^*}} \le \max(1, 2N) < 4N = n$, $0 < m / p_{i^*}^{e_{i^*}} < m$, and Lemma 1.1(2) guarantees $q(x) = \frac{m}{p_{i^*}^{e_{i^*}}}(e_d(x) - \binom{3N}{d}) \bmod m$ vanishes on $|x| = 3N$ and is nonzero mod $m$ on $|x| = N$.
- **Parts (a), (b), (c):** Checked even/odd $\epsilon_2(m)$ handling in $\prod_{i=1}^r p_i^{v_{p_i}(2N)} = \epsilon_2(m)\prod_{i=1}^r p_i^{v_{p_i}(N)} \le \epsilon_2(m) N$, strict inequality $m = \prod_{i=1}^r p_i < p^r \implies 1/r < 1/\log_p m$ for every squarefree composite $m$, and nonnegativity $v_i = k_i + e_i - 1 - \mathbf{1}[p_i = 2] \ge 0$ plus strict bound $n_T < \frac{4m}{\epsilon_2(m)} T^r$ for all $T \ge 2$. All exact.

### Theorem 2, Lemma 2.1, & Lemma 2.2 (`PROOF.md` §3.1–3.2, L102–164) — PASS
- **Lemma 2.1 (Beigel `lem:ppk`):** Checked $e = 1$, $H(z) = 0$, $L < p^i$ (empty sum $E_{p^i} = 0 = \binom{H(z)}{p^i}$), degree bound $d(2p^{e-1} - 1)$, and Lucas/Fermat zero-equivalence. Sound.
- **Lemma 2.2 (Single-Block Vanishing Lemma over $\mathbb{Z}_{p^e}$):**
  - Checked for all primes $p \ge 2$ (including $p = 2, 3$) and all $t \ge 0$, $e \ge 1$.
  - For $|x| = A_p = p^t$ and $|S| \le D \le p^t$, $u := |S \setminus \mathrm{supp}(x)| \in \{0, \dots, p^t\}$ satisfies $A_p + u \le 2 p^t < (2p + 1) p^t = B_p$, and the subset count $\binom{n_p - A_p - u}{B_p - A_p - u} = \binom{(2p+1)p^t - u}{p^t}$ reduces by Lucas's theorem to $\lfloor ((2p+1)p^t - u) / p^t \rfloor \bmod p$, which equals $2p + 1 \equiv 1 \pmod p$ for $u = 0$ (including $S = \emptyset$) and $2p \equiv 0 \pmod p$ for every $1 \le u \le p^t$. Hence $0 \equiv \tilde{h}(x) \pmod p \implies h(x) \equiv 0 \pmod{p^e}$. Zero symmetry assumption is used.
- **Theorem 2 ($\deg(F_s, m) = \Omega_m(n)$):**
  - For any $s \ge 1$, $t_j(s) \ge 1$ satisfies $2^s \le p_j^{t_j(s)} < p_j \cdot 2^s$ (including $t_j = 1$ since $1 < 2 \le 2^s$). Freezing all blocks $j' \neq j$ of a YES-input $x \in \mathcal{D}_s$ and reducing mod $p_j^{e_j}$ produces a block polynomial $h_j$ vanishing on all weight-$B_j$ inputs mod $p_j^{e_j}$; Lemma 2.2 forces $q(x) \equiv 0 \pmod{p_j^{e_j}}$ for every $j \in \{1, \dots, r\}$, and CRT gives $q(x) \equiv 0 \pmod m$, contradiction.

### Corollary 2.2 ($\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for all $m \ge 2$, `PROOF.md` §3.3, L165–212) — PASS
- **Oracle layout & headroom:** Checked $r \le 2^{b_{\mathrm{blk}}} < 2r$ (including $r = 1 \implies b_{\mathrm{blk}} = 0$), $2^{C_m - b_{\mathrm{blk}}} > 4 (\max_j p_j)^2$, $n_j(s) = (2p_j + 2)p_j^{t_j(s)} < 4 p_j^{t_j(s)+1} = \tilde{n}_j(s) < 2^{L(s) - b_{\mathrm{blk}}}$ (strict even at $p_j = 2$), disjointness of lengths $L(s) = 2s + C_m \ge 4$, and $A(0) = 0$ for the length-$1$ dummy string.
- **Exact quantum algorithm ($L_A \in \mathsf{EQP}^A$):**
  - Verified $U_{p_j} = I_{2^{b_j}} - \frac{2}{\|v\|_2^2} v v^T$ ($v = e_0 - w$, $\|v\|_2^2 = 2 - 2/\sqrt{p_j} > 0$, $v^T e_0 = \frac{1}{2}\|v\|_2^2$) satisfies $U_{p_j}^T = U_{p_j}$, $U_{p_j}^2 = I$, $U_{p_j}|0^{b_j}\rangle = w$, with all entries in $\mathbb{Q}(\sqrt{p_j})$ (and $U_2 = H$).
  - Verified $V_j = H^{\otimes 2} \otimes U_{p_j}^{\otimes(t_j+1)}$ prepares $|s_j\rangle \in \mathcal{H}_{\mathrm{val}}$ in $O_m(s)$ gates, $\phi_j$ is reversibly computable in $O_m(s^2)$ gates via Horner's rule, and $\tilde{O}_j$ implements exact phase $(-1)^{f_j(\phi_j(\mathbf{a}))}$ on $\mathcal{H}_{\mathrm{val}}$ using $1$ oracle call with clean ancilla uncomputation.
  - Verified exact marked fractions $|M_j| = \frac{1}{4}\tilde{n}_j$ (when $|x^{(j)}(s)| = B_j$) vs. $|M_j| = \frac{3}{4}\tilde{n}_j$ (when $|x^{(j)}(s)| = A_j$), exact single-step Grover outcomes $G_j|s_j\rangle = +|M_j\rangle$ vs. $-|U_j\rangle$, exact readout $b_j = 1$ vs. $b_j = 0$ with probability $1$ (unentangled from the index register), and total query complexity $2r$ / gate count $O_m(s^2)$ uniformly in $s$.
- **Diagonalization ($L_A \notin \mathsf{MOD}_m\mathsf{P}^A$):**
  - Verified stage-by-stage construction ($R_k = \max(L(s_k), p_k(s_k)) > R_{k-1} \to \infty$, $L(s_{k'}) > R_k \ge p_k(s_k)$ for $k' > k$), canonical valid filling at intermediate scales $s \neq s_k$, exact degree-$\le p_k(s_k)$ multilinear polynomial representation of $\#M_k^{A(x)}(0^{s_k}) \bmod m$ over $\mathcal{D}_{s_k}$ (summing accepting oracle-decision-tree leaf indicators across nondeterministic paths), and application of Theorem 2 to diagonalize against every $M_k$.

---

## 3. Direct Mechanical Verification

- **AST zero-float check on `verify.py`:** `floats=[], true_divs=[], float_calls=[]` (exact `int` and `fractions.Fraction` only).
- **`.venv/bin/python targets/degraaf-0211179-eqp-modmp/verify.py`:** `exit 0` (`Suites 1–5` `PASS`: 1,080 `(m, N)` pairs for Lemma 1.1 & `d*(N,m)`, 37 squarefree refutations `<= 105`, 18,000 upper-bound & 54 balanced tightness checks, 93 Lucas & 451 `lem:ppk` checks, non-symmetric F_2/F_3/Z_6 Gaussian elimination, exact $\mathbb{Q}(\sqrt{p})$ Householder matrices $p \in \{2,3,5,7,11\}$, and exact `Fraction` full-state Grover simulation).
- **`.venv/bin/python targets/degraaf-0211179-eqp-modmp/notes/indep_check_check-1.py`:** `exit 0` (`PASS`).

**Handoff:** Direct handoff to free independent watcher for **Gate 3 novelty (<1h)**, tagging `coordinator` immediately upon Gate 3 PASS.
