# Independent Blind Audit Report — `yedidia-0910.4664-kernels-3regular`

**Verdict: `PASS`** *(Pass-2 re-verification, 2026-12-31: Pass-1 Blocking Defect 1 and all 6 minor nits are cleanly resolved; 0 blocking or moderate defects remain — see Section 5).*

**Summary:** The overall proof architecture, primary-source fidelity, `CHARTER.md` scope and novelty, Step 1 (`E[Z] ~ c_1 y^n`), Step 2's combinatorial formulas, exact $\mathbb{Q}(t)$ stationarity and `(A4)` identities, 4D local CLT, Hessian $B_0$ negative-definiteness certificate, and C++ global interval branch-and-bound certifier [verify_bnb.cpp](../../scratch/probe_yedidia/verify_bnb.cpp), Step 3's transfer matrix $T$ and Janson `(A1)–(A4)`, and Step 4's uniform-integrability conditioning and limit law are all **mathematically sound** and independently confirmed end-to-end (including uniform Monte Carlo sampling of $\mathcal{G}_{n,3}$ at $n = 16, 24, 32$). *(Pass 1 initially returned `FAIL` due to Defect 1 documented in Section 2 below; all repairs were verified in Pass 2 in Section 5.)*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [notes/draft-proof.md](notes/draft-proof.md), [verify.py](../../scratch/probe_yedidia/verify.py), [verify_bnb.cpp](../../scratch/probe_yedidia/verify_bnb.cpp), and primary sources `tools/.arxiv_cache/eprint/0910.4664.src` (`arxiv.tex`, `arXiv:0910.4664v1`, 24 Oct 2009) and `tools/.arxiv_cache/eprint/0907.3309.src` (*Phys. Rev. E* 80, 061136, 2009).

---

## 1. Primary Source Fidelity, Scope & Novelty Check

Verified verbatim against `arXiv:0910.4664v1` (`arxiv.tex`, Adam B. Yedidia, *"Counting Independent Sets and Kernels of Regular Graphs"*, submitted 24 Oct 2009; `v1` is the sole version):

- **Exact conjectures (`arxiv.tex` Abstract L30–32, §1 L48, §4.2 L334–336, L353–357, L371–372):**
  - Growth rate: *"the average number of kernels of 3-regular graphs grows as $y^n$, with $y \approx 1.299$"* (`L48`; see also `L30–31`, `L334–336`).
  - $O(1)$ log-fluctuations: *"the fluctuations in the logarithm of the number of kernels in 3-regular $n$-graphs will only be $O(1)$ as $n$ grows large"* (`L371–372`), operationalized explicitly via Chandrasekaran et al.'s Theorem 11 (`L185–196`) and §4.2 (`L353–357`) as existence of a function $f : (0, 1) \to \mathbb{R}^+$ independent of $n$ such that $|\ln Z - n\ln y| \le f(\varepsilon)$ with probability $1 - \varepsilon$ for uniform random simple 3-regular $n$-graphs — which is **precisely** $O_p(1)$ tightness.
