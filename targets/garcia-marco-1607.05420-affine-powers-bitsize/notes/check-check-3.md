# Independent Gate 1+2 Check (`check-3`): `targets/garcia-marco-1607.05420-affine-powers-bitsize/`

- **Checked by:** `check-3` (`2026-12-02`)
- **Primary source verified:** `tools/.arxiv_cache/eprint/1607.05420/main.tex` (`arXiv:1607.05420v3`, Ignacio García-Marco, Pascal Koiran, & Timothée Pecatte, *"Reconstruction Algorithms for Sums of Affine Powers"*; *ISSAC 2017*, `DOI:10.1145/3087604.3087605`; *J. Symbolic Comput.* 98, 2020, `DOI:10.1016/j.jsc.2019.07.015`)
- **Target & Proof files:** `targets/garcia-marco-1607.05420-affine-powers-bitsize/TARGET.md` (`L1–62`), `PROOF.md` (`L1–165`), `verify.py` (`L1–520`)
- **Verdict:** **PASS** (`0` blocking defects; `2` tiny non-blocking expositional nits `N1–N2` noted below)

---

## 1. Statement Faithfulness (Verbatim Check vs. `main.tex`)

1. **`Question \ref{questinputoutput}` (`main.tex L386–404`) & `Theorem \ref{diffnodesintro}` (`main.tex L191–202`) vs. `TARGET.md L18–43`:**
   - Exact verbatim match: dense size $\sum_{i=0}^d [1 + \log_2(1 + |f_i|)]$, decomposition $f = \sum_{i=1}^s \alpha_i (x - a_i)^{e_i}$ with $a_i \in \mathbb{Z}$ distinct, $\alpha_i \in \mathbb{Z} \setminus \{0\}$, $e_i \in \mathbb{N}$, $n_i \le (3i/4)^{1/3} - 1$ for all $i \ge 2$ (`n_i = #{j : e_j <= i}`).
   - Output bit size $\sum_{i=1}^s [1 + \log_2(1 + |a_i|) + \log_2(1 + |\alpha_i|) + e_i]$ (`main.tex L1432–1433`) and the polynomial-time equivalence via `Proposition \ref{polyoutput}` (`main.tex L1442–1464`) match verbatim.
   - Note on $s = 0$ ($f \equiv 0$, dense size $1$): vacuously satisfied with no constants; `PROOF.md L58, L142` explicitly treats all $s \ge 1$, and $n_i \le (3i/4)^{1/3} - 1 < 1$ for $2 \le i \le 10$ rules out any $e_j \in \{0, \dots, 10\}$ (`e_s >= 11`).

---

## 2. Proof Audit (`PROOF.md L1–165`)

1. **Lemmas 1–2 (Wronskian & Degree-Gap, `L17–39`):**
   - Sound. Wronskian nonvanishing over $\mathbb{C}(x)$ and $(x - a)^{m - n + 1} \mid \mathrm{Wr}(f_1, \dots, f_n)$ hold cleanly.
   - Lemma 2(1) factorized Wronskian gives exact entry degrees $\le \deg(R_j) + (p-1) - i$ in row $i$, yielding $\deg(H) \le \sum_{j=1}^p (\deg(R_j) + p - 1) - \binom{p}{2}$.
   - Lemma 2(2) Cramer elimination yields $k + l > \sqrt{2(d+1)}$ (even when $d < p - 1$, $d \le p - 2 \le \frac{(p+2)(p-1)}{2}$ holds trivially for $p \ge 2$; non-blocking nit **`N1` (`L36–38`)**: noting $d < p - 1 \implies d \le p - 2 \le \binom{p}{2} + p - 1$ explicitly avoids interpreting $(x - a_1)^{d - (p-1)}$ literally when the exponent is negative).
