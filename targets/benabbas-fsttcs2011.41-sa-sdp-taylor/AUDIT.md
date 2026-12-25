# Adversarial Blind Audit — `benabbas-fsttcs2011.41-sa-sdp-taylor`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/benabbas-fsttcs2011.41-sa-sdp-taylor/`
- **Primary Source:** S. Benabbas, S. O. Chan, K. Georgiou, A. Magen, *Tight Gaps for Vertex Cover in the Sherali-Adams SDP Hierarchy*, *FSTTCS 2011*, *LIPIcs* Vol. 13, pp. 41–54 (`doi:10.4230/LIPIcs.FSTTCS.2011.41`)
- **Claimed Verdict:** `answered-yes` (proof of Conjecture 5.12, §5.3 p. 52)
- **Audit Verdict:** **`PASS`**

---

## 1. Primary-Source Verification

Downloaded and inspected the published *LIPIcs* PDF (`LIPIcs.FSTTCS.2011.41.pdf`, 14 pages, pp. 41–54; visually verified pp. 51–53 including §5.3).

- **Bibliographic metadata:** Exact match (authors, title, venue, *LIPIcs* Vol. 13, pp. 41–54, 2011, DOI `10.4230/LIPIcs.FSTTCS.2011.41`, Creative Commons ND license).
- **Verbatim problem statement (p. 52):**
  - *Lemma 5.10* defines $\kappa_\zeta(x) = \zeta + (1-\zeta)x$ and
    $$D_\zeta(x) := -(\arccos(\kappa_\zeta(x)))'\!\left(1 - \frac{2\rho^2}{1 + \kappa_\zeta(x)}\right)^{t/2}.$$
  - *Conjecture 5.12* states verbatim: *"Set $t$ be any even integer and $\rho^2 \in [\zeta, \zeta + \zeta^3]$. Then for sufficiently small $\zeta$, the function $D_\zeta(x)$ as it reads in Lemma 5.10 has Taylor expansion with nonnegative coefficients."*
  - *Theorem 5.13* (and Theorem 1.2 on p. 43) confirms the intended parameter domain: $t$ is a nonnegative even integer ($t = 2s$, $s \in \mathbb{N}_0$, parameterizing the level-$(t+2)$ Sherali–Adams SDP relaxation, with $t \in \mathbb{N}$ in Theorem 1.2 and $t = 4$ in Lemma 5.11; negative even $t$, e.g. $t = -2$, is outside the Sherali–Adams setting and gives $d_1 < 0$ for all $\zeta \in (0, 1)$).
  - *Remark* (p. 52) and §5.2 (p. 50) confirm $\zeta > 0$ and Taylor expansion at $x = 0$ (matching Lemma 5.2).
- **Quantifier check:** `PROOF.md` proves the strongest quantifier reading: for every $s \in \mathbb{N}_0$, there is an explicit $\zeta_0(s) > 0$ (independent of $\rho$ and $n$) such that for every $\zeta \in (0, \zeta_0(s))$, every $\rho^2 \in [\zeta, \zeta + \zeta^3]$, and every $n \ge 0$, $[x^n] D_\zeta(x) > 0$ (in particular $\ge 0$). (At $\zeta = 0$, $D_0(x) = (1-x^2)^{-1/2}$ also trivially has nonnegative Taylor coefficients.)

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

Every derivation, identity, sign, constant, Fubini/Tonelli justification, and edge case was checked independently from scratch.

### Step 1: Normalization and Binomial Expansion
- Since $\frac{d}{dx}\arccos(\kappa_\zeta(x)) = -\frac{1-\zeta}{\sqrt{1-\kappa_\zeta(x)^2}}$ and $1 - \kappa_\zeta(x)^2 = (1-\zeta)(1+\zeta)(1-x)(1+rx)$ with $r = \frac{1-\zeta}{1+\zeta}$, we get $-(\arccos(\kappa_\zeta(x)))' = \sqrt{r}(1-x)^{-1/2}(1+rx)^{-1/2}$. Verified.
- For $\zeta \in (0, \tfrac{1}{4})$: $r \in (\tfrac{3}{5}, 1)$, $\delta = 1 - r = \frac{2\zeta}{1+\zeta} \in (\tfrac{8}{5}\zeta, 2\zeta)$ (and $\delta < \tfrac{2}{5} < \tfrac{1}{2}$), $q = \sqrt{\delta/2} = \sqrt{\frac{\zeta}{1+\zeta}} \in (0, \tfrac{1}{\sqrt{5}}) \subset (0, \tfrac{1}{2})$, $q^2 \in (\tfrac{4}{5}\zeta, \zeta)$, $1 - q^2 = \frac{1}{1+\zeta} \in (\tfrac{4}{5}, 1)$. All verified.
- Writing $\rho^2 = \zeta + \alpha\zeta^3$ ($\alpha \in [0, 1]$) and $\eta = \frac{2(\rho^2-\zeta)}{1+\zeta} = \alpha\zeta^2\delta \in [0, \zeta^2\delta]$, the binomial expansion $D_\zeta(x) = \sqrt{r}(F_0^{(s)}(x) + E(x))$ and analyticity on $|x| < 1$ (since $r < 1$) are exact.

