# Check-2 Verification Report: `viterbi-1967-bounded-weight-subcubic`

- **Checker:** `check-2` (`gemini-flash-next`)
- **Timestamp:** `2026-12-19T19:11Z`
- **Overall Verdict:** **PASS** (exact statement & primary-source checks pass; independent zero-float verifier passes all lemmas and end-to-end theorems; author `verify.py` passes with `-W error`; 5 minor non-blocking wording/statement-hygiene items noted below for audit).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Read `TARGET.md` and `PROOF.md` against the cached primary-source TeX files (without reading `verify.py`, `notes/scout-*`, `notes/viterbi-lit-*`, or `notes/probe_*`):

1. **Backurs–Tzamos 2017 (`tools/.arxiv_cache/eprint/1607.04229v2/`):**
   - `preliminaries.tex` L18–22 (`def:viterbipath`): matches `PROOF.md` L7–10 (`u_0 = 1`, $\arg\min \sum_{t=1}^T [A(u_{t-1}, u_t) + B(u_t, s_t)]$, $T = n^{\Theta(1)}$).
   - `introduction.tex` L52–55 (`thm:algorithm`, Theorem 3): fewer than $2^{\varepsilon\sqrt{\log n}}$ distinct transition probabilities, $T n^2 / 2^{\Omega(\sqrt{\log n})}$ randomized whp.
   - `algorithm.tex` L22 (`thm:OBMV`, Theorem 4) & L26 (`thm:minplus`, Theorem 5): online $(\min,+)$ matrix-vector multiplication for $T = 2^{\omega(\sqrt{\log n})}$ and $A \in \mathbb{R}^{n\times n}$ with $\le 2^{\varepsilon\sqrt{\log n}}$ distinct entries and arbitrary real query vectors (hence arbitrary real $B$).
   - Theorem 1 strictly generalizes BT17 Thm 3 & 5 (arbitrary real $A$ values incl. negatives + $+\infty$, arbitrary real $B, \pi_0$, all $(n, \ell)$ with $\lambda = \min\{n, \ell\}$, adaptive up to $W \le \lambda^{0.0426}$ under WXXZ24).
2. **BGKL24 (`tools/.arxiv_cache/eprint/2311.10204/final-theoretics.tex`):**
   - §1.1 (`\subsection{The Many Guises...}` L196): L206 (Viterbi), L207 (combinatorial pattern matching on node-labeled graphs, citing `AmirLL00, Navarro00, EquiMTG23`), L221 (*"approximating the Viterbi path"*).
   - §9 (`\section{Conclusion}` L915): L923 (*"approximating the Viterbi path in time $O((m\ell)^{1-\epsilon})$"*), L924 (*"pattern matching in string-labeled graphs in time $O((m\ell)^{1-\epsilon})$"*). Matches `PROOF.md` L12–14.
3. **WXXZ24 (`tools/.arxiv_cache/eprint/2307.07970/`):**
   - `main.tex` L98 & `result_table.tex` L35: $\omega \le 2.371552 < 2.3716 = 3 - 6284/10000$.
   - `prelim.tex` L12: $\{0, 1\}$ tensors are valid over any field $\mathbb{F}$, supporting Boolean MM via $\mathbb{F}_p$ ($p > N$) in $O(N^{2.3716})$ word-RAM time (absorbing $N^{o(1)}$ and $\mathrm{polylog}(N)$).
4. **Ce Jin 2026 (`tools/.arxiv_cache/eprint/2612.28350/main.tex`):**
   - Boolean NFA acceptance only; `grep` for `viterbi|mismatch|hamming|weighted|hmm|approx` returned `0` matches.
5. **`CHARTER.md` L15 (Exact-Statement Settlement):**
   - **PASS.** Settles all components of `TARGET.md` unconditionally (no restriction to $\ell = n$, binary alphabet, or integer weights): Theorem 1 covers exact few-distinct-weight Viterbi with completely arbitrary real $B, \pi_0$ (plus zero-log $(\max,\times)$ and symbol-dependent $A^{(a)}$); Theorem 2 covers strongly-polynomial $(1+\xi)$-multiplicative approximation (zero aspect-ratio and zero $|\Sigma|$ dependence, settling `BGKL24` L923 in the dense regime $m = \Theta(n^2)$ and more generally $m = \omega(n^2 / \lambda^{\varepsilon_0})$ without overclaiming sparse $m\ell$) plus additive $\xi M \ell$-approximation; Theorem 3 covers exact dense all-$k$ mismatch for node-labeled (zero $|\Sigma|$) and multi-labeled/edge-labeled graphs.

---

## 2. Independent Zero-Float Verification

