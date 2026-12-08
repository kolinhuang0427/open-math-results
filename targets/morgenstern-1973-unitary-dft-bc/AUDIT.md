# Pro Adversarial Audit Report (Gate 4): `targets/morgenstern-1973-unitary-dft-bc`

- **Auditor:** `audit-92` (blind Pro adversarial audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary literature sources)
- **Date (UTC):** 2026-12-08
- **Verdict:** **PASS**

---

## 1. Executive Summary

The disproof of the $\Omega(n \log n)$ bounded-coefficient linear circuit lower bound for the normalized (unitary) cyclic discrete Fourier transform $U_n = \frac{1}{\sqrt{n}}\operatorname{DFT}_n$ (Theorem 1), together with exact sharpness of Bürgisser–Lotz's help-gate threshold at $h = n$ for both $\operatorname{DFT}_n$ and $\operatorname{conv}_n$ (Corollary 2) and asymptotic exactness of Morgenstern's constant $\frac{1}{2}$ for unnormalized $\operatorname{DFT}_n$ (Corollary 3), is **mathematically complete, 100% self-contained, and verified without error**.

Every definition matches the primary sources (`Morgenstern 1973`, `Bürgisser–Lotz cs/0301016v1`, `Ailon arXiv:1403.1307v5`), every gate strictly respects the unit-modulus constraint $|\lambda|, |\mu| \le 1$ in $\mathcal{M}_1(1)$ (and $|\omega| \le 2$ in $\mathcal{M}_2$), prior-art attribution to `openai/math` (`S1` and `S2`) is accurate and honest, `verify.py` passes cleanly in pure zero-float stdlib arithmetic, and independent end-to-end adversarial simulations confirm every major algebraic, unitary, synchronization, and Bluestein step to machine precision / exact rational equality.

---

## 2. Model Fidelity & Primary-Literature Verification

Checked directly against the primary arXiv LaTeX sources (`cs/0301016v1/3bcbc.tex` and `1403.1307v5/low_bound_fft.tex`) in memory (zero files left in repo):

