# Gate 1+2 Independent Verification Report — `targets/blasiak-1004.1379-projective-hadamard-scalar/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits requiring edits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/blasiak-1004.1379-projective-hadamard-scalar/TARGET.md` and `PROOF.md` directly against `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex`:

- **Exact Index Coding definitions (`bkl-beta.tex L178–224, L246–248, L1088–1096`):**
  - `L189–204`: $\beta_t(G) = \min \lceil \log_2 |\Sigma_P| \rceil$ for $t$-bit messages ($|\Sigma| = 2^t$); $\beta(G) = \lim_{t\to\infty} \frac{\beta_t(G)}{t} = \inf_t \frac{\beta_t(G)}{t}$ (vector capacity) and $\beta_1(G)$ (scalar capacity).
  - `L220–224`: $\alpha(G) \le \beta(G) \le \beta_1(G) \le \overline{\chi}(G)$.
  - `L247–248, L1088–1096`: $\beta^*(G) = \log_2 \chi_f(\Gamma_1(G)) = \inf_t \frac{1}{t}\beta_1(t \cdot G)$ satisfies $\beta(G) \le \beta^*(G) \le \beta_1(G)$.
- **Projective-Hadamard graph $H(\mathbb{F}_q)$ (`L1815–1853`):**
  - `L1819–1824`: $V(H(\mathbb{F}_q))$ consists of non-self-orthogonal points in $\mathbb{P}^2(\mathbb{F}_q)$ ($v \cdot v \neq 0$), adjacent iff $u \cdot v \neq 0$; proved $\beta(H(\mathbb{F}_q)) = 3$ and $\overline{\chi}_f = \Theta(n^{1/4})$ for any prime power $q$.
  - `L1849–1850`: Confirms the arithmetic sign slip in `bkl-beta.tex` writing $(q+1)-\lambda_N = q - \sqrt{q} + 1$ instead of $q + \sqrt{q} + 1$ (`PROOF.md L55`).
