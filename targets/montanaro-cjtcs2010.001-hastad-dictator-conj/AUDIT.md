# Adversarial Audit Report: `montanaro-cjtcs2010.001-hastad-dictator-conj`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/montanaro-cjtcs2010.001-hastad-dictator-conj/`  
**Primary Source Checked:** Ashley Montanaro and Tobias J. Osborne, *"Quantum boolean functions"*, *Chicago Journal of Theoretical Computer Science*, Volume 2010, Article 1, pp. 1–45 (`doi:10.4086/cjtcs.2010.001`, revised VoR `cj10-01-1.pdf` and original `cj10-01.pdf` downloaded and read directly from `cjtcs.cs.uchicago.edu`).

## Verdict: `PASS`

All three explicit unitary counterexample families in `COUNTEREXAMPLE.md` satisfy every hypothesis of **Conjecture 6.10** of Montanaro & Osborne (*CJTCS* 2010, Art. 1, p. 16) literally as stated, strictly refute the conjecture under Definition 6.1's exact closeness criterion ($\|f - e^{i\phi} V\|_2^2 \le 4\varepsilon$) as well as all five operator metrics checked, and are verified both by `verify.py` (exact integer-pair arithmetic) and by an independent zero-shared-code computational-basis $256 \times 256$ matrix construction of $\mathrm{sw}_\delta$.

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified verbatim against the VoR `cj10-01-1.pdf` (pp. 5, 9, 11, 15–16, 40):
- **Verbatim conjecture (`TARGET.md` L22, `COUNTEREXAMPLE.md` L19):** Matches `cj10-01-1.pdf`, **Conjecture 6.10** (p. 16; `cj10-01.pdf` Conjecture 20, p. 16) word-for-word:
  > *"Suppose that a unitary operator $f$ passes the quantum Håstad dictator test with $\delta = \frac{3}{4}\varepsilon$ with probability $1 - \varepsilon$. Then $f$ is $\varepsilon$-close, up to a phase, to $I$ or a dictator. (Assume $\varepsilon \le 0.01$.)"*
- **Test observable (`COUNTEREXAMPLE.md` L7–14):** Matches **Definition 6.8** (pp. 15–16, eqs. (6.19)–(6.25)) identically: $\mathrm{sw}_\delta = 2^{-n}(T(\delta)_{AA':BB'} + \sqrt{T(\delta)}\,\mathrm{swap}\,\sqrt{T(\delta)}_{AA':BB'})^{\otimes n}$ with $T(\delta) = \sum_{s,t} (1-\delta)^{(|s|+|t|)/2} |s,t\rangle\langle s,t|$ and $|s\rangle = (\chi_s \otimes I)|\phi\rangle$.
- **Domain quantifier (`unitary operator f`):** Definition 6.8, Proposition 6.9, and Conjecture 6.10 all explicitly quantify over arbitrary **unitary operators** $f$ (not restricted to involutions $f^2 = I$), consistent with Proposition 6.4 and Proposition 6.9 (which genuinely hold for arbitrary unitaries and include the phrase *"up to a phase"* for that reason). `TARGET.md` and `COUNTEREXAMPLE.md` §5 transparently disclose that all three families have $f^2 \neq I$ and that the involution-restricted ($f^2 = I$) version remains open.
- **Closeness metric (Definition 6.1, p. 11):** Definition 6.1 formally defines $f$ and $g$ to be $\varepsilon$-close if $\|f - g\|_2^2 \le 4\varepsilon$ (normalized HS norm $\|A\|_2^2 = 2^{-n}\mathrm{tr}(A^\dagger A)$, p. 5). Propositions 6.4 and 6.9 derive this from $|\langle f, V\rangle|^2 \ge 1 - \varepsilon$ (since $2(1-\sqrt{1-\varepsilon}) \le 2\varepsilon \le 4\varepsilon$). All three counterexample families violate **both** Definition 6.1's literal $\|f - e^{i\phi} V\|_2^2 \le 4\varepsilon$ (with gaps $> 0.20$ for Family 1 and $> 0.58$ for Families 2–3 against $4\varepsilon \le 0.04$) and all five metrics checked in `COUNTEREXAMPLE.md`.

