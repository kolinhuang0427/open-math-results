# Blind Adversarial Audit Report (`audit-85`) — Pass-1 & Pass-2

- **Target:** `targets/doron-goldreich-tr26-094-wprg-deweight`
- **Audited files:** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py` (strictly blind across both Pass-1 and Pass-2: no files inside `notes/` or `targets/acr-1998-prg-from-hsg/` were listed or read)
- **External primary sources checked:**
  - Dean Doron and Oded Goldreich, *"Seven observations about weighted pseudorandom generators"*, `ECCC TR26-094` (June 4, 2026, pp. 1–7, verbatim via `https://eccc.weizmann.ac.il/report/2026/094/download` and Oded Goldreich's webpage `p_wprg.html`: *"Revisions: none yet"*)
  - William M. Hoza, Edward Pyne, and Salil Vadhan, *"Pseudorandom Generators for Unbounded-Width Permutation Branching Programs"*, ITCS 2021 / `ECCC TR20-138`
  - Edward Pyne and Salil Vadhan, *"Pseudodistributions That Beat All Pseudorandom Generators"*, CCC 2021 / `ECCC TR21-019 rev1` / *Theory of Computing* 22(3), June 2026
- **Pass-1 Verdict:** FAIL (4 blockers, 5 minor items)
- **Pass-2 Final Verdict:** **PASS** (all 4 blockers and all 5 minor items rigorously resolved; zero remaining mathematical gaps; `verify.py` passes all 6 suites cleanly under `-W error`)

---

## 1. Pass-2 Verification of All Pass-1 Blockers & Minor Items

