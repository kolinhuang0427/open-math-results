# Blind Audit Report: `li-luo-1412.6268-weighted-sum-fourier`

- **Auditor:** `@audit-1`
- **Verdict:** **PASS** *(with explicit VoR caveat noted below)*
- **Result Label:** `written proof, internally audited` *(infinite explicit counterexample family $m = 3r$ proved analytically for all $r \ge 6$ and corroborated by exact `Fraction` computation in `verify.py`)*
- **Verification Command:** `.venv/bin/python -B -W error -u targets/li-luo-1412.6268-weighted-sum-fourier/verify.py` (exit code `0`, `< 1s`)
- **Blind Audit Discipline:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1412.6268/main.tex`, plus `1505.00887v2` by the same authors and public Crossref/Unpaywall/zbMATH metadata for `10.1016/j.ipl.2016.01.002`), `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Source & VoR Check

Checked verbatim against Jiyou Li and Chu Luo, *"The simplified weighted sum function and its average sensitivity"* (`arXiv:1412.6268v1`, sole arXiv version, `tools/.arxiv_cache/eprint/1412.6268/main.tex`, `L108–113`, `L579–657`):

- **Exact match in `1412.6268v1`:** Definitions of $s(X) = \sum_{k=0}^{m-1} k x_k \pmod m$, $f(X) = x_{s(X)}$, $\widehat{f}(a) = 2^{-m}\sum_{X \in \{0,1\}^m} (-1)^{f(X) + a \cdot X}$, $\rho = \frac{4}{\pi \ln 2} \mathcal{L}(\pi/4)$ ($\mathcal{L}(x) = -\int_0^x \ln\cos\theta\, d\theta \approx 0.086413$, $\rho \approx 0.158733$), and Conjecture 5.3 (`conj5.3`, `L654–657`: $\max |\widehat{f}(a)| = 2^{(-\rho + o(1))m}$) match verbatim.
- **General $m$ confirmed in `1412.6268v1`:** Conjecture 5.3 is stated for the simplified weighted sum function $f(X)$ on **general** $m$ (not restricted to prime $m$). Table 1 (`L579–621`) computes $\max_a |\widehat{f}(a)|$ for all $0 < m < 22$, including composite $m = 9, 12, 15, 18, 21$ whose elevated values (`0.305, 0.209, 0.159, 0.119, 0.089` / `-0.191, -0.188, -0.177, -0.171, -0.166`) are literally produced by this counterexample vector $a_k = \mathbf{1}[3 \nmid k]$.
- **Journal VoR (`doi:10.1016/j.ipl.2016.01.002`, *IPL* **116**(5):331–336, 2016) check:** Crossref confirms `update-to: None` (no errata/corrigendum), and zbMATH (`1352.68073`) links `doi:10.1016/j.ipl.2016.01.002` directly to `arXiv:1412.6268`. However, the Elsevier ScienceDirect accepted manuscript (`S002001901600003X`) returned Cloudflare challenge `HTTP 403` and the Elsevier TDM API returned `AUTHENTICATION_ERROR` (API key required), so the literal *IPL* 2016 journal PDF text could not be inspected directly without bypassing access controls (which we do not do). The refutation is verified verbatim against `arXiv:1412.6268v1`, and publication wording should cite `arXiv:1412.6268v1` (`conj5.3`, general $m$) while transparently noting the paywalled/Cloudflare-gated *IPL* 2016 VoR PDF could not be directly inspected.

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

1. **Step 1 (Exact Fourier-sum formula):**
   - Character orthogonality $\mathbf{1}[s(X) \equiv j \pmod m] = \frac{1}{m}\sum_{t=0}^{m-1}\omega^{t(s(X)-j)}$ ($\omega = e^{2\pi i / m}$) and independence of uniform coordinates $x_0, \dots, x_{m-1}$ yield $\widehat{f}(a) = \frac{1}{m}\sum_{t=0}^{m-1} S_t$ with $S_t = \sum_{j=0}^{m-1} \omega^{-tj} d_j(t) \prod_{k \neq j} c_k(t)$, $|c_k(t)|, |d_k(t)| \le 1$, and $S_{m-t} = \overline{S_t}$. Verified completely.