- **Model & definitions (`arxiv.tex` L40, L125, L187):** Simple 3-regular graphs (`L40`), kernels = maximal independent sets (`L40`), uniform random simple 3-regular graphs $\mathcal{G}_{n,3}$ (`L187`; even $n \ge 4$). As noted in [TARGET.md](TARGET.md) and [notes/draft-proof.md](notes/draft-proof.md), the loose extremal reading for *all* 3-regular graphs is immediately false (disjoint $K_4$'s give $2^{n/2}$), and Yedidia's paper unambiguously targets random simple 3-regular graphs throughout.
- **Scope & novelty (`CHARTER.md`):**
  - 17-year-old conjecture from a primary source; settles both parts completely (not a partial case, numerical record, or trivial corollary).
  - Checked prior literature: Chandrasekaran–Chertkov–Gamarnik–Shah–Shin (2009 / *SIDMA* 2011) treat independent sets (pairwise edge constraints), not kernels (4-vertex star constraints, `arxiv.tex` L377–384); Dall'Asta–Pin–Ramezanpour (`arXiv:0907.3309`, *Phys. Rev. E* 80, 061136, 2009) apply non-rigorous cavity/1RSB heuristics and erroneously claim in Appendix A (`SMofMIS_26Nov09.tex`, L1406–1409) that the second moment fails on random regular graphs; Duckworth–Wormald (2002) and Zito study minimum/size-constrained independent dominating sets; Ding–Sly–Sun (2016) study maximum independent set size for large $d$. No prior proof of $y = 1.29910053\dots$ or the small-subgraph conditioning $O_p(1)$ limit law for kernels in $\mathcal{G}_{n,3}$ was found.

---

## 2. Blocking Defect (Must Fix Before Promotion)

### Defect 1 (BLOCKING — Logical Gap): Interval Overlap Cannot Prove Exact Equality in Janson Condition `(A4)` or Exact Stationarity at $(\mathbf{x}^*, \mathbf{y}^*)$

- **Locations:**
  - [notes/draft-proof.md](notes/draft-proof.md): `L98`, `L100`, `L120–122`, `L154`.
  - [verify.py](../../scratch/probe_yedidia/verify.py): `L298–318` (`assert g.a <= 0 <= g.b`), `L359–360` (`assert (lap_ratio - ratio_exact).a <= 0 <= (lap_ratio - ratio_exact).b` printing `== exp(sum lam_k d_k^2) EXACTLY!`).
- **Exact logical flaw:** In interval arithmetic, proving $0 \in [a, b]$ (or that two intervals overlap) establishes **only** $|A - B| \le \max(|a|, |b|) \approx 10^{-35}$; it **never** proves exact equality $A = B$ or even the directional inequality $A \le B$. Both steps where the draft relies on interval overlap to conclude equality are load-bearing:
  1. **Janson condition `(A4)` (`L120–122`, `L154`):** Janson (1995) Theorem 1 requires $\lim_{n\to\infty} \mathbb{E}[Z^2]/\mathbb{E}[Z]^2 \le \exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)$ (which, together with the universal Cauchy–Schwarz lower bound $\ge$, forces **exact equality** $c_2 / c_1^2 = \exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)$). Knowing $|c_2/c_1^2 - \exp(\sum \lambda_k \delta_k^2)| \le 10^{-35}$ does not rule out $c_2/c_1^2 = \exp(\sum \lambda_k \delta_k^2) + 10^{-40}$, which would invalidate `(A4)` and Janson's Theorem 1.
  2. **Local strict maximum at $\mathbf{x}^*$ (`L98–103`):** The Taylor-theorem bound $\tilde{\phi}_2(\mathbf{x}) \le 2\phi_1(\alpha^*) - \frac{\gamma}{2}\|\mathbf{x} - \mathbf{x}^*\|^2$ on $B_0$ requires **exact** vanishing $\nabla \tilde{\phi}_2(\mathbf{x}^*) = \nabla_{\mathbf{x}}\Phi(\mathbf{x}^*, \mathbf{y}^*) + J^T \nabla_{\mathbf{y}}\Phi(\mathbf{x}^*, \mathbf{y}^*) = 0$ and **exact** value $\Phi(\mathbf{x}^*; \mathbf{y}^*) = 2\phi_1(\alpha^*)$. Containing $0$ in an interval of width $10^{-35}$ does not rule out a nonzero gradient of magnitude $10^{-40}$, under which $\tilde{\phi}_2$ would exceed $2\phi_1(\alpha^*)$ near $\mathbf{x}^*$.