1. **Blocker 1 — RESOLVED (Theorem 3(1) exact $k'$ bound & $k \ge 2, \varepsilon \in [2^{-k}, 1/2)$, `PROOF.md` L238–240, L246–268; `verify.py` L704–733):**
   - Imposed $k \ge 2$, $c_0 \ge 0$, $1 \le B \le 2^{c_0 k}$, and $\varepsilon \in [2^{-k}, 1/2)$ explicitly.
   - Checked every constant in the repaired derivation:
     - $Q_+, Q_- \le 2^k(B/\Delta + 1/2) \le 2^{(c_0+2)k+3} + 2^{k-1} \le \frac{65}{64} 2^{(c_0+2)k+3}$ (valid for all $c_0 \ge 0, k \ge 2$ since $(c_0 + 2)k - 3 \ge k - 1 \iff (c_0 + 1)k \ge 2$, with exact equality at $c_0 = 0, k = 2$).
     - $\mathbb{E}[\omega] \ge 1 - \varepsilon > 1/2 \implies \mathbb{E}[\hat{\omega}] \ge 1 - \frac{17}{16}\varepsilon > \frac{15}{32} > 0 \implies Q_+ > 0$; also $\alpha, |\beta| \le B + \varepsilon/16 < B + 1/32 < 2B$.
     - $\lceil 16B/\varepsilon \rceil < 16B/\varepsilon + 1 \le 2^{(c_0+1)k+4} + 1 \le \frac{65}{64} 2^{(c_0+1)k+4}$ (valid for all $c_0 \ge 0, k \ge 2$ since $2^{(c_0+1)k+4} \ge 64$).
     - $\max(Q_+, Q_-, 1) \cdot \lceil 16B/\varepsilon \rceil < (\frac{65}{64})^2 2^{(2c_0+3)k+7} = \frac{4225}{4096} 2^{(2c_0+3)k+7} < 2^{(2c_0+3)k+8}$, yielding $k' \le \lceil (2 c_0 + 3) k \rceil + 8$ (and $k' \le (2 c_0 + 3) k + 8$ for $c_0 \in \mathbb{Z}_{\ge 0}$), while $2^{-k'} Q_\pm \le \frac{\varepsilon}{16 B}$.
   - Verified `verify.py` Suite 6C now asserts `k_prime <= (2 * c0_orig + 3) * k_orig + 8` on the main randomized WPRG and tests extreme worst-case rounding instances $(c_0, k) \in \{(0, 2), (1, 10), (2, 10), (3, 8)\}$ with exact integer ceiling arithmetic.

2. **Blocker 2 — RESOLVED (Theorem 1(3)(b) statement–proof alignment & clean prose, `PROOF.md` L143, L173–180, §5 item 2; `TARGET.md` L43):**
   - `PROOF.md` L143 and `TARGET.md` L43 now state $w \ge d^{\lceil n/2 \rceil}$ and $M \le \frac{1}{2}(d^{\lceil n/2 \rceil} - 1) \implies W \le 4\varepsilon M$.
   - `PROOF.md` L173–180 cleanly presents the padded-half embedding $x_1 \mapsto (x_1, \mathbf{0})$ into $[d]^{\lceil n/2 \rceil} = [N]$ with exact $a_+ + a_- = W$ for both even and odd $n$, with all draft scratch monologue and redundant remark removed.
   - `PROOF.md` §5 item 2 now explicitly lists Suite 2C (odd-$n$ padded-half ROBP, $n = 3, d = 2, N = 4$).

3. **Blocker 3 — RESOLVED (Theorem 3(2) error statement, `PROOF.md` L33, L241–242, L270; `TARGET.md` L45):**
   - Replaced the garbled *"$(1/2)$-fools ... (at error $2/n$)"* text with the exact statement: for every fixed constant $c > 0$, every standard unweighted PRG that $(2/n)^c$-fools $\mathcal{P}_{n, 2, \infty}$ (in particular at error $2/n$, and surviving `TR26-094` p. 2 convention (2)'s constant-power deviation relaxation) requires seed length $\Omega(\log^2 n)$ by HPV21 Theorem 6.1 and directly by Theorem 1(2) at $W = 1$.

4. **Blocker 4 — RESOLVED (Corollary 2.5(2) Pyne–Vadhan comparison & $s = o(\log^2 n)$, `PROOF.md` L27, L185–188; `TARGET.md` L43):**
   - Restricted $W \ge \exp(\Omega((\log^2 n)/s))$ explicitly to $s = o(\log^2 n)$ (more precisely $s \le c_1 \log^2 n$ for a sufficiently small constant $c_1 > 0$) and $W \le 2^{n^{o(1)}}$.
   - Removed the inaccurate "tightly matching" claim and accurately contrasted Theorem 1(2)'s unconditional lower bound $W \ge 2^{\tilde{\Omega}(\sqrt{\log n})}$ at $s = \tilde{O}(\log^{3/2} n)$ with Pyne–Vadhan's explicit upper-bound weight scale $2^{\tilde{O}(\log^{3/2} n)}$ (`ECCC TR21-019 rev1` Obs. 2.4 & Prop. 3.8, where $m = \tilde{\Theta}(\sqrt{\log n})$ Richardson iterations expand into $n^{O(m)} = 2^{\tilde{O}(\log^{3/2} n)}$ terms, leaving a $\log n$ factor gap in the exponent).

5. **All 5 Minor Polish Items — RESOLVED:**
   - **Minor 1 (`PROOF.md` L29, L195, L205; `TARGET.md` L44):** Replaced $O(\log\frac{1}{B-1})$ with $k = O(\log(B + \frac{1}{B-1}))$, explicit $k := \lceil \log_2(\frac{2B(B+1)}{B-1}) \rceil \ge 4$ and $M_- := \lfloor 2^k \frac{B-1}{2B} \rfloor \in \{1, \dots, 2^{k-1}-1\}$, verifying $1 - 2\rho \in [\frac{1}{B}, \frac{2}{B+1}) \implies B' \in (\frac{B+1}{2}, B]$.
   - **Minor 2 (`PROOF.md` L202, L220, L230):** Tied the $B > 3$ thresholds $\frac{\varepsilon}{2} 2^n > 2^k$ and $|T| \le \frac{\varepsilon}{2} 2^n - 2^k$ explicitly to the $B'$-specific $k \ge 3$, replaced the awkward $0$-fooling wording with exact $\mathbb{E}_\omega[D_0] = 0$, $\mathbb{E}_\omega[D_1] = 1$ (fooling error $\mathbb{E}_{U_n}[D_0] < \varepsilon/2 \le \delta$), and sharpened $k \ge 4, q \ge 5$ at $B = 3$.
   - **Minor 3 (`PROOF.md` L270):** Updated Pyne–Vadhan citation to `CCC 2021 / ECCC TR21-019 rev1, Theorem 1.4 / Theory of Computing June 2026`.
   - **Minor 4 (`PROOF.md` L31, L34, L235, L237, L243, L272; `TARGET.md` L45):** Honestly reframed Theorem 3(3) as a *Sufficient Condition — Corollary of Doron–Goldreich Observation 6*, formulating $\mathcal{D}$-seed-recoverability via closure of $\mathcal{D}$ under pre-composition with $\mathrm{Rec}$ and explicitly citing `TR26-094` p. 5 & fn. 3.
   - **Minor 5 (`PROOF.md` L139, L148, L260, L270, §5; `verify.py` L20):** Added $t := 0$ convention for $n' < L_0$, fixed $(W+\varepsilon)/\varepsilon \ge 1/\varepsilon > 9$, noted $0 \cdot \mathbb{E}_{s \sim \mu_-}[\cdot] = 0$ when $Q_- = 0$, standardized $\mathbf{1}[\widetilde{\omega}(b, u) > 0] = \neg b$, and synced `verify.py` L20 docstring and `PROOF.md` §5.

---

## 2. Full End-to-End Verification Checklist (Pass-2)

### 2.1 Primary-Source Fidelity (`ECCC TR26-094`) & `CHARTER.md` Scope
- Verbatim quotes of `ECCC TR26-094` (June 4, 2026, pp. 1–7) — Eq. (1), p. 2 w.l.o.g. conventions (1)–(4) & class-oblivious remark, Observation 7 (pp. 5–6), and Open Problems 1 & 2 (pp. 6–7): **PASS.**
- Honest scope disclosure (`PROOF.md` L36): explicitly notes Theorem 2 refutes Open Problem 2 unconditionally in Doron–Goldreich's class-oblivious setting (matching Observations 1–7), leaving bounded-weight deweightization for specific uniform circuit or constant-width ROBP classes explicitly open, while Theorem 1 rules out asymptotic seed savings for $W = O(1)$ on $\mathcal{P}_{n, d, w}$ and Theorem 3 refutes Open Problem 1 unconditionally on the natural computational model $\mathcal{P}_{n, 2, \infty}$ (surviving `TR26-094` p. 2 convention (2)). **PASS.**

### 2.2 Theorem 1 (Lemmas 2.1–2.4, Theorem 1(1)–(3), Corollary 2.5)
- **§2.1 Setup (L44–56):** $\mathbf{1} \in \mathcal{P}_{n, d, w}$, $W \le \mathbb{E}[|\omega|] \le \|\omega\|_\infty$, $a_I - b_I = S \ge 1 - \varepsilon > 0 \implies a_I > 0$, $1 - \varepsilon \le W_I \le W$, $0 \cdot H = 0$. **PASS.**
- **Lemma 2.1 (L62–77):** Birkhoff–von Neumann + fractional Kőnig–Egerváry LP duality ($q, r \ge 0$), zero-division safety on $\mathcal{S} \subseteq \mathcal{X} \times \mathcal{Y}$, Jensen on $t \mapsto 2^t$, $N = 1$ edge case. **PASS.**
- **Lemma 2.2 (L81–97):** $\theta_N \in [1/3, 1/2]$ ($N \ge 2$), $\nu \mapsto -\nu$ symmetry, $1 \le |E| \le N$, $m' = \min(|E|, \lfloor N/2 \rfloor) \ge 1$, averaging $\mu_+(E') \ge \theta_N \mu_+(E)$, $|U| = |V| = N - m' \ge N/2$, random bijection extension bound $-\frac{2a_-}{N}$. **PASS.**
- **Lemma 2.3 (L101–108):** Pointwise domination $\nu_{L_1, +}(x_1) \le \sum_{x_2} \nu_{I, +}(x_1, x_2)$, $0 < a_{L_1} \le a_I$, mixture concavity + nonnegativity of $H$, negative part with $b_{L_i} = 0$ edge case. **PASS.**
- **Lemma 2.4 (L112–130):** Single-bucket claim $(\ddagger)$ ($m \le R$, $m > R \implies R \ge 1 \implies m \ge 2 \implies R > 1$, $k_0 = \lfloor R \rfloor \in [1, m-1]$, $k_0/R > 1/2$, $-\ln(1 - 1/R) > 1/R$), Bound 1, and Bound 2 (unique $m_{\max} \ge 0$, dyadic bucket partition, $\sum 2^{-m} < 2$). **PASS.**
- **Theorem 1(1)–(3) (L136–180) & Corollary 2.5 (L182–188):** All parts including width-$2$ alphabet gadget, width-$d^L$ $B_\pi$ ROBP, convexity of $\phi_{c_d}$, monotonicity of $(w_j)$, singleton ROBP ($w \ge d^n$), padded-half ROBP ($w \ge d^{\lceil n/2 \rceil}$) with exact $a_- = 0$ identity, and asymptotic regimes with $s = o(\log^2 n)$ and accurate Pyne–Vadhan comparison. **PASS.**

### 2.3 Theorem 2 (Open Problem 2 Class-Oblivious Refutation & Exact Sharp $B = 3$ Threshold)
- **Part (1) (L195–199, L205–218):** Exact $k = \lceil \log_2(\frac{2B(B+1)}{B-1}) \rceil \ge 4$, $M_- \in \{1, \dots, 2^{k-1}-1\}$, $B' \in ((B+1)/2, B]$, $0$-fooling, complement-closed $\mathcal{D} \ni \mathbf{0}, \mathbf{1}$, feasibility at $n \ge k + 2$, error $\ge \frac{B'-1}{2(B'+1)} \ge \frac{B-1}{4(B+1)}$ for all real $B > 1$. **PASS.**
- **Part (2) (L200–202, L220–231):** Exact $B = 3$ total inversion ($\mathbb{E}_p[D_0] \ge 1/2 \ge \mathbb{E}_p[D_1]$) at $k = 2\lceil\frac{1}{2}\log_2(2/\varepsilon)\rceil \ge 4$, $2^k = 3q + 1$ ($q \ge 5$), complement-closed $\mathcal{D} \ni \mathbf{0}, \mathbf{1}$, $\mathbb{E}_\omega[D_0] = 0$, $\mathbb{E}_{U_n}[D_0] < \varepsilon/2 \le \delta$; and strict inversion at every real $B > 3$ with explicit $B'$-specific $k \ge 3$ thresholds. **PASS.**

### 2.4 Theorem 3 (Open Problem 1 Refutation & Seed-Recoverability Sufficient Condition)
- **Part (1) (L238–240, L246–268):** Exact quantization $\Delta = 2^{-m} \le \varepsilon/8$, rounding error $\varepsilon/16$, $Q_+ > 0$, $k' \le \lceil (2 c_0 + 3) k \rceil + 8$, TV distance $< Q_\pm / 2^{k'} \le \varepsilon/(16 B)$, total compilation error $\le 5\varepsilon/16$ (yielding $\frac{21}{16}\varepsilon < 2\varepsilon$), space $O(k') = O(k)$ and time $2^{O(k)}$ over $(G, \omega)$ matching `TR26-094` p. 2, exact dyadic 1-junta weights $2\alpha, 2\beta$. **PASS.**
- **Part (2) (L241–242, L270):** Instantiation with Pyne–Vadhan (`ECCC TR21-019 rev1`, Thm 1.4 / ToC June 2026) on $\mathcal{P}_{n, 2, \infty}$, width-$2$ permutation ROBPs for $\{0, 1, b, \neg b\}$ padded to length $n$, and $\Omega(\log^2 n)$ lower bound for all $(2/n)^c$-fooling unweighted PRGs ($c > 0$ constant). **PASS.**
- **Part (3) (L243, L272):** Honest sufficient condition extending `TR26-094` p. 5 & fn. 3 via closure of $\mathcal{D}$ under pre-composition with $\mathrm{Rec}$ + Doron–Goldreich Observation 6. **PASS.**

### 2.5 Mechanical Verification, AST Purity & Folder Hygiene
- **Command:** `timeout 60 .venv/bin/python -W error -u targets/doron-goldreich-tr26-094-wprg-deweight/verify.py` -> exit code `0`, all 6 `[PASS]` lines + `PASS`.
- **AST purity:** All 799 lines inspected; strictly pure stdlib (`__future__`, `ast`, `itertools`, `math`, `pathlib`, `random`, `fractions.Fraction`; only `math.factorial` used from `math`), zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, self-checking AST guard + 8 negative self-tests. **PASS.**
- **Folder hygiene:** Non-recursive `ls -la targets/doron-goldreich-tr26-094-wprg-deweight` contains only `AUDIT.md`, `notes/`, `PROOF.md`, `TARGET.md`, `verify.py` (zero stray PDFs/TeX/scratch files). **PASS.**

---

## 3. Final Verdict

**PASS.** Ready for Gate 3 final novelty check and Gate 5 coordinator verification (`CHARTER.md`).
