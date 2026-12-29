# Attack & Proof Note: `schachinger-dmtcs281-trie-clt-irrational`

- **Agent:** `scout-4` (`gemini-flash-next`)
- **Date (UTC):** `2026-12-29`
- **Primary Source:** Werner Schachinger, *"Asymptotic normality of recursive algorithms via martingale difference arrays"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) Vol. 4 (2001), pp. 363–398 (`doi:10.46298/dmtcs.281`, `hal-00958968`), §5 Open problem, pp. 391–392 (local VoR PDF `dmtcs_281.pdf`, pp. 29–30).
- **Verdict:** **`READY-CANDIDATE`** — **YES**, proved affirmatively for all $p \in (0, 1)$ with $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$ (in fact, the proof holds for all $p \in (0, 1)$ and all non-zero $(r_N)_{N \ge 2}$ with $r_N = o(\sqrt{N})$).
- **Verification Label:** `written proof, internally audited` — analytic probability proof; `notes/scout-4-verify.py` checks exact zero-float discrete algebraic identities and denominator-cleared moment recurrences (NOT a formalization of the analytic limit steps).
- **Repo Integrity:** `TARGET.md` and root `verify.py` are untouched.

---

## 1. Gate 1 Refresh Receipt (`2026-12-29`)

- `tools/novelty_grep.py "dmtcs.281" "Schachinger" "hal-00958968"`: `0 lines across 0/1179 files`.
- `tools/isitsolved_watch.py query --no-fail "Schachinger" "dmtcs.281" "trie"`: `0` hits.
- Crossref (`10.46298/dmtcs.281`): `refby=1`, `upd=None`, `rel={'is-same-as': ['https://hal.science/hal-00958968v1']}`.
- OpenCitations v2 (`api.opencitations.net/index/v2/citations/doi:10.46298/dmtcs.281`): `2` citations — `10.1214/aoap/1075828056` (Neininger & Rüschendorf, *Ann. Appl. Probab.* 14(1), 2004, pp. 378–418) and `10.46298/dmtcs.498` (Hwang–Fuchs–Zacharovas, 2010, *Asymptotic variance of random symmetric digital search trees*).
- Semantic Scholar (`DOI:10.46298/dmtcs.281`): `citationCount = 14`, all 14 inspected (`offset=0`, `offset=10`): Jacquet–Szpankowski 2015 (×2), Fuchs–Lee 2015, Hwang–Fuchs–Zacharovas 2009 (×2), Park–Hwang–Nicodème–Szpankowski 2008 (×2), Neininger–Rüschendorf 2004, Fill–Kapur 2003, Neininger–Straub 2020 (*AofA 2020*, LIPIcs 159, 22:1–22:13), Neininger 2006 & 2004 theses, Rüschendorf–Neininger 2001, Oberwolfach report.
- `tools/arxiv_fetch.py query`: `0` hits for `Schachinger+martingale` and `binary trie+asymptotic normality+irrational`.
- `search_web`: checked Schachinger 2001, Neininger–Rüschendorf 2004 (*general transfer theorem via contraction method / Zolotarev metric*), and Neininger–Straub 2020 (*convergence rates via Zolotarev distances*) — no published resolution of Schachinger's `r_N = o(sqrt(N))`, $\ln p / \ln(1-p) \notin \mathbb{Q}$ open problem found.
- **Residuals (disclosed for Gate 2/3):** OpenAlex daily-budget HTTP 429 (`$0 remaining`); `gh` CLI absent; full-text bodies of Neininger–Rüschendorf (2004) and Neininger–Straub (2020) not read.

---

## 2. Verbatim Problem Statement & Prior-Note Correction

From `dmtcs_281.pdf`, pp. 29–30 (pp. 391–392):
> Let a sequence of random variables $(L_N)_{N \ge 0}$ satisfy $L_0 = L_1 = 0$, and for $N \ge 2$
> $$L_N \stackrel{D}{=} L_k + \bar{L}_{N-k} + r_N,$$
> where $k \sim B(N, p)$, $L_k \stackrel{D}{=} \bar{L}_k$ for $k \ge 0$, and $L_k, \bar{L}_{N-k}$ are independent, conditional on $k$, and $(r_N)_{N \ge 2}$ is a sequence of real numbers.
> **Is it true that $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$ holds, if $r_N = o(\sqrt{N})$ and $\frac{\ln p}{\ln(1-p)} \notin \mathbb{Q}$?**

Implicitly $p \in (0, 1)$ (required for $\ln p / \ln(1-p)$) and $(r_N)_{N \ge 2}$ is not identically $0$ (otherwise $L_N \equiv 0$ and $\operatorname{Var} L_N \equiv 0$, cf. eq. (26) on p. 12 with $r_0 = r_1 = 0 \implies d = 0, c + d = 0 \implies r_N \equiv 0$).

> **Correction to earlier note `notes/flash-second-look-scout-4.md`:** That note hypothesized that $v_N = \operatorname{Var} L_N = o(N)$ might occur for non-degenerate $r_N = o(\sqrt{N})$. This is false: as proved below (and cited in `dmtcs_281.pdf` p. 12 from `[32, Theorem 1]`), any $r \not\equiv 0$ with $r_0 = r_1 = 0$ satisfies $s_{k_0} > 0$ for some $k_0 \ge 2$ and $v_N = \Omega(N)$.

---

## 3. Why Previous Approaches Stalled & Proof Overview

Schachinger's Corollary 1 used Proposition 2 to prove $\Delta \ell''_{\lfloor pN \rfloor} - \Delta \ell''_{\lfloor qN \rfloor} = o(1)$, yielding $s_N = o(N)$ and Lyapunov's condition `(Li)`. When $\frac{\ln p}{\ln q} \notin \mathbb{Q}$, Proposition 2 is sharp at $x'_N = o(1/\sqrt{\ln N})$ (pp. 32–33), so for $r_N = o(\sqrt{N})$ the slope $A(N) := \Delta \ell''_{\lfloor pN \rfloor} - \Delta \ell''_{\lfloor qN \rfloor}$ can grow up to $o(\sqrt{\ln N})$, causing $s_N$ to reach $o(N \ln N)$ and breaking `(Li)`.

Instead, following the strategy Schachinger used for Example 3 ($r_N = (1 - p^\alpha - q^\alpha) N^\alpha$, pp. 26–29), we prove Shiryaev's nonclassical martingale CLT conditions `(No2)` and `(\Lambda)` (and also give a 7-line self-contained proof that `(No2)` + $L^1$-`(\Lambda)` implies asymptotic normality):
1. **Lemma A:** Decompose $\ell = r + r' + \ell''$. Even though $A(t) = \hat{y}(pt) - \hat{y}(qt)$ may grow as $o(\sqrt{\ln t})$, its derivative decays as $A'(t) = o(t^{-1/2})$ (because $p^{m/2}/\sqrt{m+1}$ is summable), and depoissonization yields $A_N := \Delta \ell''_{\lfloor pN \rfloor} - \Delta \ell''_{\lfloor qN \rfloor} = A(N) + o(1)$.
2. **Lemma B:** Linearize $b_{N,k} = A(N)(k - pN) + R_{N,k}$ with $\|R_{N,k}\|_{2a} = o(N^{1/2})$ ($a = 1, 2$), and split $s = \tilde{s} + e^{(1)} + e^{(2)}$ on $E := \{N \ge 2 : \sqrt{\tilde{s}_N} \ge 2\|R_{N,k}\|_2\}$, where $\tilde{s}_N = pq N A(N)^2 \mathbf{1}_{N \ge 2}$, $\tilde{s}_N \le 4 s_N$ on $E$, $|e^{(1)}_N| = o(N)$, and $(e^{(2)}_N)^2 = o(s_N N)$.
3. **Lemma C:** Prove the Vandermonde double-convolution bound to show $((I - M_p - M_q)^{-1}(k v_k))_N \le \frac{2}{p} N v_N + o(N^2)$, hence $(I - M_p - M_q)^{-1}(o(k s_k + k v_k + k^2)) = o(v_N^2)$.
4. **Lemma D (`(No2)`):** Split $v = \tilde{s} + \tilde{v}' + v_1 + e^{(2)} + v'_2$ and bound each of the 5 variance terms using exact difference / summation-by-parts identities, a $\rho^{1.1}\rho^{0.9}$ small-$\rho$ cutoff, and Cauchy–Schwarz against $V \sim B(N, \tau\rho)$, obtaining $w_N = o(v_N^2)$.
5. **Lemma E (`(\Lambda)`):** Split trie nodes into small ($s_m \le \eta v_N$, controlled by $s_m^{(2)} \le C_4 s_m^2 + o(m^2)$) and large ($s_m > \eta v_N$, controlled by $L^2$-coupling to $\mathrm{sign}(A(m))(k - pm)/\sqrt{pqm}$ plus nonuniform Berry–Esseen), then let $N \to \infty$ and $\eta \to 0^+$.

---

## 4. Complete Proof

**Theorem.** *Let $p \in (0, 1)$, $q := 1 - p$, with $\frac{\ln p}{\ln q} \notin \mathbb{Q}$. Let $(r_N)_{N \ge 2}$ be a real sequence not identically $0$ with $r_N = o(\sqrt{N})$, and set $r_0 = r_1 = 0$. Let $(L_N)_{N \ge 0}$ satisfy $L_0 = L_1 = 0$ and $L_N \stackrel{D}{=} L_k + \bar{L}_{N-k} + r_N$ for $N \ge 2$ ($k \sim B(N, p)$, $L_k \stackrel{D}{=} \bar{L}_k$, conditionally independent given $k$). Then $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$ as $N \to \infty$.*

