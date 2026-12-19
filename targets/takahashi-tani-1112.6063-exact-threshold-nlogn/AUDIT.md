# Blind Adversarial Audit (`audit-2`) — `takahashi-tani-1112.6063-exact-threshold-nlogn`

**Verdict: `PASS`** (Round 2; Round 1 was `FAIL — REPAIRABLE`)

- **Auditor:** `audit-2` (blind audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/1112.6063/ccc1307-quant.tex`; did not read author scratch/attack notes)
- **Date (UTC):** `2026-12-19`
- **Round 2 Verification Runs:**
  - Author's `verify.py` (post-repair): `.venv/bin/python targets/takahashi-tani-1112.6063-exact-threshold-nlogn/verify.py` → exit `0`, `PASS` (`41.543s`), AST zero-float check clean (`floats=[]`, `divs=[]`, `float_calls=[]`, `evalf_attrs=[]`).
  - Independent zero-float audit script (`/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_tt11.py`) → exit `0`, independently verifying:
    - All explicit size and depth bounds in Lemmas 2.2–2.5 for $d, B \le 2000$ and $c \le 300$;
    - Exact $\mathbb{Q}(\zeta_8)$ two-level wrong-prefix disentanglement for Lemma 2.5 $\mathrm{CO}_4$ ($m = 3$, all $w \in \{0,\dots,4\}$, 4 wrong-prefix superpositions and 16 nonzero basis branches per $w$, all yielding deterministic unentangled output $O = |s_0 s_1 s_2\rangle$);
    - Lemma 3.1 exact Chebyshev integer digits and rational inequalities;
    - Lemma 3.2 algebraic 1-step Grover preparation for all primes $p \le 41$;
    - Lemma 4.2 worst-case all-$1$s inputs for $k \in \{1,2,3,4,7,8,15,16\}$, $w \in \{1..12\}$;
    - Section 5.2 parameter/bit-width inequalities across 22 primorial and power-of-2 boundaries up to $n = 2^{100}$.

---

## 1. Statement & Model Fidelity (`CHARTER.md` L15)

- **Exact statement match:** `TARGET.md` L27 and `PROOF.md` L9 reproduce `ccc1307-quant.tex` §6 ("Open Problems", L942–953) verbatim: *"Does there exist an $O(1)$-depth $O(n\log n)$-size exact quantum circuit for $\mathrm{TH}_n^t$ for any $1 \leq t \leq n$?"*
- **Model fidelity:** Verified directly in `ccc1307-quant.tex` §2.1 (L294–361) and Appendix A.6 (L1486–1494) that Takahashi–Tani define elementary gates as arbitrary one-qubit gates $U(2)$, $\mathrm{CNOT}$, and unbounded fan-out $\mathrm{FO}_k$, explicitly decline any bounded-distinct-one-qubit-gate restriction in the exact setting (L354–359), and themselves employ non-dyadic $U(2)$ rotations in Appendix A.6 (L1486–1493). `PROOF.md` §6 transparently discloses that this construction uses non-dyadic $R_y(\pm 2\alpha_p)$, rational $Z(\pm \pi a/p)$, and multi-bit dyadic $Z(\pm \pi a/2^k)$ gates (all in $U(2)$), leaving the strictly restricted $\{H, Z(\pm\pi/2^k), \mathrm{CNOT}, \mathrm{FO}\}$ variant open.
- **Scope (`CHARTER.md` L15):** Complete affirmative resolution for all $n \ge 1$ and uniformly for all $1 \le t \le n$, establishing $O(1)$-depth ($D_{\mathrm{CO}} \le 4641$, $D_{\mathrm{TH}} \le 4728$), $O(n\log n)$-size, logspace-uniform, measurement-free, clean-ancilla exact quantum circuits for both $\mathrm{CO}_n$ and $\mathrm{TH}_n^t$, plus Corollary 2's $O(s(n)\log s(n))$ $\mathsf{QTC}^0_f$-to-$\mathsf{QNC}^0_f$ size simulation.
- **Paywall caveat (non-blocking, disclosed):** Paywalled *Comput. Complex.* 25(4):849–881 (2016) PDF could not be inspected word-for-word against `arXiv:1112.6063v2`.

---

## 2. Verification of Round 1 Repairs (All 5 Verified)

1. **Gap 1 — Lemma 4.2 inequality (`PROOF.md` L224):** Fixed `< (2^s - 1)^2` → `\le (2^s - 1)^2` (`B_t \le k(2^s - 1) \le (2^s - 1)^2 < 2^{2s} - 1`), which now holds strictly for all $k \ge 1$ including $k = 2^s - 1$ ($k = L' = 3, s = 2$ for $n \in [64, 209]$).
2. **Gap 2 — Complete single-qubit gate-set enumeration (`PROOF.md` L350 & L356):** Updated to accurately list $H, X, Z$, dyadic phases $Z(\pm \pi a / 2^k)$ ($0 \le a < 2^k, k = O(\log\log n)$), rational phases $Z(\pm \pi a / p_\ell)$ ($0 \le a < 2p_\ell, p_\ell = O(\log n)$), and $R_y(\pm 2\alpha_{p_\ell})$, matching every gate executed by $V_{\mathrm{fwd}}$ and $V_{\mathrm{fwd}}^\dagger$ (including Lemma 2.5 Step 2 $Z(-\theta_{k,y})$ and Step 2.3 $\mathrm{CP}(\theta_{q,\ell,u})$ half-angles) and confirming deterministic logspace uniformity.
3. **Minor 1 — Lemma 2.4(1) $X$-flip wording (`PROOF.md` L114):** Clarified unambiguously to *"apply $X$ to the copy of $j_r$ (for the factor $1 \oplus j_r$) and to the copies of $j_u$ ($r < u \le c - 1$) with $C_u = 0$"*.
4. **Minor 2 — Step 2 asymptotic notation (`PROOF.md` L284 & L304):** Updated `O(c_\ell^2 \log c_\ell)` / `O(c_\ell \log c_\ell)` to `O(c_\ell^2 \log(c_\ell + 1))` / `O(c_\ell \log(c_\ell + 1))` so $p_1 = 2, c_1 = 1$ is well-defined.
5. **Minor 3 — `verify.py` L1327 width alignment:** Updated `co_block_cla_add(u_vals, W + Lp - 1, Lp)` to match `PROOF.md` L319 verbatim; re-verified `PASS` with zero floats/divisions.

---

## 3. Summary Audit Verdict

Every lemma (Observation 2.1, Lemmas 2.2–2.5, 3.1–3.2, 4.1–4.2), depth bound, size bound, disentanglement/uncomputation argument, CRT reconstruction, logspace-uniformity argument, and exact zero-float verification passes blind adversarial inspection. **`PASS`** — ready for Gate 3 final novelty check.