- **Independent confirmation that both exact algebraic proofs hold:**
  1. At $\mathbf{x}^* = (\alpha, \alpha, \alpha^2, 3\alpha^2)$ and $\mathbf{y}^* = (\ln t, \ln t, 2\ln t, \ln t, \ln t)$ with $\alpha = \frac{(1+t)^2}{2t^2+5t+4}$, exact symbolic algebra confirms that all five entries of $\nabla_{\mathbf{y}} \Phi(\mathbf{x}^*, \mathbf{y}^*)$ as well as $\partial_c \Phi(\mathbf{x}^*, \mathbf{y}^*)$ and $\partial_d \Phi(\mathbf{x}^*, \mathbf{y}^*)$ vanish **identically in $\mathbb{Q}(t)$** (using $s_{11}^* = \alpha^2$, $s_{10}^* = s_{01}^* = \alpha(1-\alpha)$, $s_{00}^* = (1-\alpha)^2$, $e_u^* = d^* = 3\alpha^2$, $e_v^* = e_w^* = 3\alpha(1-2\alpha)$, $e_{00}^* = 3(1-2\alpha)^2$, and $P_{00}(t^2, t, t) = P_1(t)^2$), while $\partial_{\alpha_1}\Phi(\mathbf{x}^*, \mathbf{y}^*) = \partial_{\alpha_2}\Phi(\mathbf{x}^*, \mathbf{y}^*) = \ln\frac{(1+t)^4}{t^4(t+2)^3} = 0$ **exactly** at $t = t^*$ by $P(t^*) = 0$, and $\Phi(\mathbf{x}^*; \mathbf{y}^*) = 2\Phi_1(\alpha^*, t^*) = 2\phi_1(\alpha^*)$ identically.
  2. Squaring both sides of `(A4)` eliminates all square roots, and exact Gaussian elimination over the rational function field $\mathbb{Q}(t)$ proves the **exact rational-function identity** (holding identically for all $t$, without even invoking $P(t^*) = 0$):
     $$\left(\frac{c_2}{c_1^2}\right)^2 = \left(\exp\!\left(\sum_{k=1}^\infty \lambda_k \delta_k^2\right)\right)^2 = \frac{(t+1)^4 (t+2)^4}{t^2 (t+3)^2 (14 + 16t + 5t^2 - 2t^3 - t^4)}.$$
     Since both $c_2/c_1^2$ and $\exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)$ are strictly positive at $t = t^* \in (0, 1)$, taking positive square roots proves $c_2 / c_1^2 = \exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)$ **exactly**.
- **Required fix:** Insert these exact algebraic proofs into [notes/draft-proof.md](notes/draft-proof.md) (`L98`, `L120–122`, `L154`) and add an exact rational-function / symbolic check over $\mathbb{Q}(t)$ (e.g., via `sympy` over `QQ(t)` or exact polynomial arithmetic) in [verify.py](../../scratch/probe_yedidia/verify.py) so neither the proof nor the verifier relies on interval overlap to establish an exact equality.

---

## 3. Audit of All Verified Sound Components

Every other mathematical and computational component was independently checked and verified clean:

- **Step 1 — Exact First Moment (`L34–64`):**
  - $w_n(k)$ formula, $\Phi_1(\alpha, t)$, stationarity equations, uniqueness of $t^* \in (0, 1)$ via Descartes' rule of signs (and $P(t)$ is irreducible of degree 7 over $\mathbb{Q}$), strict unimodality of $\phi_1$ on $[1/4, 1/2]$, Stirling & 1D local CLT, and $c_1 \approx 0.57160319020445$ are all exact.
  - Independently reproduced exact integer DP for $\mathbb{E}[Z]$ at $n = 20, 40, 60, 100$: $\ln \mathbb{E}[Z] - n\ln y = -0.569434, -0.564244, -0.562599, -0.561283$, matching `L64`.