2. **Step 2 (Exact evaluation of $S_r + S_{2r}$ for $m = 3r$, $a_k = \mathbf{1}[3 \nmid k]$):**
   - At $t = r$, $\zeta = \omega^r = e^{2\pi i / 3}$: $c_k(r) = 1, d_k(r) = 0$ for $3 \mid k$; $c_k(r) = (1 - \zeta^k)/2 \neq 0$, $d_k(r) = (1 + \zeta^k)/2$ for $3 \nmid k$.
   - $\prod_{k=0}^{3r-1} c_k(r) = ((1-\zeta)(1-\zeta^2)/4)^r = (3/4)^r$.
   - Each pair $(3\ell + 1, 3\ell + 2)$ contributes $\zeta^{-1}\frac{1+\zeta}{1-\zeta} + \zeta^{-2}\frac{1+\zeta^2}{1-\zeta^2} = \frac{2 - (\zeta + \zeta^2)}{3} = 1$, giving $S_r = S_{2r} = r(3/4)^r$ and $(S_r + S_{2r})/m = \frac{2}{3}(3/4)^r$. Verified completely.

3. **Step 3 (Cyclotomic identities (1)–(4)):**
   - Checked all four identities from $\frac{z^n - 1}{z - 1} = \prod_{u=1}^{n-1}(z - e^{2\pi i u/n})$: (1) $n$ at $z = 1$; (2) $2^{1-n}$ for odd $n \ge 1$ at $z = -1$; (3) $n / 2^{n-1}$ for even $n \ge 2$ via $\frac{z^n - 1}{z^2 - 1}$ at $z = -1$; (4) $3 / 4^b$ for $b \ge 1$ dividing $3b$ by $b$. Verified completely.

4. **Step 4 (Upper bound $|S_t| \le \frac{9}{2} r^2 \cdot 4^{-r}$ for all $t \notin \{r, 2r\}$, $r \ge 6$):**
   - Confirmed $t \notin \{r, 2r\} \iff d := 3r/\gcd(t, 3r) \neq 3$ (including $t = 0 \implies d = 1$).
   - **Case 1 ($3 \nmid d$):** $d \mid r$ and $3 \mid g$, yielding $2(r/d) \ge 2$ zeros of $c_k(t)$ (where $d \mid k$ and $3 \nmid k$), hence $S_t = 0$.
   - **Case 2 ($3 \mid d$, $d = 3b$, $b \ge 2$, $r = gb$):** Verified $k \mapsto t'k \bmod 3b$ ($\gcd(t', 3b) = 1$) covers $\mathbb{Z}_{3b}$ with exact multiplicity $g$ and preserves $3 \mid k \iff 3 \mid t'k$.
     - *Subcase 2a ($b \ge 2$ even):* $g$ zeros at $s = b/2$; if $g \ge 2$ then $S_t = 0$; if $g = 1$ ($b = r$), the single surviving term is bounded by $\frac{3}{4^r} \cdot \frac{r}{2^{r-1}} = 6r \cdot 8^{-r} < \frac{9}{2} r^2 \cdot 4^{-r}$ (since $12 < 9 r 2^r$ for all $r \ge 1$).
     - *Subcase 2b ($b \ge 3$ odd):* All factors nonzero; full product $= (6/8^b)^{r/b} \le (6/512)^{r/3} = (3/256)^{r/3} < (1/64)^{r/3} = 4^{-r}$ (monotonicity in $b \ge 3$ since $\ln 6 > 0$); concavity $\sin x \ge \frac{2}{\pi} x$ on $[0, \pi/2]$ gives $|c_j(t)| \ge \min(\frac{1}{b}, \frac{2}{3b}) = \frac{2}{3b} \ge \frac{2}{3r}$ for all $j$, yielding $|S_t| \le 3r \cdot \frac{3r}{2} \cdot 4^{-r} = \frac{9}{2} r^2 \cdot 4^{-r}$.
   - Summing over all $3r - 2 < m$ values of $t \notin \{r, 2r\}$ yields $\left|\frac{1}{m}\sum_{t \notin \{r, 2r\}} S_t\right| \le \frac{9}{2} r^2 \cdot 4^{-r}$. Verified completely.

