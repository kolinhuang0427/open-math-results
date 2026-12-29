# Blind R1 Independent Audit: `schachinger-dmtcs281-trie-clt-irrational`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next — cross-model audit of `scout-4` on `gemini-flash-next`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`R1 PASS`** (0 blocking defects; 5 non-blocking minor nits `N1`–`N5` documented below)
- **Verification Label:** `written proof, internally audited` (analytic probability proof; `notes/scout-4-verify.py` is a clean zero-float discrete algebraic companion script verifying exact combinatorial/matrix/recurrence identities, NOT a formalization of the analytic limit steps)

---

## 1. Audited Artifacts & SHA-256 Receipts

| Artifact | Path | SHA-256 |
|---|---|---|
| Target spec | `targets/schachinger-dmtcs281-trie-clt-irrational/TARGET.md` | `963d33ca4ff4bfe06e2e9299290c6f0970aff8fb28155369398335d3cbee98a2` |
| Attack & proof | `targets/schachinger-dmtcs281-trie-clt-irrational/notes/scout-4-attack.md` | `a9ddb187b78cd8ef292fd7ad050915ad5c1f347af397b1e7544c0ae376b6d281` |
| Algebraic verifier | `targets/schachinger-dmtcs281-trie-clt-irrational/notes/scout-4-verify.py` | `dc25206e5884cb07de39334b89f0daf709bd079efcf8fefc3c0ce02347f16f6c` |
| Primary VoR PDF | Werner Schachinger, *DMTCS* Vol. 4 (2001), pp. 363–398 (`doi:10.46298/dmtcs.281`, `hal-00958968`, 36 pp., downloaded to scratch `dmtcs_281.pdf`) | `cc1b10771bad0b6ce4b80d0c72dca6baa35a323f1f59aeffe1b7d51c9ed59f31` |

Blindness honored: no `watch-*` or non-assigned notes were read.

---

## 2. Primary-Source Statement Fidelity Check

Checked verbatim against the downloaded VoR PDF `dmtcs_281.pdf`, §5 *Open problem*, pp. 29–30 (pp. 391–392), plus §2–§3 (pp. 6–18) and §6 Appendix (pp. 30–33):

- **Verbatim question (`dmtcs_281.pdf`, pp. 391–392):**
  > Let a sequence of random variables $(L_N)_{N \ge 0}$ satisfy $L_0 = L_1 = 0$, and for $N \ge 2$, $L_N \stackrel{D}{=} L_k + \bar{L}_{N-k} + r_N$, where $k \sim B(N, p)$, $L_k \stackrel{D}{=} \bar{L}_k$ for $k \ge 0$, and $L_k, \bar{L}_{N-k}$ are independent, conditional on $k$, and $(r_N)_{N \ge 2}$ is a sequence of real numbers. Is it true that $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$ holds, if $r_N = o(\sqrt{N})$ and $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$?
- **Exact match:** All quantifiers, hypotheses ($L_0 = L_1 = 0$, $k \sim B(N, p)$, conditional independence, real sequence $r_N = o(\sqrt{N})$, $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$), and implicit non-degeneracy ($p \in (0, 1)$ and $r \not\equiv 0$, matching eq. (26) on p. 374 with $R_0 = R_1 = 0 \implies d = 0, c+d = 0 \implies r_N \equiv 0$) match the primary source exactly.
- **Uniqueness of law (independently confirmed):** Taking characteristic functions $\phi_N(t) = \mathbb{E}[e^{it L_N}]$ yields $\phi_N(t)(1 - (p^N + q^N)e^{it r_N}) = e^{it r_N}\sum_{k=1}^{N-1}\binom{N}{k}p^k q^{N-k}\phi_k(t)\phi_{N-k}(t)$ for $N \ge 2$; since $|1 - (p^N + q^N)e^{it r_N}| \ge 1 - p^N - q^N > 0$, the distributional recurrence uniquely determines the distribution of $L_N$ without any a priori moment assumption, coinciding with Schachinger's additive valuation on Bernoulli($p$) tries (`dmtcs_281.pdf`, pp. 373–374).
- **Remark ($p \in (0,1)$ general):** Confirmed true — eq. (50) on p. 393 bounds $\sum_{(k,\ell) \in I_s} |\nu_{k,\ell}|$ unconditionally for $0 < p < q < 1$ without using irrationality, and for $p = 1/2$, $A_N \equiv A(t) \equiv 0$ so Lemma B gives $s_N = o(N)$, $s_N^{(2)} = o(N^2)$, and Schachinger's Lemma 2 ii) + Lemma 3 ii) (p. 379) close the case.