- **Step 2 — Second Moment Formula, Local $B_0$ Hessian, Global BnB, and 4D Local CLT (`L68–122`):**
  - Exact $\mathbb{E}[Z^2]$ formula and inclusion-exclusion polynomial $P_{00}(u,v,w) = u^3 + 3u^2(1+v+w) + 3u(1+v+w)^2 + 3vw(2+v+w)$ are exact (confirmed brute-force on $\mathbb{G}_{2,3}$ and $\mathbb{G}_{4,3}$).
  - All 81 entries of `hess_full_iv(x, y)` in [verify.py](../../scratch/probe_yedidia/verify.py) (`L235–274`) were checked symbolically via `sympy.diff` against exact second partial derivatives of $\Phi(\mathbf{x}; \mathbf{y})$ for generic $(\mathbf{x}, \mathbf{y})$: **81/81 exact match**.
  - Centered-form Hessian certification on $B_0$ (`verify.py` `L361–391`) is sound: $\det(Q) \neq 0$ (verified `mpmath.iv.LU_decomp` maintains rigorous outward interval enclosures whenever all pivots have `absmin > tol > 0`), $S_{\mathrm{diag}} > 0$, all $s_{ij}, e_a > 0$ on $B_0$, and Gershgorin upper bound $\le -0.266419 < 0$ guarantees $\nabla^2 \tilde{\phi}_2(\mathbf{x}) \prec 0$ uniformly on $B_0$ by Sylvester's law of inertia.
  - **Line-by-line audit of [verify_bnb.cpp](../../scratch/probe_yedidia/verify_bnb.cpp) (`L1–392`):**
    - `dn`/`up` (`std::nextafter` $\pm 1$ ulp) soundly enclose IEEE-754 `FE_TONEAREST` rounding (including at power-of-2 boundaries where downward spacing is $0.5$ ulp above and error is $\le 0.25$ ulp below).
    - `iv_log_point` (`std::frexp` + degree-19 $\operatorname{atanh}$ Taylor series with explicit remainder $\frac{2|u|^{21}}{21(1 - |u|^2)}$) is mathematically sound and avoids trusting `std::log` or `std::exp`.
    - All hardcoded IEEE-754 double constants (`TARGET_LO`, `LN2_IV`, `XSTAR_LO`, `XSTAR_HI`) were independently verified in exact binary rational value (`math.frexp`) against 60-digit `mpmath.iv`: `EXACT_BINARY_IEEE754_CONSTANTS=PASS`.
    - All constraints in `tighten(b)` (`L115–151`) are valid necessary inequalities of $\Omega$ with sound outward rounding; `inside_certified_ball(b)` (`L155–162`) uses sound inner rounding (`blo = up(XSTAR_HI - BALL_HALF)`, `bhi = dn(XSTAR_LO + BALL_HALF)`) strictly inside $B_0$.
    - Linear dual coefficients `L.c[0..4]` (`L255–260`) and `f_*` vectors (`L311–312`) match $\Phi(\mathbf{x}; \mathbf{y})$ identically; `add_neg_xlnx` (global concave tangent) and all three branches of `add_pos_xlnx` (Taylor-2 bound on $[lo, hi]$ for $lo > 10^{-4}$, endpoint max for $hi - lo \le 10^{-14}$, interval-enclosed secant for $hi - lo > 10^{-14}$, including $lo = 0$) are sound.
    - Compiled and ran [verify_bnb.cpp](../../scratch/probe_yedidia/verify_bnb.cpp) under strict flags (`clang++ -O2 -std=c++17 -ffp-contract=off -Wall -Wextra -fsanitize=undefined`): 0 warnings, 0 UB, `CERTIFIED_GLOBAL_PHI2_STRICT_MAX | leaves=186114 pruned_infeas=2130 pruned_ball=527 worst_ub_minus_target=-4.429789868e-14`.
    - Ran `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u scratch/probe_yedidia/verify.py`: `RC=0`, `ALL_CERTIFICATIONS_PASSED`.
  - 4D local CLT lattice check ($\mathbb{Z}^3$ for $P_{00}$, even $e_{00}n$ for all $\mathbf{k} \in \mathbb{Z}^4$), $(2\pi n)$ exponent cancellation ($-\frac{3}{2} + 2 - \frac{1}{2} - \frac{1}{2} - \frac{3}{2} + 2 = 0$), unique global maximizer on the symmetry hyperplane $\alpha_1 = \alpha_2$, and $c_2$ prefactor formula are all exact.
- **Step 3 — Janson `(A1)–(A3)` & Transfer Matrix $T$ (`L126–154`):**
  - Re-derived $k = 1$, $k = 2$, and general $k$-cycle weights from scratch: exact match with `L134–138` and $T$.
  - Symbolically verified $\det(2T - \lambda I) \equiv \det(M - \lambda I)$ in $\mathbb{Q}(t)[\lambda]$, $|\mu_2(T)|^2 = \frac{1}{(1+t^*)(t^*+2)} < \frac{1}{2}$, $1 + \delta_k > 0$ for all $k \ge 1$, and exact closed-form Mercator evaluation of $\sum_{k=1}^\infty \lambda_k \delta_k^2$.