### Step 2: Lemma 1 (Exact Hermite–Gaussian Integral Representation)
- **Mehler's formula (1):** Self-contained derivation from $H_n(y) = \frac{(-2i)^n}{\sqrt{\pi}} e^{y^2} \int_{-\infty}^\infty t^n e^{-t^2+2iyt}\,dt$ is valid: $\frac{(-2i)^{2n}}{2^n n!} = \frac{(-2)^n}{n!}$, Tonelli bound $2|xts| \le |x|(t^2+s^2)$ with $1 - |x| > 0$, orthogonal change of variables $(u, v) = (\frac{t+s}{\sqrt{2}}, \frac{t-s}{\sqrt{2}})$ with Jacobian $1$, Gaussian integrals yield $\frac{1}{\sqrt{1-x^2}}\exp(\frac{2y^2 x}{1+x})$ (used in Lemma 1 strictly for real $x \in (-1, 1)$, so $\sqrt{1-x^2} > 0$ has no branch ambiguity). *(Non-blocking note: eq. (2) is true and harmless, though unused later.)*
- **Kummer cosine integral (4):** Term-by-term integration of $\cos(2v\sqrt{z})$ is justified by $\int_0^\infty v^{2k} e^{-v^2}\cosh(2v\sqrt{z})\,dv < \infty$; $(2j)! = 4^j(\tfrac{1}{2})_j j!$ and $M_{k+j}/M_k = (k+\tfrac{1}{2})_j$ yield ${}_1F_1(k+\tfrac{1}{2}; \tfrac{1}{2}; -z)$, and Kummer's first transformation ${}_1F_1(b-a; b; -z) = e^{-z}{}_1F_1(a; b; z)$ at $a = -k, b = \tfrac{1}{2}$ gives (4).
- **Double integral (3) and coefficient extraction:** For $x \in (-1, 1)$, $A = 1 + rx > 0$ and $A - \delta = r(1+x) > 0$. Fubini holds since $\int_0^\infty\int_0^\infty u^{-1/2}e^{-r(1+x)u}v^{2k}e^{-v^2}\,du\,dv < \infty$. Substitution $u = \tau^2$ gives $\frac{1}{\sqrt{r(1+x)}}\exp(-\frac{\delta v^2}{r(1+x)})$; algebraic split $-\frac{\delta v^2}{r(1+x)} = -\frac{\delta v^2}{r} + \frac{\delta v^2 x}{r(1+x)}$ and $1 + \delta/r = 1/r$ yield (3). Setting $w = v/\sqrt{r}$ (so $\delta v^2/r = 2q^2 w^2$) and applying (1) at $y = qw$, Tonelli/Fubini at $|x| \in [0, 1)$ justifies swapping sum and integral, giving
  $$a_n^{(k)}(\zeta) = \frac{\sqrt{\pi}\, r^k}{M_k} \int_0^\infty w^{2k} e^{-(1-q^2)w^2}\,\psi_n(qw)^2\,dw > 0$$
  for all $n, k \ge 0$ and $\zeta \in (0, 1)$. Completely airtight.

