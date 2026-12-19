# Blind Audit Report: `mm-1507.04222-ring-popoa`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1507.04222v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1507.04222v1` (`ring_multicast.tex`, Akaki Mamageishvili & Matúš Mihalák, July 2015) and the published journal version (*Int. J. Game Theory* 47(4):1113–1133, 2018, `DOI:10.1007/s00182-017-0600-z`, ETH Zurich PDF):

1. **Exact Model (`ring_multicast.tex` L154–204):**
   - $n$-player multicast network design game on an $(n+1)$-edge ring with vertices $t, s_0, \dots, s_{n-1}$ and non-negative edge costs $a_0, \dots, a_n$ (`PROOF.md` uses strictly positive $a_i > 0$, strictly stronger).
   - Each player $j \in \{0, \dots, n-1\}$ chooses either $L_j = \{e_0, \dots, e_j\}$ or $R_j = \{e_{j+1}, \dots, e_n\}$ (`ring_multicast.tex` L193; `PROOF.md` L11 swaps the verbal CW/CCW glosses but defines the exact same edge sets $L_j, R_j$).
   - Rosenthal potential $\Phi(Q) = \sum_{i=0}^n a_i H_{n_i(Q)}$ (`ring_multicast.tex` L201) and $\mathrm{POPoA}(G) = \max_{P \in \arg\min \Phi} \mathrm{cost}(P) / \mathrm{cost}(O)$ (`ring_multicast.tex` L203). Because `PROOF.md` constructs a game with a unique social optimum $O = P_n$ and a unique global potential minimizer $P_\ell$, $\mathrm{POPoA}(G) = \mathrm{POPoS}(G) = \mathrm{cost}(P_\ell)/\mathrm{cost}(O)$.
2. **Exact Conjecture Statement (`ring_multicast.tex` L384–390; *IJGT* 2018 Conjecture 5.3):**
   - *"We leave it as an open problem to analyze the convergence of the POPoA of the above construction, and conjecture that it converges to two. **Conjecture 4.3.** There are games that have POPoA arbitrarily close to $2$."*
   - Combined with Theorem 4.1 (`ring_multicast.tex` L324–327, $\mathrm{POPoA} \le 2$), Theorem 1 of `PROOF.md` unconditionally settles Conjecture 4.3 / 5.3 and establishes $\sup_G \mathrm{POPoA}(G) = 2$.
   - Scope honesty: `TARGET.md` explicitly excludes Conjecture 5.2 (myopic SPoS $\le 4/3$) and the exact convergence rate of the Proposition 4.2 LP optimal weights.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| Intro (`L1–5`) | Problem statement, harmonic notation, $\gamma \in (1/2, 1)$ | **PASS.** Every global minimizer of the exact potential $\Phi$ is automatically a Nash equilibrium; only $\gamma < 1$ is used in the proof (`L57`). |