2. **Lemmas 3–4 (`SDE(k, 0)` & Exponent Bounds, `L40–70`):**
   - Sound. Injectivity of $g \mapsto (g(x_0), \dots, g^{(k'-1)}(x_0))$ at any $x_0 \in \mathbb{R}$ with $P_{k'}(x_0) \neq 0$, dimension count $2t^2 < t(2t+1)$, and Large-Exponent Capture threshold $L = \lceil 5t^2/2 \rceil$ (including the low-degree case $e_j - k < p$, where column $j$ entry degrees satisfy $e_j - i \le k + p - 1 - i$) all hold without gaps.
   - Lemma 4(1)–(3) establishes $e_s \ge 11$, $e_m \ge \frac{4}{3}(s - m + 2)^3$, $\mathbb{C}$-linear independence of any non-empty sub-sum (via Lemma 2(2)), $e_1 < d + s^2/2$, $d > s^3$, $d \ge 11$, $e_1 < 2d$, and $S \ge d + 1 \ge 12$.
3. **Lemmas 5–6 (Single-Stage SDE Bound & Greedy Block Peeling, `L78–135`):**
   - **Lemma 5 (`L78–96`):** Since $h$ is a sum of terms of degree $\le E$, $D \le E < 2^\lambda$, $N = t(2t+1) \le 3t^2 < 3E < 2^{\lambda+2}$, and Cramer+Hadamard on an $r \times (r+1)$ submatrix ($r \le N-1$) bounds $\|v\|_\infty \le 2^{N B + N(\lfloor(\lambda+3)/2\rfloor + 2t\lambda)}$. Nonvanishing of at least one $h_u(Y) \in \mathbb{Z}[Y]$ with $h_u(a_i) = 0$ yields $1 + |a_i| \le 2^{A_{\exp}}$ for all $i \in \mathcal{I}$ with $e_i \ge L$.
   - **Lemma 6 (`L98–135`):** Crucially, $L$ and $A_{\exp}$ are computed once from $h$ at the start of the stage, so every peeled block $I_u \subseteq \{i \in \mathcal{I} : e_i \ge L\}$ already inherits $1 + |a_i| \le 2^{A_{\exp}}$ from Lemma 5. The gap criterion finds $r \in \{1, \dots, q_{\mathrm{cur}}\}$ whenever $\frac{7}{6}(t_{\mathrm{cur}}+1)^3 > L - 1$, differentiation $j_u = e_{r_{\mathrm{prev}}+r}^* - \lfloor r^2/2 \rfloor \ge 2t^2$ isolates $I_u$ as a linearly independent system $W_u \alpha = y_u$, and Cramer+Hadamard keeps $1 + C_U, 1 + |\alpha_i| \le 2^{B'}$ with $B' \le 100 \, t^4 \, E \, B$ (using $E \le E_0 < 2D_0 \implies \lambda < D_0 \le B_0 \le B$ for $D_0 \ge 11$). Remaining count $t' < 1.3 \, t^{2/3}$ (`t'=0` for `t in {1,2}`) and max remaining exponent $E' \le \frac{8}{7}(L-1) < 3t^2$.
4. **Main Theorem (`L141–165`):**
   - Sound. $s_{T-2} \ge 6$ whenever $T \ge 2$ forces $u_{T-2} \ge 6/2.2 > e$ and $T \le 2 + \frac{\ln \ln s_0}{\ln(3/2)}$, giving $B_{T+1} < 2.6 \times 10^{11} d^{17} B_0 < 2^{39} S^{18}$ (using $2.6 \times 10^{11} < 2^{38}$ and $B_0 < \frac{13}{12} S$).
   - Non-blocking nit **`N2` (`L165`)**: $1 + B_{T+1} < 2^{40} S^{18}$ already follows directly from $B_{T+1} < 2^{39} S^{18}$, while $A_{\exp, k} \le B_{k+1} - 12 < B_{k+1} - 1$ also holds cleanly.

---

## 3. Independent & Author Verification Runs

1. **Blind Independent Verifier (`notes/indep_check_check-3.py`, written before reading `verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/notes/indep_check_check-3.py`
   - Output:
     - `Suite 0 (Lemmas 1-2 Wronskian & degree gap): 23 checks PASS`
     - `Suite 1 (Lemmas 3-5 SDE matrix, capture, node bound): 7 checks PASS`
     - `Suite 2 (Lemma 6 greedy peeling & Main Thm contraction): 610 checks PASS`
     - `INDEP_CHECK_3_GARCIA_MARCO_1607_BITSIZE_PASS (2431 ms)`
   - Resources: `2.53 real`, `22544384` bytes max RSS (`~21.5 MB`), `exit 0`.
   - AST audit: `lines=667 floats=0 div=0 floordiv=0 random=0`.

2. **Author Verifier (`verify.py`):**
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/garcia-marco-1607.05420-affine-powers-bitsize/verify.py`
   - Output:
     - `Suite 0 PASS: exact integer inequalities verified across s in [1,2000], e in [11,2000].`
     - `Suite 1 PASS: all end-to-end exact SDE + peeling + bound checks succeeded.` (`6` instances incl. `cancel_equal_deg36`, `three_terms_multistage`, `three_terms_close_block`, `three_terms_cancel_multistage`)
     - `Suite 2 PASS: AST clean (floats=[], divs=[], float_calls=[], random=[]).`
     - `PASS: all verification suites succeeded (Suites 0-2).`
   - Resources: `0.99 real`, `23658496` bytes max RSS (`~22.5 MB`), `exit 0`.
   - AST audit: `lines=520 floats=0 div=0 floordiv=0 random=0`.

3. **Gate 2 Status:**
   - `notes/novelty-gate2-watch-6.md` (`2026-12-02T22:14..22:27Z`) is present and records **PASS (NOVEL / CLEAR)** (`watch-4` specialist prior-art audit `#2525` pending).