- **Step 4 — Conditioning & Limit Law (`L156–170`) + Independent Monte Carlo Sanity Check:**
  - Janson (1995) Theorem 1 application, uniform integrability from $L^2$-boundedness, conditional expectation $c_{\mathrm{simple}} = c_1 e^{-\delta_1 - \delta_2} \approx 1.05234709019692$, Kolmogorov two-series convergence of $\ln W_{\mathrm{simple}}$ ($W_{\mathrm{simple}} \in (0,\infty)$ a.s.), and continuous mapping theorem are all sound.
  - Independent exact MIS backtracking on uniformly sampled simple 3-regular graphs $\mathcal{G}_{n,3}$ confirmed the asymptotic mean and variance directly:
    - $n = 16$ (`1500` samples): empirical $\mathbb{E}[Z] = 69.36$ vs $c_{\mathrm{simple}} y^{16} = 69.25$ (ratio `1.0016`);
    - $n = 24$ (`800` samples): empirical $\mathbb{E}[Z] = 563.19$ vs $c_{\mathrm{simple}} y^{24} = 561.80$ (ratio `1.0025`);
    - $n = 32$ (`300` samples): empirical $\mathbb{E}[Z] = 4544.63$ vs $c_{\mathrm{simple}} y^{32} = 4557.51$ (ratio `0.9972`).

---

## 4. Minor Non-Blocking Nits (Exact Line Citations)

1. **False equality `$e_H = s$` for overlapping cycles in `(A2)` ([notes/draft-proof.md](notes/draft-proof.md), `L130`):**
   - `L130` writes *"For any graph $H$ formed as a union of $r$ labeled cycles of lengths $k_1, \dots, k_r$ with at least one shared vertex, $v_H < e_H = s$."* In a 3-regular multigraph, two distinct cycles sharing a vertex **must** share at least one edge (each cycle uses 2 half-edges at every visited vertex, while degree is 3), so $e_H < s$ strictly for every overlapping union of distinct cycles in $\mathbb{G}_{n,3}$.
   - Correct to **$v_H < e_H < s$** (every connected component containing $\ge 2$ distinct cycles has minimum degree $\ge 2$ and at least one degree-3 vertex, so $2e_H = \sum \deg_H(v) > 2v_H$). Also note briefly why the ratio of remaining-graph kernel count to $w_n(k)$ remains $O(1)$ even with degree-3 vertices in $H$: letting $a = \sum_{v \in I_H} \deg_H(v)$ and $b = \sum_{v \in O_H} \deg_H(v)$, independence of $I_H$ implies $a + e_{OO}(H) = (a+b)/2 = e_H$, so the powers of $n$ cancel identically ($n^{e_H} n^{-a} n^{-e_{OO}(H)} = 1$), giving $O(n^{v_H - e_H}) = O(1/n) \to 0$.
2. **Matrix similarity phrasing for $T$ vs $\frac{1}{2}M$ ([notes/draft-proof.md](notes/draft-proof.md), `L142`; [verify.py](../../scratch/probe_yedidia/verify.py), `L181–208`):**
   - `L142` calls $T$ *"diagonally similar to $\frac{1}{2}M$"*, whereas $T$ has $T_{02} = T_{21} = 0$ and $T_{12}, T_{20} \neq 0$, while $M$ has $M_{12} = M_{20} = 0$ and $M_{02}, M_{21} \neq 0$. The exact statement is that $T$ is **similar** to $\frac{1}{2}M$ via a permutation swapping states $0 \leftrightarrow 1$ followed by diagonal scaling (i.e., $P T P$ is diagonally similar to $\frac{1}{2}M$). Also instantiate $T$ in [verify.py](../../scratch/probe_yedidia/verify.py) step `[3]` and check $\det(2T - \lambda I) = \det(M - \lambda I)$ identically.
3. **Self-loop terminology on $\mathbb{G}_{n,3}$ ([notes/draft-proof.md](notes/draft-proof.md), `L36`):**
   - On a multigraph with self-loops, an inclusion-maximal independent set does not require a looped vertex $v \in O$ to have an edge to $I$, whereas conditions (i)–(iii) count **independent dominating sets** (which coincide identically with kernels on every simple graph $\{X_1 = X_2 = 0\}$, and match Steps 1–3 consistently). Explicitly define $Z$ on $\mathbb{G}_{n,3}$ as the number of independent dominating sets (noting it agrees with the number of kernels whenever $X_1 = X_2 = 0$).