### Step 3: Lemmas 2–3 (Wallis and Sonin-Energy Bounds)
- **Lemma 2:** Inductive polynomial identities $(2m+1)^2(4m+5) - (2m+2)^2(4m+1) = 1 > 0$ and $(2m+1)^2(2m+3) - (2m+2)^2(2m+1) = -(2m+1) < 0$ verified directly.
- **Sonin energies:** Using $\psi_n'' + (2n+1-y^2)\psi_n = 0$, $F_n'(y) = -2y\psi_n(y)^2 \le 0$ for all $y \ge 0$ (in particular on $[0, \sqrt{2n+1})$, including $n = 0$), and $E_n'(y) = \frac{2y}{\omega_n(y)^4}\psi_n'(y)^2 \ge 0$ on $[0, \sqrt{2n+1})$.
- **Lemma 3(1):** Parity cases $n = 2m$ and $n = 2m+1$ checked carefully: $E_n(0) \ge \frac{1}{\sqrt{2\pi}\sqrt{n+1}} > \frac{1}{4\sqrt{n+1}}$ (even) and $E_n(0) \ge \frac{2}{3\sqrt{2\pi}\sqrt{n+1}} > \frac{1}{4\sqrt{n+1}}$ since $18\pi < 57 < 64$ (odd); $F_n(0) \le \frac{2}{\sqrt{\pi}}\sqrt{n+1}$ in both parities.
- **Lemma 3(2):** Follows directly from $(n+1)\psi_n(y)^2 \le F_n(y) \le F_n(0)$ on $[0, \sqrt{n}]$.
- **Lemma 3(3):** Integration by parts, triangle inequality on the two boundary terms, AM–GM bound $|\psi_n(y)\psi_n'(y)| \le \frac{F_n(0)}{2\sqrt{n+1}} = \frac{(2n+1)E_n(0)}{2\sqrt{n+1}}$ (contributing $2 \cdot \frac{(2n+1)E_n(0)}{2\sqrt{n+1}}$ in total, i.e. $\frac{1}{2\sqrt{n+1}}E_n(0)$ after dividing by $2(2n+1)$), and $\frac{n+1}{2(2n+1)} \ge \frac{1}{4}$ yield $\int_a^b \psi_n(y)^2\,dy \ge (\frac{b-a}{4} - \frac{1}{2\sqrt{n+1}})E_n(0) \ge \frac{b-a}{32\sqrt{n+1}}$ whenever $b-a \ge \frac{4}{\sqrt{n+1}}$. *(Vacuously satisfied for $1 \le n \le 15$, and invoked in Lemma 5 Case 1 only when $n+1 > 256$.)*

### Step 4: Lemmas 4–5 (Two-Sided Bounds on $a_n^{(k)}(\zeta)$)
- **Lemma 4:**
  - $n = 0$: $a_0^{(k)}(\zeta) = r^k \le 1 < 6 \le A_s$.
  - $n \ge 1$, $[0, w_0]$ ($w_0 = \sqrt{n}/q$): $(1-q^2)^{-k-1/2} < 2^{k+1}$, times $2/\sqrt{n+1}$ gives $\le 2^{k+2}/\sqrt{n+1}$.
  - $n \ge 1$, $[w_0, \infty)$: $1-q^2 > \frac{4}{5} > \frac{3}{4} = \frac{1}{4} + \frac{1}{2}$; parity of $\psi_n^2$ gives $\int_0^\infty \psi_n(qw)^2\,dw = \frac{1}{2q}$, which cancels the factor of $2$ in $\frac{\sqrt{\pi}}{M_k} = \frac{2}{(1/2)_k}$; $u e^{-u^2/2} < 1$ at $u = \sqrt{n}/q$ gives $e^{-n/(2q^2)}/q < 1/\sqrt{n} \le 2/\sqrt{n+1}$; and $\frac{\max(1, (4k/e)^k)}{(1/2)_k} \le (4(k+1))^k$ holds for all $k \ge 0$ (verified for $k = 0, 1, 2$ and $k \ge 3$ where $(1/2)_k \ge \frac{15}{8} > 1$, under the standard convention $0^0 = 1$ at $k=0$).
