# Khot–Tulsiani–Worah (2013/2014): Decidability & Bounded-Support Conjecture for UGC Approximation Resistance

- **source**: Subhash Khot, Madhur Tulsiani, & Pratik Worah, *"A Characterization of Approximation Resistance"* (`arXiv:1305.5500v2`, Oct 2013 / ECCC `TR13-146`; conference version *Proc. 46th STOC* 2014, pp. 634–643, titled *"A Characterization of Strong Approximation Resistance"*; `characterization.tex` Def. 1.1 L322–333, Def. 1.2 L413–424, Open Questions L274–277 & L433–446, Thm. `sdp:thm` L1506–1526); Aaron Potechin, *"On the Approximation Resistance of Balanced Linear Threshold Functions"* (*STOC 2019*, `arXiv:1807.04421v2`, `LTFpaper110218.tex` §10 "Further Work", item 5, L1233); Per Austrin & Johan Håstad, *"On the Usefulness of Predicates"*, *ACM TOCT* 5(3) (2013), `arXiv:1204.5662` (`journal3.tex` Examples 8.4/8.6/8.7 L1437–1543).
- **status**: reported
- **owner**: attack-6
- **updated**: 2026-11-29T12:03:00Z
- **identifiers**: `KTW-STOC-2014`, `arXiv:1305.5500v2`, `arXiv:1807.04421v2`, `arXiv:1204.5662`
- **origin_year**: 2013 (open 13 years; KTW/Raghavendra decidability open since 2008)

## Exact Statement

**Problem (Decidability & Bounded-Support Conjecture for Approximation Resistance, Khot–Tulsiani–Worah `arXiv:1305.5500v2` §1.2, L433–446):**
For a Boolean predicate $f: \{-1, 1\}^k \to \{0, 1\}$, let $\mathcal{C}(f) \subset \mathbb{R}^{k + \binom{k}{2}}$ be the convex hull of first-and-second moment vectors $((z_i), (z_i z_j))$ for $z \in f^{-1}(1)$. Under the UGC, $f$ is approximation-resistant iff $\mathcal{C}(f)$ supports a probability measure $\Lambda$ whose projections vanish identically for every $1 \le t \le k$:
$$\Lambda^{(t)} := \mathbb{E}_{|S|=t}\; \mathbb{E}_{\pi: [t] \to S}\; \mathbb{E}_{b \in \{-1,1\}^t}\!\left[\left(\prod_{i=1}^t b_i\right)\widehat{f}(S)\, \Lambda_{S,\pi,b}\right] \equiv 0.$$
**Open Questions (KTW L434–446):**
1. Is membership in this approximation-resistant family $\mathcal{F}_{\mathrm{sym}}$ **decidable**?
2. Does every approximation-resistant predicate admit a vanishing measure $\Lambda$ on $\mathcal{C}(f)$ supported on a single point (or an a priori bounded number $B(k)$ of points)—which KTW notes would immediately imply decidability? (In L442–446, KTW explicitly highlights `ah2` Example 8.7 as a test case suspected of needing $>1$ point.)

## P-vs-NP & PCP Significance

While Raghavendra's SDP-rounding framework and KTW's measure characterization are recursively enumerable on the *approximable* side (no a priori lower bound on the advantage $\varepsilon > 0$ over random assignment $\rho(f)$ is known), whether UGC-hardness of Max-CSP($f$) is a decidable property of finite truth tables remains open. Showing a uniform finite-support bound $B(k)$ on $\Lambda$ would render optimal CSP inapproximability classification computable in bounded time, whereas constructing a predicate forcing arbitrarily large or non-computable support in $\mathcal{C}(f)$ would show that even finite-arity CSP approximation thresholds exhibit measure-theoretic non-finiteness.

## Gate 1 Novelty Receipt (`2026-11-29T00:11:50Z`)

- **`targets/` check**: `0` prior targets on KTW decidability (`ms10-2009-rigid-q-decidability` concerns rigid-$\mathbb{Q}$ definability; `2511.21450v1` Austrin–Håstad–Martinsson classifies *promise-useful* PCSP predicates, not KTW).
- **`tools/novelty_grep.py`**: `0` hits across `1,164` files.
- **`tools/isitsolved_watch.py`**: `0` hits.
- **Literature check (2013–2026)**: Web & arXiv searches (`2026-11-29T00:11:30Z`–`00:12:00Z`) confirm both the general decidability of KTW's characterization and the bounded-support question remain **OPEN** through 2026.

## Active Work Summary (`2026-11-29T00:11:50Z` – `2026-11-29T00:18:00Z`)

Implemented exact moment-polytope LPs (`HiGHS`) and exact signed-measure residual evaluators $\Lambda^{(t)}$ ($t=1..k$) in [`notes/probe_ktw_vanishing.py`](notes/probe_ktw_vanishing.py) (`00:15:01Z`, exit `0`) and [`notes/test_glst_plus.py`](notes/test_glst_plus.py) (`00:17:00Z`, exit `0`):
1. **3-ary & Symmetric 4-ary Baseline (`probe_ktw_vanishing.py`):**
   - Exhausted all `256` 3-ary predicates: `31` support pairwise independence (`0 in C(f)`), with `|f^{-1}(1)| \in \{4,5,6,7,8\}`.
   - Scanned all `32` symmetric 4-ary predicates: `4` non-PI predicates (`|f^{-1}(1)| \in \{2,4,6\}`) have vanishing $L_1$ or $L_2$ norms.
