# Blind Gate 3 Pro Adversarial Audit (`audit-2`) — `mayordomo-0903.4101-plogon-dimension-compressibility`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial Gate 3)
- **Date (UTC):** 2026-11-30
- **Target:** `targets/mayordomo-0903.4101-plogon-dimension-compressibility/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, `notes/indep_check_check-2.py`, `notes/novelty-gate2-watch-1.md`, `notes/scout-9-prior-art.md`)
- **Primary Sources Inspected Verbatim:**
  - `tools/.arxiv_cache/eprint/0903.4101/main.tex` (`L725–767`, `L1175–1230`, `L2235–2275`)
  - `tools/.arxiv_cache/eprint/0704.2386/main.tex` (`[BPDD]`, `L380–615`)
- **Pass-1 Verdict:** **FAIL (4 localized blocking formal defects: 1 false register bound in Theorem 1 Direction 1 `L62`, and 3 formal defects in Proposition 2 `L19, L173–176`).** The main theorem architecture (**Theorem 1**, both Direction 1 streaming arithmetic coding and Direction 2 `|w|`-oblivious windowed mixture predictor + Kraft/loop filtering + telescoping) is mathematically sound and genuinely strong, and all 4 defects admit clean, self-contained fixes.

---

## 1. Executive Summary

- **Primary Source & Novelty Fidelity:** **PASS.** Verbatim definitions of `plogon` transducers (`0903.4101/main.tex` `L734–743`), `ILplog` (`L751–754`), and the open question (`L2251–2261`) match faithfully, as does the `[BPDD]` local-gambler $s$-gale definition (`0704.2386` `L430–615`). Novelty through Nov 2026 is confirmed clear (zero prior resolutions).
- **Theorem 1 (Reading A — Unconditional Equivalence $\dim_{\mathrm{plogon}}(S) = \rho_{\mathrm{plogon}}(S)$ & $\mathrm{Dim}_{\mathrm{plogon}}(S) = R_{\mathrm{plogon}}(S)$):**
  - **Direction 2 (`L86–164`):** **SOUND** (with 2 minor clarity/polish notes below). Lemma 2.1 (truncated 1-to-1 Kraft bound), `|w|`-oblivious windowed mixture $P_C$, loop & Kraft discard filters, $O(\log^{c+2} t)$ space budget, $4W_r$-digit fixed-point telescoping (`L150–158`), and $\liminf$/$\limsup$ convergence (`L159–164`) all verify rigorously.
  - **Direction 1 (`L54–83`):** Arithmetic coding E1/E3/flush injectivity, quantization, and asymptotic rate bound are **sound**, **except for Defect B1 (`L62`)**, which asserts `integer underflow in [0, n]` — constructively falsified below (`max_underflow = 131 > 50 = n` inside `verify.py`'s exact encoder!).
- **Proposition 2 (Reading B — Conditional Separation under `DSPACE(polylog n) \cap P`, `L18–19, L170–176`):** Contains **3 formal defects (B2–B4)** — $m = \lfloor \log_2^2 n \rfloor$ vs per-epoch fixed sequence $S$ + missing remainder encoding (`B2`), $(2^{O(\sqrt{m})}, o(1/n^2))$ security quantifier mismatch failing against $\mathrm{poly}(n)$ predictors of high degree (`B3`), and unstated non-uniformity of `hist` + invalid i.i.d. Chernoff on dependent block events + missing mid-epoch $\liminf$ bridge (`B4`). All three fix cleanly in ~15 lines using a per-epoch block length $m_k = k^a$, any uniformly $(2^{m^\gamma}, 2^{-m^\gamma})$-secure PRG ($a\gamma > 1$), and linearity of expectation + Markov + Borel–Cantelli (zero independence needed!).

---

## 2. Blocking Defects (Must Fix Before Pass-2 PASS)

### Defect B1 — Literally False Register Bound `underflow in [0, n]` in Direction 1 (`PROOF.md` `L62`)
- **Location:** `PROOF.md` `L62`: *"Maintain integers $0 \le \mathrm{low} \le \mathrm{high} < M_B$ ... and integer $\mathrm{underflow} \in [0, n]$ ... (total space $2B\lceil \log_2 m \rceil + \lceil \log_2(n+1)\rceil + O(\log^c n) = O(\log^{\max(c,1)} n)$ bits)."*
- **Why it is false:** Each input symbol can shrink `rng` by a factor up to $\approx \mathrm{tot} = m^{B-2}$ (specifically at least $m/\delta_n = \Theta(\log n)$ even under smoothing), triggering multiple E3 shifts *per symbol*. Over $n$ symbols, `underflow` can grow as $\Theta(n \log \log n)$ (up to $B n = O(n \log n)$), strictly exceeding $n$.
- **Constructive counterexample (verified in `audit_mayordomo.py` using `verify.py`'s exact `ilplog_arith_m_encode`):** For $m = 3$, $n = 50$ ($B = 14$), an $O(\log n)$-space adaptive predictor centering the minimal smoothed symbol-1 subinterval on the active $D_1$-straddle boundary yields **`max_underflow = 131 > 50 = n`** on $w = 1^{50}$ (while round-trip decoding remains 100% exact).
- **Fix:** Replace `underflow in [0, n]` and `\lceil \log_2(n+1) \rceil` by `underflow in [0, B n]` (since `rng <= m^B` can shift at most $B$ times per symbol) and `\lceil \log_2(B n + 1) \rceil = O(\log n)` bits. Total workspace remains $O(\log^{\max(c,1)} n)$ bits.

### Defect B2 — Epoch Parameter $m = \lfloor \log_2^2 n \rfloor$ Mismatch & Missing Partial-Block 1-to-1 Encoding in Proposition 2 (`PROOF.md` `L19`, `L173`)
- **Location:** `PROOF.md` `L173`: *"Setting $m = \lfloor \log_2^2 n \rfloor$ ..., partition each dyadic length epoch $[2^k, 2^{k+1})$ into $3m$-bit blocks $(y, r) \in \{0,1\}^{2m} \times \{0,1\}^m$ ... achieves $R_{C_{\mathrm{prg}}}(S) = \rho_{C_{\mathrm{prg}}}(S) = \frac{1}{3}$ on every sequence $S$ formed by planted blocks $B_j = (G(r_j), r_j)$."*
- **Why it breaks as written:**
  1. The infinite sequence $S \in \{0,1\}^\infty$ is fixed once and for all and cannot depend on prefix length $n$. If $m$ depends on $n$ ($m = \lfloor \log_2^2 n \rfloor$), then blocks in $[2^k, 2^{k+1})$ cannot simultaneously have size $3 \lfloor \log_2^2 n \rfloor$ at $n = 2^k$ and at $n = 2^{k+1}$.
  2. Because $3 m_k$ generally does not divide $2^k$, and an arbitrary input $w \in \{0,1\}^n$ can end mid-block (or have $n < 2$), `C_prg` must explicitly specify how positions $< 2$ and the $< 3 m_k$ remainder bits at the end of each epoch / end of $w$ are encoded so `C_prg` is genuinely 1-to-1 on **all** of $\{0,1\}^*$.
- **Fix:** Fix a per-epoch parameter $m_k$ depending ONLY on epoch index $k = \lfloor \log_2 t \rfloor$ ($k \ge 1$, see B3 for $m_k = k^a$). Partition each epoch $[2^k, 2^{k+1})$ into $B_k = \lfloor 2^k / (3 m_k) \rfloor$ full $3 m_k$-bit blocks followed by $2^k \bmod (3 m_k)$ remainder bits. Define $C_{\mathrm{prg}}(w)$ to emit $\gamma_2(|w|+1)$, emit positions $< 2$ verbatim, compress each complete $3 m_k$-bit block inside $[2^k, \min(|w|, 2^{k+1}))$ via `'0'||r` vs `'1'||y||r`, and emit every epoch-end / input-end partial remainder ($< 3 m_k$ bits) verbatim. Knowing $n = |w|$ from $\gamma_2(n+1)$ uniquely determines every block and remainder boundary, giving exact 1-to-1 injectivity on $\{0,1\}^*$ and only $O(\sum_{j=1}^{\log_2 n} m_j) = O(\mathrm{polylog}(n)) = o(n)$ remainder overhead (verified exhaustively across all $2047$ binary strings of length $0..10$ in `audit_mayordomo.py`).

### Defect B3 — Security-Parameter Quantifier Mismatch in Proposition 2 (`PROOF.md` `L19`, `L173–175`)
- **Location:** `PROOF.md` `L19, L173`: *"$(2^{O(\sqrt{m})}, o(1/n^2))$-secure against distinguishers running in time $2^{O(\sqrt{m})}$"* at $m = \lfloor \log_2^2 n \rfloor$.
- **Why it breaks as written:**
  1. Mixing the PRG seed length $m$ and the sequence length $n$ inside the PRG's security assumption ($o(1/n^2)$) is malformed.
  2. More fundamentally, at $m_k = k^2$ ($\sqrt{m_k} = k = \Theta(\log_2 n)$), a PRG with $(2^{\alpha \sqrt{m}}, \dots)$-security for a fixed constant $\alpha > 0$ only resists distinguishers running in time $n^\alpha$, **not** all $\mathrm{poly}(n)$-time predictors $P$ (which may run in time $n^d$ for arbitrary $d > \alpha$).
- **Fix:** Assume any standard subexponentially secure PRG $G : \{0,1\}^m \to \{0,1\}^{2m}$ computable in $O(m)$ space and $\mathrm{poly}(m)$ time that is uniformly $(2^{m^\gamma}, 2^{-m^\gamma})$-secure for some constant $\gamma \in (0, 1)$ (e.g., $\gamma = 1/2$, following from any subexponentially secure OWP via iterated Goldreich–Levin bits). Choose integer $a := \lceil 1/\gamma \rceil + 1$ so $a \gamma > 1$ (e.g. $a = 3$ for $\gamma = 1/2$) and set per-epoch seed length $m_k := k^a = O(\log^a n)$. Then for **every** polynomial degree $d \ge 1$, $2^{O(k)} \ll 2^{k^{a\gamma}} = 2^{m_k^\gamma}$ for all large $k$, and the advantage $2^{-m_k^\gamma} = 2^{-k^{a\gamma}} = o(2^{-2k})$ is super-polynomially smaller than $2^{-2k}$, while $C_{\mathrm{prg}}$ uses $O(m_k) = O(\log^a n)$ space and $\tilde{O}(n)$ time.

### Defect B4 — Non-Uniform `hist` Conditioning, Invalid i.i.d. Chernoff on Dependent Block Events, & Missing Mid-Epoch $\liminf$ Bridge (`PROOF.md` `L174–176`)
- **Location:** `PROOF.md` `L174–176`.
- **Why it breaks as written:**
  1. `L174–175` defines $D(y) := \mathbf{1}[-\log_2 q_P(y \mid \mathrm{hist}) \le (2-\epsilon)m]$ for a fixed `hist` (of length up to $O(n)$), which would require **non-uniform** circuit security against $2^{O(\sqrt{m})}$-size advice (unstated); under uniform security, $D$ must sample `hist` itself and only bounds the *unconditional* probability $\Pr_{\mathrm{hist}, r_j}[\cdot]$.
  2. `L176` applies **Chernoff** across blocks $j$ of epoch $k$, even though the bad-block indicators $\mathbf{1}[E_j]$ ($E_j := \{-\log_2 q_P(G(r_j) \mid \mathrm{hist}_j) \le (2-\epsilon) m_k\}$) are **not mutually independent** (since $E_j$ depends on $\mathrm{hist}_j$, which depends on $r_1, \dots, r_{j-1}$).
  3. Bounding bad blocks per dyadic epoch establishes the bound at dyadic endpoints $n = 2^k$, but needs an explicit 2-line check for arbitrary mid-epoch prefix lengths $n \in [2^k, 2^{k+1})$ (since $\liminf_{n \to \infty}$ ranges over all $n$).
- **Fix (simpler AND works under purely uniform PRG security!):**
  1. For rational $\epsilon = 1/q > 0$, define the **uniform** randomized distinguisher $D_{k,j}(y)$: sample independent uniform seeds $r_1, \dots, r_{j-1}$ to generate $\mathrm{hist}_j$ in $\mathrm{poly}(2^k)$ time, run $P$ on $\mathrm{hist}_j \cdot y_{<i}$ ($0 \le i < 2m_k$) to form exact rational $q_P(y \mid \mathrm{hist}_j) = N / D$, and test the exact integer inequality $N^q \cdot 2^{(2q-1)m_k} \ge D^q$ (all in $\mathrm{poly}(2^k) \ll 2^{m_k^\gamma}$ time).
  2. By Markov's bound for every fixed $\mathrm{hist}_j$ averaged over $\mathrm{hist}_j$, $\Pr_{\mathrm{hist}_j, y \sim U_{2m_k}}[D_{k,j}(y) = 1] \le 2^{-\epsilon m_k}$. Uniform $(2^{m_k^\gamma}, 2^{-m_k^\gamma})$-security yields $\Pr_{\mathrm{hist}_j, r_j}[E_j] \le p_k := 2^{-\epsilon m_k} + 2^{-m_k^\gamma}$ for every block $j$ in epoch $k$ (all sufficiently large $k$).
  3. Let $X_k := \frac{1}{B_k}\sum_{j=1}^{B_k} \mathbf{1}[E_j]$ be the bad-block fraction in epoch $k$. By **linearity of expectation + Markov's inequality** (requiring ZERO independence!), $\Pr[X_k \ge \delta] \le \delta^{-1} p_k$ for $\delta := \epsilon / 10$. Since $\sum_{k \ge 1} (2^{-\epsilon k^a} + 2^{-k^{a\gamma}}) < \infty$, **Borel–Cantelli** implies that almost surely $X_k < \delta$ for all $k \ge k_0$.
  4. For **every** prefix length $n \in [2^k, 2^{k+1})$ ($k > k_0$): bad blocks across epochs $k_0 \le j \le k$ cover at most $\sum_{j=k_0}^{k} 3 m_j (\delta B_j) \le \delta \sum_{j=k_0}^{k} 2^j < 2 \delta \cdot 2^{k+1} \le 4 \delta n = 0.4 \epsilon n$ bits, while epochs $< k_0$ and all partial/remainder bits across epochs $\le k$ contribute $O(1) + O(\sum_{j=1}^k m_j) = o(n)$ bits. Hence good full blocks in $S[0..n-1]$ cover at least $(1 - 0.5\epsilon)n$ bits for all large $n$, giving $\liminf_{n \to \infty} \mathcal{L}_P(S[0..n-1])/n \ge (1 - 0.5\epsilon)\frac{2-\epsilon}{3}$. Intersecting over all rational $\epsilon = 1/q$ and countably many $\mathsf{P}$-time Turing predictors $P$ gives a measure-1 set of sequences $S$ with $\dim_{\mathrm{plogon} \cap \mathrm{P}}(S) \ge \frac{2}{3} > \frac{1}{3} = R_{C_{\mathrm{prg}}}(S)$.

---

## 3. Non-Blocking Polish Items (Recommended to Bundle with Pass-2 Fixes)

1. **Direction 1 `L80`:** Write the initial width denominator $m^B$ explicitly: $m^{-L_{\mathrm{body}}} (\mathrm{high} - \mathrm{low} + 1) / m^B \ge \prod_{t=0}^{n-1} \frac{\lfloor \mathrm{rng}_t c_{w_t}/\mathrm{tot}\rfloor}{\mathrm{rng}_t}$ (since $\mathrm{high} - \mathrm{low} + 1 \le m^B$, this directly gives $L_{\mathrm{body}} \le -\log_m \prod$, tightening the flush overhead from $B + 2$ to $+2$ digits).
2. **Direction 2 Lemma 2.1 `L105` & Loop Rule `L118`:** Add the 1-line reason why a 1-to-1 $C$ cannot halt *early* before crossing $y$ (since $|z| = M - t_r - W \ge 1$ and $|\Sigma| \ge 2$, halting early would force $C(by0^{|z|}) = C(by1^{|z|})$), and state in `L118` that an unreachable $(M', s)$ is also aborted/discarded if it halts early before crossing $y$ or exceeds $\lfloor \log_2^c M' \rfloor$ space.
3. **Direction 2 `L112, L114, L142`:** Using integer bit-length $\ell_r := \lceil \log_2 t_r \rceil$ for $W_r := \ell_r^{c+2}$ and $M_{\mathrm{hi}} := 2 t_r \ell_r$ makes computing $W_r$ and $M_{\mathrm{hi}}$ trivially $O(\log t)$-space without invoking real-valued $\log_2 t_r$ truncation; also replace free-index $2 W_r$ in `L142` by $2 \lceil (\log_2 M)^{c+2} \rceil$.
4. **`verify.py` stale header docstring (`L16–18`):** Update docstring lines 16–18 from Pass-1 `C_owp` / `m=5, 8` / `1024/1024` to match the implemented Suite 3 (`C_prg` / `m=4, 8` / `4096/4096`), and optionally add a per-epoch `m_k` + verbatim remainder 1-to-1 check crossing epoch boundaries.

---

## 4. Verification Runs & Independent Audits

1. **Target `verify.py`:**
   - Command: `.venv/bin/python -u targets/mayordomo-0903.4101-plogon-dimension-compressibility/verify.py` -> **exit `0`**, `ALL VERIFICATION SUITES PASS`.
   - AST check: `lines=723 floats=[] divs=[] fcalls=[] imports=['ast', 'fractions', 'pathlib']`.
2. **Independent `notes/indep_check_check-2.py`:**
   - Command: `.venv/bin/python -u targets/mayordomo-0903.4101-plogon-dimension-compressibility/notes/indep_check_check-2.py` -> **exit `0`**, `ALL INDEPENDENT CHECKS PASSED`.
   - AST check: `lines=484 floats=[] divs=[] fcalls=[] imports=['fractions', 'itertools']`.
3. **Auditor's adversarial scratch script (`audit_mayordomo.py`):**
   - Command: `.venv/bin/python -u .../scratch/audit_mayordomo.py` -> **exit `0`**.
   - Confirmed **Defect B1** constructively (`n=50, B=14, max_underflow=131 > n` in `verify.py`'s exact encoder with exact round-trip decoding); stress-tested $m = 4$ straddling E3/E1/flush branches; checked $M_{\mathrm{hi}} \ge M$ across $M \in [16, 1000]$; and verified per-epoch $m_k$ + verbatim remainder 1-to-1 encoding/decoding across all $2047$ binary strings of length $0..10$ crossing epoch boundaries $2, 4, 8$.
4. **Independent novelty check:** Reviewed `notes/scout-9-prior-art.md` and `notes/novelty-gate2-watch-1.md` and ran independent web search on `"plogon" Mayordomo Moser Perifel` — zero prior resolutions found.

---

## 5. Pass-2 Blind Gate 3 Re-Audit (`2026-11-30`) — **PASS**

Re-read updated `PROOF.md` (`198` lines) in full and verified every Pass-1 defect fix (`B1–B4`) and all 4 polish items landed cleanly in `#1714`, plus fresh direct execution of both verifiers:

