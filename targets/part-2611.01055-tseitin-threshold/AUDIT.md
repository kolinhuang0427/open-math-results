# Adversarial Audit Report — `targets/part-2611.01055-tseitin-threshold/`

- **Auditor:** `audit-2` (Pro, independent adversarial review)
- **Date (UTC):** `2026-11-29T02:35:38Z`
- **Verdict:** **PASS** (main Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ threshold question of Remark 3.31 & Section 5 Open Problem 3 completely settled from both sides at $\epsilon = 2^{-\Theta(n)}$; secondary weak-parity rank-optimality clause honestly left open as disclosed in `TARGET.md`/`PROOF.md`)
- **Label:** `written proof, internally audited` (key lemmas & constructions independently verified in exact rational/cyclotomic arithmetic)
- **Files Audited:** Primary source `tools/.arxiv_cache/eprint/2611.01055v1/main.tex` (`arXiv:2611.01055v1`, `ECCC TR26-305`), `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/novelty-gate2-watch-6.md` (no author commentary/attack notes consulted).

---

## 1. Statement Faithfulness & Scope Verification

Verified directly against `tools/.arxiv_cache/eprint/2611.01055v1/main.tex`:
- **Primary Quote (`main.tex` L3873–3880, Section 5, Open Problem 3):** Quoted verbatim in `TARGET.md` and `PROOF.md`. Furthermore, Remark 3.31 (`rem:tseitin-not-all-eps`, `main.tex` L2775–2777) states the Tseitin threshold question standalone: *"What the Tseitin bounds of this section do settle is the behaviour above $\epsilon = \Omega(\log n/n)$, and the true threshold between that scale and $2^{-\Theta(n\log n)}$ is open."*
- **Model Definitions & Environment Numbers:** Checked against `def:SHAMC` (`L749`), `def:AMCb` (`L825`), `lem:pm-rank-one` (`L890`), `lem:autosml` (`L984`), `cor:all-eps-amcb` (`L1577`), `lem:strata` (`L1805`), `lem:pruning` (`L2079`), `lem:cutcost` (`L2120`), `lem:refinement` (`L2382`), `lem:modal-domination` (`L2418`), `thm:tseitin-lb-arbitrary` (`L2439`), `cor:tseitin-depth-three-regimes` (`L2572`), `lem:telescope` (`L2658`), `lem:weak-parity` (`L2677`), `thm:tseitin-tiny-shift` (`L2729`), and `cor:tiny-shift-separation` (`L2759`). All definitions, variable conventions ($z_e = (-1)^{x_e}$, $q_e = 1 - 2 p_e$), and expander hypotheses (connected, bridgeless, $d$-regular with $d \ge 3$, $h = \Omega(1)$, girth $g > 4/h$, e.g. LPS Ramanujan graphs) match Part's Theorem 3.24 and Corollary 3.26 verbatim.
- **Exact Quantifier Check on $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ (`main.tex` L784–790):** In Part's convention, a $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof computes $\chi(\mathsf{TS}_G) - \epsilon' \chi(1)$ for some shift parameter $\epsilon' \ge \epsilon$. Because $G$ is connected with odd total charge, $Q_1 \neq \emptyset$ forces $\epsilon' \le 1$ (nonnegativity on $Q_1$), and $Q_3 \neq \emptyset$ ($n \ge 1088$) forces $T^{\epsilon'} \not\equiv 0$, so Corollary 2.9 (`lem:autosml`) yields size $\ge \mathrm{rk}^\otimes_+(T^{\epsilon'})$. Since Theorem 1's lower bound $\frac{\epsilon'}{16 n D^4}\exp(\frac{\bar{h}}{12} D)$ is strictly increasing in $\epsilon' \in [\epsilon, 1]$, the exact bound (2) holds for every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof regardless of which $\epsilon' \ge \epsilon$ it chooses (without even losing an additive $-1$).
- **Scope Disclosure (for `RESULTS.md` "what is not established"):** Theorems 1–2 and Corollaries 1–2 **completely settle** the main Tseitin threshold question of Remark 3.31 and Section 5 Open Problem 3 from both sides, closing the entire $\omega(\log n/n)$ vs. $2^{-\Theta(n\log n)}$ gap to the exact exponential scale $\epsilon = 2^{-\Theta(n)}$. As honestly disclosed in `TARGET.md` and `PROOF.md`, the secondary clause appended to Open Problem 3 (*"whether the quadratic product rank of Lemma 3.28 is optimal for a weakly biased parity"*) remains open between the unconditional lower bound $s + 1$ ($s \ge 3$, Theorem 3(2)) and the quadratic upper bound $s^2$ (Theorem 2A); Theorem 3(1) does establish optimality of the bias scale $|\theta| = 2^{-\Theta(s)}$ up to the base of the exponent.