*(Remark: The proof below holds for all $p \in (0, 1)$ with $p \neq 1/2$, regardless of whether $\ln p / \ln q$ is rational or irrational; for $p = 1/2$, $A(t) \equiv 0$, $R_{N,k} = b_{N,k}$, and Lemma B gives $s_N = o(N)$, so Schachinger's Lemma 2 ii) and Lemma 3 ii) yield the same conclusion for all non-zero $r_N = o(\sqrt{N})$.)*

### Preliminaries

1. **Symmetry:** Since $\ln p / \ln q \notin \mathbb{Q}$, we have $p \neq 1/2$. Replacing $k$ by $N - k$ exchanges $p$ and $q$ without altering the distribution of $L_N$, so assume WLOG $0 < p < q < 1$.
2. **Notation:** Set $n_0 := 2$, $\Delta a_k := a_{k+1} - a_k$, and $(M_\rho)_{N,k} := \mathbf{1}_{N \ge 2} \binom{N}{k} \rho^k (1 - \rho)^{N-k}$ for $\rho \in (0, 1]$. For a binary trie $t \in \mathcal{T}_N$ in the Bernoulli($p$) model (`dmtcs_281.pdf`, pp. 11–12), let $\ell_N := \mathbb{E} L_N$, $b_{N,k} := \ell_k + \ell_{N-k} - \mathbb{E}_{K \sim B(N,p)}[\ell_K + \ell_{N-K}]$, $s_N := \mathbf{1}_{N \ge 2} \mathbb{E}[b_{N,k}^2]$, $s_N^{(2)} := \mathbf{1}_{N \ge 2} \mathbb{E}[b_{N,k}^4]$, $v_N := \operatorname{Var} L_N$, $\sigma_N := \mathbf{1}_{N \ge 2} \operatorname{Var}(v_k + v_{N-k})$, and $w_N := \operatorname{Var} V_N$, where $V_N := \sum_i s_{|t^{(i)}|}$ is the predictable quadratic variation of the martingale difference array $\lambda_{N,i}$ with $\sum_{i=1}^\infty \lambda_{N,i} = L_N - \ell_N$ (Lemma 1, p. 9). As in eq. (23) and (28),
   $$(I - M_p - M_q)\ell = r, \qquad (I - M_p - M_q)v = s, \qquad (I - M_p - M_q)w = \sigma.$$
   Notice that for $N \ge 2$, the matrix equation $(I - a M_p - b M_q) y = x$ ($a, b > 0$) has unique real root $\alpha$ of $f(s) = 1 - a p^s - b q^s = 0$; in particular $(a, b) = (1, 1) \implies \alpha = 1$, $(a, b) = (p, q) \implies \alpha = 0$, and $(a, b) = (p^2, q^2) \implies \alpha = -1$.
3. **Finiteness of moments & finiteness of tries:** Since $(p^2 + q^2)^h \to 0$, every pair of i.i.d. keys diverges at a finite depth a.s., so a random trie of size $N$ has finitely many nodes a.s. Conditioning on the number $G_N \sim \operatorname{Geom}(1 - p^N - q^N)$ of 1-way branchings before the first non-trivial split $K_N \in \{1, \dots, N-1\}$ gives $L_N \stackrel{D}{=} G_N r_N + L_{K_N} + \bar{L}_{N - K_N}$. Since $G_N$ has finite moments of all orders, strong induction on $N$ shows $\mathbb{E}[|L_N|^4] < \infty$ for all $N \ge 0$, so $\ell_N, s_N, v_N, \sigma_N, w_N, s_N^{(2)}$ are all finite for every $N \ge 0$. (In a trie, $L_2 \stackrel{D}{=} G_2 r_2$ has $s_2 > 0$ when $r_2 \neq 0$, unlike a BST.)
4. **Linear lower bound on $v_N$:** If $s_N = 0$ for all $N \ge 2$, then $\binom{N}{k} p^k q^{N-k} > 0$ for all $0 \le k \le N$ forces $\ell_k + \ell_{N-k} = c_N$ independent of $k$. Taking $k = 0$ (with $\ell_0 = 0$) gives $c_N = \ell_N$, and taking $k = 1$ (with $\ell_1 = 0$) gives $\ell_{N-1} = \ell_N$ for all $N \ge 2$, hence $\ell_N = 0$ for all $N \ge 0$ and $r_N = 0$ for all $N \ge 2$, contradicting $r \not\equiv 0$. Thus $s_{k_0} > 0$ for some $k_0 \ge 2$. By `(P1.4)` (with $\alpha = 1$), there exist $c_0 > 0$ and $N_0 \ge k_0$ such that
   $$v_N \ge c_0 N \qquad \text{for all } N \ge N_0$$
   (in fact $v_N > 0$ for all $N \ge k_0$ by induction, as $v_N \ge \binom{N}{k_0} p^{k_0} q^{N-k_0} v_{k_0} > 0$).
5. **Claim A0 (elementary $o$-part of `(P1.7)` for $m = 0, 1$):** Let $\beta \ge 0$, $\rho \in (0, 1)$, $\bar{\rho} := 1 - \rho$, and let $a = (a_k)_{k \ge 0}$ satisfy $a_0 = a_1 = 0$ and $a_k = o(k^\beta)$ as $k \to \infty$. Then:
   - (i) $(M_\rho a)_N = o(N^\beta)$;
   - (ii) $\Delta (M_\rho a)_N = o(N^{\beta - 1/2})$.
   
   *Proof.* Fix $\epsilon > 0$; choose $K \ge 2$ with $|a_k| \le \epsilon k^\beta$ for $k > K$, and put $B := \max_{k \le K} |a_k|$ and $U \sim B(N, \rho)$.
   For (i), Jensen's inequality (for $\beta \in [0, 1]$, the only cases used: $\beta \in \{0, 1/2, 1\}$) gives
   $$|(M_\rho a)_N| \le B \mathbb{P}(U \le K) + \epsilon \mathbb{E}[U^\beta] \le B e^{-\Omega(N)} + \epsilon (\rho N)^\beta,$$
   so $\limsup_{N \to \infty} N^{-\beta} |(M_\rho a)_N| \le \epsilon \rho^\beta$.
   For (ii), for $N \ge 2$, the exact summation-by-parts identity (`check_sbp` in `scout-4-verify.py`) is
   $$\Delta (M_\rho a)_N = \rho^{N+1} a_{N+1} + \sum_{k=2}^N \binom{N}{k} \rho^k \bar{\rho}^{N-k} \frac{k - \rho(N+1)}{N - k + 1} a_k,$$
   since $\binom{N}{k-1}\bar{\rho} - \binom{N}{k}\rho = \binom{N}{k} \frac{k - \rho(N+1)}{N-k+1}$ for $1 \le k \le N$ and $a_0 = a_1 = 0$.
   - The $k = N + 1$ term is $o(\rho^{N+1} N^\beta) = o(N^{\beta - 1/2})$.
   - For $2 \le k \le K$: $\frac{|k - \rho(N+1)|}{N-k+1} \le N + 1$, $|a_k| \le B$, and $\mathbb{P}(U \le K) = e^{-\Omega(N)}$, contributing $o(N^{\beta - 1/2})$.
   - For $k > \frac{1+\rho}{2} N$: $\frac{|k - \rho(N+1)|}{N-k+1} \le N + 1$, $|a_k| = o(N^\beta)$, and Hoeffding's inequality gives $\mathbb{P}(U > \frac{1+\rho}{2} N) \le e^{-\bar{\rho}^2 N / 2}$, contributing $o(N^{\beta - 1/2})$.
   - For $K < k \le \frac{1+\rho}{2} N$: $N - k + 1 \ge \frac{\bar{\rho}}{2} N$ and $|a_k| \le \epsilon N^\beta$, so this part is bounded by
     $$\frac{2 \epsilon N^\beta}{\bar{\rho} N} \mathbb{E}\bigl[|U - \rho(N+1)|\bigr] \le \frac{2 \epsilon}{\bar{\rho}} N^{\beta - 1} \bigl(\sqrt{N\rho\bar{\rho}} + \rho\bigr) = O(\epsilon N^{\beta - 1/2}).$$
   Since $\epsilon > 0$ is arbitrary, $\Delta(M_\rho a)_N = o(N^{\beta - 1/2})$. $\square$

---

### Lemma A (Asymptotics and smoothness of $A(t)$ and $A_N$)

Define $r' := (M_p + M_q) r$, $r'' := (M_p + M_q) r'$, and $\ell'' := \ell - r - r'$. By `(P1.2)` applied twice, $(I - M_p - M_q)\ell'' = r''$, and $r'_0 = r'_1 = r''_0 = r''_1 = \ell''_0 = \ell''_1 = 0$. Put $y := \Delta \ell''$ and $A_N := y_{\lfloor pN \rfloor} - y_{\lfloor qN \rfloor}$. Then:
1. $r'_N = o(N^{1/2})$, $\Delta r'_N = o(1)$, $y_N = o(\ln N)$, and $\Delta y_N = \Delta^2 \ell''_N = o(N^{-1/2})$.
2. There exists a $C^\infty$ function $A : [0, \infty) \to \mathbb{R}$ and a constant $C_A > 0$ such that
   $$|A(t)| \le C_A \min\bigl(t^2, \sqrt{\ln(t+2)}\bigr), \quad |A'(t)| \le C_A \min\bigl(t, (t+1)^{-1/2}\bigr) \quad (t > 0),$$
   with $A(t) = o(\sqrt{\ln t})$ and $A'(t) = o(t^{-1/2})$ as $t \to \infty$, and
   $$A_N = A(N) + o(1) \qquad (N \to \infty).$$

*Proof.*
1. Claim A0 ($\beta = 1/2$) applied to $r$ gives $r'_N = o(N^{1/2})$ and $\Delta r'_N = o(1)$. For $N \ge 2$, the exact identity $\Delta(M_\rho f)_N = \rho (M_\rho \Delta f)_N$ (from `(P1.6)` and verified in `check_sbp` of `scout-4-verify.py`) yields
   $$x_N := \Delta r''_N = (p M_p \Delta r' + q M_q \Delta r')_N \qquad (N \ge 2).$$
   Splitting $\Delta r' = (\Delta r'_1) e_1 + \tilde{a}$ (where $(e_1)_k = \mathbf{1}_{k=1}$ and $\tilde{a}_0 = \tilde{a}_1 = 0$, $\tilde{a}_k = o(1)$), note that $(M_\rho e_1)_N = N \rho (1 - \rho)^{N-1} = O(N q^N)$ and $\Delta(M_\rho e_1)_N = O(N q^N)$. Applying Claim A0 ($\beta = 0$) to $\tilde{a}$ gives $x_N = o(1)$ and $\Delta x_N = o(N^{-1/2})$ as $N \to \infty$.

   Similarly, since $\Delta(M_\rho \ell'')_N = \rho (M_\rho y)_N$ for $N \ge 2$, the sequence $y = \Delta \ell''$ satisfies
   $$(I - p M_p - q M_q) y = \hat{x},$$
   where $\hat{x}_0 := 0$, $\hat{x}_1 := y_1 = \ell''_2$, and $\hat{x}_N := x_N = \Delta r''_N$ for $N \ge 2$. (At $N = 0$, $y_0 = \ell''_1 - \ell''_0 = 0 = \hat{x}_0$; at $N = 1$, rows $1$ of $M_p, M_q$ vanish so $y_1 = \hat{x}_1$; for $N \ge 2$, it matches $\Delta((I - M_p - M_q)\ell'')_N = \Delta r''_N$.) Note $\hat{x}_N = o(1)$ and $\Delta \hat{x}_N = o(N^{-1/2})$.
   - From `(P1.3)` (`o`-part, $\alpha = 0, \varepsilon = 0$), $y_N = o(\ln N)$.
   - Applying $\Delta$ again for $N \ge 2$ gives $(I - p^2 M_p - q^2 M_q)\Delta y = \Delta \hat{x} + z$ with $z_N = 0$ for $N \ge 2$. By `(P1.3)` (`o`-part, $\alpha = -1, \varepsilon = -1/2 < 0$), $\Delta y_N = o(N^{-1/2})$.