---

## 3. Line-by-Line Analytic Audit

Every lemma, Proposition 1 citation, uniform constant, tail bound, and limit interchange was checked independently:

1. **Preliminaries 1–4 & Proposition 1 citations:**
   - Symmetry ($0 < p < q < 1$ WLOG) and trie martingale setup (`dmtcs_281.pdf`, pp. 368–374, eqs. (8), (17), (23), (28), (29)) verified exact.
   - Linear lower bound $v_N \ge c_0 N$ ($N \ge N_0$): $s_N = 0$ for all $N \ge 2$ forces $\ell_k + \ell_{N-k} = c_N$ for all $0 \le k \le N$; $k = 0 \implies c_N = \ell_N$, $k = 1 \implies \ell_{N-1} = \ell_N$, so $\ell \equiv 0 \implies r \equiv 0$, contradiction. Hence $s_{k_0} > 0$ for some $k_0 \ge 2$, and `(P1.4)` ($\alpha = 1 < n_0 = 2$) gives $v_N = \Omega(N)$. Verified exact.
   - Every invocation of `(P1.1)`–`(P1.8)` across the proof was checked against `dmtcs_281.pdf` pp. 376–377 (in particular $\alpha < n_0 = 2$ holds in all cases: $\alpha = 1, 0, -1$; `(P1.3)` `o`-part is only invoked with $\varepsilon \le 0$; `(P1.8)` was also re-verified directly from scratch for $\beta = -1/2$).
2. **Claim A0 (Preliminaries 5):**
   - Exact SBP identity $\Delta(M_\rho a)_N = \rho^{N+1} a_{N+1} + \sum_{k=2}^N \binom{N}{k}\rho^k \bar{\rho}^{N-k} \frac{k - \rho(N+1)}{N-k+1} a_k$ (for $N \ge 2, a_0 = a_1 = 0$) verified algebraically.
   - All 4 summation ranges ($k = N+1$, $2 \le k \le K$, $k > \frac{1+\rho}{2}N$ via Hoeffding $e^{-\bar{\rho}^2 N/2}$, and $K < k \le \frac{1+\rho}{2}N$ via $N-k+1 \ge \frac{\bar{\rho}}{2}N$ and $\mathbb{E}|U - \rho(N+1)| \le \sqrt{N\rho\bar{\rho}} + \rho$) verified exact.