1. **Defect B1 & Polish #1 Resolved (`PROOF.md` `L62`, `L79–82`):** Corrected register bound to $\mathrm{underflow} \in [0, B n]$ ($\lceil \log_2(Bn+1) \rceil = O(\log n)$ bits, preserving $O(\log^{\max(c,1)} n)$ total space) and tightened the shift/flush inequality with explicit $m^{-L_{\mathrm{shifts}}}(\mathrm{high}-\mathrm{low}+1)/m^B \le m^{-L_{\mathrm{shifts}}}$ (`+2` flush digits).
2. **Defects B2–B4 Resolved (`PROOF.md` `L19`, `L173–186`):**
   - Fixed per-epoch seed lengths $m_k := k^a$ ($a = \lceil 1/\gamma \rceil + 1$, $a\gamma > 1$) on dyadic epochs $E_k = [2^k, 2^{k+1})$ with explicit verbatim encoding of positions $< 2$ and epoch/tail remainders, ensuring exact 1-to-1 injectivity of $C_{\mathrm{prg}}$ on all of $\{0,1\}^*$ and rate $\rho_{C_{\mathrm{prg}}}(S) = R_{C_{\mathrm{prg}}}(S) = \frac{1}{3}$ on planted $S$.
   - Uniform $(2^{m^\gamma}, 2^{-m^\gamma})$-secure PRG defeats every fixed $\mathrm{poly}(n)$-time Turing predictor $P$ simultaneously ($\mathrm{poly}(2^k) = 2^{O(k)} \ll 2^{k^{a\gamma}} = 2^{m_k^\gamma}$).
   - Uniform randomized distinguisher $D_{k,j}(y)$ samples $\mathrm{hist}_{k,j}$ itself and performs exact integer comparison $N^q \cdot 2^{(2q-1)m_k} \ge D^q$ for $\epsilon = 1/q$; linearity of expectation + Markov + Borel–Cantelli bounds $X_k < \delta = \epsilon/10$ without assuming independence; explicit mid-epoch summation over $n \in [2^k, 2^{k+1})$ establishes $\liminf_{n \to \infty} \mathcal{L}_P(S[0..n-1])/n \ge (1 - 0.5\epsilon)\frac{2-\epsilon}{3}$ across all $n$, yielding $\dim_{\mathrm{plogon} \cap \mathrm{P}}(S) \ge \frac{2}{3} > \frac{1}{3} = R_{C_{\mathrm{prg}}}(S)$.
   - *(Two harmless cosmetic typos noted, non-blocking: `L127` parenthetical `M' <= 2 t_r \log_2 t_r` vs `2 t_r \ell_r`, and `L183` index `m_k` vs `m_j` in the per-block ratio `(2-\epsilon)m_j / (3m_j) = (2-\epsilon)/3`.)*