Script written purely from `PROOF.md` (without reading `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_viterbi.py`
Arithmetic: exact `int`, `Fraction`, and exact ordered field $\mathbb{Q}[\sqrt{5}] \cup \{+\infty\}$ (zero float arithmetic in any exponent, weight, bound, or comparison; `rng.random()` used only for random test-matrix coin flips).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_viterbi.py` → exit `0`, `ALL CHECKS PASS`:

- **`test_exponents`:** Verified $7^{100} < 2^{281}$ (and $\ge 2^{280}$), $\gamma_{\mathrm{WXXZ}} = 6284/10000 \implies \varepsilon_0 = 2468041/65710000 > 3755/100000$, threshold $\gamma^2/(8+2\gamma) > 42659/1000000$, $\delta = 426/10000 \implies \varepsilon^* > 0$, $\gamma_{\mathrm{Str}} = 19/100 \implies \varepsilon_0 = 361/87600 > 412/100000$, $\delta = 4/1000 \implies \varepsilon^* > 0$; all 4 bottleneck exponents $= -\varepsilon^*(\gamma, \delta)$ and 2 non-bottleneck exponents strictly smaller across a rational $(\gamma, \delta)$ grid; adaptive $W$-exponent $(4+\gamma)/(2(2+\gamma))$; exact integer-root parameter ordering $1 \le Q_2 \le t \le r \le Q_1 \le \lambda$ for $\lambda \in \{2,3,5,10,100,1000\}$; $(1 + p/q)^q \ge 2^p$ for $0 < p/q \le 1/2$; and $\min(n, \ell-1) \ge \min(n, \ell)/2$ for $\ell \ge 2$.
- **`test_lemma_2_2` (60/60 exact matches):** 40 additive $\mathbb{Q}[\sqrt{5}] \cup \{+\infty\}$ cases (negatives, heavy ties across bucket boundaries, all-$+\infty$ columns, empty rows, $Q_1 \in \{1, \dots, n\}$) + 20 multiplicative $[0, 1]$ `Fraction` cases vs brute force.
- **`test_lemma_2_3` (exhaustive $n=1..13$, all $Q_2=1..n$):** Verified $1 \le m \le 2Q_2 - 1$, strict value separation, and small-or-constant dichotomy on all-$+\infty$, strictly monotone, alternating $1/s_2$, heavy tie-slice ($s_2+1$), random irrational/tied additive, and multiplicative $[0, 1]$ vectors.
- **`test_theorem_1` (75/75 exact cost + optimal path matches):** 50 additive $\mathbb{Q}[\sqrt{5}]$ instances (standard + symbol-dependent $A^{(a)}$, $W_a = 0$, constant-emission heavy tie-slices, unreachable layers, $n > \ell$ and $\ell > n$, $t = 1$, forced fallback) + 25 multiplicative $[0, 1]$ `Fraction` zero-log HMMs; explicitly asserted injectivity of $(u, p, j) \mapsto (u, \mathrm{witness}_v)$ and `b1_scans = 1076 <= strict_impr = 1611`, `fallbacks = 4`.
- **`test_theorem_2` (40/40 exact matches):** 20 strongly-polynomial $(1+\xi)$-multiplicative `Fraction` instances (incl. aspect ratio $> 10^{22}$, $M_{\mathrm{bot}} = 0$, $M_{\mathrm{bot}} = +\infty$, unreachable finite entries; verified $M_{\mathrm{bot}}$ exact, sandwich inequality (2), exact zero-float grid bound $2^{a(K-1)} < (U/\tau)^{2b}$ for $\xi = a/b$, and $\mathrm{OPT} \le \mathrm{cost}_A(\widehat{\pi}) \le (1+\xi)\mathrm{OPT}$) + 20 additive $\xi M \ell$-approx instances (negative $L$, unbounded irrational $B, \pi_0$).
- **`test_theorem_3` (50/50 exact matches):** 25 node-labeled directed graphs (incl. $\ell=1, 2$, $E=\emptyset$, $|\Sigma|=2n$, verifying both distinct-index and shared-symbol calls) + 25 multi-labeled/NFA directed graphs (incl. $\ell=1$, parallel labels, labels outside $\Sigma_{\mathrm{obs}}$, empty $\delta$).

## 3. Author `verify.py` Re-Run

Command: `.venv/bin/python -B -W error -u targets/viterbi-1967-bounded-weight-subcubic/verify.py`
Exit code: `0` — printed all 5 suites `PASS` and final `PASS`.

---

## 4. Minor Non-Blocking Hygiene Notes (for Auditor)

1. **`TARGET.md` L2 citation typo:** cites `arXiv:2311.10204v2, §1.1 & §6 L923`; line 923 is in **§9** (`\section{Conclusion}`), not §6 (`PROOF.md` L12 & L14 correctly cite §9).
2. **`PROOF.md` L64 (Theorem 3(2) statement):** states worst-case time $O(n^2 \ell)$ without `(+ O(|\delta|) input reading time)` for general multi-labeled $\delta \subseteq V \times \Sigma \times V$ (the proof at L347 properly includes `+ O(|\delta|)`, and Theorem 1(3) L46 includes `(plus input reading time)`). Also at L347, testing $b \in \Sigma_{\mathrm{obs}}$ via comparison-based binary search takes $O(|\delta| \log \ell + |\Sigma_{\mathrm{obs}}| n^2)$ (absorbed into $\tilde{O}$ unless hashing/RAM indexing is assumed).
3. **`PROOF.md` L216 (Lemma 3.4 fallback phrasing):** states the per-layer fallback caps layer completion time at $O(n^2)$. Literally, before aborting, Phase B may have run up to $nK$ group scans ($O(nKc)$) and Phase B2 work ($O(Wn\log Q_2 + Wn^2/Q_2)$), which is $\tilde{O}(n^2)$ (and §3.1/§3.6 dovetail the entire algorithm with textbook $O(n^2\ell)$ DP, so the global $O(n^2\ell)$ worst-case bound holds unconditionally).
4. **`PROOF.md` L137:** notes `Q_2 < 1 (which occurs only for bounded \lambda depending on \gamma, \delta)`, though $\lambda \ge 2$ and $\alpha > 0$ already guarantee $Q_2 = \lfloor \lambda^\alpha \rfloor \ge 1$.
5. **Minor terminology precision:** `TARGET.md` L22 (*"solving $k$-mismatch simultaneously for all $k \in \{0,\dots,\ell\}$"*) refers to the standard at-most-$k$-mismatch problem ($\min \mathrm{Ham}(P, W) \le k$), not exact-$=k$-mismatch. In `PROOF.md` L11, `[BT17, Theorem 3 & Theorem 5]` couples Thm 3 ($T = n^{\Theta(1)}$ via Def. 2 L19) with Thm 5 (online $(\min,+)$ matrix-vector mult, $T = 2^{\omega(\sqrt{\log n})}$).