- **Lemma 5:**
  - $(\tfrac{1}{2})_s \le s!$ for all $s \ge 0$, so $\frac{\sqrt{\pi}\,r^s}{M_s} \ge \frac{2(3/5)^s}{s!} = c_{s,1}$, and $e^{-1} > \tfrac{1}{3}$.
  - **Case 1 ($n+1 \ge 64/q^2$):** $q < \tfrac{1}{2} \implies n+1 > 256 \implies \sqrt{n} \ge 16 > q$, and $b - a = q/2 \ge 4/\sqrt{n+1}$. Lemma 3(3) gives $\frac{c_{s,1}}{192 \cdot 4^s \sqrt{n+1}} \ge \frac{c_s}{\sqrt{n+1}}$.
  - **Case 2 ($n+1 < 64/q^2$):** On $w \in [\tfrac{1}{64}, \tfrac{1}{32}]$, $y = qw \le \frac{q}{32} < \frac{1}{4\sqrt{n+1}} \le \frac{1}{2\sqrt{2n+1}} < \sqrt{2n+1}$ for all $n \ge 0$ (including $n = 0$), so $F_n(t) \le F_n(0)$ and $\omega_n(t)^2 > 0$ on $[0, y]$.
    - *Subcase 2a (even $n$, incl. $n=0$):* MVT gives $|\psi_n(y)| \ge \frac{1}{2}|\psi_n(0)|$, yielding $\frac{c_{s,1}}{3072\cdot 64^{2s}\sqrt{n+1}}$; since $n+1 < \frac{64(1+\zeta)}{\zeta} < \frac{80}{\zeta}$, $3072 \times 80 = 245760 < 15728640$.
    - *Subcase 2b (odd $n \ge 1$):* Integrating $|\psi_n'(u) - \psi_n'(0)| \le \frac{1}{8}|\psi_n'(0)| \le \frac{1}{2}|\psi_n'(0)|$ from $0$ to $y$ gives $|\psi_n(y) - y\psi_n'(0)| \le \frac{1}{2}y|\psi_n'(0)| \implies |\psi_n(y)| \ge \frac{1}{2}y|\psi_n'(0)|$ (sign-independent). Constant check: $\frac{3 \cdot 64 \cdot 5 \cdot 65536}{4} = 240 \cdot 65536 = 15728640$. Exact.

### Step 5: Perturbation Bound and Conclusion
- $s = 0$ is handled cleanly up front via Lemma 1 ($E(x) = 0 \implies d_n > 0$ for all $\zeta \in (0, 1)$). *(Non-blocking note: `TARGET.md` line 26 summarizes $\zeta_0(s) = \min(\tfrac{1}{4}, \sqrt{c_s/(2C_s)})$ for all $s \ge 0$, which agrees at $s = 0$ under $0^0 = 1$, while `PROOF.md` cleanly branches $s = 0$ before defining $C_s$ for $s \ge 1$.)*
- For $s \ge 1$, $\zeta \in (0, \tfrac{1}{4})$:
  - $[x^j](1+rx)^{-m} = (-r)^j\binom{j+m-1}{m-1}$, $\binom{j+m-1}{m-1} \le (n+1)^{m-1}$, $\sum_{i=1}^L i^{-1/2} \le 2\sqrt{L}$.
  - **Range A ($n+1 \le 1/\delta$):** $S_{n,m} \le 4\zeta^{2m+1}\sqrt{n+1} \le 4\zeta^3\sqrt{n+1}$; summed over $m = 1..s$ gives $\le 4\cdot 2^s A_s \zeta^3\sqrt{n+1} \le C_s \zeta^3\sqrt{n+1}$ (since $8(4s)^s \ge 32 > 4$).
  - **Range B ($n+1 > 1/\delta$):** Split at $\lfloor n/2 \rfloor$. First half ($0 \le j \le \lfloor n/2 \rfloor$): $n-j+1 \ge (n+1)/2$, geometric series gives $\delta^{-m}$, yielding $\le \sqrt{2}\zeta^{2m}(n+1)^{-1/2} \le 2\zeta^2(n+1)^{-1/2}$. Second half ($\lfloor n/2 \rfloor < j \le n$): $\delta < \tfrac{1}{2} \implies n+1 > 2 \implies n \ge 2 \implies n/2 \ge \frac{1}{3}(n+1) > \frac{1}{4}(n+1)$, so $r^j \le e^{-\delta(n+1)/4}$; $\sup_{u \ge 0} u^m e^{-u/4} = (4m/e)^m \le (4s)^s$ yields $\le 2(4s)^s\zeta^2(n+1)^{-1/2}$; total $S_{n,m} \le 4(4s)^s\zeta^2(n+1)^{-1/2}$.
  - **Bridge between $1/\delta$ and $64/q^2$:** Since $\delta = 2q^2$, $1/\delta = 1/(2q^2) < 64/q^2$. On $1/\delta < n+1 < 64/q^2$, $(n+1)^{-1/2} < \delta(n+1)^{1/2} \le 2\zeta(n+1)^{1/2}$, multiplying $4(4s)^s\zeta^2$ by $2\zeta$ to give $8(4s)^s\zeta^3\sqrt{n+1}$, and summing $\sum_{m=1}^s\binom{s}{m} < 2^s$ gives $C_s = 8\cdot 2^s(4s)^s A_s$.
  - Choosing $\zeta_0(s) = \min(\tfrac{1}{4}, \sqrt{c_s/(2C_s)}) > 0$ forces $C_s\zeta^2 < \tfrac{1}{2}c_s$ and hence $|E_n| \le \tfrac{1}{2}a_n^{(s)}(\zeta)$ in both regimes, yielding $d_n \ge \frac{\sqrt{r}}{2}a_n^{(s)}(\zeta) > 0$ for all $n \ge 0$.