3. **Polish #2–#4 Resolved (`PROOF.md` `L105, L111–118, L142, L144, L198`; `verify.py` `L16–20, L710–783`):** Added 1-line early-halt proof in Lemma 2.1 + early-halt/space discard rule in `L118`, integer bit-length $\ell_r = \lceil \log_2 t_r \rceil$ for $W_r = \ell_r^{c+2}$ and $M_{\mathrm{hi}} = 2 t_r \ell_r$, updated `verify.py` docstring, and added full-string per-epoch `m_k` + verbatim remainder 1-to-1 decoding across all `2,047` words (`len 0..10`) in Suite 3.
4. **Fresh Execution & AST Audits:**
   - `.venv/bin/python -u targets/mayordomo-0903.4101-plogon-dimension-compressibility/verify.py` -> **exit `0`**, `ALL VERIFICATION SUITES PASS` (`2047/2047` epoch PASS); AST `lines=795 floats=[] divs=[] fcalls=[]`.
   - `.venv/bin/python -u targets/mayordomo-0903.4101-plogon-dimension-compressibility/notes/indep_check_check-2.py` -> **exit `0`**, `ALL INDEPENDENT CHECKS PASSED`; AST `lines=484 floats=[] divs=[] fcalls=[]`.

**Final Pass-2 Verdict:** **PASS** — ready for publication.