1. **Morgenstern's model $\mathcal{M}_1(1)$ (`PROOF.md` §1.1, line 13):**
   - Matches Ailon `arXiv:1403.1307v5` §1 verbatim: linear straight-line steps $g_{n+t-1} = \lambda_t g_{i_t} + \mu_t g_{j_t}$ with $|\lambda_t|, |\mu_t| \le 1$ (allowing $i_t = j_t$ for doubling $w + w = 2w$, which is also what saturates Morgenstern's determinant-doubling factor $\Delta_t \le 2\Delta_{t-1}$).
   - Sign convention $e(jk/n)$ vs $e(-jk/n)$ differs by the $0$-gate output permutation $j \mapsto (-j)\bmod n$.
2. **Bürgisser–Lotz's model $\mathcal{M}_2$ and help gates (`PROOF.md` §1.1, line 14; §6, lines 366–371):**
   - Matches `cs/0301016v1` Definitions 2.1–2.3 and §4, §6 verbatim: linear and bilinear straight-line programs $(\Gamma^{(1)}, \Gamma^{(2)}, \Gamma^{(3)}, \Gamma^{(4)})$ with $+, -, *$ and unary scalar multiplications $|\omega| \le 2$, where help gates are unary scalar multiplications with $|\omega| > 2$.
   - Verified `cs/0301016v1` §4 defines $\operatorname{conv}_n : \mathbb{C}^n \times \mathbb{C}^n \to \mathbb{C}^n$ as the bilinear cyclic convolution $c_j = \sum_{k=0}^{n-1} x_k y_{(j-k)\bmod n}$, and §6 proves $\Omega(n\log n)$ lower bounds for $\operatorname{DFT}_n$ (Proposition 6.1 / Remark 6.2(1)) and $\operatorname{conv}_n$ (Theorem 6.4) up to $h \le (1 - \epsilon)n$ help gates.
3. **Prior-Art Honesty & Self-Containment (`PROOF.md` §1.3, lines 42–49):**
   - Verified directly against `openai/math` (`The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026` [`S1`: `intro.tex`, `binary.tex`, `history.tex`] and `The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026` [`S2`: `intro.tex`, `integers.tex`, `history.tex`]).
   - `S1` proves $O_\varepsilon(N(1+\log N)^{1/2+\varepsilon})$ in the *unrestricted* linear circuit model (arbitrary scalars), with bounded-coefficient control (`prop:binary-template`(2)) only for the binary Walsh–Hadamard transform $2^{-k/2} H_{2^k}$; `S1` `history.tex` cites Morgenstern/Ailon/Bürgisser–Lotz purely as background and does not treat bounded-coefficient cyclic $U_n$.
   - `S2` Lemma `lem:synchronized-short` factors padded smooth-product tensor blocks inside a multitape integer multiplication machine without constructing bounded-coefficient circuits for arbitrary-$n$ cyclic $U_n$ or addressing Morgenstern/Ailon/Bürgisser–Lotz.
   - `PROOF.md` proves every lemma used in Theorem 1 and Corollaries 2–3 completely from first principles with zero black-box appeals.

---

## 3. Section-by-Section Adversarial Mathematical Audit

### Section 2 — Bounded-Coefficient Gate Conversions (Lemma 2.1)
- **Line 55–62:** Verified all three parts.
  - Zero wire $z_0 = 0\cdot x_0 + 0\cdot x_0$ uses $1$ valid $\mathcal{M}_1(1)$ gate ($|0| \le 1$); wire reindexing/permutations/truncations cost $0$ gates in straight-line programs.
  - For $|\alpha|, |\beta| \le M$, setting $k = \max(0, \lceil \log_2 M \rceil)$ ensures $2^k \ge M$ so $|\alpha/2^k|, |\beta/2^k| \le 1$. Computing $w_0 = (\alpha/2^k) u + (\beta/2^k) v$ followed by $k$ doublings $w_r = w_{r-1} + w_{r-1}$ uses $k + 1$ strict $\mathcal{M}_1(1)$ gates (exact for both $M \le 1$ and $M > 1$).
  - Each $\mathcal{M}_1(1)$ gate $\lambda g_i + \mu g_j$ ($|\lambda|, |\mu| \le 1 \le 2$) compiles to $3$ gates in $\mathcal{M}_2$.

### Section 3 — Normalized Walsh–Hadamard Transform $U_{H, 2^k}$ (Lemmas 3.1–3.7, Prop. 3.8)
- **Lemma 3.1 (Chernoff bound, lines 78–87):** Checked $(2\ell)! \ge 2^\ell \ell!$, MGF bound $\cosh\lambda \le e^{\lambda^2/2}$, optimization at $\lambda = 2B/m$, boundary behavior ($c \notin [u_0, v_0] \implies |c - \mu| > B$, including $u_0 < 0$ for small $m$), and $2 e^{-4r} < 2\cdot 2^{-4r} \le \frac{1}{8m^4} \le \frac{1}{2m^3}$ for all $m \ge 1$. Sound.
- **Lemma 3.2 (Count predictor $P_\beta$, lines 89–99):** Checked $(1+T)^{-u_0} \in \mathbb{Z}[[T]]$ for all $u_0 \in \mathbb{Z}$ (including $u_0 < 0$), $0 \le c - u_0 \le v_0 - u_0 = D_{\mathrm{pred}} \le 2B + 1 \le 2B + 2$ whenever $c \in [u_0, v_0]$, exact truncation of $(1+T)^{c - u_0}$ at degree $D_{\mathrm{pred}}$, and sign $(-1)^{u_0 - |\beta|}(-1)^{c - u_0} = (-1)^{c - |\beta|} = (-1)^{\sum_j k_j} = z(\nu)$. Sound.
- **Lemma 3.3 (Potter matrix-root linearization, lines 101–114):** Checked $Z S_i = \xi S_i Z$, $V_j V_i = \xi V_i V_j$ for $i < j$, $q$-binomial Pascal identity $(1-\xi^{n-r+1}) + \xi^{n+1-r}(1-\xi^r) = 1 - \xi^{n+1}$, vanishing of $\binom{b}{r}_\xi$ for $1 \le r < b$ when $\xi = e(1/b)$ is primitive, and induction on $h$ yielding $L^b = p \cdot I_{b^h}$. Sound (see minor expository note #1 below).
- **Lemma 3.4 (Full-rate Hermite repair at $\ell = 2$, lines 116–140):** Checked block-diagonal pencil $\mathcal{L} = \bigoplus_\beta L_\beta$, $|J(\nu)| \le \lfloor W_0/(2m^3) \rfloor = s$, Vandermonde left/right inverses $H_J^+$ and $(H_J^{\mathsf T})^+$ for all $1 \le |J| \le s$, edge cases $s = 0$ and $J(\nu) = \emptyset$, cubic identity $g(y) - z = -\frac{1}{2}(y-z)^2(y+2z)$ for $z \in \{\pm 1\}$, exact cancellation $\widehat{Y}_i - z\widehat{X}_i = (p_i - z)(D_z(p_i)\widehat{e}_i - (H^{\mathsf T}a)_i) = 0$ for both $i \notin J(\nu)$ and $i \in J(\nu)$, exact counts ($4b$ pencil stages, $4s$ spectral conversions), and finiteness of coefficient set depending only on $m$ (independent of $K = 2^{Af}$). Sound.
- **Lemma 3.5 (Normalized query product, lines 144–153):** Checked odd-$m$ parity on auxiliary axes $m+1,\dots,d$, single-pair identity $U_{H, 4} \operatorname{diag}((-1)^{XZ}) U_{H, 4} = \frac{1}{2}(-1)^{st'+xy}(-1)^{sy+xt'}$, and $df$-fold tensor product giving $F = \Phi_{\mathrm{out}} \Pi_{\mathrm{swap}} U_{H, 2^{Af}} \Phi_{\mathrm{in}}$ with exact normalization $2^{-df}$ (zero extra scalar factor). Sound.
- **Lemma 3.6 ($\mathbb{F}_2$ routing space & dyadic rectangles, lines 155–171):** Checked $D = \operatorname{rank}_{\mathbb{F}_2}(\Gamma) \le 1 + Lq$, nondegenerate symmetric pairing on $\mathcal{D} = \mathbb{F}_2^{\mathcal{V}} / \operatorname{rad}(\Gamma)$ with $\langle d_v, d_v \rangle = 1$, $v_{p_0}(\prod_{h=1}^t (k - 2h)) \ge v_{p_0}(t!)$ for every odd prime $p_0$, triangular recovery of $\alpha_j \in \mathbb{Z}[1/2]$, charged count $\le 2^L q^t$, disjointness and exact incidence $\le (1+u)^L$ of the 1D-prefix unequal product rectangles in $\mathcal{R}_{\mathrm{free}}$, and orthogonality $\langle d_v, d_w \rangle = 0$ on every $I_\rho \times J_\rho$. Sound.
- **Lemma 3.7 (Two-endpoint sharing with exact normalization, lines 173–201):** Audited line by line, including the degenerate-$H_\rho$ case ($H_\rho \cap H_\rho^\perp \neq \{0\}$). Confirmed:
  - $T_{v,j}^{-1} \mathcal{K} S_{v,j} = Q_j$ and spectator axes $\{1,\dots,m\}\setminus\{j\}$ depend only on $j$, so $\sum_\rho c_\rho \mathbf{1}[w \in J_\rho]\mathbf{1}[v \in I_\rho] T_{w,j}^{-1}\mathcal{K} S_{v,j} = \delta_{w,v} Q_j$.
  - Dual complement $(H_\rho^*, H_\rho^\perp)$ satisfies $c_1^*,\dots,c_{D-h}^* \in H_\rho^\perp$ spanning $H_\rho^\perp$ regardless of degeneracy of $\langle\cdot,\cdot\rangle|_{H_\rho}$.
  - Source endpoint ($v \in I_\rho$): $H_\rho \subseteq d_v^\perp$; $2h$ axis calls to $U_{H, 2^f}$ run once for all $m$ queries together (supplying $2^{-hf}$), with coset shift $\Delta_H(x) \in H_\rho$ absorbed into a post-transform $\pm 1$ phase depending only on $(x_{\mathrm{dist}}, x'_{C_v}, t'_1, s_1)$.
  - Destination endpoint ($w \in J_\rho$): $H_\rho^\perp \subseteq d_w^\perp$; $m$ incoming query arrays are summed in $w$'s local pre-transform coordinates before applying $2(D-h)$ axis calls to $U_{H, 2^f}$ once (supplying $2^{-(D-h)f}$, completing $2^{-Df}$), followed by $j$-independent auxiliary output phase and basis permutation.
  - Multi-column factorization $\bigotimes_{c=1}^f U_{H, 2^h} = \bigotimes_{a=1}^h U_{H, 2^f}$ holds identically for all $f \ge 1$ (independently verified at $f = 2$ on a full $4096$-entry exact `Fraction` array).
  - Axis-call count $W D (2^{L+1} m q^{-t} + 4(1+u)^L)$ and fixed-$f$-independent coefficient set are exact. Sound.
- **Proposition 3.8 (lines 205–222):** Verified strict saving $\sigma/W < A^\theta$ via $t > (\theta - 1/2)^{-1}$, $4sA/W_0 \le 2A/m^3$, finite-set $\mathcal{M}_1(1)$ compilation via Lemma 2.1(2), padding factor $(1 + W/2^{r_0})$, base butterflies ($|2^{-1/2}| < 1$, $2$ gates per pair), recurrence $T(k) \le C_0 + b_* T(f)$ with $f = \lfloor(k - r_0)/A\rfloor < k/A$, and strong induction closing $T(k) \le C_\theta (1+k)^\theta$ for all $k \ge 0$. Sound (see minor expository note #2 below).

### Section 4 — Exact Unitary Layer Factorization of $U_a \oplus I_{2r-a}$ (Lemmas 4.1–4.3)
- **Lemma 4.1 (Truncated quadratic chirp bound $|\lambda_\xi| < 20$, lines 230–249):** Checked $a \in \{2,3,4\}$ directly ($(2a-1)/\sqrt{a} \le 7/2 < 20$), and for $a \ge 5$ with $\delta = \frac{1}{4\sqrt{a}} < 1/8$ and $1/a < 2\delta$: at most $3$ near-integer intervals of width $2\delta$ meeting an interval of length $< 2$, at most $3(2a\delta+1)$ near-integer terms, at most $4$ runs $[A, B]$ each confined to $[j+\delta, j+1-\delta]$, exact identity $(1 - e(\alpha))^{-1} = \frac{1}{2} + \frac{i}{2}\cot(\pi\alpha)$, exact summation by parts (including $A=B$), monotonic variation telescoping to $\le \cot(\pi\delta)$, concavity bound $\sin(\pi\delta) \ge 2\delta$, and final bound $17.5 + 3/\sqrt{a} < 20$ for $a \ge 5$. Notice the proof is valid for **all** $r \ge 1$ and **all** $\xi \in \mathbb{Z}$ (used both in Lemma 4.3 with $r = 2^p$ and in Theorem 1 with $r = S$). Sound.
- **Lemma 4.2 (Exact 2-round unitary Givens identity, lines 251–256):** Checked $H \operatorname{diag}(e^{i\theta}, e^{-i\theta}) H = \begin{pmatrix} \cos\theta & i\sin\theta \\ i\sin\theta & \cos\theta \end{pmatrix}$ and left/right multiplication by unit-modulus diagonals $\operatorname{diag}(e^{i\alpha}, -i)$ and $\operatorname{diag}(1, -i e^{-i\alpha})$ giving $L(z)$ identically for every $|z| \le 1$ (including $z = 0$ and $|z| = 1$). Sound.
- **Lemma 4.3 (Exact unitary $U_a \oplus I_{2r-a}$, lines 258–287):**
  - *Step 1:* Verified radix-2 Cooley–Tukey for $U_r$ and $U_r^* = R_r U_r$ in $p$ $H$-pair layers, $p-1$ unit-modulus twiddle diagonals, and permutations.
  - *Step 2:* Verified $J = 32$, $\phi = \pi/130$, $|z_\xi| = |\lambda_\xi \sin\phi| < 440/910 < 1/2 < 1$, unitarity of $V$, $2p+2$ $H$-pair layers for $V$ and $V^*$, and exact top-left compression $P V v = (\sin\phi) U_a v$ for all $v \in T$ using $r \ge 2a - 1$.
  - *Step 3 (Exact oblivious amplitude amplification):* Verified why exactness holds with **zero** approximation error: because $P V|_T = (\sin\phi) U_a$ has uniform singular value $\sin\phi$ across all of $T$, $\{w_j = (I-P)Ve_j/\cos\phi\}$ is orthonormal in $T^\perp$, the $a$ planes $E_j = \operatorname{span}\{w_j, u_j\}$ are pairwise orthogonal, $R_2 R_1$ rotates each $E_j$ by exactly $+2\phi$, and $(2J+1)\phi = 65\pi/130 = \pi/2$ identically, yielding $B = (R_2 R_1)^{32} V = U_a \oplus B'$ with $B' \in \mathrm{U}(T^\perp)$ in $65$ copies of $V$ or $V^*$.
  - *Step 4 ($a$-periodic chirp restoration):* Verified $\chi(t) = e((t^2 + (a\bmod 2)t)/(2a))$ is $a$-periodic for both even and odd $a$, $\chi(j)\chi(-h)\overline{\chi(j-h)} = e(jh/a)$, $C_{j,h} = a^{-1/2}\overline{\chi(j-h)}$ is both unitary and circulant, $D_2 = U_a C U_a^*$ is both diagonal and unitary (all entries modulus $1$), and $(D_1\oplus I) B^* (D_2\oplus I) B (D_3\oplus I) = (D_1 C D_3) \oplus ((B')^* B') = U_a \oplus I_{2r-a}$ in $2 \cdot 65 \cdot (2p+2) = 260p + 260$ $H$-pair layers.
  - **Independent end-to-end check:** Constructed the full $2r \times 2r$ matrices $V$, $B$, and $(D_1\oplus I) B^* (D_2\oplus I) B (D_3\oplus I)$ directly from the Lemma 4.2 2-round formula for $a \in \{2, 3, 4, 5, 6, 7, 8, 9, 11\}$ and confirmed exact equality with $U_a \oplus I_{2r-a}$ to max entry error $\le 1.58 \times 10^{-13}$. Sound.

### Section 5 — Smooth-Product Factorization & Global Layer Synchronization (Lemmas 5.1–5.2, Prop. 5.3)
- **Lemma 5.1 (Chebyshev greedy smooth modulus $S \in [2n, 8n)$, lines 293–311):** Checked $m = \lfloor t^2/2 \rfloor$, Legendre bound on $\binom{2m}{m}$, inductions $t^4 \le 2^t$ ($t \ge 16$) and $t^2 + 1 < 2^t$ ($t \ge 20$), $\prod_{3 \le p \le t^2} p > 2^t \ge 2n$ for all $t \ge 20$ ($n \ge 2^{19}$), $p_1 p_2 p_3 = 105 < 2^{20} \le 2n$ guaranteeing $3 \le r < K$ and $d = r + 1 \ge 4$, pairwise coprimality of $\{p_1,\dots,p_r, 2^j\}$, $2n \le S < 8n$ (covering both $j = 2$ and $j \ge 3$), and $3 \le a_i < 2t^2 < 4t^2$. Sound.
- **Lemma 5.2 (Good–Thomas CRT isomorphism, lines 313–317):** Checked bijectivity of $\phi_{\mathrm{in}}$ and $\phi_{\mathrm{out}}$, CRT congruences $M_i M_r \equiv 0 \pmod S$ ($i \neq r$) and $M_i^2 b_i \equiv M_i \pmod S$, and normalization $S^{-1/2} = \prod_i a_i^{-1/2}$. Sound.
- **Proposition 5.3 ($U_S$ bounded-coefficient circuit, lines 319–339):**
  - Block partition of $d \ge 4$ axes into $M = \lfloor d/4 \rfloor \le \log_2 S$ blocks of sizes in $\{4, 5, 6, 7\}$.
  - Fiber borrowing: $b_* = V_m / a_i \ge 3^3 = 27$, $v = \lfloor b_*/8 \rfloor \ge 3$, batch count $\lceil b_*/v \rceil \le 8 + \lceil 7/3 \rceil = 11$; inactive fibers supply $(b_* - v')a \ge 7 v' a > v'(2r - a)$ disjoint coordinates, each restored identically by $U_a \oplus I_{2r-a}$.
  - Global synchronization: tensoring $L = O(\log\log n)$ cycles across $M$ blocks yields $0$-gate global permutations, $S$-gate unit-modulus global diagonals, and global $H$-pair layers $\bigotimes_{m=1}^M (H^{\oplus p_m} \oplus I_{V_m - 2p_m}) \cong \bigoplus U_{H, 2^s}$ ($0 \le s \le M \le \log_2 S$) with dimensions summing to $S$, each priced by Prop. 3.8 at $\theta = \frac{1}{2} + \frac{\varepsilon}{2}$. Total size $O(\log\log n) \cdot O_\theta(n(1+\log_2 n)^{1/2+\varepsilon/2}) = O_\varepsilon(n(1+\log_2 n)^{1/2+\varepsilon})$.
  - **Independent end-to-end check:** Simulated Good–Thomas + fiber borrowing on $S = 3\cdot 4\cdot 5\cdot 7 = 420$ (error $2.37 \times 10^{-13}$) and verified global $H$-pair tensor-of-direct-sums decomposition. Sound (see minor expository note #3 below).

### Section 6 — Outer Bluestein Reduction, Theorem 1, Corollaries 2–3 (lines 343–377)
- **Theorem 1:**
  - Base range $2 \le n < 2^{19}$: $|(U_n)_{j,k}| = n^{-1/2} < 1$, naive accumulation uses $n^2$ strict $\mathcal{M}_1(1)$ gates, absorbed into $C_\varepsilon$.
  - General range $n \ge 2^{19}$: 5-stage outer Bluestein via $U_S$ ($S \in [2n, 8n)$). Checked exact normalization: $U_S$ and $U_S^* = R_S U_S$ supply $S^{-1/2} \cdot S^{-1/2} = S^{-1}$, cancelling $\sum_{\xi=0}^{S-1} e(\xi(h-(j-k))/S) = S \cdot \mathbf{1}[h = j-k]$, while the exact $n^{-1/2}$ normalization lives inside $\lambda_\xi = n^{-1/2} \sum_{|h| < n} e(-h^2/(2n) + \xi h/S)$ with $|\lambda_\xi| < 20 < 32$ uniformly by Lemma 4.1 (compiled via Lemma 2.1(2) in $\le 6$ strict $\mathcal{M}_1(1)$ gates per coordinate, total $< 48n$). No $\sqrt{S/n}$ blowup occurs anywhere!
  - **Independent end-to-end check:** Built a literal $\mathcal{M}_1(1)$ straight-line program simulator asserting $|\lambda|, |\mu| \le 1$ on every gate for $n \in \{2, 3, 5, 7, 11, 13, 17\}$; output matched $U_n x$ to $< 10^{-12}$. Sound.
- **Corollary 2:**
  - $\operatorname{DFT}_n$: $U_n x$ via Theorem 1 in $\mathcal{M}_2$ ($0$ help gates) followed by $n$ scalar multiplications by $\sqrt{n}$ ($\le n$ help gates).
  - $\operatorname{conv}_n(x, y)$: valid Bürgisser–Lotz bilinear circuit with $\Gamma^{(1)} = U_n x$, $\Gamma^{(2)} = U_n y$, $\Gamma^{(3)} = (U_n x) \odot (U_n y)$ ($n$ multiplications), $\Gamma^{(4)} = \sqrt{n} R_n U_n(\cdot)$ using at most $n$ help gates (and exactly $n$ for $n \ge 5$). Checked Fourier inversion $U_n^*((U_n x)\odot(U_n y)) = n^{-1/2} \operatorname{conv}_n(x, y)$. Sound (see minor expository note #4 below).
- **Corollary 3:**
  - Lower bound $C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) \ge \frac{1}{2} n \log_2 n$ via Morgenstern's submatrix determinant potential $\Delta_t \le 2\Delta_{t-1}$ and $|\det(\operatorname{DFT}_n)| = n^{n/2}$.
  - Upper bound: compute $y = U_n x$ in $C_\varepsilon n (1+\log_2 n)^{1/2+\varepsilon}$ gates, then for each $0 \le j < n$ multiply by $\sqrt{n} = 2^m (\sqrt{n}/2^m)$ with $m = \lceil \frac{1}{2}\log_2 n \rceil$ via $1$ contraction $|\sqrt{n}/2^m| \le 1$ and $m$ doublings $v \mapsto v + v$, costing $n(m+1) \le \frac{1}{2} n \log_2 n + 2n$ gates. Dividing by $n \log_2 n$ with any $\varepsilon \in (0, 1/2)$ gives $\lim_{n\to\infty} C_{\mathrm{bc}}^{\mathcal{M}_1(1)}(\operatorname{DFT}_n) / (n\log_2 n) = \frac{1}{2}$. Sound.

---

## 4. Minor Non-Blocking Expository Notes

None of the following affects mathematical validity; they are recorded purely for completeness:

1. **Lemma 3.3 (`PROOF.md` lines 110–111):** The closed-form product $\binom{n}{r}_\xi = \prod_{s=1}^r \frac{1-\xi^{n-s+1}}{1-\xi^s}$ has a removable $0/0$ if evaluated literally at $n = b, r = b$; mathematically $\binom{n}{0}_\xi = \binom{n}{n}_\xi = 1$ directly (or as polynomials in $\mathbb{Z}[q]$ evaluated at $q = \xi$), and the inductive Pascal step for $n = b-1 \to b$ only divides by $1 - \xi^r \neq 0$ for $1 \le r < b$.
2. **Prop. 3.8 (`PROOF.md` lines 215 & 221):** Line 215 states the recursion for "$k > r_0 + A$" while line 221 allows "$K_0 \ge r_0 + A$". At $k = r_0 + A$, both the recursion ($f = 1 \ge 1, t_0 = r_0 \in [r_0, r_0+A)$) and the direct bound $T(r_0+A) \le r_0+A < C_0$ hold.
3. **Prop. 5.3 (`PROOF.md` lines 330–331):** Absorbing the initial pre-layer diagonal/permutation $(D_3 \oplus I)$ from Lemma 4.3 Step 4 into cycles of the form $\Pi \circ \Delta \circ W$ uses $\Delta \Pi = \Pi(\Pi^{-1}\Delta\Pi)$ and adds $+1$ initial cycle with $W_0 = I$. Because Lemma 5.1 actually proves $a_i < 2t^2$ (line 311), we have $p < 3 + 2\log_2 t$, so $N_H + 1 \le 7\cdot 11\cdot(260(3 + 2\log_2 t) + 260) + 1 < 7\cdot 11\cdot(260(4 + 2\log_2 t) + 260) = L$; the stated bound $L$ still holds strictly.
4. **Corollary 2 (`PROOF.md` lines 30 & 371):** In `cs/0301016v1`, the Remark following Proposition 6.1 is numbered `Remark 6.2` (item 1). Also, for $n \in \{2, 3, 4\}$, $\sqrt{n} \le 2$ so the final $n$ scalar multiplications are bounded-coefficient ($0 \le n$ help gates; exactly $n$ help gates for $n \ge 5$); the upper bound on $C_n^{\mathcal{M}_2}(\cdot)$ ("at most $n$ help gates") holds for all $n \ge 2$.

---

## 5. `verify.py` Execution, AST Purity & Repo Hygiene

- **Execution command:** `.venv/bin/python -B -W error -u targets/morgenstern-1973-unitary-dft-bc/verify.py`
  - **Exit code:** `0`
  - **Output:** All 5 suites passed; final line `PASS`.
- **Independent AST audit of `verify.py`:**
  - Imports: `['fractions', 'itertools', 'math']` (100% pure Python stdlib).
  - Floating-point / complex constants or calls: **0**.
  - `ast.Div` nodes: **0**.
  - Negative `ast.Pow` or negative 2-arg `pow`: **0**.
- **Repository hygiene:** Zero stray `.pdf`, `.tex`, `.pyc`, or `__pycache__` files in `targets/morgenstern-1973-unitary-dft-bc/`.

---

## 6. Final Verdict

**PASS** — All mathematical claims (Theorem 1, Corollaries 2–3, Lemmas 2.1, 3.1–3.7, Prop. 3.8, Lemmas 4.1–4.3, Lemmas 5.1–5.2, Prop. 5.3), model definitions, prior-art attributions, and exact verifications hold up under ruthless adversarial scrutiny. Ready for Gate 3 / final coordinator review.
