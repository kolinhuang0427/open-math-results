# Blind Pro R1 Audit: `targets/krob-cs0112012-gamma-monot`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `CHARTER.md`, and primary source `tools/.arxiv_cache/eprint/cs_0112012.src` / `abs/cs_0112012.html`; did not read `notes/` or prior board messages on this target; did not edit `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, or `notes/`).
- **Verdict:** **`PASS`** (label: `counterexample, verified by exact computation` / `written proof, internally audited`)
- **Blocking issues:** **`0`**
- **Minor non-blocking nits:** **`2`** (`N1`, `N2`)
- **CHARTER L15 completeness:** **PASS** (completely refutes the universal conjecture at `average.tex:1129–1131` with explicit connected reflexive symmetric counterexample pairs $D_1 \subsetneq D_2$ differing by one undirected edge on $|\Sigma| = 8, 9, 10, 11, 13, 23$ letters).

---

## 1. Audited Artifact SHA-256 Hashes

```text
f594d44de3f4917609ddff2dd66ad95d04c607403810a53567397741d98f846d  targets/krob-cs0112012-gamma-monot/TARGET.md
302d013345e2a2b2ce209714d96e3bec55215d3971c4d004a4b8d574fdfac8be  targets/krob-cs0112012-gamma-monot/COUNTEREXAMPLE.md
b44109a2a18a53a873e3b41d22b39a22fab1e246d8d7ee984717720dc3b9b2c2  targets/krob-cs0112012-gamma-monot/verify.py
388d04bc9f30dbf467728ea027b00977a0e64f71e2f1afbd16f539dd9594916e  tools/.arxiv_cache/eprint/cs_0112012.src
```

---

## 2. Primary-Source & Statement Fidelity (`arXiv:cs/0112012v2`)

Checked verbatim against `average.tex` (2,450 lines) inside `tools/.arxiv_cache/eprint/cs_0112012.src` and `tools/.arxiv_cache/abs/cs_0112012.html`:

- **Metadata:** Daniel Krob, Jean Mairesse, and Ioannis Michos, *Computing the average parallelism in trace monoids*, `arXiv:cs/0112012v2` (`cs.DM`, v1 submitted 11 Dec 2001, v2 12 Dec 2001; extended version of *STACS 2002*; *Discrete Math.* 273(1–3):131–162, 2003).
- **Verbatim conjecture quote (`average.tex:1121–1131`):** Exact word-for-word, punctuation-for-punctuation match to `TARGET.md` L16.
- **Definitions verified verbatim against `average.tex`:**
  - Dependence relation $D \subseteq \Sigma \times \Sigma$ reflexive and symmetric, independence $I = (\Sigma \times \Sigma) \setminus D$ (`L149–153`).
  - Cliques $\mathfrak{C}$, Cartier–Foata admissibility, CF-decomposition, height $h(t)$ (`L195–210`).
  - Graph of cliques $\Gamma$ (`L235–237`), Lemma `le-stco` (`L258–262`: connected $(\Sigma, D) \implies \Gamma$ strongly connected), automorphism-orbit coloration matrix $A_G$ (`L381–394`).
  - Asymptotic average length $\gamma_{\mathbb{M}}(\Sigma, D) = \lim_m \frac{\sum_{t \in {}_m\mathbb{M}} |t|}{m|{}_m\mathbb{M}|}$ (`L812–825`, `eq-gamma`), generating-function formula `eq-complex0` (`L840–842`), and $P_3$ table entry $\gamma_{\mathbb{M}}(P_3)^{-1} = 9/11$ (`L1146`, inside `%`-commented table).

---

## 3. Mathematical Audit of `COUNTEREXAMPLE.md`