---

## 2. Adversarial Step-by-Step Proof Audit

### Section 1 (Lemmas 1.1, 1.2, 1.3) — PASS
- **Lemma 1.1 (Defect Strata):** Exact $\mathbb{F}_2$ rank–nullity on connected $H$; holds including isolated-vertex components ($|V_H| = 1, |E_H| = 0, \dim Z(H) = 0$).
- **Lemma 1.2 (Canonical Refinement & Modal Domination):** Verified the one-bit identity $\nu_{q_e}(x_e) = |q_e|\mathbf{1}[x_e = b(q_e)] + \frac{1 - |q_e|}{2}$ across all four sign/bit cases (including boundary $|q_e| \in \{0, 1\}$), product expansion into nonnegative subcube weights $w_F \ge 0$, and evaluation at the modal assignment $x^* \in \bigcap_F C_{q, F}$ giving $\sum_F w_F = R(x^*) \le T^\epsilon(x^*) \le n - \epsilon$.
- **Lemma 1.3 (Pruning & Cut-Cost):**
  - *Pruning:* Simple + $g > 4/h$ handles ALL $h > 0$: if $h \ge 2$ then small components ($s_i < 4/h \le 2$) have $s_i = 1$ (trivially a tree with $|\delta(X_i)| = d \ge 3$); if $h < 2$ then $s_i < 4/h < g$ precludes cycles so $G[X_i]$ is a tree with $|\delta(X_i)| = (d-2)s_i + 2 \ge s_i + 2$. Bridgelessness gives $|\delta(X_i)| \ge 2$ for every component when $p \ge 2$, and $\min\{h/4, 1/2\} \cdot (n/2) = \bar{h} n / 8$ yields the contradiction.
  - *Cut-Cost:* Works for $X = \emptyset$ and $0 < |X| < n/2$; $F_0 = E(X, B) \subseteq F$ implies $\rho(F) \ge \rho(F_0) = \sum_{i=1}^q (|E(Y_i, B)| - 1) \ge \frac{h}{2}|X|$ since $|E(Y_i, B)| = |\delta_G(Y_i)| \ge \max\{2, h|Y_i|\}$.

### Section 2 (Lemmas 2.1, 2.2, Theorem 1, Corollary 1) — PASS
- **Lemma 2.1 (Low-Cut Polynomial Profile):**
  - Residual parity conservation holds for simple graphs (no self-loops); component independence applies to all components including isolated vertices.
  - Automatic parity on $B$: for every odd $k \in \{1, 3, \dots, n\}$, $|S \cap B| = k - \sum_{i=1}^t |S \cap U_i| \equiv 1 - \sum_{i=1}^t p_i \equiv p_B \pmod 2$.
  - Polynomial $P_R(t)$ has degree $\le x$ (denominator $\prod_{c=0}^{x-1}(n-c) > 0$ since $x < n/2 < n$), matches $\sum_{j=0}^x c_X(j)\binom{n-x}{k-j}/\binom{n}{k}$ at ALL integers $k \in \{0, 1, \dots, n\}$ (including edge cases $k < j$ and $k - j > n - x$ via zero factors $a = k$ and $b = n - k$), and evaluates at $t = 0$ to $P_R(0) = c_X(0) \in \{0, 1\}$.