| §1 (`L9–19`) | Ring model, $\Phi(P_k) = \sum_{i=0}^n a_i H_{|k-i|}$, Lemma 1 (uncrossing) | **PASS.** Load counts for $P_k$ are exact ($k-i$ for $i < k$, $0$ for $i = k$, $i-k$ for $i > k$). Uncrossing $i < j$ ($R_i, L_j \to L_i, R_j$) changes loads by $0$ on $\{e_0,\dots,e_i\}$ and $\{e_{j+1},\dots,e_n\}$ and by $-2$ on $\{e_{i+1},\dots,e_j\} \neq \emptyset$, strictly lowering $\Phi$ since $a_e > 0$ and $H_r$ strictly increases. |
| §2 Lemma 2 (`L24–36`) | $g(x) = -\ln 4$ on $[0, 1]$ and $g(x) > -\ln 4$ for $x > 1$ | **PASS.** Elementary derivation of $J = \int_0^{\pi/2}\ln\sin u\,du = -\frac{\pi}{2}\ln 2$ (absolutely convergent), trigonometric identity $\frac{1}{2}|\cos\theta - \cos\phi| = \frac{1}{4}|1 - e^{i(\theta-\phi)}||1 - e^{i(\theta+\phi)}|$, and strict monotonicity for $x > 1$ are completely rigorous. *(Minor editorial note: `L30–31` writes "for every real $\alpha$" while omitting $-\alpha$ in the displayed $\ln|1 - e^{i\theta}|$.)* |
| §2 Lemma 3(1) (`L38–48`) | $a_i \le \frac{1}{\sqrt{M}}$ for all $i \in \{0, \dots, m\}$ | **PASS.** Monotonicity/symmetry of $\rho(t) = \frac{1}{\pi\sqrt{t(1-t)}}$ gives $\mu(I_i) \le \mu(I_0)$ for all $i$ (including $I_\ell$, since $\rho(t) \le \rho(\frac{1}{M})$ on $I_\ell$ and $\rho(s) \ge \rho(\frac{1}{M})$ on $I_0$), and concavity of $\sin$ on $[0, \pi/2]$ gives $\frac{2}{\pi}\arcsin(M^{-1/2}) \le M^{-1/2}$. *(Minor editorial note: `L48` writes $\mu(I_\ell) \le \mu(I_1) \le \mu(I_0)$ right after $\rho(t) \le \rho(1/M)$; $\mu(I_\ell) \le \mu(I_0)$ follows directly from $\rho(1/M)$, while $\mu(I_\ell) \le \mu(I_1)$ is also true — equality at $\ell=1$ and via $\rho(2/M)$ for $\ell \ge 2$.)* |
| §2 Lemma 3(2)–(3) (`L50–66`) | Eq. `(1)`, Eq. `(2)`, off-diagonal $\le \frac{6+2\ln M}{\sqrt{M}}$, diagonal $\le \frac{4}{\sqrt{M}}$ | **PASS.** Every inequality checked by hand: (a) $0 < H_r - \ln r - \gamma < \frac{1}{r}$; (b) exact identity `(2)`; (c) for $r = |k-i| \ge 1$, $|\ln\frac{r}{M|x_k - t|}| \le \frac{1}{r}$ (both sides checked via $\ln(1+u) \le u$); (d) splitting at $R = \lfloor \sqrt{M} \rfloor$ gives $\frac{4}{\sqrt{M}} H_R + \frac{2}{\sqrt{M}} \le \frac{6 + 2\ln M}{\sqrt{M}}$; (e) interior diagonal ($1 \le k \le m-1$): $\rho(t) \le \frac{\sqrt{2M}}{\pi}$ and $\int_{-1/2}^{1/2}(-\ln|u|)\,du = 1 + \ln 2$, with $\frac{\sqrt{2}(1+\ln 2)}{\pi} < 1$; (f) boundary diagonal ($k \in \{0, m\}$): $M \ge 3 \Rightarrow 1-t \ge 2/3 > 1/2$, splitting at $v = 1/4$ gives $< 2 + 2(\frac{3}{4}+\ln 2) < 6$ and $\frac{6\sqrt{2}}{\pi} < 3$; adding $\gamma a_k \le \frac{1}{\sqrt{M}}$ gives $\le \frac{4}{\sqrt{M}}$. Combining with Lemma 2 ($x_{m+1} = 1 + \frac{1}{2M} > 1$) yields both (2) and (3). |
| §3 Perturbation (`L74–82`) | Choice of $\ell$, $\tilde{a}_i$, Eq. `(3)` gap $\ge \frac{1}{(1+\delta_\ell)\sqrt{M}}$ | **PASS.** Existence of $\ell \ge 2$, normalization $\sum_{i=0}^m \tilde{a}_i = 1$, $\tilde{a}_\ell < \varepsilon/2 < 1/2$, $\tilde{a}_i < 1/4$ ($i \neq \ell$), and Eq. `(3)` all hold verbatim. *(Minor editorial note: `L80` states "Lemma 3(2)–(3) gives $f(k) - f(\ell) \ge -\frac{16 + 4\ln M}{\sqrt{M}} > -\frac{20 + 4\ln M}{\sqrt{M}}$"; from Lemma 3(2)–(3) as stated, $k = m+1$ yields $-16$ while $k \le m$ yields $-20$ — though $-16$ is in fact true from the tighter interior diagonal bound $\le 2/\sqrt{M}$ in `L59–60`. Eq. `(3)` at `L81` uses only the valid $-20$ bound.)* |
| §3 Full Ring & Optimum (`L84–90`) | Choice of $n$, $\tau$, $a_n$, unique optimum $O = P_n$, Eq. `(5)` | **PASS.** $a_n = 1 - c/H_n > 3/4 > \max(\tilde{a}_i, \tau) > 0$, so $O = P_n$ is the unique social optimum with $\mathrm{cost}(O) = 1 + (n-m-1)\tau < 1 + \frac{\eta}{10 n H_n} < 1 + \frac{\varepsilon}{8}$. *(Minor editorial note: `L90` writes $\frac{\eta}{1+\delta_\ell} \le \frac{1}{2}\cdot\frac{\varepsilon}{2}$ instead of $\eta < \frac{1}{2}\cdot\frac{\varepsilon}{2} = \frac{\varepsilon}{4}$ since $\eta$ already contains $(1+\delta_\ell)^{-1}$; even as written, $\delta_\ell < 1/2$ gives $\frac{\eta}{10 n H_n} < \frac{3\varepsilon}{80} < \frac{\varepsilon}{8}$.)* |
| §3 Potential Analysis (`L92–107`) | Cases 1–3, discrete concavity of $\Psi$, unique minimizer $P_\ell$, $\mathrm{POPoA}(G) > 2 - \varepsilon$ | **PASS.** $\tau$-edge contribution $\in [0, \frac{\eta}{10}]$; Case 1 ($k \le m+1$): $\Phi(P_\ell) - H_n \le -\frac{9\eta}{10}$ vs $\Phi(P_k) - H_n > \frac{\eta}{2}$ ($k \neq \ell$); Case 2 ($m+2 \le k \le n-1$): strict discrete concavity $\Psi(k+1) - 2\Psi(k) + \Psi(k-1) < 0$ for all $k \in \{m+2, \dots, n-2\}$ verified (both $k-i \ge 2$ and $n-k \ge 2$), with endpoints $\Psi(m+1) - H_n > \frac{\eta}{2} > 0$ and $\Psi(n-1) - H_n > -\frac{\eta}{2} + \frac{3}{4} > \frac{1}{2} > 0$; Case 3 ($k = n$): $\Phi(P_n) - H_n \ge -\frac{2m}{n} > -\frac{\eta}{2} > -\frac{9\eta}{10}$. Final ratio: $\mathrm{cost}(P_\ell)/\mathrm{cost}(O) > 1 + \frac{1 - 3\varepsilon/4}{1 + \varepsilon/8} > 2 - \varepsilon$ since $(1-\varepsilon)(1+\varepsilon/8) = 1 - \frac{7\varepsilon}{8} - \frac{\varepsilon^2}{8} < 1 - \frac{3\varepsilon}{4}$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_mm1507.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, using pure integer arithmetic and outward-rounded dyadic `Fraction` intervals at $2^{-80}$ precision for $\pi, \ln, \sqrt{\cdot}, \arcsin, \gamma$):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1:** Exhaustively verified uncrossing and $\Phi(P_k) = \sum_i a_i H_{|k-i|}$ across all $2^n$ strategy profiles for $n = 3, 4, 5, 6, 7$.
- **Lemma 3 & Eq. `(3)`:** Certified exact outward-rounded dyadic interval enclosures for $\ell \in \{1, 2, 3, 5, 10, 20, 50\}$ ($M = 3 \dots 101$), confirming $a_i > 0$, $a_i \le M^{-1/2}$, $a_\ell \le a_1 \le a_0$, Lemma 3(2)–(3), and Eq. `(3)` for all $k \in \{0, \dots, m+1\} \setminus \{\ell\}$.
- **Theorem 1:** Verified explicit valid $\ell$ and all `L76–L107` hypotheses for $\varepsilon \in \{1/2, 1/5, 1/10, 1/100\}$, plus an exhaustive certified full-ring game ($\ell = 4, M = 9, n = 600$) verifying strict discrete concavity of $\Psi$ and strict global minimality $\Phi(P_\ell) < \Phi(P_k)$ for **every** $k \in \{0, \dots, 600\} \setminus \{4\}$ (`POPoA = 15665/10000`).