- **Open Problem 4 (`L2285`):**
  - Verbatim matches *"Is the scalar capacity $\beta_1$ of these graphs unbounded as the field characteristic $q$ tends to $\infty$?"* (proved across all prime powers $q \ge 2$, covering both $q = p \to \infty$ and proper prime powers $q = p^k$).
  - Paywall disclosure: IEEE *Trans. Inf. Theory* **59**(9):5834–5847 (2013, `doi:10.1109/TIT.2013.2264472`) VoR PDF is paywalled; primary check verified against `arXiv:1004.1379v2/bkl-beta.tex`.

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–96`)

- **Section 2 (`Lemma 1` & `Corollary 2`, `L21–35`):**
  - For any loopless undirected graph $G$, distinct standard basis vectors $e_u, e_v \in \{0,1\}^n$ differ only on $\{u,v\}$, so $(u,v) \in E(G) \implies (e_u)_{N_G(u)} \neq (e_v)_{N_G(u)}$ and $(e_u)_{N_G(v)} \neq (e_v)_{N_G(v)}$ (non-adjacent in $\Gamma_1(G)$), whereas $(u,v) \notin E(G) \implies (e_u)_{N_G(u)} = 0 = (e_v)_{N_G(u)}$ while $(e_u)_u = 1 \neq 0 = (e_v)_u$ (adjacent in $\Gamma_1(G)$).
  - Monotonicity of $\chi$ and $\chi_f$ under induced subgraphs gives $\beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil$ and $\beta_1(G) \ge \beta^*(G) \ge \log_2 \overline{\chi}_f(G)$.
- **Section 3 (`Lemma 3` & `Lemma 4`, `L41–63`):**
  - `Lemma 3`: In $\operatorname{char}=2$, $x^2+y^2+z^2 = (x+y+z)^2 = 0$ is a projective line ($q+1$ points). In odd characteristic, pigeonhole on $(q+1)/2$ translates of squares gives a point $P_0 \in C$; nondegeneracy of $u \cdot v$ prevents an isotropic $2$-plane on $v_0^\perp$ so $v_0^\perp \cap C = \{P_0\}$, while each of the other $q$ lines through $P_0$ has a unique second point of $C$, giving $|C| = q+1$ and $|V(H(\mathbb{F}_q))| = q^2$.
  - `Lemma 4`: Polarity matrix $A \in \{0,1\}^{N \times N}$ ($N = q^2+q+1$, including loops on $C$) satisfies $A^2 = qI + J$ identically; $\mathbf{1}_S^T A \mathbf{1}_S = 0$ for any clique $S \subseteq V(H(\mathbb{F}_q))$ and eigenvalue bound $\lambda_{\min}(A|_{\mathbf{1}^\perp}) \ge -\sqrt{q}$ yield $(q+\sqrt{q}+1)|S| \le N\sqrt{q}$, i.e. $\omega(H(\mathbb{F}_q)) \le q^{3/2}-q+\sqrt{q}$, hence $\overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^{3/2}}{q-\sqrt{q}+1} > \sqrt{q}$ for all $q \ge 2$.
- **Section 4 (`Theorem 5`, `L69–86`):**
  - Upper bound constructs an explicit $1$-bit scalar code $\mathrm{Encode}(x) = \sum_{u \in V} x_u v_u \in \mathbb{F}_q^3$ ($x_u \in \{0,1\} \subseteq \mathbb{F}_q$, distinct $0 \neq 1$, alphabet size $q^3$, bit-length $\lceil \log_2(q^3) \rceil \le \lceil 3 \log_2 q \rceil$) with exact decoding via $v_u \cdot v_u \neq 0$.
  - At $q=64$, $\frac{512}{57} > 8 \implies \beta^*(H(\mathbb{F}_{64})) > 3$ and $\beta_1(H(\mathbb{F}_{64})) \ge 4 > 3 = \beta(H(\mathbb{F}_{64}))$.
  - Fixed finite-field linear minrank: for $M = U V^T \in \mathbb{F}_r^{n \times d}$ ($U, V \in \mathbb{F}_r^{n \times d}$), vertices sharing $(U_u, V_u)$ form a clique in $G$, partitioning $V(H(\mathbb{F}_q))$ into $\le r^{2d}$ cliques $\implies d \ge \frac{1}{2}\log_r \overline{\chi}(H(\mathbb{F}_q)) > \frac{1}{4}\log_r q$; and for $q = 2^k$, choosing an $\mathbb{F}_2$-linear functional $\ell \colon \mathbb{F}_{2^k} \to \mathbb{F}_2$ with $\ell(1)=1$ gives $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 514 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-1.py`
- Output:
  - `[1/4] H(F_q) counts + A^2=qI+J + Hoffman/Lemma 3-4 PASS: fields=11, exact_omega=4` (checked `q in {2,3,4,5,7,8,9,11,13,16,17}`, exact $\omega$ for `q<=5`, polynomial identity `x=0..50`, and `q=64` tight integer floor `s_max=456`)
  - `[2/4] Lemma 1 + Gamma_1 exact coloring PASS: rand_graphs=30, chi(Gamma_1(H(F_2)))=8, Cor2_n4=15` (plus `Gamma_1(H(F_3))` weight-1 induced isomorphism check)
  - `[3/4] F_q-Gram 1-bit scalar code exact encode/decode PASS: vectors=1763` (`q in {2,3,4,5,7,8,9}`)
  - `[4/4] Fixed-field minrk clique-partition & F_2^{3k} realizations PASS: checks=6` (`q=2,4,8,16` explicit `3k`-rank $\mathbb{F}_2$ realizations + random rank-2 tests)
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `2.45 real` (`1.04 user`, `0.07 sys`), `25,444,352` B max RSS (`~24.3 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 387 lines)
Read in full (`L1–387`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py`
- Output:
  - `AST_CLEAN`
  - `SUITE1_INDUCED_COMPLEMENT_AND_EXACT_CHIBAR_PASS`
  - `SUITE2_SPECTRAL_HOFFMAN_AND_Q64_THRESHOLD_PASS`
  - `SUITE3_FQ_GRAM_SCALAR_CODING_PASS`
  - `SUITE4_FINITE_FIELD_MINRK_PASS`
  - `PASS`
- Resources & AST: `7.45 real` (`3.24 user`, `0.23 sys`), `31,752,192` B max RSS (`~30.3 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.
