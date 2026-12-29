# Independent Blind Pro R1 Audit: `yasuoka-1207.0871-qif-se-const-pp`

- **Auditor:** `audit-3` (independent blind Pro R1 audit; `targets/yasuoka-1207.0871-qif-se-const-pp/notes/` and prior board messages before `#2519` were **never read**).
- **Target:** Hirotoshi Yasuoka & Tachio Terauchi, *Quantitative Information Flow as Safety and Liveness Hyperproperties*, *QAPL 2012* / *EPTCS* **85**:77–91 (2012), `doi:10.4204/EPTCS.85.6`, `arXiv:1207.0871v1`, Table~\ref{fig:comsummary} (`klive.tex:257–259`): constant-bound `LBP` ($\mathcal{L}_{\mathit{SE}}$) and `UBP` ($\mathcal{U}_{\mathit{SE}}$) for loop-free boolean programs under uniform input distribution $U$.
- **Verdict:** **`PASS`**
- **Verification Label:** `written proof, internally audited`
- **Blocking Issues:** `0`
- **Non-blocking Cosmetic Nits:** `4` (`N1`–`N4`)

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/yasuoka-1207.0871-qif-se-const-pp/TARGET.md` | `269cdaa5ffb2a1f3bedc8c5ff3cd88c964bd3f43cbfa41fc99253c52e590bf21` |
| `targets/yasuoka-1207.0871-qif-se-const-pp/PROOF.md` | `eada6baed6028459ce4fbfcc12f0a9058e9ef46adbb58da5684d84f7dcb11cb7` |
| `targets/yasuoka-1207.0871-qif-se-const-pp/verify.py` | `005a528a37bb8d4d6994e119dfd9aea9c4bb2c71a4ebdc0885d50fe87ce33971` |
| `tools/.arxiv_cache/eprint/1207.0871.src` | `fdc9a3f4daae79dfdb6e813a25d7a57640f80933c561bee9246e7747aa82c8d9` |

---

## 2. Primary-Source Statement Fidelity & `CHARTER.md` L15 Check

Unpacked `tools/.arxiv_cache/eprint/1207.0871.src` (`klive.tex`, 1,120 lines) and verified all definitions and open cells directly:

1. **Open problem (`klive.tex:246–262`, Table~\ref{fig:comsummary}):** Both `LBP for loop-free BP, constant bound` and `UBP for loop-free BP, constant bound` under ${\it SE}[U]$ are explicitly marked `Unknown`, contrasting with `NP`-complete / `coNP`-complete for ${\it ME}[U]$ and ${\it GE}[U]$ (while non-constant loop-free LBP/UBP in rows 3–4 are marked `PP`-hard). Exact match.
2. **Semantics & grammar fidelity (`klive.tex:282–359, 486–529, 793–830`):**
   - Grammar `fig:syntax` (`klive.tex:800–808`) without `while` matches `PROOF.md` §1 verbatim.
   - Trace semantics (`klive.tex:314–342`): deterministic programs with trace $M(h) = (\sigma_1(O), \sigma_2(O), \dots)$ (unique initial store $\sigma_0$ determined by $\sigma_0(H) = h$) under termination-insensitive equivalence $\forall i \in \omega.\, o_i = \bot \lor o'_i = \bot \lor o_i = o'_i$. Thus `O := y_1; ...; O := y_k; if hit then (O := true; O := b) else (O := false; O := false)` emits a single-variable low-security trace of uniform length across all inputs, faithfully encoding $(y_1, \dots, y_k, \mathit{hit}, b \wedge \mathit{hit})$ regardless of the fixed initial store value of $O$.
   - $\mathcal{L}_{\mathit{SE}}$, $\mathcal{U}_{\mathit{SE}}$, Theorem~\ref{thm:nonint} (`klive.tex:490–529`), and $\mathrm{MAJSAT}$ (`klive.tex:824–830`) match verbatim.
3. **`CHARTER.md` L15 completeness:** **PASS.** Establishes a complete dichotomy over all fixed rational constants $q \in \mathbb{Q}$ ($q < 0$ in $\mathsf{P}$; $q = 0$ $\mathsf{NP}$-/$\mathsf{coNP}$-complete; every $q \in \mathbb{Q}_{>0}$ $\mathsf{PP}$-hard for both $\mathcal{L}_{\mathit{SE}, q}$ and $\mathcal{U}_{\mathit{SE}, q}$, separating constant-bound $\mathit{SE}[U]$ from $\mathit{ME}[U]/\mathit{GE}[U]$ under $\mathsf{PP} \neq \mathsf{NP}$). Tight upper bounds for $\mathit{SE}[U]$ (also open in rows 1–4 of Table~\ref{fig:comsummary}) are transparently marked out of scope.

---

## 3. Adversarial Proof Audit (`PROOF.md`)

- **Theorem 1 Parts 1 & 2 ($q \le 0$) & Corollary 2:** Verified. For $q < 0$, $\mathcal{H}[U](O) \ge 0 > q$. For $q = 0$, Theorem~\ref{thm:nonint} characterizes $\mathcal{U}_{\mathit{SE}, 0}$ as non-interference; $\mathcal{L}_{\mathit{SE}, 0} \in \mathsf{NP}$ by guessing two inputs and comparing finite traces of length $\le |M|$; $\mathsf{NP}$-hardness correctly handles tautologies via the fresh variable $b$ in $\phi(x) \wedge b$ and handles arbitrary initial $O$ via $O := \mathsf{true}; O := \mathsf{false}$ vs. $O := \mathsf{false}; O := \mathsf{false}$. Corollary 2 follows cleanly from $\mathsf{coPP} = \mathsf{PP}$.
- **Lemma 1 (Analytic properties & bracket $2^{-c_q} < t^* < 1/4$):** Verified line by line:
  - $k = \lceil q \rceil - 1 \ge 0$, $r^* = q - k = a/b \in (0, 1]$.
  - $f'(t) = \log_2\frac{2(1-t)}{t} \ge 1$ on $(0, 1/2]$, $f(0) = 0$, $f(1/2) = 3/2$.
  - $f(1/4) = \frac{9}{4} - \frac{3}{4}\log_2 3 > 1 \ge r^*$ via $3^3 = 27 < 32 = 2^5$, hence $t^* < 1/4$.
  - $g(t) = t + (1 - t)\ln(1 - t) \ge 0$ on $[0, 1)$ and $\ln 2 > 1/2$ give $f(t) < t(\log_2(1/t) + 3)$, so $f(2^{-c_q}) < 2^{-c_q}(c_q + 3) \le r^* \implies 2^{-c_q} < t^*$.
- **Lemma 2 (Odd-prime non-vanishing & Matveev separation):** Verified line by line:
  - For $1 \le M < 2^{N-1}$, $D_0 - M \in (2^{N-1}, 2^N)$ cannot be a power of $2$, so its odd part $m_2 \ge 3$ has an odd prime factor $p$; hence $2^{\beta_3} = m_1^{bM} m_2^{b(D_0 - M)}$ is impossible, proving $\Lambda \neq 0$ and $f(M/D_0) \neq a/b$.
  - Exact identity $b D_0 \ln 2 \cdot (f(M/D_0) - a/b) = \beta_1 \ln m_1 + \beta_2 \ln m_2 + \beta_3 \ln 2$ and height bound $|\beta_j| \le B = (bN + b + a)2^N$ with $1 + \ln B \le (2b + a + 2)N$ verified.
  - Subcases 2a ($|\Lambda| \ge 1/2$), 2b ($\beta_3 = 0 \implies |\Lambda| \ge \ln 3 > 1/2$), and 2c ($0 < |e^\Lambda - 1| \le 2|\Lambda|$) verified.
  - Checked Matveev (2000) Theorem 2.1 / Bugeaud–Mignotte–Siksek (*Ann. of Math.* **163**, 2006) Theorem 9.4 over $K = \mathbb{Q}$ ($D = 1$, $\chi = 1$, $\ell \in \{2, 3\}$, $A_j = \ln \alpha_j \ge \ln 2 > 0.16$, $\prod A_j < N^2$): exact integer check confirms $(14 \cdot 30^6 \cdot 81)^2 \cdot 3 < (2 \cdot 10^{12})^2$ (ratio $\approx 0.5126 < 1$), yielding $|f(M/D_0) - a/b| > 2^{-C_q N^3}$ with $C_q = 2(10^{12}(2b + a + 2) + b + 2)$.
- **Lemma 3 (Deterministic $\mathrm{poly}(N)$ bisection of $\lfloor 2^N t^* \rfloor$):** Verified line by line:
  - Tail bound $0 \le \ln u - S_K(v) < \frac{3}{4} \cdot 9^{-K} < 2^{-2K}$ holds for all $u \in [1, 2]$ ($v \in [0, 1/3]$, including $u = 2$; see `N1`).
  - With $K_0 = P + N + 6 + \lceil \log_2(N + 1) \rceil$ and $R_0 = P + N + 7 + \lceil \log_2(N + 1) \rceil + \lceil \log_2(2K_0) \rceil$, exact-integer term evaluation (using $O(N K_0) = O(N^4)$-bit numerators/denominators) has truncation error $< K_0 \cdot 2^{-R_0} \le \eta_0 / 8 < \eta_0 / 2$ (even iterative fixed-point rounding stays $\le 4 K_0 \cdot 2^{-R_0} \le \eta_0 / 2$) and tail error $< 2^{-2K_0} < \eta_0 / 2$, giving $|\widehat{\ln}(x) - \ln x| < \eta$.
  - Interval $[L, U]$ encloses $f(M/D_0)$ with width $U - L \le 16(N + 2)\eta < 2^{-C_q N^3}$ for all $N \ge 5$, so Lemma 2 guarantees $r^* \notin [L, U]$; $N - 1$ binary-search steps return $\lfloor 2^N t^* \rfloor$ in deterministic $\mathrm{poly}(N)$ time.
- **Reduction $\phi \mapsto M_\phi$ & Entropy Identity:** Verified:
  - $N = n + c_q + 1 \ge 5$ guarantees $0 < 3 \cdot 2^{n-1} \le A < A + 2^n < 2^{N-1}$, so $t = (A + s)/2^N \in (0, 1/2)$ for all $s \in \{0, \dots, 2^n\}$.
  - $N$-bit ripple-borrow subtractor truth table and telescoping identity $Z - A = D - \beta_N 2^N$ verified; $\mathit{hit} = [Z < A] \lor ([A \le Z < A + 2^n] \wedge \phi(Z - A))$ holds with probability $t = (A + s)/2^N$.
  - Trace entropy equals $\mathcal{H}[U](O) = 2^k \bigl(2 \cdot \frac{t}{2^{k+1}} \log_2 \frac{2^{k+1}}{t} + \frac{1-t}{2^k} \log_2 \frac{2^k}{1-t}\bigr) = k + H_2(t) + t = k + f(t)$.
  - Knife-edge equivalence: $s > 2^{n-1} \iff A + s \ge \lfloor 2^N t^* \rfloor + 1 > 2^N t^* \iff \mathit{SE}[U](M_\phi) > q$, while $s \le 2^{n-1} \implies \mathit{SE}[U](M_\phi) < q$ strictly (by Lemma 2(1)), proving $\mathsf{PP}$-hardness for both $\mathcal{L}_{\mathit{SE}, q}$ and $\mathcal{U}_{\mathit{SE}, q}$ (and non-strict/strict variants alike).

---

## 4. Executable Verification, AST Audit & Clean-Room Checks

1. **Verbatim run:**
   ```
   .venv/bin/python -B -W error -u targets/yasuoka-1207.0871-qif-se-const-pp/verify.py
   ```
   Exit `0` (empty stderr), stdout:
   ```text
   PASS bisection_cases=27 lemma2_pairs=1013 subtractor_evals=896 e2e_bp_runs=6272 q0_checks=16
   ```
2. **External AST audit of `verify.py`:** Stdlib-only (`fractions.{Fraction}`, `math`), `0` float/complex literals, `0` `/` (`ast.Div`), `45` assertions, trailing newline present.
3. **Clean-room checks (`CLEAN_ROOM_YASUOKA_ALL_OK`):**
   - Verified Matveev constant squaring inequality $(14 \cdot 30^6 \cdot 81)^2 \cdot 3 < (2 \cdot 10^{12})^2$ and Lemma 2(2) inequalities for extreme $(a, b) \in \{(1,1), (1,100), (99,100), (1,2), (7,13)\}$.
   - Verified Lemma 1 bracket and Lemma 3 bisection across extreme thresholds $q \in \{1/100, 1/1000, 100/99, 7/5, 10, 1000/999\}$.
   - Verified ripple-borrow subtractor exhaustively on all $16 \times 16 = 256$ pairs $(Z, A)$ at $N = 4$.
   - Verified end-to-end knife-edge $M_\phi$ trace entropy at $q = 3/2, n = 2, s \in \{2, 3\}$ for both `init_o = False` and `init_o = True`.

---

## 5. Non-Blocking Cosmetic Nits

- **`N1` (`PROOF.md:L134`):** Writes $u \in [1, 2)$ and $v \in [0, 1/3)$ for the $\ln u$ tail bound, whereas $\widehat{\ln}(2)$ uses $u = 2, v = 1/3$; the exact same strict inequality $\frac{2 \cdot 3^{-(2K+1)}}{(2K+1)(8/9)} = \frac{3}{4(2K+1)} \cdot 9^{-K} < \frac{3}{4} \cdot 9^{-K} < 2^{-2K}$ holds at $v = 1/3$ since $2K + 1 \ge 3 > 1$.
- **`N2` (`PROOF.md:L176`):** Writes *"with each $x_i$ substituted by $d_i$"* while $\phi(x_1, \dots, x_n)$ is 1-indexed and $d_0, \dots, d_{n-1}$ are 0-indexed (i.e., $x_i \mapsto d_{i-1}$).
- **`N3` (`verify.py:L40`):** Unused dead-code line `v = (u - 1) // (u + 1) if False else None` in `ln_u_interval`.
- **`N4` (`TARGET.md`):** No SHA-256 digest table recorded in `TARGET.md` (logged in Section 1 above).