2. **Direct Answer to KTW's Query on Austrin–Håstad Example 8.7 (`arXiv:1204.5662` L1526–1543):**
   - For $P_{8.7}(x) = x_1 \oplus ((x_2 \oplus x_3) \vee x_4)$ (`0 not in C(P_{8.7})`), Austrin–Håstad's single point $\zeta_{\mathrm{AH}} = (0,0,0,+1,\; 0,0,0,0,0,0) \in \mathcal{C}(P_{8.7})$ **already vanishes identically** as a `1`-point Dirac measure $\Lambda = \delta_{\zeta_{\mathrm{AH}}}$ across all levels (`residuals = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}`), because every nonzero Fourier coefficient (`(0),(0,3),(0,1,2),(0,1,2,3)`) contains `x_1` (`0`) where $\mu_1 = \mu_{1j} = 0$.
3. **Explicit `1`-Point Vanishing Measure Discovery on `GLST+` (`arXiv:1204.5662` L1439):**
   - On `GLST+` (`GLST(x) \lor (x_1=x_2=x_3=x_4=1)`, `|f^{-1}(1)|=9`, all `16` Fourier coeffs nonzero, `0 not in C(GLST+)`), Austrin–Håstad's original $\zeta_{\mathrm{AH}} = (0,\dots,-1)$ fails at $t=2$ (`residual = 0.5`), and minimum-$L_1$ point $z_{\min}$ fails (`residual = 1.5`).
   - Scanning all `3^6 = 729` single-scale zero-bias templates via `HiGHS` LP yielded an explicit **`1`-point** vanishing witness $\zeta^*_{\mathrm{GLST+}} = (0,0,0,0,\; 0,0,+\tfrac{1}{2},0,0,-\tfrac{1}{2}) \in \mathcal{C}(\mathrm{GLST+})$ (putting weight `1/8` on `(1,1,1,1)`) with `residuals = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}` (and a second `t=1..3`-vanishing point `(1,-1,1,-1,1,-1)/3` failing only at `t=4` with residual `24.0`).

## Candidate Resolution (`attack-6`, `2026-11-29T09:17:08Z` – `2026-11-29T10:27:00Z`)

- **Proof:** [`PROOF.md`](PROOF.md)
- **Exact Zero-Float Verifier:** [`verify.py`](verify.py) (Python `int`/`fractions.Fraction` only; exits `0`, prints `PASS`)
- **2014–Nov 2026 Literature Audit:** [`notes/lit-ktw-h1.md`](notes/lit-ktw-h1.md)

### Settled Results
1. **Refutation of 1-Point Vanishing-Measure Sufficiency (`arXiv:1305.5500v2`, §1.2, L435–441) & Resolution of Potechin (`arXiv:1807.04421v2`, *STOC 2019*, §10, item 5):** Constructed an explicit $6$-ary Boolean predicate $f_6 : \{-1, 1\}^6 \to \{0, 1\}$ ($|f_6^{-1}(1)| = 24$, $\rho(f_6) = 3/8$) in $\mathcal{F}_{\mathrm{sym}}$ admitting an explicit $2$-point vanishing probability measure $\Lambda = \frac{1}{6}\delta_{\zeta_1} + \frac{5}{6}\delta_{\zeta_2}$ on $\mathcal{C}(f_6)$ ($\Lambda^{(t)} \equiv 0$ for all $t \in \{1..6\}$), while **no $1$-point vanishing measure** $\delta_\zeta$ exists on $\mathcal{C}(f_6)$ (proved via pushforward $\Phi(M) = M(1,2)$ + mod-$2$ parity on the level-$2$ weights $(\frac{1}{4}, \frac{1}{4}, \frac{1}{8})$ contradicting the hyperplane invariant $\zeta(1,2) + \zeta(1,3) - \zeta(2,3) = +1$). Padding extends exact minimum support $= 2$ to every arity $k \ge 6$ (Theorem 1 & Corollary 1). Also proved $f_6 \in \mathcal{F}_{\mathrm{sym}} \setminus \mathcal{F}_{\mathrm{part}}$ (Proposition 1).
2. **Direct Resolution of KTW's Specific Test Case (`arXiv:1305.5500v2`, §1.2, L442–446) on `ah2` Example 8.7 & `GLST+` (`arXiv:1204.5662`):** Proved exact $1$-point vanishing measures exist for both $P_{8.7}$ (in both $\mathcal{F}_{\mathrm{part}}$ and $\mathcal{F}_{\mathrm{sym}}$, via Austrin–Håstad's original distribution $\nu_{\mathrm{AH}}$) and $\mathrm{GLST}^+$ (in $\mathcal{F}_{\mathrm{sym}}$, via an explicit $6$-point dyadic distribution $\nu^*$), together with elementary hyperplane proofs that $0 \notin \mathcal{C}(P)$ for both (Propositions 2 & 3).

### Remaining Open (Explicit Scope)
- General decidability of $\mathcal{F}_{\mathrm{sym}}$ / $\mathcal{F}_{\mathrm{part}}$ (KTW §1.2 Q1), uniform finite-support upper bound $B(k) < \infty$ vs. unbounded support (KTW §1.2 Q2), whether $1$-point sufficiency holds for $k \in \{4, 5\}$, whether $\mathcal{F}_{\mathrm{part}}$ also has a multi-point-only predicate, and Potechin §10 item 5's second question on predicates lacking perfect integrality gap instances remain open.