---

## 4. Mechanical `verify.py` Run

After finishing our blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/mm-1507.04222-ring-popoa/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED`.
- **Implementation notes:** Uses zero float literals (all `/` operations act on exact `Fraction` objects); checks Lemma 1 ($n=3,4,5$), elementary constants and harmonic bounds, Lemma 3 & Theorem 1 gap ($\ell = 1, 2, 5, 10$), and a concrete finite ring ($n = 588$ at $\ell = 1$, exact $\mathrm{POPoA} > 16695/10000$). *(Minor note: `verify.py` L257 checks `f[k] - C_hi <= err_lo` rather than outward `f_hi[k] - C_lo <= err_lo`, which our independent script strictly verified.)*

---

## 5. Verdict & Non-Blocking Editorial Polish Notes

**Verdict: PASS.** The proof of Conjecture 4.3 / 5.3 ($\sup_G \mathrm{POPoA}(G) = 2$ for multicast network design games on rings) is mathematically complete, self-contained, elementary, and unconditionally valid. Optional minor editorial cleanups (none affecting validity): `L31` (`1 - e^{i(\theta-\alpha)}`), `L48` (justify $\mu(I_\ell) \le \mu(I_0)$ directly from $\rho(1/M)$), `L80` (`-20` directly from Lemma 3(2)–(3)), and `L90` (`\eta < \varepsilon/4`).