4. **Verifier rigor & docstring polish ([verify.py](../../scratch/probe_yedidia/verify.py), `L36`, `L45–52`, `L59`, `L396`, `L410`):**
   - `L36`: Check `poly(iv.mpf(t_lo)).b < 0` and `poly(iv.mpf(t_hi)).a > 0` in interval arithmetic rather than bare `mpf`.
   - `L45–52`: Compare exact binary IEEE-754 double values (via `math.frexp`) directly against `mpmath.iv` endpoints instead of rounding `ln2.a`, `a.a`, `c.a`, `d.a` via `float(...)`.
   - `L59`: Fix docstring typo (*"at `n=4` (105 pairings) and `n=6` (10395 pairings)"* $\to$ `n=2` (`15` pairings) and `n=4` (`10,395` pairings)).
   - `L396`: Pass `-ffp-contract=off` to `clang++` alongside `-O2 -std=c++17` to prevent silent FMA contraction in IEEE-754 interval arithmetic.
   - `L410`: Compute, assert, and print the interval enclosure for $c_{\mathrm{simple}} = c_1 e^{-\delta_1 - \delta_2}$ (currently only a comment).
5. **Primary-source line citation, Stirling tail exponent, and $Z(G_n) \ge 1$ uniformity ([notes/draft-proof.md](notes/draft-proof.md), `L5`, `L108`, `L169`):**
   - `L5`: Fix `arXiv:0910.4664v1` line citation from `L361–363` (blank lines in `arxiv.tex`) to `L371–372` (and cite `L185–196` and `L353–357`, where Yedidia explicitly defines $O(1)$ log-fluctuations via the quantile bound $|\ln Z - n\ln y| \le f(\varepsilon)$ with probability $1 - \varepsilon$).
   - `L108`: Write $\mathrm{poly}(n) e^{-\varepsilon_0 n} y^{2n}$ (or $O(n^{13/2} e^{-\varepsilon_0 n}) y^{2n}$) rather than $O(n^4 e^{-\varepsilon_0 n}) y^{2n}$ to include the $\mathrm{poly}(n)$ Stirling upper-bound prefactors.
   - `L169`: Note explicitly that every finite simple graph has $Z(G_n) \ge 1$ (by greedy maximality), so $\ln Z(G_n)$ is everywhere finite and convergence in distribution yields a uniform bound $f(\varepsilon)$ valid for all even $n \ge 4$.
6. **Promotion-time hygiene ([notes/draft-proof.md](notes/draft-proof.md), `L3–6`):**
   - Remove internal draft/status tags and workflow remarks when promoting to root `PROOF.md`.

---

## 5. Pass-2 Verification Addendum (2026-12-31)

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (`186` lines) and [verify.py](../../scratch/probe_yedidia/verify.py) (`555` lines) against Blocking Defect 1 and all 6 minor nits from Pass 1:

- **Blocking Defect 1 — Resolved:**
  - [notes/draft-proof.md](notes/draft-proof.md) (`L96–108`, `L126–134`, `L165–170`) now provides complete exact algebraic proofs over $\mathbb{Q}(t)$ (and $P(t^*) = 0$) for $\nabla_{\mathbf{y}}\Phi(\mathbf{x}^*, \mathbf{y}^*) = 0$, $\nabla_{\mathbf{x}}\Phi(\mathbf{x}^*, \mathbf{y}^*) = 0$, $\Phi(\mathbf{x}^*; \mathbf{y}^*) = 2\phi_1(\alpha^*)$, strict positivity of $q(t) = 14 + 16t + 5t^2 - 2t^3 - t^4 > 11 > 0$, $\det(H_{yy}) > 0$, $\det(-H_{\mathrm{schur}}) > 0$, and $1 - 2|\mu_2|^2 = \frac{t(t+3)}{(t+1)(t+2)} > 0$ on $(0, 1)$, and the exact rational-function equality $(c_2 / c_1^2)^2 = \exp(\sum_{k=1}^\infty \lambda_k \delta_k^2)^2 = \frac{(t+1)^4(t+2)^4}{t^2(t+3)^2 q(t)}$, establishing Janson condition `(A4)` with exact equality.
  - [verify.py](../../scratch/probe_yedidia/verify.py) step `[4a]` (`L283–375`) certifies every single one of these identities symbolically over `QQ.frac_field(t)` via `sympy.polys.matrices.DomainMatrix` (zero floating point), including exact verification of all 6 logarithmic coefficient equalities in $\Phi(\mathbf{x}^*(t); \mathbf{y}^*(t)) - 2\Phi_1(\alpha(t), t) \equiv 0$.