- **§1 Construction (L30–41):** $D_1$ (clique $K_r$ on $\{x_0, \dots, x_{r-1}\}$ plus universal vertex $u$, with $\{a, b\}$ independent) and $D_2 = D_1 \cup \{(a, b), (b, a)\}$ are both reflexive, symmetric, and connected (via $u$) with $D_1 \subsetneq D_2$.
- **§2 Lemma 1 (Perron–Frobenius formula, L45–70):** Airtight. Connectivity of $(\Sigma, D)$ gives irreducibility of $A$ (`le-stco`); reflexivity gives a self-loop on every singleton clique, hence primitivity. The spectral decomposition $A^k = \lambda^k(\hat{\mathbf{v}}\hat{\mathbf{u}}^T + E_k)$ with $\|E_k\| \le C \eta^k$ ($0 \le \eta < 1$) yields $|{}_m\mathbb{M}| = \mathbf{1}^T A^{m-1} \mathbf{1}$ and $\sum_{t \in {}_m\mathbb{M}} |t| = \sum_{k=0}^{m-1} \mathbf{1}^T A^k S A^{m-1-k} \mathbf{1}$, whose $O(1)$ error sum divided by $m|{}_m\mathbb{M}|$ vanishes as $m \to \infty$, giving $\gamma_{\mathbb{M}} = (\hat{\mathbf{u}}^T S \hat{\mathbf{v}}) / (\hat{\mathbf{u}}^T \hat{\mathbf{v}})$.
- **§2 Lemma 2 (Automorphism-orbit reduction, L74–88):** Airtight. Double-counting arcs between $G$-orbits $\mathfrak{C}_i, \mathfrak{C}_j$ gives $Q^-_{ij} = \frac{m_i}{m_j} Q_{ij}$, so $\hat{v}_c = v_i$ and $\hat{u}_c = u_i/m_i$ lift positive left/right Perron eigenvectors of $Q$ directly to $A$ while preserving $\hat{\mathbf{u}}^T \hat{\mathbf{v}} = \sum u_i v_i$ and $\hat{\mathbf{u}}^T S \hat{\mathbf{v}} = \sum u_i v_i s_i$.
- **§3 Orbit matrices $Q_1, Q_2$, symbolic eigenvectors, and monotonicity bounds (L92–193):**
  - Every orbit size $m_i$, clique length $s_i$, covered set, and entry of $Q_1$ ($6 \times 6$, $|\mathfrak{C}| = 4r + 4$) and $Q_2$ ($4 \times 4$, $|\mathfrak{C}| = 3r + 3$) verified line by line.
  - Every row/column eigenvector identity verified symbolically for general $\lambda > r$ ($D_1$) and $\lambda > 2r$ ($D_2$), including the exact cancellation $(\mathbf{u}^T Q_1)_0 = f_1(\lambda) - \lambda u_{KAB}$ (`L137–142`) and the closed-form expression for $\gamma_{\mathbb{M}}(\Sigma, D_2)$ (`L181–185`).
  - Strict positivity and monotonicity of $w_0(\lambda)$ (increasing) and $w_1(\lambda), \dots, w_5(\lambda)$ (decreasing) on $(r, \infty)$ for $D_1$, and of numerator/denominator (both decreasing) on $(2r, \infty)$ for $D_2$, rigorously certify the `Fraction` interval bounds from any valid root bracket $[\ell_k, h_k]$.
- **§4 Certified Table & Separation (L197–218):** Every single 9-digit interval and gap bound in Table §4 (`r = 6`: $\gamma_1 < \frac{177}{100} < \gamma_2$, $\gamma_1^{-1} - \gamma_2^{-1} > 0.004265$; `r = 5`: $\gamma_1 < \frac{1091}{625} < \gamma_2$, $\gamma_1^{-1} - \gamma_2^{-1} > 0.000066$) independently verified in exact `Fraction` arithmetic.

---

## 4. Minor Non-Blocking Nits

- **`N1` (`COUNTEREXAMPLE.md` L56):** In the general Lemma 1 proof, *"Because $(u, u) \in D$, the singleton clique $\{u\}$ has a self-loop"* uses the letter name $u$ from §1; for an arbitrary alphabet $\Sigma$, reflexivity gives a self-loop $A_{\{z\}, \{z\}} = 1$ for any $z \in \Sigma$.
- **`N2` (`verify.py` L593):** `fmt_frac` uses floor truncation on both endpoints when printing 9-digit display strings (`(1.763286038, 1.763286038)`), whereas `COUNTEREXAMPLE.md` Table §4 properly rounds upper endpoints up (all strictly certified in exact `Fraction` arithmetic; all script assertions use exact `Fraction` comparisons).

---

## 5. Mechanical Verification & Cleanroom Checks