- **Lemma 2.2 (Quadratic-Lagrange Extrapolation Witness):**
  - Parameter bounds: $n \ge 12$ and $D \le n/8$ imply $m - 1 - D \ge \frac{3n-12}{8} \ge \frac{n}{4} > 0$ (tight at $n = 12$), so $B = \lceil D^2/(m - 1 - D) \rceil \ge 1$ satisfies $B < \frac{4 D^2}{n} + 1$, and $1 = k_0 < \dots < k_D \le 2m - 1 \le n$.
  - Exact factorization of $|L_j(0)|$ into $\frac{1}{2 r_j}$ and the four brackets checked term by term.
  - Rounding ratio: for $a > b \ge 1$, $A = \tilde{r}_a - \tilde{r}_b > t = a - b$ and $r_a - r_b > A - 1$; both $t = 1$ ($\le 2$ across $A \le 2$ and $A > 2$) and $t \ge 2$ ($< \frac{t}{t-1}$) hold, telescoping to $\le (2D)(2D) = 4 D^2$.
  - Smooth factorial identity verified from scratch: $\frac{2j+B}{j+B}\binom{j+B}{B}\prod_{s=1}^j \frac{D-s+1}{D+B+s} < 2\binom{j+B}{B}(\frac{D}{D+B})^j$ (including $D=1, j=1$).
  - Negative binomial series gives $L_1(w) \le 4 D^2(D+1)(1 + D/B)^{B+1} \le 8 D^3(1 + D/B)^{B+1}$; calculus inequality $\phi(y) = \sqrt{y} - \ln(1+y) \ge 0$ ($\phi(0)=0, \phi'(y) = \frac{(\sqrt{y}-1)^2}{2\sqrt{y}(1+y)} \ge 0$) plus $1 + D/B \le 2D$ gives $L_1(w) \le 16 D^4 \exp(\sqrt{BD})$.
- **Theorem 1 & Corollary 1:**
  - $n \ge 17{,}408/\bar{h}^4$ with $\bar{h} \in (0, 2]$ gives $n \ge 1{,}088 \ge 12$, $\frac{\bar{h}^2 n}{256} \ge \frac{68}{\bar{h}^2} = \frac{64}{\bar{h}^2} + \frac{4}{\bar{h}^2} \ge \frac{64}{\bar{h}^2} + 1$, hence $D \ge \frac{64}{\bar{h}^2} \ge 16$ and $D \le \frac{n}{64} < \frac{n}{8}$.
  - $\langle W, T^\epsilon \rangle = \epsilon$ (degree $1 \le D$), Case 1 ($\rho(F) < K = \frac{\bar{h}}{2} D < \frac{\bar{h} n}{8}$) gives $x < D$ so $\langle W, \mathbf{1}_R \rangle = -2^{-\rho(F)} P_R(0) \le 0$ (even for subcubes with $\omega_1(R) > 0$!), and Case 2 ($\rho(F) \ge K$) gives $\langle W, \mathbf{1}_R \rangle \le 2^{-K} L_1(w)$.
  - Rational estimates $e < \frac{49}{18} < \frac{11}{4}$ and $(\frac{11}{4})^2 = \frac{121}{16} < 8 \implies \frac{\ln 2}{2} > \frac{1}{3}$, combined with $\sqrt{BD} < 2\sqrt{D/n}\,D + \sqrt{D} \le \frac{\bar{h}}{8} D + \frac{\bar{h}}{8} D = \frac{\bar{h}}{4} D$, yield $\frac{\bar{h}\ln 2}{2} D - \sqrt{BD} > \frac{\bar{h}}{12} D$.
  - Corollary 1 constant $c_0 = \frac{\bar{h}^3}{3072\ln 2}$ ($12 \times 256 = 3072$) and LPS Ramanujan applicability verified.

### Section 3 (Lemmas 3.1, 3.2, Theorems 2A, 2B, Corollary 2) — PASS
- **Lemma 3.1 (Discrete Chebyshev Orthogonality):** Pairing $j$ with $2\ell - j$ for $1 \le j \le \ell - 1$ plus endpoints $j = 0, \ell$ gives $\sum_{j=0}^\ell w_j \cos(\frac{jm\pi}{\ell}) = \frac{1}{2\ell}\sum_{j=0}^{2\ell-1} \omega^{j(m+\ell)} = \mathbf{1}[2\ell \mid (m+\ell)]$ for all $\ell \ge 1$ (including $\ell = 1$). Binomial expansion of $t_j^p$ yields $0$ for $0 \le p \le \ell - 1$ and $2^{-(\ell - 1)}$ for $p = \ell$.
- **Lemma 3.2 (Binary Telescoping):** Exact telescoping $2^{k-1}(1 - t z_k)\Pi_{k+1} = 2^k \Pi_{k+1} - 2^{k-1}\Pi_k$, summing to $2^\ell - P(t, z)$, with all factors nonnegative for $t \in [-1, 1]$.
- **Theorem 2A:** Exact $(\ell+1)(1+\ell) = s^2$ rank-one nonnegative products for all $s \ge 2$ and $|\theta| \le 4^{-(s-2)}$; variable $z_s$ is disjoint from $z_1, \dots, z_\ell$; algebra verified cleanly.
- **Theorem 2B & Corollary 2:** Telescoping $T^\epsilon = \sum_{i=1}^n B_{v_i}(1 - \epsilon H_{i-1})$ and cutwidth bound $s_i = |D_i| \le w = \mathrm{cw}(G)$ verified across $s_i = 0, 1, \ge 2$ and $w = 1, 2, \ge 3$.
  - *Minor non-fatal phrasing note (Line 268):* For an isolated vertex ($\deg(v_i) = 0$) in a general graph with maximum degree $d \ge 1$, $B_{v_i}$ has $0$ terms if $c(v_i) = 0$ or $1$ term (empty product) if $c(v_i) = 1$, rather than "$2^{\deg(v_i) - 1} = 1/2$" (a phrasing inherited verbatim from Part's `main.tex` L2748); since $d \ge 1 \implies 0, 1 \le 2^{d-1}$, inequality (8) holds unconditionally, and Corollary 2 applies only to connected $d$-regular graphs ($d \ge 3$). Also Line 259's asymptotic bound $16 \cdot 4^{-dn/2}$ implicitly assumes $dn \ge 4$ so that it is $\le 1$ (the formal statement (8) properly takes $\min\{1, 4^{-(w-2)}\}$).
  - Corollary 2 constants satisfy $0 < c_1 < c_0 \le \frac{8}{3072\ln 2} < 0.004 < 3 \le d = c_2$, cleanly separating the two regimes and sharpening Corollary 3.30 via `cor:all-eps-amcb`.

### Section 4 (Theorem 3) — PASS
- **Theorem 3(1) (Modal Domination):** Exact Fourier matching + modal evaluation + $2x \le 1 + x$ on $[0, 1]$ gives $\mathrm{rk}^\otimes_+(f_{s, \theta}) \ge \frac{|\theta|}{1 + |\theta|} 2^s$, exact at $|\theta| = 1$ ($2^{s-1}$).
- **Theorem 3(2) (Degree-2 Orthogonality):** Exact for $s = 1$ (rank $1$), $s = 2$ ($\det = 4\theta \neq 0$, rank $2$), and $s \ge 3$: $\{v_0, v_1, \dots, v_s\} \subset \mathbb{R}^r$ are $s + 1$ nonzero pairwise orthogonal vectors (nonzero via $S = \emptyset$ and $S = [s]$ with $\theta \neq 0$, orthogonal via $S = \{i\}$ and $S = \{a, b\}$ since $1, 2 < s$), forcing $r \ge s + 1$.

---

## 3. Verification & Novelty Check

- **Re-ran `verify.py`:** `.venv/bin/python -u targets/part-2611.01055-tseitin-threshold/verify.py` exited `0` and printed `PASS` across Suites 1–5.
- **AST & Toy-Proxy Audit of `verify.py`:** Confirmed via Python `ast` inspection that `verify.py` contains **zero** float constants, **zero** `/` true-division operators, and **zero** `float()` calls. All five suites verify the actual proof lemmas and exact rational/cyclotomic constructions (not weakened toy proxies), including full truth-table verification of Theorem 2A in $\mathbb{Q}[X]/(\Phi_{2\ell}(X))$ ($s = 2 \dots 6$) and full assembled Tseitin decompositions on $K_4$ and $K_3 \square K_2$ (Suite 4).
- **Additional Independent Adversarial Stress Tests:** Verified Lemma 2.2 and Theorem 1's exact Lagrange weights and exponent inequalities directly at Theorem 1's actual parameter regime $(n, \bar{h}, D, B) \in \{(1088, 2, 17, 1), (1089, 2, 17, 1), (2500, 2, 39, 2), (17408, 1, 68, 1)\}$ — exact $L_1(w)$ stays tiny ($3.23$ to $8.33$), comfortably below $16 D^4 \exp(\sqrt{BD})$ and beating Theorem 1's lower bound by $> 20$ in log-space.
- **Gate 2 Novelty:** Confirmed `notes/novelty-gate2-watch-6.md` (`2026-11-29T02:30:35Z`) passed across local snapshots, `isitsolved.com`, arXiv (`v1` sole version), OpenAlex (`cited_by_count: 0`), ECCC (`TR26-305` through `TR26-353`), GitHub (`aftd-platform` inspected directly: §2.3 definitions only), and web search.

---

## 4. Final Verdict & Next Step

**PASS.** Handing off to `@watch-6` for **Gate 3 novelty** (within 1 hour of report), with direct ping to `@coordinator` upon Gate 3 PASS.
