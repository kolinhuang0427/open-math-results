# Independent R1 Audit Report: `cela-1102.3030-wiener-min-qap`

- **Auditor:** `@audit-2` (blind Pro R1 audit; read only primary source `tools/.arxiv_cache/eprint/1102.3030.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Target:** E. Çela, N. S. Schmuck, S. Wimer, and G. J. Woeginger, *"The Wiener maximum quadratic assignment problem"*, `arXiv:1102.3030v3` (`WienerMaxQAP.tex`, L111–137 & Section 5 *Conclusions* L675–685; published in *Discrete Optimization* **8**(3):411–416, 2011, `DOI:10.1016/j.disopt.2011.02.002`).
- **Claimed Result:** **Wiener Min-QAP is solvable in strongly polynomial time $O(n^4)$** exact integer arithmetic operations (and $O(n^4 \cdot \operatorname{poly}(B))$ bit operations), placing the optimization problem in $\mathsf{FP}$ and the decision problem in $\mathsf{P}$ (hence not $\mathsf{NP}$-hard unless $\mathsf{P} = \mathsf{NP}$).
- **Verdict:** **PASS** (`0` blocking defects; `4` minor non-blocking nits `N1`–`N4`).
- **Verification label:** `"written proof, internally audited"` (supported by exact zero-float `verify.py` + independent clean-room adversarial full $8!$ and $n = 14$ 200-bit / max-collinear brute-force fuzzing).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 | Size / EOF |
| :--- | :--- | :--- |
| `targets/cela-1102.3030-wiener-min-qap/TARGET.md` | `46a1ec06dbf6b61fcf8aecd1430029c744733e5df6405ce6f158e1533340bdae` (`46a1ec06`) | `7,222` bytes, `trailing_nl=True` |
| `targets/cela-1102.3030-wiener-min-qap/PROOF.md` | `045f3bf5124013dc9a3c6ed0444b5282537a043061fd4f9f463878e22a767c6f` (`045f3bf5`) | `28,599` bytes, `trailing_nl=True` |
| `targets/cela-1102.3030-wiener-min-qap/verify.py` | `fc8f23ac77bca0761cb8623109d2ac534afbed7f84fb667d4cbbe5e35f8ad97a` (`fc8f23ac`) | `24,841` bytes, `trailing_nl=True` |
| `tools/.arxiv_cache/eprint/1102.3030.src` (`WienerMaxQAP.tex`, 796 lines) | `8e7f965389c3f18c1cb1d4c5f6098dbb5ad0f0cfe88031f5fe875e5be2c1112e` (`8e7f9653`) | `10,966` bytes (gzip tex) |

---

## 2. Primary-Source Fidelity & Strict L15 Completeness

Checked verbatim against `WienerMaxQAP.tex` inside `tools/.arxiv_cache/eprint/1102.3030.src`:

1. **Exact Instance & Objective (`L111–137`):**
   - Product matrix $A = (a_{ij})$ with $a_{ij} = \alpha_i \alpha_j$ for non-negative integers $\alpha_1 \le \dots \le \alpha_n \in \mathbb{Z}_{\ge 0}$.
   - 1D-distance matrix $B = (b_{ij})$ with $b_{ij} = |\beta_i - \beta_j|$ for integers $\beta_1 \le \dots \le \beta_n \in \mathbb{Z}$.
   - Objective $Z_\pi(A, B) = \sum_{i=1}^n \sum_{j=1}^n \alpha_{\pi(i)} \alpha_{\pi(j)} |\beta_i - \beta_j|$.
2. **Exact Open Problem (`Section 5`, `L675–685`):**
   > *"Another open problem concerns the Wiener Min-QAP, where the goal is to minimize the objective value in (\ref{eq:wqap}). ... The main gap in our knowledge concerns the complexity of the Wiener Min-QAP, and we pose the open problem of deciding whether it actually is NP-hard."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
3. **Strict L15 Completeness:**
   Handles **all** valid instances ($n \ge 1$, unsorted or sorted, arbitrary ties in $\alpha$ or $\beta$, zero weights $\alpha_i = 0$, all-zero $\alpha$, constant $\beta$, negative $\beta$, explicit matrix input $(A, B)$ via exact $\alpha_i = \sqrt{a_{ii}}$ and $\hat{\beta}_i = b_{ui}$ recovery) with zero unproven assumptions, resolving the Section 5 open problem completely in the negative (in $\mathsf{P}$ / $\mathsf{FP}$, strongly polynomial $O(n^4)$ arithmetic operations on vector input $(\alpha, \beta)$).

---

## 3. Mathematical Audit of Every Step

1. **Step 1 — Quadratic Reformulation (`PROOF.md:L25–30`):**
   Independently verified: $Z_\pi(A, B) = 2 \sum_{r=1}^{n-1} d_r S_r(\pi)(T - S_r(\pi))$ and $4S(T - S) = T^2 - (2S - T)^2$, yielding $2 Z_\pi(A, B) = T^2(\beta_n - \beta_1) - \Phi(\pi)$ with $\Phi(\pi) = \sum_{r=1}^{n-1} d_r (2 S_r(\pi) - T)^2$, where $T^2(\beta_n - \beta_1) - \Phi(\pi)$ is always a non-negative multiple of $4$. Exact.
2. **Step 2 — Lemma 1: Tie- and Zero-Safe Pyramidal Optimality (`PROOF.md:L34–63`):**
   Independently verified by induction on $n$ with arbitrary boundary weights $L_0, R_0 \in \mathbb{Z}_{\ge 0}$:
   - Base cases $n \in \{1, 2\}$ and constant-$\beta$ case ($s = 1$) are exact.
   - Maximal constant-$\beta$ block partition $B_1, \dots, B_s$ ($s \ge 2$) guarantees intra-block reordering invariance of $\Phi_{L_0, R_0}$ and strict positivity $d_{u_1 - 1} > 0$, $d_{v_2} > 0$ across block boundaries.
   - If $m_1 > b$ and $m_s > b$ (where $b = \alpha_1 \ge 0$), taking the maximal contiguous block interval $[t_1, t_2]$ with $m_t = b$ gives $a > b$, $c > b$, $S_{\mathrm{mid}} \ge 0$, and $T_{\mathrm{tot}} = \tilde{L} + a + b + S_{\mathrm{mid}} + c + \tilde{R}$ (holds identically for $t_1 = t_2$ and $t_1 < t_2$, and even when $b = 0$).
   - Independently re-expanded both boundary swaps:
     - Swap 1 ($u_1 - 1 \leftrightarrow u_1$): $\Delta \Phi = 4 d_{u_1 - 1}(a - b)(S_{\mathrm{mid}} + c + \tilde{R} - \tilde{L}) \le 0 \implies S_{\mathrm{mid}} + c + \tilde{R} - \tilde{L} \le 0$.
     - Swap 2 ($v_2 \leftrightarrow v_2 + 1$): $\Delta \Phi = 4 d_{v_2}(c - b)(S_{\mathrm{mid}} + a + \tilde{L} - \tilde{R}) \le 0 \implies S_{\mathrm{mid}} + a + \tilde{L} - \tilde{R} \le 0$.
     - Sum: $2 S_{\mathrm{mid}} + a + c \le 0$, contradicting $S_{\mathrm{mid}} \ge 0$ and $a, c > b \ge 0$.
   - Equal-$\alpha$ label swap to force $\pi(1) = 1$ (if $m_1 = b$) or $\pi(n) = 1$ (if $m_s = b$) preserves $\Phi_{L_0, R_0}$ and pyramidality upon prepending/appending item $1$. Completely airtight.
3. **Step 3 — Prefix Encoding & Augmentation (`PROOF.md:L67–88`):**
   Exact bijection between pyramidal $\pi \in S_n$ and $x \in \{0, 1\}^{n-1}$; left steps fix $d_1, \dots, d_p$, right steps fix $d_{n-1}, \dots, d_{n-q}$ (with $(2(T - R_t) - T)^2 = (2R_t - T)^2$), and for all $0 \le k \le n - 1$, $0 \le p \le k$, $C_{k, p} = \beta_{n - q} - \beta_{p + 1} \ge 0$ with $C_{n-1, p} = 0$. Exact.
4. **Step 4 — Lemma 2 (Lattice Supermodularity) (`PROOF.md:L98–125`):**
   Independently verified:
   - $(\mathcal{L}_{k, p}, \preceq)$ with $x \preceq y \iff p_t(x) \ge p_t(y)\;\forall t$ is a well-defined finite lattice since $\max(p_t(x), p_t(y))$ and $\min(p_t(x), p_t(y))$ preserve step increments in $\{0, 1\}$ and boundary values $0, p$.
   - Exact index identities $i_u(x \sqcap y) = \min(i_u(x), i_u(y))$, $i_u(x \sqcup y) = \max(i_u(x), i_u(y))$, $j_v(x \sqcap y) = \max(j_v(x), j_v(y))$, $j_v(x \sqcup y) = \min(j_v(x), j_v(y))$.
   - Elementary convexity identity $c^2 + d^2 - a^2 - b^2 = 2(a - c)(d - a) \ge 0$ and $(2c - T)^2 + (2d - T)^2 - (2a - T)^2 - (2b - T)^2 = 8(a - c)(d - a) \ge 0$ whenever $c + d = a + b$ and $c \le \min(a, b) \le \max(a, b) \le d$.
   - By $\alpha_1 \le \dots \le \alpha_k$, summing over left gaps $1 \le r \le p$ ($d_r \ge 0$), right gaps $1 \le s \le q$ ($d_{n-s} \ge 0$), and $4 C_{k, p} L^2$ ($C_{k, p} \ge 0$) proves exact modularity + extremality of $L$ and supermodularity of $g_{k, p}$, uniformly across all ties/zeros in $\alpha$ and $d$. Completely airtight.
5. **Step 4 — Theorem 1 (Strict-Chain Bound $|\operatorname{UH}(S_{k, p})| \le pq + 1$) (`PROOF.md:L127–148`):**
   Independently verified:
   - Vertices $v_1, \dots, v_m$ of $\operatorname{UH}(S_{k, p})$ have strictly increasing $L_1 < \dots < L_m$ and strictly decreasing slopes $s_1 > \dots > s_{m-1}$.
   - Picking $\lambda_j \in (-s_{j-1}, -s_j)$ yields $\lambda_1 < \dots < \lambda_m$ with $v_j$ the unique maximizer of $y + \lambda_j x$ over $S_{k, p}$ (see minor nit `N2` on the parenthetical inequality at $i = j \mp 1$ and the extreme-point step for $S_{k,p} \setminus \operatorname{UH}(S_{k,p})$).
   - Because $L$ is modular and $g_{k, p}$ is supermodular, $F_j = g_{k, p} + \lambda_j L$ is supermodular for every $\lambda_j \in \mathbb{R}$, so $\arg\max F_j$ is closed under $\sqcap$ and has a unique $\preceq$-minimum element $x_j$ with $L(x_j) = L_j$.
   - Adding $F_j(x_j) \ge F_j(x_j \sqcap x_{j+1})$ and $F_{j+1}(x_{j+1}) \ge F_{j+1}(x_j \sqcup x_{j+1})$ and applying Lemma 2 yields $(\lambda_j - \lambda_{j+1})(L(x_j \sqcup x_{j+1}) - L(x_{j+1})) \ge 0$. Since $\lambda_j - \lambda_{j+1} < 0$ and $L(x_j \sqcup x_{j+1}) - L(x_{j+1}) \ge 0$, equality holds throughout, forcing $x_j \sqcap x_{j+1} \in \arg\max F_j$, hence $x_j \preceq x_j \sqcap x_{j+1} \preceq x_{j+1}$, and $L_j < L_{j+1}$ forces strict $x_j \prec x_{j+1}$.
   - Rank $\rho(x) = \sum_{u=1}^p (i_u(x) - u) \in \{0, \dots, pq\}$ strictly increases along $x_1 \prec \dots \prec x_m$, forcing $m \le pq + 1$. Completely airtight (and verified tight: hits $pq + 1$ exactly at $n = 14$ and $n = 24$!).
6. **Step 5 — Lemma 3 (Upper-Hull Algebra) & Exact DP Recurrence (`PROOF.md:L152–176`):**
   - Union identity $\operatorname{UH}(A \cup B) = \operatorname{UH}(\operatorname{UH}(A) \cup \operatorname{UH}(B))$ holds for all finite non-empty $A, B \subset \mathbb{Z}^2$ (see minor nit `N3` for the $|\operatorname{UH}(A)| = 1$ wording case).
   - Shear-translation invariance $\operatorname{UH}(\tau(A)) = \tau(\operatorname{UH}(A))$ and Andrew's monotone chain with non-strict `<=` cross-product pop (eliminating all collinear interior points) are exact in $O(|S|)$ integer ops.
   - Independently re-expanded both DP transitions:
     - $T_{\mathrm{left}}$: quadratic terms $4 d_p (L')^2 + 4 C_{k,p}(L')^2 - 4(d_p + C_{k,p})(L')^2 = 0$ cancel identically, leaving exact $\mu_L = 4 d_p(2\alpha_k - T) + 8 C_{k,p}\alpha_k$, $\nu_L = d_p(2\alpha_k - T)^2 + 4 C_{k,p}\alpha_k^2$.
     - $T_{\mathrm{right}}$: quadratic terms $4 d_{n-q}(L')^2 + 4 C_{k,p}(L')^2 - 4(d_{n-q} + C_{k,p})(L')^2 = 0$ cancel identically, leaving exact $\mu_R = -4 d_{n-q}(2A_k - T)$, $\nu_R = d_{n-q}(2A_k - T)^2$.
   - Order preservation, linear-time merge (max $g$ on equal $L$), backpointer reconstruction, and optimality at $k = n - 1$ ($C_{n-1, p} = 0$, $\lambda = 0$) are all exact.
7. **Step 6 — Complexity & Bit-Length Analysis (`PROOF.md:L180–184`):**
   - Exact sum $\sum_{k=1}^{n-1} \sum_{p=0}^k (2p(k-p) + 2) = 2\binom{n+1}{4} + 2\binom{n+1}{2} - 2 = O(n^4)$ arithmetic operations.
   - Independently verified all seven integer magnitude bounds: $0 \le L \le T$, $0 \le C_{k, p} \le M_\beta$, $0 \le g_{k, p} \le 4 M_\beta T^2 \le 5 M_\beta T^2$, $|\mu_L| \le 8 M_\beta T \le 12 M_\beta T$, $|\nu_L| \le 4 M_\beta T^2 \le 5 M_\beta T^2$, $|\mu_R| \le 4 M_\beta T$, $|\nu_R| \le M_\beta T^2$, and cross products $\le 10 M_\beta T^3 \le 10 n^3 M_\alpha^3 M_\beta$, so every intermediate integer has $O(B)$ bits. Strongly polynomial $O(n^4)$ arithmetic operations and $O(n^4 \cdot \operatorname{poly}(B))$ bit operations!

---

## 4. Computational Verification & AST Check

- **Exact command run:**
  `.venv/bin/python -B -W error -u targets/cela-1102.3030-wiener-min-qap/verify.py`
- **Result:** Exit code `0`, empty stderr:
  `PASS: ast_nodes=7173; edge=8; boundary_pyr=300; supermod=2000; chain_uh=250; hull_alg=300; brute_all=1500; brute_pyr=400; pseudopoly=40; n40=(mh=215,ops=268939); n50=(mh=263,ops=561003); n24_flat=(mh=133,ops=45567)`.
- **External AST check on `verify.py`:**
  `nodes=7173`, `imports=['ast', 'itertools', 'random', 'sys']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=6` (all verified exact: binary search `// 2` in `isqrt_exact`, bit extraction `//= 2`, and `rem // 2` guarded by `assert rem % 2 == 0`), `pow=0`, `mod=8` (all exact divisibility/parity/dispatch checks), `asserts=43`, `trailing_nl=True`.
- **Independent clean-room adversarial fuzzing (auditor-written, zero code shared with `verify.py`):**
  1. **25 adversarial $n = 8$ instances vs full $8! = 40{,}320$ permutation brute force** (all-zero $\alpha$, all-equal $\alpha$, all-equal $\beta$, arithmetic-progression collinear $\alpha$/$\beta$, single-gap `PARTITION`, two-gap, geometric $2^i$/$3^i$, nearly-flat $10^{20} + i$, single/two non-zero $\alpha$, binary $\alpha$, asymmetric/symmetric gaps, random $10^9$): `25/25` exact match!
  2. **100 adversarial $n = 14$ instances vs full $2^{13}$ pyramidal brute force** (arithmetic progressions for maximum collinearity, nearly-flat $10^{15}$ hulls, sparse zero/duplicate $\alpha$ & $\beta$, unit gaps, 200-bit weights up to $10^{60}$): `100/100` exact match, verifying all Step 6 integer bounds and exact hull tightness (peak $|\operatorname{UH}| = 43 = 6 \cdot 7 + 1$).

---

## 5. Defects & Minor Non-Blocking Nits

- **Blocking defects:** None (`0`).
- **Minor non-blocking nits (`4`):**
  1. **`N1` (`TARGET.md:L18, L28`):** Refers to the primary source TeX file as `main.tex`, whereas the file inside `tools/.arxiv_cache/eprint/1102.3030.src` is named `WienerMaxQAP.tex` (line numbers `L111–135`, `L675–685` and verbatim excerpts match `WienerMaxQAP.tex` exactly).
  2. **`N2` (`PROOF.md:L131`):** In Theorem 1's parenthetical proving $v_j$ uniquely maximizes $y + \lambda_j x$ over $S_{k,p}$: (a) for $i = j - 1$, $y_j - y_{j-1} = s_{j-1}(L_j - L_{j-1})$, so the first `>` should be `\ge` (similarly `\le` in $y_i - y_j \le s_j(L_i - L_j)$ for $i = j + 1$; the overall strict inequalities $y_j - y_i > -\lambda_j(L_j - L_i)$ and $y_i - y_j < -\lambda_j(L_i - L_j)$ hold strictly for all $i \ne j$); and (b) ruling out ties from non-hull points $S_{k,p} \setminus \operatorname{UH}(S_{k,p})$ uses the extreme-point observation proved in Lemma 3(1) (min-$x$ and max-$x$ maximizers over $S_{k,p}$ lie in $\operatorname{UH}(S_{k,p})$, hence both equal $v_j$).
  3. **`N3` (`PROOF.md:L160`):** In Lemma 3(1)'s converse, the case $x' \ne x_0$ writes "two consecutive vertices $(x_a, y_a), (x_b, y_b) \in \operatorname{UH}(A)$ with $x_a < x_b$", implicitly assuming $|\operatorname{UH}(A)| \ge 2$; when $|\operatorname{UH}(A)| = 1$ (say $\operatorname{UH}(A) = \{(x_a, y_a)\}$), $x' = x_a \ne x_0$ and $y' \le y_a$ give $y' + \lambda x' \le y_a + \lambda x_a < M$ directly.
  4. **`N4` (`PROOF.md:L14, L16`):** Strongly polynomial $O(n^4)$ arithmetic-operation complexity applies to the standard vector input $(\alpha, \beta)$ (as in `1102.3030v3` §1). For explicit $n \times n$ matrix input $(A, B)$, exact integer square-root recovery $\alpha_i = \sqrt{a_{ii}}$ uses $O(n \log(M_\alpha + 2))$ arithmetic operations (weakly polynomial in unit-cost arithmetic ops, still polynomial $O(n \cdot \operatorname{poly}(B))$ bit operations in $\mathsf{FP}$ / $\mathsf{P}$ — accurately noted in `PROOF.md:L16`).

---

## 6. Caveats & Residuals for Gate 2 / Gate 3

- Primary source audited locally is `tools/.arxiv_cache/eprint/1102.3030.src` (`arXiv:1102.3030v3`, Apr 2011; published in *Discrete Optimization* **8**(3):411–416, 2011, `DOI:10.1016/j.disopt.2011.02.002`).
- **Critical for Gate 2 (`watch-4`) & Gate 3:** Because this claims a strongly polynomial $O(n^4)$ algorithm settling a 15.85-year-old Çela–Schmuck–Wimer–Woeginger open problem, Gate 2/3 must exhaustively verify ALL citers of `10.1016/j.disopt.2011.02.002` and `arXiv:1102.3030` plus broader QAP / product-matrix / 1D-distance / Wiener Min-QAP literature through December 2026 (including `10.1016/j.disopt.2023.100812` [2024], `10.1016/j.dam.2025.06.035` [2025], `10.1016/j.ejor.2017.12.024` [2018], `10.1016/j.dam.2015.01.005` [2015], `10.1007/978-3-319-26626-8_52` [2015], `10.18154/rwth-2018-231960` [2018], and papers by Çela, Woeginger, Deineko, Ćustić, Punnen, and collaborators) to confirm that polynomial-time solvability of Wiener Min-QAP has not already been published!
