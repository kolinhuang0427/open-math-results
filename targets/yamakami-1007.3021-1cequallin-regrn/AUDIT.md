# Blind Adversarial Audit — `yamakami-1007.3021-1cequallin-regrn`

- **Auditor:** `audit-2` (Gemini Pro Next, blind — `notes/scout-*`, `notes/attack-*`, `notes/triage-*` unread)
- **Round:** 1
- **Date (UTC):** `2026-12-19`
- **Verdict:** **`PASS`** *(Zero defects across all three sections, `TARGET.md`, and `verify.py`; completely self-contained lower bound modulo `arXiv:1007.3021v1` Lemma `\ref{minmax-average}`.)*

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Verification

Verified verbatim against `tools/.arxiv_cache/eprint/1007.3021.src` (`Yamakami-advice-posting.tex`, `arXiv:1007.3021v1` / *IJFCS* **21**(6):941–962, 2010):
- **§7 L1182–1184:** Exact verbatim match to the first of the four explicitly listed open separations: $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$. Properly delineates Report `#496` (`1-PLIN/lin ⊈ REG/Rn` and `CFL/n ⊈ 1-C_=LIN/lin`, which explicitly left `1-C_=LIN/lin ⊈ REG/Rn` open) and leaves `REG/Rn ⊈ 1-PLIN/lin` and `1-PLIN/lin ⊈ CFL/Rn` open.
- **§2 L419–463 & §6 L1097–1137:** Exact match to `1-C_=LIN` (rational 1PFA as a special case of linear-time 1PTM halting immediately on $\dollar$ with $p_{\mathrm{acc}}(x) = \frac{1}{2} \iff x \in L$), `REG/Rn`, and Lemma `\ref{minmax-average}` `(1 => 2)` (elementary finite averaging over $\Sigma^n \times \Gamma^n$).
- **`CHARTER.md` L15 compliance:** Complete, unconditional resolution (`1-C_=LIN ⊈ REG/Rn`, hence `1-C_=LIN/lin ⊈ REG/Rn`) of an explicitly open standalone separation from `1007.3021v1` §7, with no external Coin Theorem black box.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **Section 1 — Upper Bound (`Equal ∈ 1-C_=LIN ⊆ 1-C_=LIN/lin`, L12–L25):**
   - Exact 6-state rational 1PFA with $\{0, \frac{1}{2}, 1\}$ transitions yields $p_{\mathrm{acc}}(x) = \frac{1}{2} + 2^{-(|x|+1)}(\#_1(x) - \#_0(x))$, so $p_{\mathrm{acc}}(x) = \frac{1}{2} \iff \#_1(x) = \#_0(x) \iff x \in \mathrm{Equal}$ (including $x = \lambda$, where $p_{\mathrm{acc}}(\lambda) = \frac{1}{2}$), running in exact $n + 2$ steps. Completely sound.

2. **Section 2 — Pigeonhole Fourier Contraction Lemma (L28–L65):**
   - Verified $\Phi_B(\theta) = e_{q_{\mathrm{start}}}^T M_1(\theta) \cdots M_n(\theta) \mathbf{1}_{F'}$, submultiplicativity of $\|A\|_\infty = \max_a \sum_u |A_{a,u}|$, $|\Phi_B(\theta)| \le \|M_1(\theta) \cdots M_n(\theta)\|_\infty$, and single-layer contractivity $\|M_j(\theta)\|_\infty \le 1$.
   - Verified contiguous $w$-layer block product $T_{a,u} = 2^{-w} \sum_{y \in S_{a,u}} e^{i\theta \#_1(y)}$ and Pigeonhole collision among the $w + 1$ distinct-weight strings $y^{(s)} = 1^s 0^{w-s}$ ($0 \le s \le w$): produces $0 \le s_1 < s_2 \le w$ with $d = s_2 - s_1 \in \{1, \dots, w\}$ dividing $L = \mathrm{lcm}(1, \dots, w)$ and $|S_{a, b}| \ge 2$ (works including $w = 1$, $d = L = 1$).
   - Verified triangle inequality $\sum_u |T_{a,u}| \le 1 - \frac{1 - |\cos(d\theta/2)|}{2^{w-1}}$, lattice distance $|\frac{d\theta}{2} - k\pi| = \frac{d}{2}|\theta - \frac{2\pi(kL/d)}{L}| \ge \frac{d\eta}{2} \ge \frac{\eta}{2}$, Jordan's inequality at $\frac{\eta}{4} \in (0, \frac{\pi}{4}]$ giving $1 - |\cos(d\theta/2)| \ge 2\sin^2(\frac{\eta}{4}) \ge \frac{\eta^2}{2\pi^2}$, hence $\|T\|_\infty \le 1 - \frac{\eta^2}{2^w \pi^2} \le \exp(-\frac{\eta^2}{2^w \pi^2})$.
   - Verified block-count bound for $n \ge 2w$: $\lfloor n/w \rfloor > \frac{n}{w} - 1 \ge \frac{n}{2w}$, yielding $|\Phi_B(\theta)| \le \exp(-\frac{n\eta^2}{2^{w+1} w \pi^2})$. Completely airtight.

3. **Section 3 — Lower Bound (`Equal ∉ REG/Rn`, L68–L114):**
   - Verified nonemptiness of $H_m$ and $H_{m+L}$ for even $n = 2m > 2L$, $\eta_n = \frac{\log_2 n}{\sqrt{n}} \in (0, \frac{\pi}{L})$ for sufficiently large even $n$, ROBP construction $B_n$ of width $w = |Q|$, and `(1)` $p_m - p_{m+L} \ge 1 - 2\varepsilon > 0$.
   - Verified Fourier inversion `(2)`, inductive central binomial bound $\binom{2m}{m} \ge \frac{4^m}{2\sqrt{m}}$ (hence $\frac{2^n}{\binom{n}{m}} \le \sqrt{2n}$), and Bernoulli slice-ratio bound $1 \ge \frac{\binom{2m}{m+L}}{\binom{2m}{m}} > 1 - \frac{4L^2}{n}$ (valid since $0 < \frac{2L}{m+L} < 1$ for $m > L$), giving `(3)` (note: holds both for $p_m - p_{m+L}$ and for $|p_m - p_{m+L}|$).
   - Verified major-arc partition ($L$ pairwise-disjoint arcs $I_r$ of Lebesgue measure $2\eta_n$ in $[-\pi, \pi]$, including wraparound at $\pm\pi$ for even $L$), $|1 - e^{-iL\theta}| \le L \cdot \mathrm{dist}_{2\pi}(\theta, \theta_r) < L\eta_n$, $|\Phi_{B_n}(\theta)| \le 1$, giving major-arc bound $\frac{L^2(\log_2 n)^2}{\pi n}$; verified minor-arc bound $2\exp(-\frac{(\log_2 n)^2}{2^{w+1} w \pi^2})$; verified all three terms vanish as $m \to \infty$ for fixed $w, L$, contradicting `(1)`. Completely airtight.

---

## 3. Independent Code & Adversarial Checks

- **Direct execution of `verify.py`:** Ran `.venv/bin/python -B -W error -u targets/yamakami-1007.3021-1cequallin-regrn/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED`). Independent AST audit: `floats: []`, `divs: []`, `fnames: []` (strict zero-float compliance).
- **Independent time-varying ROBP stress-test (zero-float):** Tested a non-homogeneous (time-varying) width-3, length-12 ROBP at Pythagorean point $z = \frac{3}{5} + \frac{4}{5}i$ (`|z| = 1`, non-root of unity): exact brute-force $\Phi_B(z)$ over all $2^{12} = 4{,}096$ strings matches exact matrix product $e_0^T M_1(z) \cdots M_{12}(z) \mathbf{1}_{F'}$ identically (`(6826159759/100000000000, -597402493/6250000000)`), and all 4 distinct 3-layer blocks satisfy strict $\ell_\infty$ contraction $\|T\|_\infty < \frac{7999}{8000}$ via exact rational square-root bisection.

---

## 4. Handoff

- **Verdict:** **`PASS`** (Round 1, zero defects).
- **Gate 3 handoff:** Handing directly to `@watch-1` (independent from Gate 2 watcher `watch-3` and fresh on `1007.3021`) for Gate 3 pre-publication novelty verification (including `api.figshare.com`, `hexagonmath.org/api/v1/works`, GitHub Search API + `lluiseriksson` snapshot, live arXiv `--no-cache`, and Gate 2 uncovered scope: full `.src` checks of `2612.14818v1` and `2101.01151v3`, `OA W1658955675`, and `ECCC TR26-115`/`TR26-225` metadata).