### 5.1 Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/krob-cs0112012-gamma-monot/verify.py`
Exit code: **`0`**. Exact stdout:
```text
Suite 1: Brute-force clique digraph & equitable partition verification
  r=2, add_ab=False: |Sigma|=5, |C|=12, equitable 6x6 OK, primitive=True
  r=2, add_ab=True: |Sigma|=5, |C|=9, equitable 4x4 OK, primitive=True
  r=3, add_ab=False: |Sigma|=6, |C|=16, equitable 6x6 OK, primitive=True
  r=3, add_ab=True: |Sigma|=6, |C|=12, equitable 4x4 OK, primitive=True
  r=5, add_ab=False: |Sigma|=8, |C|=24, equitable 6x6 OK, primitive=True
  r=5, add_ab=True: |Sigma|=8, |C|=18, equitable 4x4 OK, primitive=True
  r=6, add_ab=False: |Sigma|=9, |C|=28, equitable 6x6 OK, primitive=True
  r=6, add_ab=True: |Sigma|=9, |C|=21, equitable 4x4 OK, primitive=True
  PASS
Suite 2: Brute-force trace enumeration & generating function verification
  r=2, add_ab=False, h=1: |1_M|=12, sum|t|=21
  r=2, add_ab=False, h=2: |2_M|=74, sum|t|=260
  r=2, add_ab=False, h=3: |3_M|=434, sum|t|=2232
  r=2, add_ab=False, h=4: |4_M|=2572, sum|t|=17366
  r=2, add_ab=False: raw commutation trace vs CF-normal-form histogram exact match for L=1..4!
  r=2, add_ab=True, h=1: |1_M|=9, sum|t|=13
  r=2, add_ab=True, h=2: |2_M|=57, sum|t|=170
  r=2, add_ab=True, h=3: |3_M|=345, sum|t|=1559
  r=2, add_ab=True, h=4: |4_M|=2073, sum|t|=12548
  r=2, add_ab=True: raw commutation trace vs CF-normal-form histogram exact match for L=1..4!
  PASS
Suite 3: Exact algebraic certification of D_1 and D_2 counterexamples
  --- r=6 (|Sigma|=9), separator gamma_sep = 177/100 ---
    p1(lam) = [0, -252, 498, -414, 138, -21, 1]
    lam1 in (12.215375050, 12.215375050)
    gamma1 in (1.763286038, 1.763286038) < 177/100  =>  1/gamma1 > 0.567122961
    p2(lam) = [0, -132, 108, -21, 1]
    lam2 in (13.924831179, 13.924831179)
    gamma2 in (1.776648110, 1.776648110) > 177/100  =>  1/gamma2 < 0.562857660
  --- r=5 (|Sigma|=8), separator gamma_sep = 17456/10000 ---
    p1(lam) = [0, -150, 295, -260, 100, -18, 1]
    lam1 in (10.691347497, 10.691347497)
    gamma1 in (1.745536360, 1.745536360) < 1091/625  =>  1/gamma1 > 0.572889813
    p2(lam) = [0, -90, 80, -18, 1]
    lam2 in (11.923695519, 11.923695519)
    gamma2 in (1.745738833, 1.745738833) > 1091/625  =>  1/gamma2 < 0.572823369
  PASS
Suite 4: Cross-check authors' P_3 example (gamma^{-1} = 9/11) and larger r
  P_3 exact: lam=3, gamma_M=11/9, gamma_M^-1=9/11 (matches average.tex:1146!)
  r= 7 (|Sigma|=10): 1/gamma1 - 1/gamma2 > 0.007361
  r= 8 (|Sigma|=11): 1/gamma1 - 1/gamma2 > 0.009731
  r=10 (|Sigma|=13): 1/gamma1 - 1/gamma2 > 0.013085
  r=20 (|Sigma|=23): 1/gamma1 - 1/gamma2 > 0.019282
  P_3 exact adjugate / eq-complex0 residue identity verified!
  PASS
ALL SUITES PASS
```

### 5.2 AST & Runtime Zero-Float Verification of `verify.py`
- Imports: `['fractions', 'itertools']` (pure stdlib).
- Static AST: `0` float/complex constants or `float`/`complex`/`round` calls.
- Runtime instrumentation across every `Div`, `FloorDiv`, `Pow`, and `Mod` operation: **`4,092` operations checked, `0` floats/complexes created**.

### 5.3 Independent Cleanroom Checks Run During Audit
1. **Unreduced full-matrix finite-height trace calculation (zero orbit reduction):** Built the raw $28 \times 28$ ($D_1$) and $21 \times 21$ ($D_2$) clique digraphs for $r = 6$ directly from `average.tex` definitions and ran exact integer DP for $E_h[|t|]/h$:
   - `h = 50`: `1.77149503 > 1.76949187`
   - `h = 120`: **`1.76670645 < 1.77366634`** (reversal confirmed, matching `COUNTEREXAMPLE.md` L216)
   - `h = 250`: **`1.76492784 < 1.77521686`** (converging directly to `1.763286038` vs `1.776648110`).
2. **Threshold check at $r = 4$:** Confirmed $\gamma_1 \approx 1.720866831 > 1.703395410 \approx \gamma_2$ (matching `TARGET.md` L26 / `COUNTEREXAMPLE.md` L17).
3. **Exact Table §4 digit & gap checks:** Confirmed every 9-digit bracket in Table §4 plus exact `Fraction` gaps `r = 6`: `0.004265300459 > 0.004265` and `r = 5`: `0.000066444291 > 0.000066`.

---

## 6. Caveats & Scope Disclosure

- **Verification level:** `counterexample, verified by exact computation` (and `written proof, internally audited` for the Perron–Frobenius spectral/orbit derivation; not external peer review and not formalized in Lean 4).
- **Prior-art note:** Gate 3 should check the paywalled journal VoR (*Discrete Math.* 273(1–3):131–162, 2003, `doi:10.1016/S0012-365X(03)00233-4`) and any newer citing works beyond OCv2's 21 to confirm the conjecture remained open in the published version and subsequent literature.