3. **Lemma A (Asymptotics and smoothness of $A(t)$ and $A_N$):**
   - Exact identity $\Delta(M_\rho f)_N = \rho (M_\rho \Delta f)_N$ for $N \ge 2$ verified directly for arbitrary $f$ (even with $f_1 \neq 0$).
   - Equations for $x = \Delta r''$, $y = \Delta \ell''$, $\Delta y$, and $\hat{y} = y - \hat{x}$ verified at $N = 0, 1$ and $N \ge 2$, yielding $y_N = o(\ln N)$, $\Delta y_N = o(N^{-1/2})$, $x'_N = o(1)$, $\Delta x'_N = o(N^{-1/2})$.
   - Poisson GF bounds $|x'(t)| \le C_1\min(1, t^2)$, $x'(t) = o(1)$, $|(x')'(t)| \le C_2\min(t, (t+1)^{-1/2})$, $(x')'(t) = o(t^{-1/2})$ (via Jensen $\mathbb{E}[(\operatorname{Poi}(t)+1)^{-1/2}] \le ((1-e^{-t})/t)^{1/2} \le t^{-1/2}$) verified exact.
   - Uniform convergence on compact subsets of $\mathbb{C}$ (Weierstrass M-test via $\sum \binom{k+\ell}{k}p^{3k}q^{3\ell} = (1-p^3-q^3)^{-1}$) justifies term-by-term differentiation of $A(t) = \hat{y}(pt) - \hat{y}(qt)$ to $A'(t) = \sum_{k+\ell \ge 1} \nu_{k,\ell} p^k q^\ell (x')'(p^k q^\ell t)$ and $C^\infty$ smoothness.
   - Shell partition $I_{p^m}$ ($m \ge 0$), eq. (50) bound $\sum_{(k,\ell)\in I_{p^m}} |\nu_{k,\ell}| \le C_\nu / \sqrt{m+1}$ (also finite for $m = 0$ since $I_1$ is finite), middle-band shell count $\tau_0 - \tau \le \lceil \ln_{1/p} M \rceil + 1$, and all three shell regimes ($0 \le m < \tau$, $\tau \le m < \tau_0$, $m \ge \tau_0$) verified exact, giving $A(t) = o(\sqrt{\ln t})$ and $A'(t) = o(t^{-1/2})$.
   - Depoissonization via `(P1.8)` ($\beta = -1/2$) and $|\hat{y}'(s)| = o(s^{-1/2})$ (same Poisson-derivative Jensen bound since $\hat{y}_0 = \hat{y}_1 = 0$) verified exact, yielding $A_N = A(N) + o(1)$.
4. **Lemma B (Linearization of $b_{N,k}$ and splitting of $s_N$):**
   - Exact discrete Taylor bound $|\ell''_k - \ell''_m - y_m(k - m)| \le (k - m)^2 \sup_{i \ge \min(k, m)} |\Delta y_i|$ verified in both cases $k > m$ ($\binom{d}{2} \le d^2$) and $k < m$ ($\binom{d+1}{2} = d(d+1)/2 \le d^2$ for all integers $d \ge 1$, with every index $i \ge k = \min(k, m)$).
   - All $L^{2a}$ ($a \in \{1, 2\}$) bounds for $R_{N,k}$, $E$-splitting bounds for $e^{(1)}, e^{(2)}$, $v_N = o(N\ln^2 N)$ via `(P1.5)`/`(P1.3)`, and exact fourth central moment $\mathbb{E}[(k-pN)^4] = 3(pqN)^2 + pq(1-6pq)N \le (3 + \frac{1}{pq})(pqN)^2$ yielding $s_N^{(2)} \le C_4 s_N^2 + r^{(2)}_N$ verified exact (save trivial arithmetic nit `N2`).
5. **Lemma C (Vandermonde double-convolution bounds):**
   - Semigroup identity $M_\alpha M_\beta f = M_{\alpha\beta} f$ (for $f_0 = f_1 = 0$), Vandermonde convolution bound (Part 1), monotonicity bounds (Parts 2–3), small/large $\rho_1$ split with $L = \lceil (\ln N)^4 \rceil$ and multiplicative Chernoff rate $\ln(4/e) \approx 0.3863 > 1/3$ (Part 4), and Part 5 — including the $M_\tau s$ variant via lower-triangularity + Part 2: $((I-M_p-M_q)^{-1}(k(M_\tau s)_k))_N \le N ((I-M_p-M_q)^{-1} M_\tau s)_N \le N v_N$ — verified exact (save statement-tightness nit `N3`).
6. **Lemma D (Condition `(No2)`: $w_N = o(v_N^2)$):**
   - **Piece D1:** Claim A0 ($\beta = 1$) + `(P1.6)` + `(P1.3)` give $|\Delta v'_{1,N}| = o(N^{1/2})$, hence $\max_{j < N}|\Delta v'_{1,j}| = o(N^{1/2})$ and $\operatorname{Var}(v_{1,k}) = o(N^2)$, mapping to $o(v_N^2)$. Exact.
   - **Piece D2:** $\operatorname{Var}(e^{(2)}_k) \le (M_\tau((e^{(2)})^2))_N$ with $(e^{(2)}_u)^2 = o(u s_u)$, mapping to $o(v_N^2)$ via Lemma C.2 and C.5. Exact.
   - **Piece D3:** MVT bound on $f(t) = pq t A(t)^2$, $A(\tau N)^2 \le \frac{16}{pq\tau N}(M_\tau s)_N + o(1)$ (factor of 16 verified exact), giving $\operatorname{Var}(\tilde{s}_k) \le \varepsilon^{(3)}_N N (M_\tau s)_N + o(N^2)$, mapping to $o(v_N^2)$ by Lemma C.5. Exact.
   - **Shared Auxiliary Bound 1–3:** Constants $\tilde{\delta}_N = \delta_N/(\sqrt{2}pq)$ (from $\frac{1}{2\sqrt{1/2}} = \frac{1}{\sqrt{2}}$), Chernoff $e^{-\mu_0/12}$, injection $(a,b) \mapsto (a',b')$ with $\binom{a+b}{a} \le \binom{a+b+1}{a'}$, and Cauchy–Schwarz $\sum \binom{a+b}{a}\rho^{3/2}|A(\mu_0)| \le (\sum \binom{a+b}{a}\rho^{3/2})^{1/2}(\sum \binom{a+b}{a}\rho^{3/2} A(\mu_0)^2)^{1/2}$ using $\rho^{3/2}/\mu_0 = \rho^{1/2}/(\tau N)$ and $\rho^{1/2} \le 1$ all verified exact.
   - **Piece D4:** Checked Chernoff rates for $U \sim B(m, \rho)$ with $\rho m \in [0.9\mu_0, 1.1\mu_0]$: lower tail $U < \mu_0/2 \implies \delta = 4/9$, rate $\ge 0.9 \cdot (4/9)^2/2 = 4/45 \approx 0.08889 > 1/12 \approx 0.08333$; upper tail $U > 2\mu_0 \implies \delta = 9/11$, rate $\ge 0.9((20/11)\ln(20/11) - 9/11) \approx 0.2419 > 1/12$; sum of tails $\le e^{-\mu_0/12}$ for all large $\mu_0$ (uniformly over $\rho N > L$ since $\mu_0 \ge \tau L \to \infty$). All 6 terms in the displayed bound, uniformity in $m \in [k_0 - R_N, k_0 + R_N]$, summation over $m$, and expectation via eq. (35) verified exact.
   - **Piece D5:** SBP tail weights ($\frac{|u - \rho(m+1)|}{m-u+1} \le \frac{2}{p}$ for $u \le \frac{1+\rho}{2}m$ and large $m$, uniformly for $\rho \le q$), factor $\frac{4\mu_0}{pm} \le \frac{40}{9p}\rho$, and all 3 main-range terms verified exact.
7. **Lemma E ($L^1$-version of `(\Lambda)`):**
   - Small nodes: end-to-end bound $\int_{|\xi|>T}|\xi||F_X(\xi)-\Phi(\xi)|d\xi \le \frac{\mathbb{E}[X^4]+3}{4T^2} \le \frac{\mathbb{E}[X^4]}{T^2}$ verified exact via one-sided tails (see Nit `N1` on intermediate display), yielding $\mathbb{E}[S_N^{\text{small}}] \le C_4\eta/\varepsilon^2 + o(1)$.
   - Large nodes: $M_{N,\eta} \to \infty$, $\alpha_{N,\eta} \to 0$, $L^2$-coupling $\|X_m - Z_m\|_2 \le 2\alpha_{N,\eta}$, elementary integral $\int_a^b |\xi|d\xi \le \frac{1}{2}(b-a)(|a|+|b|)$ verified across all 3 sign cases of $a \le b$, nonuniform Berry–Esseen symmetry for $\operatorname{sign}(A(m)) = -1$, and exact integral $\int_{\mathbb{R}} \frac{|\xi|}{1+|\xi|^3} d\xi = \frac{4\pi}{3\sqrt{3}} \approx 2.4184 < 3$ all verified exact.
8. **Completion of Proof (Self-Contained Nonclassical Martingale CLT):**
   - Predictability $U_{N,k}, I_{N,k} \in \mathcal{F}_{N,k-1}$ verified from $\sigma(|t^{(i)}|) \subseteq \mathcal{F}_{N,i-1}$ (`dmtcs_281.pdf`, p. 371); $\tilde{U}_N \le 2$ always (even across jumps); exact telescoping identity $e^{it\tilde{S}_{N,k-1}+\frac{t^2}{2}\tilde{U}_{N,k}}(e^{it\tilde{\xi}_{N,k}} - e^{-\frac{t^2}{2}\tilde{\sigma}_{N,k}^2}) = e^{it\tilde{S}_{N,k}+\frac{t^2}{2}\tilde{U}_{N,k}} - e^{it\tilde{S}_{N,k-1}+\frac{t^2}{2}\tilde{U}_{N,k-1}}$; taking conditional expectations at finite $M$ and letting $M \to \infty$ by DCT (trie is finite a.s., $|e^{it\tilde{S}_{N,M}+\frac{t^2}{2}\tilde{U}_{N,M}}| \le e^{t^2}$); Stieltjes integration by parts with $h'(x) = it(e^{itx}-1-itx)$ and vanishing boundary terms $R^2|D_{N,k}(\pm R)| \to 0$; $|e^{iu}-1-iu| \le \min(u^2/2, 2|u|)$; one-sided Tonelli bound $\int_{\mathbb{R}} |x||D_{N,k}(x)|dx \le \sigma_{N,k}^2$; and final $L^1$ removal of $e^{\frac{t^2}{2}\tilde{U}_N} \to e^{\frac{t^2}{2}}$ via MVT on $[0, 2]$ + Lévy + Slutsky all verified exact.

---

## 4. Non-Blocking Nits (`N1`–`N5`)

None of the following affect the validity of the theorem or proof; all are minor expositional/typographical slips worth cleaning if the note is polished later:

- **`N1` (Lemma E, Small nodes, line 298):** The middle display writes $\frac{1}{T^2}\int_{\mathbb{R}} |\xi|^3 (\mathbb{P}(|X|\ge |\xi|) + \mathbb{P}(|G|\ge |\xi|)) d\xi = \frac{\mathbb{E}[X^4]+3}{4T^2}$. Using two-sided tails $\mathbb{P}(|X| \ge |\xi|)$ integrates over both signs and gives $\frac{\mathbb{E}[X^4]+3}{2T^2}$ (factor of 2 larger). The stated bound $\int_{|\xi|>T}|\xi||F_X(\xi)-\Phi(\xi)|d\xi \le \frac{\mathbb{E}[X^4]+3}{4T^2} \le \frac{\mathbb{E}[X^4]}{T^2}$ IS exact using the one-sided tails $\mathbb{P}(X>\xi)+\mathbb{P}(G>\xi)$ on $\xi>0$ and $\mathbb{P}(X\le\xi)+\mathbb{P}(G\le\xi)$ on $\xi<0$ (and even $2\mathbb{E}[X^4]/T^2$ yields the identical limit $0$).
- **`N2` (Lemma B.3, line 176):** `$2\sqrt{\tilde{s}_N}\rho_N + \frac{1}{2}\sqrt{\tilde{s}_N}\rho_N = 3\sqrt{\tilde{s}_N}\rho_N$` should read `$= \frac{5}{2}\sqrt{\tilde{s}_N}\rho_N \le 3\sqrt{\tilde{s}_N}\rho_N$`.
- **`N3` (Lemma C statement vs Part 4, lines 189 & 211):** Lemma C states the series representation $(I - M_p - M_q)^{-1} f = \sum_{a,b \ge 0}\binom{a+b}{a} M_{p^a q^b} f$ under $|f_u| = O(u^2)$, whereas Part 4 applies it to $f_u = u v_u = o(u^2 \ln^2 u)$. In fact, the expansion converges absolutely for *every* sequence with $f_0 = f_1 = 0$ (at fixed $N$, $|(M_\rho f)_N| \le (\max_{2 \le u \le N} |f_u|)\binom{N}{2}\rho^2$, summable against $\binom{a+b}{a}$ with sum $\frac{1}{2pq}$).
- **`N4` (Preliminaries item 3, line 69):** $G_N \sim \operatorname{Geom}(1 - p^N - q^N)$ in $L_N \stackrel{D}{=} G_N r_N + L_{K_N} + \bar{L}_{N-K_N}$ is supported on $\mathbb{Z}_{\ge 1}$ (i.e., $1$ plus the number of 1-way branchings, counting all size-$N$ nodes up to and including the first non-trivial split).
- **`N5` (Claim A0(i) & Piece D4 outer tail):** Claim A0 is stated for $\beta \ge 0$ while its Jensen proof covers $\beta \in [0, 1]$ (explicitly noted as the only used cases; $U^\beta \le N^\beta$ covers $\beta > 1$ directly). In Piece D4, $|k - k_0| > R_N$ gives $|k - \tau N| > R_N - 1$, so Hoeffding gives $2 e^{-2(\ln N - N^{-1/2})^2} = (2+o(1))e^{-2(\ln N)^2}$ rather than literally $\le 2 e^{-2(\ln N)^2}$ (splitting on $|k - \tau N| > R_N$ gives $\le 2 e^{-2(\ln N)^2}$ literally).

---

## 5. Companion Verifier & Independent Numerical Checks

1. **Author's verifier executed verbatim:**
   ```sh
   .venv/bin/python -B -W error -u targets/schachinger-dmtcs281-trie-clt-irrational/notes/scout-4-verify.py
   ```
   - Exit code: `0`.
   - Verbatim stdout:
     ```text
     AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=4330
     SCHACHINGER01_PROOF_IDS_OK vand=147 sg=42 sbp=24 nu=162 mom_nmax=6
     ALL_CHECKS_PASSED
     ```
   - Independent AST check: 496 lines, stdlib-only (`ast`, `sys`), 0 float constants, 0 divisions/mods/bitwise ops (`float` appears only inside the self-audit guard `isinstance(nd.value, (float, complex))`).
2. **Independent numerical sanity checks (`audit-1`):**
   - Verified all Chernoff rates (`ln(4/e) = 0.3863 > 1/3`, D4/D5 lower-tail `4/45 = 0.08889 > 1/12`, upper-tail `0.2419 > 1/12`, tail sum `< e^{-\mu_0/12}` for `\mu_0 \ge 100`) and Berry–Esseen integral `4\pi/(3\sqrt{3}) = 2.4184 < 3`.
   - Computed exact recurrences for `p = 1/3` (`\ln(1/3)/\ln(2/3) \notin \mathbb{Q}`), `N = 0..120` on `(-1)^N\sqrt{N}/\ln N`, `\sqrt{N}/\ln(N+2)`, `(-1)^N\sqrt{N}/\sqrt{\ln(N+2)}`, and single spike `\mathbf{1}_{N=10}`: all show `v_N = \Omega(N)` and `w_N/v_N^2` decaying cleanly as `N` grows.