---

## 3. Verification Runs

### Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/benabbas-fsttcs2011.41-sa-sdp-taylor/verify.py` (exit 0):
```text
AST_SELF_AUDIT=PASS
MEHLER_IDENTITY=PASS degrees=19
LEMMA1_EXACT_MOMENTS=PASS checks=150
WALLIS_AND_CONSTANTS=PASS m_max=200
EXPLICIT_THRESHOLDS=PASS s_cases=5
STEP5_BINOMIAL_DECOMP=PASS s_cases=4
CONJ512_EXACT_POS=PASS coeffs=1296
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Audit Script (`/tmp/audit4_benabbas_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_benabbas_independent.py` (exit 0):
- **AST purity check** on `verify.py`: confirmed zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes.
- **Direct primary-source identity check:** verified $D_\zeta(x)^2(1-\kappa_\zeta(x)^2) = (1-\zeta)^2(1-\frac{2\rho^2}{1+\kappa_\zeta(x)})^{2s}$ directly via independent power-series inversion and ODE recurrence without pre-factoring, for $s \in \{0,1,2,3,5\}$, $\zeta \in \{\tfrac{1}{5}, \tfrac{1}{17}\}$, $\alpha \in \{0, \tfrac{1}{2}, 1\}$ up to degree 24.
- **Kummer transformation (4):** verified $e^z {}_1F_1(k+\tfrac{1}{2}; \tfrac{1}{2}; -z) = \sum_{j=0}^k \binom{k}{j}\frac{(-z)^j}{(1/2)_j}$ exactly up to degree 24 for $k = 0..8$.
- **Lemma 1 across wide $\zeta \in (0, 1)$:** independently computed $H_n$ via its explicit factorial expansion and verified exact rational equality with $a_n^{(k)}(\zeta)$ for $\zeta \in \{\tfrac{1}{1000}, \tfrac{1}{5}, \tfrac{4}{5}, \tfrac{9}{10}\}$, $k = 0..5$, $n = 0..15$.
- **Lemma 3 (Sonin energies and $\psi_n$ bounds):** numerically checked monotonicity of $F_n, E_n$, Lemma 3(1)–(2), and Simpson quadrature for Lemma 3(3) across $n \in \{0, 1, 2, 3, 4, 10, 25, 50, 100, 300\}$.
- **Lemma 4, Lemma 5, and Step 5 across all three regimes (exact rational):** at $\zeta = \tfrac{1}{5}$ ($1/\delta = 3$, $64/q^2 = 384$), verified exact squared-rational inequalities for Lemmas 4–5 and Step 5 for $s = 0..3$ and all $n = 0..420$ (spanning $n+1 \le 1/\delta$, $1/\delta < n+1 < 64/q^2$, and $n+1 \ge 64/q^2$).
- **Large-$s$ and necessity sanity checks:** verified positivity for $t = 20, 40$ at $\zeta = 10^{-3}$, $\alpha \in \{0, \tfrac{1}{2}, 1\}$ up to $n = 39$, and confirmed that removing "sufficiently small $\zeta$" fails (e.g. at $\zeta = \tfrac{2}{3}$, $\rho^2 = \zeta + \zeta^3$, $s = 1$, $d_0 = -\tfrac{7}{45}\sqrt{r} < 0$).

---

## 4. Verdict

**`PASS`** — The primary-source statement is reproduced verbatim with accurate domain and quantifiers, `PROOF.md` is complete, self-contained, and mathematically airtight across all regimes and edge cases, and both `verify.py` and independent zero-shared-code exact checks pass without issue. Ready for Gate 3 novelty/prior-art sweep.