2. By `(P1.2)` applied to $(I - p M_p - q M_q) y = \hat{x}$, write $y = \hat{x} + \hat{y}$, where $\hat{y}_0 = \hat{y}_1 = 0$ and
   $$(I - p M_p - q M_q)\hat{y} = x' := (p M_p + q M_q)\hat{x}.$$
   Clearly $x'_0 = x'_1 = 0$. Splitting $\hat{x} = \hat{x}_1 e_1 + \tilde{x}$ (with $\tilde{x}_0 = \tilde{x}_1 = 0$, $\tilde{x}_N = o(1)$, $\Delta \tilde{x}_N = o(N^{-1/2})$) and applying Claim A0 ($\beta = 0$) to $\tilde{x}$ plus $O(N q^N)$ for $\hat{x}_1 e_1$, we get $x'_N = o(1)$ and $\Delta x'_N = o(N^{-1/2})$ as $N \to \infty$.

   Let $x'(t) := e^{-t} \sum_{k \ge 2} x'_k \frac{t^k}{k!}$ and $\hat{y}(t) := e^{-t} \sum_{k \ge 2} \hat{y}_k \frac{t^k}{k!}$ be their Poisson generating functions (both entire, since $x'_k = o(1)$ and $\hat{y}_k = y_k - \hat{x}_k = o(\ln k)$). We record:
   - $|x'(t)| \le C_1 \min(1, t^2)$ for all $t \ge 0$, and $x'(t) = o(1)$ as $t \to \infty$ (since for $|x'_k| \le \epsilon$ when $k > K$, $|x'(t)| \le \epsilon + O_K(e^{-t/2})$).
   - $(x')'(t) = e^{-t} \sum_{k \ge 1} (\Delta x'_k) \frac{t^k}{k!}$ (as $\Delta x'_0 = 0$), so $|(x')'(t)| \le C_2 \min(t, (t+1)^{-1/2})$ for all $t \ge 0$, and $(x')'(t) = o(t^{-1/2})$ as $t \to \infty$: for any $\epsilon > 0$, choosing $K$ so $|\Delta x'_k| \le \epsilon (k+1)^{-1/2}$ for $k > K$, Jensen gives
     $$\mathbb{E}\bigl[(\operatorname{Poi}(t) + 1)^{-1/2}\bigr] \le \bigl(\mathbb{E}[(\operatorname{Poi}(t)+1)^{-1}]\bigr)^{1/2} = \left(\frac{1 - e^{-t}}{t}\right)^{1/2} \le t^{-1/2},$$
     so $|(x')'(t)| \le O_K(e^{-t/2}) + \epsilon t^{-1/2}$.

   By `(P1.8)` (second sentence, as $\hat{y}_0 = \hat{y}_1 = 0$), $\hat{y}(t) - p \hat{y}(pt) - q \hat{y}(qt) = x'(t)$ for all $t \in \mathbb{C}$ (eq. (47)). Since $x'(t) = O(t^2)$ as $t \to 0$ and $\sum_{k,\ell \ge 0} \binom{k+\ell}{k} p^{3k} q^{3\ell} = (1 - p^3 - q^3)^{-1} < \infty$, the unique entire solution is $\hat{y}(t) = \sum_{k,\ell \ge 0} \binom{k+\ell}{k} p^k q^\ell x'(p^k q^\ell t)$, converging absolutely and uniformly on compact subsets of $\mathbb{C}$ (`dmtcs_281.pdf`, p. 30). Define
   $$A(t) := \hat{y}(pt) - \hat{y}(qt) = \sum_{k+\ell \ge 1} \nu_{k,\ell} x'(p^k q^\ell t), \qquad A'(t) = \sum_{k+\ell \ge 1} \nu_{k,\ell} p^k q^\ell (x')'(p^k q^\ell t),$$
   where $\nu_{k,\ell} = \binom{k+\ell-1}{\ell} p^{k-1} q^\ell - \binom{k+\ell-1}{k} p^k q^{\ell-1} = \binom{k+\ell}{k} p^k q^\ell \frac{qk - p\ell}{pq(k+\ell)}$ (eq. (49); verified in `check_nu_identity` of `scout-4-verify.py`).

   Since $0 < p < q < 1$, the dyadic-like shells $I_{p^m} := \{(k,\ell) \in \mathbb{N}^2 : k+\ell \ge 1,\, p^{m+1} < p^k q^\ell \le p^m\}$ ($m = 0, 1, 2, \dots$) partition $\{(k,\ell) \in \mathbb{N}^2 : k+\ell \ge 1\}$. By eq. (50) (p. 31), there is $C_\nu > 0$ such that
   $$\sum_{(k,\ell) \in I_{p^m}} |\nu_{k,\ell}| \le \frac{C_\nu}{\sqrt{m+1}} \qquad \text{for all } m \ge 0.$$
   For $0 < t \le 1$, $p^k q^\ell t \le p^m t \le p^m$, giving $|A(t)| \le C_1 C_\nu t^2 \sum_{m \ge 0} p^{2m}/\sqrt{m+1} = O(t^2)$ and $|A'(t)| \le C_2 C_\nu t \sum_{m \ge 0} p^{2m}/\sqrt{m+1} = O(t)$.
   For $t \to \infty$, fix $\epsilon > 0$, choose $M \ge 1$ so $|x'(s)| \le \epsilon$ and $|(x')'(s)| \le \epsilon s^{-1/2}$ for all $s \ge M$. For $t > M$, set $\tau := \lfloor \ln_{1/p}(t/M) \rfloor \ge 0$ and $\tau_0 := \lceil \ln_{1/p} t \rceil$. Then for $(k,\ell) \in I_{p^m}$:
   - $0 \le m \le \tau - 1$: $p^k q^\ell t > p^{m+1} t \ge p^\tau t \ge M$, so
     - in $A(t)$: $\sum_{m=0}^{\tau-1} \frac{C_\nu \epsilon}{\sqrt{m+1}} \le 2 C_\nu \epsilon \sqrt{\tau} \le \frac{2 C_\nu \epsilon}{\sqrt{\ln(1/p)}} \sqrt{\ln t}$;
     - in $A'(t)$: $p^k q^\ell |(x')'(p^k q^\ell t)| \le \epsilon (p^k q^\ell)^{1/2} t^{-1/2} \le \epsilon p^{m/2} t^{-1/2}$, summing to $\le \frac{C_\nu \epsilon}{1 - p^{1/2}} t^{-1/2}$.
   - $\tau \le m < \tau_0$: there are at most $\lceil \ln_{1/p} M \rceil + 1$ shells, and $p^k q^\ell t \le p^\tau t < M/p$ (so $p^k q^\ell < M/(pt)$), contributing $O_M((\ln t)^{-1/2})$ to $A(t)$ and $O_M(t^{-1}(\ln t)^{-1/2}) = o(t^{-1/2})$ to $A'(t)$.
   - $m \ge \tau_0$: $p^k q^\ell t \le p^{m - \tau_0} \le 1$, so $|x'(p^k q^\ell t)| \le C_1 p^{2(m-\tau_0)}$ and $p^k q^\ell |(x')'(p^k q^\ell t)| \le C_2 t^{-1} (p^m t)^2 \le C_2 t^{-1} p^{2(m-\tau_0)}$, contributing $O((\ln t)^{-1/2})$ to $A(t)$ and $O(t^{-1}(\ln t)^{-1/2}) = o(t^{-1/2})$ to $A'(t)$.

   Since $\epsilon > 0$ is arbitrary, $A(t) = o(\sqrt{\ln t})$ and $A'(t) = o(t^{-1/2})$ as $t \to \infty$, and combining with the $t \le 1$ and compact $[1, M_0]$ bounds gives the claimed uniform constant $C_A$.

   Finally, $\Delta \hat{y}_N = \Delta y_N - \Delta \hat{x}_N = o(N^{-1/2})$, so `(P1.8)` ($\beta = -1/2$) gives $\hat{y}_m = \hat{y}(m) + o(1)$ as $m \to \infty$, and the same Poisson-derivative argument gives $|\hat{y}'(s)| = o(s^{-1/2})$, hence $|\hat{y}(\lfloor pN \rfloor) - \hat{y}(pN)| \le \sup_{s \in [pN-1, pN]} |\hat{y}'(s)| = o(1)$ (and similarly for $qN$). Since $y_m = \hat{y}_m + \hat{x}_m = \hat{y}_m + o(1)$, we conclude $A_N = \hat{y}(\lfloor pN \rfloor) - \hat{y}(\lfloor qN \rfloor) + o(1) = A(N) + o(1)$. $\square$

---

### Lemma B (Linearization of $b_{N,k}$ and splitting of $s_N$)

For $N \ge 2$ and $k \sim B(N, p)$, write $b_{N,k} = A(N)(k - pN) + R_{N,k}$, and set $\rho_N := \|R_{N,k}\|_2$ ($N \ge 2$, $\rho_0 := \rho_1 := 0$), $\tilde{s}_N := pq N A(N)^2 \mathbf{1}_{N \ge 2}$, and $e_N := s_N - \tilde{s}_N$. Define $E := \{N \ge 2 : \sqrt{\tilde{s}_N} \ge 2 \rho_N\}$, $e^{(1)}_N := e_N \mathbf{1}_{N \notin E}$, and $e^{(2)}_N := e_N \mathbf{1}_{N \in E}$. Then:
1. For each fixed $a \in \{1, 2\}$, $\|R_{N,k}\|_{2a} = o(N^{1/2})$ as $N \to \infty$ (in particular $\rho_N = o(N^{1/2})$).
2. $|e^{(1)}_N| = o(N)$ ($e^{(1)}_0 = e^{(1)}_1 = 0$).
3. On $E$, $\tilde{s}_N \le 4 s_N$, $|e^{(2)}_N| \le 3 \sqrt{\tilde{s}_N} \rho_N = 3 \sqrt{pq} \rho_N |A(N)| N^{1/2} = o(N \sqrt{\ln N})$, and $(e^{(2)}_N)^2 \le 36 s_N \rho_N^2 = o(N s_N)$.
4. For all $N \ge 2$, $\tilde{s}_N \le 4 s_N + 4 \rho_N^2$, $s_N = o(N \ln N)$, and $v_N = o(N \ln^2 N)$.
5. There exist $C_4 > 0$ and a sequence $r^{(2)}_N \ge 0$ with $r^{(2)}_0 = r^{(2)}_1 = 0$ and $r^{(2)}_N = o(N^2)$ such that $s_N^{(2)} \le C_4 s_N^2 + r^{(2)}_N$ for all $N \ge 0$.

*Proof.*
1. Using $\ell = r + r' + \ell''$ and $y_{\lfloor pN \rfloor}(k - \lfloor pN \rfloor) + y_{\lfloor qN \rfloor}(N - k - \lfloor qN \rfloor) = A_N(k - pN) + \text{const}(N)$, we have $R_{N,k} = g_N(k) - \mathbb{E}[g_N(k)]$ where
   $$g_N(k) := (r_k + r_{N-k}) + (r'_k - r'_{\lfloor pN \rfloor}) + (r'_{N-k} - r'_{\lfloor qN \rfloor}) + D_N(k) + \tilde{D}_N(N - k) + (A_N - A(N))(k - pN),$$
   with $D_N(k) := \ell''_k - \ell''_{\lfloor pN \rfloor} - y_{\lfloor pN \rfloor}(k - \lfloor pN \rfloor)$ and $\tilde{D}_N(j) := \ell''_j - \ell''_{\lfloor qN \rfloor} - y_{\lfloor qN \rfloor}(j - \lfloor qN \rfloor)$.
   By Minkowski, $\|R_{N,k}\|_{2a} \le 2 \|g_N(k)\|_{2a}$. Bounding each term using eq. (35) ($\mathbb{E}|k - pN|^m = O(N^{m/2})$):
   - $r_k + r_{N-k}$: given $\epsilon > 0$, $|r_j| \le C_\epsilon + \epsilon j^{1/2}$, so $\|r_k + r_{N-k}\|_{2a} \le 2 C_\epsilon + 2 \epsilon N^{1/2} = o(N^{1/2})$.
   - $r'_k - r'_{\lfloor pN \rfloor}$ (and $r'_{N-k} - r'_{\lfloor qN \rfloor}$): since $\Delta r'_j = o(1)$, given $\epsilon > 0$ pick $K$ with $|\Delta r'_j| \le \epsilon$ for $j \ge K$ and set $B := \max_{j < K} |\Delta r'_j|$; then $|r'_k - r'_{\lfloor pN \rfloor}| \le B K + \epsilon + \epsilon |k - pN|$, giving $L^{2a}$-norm $o(N^{1/2})$.
   - $D_N(k)$ (and $\tilde{D}_N(N - k)$): by exact discrete Taylor summation, for any $k, m \ge 0$,
     $$|\ell''_k - \ell''_m - y_m(k - m)| \le (k - m)^2 \sup_{i \ge \min(k, m)} |\Delta y_i|.$$
     Put $m = \lfloor pN \rfloor$. For $k \ge pN/2$ (with $N$ large so $m \ge pN/2$), Lemma A gives $\sup_{i \ge pN/2} |\Delta y_i| = o(N^{-1/2})$, so this part has $L^{2a}$-norm $o(N^{-1/2}) \cdot \|1 + (k - pN)^2\|_{2a} = o(N^{1/2})$ (using $\mathbb{E}|k - pN|^{4a} = O(N^{2a})$). For $k < pN/2$, since $y_j = o(\ln j)$ gives $\ell''_j = O((j+1)\ln(j+2))$, we have $|D_N(k)| = O(N \ln N)$, while Chernoff gives $\mathbb{P}(k < pN/2) = e^{-\Omega(N)}$, contributing $o(1)$.
   - $(A_N - A(N))(k - pN)$: by Lemma A, $|A_N - A(N)| = o(1)$, so $L^{2a}$-norm is $o(N^{1/2})$.

2–3. Expanding $s_N = \mathbb{E}[(A(N)(k - pN) + R_{N,k})^2]$ gives $e_N = 2 A(N)\mathbb{E}[(k - pN) R_{N,k}] + \rho_N^2$. By Cauchy–Schwarz, $|e_N| \le 2 \sqrt{\tilde{s}_N} \rho_N + \rho_N^2$, and by Minkowski in $L^2$, $|\sqrt{s_N} - \sqrt{\tilde{s}_N}| \le \rho_N$.
   - For $N \notin E$ ($\sqrt{\tilde{s}_N} < 2 \rho_N$): $\tilde{s}_N < 4 \rho_N^2$ and $|e^{(1)}_N| \le 5 \rho_N^2 = o(N)$.
   - For $N \in E$ ($\sqrt{\tilde{s}_N} \ge 2 \rho_N$): $\sqrt{s_N} \ge \frac{1}{2}\sqrt{\tilde{s}_N}$, so $\tilde{s}_N \le 4 s_N$; $|e^{(2)}_N| \le 2\sqrt{\tilde{s}_N}\rho_N + \frac{1}{2}\sqrt{\tilde{s}_N}\rho_N = 3 \sqrt{\tilde{s}_N} \rho_N = 3\sqrt{pq} \rho_N |A(N)| N^{1/2} = o(N \sqrt{\ln N})$ (by Lemma A and part 1); and $(e^{(2)}_N)^2 \le 9 \tilde{s}_N \rho_N^2 \le 36 s_N \rho_N^2 = o(N s_N)$.

4. Combining $N \in E$ and $N \notin E$ gives $\tilde{s}_N \le 4 s_N + 4 \rho_N^2$. Also $s_N \le 2 \tilde{s}_N + 2 \rho_N^2 = o(N \ln N)$ by Lemma A, and `(P1.3)` ($\alpha = 1, \varepsilon = 0$, noting $\ln N$ is absorbed by the standard $o(N \ln N) \to o(N \ln^2 N)$ iteration, or directly since $s_k \le \epsilon k \ln k + B_\epsilon$ gives $v_N \le \epsilon (\ln N) ((I-M_p-M_q)^{-1} k)_N + O_\epsilon(N) = O(\epsilon N \ln^2 N)$ by `(P1.5)`) yields $v_N = o(N \ln^2 N)$.

5. By $(u + v)^4 \le 8(u^4 + v^4)$ and the exact fourth central moment $\mathbb{E}[(k - pN)^4] = 3(pqN)^2 + pq(1 - 6pq)N \le (3 + \frac{1}{pq})(pqN)^2$ ($N \ge 2$),
   $$s_N^{(2)} \le 8 \left(3 + \frac{1}{pq}\right) \tilde{s}_N^2 + 8 \|R_{N,k}\|_4^4 \le 16 \left(3 + \frac{1}{pq}\right) \bigl(16 s_N^2 + 16 \rho_N^4\bigr) + o(N^2) = C_4 s_N^2 + r^{(2)}_N,$$
   with $C_4 := 256(3 + \frac{1}{pq})$ and $r^{(2)}_N := C_4 \rho_N^4 + 8 \|R_{N,k}\|_4^4 = o(N^2)$ ($N \ge 2$, $r^{(2)}_0 = r^{(2)}_1 = 0$). $\square$

---

### Lemma C (Vandermonde double-convolution bounds)

For any sequence $f$ with $f_0 = f_1 = 0$ and $|f_u| = O(u^2)$, we have the absolutely convergent expansion
$$(I - M_p - M_q)^{-1} f = \sum_{a, b \ge 0} \binom{a+b}{a} M_{p^a q^b} f$$
(with $M_1 := I$), where $M_\alpha M_\beta f = M_{\alpha\beta} f$ for all $\alpha, \beta \in (0, 1]$. Moreover, for $s \ge 0$ with $s_0 = s_1 = 0$, $s_k = o(k \ln k)$, and $v = (I - M_p - M_q)^{-1} s$:
1. For all $(A, B) \in \mathbb{N}^2$, $\sum_{a=0}^A \sum_{b=0}^B \binom{a+b}{a}\binom{A-a+B-b}{A-a} p^a q^b \le \frac{1}{p} \binom{A+B}{A}$.
2. For all $h \ge 0$ and $\rho \in \{p, q\}$, $\bigl((I - M_p - M_q)^{-1} M_\rho h\bigr)_N \le \bigl((I - M_p - M_q)^{-1} h\bigr)_N$.
3. $\bigl((I - M_p - M_q)^{-1}(k s_k)\bigr)_N \le N v_N$ for all $N \ge 0$.
4. $\bigl((I - M_p - M_q)^{-1}(k v_k)\bigr)_N \le \frac{2}{p} N v_N + o(N^2)$ as $N \to \infty$.
5. For any sequence $h \ge 0$ such that $h_N \le \varepsilon_N N (s_N + v_N) + \zeta_N N^2$ with $\varepsilon_N \to 0$ and $\zeta_N \to 0$ (and similarly with $M_\tau s$ replacing $s$, $\tau \in \{p, q\}$), we have $\bigl((I - M_p - M_q)^{-1} h\bigr)_N = o(N v_N + N^2) = o(v_N^2)$.

*Proof.* The semigroup identity $M_\alpha M_\beta f = M_{\alpha\beta} f$ for $f_0 = f_1 = 0$ is verified by binomial summation (for $N \ge 2$, $\sum_{k=2}^N \binom{N}{k}\alpha^k\bar{\alpha}^{N-k}\sum_{j=0}^k\binom{k}{j}\beta^j\bar{\beta}^{k-j}f_j = \sum_{j=0}^N\binom{N}{j}(\alpha\beta)^j(\alpha\bar{\beta}+\bar{\alpha})^{N-j}f_j = (M_{\alpha\beta}f)_N$; for $N < 2$, both sides are $0$; verified in `check_semigroup` of `scout-4-verify.py`). Since $f_0 = f_1 = 0$ and $|f_u| \le C u^2 \le 2 C u(u-1)$ ($u \ge 2$), we have $|(M_\rho f)_N| \le 2 C N^2 \rho^2$ and $\sum_{a,b \ge 0} \binom{a+b}{a} (p^a q^b)^2 = \sum_{r=0}^\infty (p^2 + q^2)^r = \frac{1}{1 - p^2 - q^2} = \frac{1}{2pq} < \infty$, giving absolute convergence of $\sum_{a,b \ge 0} \binom{a+b}{a} M_{p^a q^b} f$.

1. Group by $r := a + b \in \{0, \dots, A + B\}$. Since $p < q$, $p^a q^b \le q^r$, and by Vandermonde's identity $\sum_{a} \binom{r}{a}\binom{A+B-r}{A-a} = \binom{A+B}{A}$ (verified in `check_vandermonde_bound` of `scout-4-verify.py`), so the sum is at most $\binom{A+B}{A} \sum_{r=0}^{A+B} q^r < \frac{1}{1-q} \binom{A+B}{A} = \frac{1}{p} \binom{A+B}{A}$.
2. Since $M_\rho \le M_p + M_q = I - (I - M_p - M_q)$ entrywise and $(I - M_p - M_q)^{-1} \ge 0$ (`(P1.1)`), $(I - M_p - M_q)^{-1} M_\rho h \le (I - M_p - M_q)^{-1} h - h \le (I - M_p - M_q)^{-1} h$.
3. For every $N \ge 0$, $(I - M_p - M_q)^{-1}$ is lower-triangular with non-negative entries, so $k s_k \le N s_k$ for $0 \le k \le N$ implies $((I-M_p-M_q)^{-1}(k s_k))_N \le N ((I-M_p-M_q)^{-1} s)_N = N v_N$.
4. Expand $((I-M_p-M_q)^{-1}(k v_k))_N = \sum_{a,b \ge 0} \binom{a+b}{a} \mathbb{E}_{U \sim B(N, \rho_1)}[U v_U]$ ($\rho_1 := p^a q^b$, $U \ge 2$ since $v_0 = v_1 = 0$), and set $L := \lceil (\ln N)^4 \rceil$.
   - **Small $\rho_1$ ($\rho_1 \le L/N$):** By Lemma B.4, $v_u \le C u (\ln N)^2$ for all $2 \le u \le N$, so $\mathbb{E}[U v_U \mathbf{1}_{U \ge 2}] \le 2 C (\ln N)^2 \mathbb{E}[U(U-1)] \le 2 C (\ln N)^2 N^2 \rho_1^2$. Since $\rho_1^2 = \rho_1^{1.1} \rho_1^{0.9} \le (L/N)^{0.9} \rho_1^{1.1}$ and $p^{1.1} + q^{1.1} < p + q = 1$,
     $$\sum_{\rho_1 \le L/N} \binom{a+b}{a} \rho_1^2 \le \frac{(L/N)^{0.9}}{1 - p^{1.1} - q^{1.1}} = O(L^{0.9} N^{-0.9}),$$
     so the total contribution of $\rho_1 \le L/N$ is $O(N^{1.1} (\ln N)^{5.6}) = o(N^2)$.
   - **Large $\rho_1$ ($\rho_1 > L/N$):** For $U > 2 \rho_1 N$, multiplicative Chernoff gives $\mathbb{P}(U > 2\rho_1 N) \le e^{-\rho_1 N / 3} \le e^{-(\ln N)^4 / 3}$. Since $q^{a+b} \ge \rho_1 > 1/N$ gives $a + b < \ln_{1/q} N$, we have $\sum_{\rho_1 > L/N} \binom{a+b}{a} \le 2^{\ln_{1/q} N + 1} = N^{O(1)}$, so the event $U > 2\rho_1 N$ contributes $N^{O(1)} \cdot C N^2 (\ln N)^2 e^{-(\ln N)^4 / 3} = o(1)$.
     For $U \le 2\rho_1 N$, replacing $U$ by $2\rho_1 N$ and expanding $v = \sum_{c,d \ge 0} \binom{c+d}{c} M_{p^c q^d} s$ yields (using $M_{p^a q^b} M_{p^c q^d} s = M_{p^{a+c} q^{b+d}} s$ and part 1, grouping by $A = a+c, B = b+d$):
     $$2 N \sum_{A, B \ge 0} \left(\sum_{a=0}^A \sum_{b=0}^B \binom{a+b}{a}\binom{A-a+B-b}{A-a} p^a q^b\right) (M_{p^A q^B} s)_N \le \frac{2 N}{p} \sum_{A, B \ge 0} \binom{A+B}{A} (M_{p^A q^B} s)_N = \frac{2}{p} N v_N.$$
   Adding both ranges gives $((I-M_p-M_q)^{-1}(k v_k))_N \le \frac{2}{p} N v_N + o(N^2)$.
5. Fix $\eta > 0$; choose $K$ with $\varepsilon_k \le \eta$ for $k > K$, and let $B := \max_{k \le K} \varepsilon_k k (s_k + v_k)$. Then $h_k \le B \mathbf{1}_{k \le K} + \eta k (s_k + v_k) + \zeta_k k^2$. By `(P1.3)` ($\alpha = 1$), $((I-M_p-M_q)^{-1}(B \mathbf{1}_{k \le K}))_N = O_K(N)$ and $((I-M_p-M_q)^{-1}(\zeta_k k^2))_N = o(N^2)$. Parts 2–4 give $\limsup_{N \to \infty} \frac{((I-M_p-M_q)^{-1} h)_N}{N v_N + N^2} \le \eta(1 + \frac{2}{p})$. Letting $\eta \to 0^+$ yields $o(N v_N + N^2) = o(v_N^2)$ since $v_N \ge c_0 N$ for $N \ge N_0$. $\square$

*(Remark: Throughout the proof we use the same one-line cutoff $\sum_{p^a q^b \le L/N} \binom{a+b}{a} \rho^2 \le \frac{(L/N)^{0.9}}{1 - p^{1.1} - q^{1.1}} = O(L^{0.9} N^{-0.9})$ and the one-line bound $\sum_{p^a q^b > L/N} \binom{a+b}{a} \rho \le \sum_{1 \le r < \ln_{1/q} N} (p+q)^r \le \ln_{1/q} N = O(\ln N)$.)*

---

### Lemma D (Condition `(No2)`: $w_N = o(v_N^2)$)

We have $w_N = o(v_N^2)$ as $N \to \infty$.

*Proof.* For $N \ge 2$ and $k \sim B(N, p)$, $\sigma_N = \operatorname{Var}(v_k + v_{N-k}) \le 2 \operatorname{Var}(v_k) + 2 \operatorname{Var}(v_{N-k})$, where $N - k \sim B(N, q)$. Thus it suffices to show that for each $\tau \in \{p, q\}$ and $k \sim B(N, \tau)$, the sequence $N \mapsto \operatorname{Var}(v_k)$ maps under $(I - M_p - M_q)^{-1}$ to $o(v_N^2)$.

Using Lemma B, write $s = \tilde{s} + e^{(1)} + e^{(2)}$ and define $\tilde{v} := (I-M_p-M_q)^{-1}\tilde{s} = \tilde{s} + \tilde{v}'$, $v_1 := (I-M_p-M_q)^{-1}e^{(1)} = e^{(1)} + v'_1$, and $v_2 := (I-M_p-M_q)^{-1}e^{(2)} = e^{(2)} + v'_2$, where
$$\tilde{v}' = \sum_{a+b \ge 1} \binom{a+b}{a} M_{p^a q^b} \tilde{s}, \qquad v'_2 = \sum_{a+b \ge 1} \binom{a+b}{a} M_{p^a q^b} e^{(2)},$$
and all three vanish at $0, 1$. By linearity, $\operatorname{Var}(v_k) \le 5\bigl(\operatorname{Var}(v_{1,k}) + \operatorname{Var}(e^{(2)}_k) + \operatorname{Var}(\tilde{s}_k) + \operatorname{Var}(\tilde{v}'_k) + \operatorname{Var}(v'_{2,k})\bigr)$. We bound each term for large $N$ (finite values for small $N$ are $O(1) = o(N^2)$). Set $k_0 := \lfloor \tau N \rfloor$, $L := \lceil (\ln N)^4 \rceil$, and $R_N := \sqrt{N} \ln N$. Also define the vanishing moduli:
$$\delta(t) := 2 pq \sup_{u \ge t} u^{1/2} |A'(u)| \to 0, \qquad \tilde{\eta}(t) := 3 \sqrt{pq} \sup_{u \ge t} u^{-1/2} \rho_u \to 0 \qquad (t \to \infty).$$

- **Piece D1 ($\operatorname{Var}(v_{1,k})$):** Since $e^{(1)}_0 = e^{(1)}_1 = 0$ and $|e^{(1)}_u| = o(u)$, Claim A0 ($\beta = 1$) gives $e^{(1)\prime}_N = o(N)$ and $\Delta e^{(1)\prime}_N = o(N^{1/2})$. Since $(I - p M_p - q M_q)\Delta v'_1 = \Delta e^{(1)\prime} + z$ with $z_N = 0$ for $N \ge 2$, `(P1.3)` ($\alpha = 0, \varepsilon = -1/2$) gives $|\Delta v'_{1,N}| = o(N^{1/2})$. Hence
  $$\operatorname{Var}(v_{1,k}) \le 2 \mathbb{E}[(e^{(1)}_k)^2] + 2 \mathbb{E}[(v'_{1,k} - v'_{1,k_0})^2] \le o(N^2) + o(N)\mathbb{E}[(k - k_0)^2] = o(N^2),$$
  which maps to $o(N^2) = o(v_N^2)$ by `(P1.3)`.

- **Piece D2 ($\operatorname{Var}(e^{(2)}_k)$):** We have $\operatorname{Var}(e^{(2)}_k) \le \mathbb{E}[(e^{(2)}_k)^2] = (M_\tau((e^{(2)})^2))_N$, and by Lemma B.3, $(e^{(2)}_u)^2 \le 36 \rho_u^2 s_u = o(u s_u)$. By Lemma C.2 and C.5, this maps to $o(N v_N + N^2) = o(v_N^2)$.

- **Piece D3 ($\operatorname{Var}(\tilde{s}_k)$):** Put $f(t) := pq t A(t)^2$ ($t \ge 0$), so $\tilde{s}_u = f(u)$ for $u \ge 2$, and $|f'(t)| = |pq A(t)^2 + 2pq t A(t) A'(t)| \le pq A(t)^2 + \delta(t) |A(t)| t^{1/2}$. Bound $\operatorname{Var}(\tilde{s}_k) \le \mathbb{E}[(\tilde{s}_k - f(\tau N))^2]$:
  - For $|k - \tau N| > \tau N / 2$: Chernoff gives $\mathbb{P} = e^{-\Omega(N)}$, while $|\tilde{s}_k - f(\tau N)| = O(N \ln N)$, contributing $o(1)$.
  - For $|k - \tau N| \le \tau N / 2$ (so $k \ge \tau N / 2 \ge 2$): by MVT, there is $\xi \in [\tau N / 2, 2N]$ between $k$ and $\tau N$ with $|\tilde{s}_k - f(\tau N)| \le |f'(\xi)| \cdot |k - \tau N|$. Moreover $|A(\xi) - A(\tau N)| \le \frac{\delta(\tau N/2)}{2pq \sqrt{\tau N/2}} |k - \tau N| = o(N^{-1/2}) |k - \tau N|$. Using $(a+b)^2 \le 2(a^2+b^2)$ and eq. (35),
    $$\mathbb{E}\bigl[(\tilde{s}_k - f(\tau N))^2 \mathbf{1}_{|k-\tau N| \le \tau N/2}\bigr] \le O\bigl(A(\tau N)^4 N\bigr) + o\bigl(A(\tau N)^2 N^2\bigr) + o(N^2) + O(N).$$
    Since $A(\tau N)^2 = o(\ln N)$, $O(A(\tau N)^4 N) = o(A(\tau N)^2 N^2)$, so $\operatorname{Var}(\tilde{s}_k) = o(A(\tau N)^2 N^2 + N^2)$.
  - To bound $A(\tau N)^2$: on $|k - \tau N| \le \tau N / 2$, $|A(\tau N)| \le |A(k)| + o(N^{-1/2}) |k - \tau N|$ and $A(k)^2 = \frac{\tilde{s}_k}{pq k} \le \frac{2}{pq\tau N} \tilde{s}_k \le \frac{8}{pq\tau N} s_k + \frac{8\rho_k^2}{pq\tau N}$ (Lemma B.4). Taking $\mathbb{E}$ (the tail $|k - \tau N| > \tau N/2$ contributes $o(\ln N) e^{-\Omega(N)} = o(1)$) gives $A(\tau N)^2 \le \frac{16}{pq\tau N} (M_\tau s)_N + o(1)$.
  Thus $\operatorname{Var}(\tilde{s}_k) \le \varepsilon^{(3)}_N N (M_\tau s)_N + o(N^2)$ with $\varepsilon^{(3)}_N \to 0$, which maps to $o(v_N^2)$ by Lemma C.5.

- **Shared auxiliary bound for D4 & D5:** For any $\rho = p^a q^b$ ($a + b \ge 1$) with $\rho N > L$, set $\mu_0 := \tau \rho N \ge \tau L \to \infty$, $\delta_N := \delta(\tau L / 2) \to 0$, $\tilde{\delta}_N := \delta_N / (\sqrt{2} pq) \to 0$, $\tilde{\eta}_N := \tilde{\eta}(\tau L / 2) \to 0$, and $\eta_N := \frac{4}{pq} \sup_{j \ge \tau L / 2} (\rho_j^2 / j) \to 0$.
  1. For any $U \in [\mu_0/2, 2\mu_0]$, MVT gives $|A(U) - A(\mu_0)| \le \frac{\tilde{\delta}_N}{\sqrt{\mu_0}} |U - \mu_0|$.
  2. Taking $V \sim B(N, \tau\rho)$ ($\mathbb{E} V = \mu_0$), Chernoff gives $\mathbb{P}(V \notin [\mu_0/2, 2\mu_0]) \le e^{-\mu_0 / 12} \le e^{-\tau L / 12}$. On $V \in [\mu_0/2, 2\mu_0]$, $A(\mu_0)^2 \le 2 A(V)^2 + 2 \tilde{\delta}_N^2 (V - \mu_0)^2/\mu_0$, and splitting on $V \in E$ ($A(V)^2 \le \frac{8}{pq\mu_0} s_V$) vs $V \notin E$ ($A(V)^2 \le \eta_N$) yields
     $$A(\mu_0)^2 \le \frac{16}{pq \mu_0} (M_{\tau\rho} s)_N + 2 \eta_N + 2 \tilde{\delta}_N^2 + C (\ln N) e^{-\tau L / 12}.$$
  3. Multiplying by $\rho^{3/2}$ and summing over $\rho N > L$: note $\binom{a+b}{a} \le \binom{a+b+1}{a'}$ (where $a' = a+1$ if $\tau = p$, $a' = a$ if $\tau = q$), so $\sum_{\rho N > L} \binom{a+b}{a} \rho^{1/2} (M_{\tau\rho} s)_N \le \sum_{a'+b' \ge 1} \binom{a'+b'}{a'} (M_{p^{a'} q^{b'}} s)_N \le v_N$. Combined with $\sum_{a,b \ge 0} \binom{a+b}{a} \rho^{3/2} = (1 - p^{3/2} - q^{3/2})^{-1} < \infty$, Cauchy–Schwarz yields
     $$\sum_{\rho N > L} \binom{a+b}{a} \rho^{3/2} |A(\mu_0)| \le \left(\sum \binom{a+b}{a} \rho^{3/2}\right)^{1/2} \left(\frac{16}{pq\tau N} v_N + o(1)\right)^{1/2} \le C' \left(\frac{v_N^{1/2}}{N^{1/2}} + 1\right).$$

- **Piece D4 ($\operatorname{Var}(\tilde{v}'_k)$):** We bound $\operatorname{Var}(\tilde{v}'_k) \le \mathbb{E}[(\tilde{v}'_k - \tilde{v}'_{k_0})^2]$.
  - Outer tail $|k - k_0| > R_N$: Hoeffding gives $\mathbb{P} \le 2 e^{-2(\ln N)^2}$, while $\tilde{v}'_m = o(m \ln^2 m)$, contributing $O(N^2 \ln^4 N e^{-2(\ln N)^2}) = o(1)$.
  - Main range $|k - k_0| \le R_N$: write $|\tilde{v}'_k - \tilde{v}'_{k_0}| \le \sum_{m = \min(k, k_0)}^{\max(k, k_0) - 1} \sum_{a+b \ge 1} \binom{a+b}{a} |\Delta(M_\rho \tilde{s})_m|$ ($\rho := p^a q^b$). For large $N$, every such $m$ satisfies $|m - \tau N| \le 0.1 \tau N$ (and $m \ge 2$). By `(P1.6)`, $\Delta(M_\rho \tilde{s})_m = \rho \mathbb{E}[\Delta \tilde{s}_U]$ with $U \sim B(m, \rho)$.
    - *Small $\rho$ ($\rho N \le L$):* Since $\tilde{s}_0 = \tilde{s}_1 = 0$ and $\tilde{s}_u \le C u \ln(u+2)$, $|\Delta \tilde{s}_U| \le 2 C U \ln(N+2) \mathbf{1}_{U \ge 1}$, so $|\Delta(M_\rho \tilde{s})_m| \le 2 C N \ln(N+2) \rho^2$. Summing with $\rho^2 \le (L/N)^{0.9}\rho^{1.1}$ gives $O(N^{0.1}(\ln N)^{4.6}) = o(N^{1/2})$.
    - *Large $\rho$ ($\rho N > L$):* Here $\rho m \in [0.9 \mu_0, 1.1 \mu_0]$ ($\mu_0 = \tau \rho N$). Since $\mu_0/2 < 0.6 \rho m$ and $2\mu_0 > 1.8 \rho m$, Chernoff gives $\mathbb{P}(U \notin [\mu_0/2, 2\mu_0]) \le e^{-\mu_0 / 12} \le e^{-\tau L / 12}$. Multiplied by $|\Delta \tilde{s}_U| \le C N \ln N$ and $\sum_{\rho N > L} \binom{a+b}{a} = N^{O(1)}$, this tail sums to $o(1)$.
      For $U \in [\mu_0/2, 2\mu_0]$ (so $U \ge 2$), MVT on $[U, U+1]$ and $|A(\xi) - A(U)| \le \delta_N / (2pq\sqrt{U})$ give
      $$|\Delta \tilde{s}_U| \le C_1\bigl(A(U)^2 + \delta_N |A(U)| U^{1/2} + \delta_N^2\bigr).$$
      Substituting $A(U)$ around $A(\mu_0)$ via $|U - \mu_0| \le |U - \rho m| + \rho |m - \tau N|$, noting $\mathbb{E}[(U - \rho m)^2] \le 1.1 \mu_0$ and $\mathbb{E}|U - \rho m| \le 1.1 \mu_0^{1/2}$, yields
      $$\begin{aligned}
      \rho \mathbb{E}\bigl[|\Delta \tilde{s}_U| \mathbf{1}_{[\mu_0/2, 2\mu_0]}\bigr]
      &\le C_2 \rho A(\mu_0)^2 + C_2 \tilde{\delta}_N^2 \rho + \frac{C_2 \tilde{\delta}_N^2}{N} \rho^2 (m - \tau N)^2 \\
      &\quad + C_2 \delta_N \rho^{3/2} N^{1/2} |A(\mu_0)| + C_2 \delta_N \tilde{\delta}_N \rho^{3/2} N^{1/2} + C_2 \delta_N \tilde{\delta}_N \rho^2 |m - \tau N|.
      \end{aligned}$$
      Summing $\sum_{\rho N > L} \binom{a+b}{a} (\cdot)$ using: (a) auxiliary bound 2 gives $\sum \binom{a+b}{a} \rho A(\mu_0)^2 \le \frac{16}{pq\tau N} v_N + o(\ln N) = o(\ln^2 N) = o(N^{1/2})$ (as $v_N = o(N \ln^2 N)$); (b) $\sum \binom{a+b}{a} \rho = O(\ln N)$ gives $O(\tilde{\delta}_N^2 \ln N) = o(N^{1/2})$; (c) $\sum \binom{a+b}{a} \rho^2 \le \frac{1}{2pq}$; (d) auxiliary bound 3 gives $O(\delta_N (v_N^{1/2} + N^{1/2}))$; and (e) $\sum \binom{a+b}{a} \rho^{3/2} = O(1)$ gives $O(\delta_N \tilde{\delta}_N N^{1/2}) = o(N^{1/2})$, and noting $|m - \tau N| \le |m - k_0| + 1$ and $(m - \tau N)^2 \le 2(m - k_0)^2 + 2$, we obtain
      $$\sum_{a+b \ge 1} \binom{a+b}{a} |\Delta(M_\rho \tilde{s})_m| \le C_3 \delta_N v_N^{1/2} + o(N^{1/2}) + o(|m - k_0| + 1) + o\bigl(N^{-1}(m - k_0)^2\bigr).$$
  Summing over $m$ between $k$ and $k_0$, taking $\mathbb{E}[(\cdot)^2]$ via eq. (35) ($\mathbb{E}[(k - k_0)^{2r}] = O(N^r)$ for $r = 1, 2, 3$), yields
  $$\operatorname{Var}(\tilde{v}'_k) \le C_4' \delta_N^2 N v_N + o(N^2),$$
  which maps to $o(v_N^2)$ by Lemma C.5!

- **Piece D5 ($\operatorname{Var}(v'_{2,k})$):** Again split $|k - k_0| > R_N$ (since $|v'_{2,m}| \le ((I-M_p-M_q)^{-1}|e^{(2)}|)_m = o(m \ln^2 m)$, this contributes $o(1)$) vs $|k - k_0| \le R_N$, where $m \in [\tau N - 0.1\tau N, \tau N + 0.1\tau N]$ and $|\Delta(M_\rho e^{(2)})_m|$ is summed over $a + b \ge 1$ ($\rho = p^a q^b \le q < 1$, so $\bar{\rho} = 1 - \rho \ge p$).
  - *Small $\rho$ ($\rho N \le L$):* By $\Delta(M_\rho e^{(2)})_m = \rho \mathbb{E}[e^{(2)}_{U+1} - e^{(2)}_U]$, $e^{(2)}_0 = e^{(2)}_1 = 0$, and $|e^{(2)}_u| \le C u \ln(u+2)$, we get $|\Delta(M_\rho e^{(2)})_m| \le 2 C N \ln(N+2) \rho^2$, summing to $O(N^{0.1}(\ln N)^{4.6}) = o(N^{1/2})$.
  - *Large $\rho$ ($\rho N > L$):* Use the exact summation-by-parts identity (`check_sbp` in `scout-4-verify.py`):
    $$\Delta(M_\rho e^{(2)})_m = \rho^{m+1} e^{(2)}_{m+1} + \sum_{u=2}^m \binom{m}{u} \rho^u \bar{\rho}^{m-u} \frac{u - \rho(m+1)}{m - u + 1} e^{(2)}_u.$$
    The term $u = m + 1$ is $O(q^m N \ln N)$, and the tails $u > \frac{1+\rho}{2} m$ (Hoeffding $\le e^{-\bar{\rho}^2 m / 2} \le e^{-p^2 m / 2}$), $u < \mu_0/2$, and $u > 2\mu_0$ (Chernoff $\le e^{-\tau L / 12}$, with $\frac{|u-\rho(m+1)|}{m-u+1} \le \frac{2}{p}$ for $u \le \frac{1+\rho}{2}m$) all multiply by $|e^{(2)}_u| \le C N \ln N$ and $\sum_{\rho N > L}\binom{a+b}{a} = N^{O(1)}$, summing to $o(1)$.
    On the main range $\mu_0/2 \le u \le \min(2\mu_0, \frac{1+\rho}{2} m)$, we have $m - u + 1 \ge \frac{p}{2} m$, $u \le 2\mu_0$, and $|e^{(2)}_u| \le \tilde{\eta}_N |A(u)| u$ (Lemma B.3). Hence the main range is at most
    $$\frac{4 \tilde{\eta}_N \mu_0}{p m} \mathbb{E}\bigl[(|U - \rho m| + 1) |A(U)| \mathbf{1}_{U \in [\mu_0/2, 2\mu_0]}\bigr] \le \frac{40}{9 p} \tilde{\eta}_N \rho \mathbb{E}\bigl[(|U - \rho m| + 1) |A(U)| \mathbf{1}_{[\mu_0/2, 2\mu_0]}\bigr].$$
    Comparing $|A(U)| \le |A(\mu_0)| + \frac{\tilde{\delta}_N}{\sqrt{\mu_0}}(|U - \rho m| + \rho |m - \tau N|)$ and using $\mathbb{E}[|U - \rho m| + 1] \le 2 \mu_0^{1/2}$ and $\mathbb{E}[(|U - \rho m| + 1)|U - \rho m|] \le 2\mu_0$ (for large $N$) bounds this by
    $$C_5 \tilde{\eta}_N \rho^{3/2} N^{1/2} |A(\mu_0)| + C_5 \tilde{\eta}_N \tilde{\delta}_N \rho^{3/2} N^{1/2} + C_5 \tilde{\eta}_N \tilde{\delta}_N \rho^2 (|m - k_0| + 1).$$
    Summing over $\rho N > L$ via auxiliary bound 3 yields
    $$\sum_{a+b \ge 1} \binom{a+b}{a} |\Delta(M_\rho e^{(2)})_m| \le C_6 \tilde{\eta}_N v_N^{1/2} + o(N^{1/2}) + o(|m - k_0| + 1).$$
  Summing over $m$ between $k$ and $k_0$ and taking $\mathbb{E}[(\cdot)^2]$ yields $\operatorname{Var}(v'_{2,k}) \le C_7 \tilde{\eta}_N^2 N v_N + o(N^2)$, which maps to $o(v_N^2)$ by Lemma C.5.

Combining Pieces D1–D5 yields $w_N = o(v_N^2)$, i.e., condition `(No2)` (and hence `(No)`: $V_N / v_N \xrightarrow{\mathbb{P}} 1$). $\square$

---

### Lemma E ($L^1$-version of condition `(\Lambda)`)

For $N \ge N_0$, let $\xi_{N,i} := \lambda_{N,i} / \sqrt{v_N}$, $\sigma_{N,i}^2 := \mathbb{E}[\xi_{N,i}^2 \mid \mathcal{F}_{N,i-1}] = s_{|t^{(i)}|} / v_N$, and $F_{N,i}(x) := \mathbb{P}(\xi_{N,i} \le x \mid \mathcal{F}_{N,i-1})$. For each $\varepsilon > 0$, define
$$S_N(\varepsilon) := \sum_{i : s_{|t^{(i)}|} > 0} \int_{|x| > \varepsilon} |x| \left|F_{N,i}(x) - \Phi\left(\frac{x}{\sigma_{N,i}}\right)\right| dx.$$
Then $\lim_{N \to \infty} \mathbb{E}[S_N(\varepsilon)] = 0$ for every $\varepsilon > 0$.

*Proof.* By eq. (17) (p. 9), for a node with $m := |t^{(i)}|$ and $s_m > 0$, substituting $\xi = x / \sigma_{N,i}$ gives
$$\int_{|x| > \varepsilon} |x| \left|F_{N,i}(x) - \Phi\left(\frac{x}{\sigma_{N,i}}\right)\right| dx = \frac{s_m}{v_N} \int_{|\xi| > \varepsilon \sqrt{v_N / s_m}} |\xi| \bigl|F_{X_m}(\xi) - \Phi(\xi)\bigr| d\xi,$$
where $X_m := b_{m,k} / \sqrt{s_m}$ ($k \sim B(m, p)$) has $\mathbb{E}[X_m] = 0$, $\mathbb{E}[X_m^2] = 1$, and $\mathbb{E}[X_m^4] = s_m^{(2)} / s_m^2$.

Fix $\varepsilon > 0$ and $\eta > 0$, and split $S_N(\varepsilon) = S_N^{\text{small}} + S_N^{\text{large}}$ according to $0 < s_m \le \eta v_N$ vs $s_m > \eta v_N$.

1. **Small nodes ($0 < s_m \le \eta v_N$):** For any $X \in L^4$ with $\mathbb{E}[X^2] = 1$ and any $T > 0$, Tonelli gives
   $$\int_{|\xi| > T} |\xi| |F_X(\xi) - \Phi(\xi)| d\xi \le \frac{1}{T^2} \int_{\mathbb{R}} |\xi|^3 \bigl(\mathbb{P}(|X| \ge |\xi|) + \mathbb{P}(|G| \ge |\xi|)\bigr) d\xi = \frac{\mathbb{E}[X^4] + 3}{4 T^2} \le \frac{\mathbb{E}[X^4]}{T^2}$$
   (as $1 = (\mathbb{E}[X^2])^2 \le \mathbb{E}[X^4]$). With $T = \varepsilon \sqrt{v_N / s_m}$, each small node contributes at most $\frac{s_m^{(2)}}{\varepsilon^2 v_N^2}$. By Lemma B.5, $s_m^{(2)} \le C_4 s_m^2 + r^{(2)}_m \le C_4 \eta v_N s_m + r^{(2)}_m$. Summing and taking $\mathbb{E}$ (using $\mathbb{E}[\sum_i s_{|t^{(i)}|}] = v_N$ and $((I-M_p-M_q)^{-1} r^{(2)})_N = o(N^2) = o(v_N^2)$ by `(P1.3)`):
   $$\mathbb{E}\bigl[S_N^{\text{small}}\bigr] \le \frac{C_4 \eta}{\varepsilon^2} + \frac{o(N^2)}{\varepsilon^2 v_N^2} = \frac{C_4 \eta}{\varepsilon^2} + o(1).$$

2. **Large nodes ($s_m > \eta v_N$):** Since $v_N \ge c_0 N$ and $m \le N$, every such node has $m \ge M_{N,\eta} \to \infty$ (as $\max_{m \le M} s_m < \infty$ for fixed $M$) and
   $$\frac{\rho_m}{\sqrt{s_m}} \le \left(\frac{\sup_{j \le N} \rho_j^2}{\eta c_0 N}\right)^{1/2} =: \alpha_{N,\eta} \to 0 \qquad (N \to \infty)$$
   because $\rho_j^2 = o(j)$. For large $N$, $\alpha_{N,\eta} < 1/2$, so $\sqrt{\tilde{s}_m} \ge \sqrt{s_m} - \rho_m > 0$ and thus $A(m) \neq 0$. Put $Z_m := \mathrm{sign}(A(m)) \frac{k - pm}{\sqrt{pqm}}$ ($k \sim B(m, p)$), coupled to $X_m$ via the same $k$. Then $\|Z_m\|_2 = 1$, $A(m)(k - pm) = \sqrt{\tilde{s}_m} Z_m$, and Minkowski gives
   $$\|X_m - Z_m\|_2 \le \left|\frac{\sqrt{\tilde{s}_m}}{\sqrt{s_m}} - 1\right| + \frac{\rho_m}{\sqrt{s_m}} \le \frac{2 \rho_m}{\sqrt{s_m}} \le 2 \alpha_{N,\eta}.$$
   Since $\int_a^b |\xi| d\xi \le \frac{1}{2}(b - a)(|a| + |b|)$ for all $a \le b$, Fubini and Cauchy–Schwarz yield
   $$\int_{\mathbb{R}} |\xi| |F_{X_m}(\xi) - F_{Z_m}(\xi)| d\xi \le \mathbb{E}\left[\frac{1}{2} |X_m - Z_m|(|X_m| + |Z_m|)\right] \le \frac{1}{2}\|X_m - Z_m\|_2 (\|X_m\|_2 + \|Z_m\|_2) \le 2 \alpha_{N,\eta}.$$
   For $Z_m$ vs $\Phi$, symmetry ($\xi \mapsto -\xi$) handles $\mathrm{sign}(A(m)) = -1$ (since $F_{Y_m}$ and $F_{Y_m}(\cdot-)$ agree a.e.), and the nonuniform Berry–Esseen inequality (`[33, p. 376]`, cited on p. 27) gives $|F_{Z_m}(\xi) - \Phi(\xi)| \le C_{BE} m^{-1/2}(1 + |\xi|^3)^{-1}$, so
   $$\int_{\mathbb{R}} |\xi| |F_{Z_m}(\xi) - \Phi(\xi)| d\xi \le \frac{C_{BE}}{\sqrt{m}} \int_{\mathbb{R}} \frac{|\xi|}{1 + |\xi|^3} d\xi \le \frac{3 C_{BE}}{\sqrt{M_{N,\eta}}}.$$
   Summing over all large nodes and taking $\mathbb{E}$ (using $\mathbb{E}[\sum_i s_{|t^{(i)}|}] = v_N$) gives
   $$\mathbb{E}\bigl[S_N^{\text{large}}\bigr] \le 2 \alpha_{N,\eta} + \frac{3 C_{BE}}{\sqrt{M_{N,\eta}}} \to 0 \qquad (N \to \infty).$$

Hence $\limsup_{N \to \infty} \mathbb{E}[S_N(\varepsilon)] \le C_4 \eta / \varepsilon^2$ for every $\eta > 0$; letting $\eta \to 0^+$ yields $\mathbb{E}[S_N(\varepsilon)] \to 0$. $\square$

---

### Completion of Proof (Self-Contained Nonclassical Martingale CLT)

By Lemmas D and E, the martingale difference array $(\xi_{N,i}, \mathcal{F}_{N,i})_{i \ge 1}$ (with $\sum_{i=1}^\infty \xi_{N,i} = S_N := (L_N - \ell_N)/\sqrt{v_N}$, a finite sum a.s.) satisfies `(No)` ($U_{N,\infty} := \sum_{i=1}^\infty \sigma_{N,i}^2 = V_N/v_N \xrightarrow{\mathbb{P}} 1$) and $L^1$-`(\Lambda)` ($\mathbb{E}[S_N(\varepsilon)] \to 0$ for every $\varepsilon > 0$). By Shiryaev's nonclassical martingale CLT (`[33, p. 553]`, cited on p. 27), this immediately gives $S_N \xrightarrow{D} \mathcal{N}(0, 1)$.

For complete self-containment, we include the short direct derivation: fix $t \in \mathbb{R}$, set $U_{N,k} := \sum_{j=1}^k \sigma_{N,j}^2 \in \mathcal{F}_{N,k-1}$, $I_{N,k} := \mathbf{1}_{\{U_{N,k} \le 2\}} \in \mathcal{F}_{N,k-1}$, $\tilde{\xi}_{N,k} := I_{N,k} \xi_{N,k}$, $\tilde{\sigma}_{N,k}^2 := I_{N,k} \sigma_{N,k}^2$, $\tilde{S}_N := \sum_{k=1}^\infty \tilde{\xi}_{N,k}$, and $\tilde{U}_N := \sum_{k=1}^\infty \tilde{\sigma}_{N,k}^2 \le 2$. Since $\mathbb{P}(\tilde{S}_N \neq S_N) \le \mathbb{P}(V_N/v_N > 2) \to 0$ and $\tilde{U}_N \xrightarrow{\mathbb{P}} 1$, by Slutsky and Lévy continuity it suffices to show $\mathbb{E}[e^{it\tilde{S}_N + \frac{t^2}{2}\tilde{U}_N}] \to 1$. Telescoping $e^{it\tilde{S}_{N,M} + \frac{t^2}{2}\tilde{U}_{N,M}} - 1 = \sum_{k=1}^M e^{it\tilde{S}_{N,k-1} + \frac{t^2}{2}\tilde{U}_{N,k}}(e^{it\tilde{\xi}_{N,k}} - e^{-\frac{t^2}{2}\tilde{\sigma}_{N,k}^2})$, letting $M \to \infty$ (dominated convergence; $|e^{it\tilde{S}_{N,k-1}+\frac{t^2}{2}\tilde{U}_{N,k}}| \le e^{t^2}$), and taking conditional expectations yields
$$\left|\mathbb{E}\bigl[e^{it\tilde{S}_N + \frac{t^2}{2}\tilde{U}_N}\bigr] - 1\right| \le e^{t^2} \mathbb{E}\left[\sum_{k=1}^\infty I_{N,k} \left|\int_{\mathbb{R}} e^{itx}\, dD_{N,k}(x)\right|\right],$$
where $D_{N,k}(x) := F_{N,k}(x) - \Phi(x/\sigma_{N,k})$ (identically $0$ if $\sigma_{N,k} = 0$). Since $D_{N,k}$ matches moments of orders $0, 1, 2$ with $\sigma_{N,k}^2 < \infty$, Stieltjes integration by parts (boundary terms vanish as $R^2 |D_{N,k}(\pm R)| \to 0$) gives
$$\int_{\mathbb{R}} e^{itx}\, dD_{N,k}(x) = \int_{\mathbb{R}} \bigl(e^{itx} - 1 - itx + \tfrac{t^2}{2}x^2\bigr)\, dD_{N,k}(x) = -it \int_{\mathbb{R}} (e^{itx} - 1 - itx) D_{N,k}(x)\, dx.$$
Using $|e^{iu} - 1 - iu| \le u^2/2$ on $|x| \le \varepsilon$ (and $\int_{\mathbb{R}} |x||D_{N,k}(x)|dx \le \sigma_{N,k}^2$ by Tonelli) and $|e^{iu} - 1 - iu| \le 2|u|$ on $|x| > \varepsilon$, we obtain (as $\tilde{U}_N \le 2$)
$$\left|\mathbb{E}\bigl[e^{it\tilde{S}_N + \frac{t^2}{2}\tilde{U}_N}\bigr] - 1\right| \le e^{t^2}\bigl(\varepsilon |t|^3 + 2 t^2 \mathbb{E}[S_N(\varepsilon)]\bigr).$$
Letting $N \to \infty$ (Lemma E) and then $\varepsilon \to 0^+$ yields $\mathbb{E}[e^{it\tilde{S}_N + \frac{t^2}{2}\tilde{U}_N}] \to 1$, hence $\mathbb{E}[e^{it\tilde{S}_N}] \to e^{-t^2/2}$ (since $|e^{\frac{t^2}{2}\tilde{U}_N} - e^{\frac{t^2}{2}}| \le e^{t^2}\frac{t^2}{2}|\tilde{U}_N - 1| \to 0$ in $L^1$). Therefore $\frac{L_N - \mathbb{E} L_N}{\sqrt{\operatorname{Var} L_N}} \xrightarrow{D} \mathcal{N}(0, 1)$. $\blacksquare$

---

## 5. Companion Zero-Float Algebraic Verification

`notes/scout-4-verify.py` (strict zero-float, zero-div, zero-mod, zero-bitwise, pure-integer stdlib AST-audited) checks:
1. Vandermonde double-convolution bound (Lemma C.1) and exact per-layer Vandermonde identity for $(p, q) \in \{(1/3, 2/3), (2/5, 3/5), (3/7, 4/7)\}$ and $0 \le A, B \le 6$ (`vand=147`).
2. Exact semigroup identity $(M_p M_q y)_N = (M_{pq} y)_N$ for $y_0 = y_1 = 0$ and $\le$ for $y \ge 0$ (`sg=42`).
3. Exact difference and summation-by-parts identities for $\Delta(M_p y)_N$ (Claim A0, Lemma A, Piece D5; `sbp=24`).
4. Exact eq. (49) coefficient identity for $\nu_{k,\ell}$ (`1 <= k + l <= 9`, `nu=162`).
5. Exact denominator-cleared $(I - M_p - M_q)\ell = r$, $(I - M_p - M_q)v = s$, $(I - M_p - M_q)w = \sigma$ recurrences for $p = 1/3$, $N = 0..6$ on spike $r_2 = 1$ (confirming $s_2 > 0, s_3 = 0, s_4 > 0, v_N > 0, w_N < v_N^2$ for $N \ge 2$), oscillatory $r_N = (-1)^N$ ($s_2, s_3 > 0, v_N > 0, w_N < v_N^2$), and $r \equiv 0$ (`mom_nmax=6`).

Command:
```sh
.venv/bin/python -B -W error -u targets/schachinger-dmtcs281-trie-clt-irrational/notes/scout-4-verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=4330
SCHACHINGER01_PROOF_IDS_OK vand=147 sg=42 sbp=24 nu=162 mom_nmax=6
ALL_CHECKS_PASSED
```
SHA-256 (`notes/scout-4-verify.py`): `dc25206e5884cb07de39334b89f0daf709bd079efcf8fefc3c0ce02347f16f6c`