- **All 6 Minor Nits — Resolved:**
  1. Overlapping cycles (`L142`): fixed to $v_H < e_H < s$ with explicit degree-3 argument and $a + e_{OO}(H) = (a+b)/2 = e_H$ power-of-$n$ cancellation.
  2. Transfer matrix similarity (`L154`; `verify.py` `L182–200`): fixed to explicit monomial similarity $D^{-1}(PTP)D = \frac{1}{2}M$ with $P$ swapping $0 \leftrightarrow 1$ and $D = \operatorname{diag}(1, t^2/\alpha, t/\sqrt{1-2\alpha})$, verified symbolically along with $\det(2T - \lambda I) \equiv \det(M - \lambda I)$.
  3. Configuration-model definition of $Z$ (`L36`): explicitly defined as independent dominating sets on $\mathbb{G}_{n,3}$, coinciding identically with kernels on $\{X_1 = X_2 = 0\}$.
  4. Verifier rigor (`verify.py` `L33–39`, `L49`, `L57–65`, `L71`, `L539`, `L551–553`): interval IVT via `poly(iv.mpf(...))`, exact `math.frexp` binary-double checks against `verify_bnb.cpp`, fixed docstring (`n=2, 4`), `-ffp-contract=off` flag on `clang++`, and certified `[7] c_simple = 1.052347090196917...`.
  5. Citations & bounds (`L3`, `L5`, `L118`, `L185`): exact `0910.4664v1` line citations (`L185–196, 334–336, 353–357, 371–372`), refreshed `-ffp-contract=off` BnB counts (`leaves=186114, pruned_infeas=2130, pruned_ball=527`) and $\mathrm{poly}(n) e^{-\varepsilon_0 n} y^{2n}$ tail, and explicit $Z(G_n) \ge 1$ for uniform quantile bound $f(\varepsilon)$ across all even $n \ge 4$.
  6. Header tags stripped cleanly (`bad=[]`, balanced math delimiters `dd=86, sd=986`). *(Tiny non-blocking promotion-time note: drop the two parenthetical draft-status clauses in `L3–4` when promoting to root `PROOF.md`.)*
- **Fresh Verifier Execution:** Re-ran `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` `.venv/bin/python -B -W error -u scratch/probe_yedidia/verify.py`: both exited `0` with:
  - `[1] ... (exact binary IEEE-754 constants PASS)`
  - `[4a] Exact Q(t) proofs PASS: grad_y=0, d_c=d_d=0, exp(d_a1)=exp(d_a2)=(t+1)^4/(t^4(t+2)^3), Phi=2*Phi1, (c2/c1^2)^2 == janson^2 == (t+1)^4(t+2)^4/(t^2(t+3)^2*q(t))`
  - `[5] B_0 = x* + [-4e-6,4e-6]^2 x [-8e-6,8e-6] x [-1.2e-5,1.2e-5]: Gershgorin max eig <= -0.266419 < 0 (CERTIFIED!)`
  - `[6] CERTIFIED_GLOBAL_PHI2_STRICT_MAX | leaves=186114 pruned_infeas=2130 pruned_ball=527 worst_ub_minus_target=-4.429789868e-14`
  - `[7] c_simple = c1 * exp(-d1 - d2) = [1.052347090196917..., 1.052347090196917...]`
  - `ALL_CERTIFICATIONS_PASSED`
- **Pass-2 Final Verdict:** **`PASS`** (0 blocking or moderate defects; mathematically complete and rigorously certified end-to-end).