---

## 2. Step-by-Step Mathematical Verification (`PASS`)

- **Lemma 1 (`COUNTEREXAMPLE.md` L28–47):** Unitarity of $f = \bigotimes_{j=1}^n (\sqrt{1-p_j} I + i\sqrt{p_j} Z)$, factorization of $\langle f|\langle f|\mathrm{sw}_\delta|f\rangle|f\rangle = \prod_{j=1}^n (1 - p_j(1 - t))^2$ ($t = \sqrt{1-\delta}$), and the overlap bound $|\langle f, e^{i\phi}(W_j \otimes I_{-j})\rangle|^2 \le \prod_{k \ne j}(1 - p_k)$ for all $\|W\|_2 \le 1$ are completely rigorous.
- **Family 1 (`COUNTEREXAMPLE.md` L57–108):**
  - Exact polynomial factorizations $t^4 + 4t^3 - 8t^2 + 3 = (t-1)^2(t^2 + 6t + 3) > 0$ (all $t \in (0,1)$) and $3t^4 + 6t^3 - 13t^2 + 4 = (t-1)(3t^3 + 9t^2 - 4t - 4) < 0$ (all $t \in [0.9, 1)$, covering all $\varepsilon \in (0, 0.01]$ since $t^2 \ge 0.9925 > 0.81$) establish $p \in (1/3, 1/2)$ cleanly.
  - Balanced ($\mathrm{tr}(f) = 0$), unitary, exact $P[\mathrm{accept}] = t^2(1 - p(1-t))^2 = u^2 = 1 - \varepsilon$.
  - All five non-closeness bounds (including the Hölder inequality $\frac{1}{4}\|A\|_1 \ge \frac{1}{2}\|A\|_{\mathrm{HS}}^2$ using $\|A\|_\infty \le 2$) and the $p = 1/4$ variant ($P[\mathrm{accept}] > 1 - \varepsilon$ by strict monotonicity in $p$) are exact.
  - Every fraction of the explicit $m = 4000$ rational witness ($u = 2997999/3005999$, $t = 3000001/3005999$, $\varepsilon = 48031984000/9036029988001$, $\delta = 36023988000/9036029988001$, $p = 3009004999/8997002999$) verified exact.
- **Family 2 (`COUNTEREXAMPLE.md` L112–121):** $U = (I - iZ)/\sqrt{2} = e^{-i\pi/4} S$, $f = U \otimes U = -i(S \otimes S)$ yields $P[\mathrm{accept}] = ((1+t)/2)^4 > t^2 = 1 - \delta > 1 - \varepsilon$ for all $\varepsilon \in (0, 1]$ (strictly beating an exact dictator) with $\max |\langle f, e^{i\phi} V\rangle|^2 = 1/2$ and $\min \|f - e^{i\phi} V\|_2^2 = 2(1 - 1/\sqrt{2}) \approx 0.5858 \gg 4\varepsilon$.
- **Family 3 (`COUNTEREXAMPLE.md` L123–130):** Weighted AM–GM gives $(1 - (1-t)/n)^{2n} > t^2 = 1 - \delta > 1 - \varepsilon$ for all $n \ge 2$ and $\varepsilon \in (0, 1]$, with $\max |\langle f, e^{i\phi} V\rangle|^2 = (1 - 1/n)^{n-1} \le 1/2$ ($\to e^{-1}$). The IVT remark at $p = 1$ ($(1 - \frac{3}{4}\varepsilon)^n < 1 - \varepsilon$ for all $n \ge 2, \varepsilon \in (0, 8/9)$) is also algebraically exact since $(1 - \frac{3}{4}\varepsilon)^2 - (1 - \varepsilon) = \frac{9}{16}\varepsilon(\varepsilon - \frac{8}{9}) < 0$.

---

## 3. Verification Runs & Independent Zero-Shared-Code Audit