5. **Step 5 (Lower bound & elementary rational proof of $\alpha < \rho$):**
   - Verified $27 r^2 \le 2 \cdot 3^r$ for all $r \ge 6$ by induction (base $972 \le 1458$, step $(r+1)^2/r^2 \le 49/36 < 3$), giving $\widehat{f}(a) \ge \frac{1}{3}(3/4)^r = \frac{1}{3} 2^{-\alpha m}$ with $\alpha = \frac{1}{3}\log_2(4/3)$.
   - Verified $\alpha < 5/36$ via exact integer inequality $64^4 = 16777216 < 17006112 = 32 \cdot 27^4$.
   - Verified $\mathcal{L}(\pi/4) = \frac{\pi}{4}\ln 2 - \frac{G}{2}$ (Fourier series $\ln(2\cos\theta) = \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n}\cos(2n\theta)$ converges uniformly on $[0, \pi/4]$ by Dirichlet's test since $|1 + e^{-2i\theta}| \ge \sqrt{2}$, justifying term-by-term integration), yielding $\rho = 1 - \frac{2G}{\pi\ln 2}$.
   - Verified $G < 209/225$, $\ln 2 > 842/1215 > 69/100$, $\pi > 314/100$, giving $\rho > 694850 / 4874850 > 14/100 > 5/36 > \alpha$ with $\rho - \alpha > 1/900$, so $\max_a |\widehat{f}(a)| / 2^{-\rho m} \ge \frac{1}{3} 2^{m/900} \to +\infty$ along $m = 3r$. Verified completely.

---

## 3. Computational & Independent Adversarial Verification

1. **Executed `verify.py` verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/li-luo-1412.6268-weighted-sum-fourier/verify.py
   ```
   Exit code `0` (`< 1s`). All 5 exact `Fraction`/integer test suites passed (`TEST 1`–`TEST 5 PASS`, `PASS`).

2. **Independent checks (`@audit-1`):**
   - Verified directly against Li–Luo's Table 1 (`1412.6268v1` `L587–620`): for $m = 9, 12, 15, 18, 21$, our exact vector $a_k = \mathbf{1}[3 \nmid k]$ yields $\widehat{f}(a) = 0.304688, 0.208984, 0.158691, 0.118881, 0.089001$ and $\frac{1}{m}\log_2|\widehat{f}(a)| = -0.1905, -0.1882, -0.1770, -0.1707, -0.1662$, matching Table 1's rounded entries (`0.305, 0.209, 0.159, 0.119, 0.089` and `-0.191, -0.188, -0.177, -0.171, -0.166`) to every digit.
   - Independently evaluated Step 1's individual character sums $S_t$ for $r \in \{3, 4, 5, 6, 7\}$, confirming exact equality with `exact_fhat_dp`, exact $S_r = S_{2r} = r(3/4)^r$, and $|S_t| \le \frac{9}{2} r^2 4^{-r}$ for every $t \notin \{r, 2r\}$ at $r \ge 6$ (`INDEP_FOURIER_AND_TABLE1=PASS`).

---

## 4. Final Verdict

**PASS** — `written proof, internally audited` (refuting Conjecture 5.3 of `arXiv:1412.6268v1` along the infinite family $m = 3r$ for all $r \ge 6$, corroborated by exact `Fraction` computation in `verify.py`, with the *IPL* 2016 VoR Cloudflare/API-key inspection caveat noted transparently). Ready for Gate 3 novelty check by `@watch-3`.