### 3.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/montanaro-cjtcs2010.001-hastad-dictator-conj/verify.py
```
Result: exited with code `0` (`AST_CLEAN_OK`, `SANITY_BELL_EVAL_OK`, `FAMILY1_POLY_BOUNDS_OK`, `FAMILY1_EXACT_RATIONAL_OK m=2500,3000,4000,10000`, `FAMILY2_CLIFFORD_SS_OK`, `FAMILY3_PRODUCT_N_OK n=2..8`, `ALL_CHECKS_PASSED`). Zero floats, complex literals, `Fraction`, `Decimal`, or `/` / `//` operators.

### 3.2. Independent Computational-Basis Audit (`/tmp/independent_hastad_audit.py`)
Built the literal $16 \times 16$ single-site operator $M_\delta = \frac{1}{2}(T(\delta) + \sqrt{T(\delta)}\,\mathrm{swap}\,\sqrt{T(\delta)})$ and $256 \times 256$ observable $\mathrm{sw}_\delta = M_\delta \otimes M_\delta$ directly in the computational basis from Definition 6.8 (verifying Hermiticity and $0 \le M_\delta \le I$), evaluated $\langle f|\langle f|\mathrm{sw}_\delta|f\rangle|f\rangle$ directly without assuming Lemma 1's Bell-basis diagonalization, and computed exact maximum overlaps over all single-qubit unitaries $U_j \in U(2)$ via exact SVD of $\frac{1}{2}\mathrm{tr}_{-j}(f)$:
Command:
```
.venv/bin/python -B -W error -u /tmp/independent_hastad_audit.py
```
Result: exited with code `0`:
- `EXACT_RATIONAL_M4000_OK`: All `Fraction` values for $m = 4000$ match `TARGET.md` and `COUNTEREXAMPLE.md` identically.
- `LITERAL_256X256_BENCHMARKS_OK`: Literal $256 \times 256$ evaluation matches $1$ ($I$), $1-\delta$ ($X_1, Y_1, Z_1$), and $(1-\delta)^2$ ($Z_1 Z_2$) to $10^{-12}$.
- `LITERAL_256X256_FAMILY1_OK`: Exact $P[\mathrm{accept}] = 1 - \varepsilon$ at $m = 4000$ and $\varepsilon \in \{0.01, 0.005, 0.001, 10^{-4}\}$, with exact SVD $\min \|f - e^{i\phi} V\|_2^2 > 0.20 \gg 4\varepsilon$.
- `LITERAL_256X256_FAMILY2_OK`: Literal $S \otimes S$ achieves $((1+t)/2)^4 > 1 - \delta > 1 - \varepsilon$ for all tested $\varepsilon \in (0, 1]$, with exact SVD $\min \|f - e^{i\phi} V\|_2^2 = 0.5858 \gg 4\varepsilon$.
- `LITERAL_FAMILY3_N3_OK`: Literal $n = 3$ evaluation matches $(1 - (1-t)/3)^6 > 1 - \delta > 1 - \varepsilon$ with exact SVD $\max |\langle f, e^{i\phi} V\rangle|^2 = 4/9$.
- `BONUS_QBF_INVOLUTION_CHECK_OK`: Cross-checked the entangled involution $f = \sqrt{1-p}(Z \otimes I) + \sqrt{p}(X \otimes Z)$ ($f^2 = I$), confirming the swap test penalizes cross-qubit entanglement as described in §3 & §5.

---

## 4. Minor Non-Blocking Note

- `COUNTEREXAMPLE.md` L22 summarizes $\varepsilon$-closeness from Proposition 6.9 as $|\langle f, V\rangle|^2 \ge 1 - \varepsilon$; in `cj10-01-1.pdf`, Definition 6.1 (p. 11) formally defines $\varepsilon$-closeness as $\|f - g\|_2^2 \le 4\varepsilon$ (which follows from $|\langle f, V\rangle|^2 \ge 1 - \varepsilon$). Since all three counterexample families violate $\|f - e^{i\phi} V\|_2^2 \le 4\varepsilon$ by a factor exceeding $5\times$ (Family 1) and $14\times$ (Families 2–3), this is purely expositional and does not affect validity.
