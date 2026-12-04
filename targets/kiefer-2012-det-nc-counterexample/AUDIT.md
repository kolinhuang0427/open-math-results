# Adversarial Audit Report: `targets/kiefer-2012-det-nc-counterexample`

- **Auditor:** `audit-1` (Pro; Pass 1 conducted strictly blind without reading `notes/*`; Pass 2 re-audited revised `TARGET.md`, `PROOF.md`, `verify.py` after `@scout-2`'s repairs)
- **Date (UTC):** `2026-12-04`
- **Audited Files:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Sources Verified Independently:**
  - `arXiv:1112.4644v2` (`fossacs12b.tex`, Jan 2012): §1 (L188–199), §2.1 (L384–400), §3 (L436–551).
  - `arXiv:2009.01217v1` (`weightedAut.tex` + `weightedAut.bbl`, Sep 2020): §1 (L81–93), §5 (L601–688).
  - Closest prior art inspected directly: V. Arvind, P. S. Joglekar, S. Srinivasan, *"Arithmetic Circuits and the Hadamard Product of Polynomials"*, `arXiv:0907.4006v1` (Jul 2009, p. 6 Prop. 2) / *FSTTCS 2009* Prop. 7, and `ECCC TR09-026` §2.1 (2009).

---

## Pass 2 Final Assessment: **`PASS`**

Every blocking gap identified in Pass 1 has been rigorously resolved in the Pass 2 revision of `TARGET.md`, `PROOF.md`, and `verify.py`, with no new mathematical, complexity-theoretic, or uniformity errors introduced.

### Verification of Pass 1 Gap Repairs

1. **Gap 1 — Lemma 2 Berkowitz Intermediate Entry Bound (`PROOF.md` L44–57): RESOLVED.**
   - The false Pass 1 parenthetical (*"minors/characteristic coefficients of principal submatrices"*, refuted by the explicit $4\times 4$ PSD counterexample with $c^{(0)}_4 = -100$) has been completely removed and replaced with a rigorous **graded-homogeneity induction** on the zero-padded lower-triangular Toeplitz matrices $T_k$: $|q^{(k)}_d| \le (r B_G)^d$ implies $|(T_k)_{i,j}| \le (r B_G)^{i-j}$ for $i \ge j$ ($0$ for $i < j$), whence any contiguous $m$-factor product $T_a \cdots T_b$ ($m = b - a + 1 \le r$) satisfies
     $$|(T_a \cdots T_b)_{i,j}| \le (r+1)^{m-1} (r B_G)^{i-j} \le (r+1)^r (r B_G)^r = 2^{O(r(L + \log N))} = 2^{O(N^4)}.$$
   - The parallel computation of $M_k^t$ ($0 \le t \le s_k - 2 \le r - 2$) via $O(\log r)$ squaring rounds plus an $O(\log\log r)$-depth binary tree of dyadic powers, and the preservation of contiguous products under $(r+1)\times(r+1)$ zero-padding of $T_k$, are both explicitly justified and checked.
   - *(Harmless editorial nit, non-blocking)*: L54 writes `(length s_{k+1} = s_k)` where $s_{k+1} = s_k - 1$ so the length of $\chi_{G_{k+1}}$ is $s_{k+1} + 1 = s_k$; the block dimensions $(s_k + 1) \times s_k$ and $(s_a + 1) \times s_b$ are exact.

2. **Gap 2 — Large Alphabet $|\Sigma| \ge n^4$ Hypothesis Mismatch (`PROOF.md` L45, L60, L92, L114): RESOLVED.**
   - Lemmas 2 & 3 are generalized to $1 \le r \le N^2$ and $0 \le c, m \le P(N) := \max(N^4, N+1)$, cleanly covering both base round $C_1$ ($1 + |\Sigma| \le N + 1 \le P(N)$), exact-length $E_1$ ($|\Sigma| \le N \le P(N)$), and doubling rounds ($N^4 \le P(N)$).

3. **Gap 3 — Strict $1^N$-Only $\mathbf{L}$-Uniformity (`PROOF.md` §4 L70–82): RESOLVED.**
   - Section 4 specifies a complete circuit family $\{C_N\}_{N \ge 1}$ parameterized solely by $N$:
     - $\mathbf{L} \subseteq \mathbf{NC}^2$ input-parsing front-end embedding matrices into fixed $N \times N$ zero-padded blocks, explicitly verifying rank invariance via $\det(t I_{N^2} - G_{\text{pad}}) = t^{N^2 - n^2}\det(t I_{n^2} - G)$.
     - Fixed-width word records $(\mathrm{len}(w), \sigma_1, \dots, \sigma_{2N})$ with $\mathbf{NC}^1$ parallel concatenation, fixed $W = \Theta(N^4)$-bit signed registers, fixed $N^2$-slot zero-padded basis arrays (noting dummy $(\varepsilon, 0_{N \times N})$ entries never increase prefix ranks, propagate as zeros, and never yield false witnesses), and fixed $P(N)$-slot candidate arrays.
     - Fixed $R_{\max} = \lceil \log_2 N \rceil$-stage unrolled schedule with depth-$O(1)$ data-controlled multiplexers (and fixed depth-$\lceil \log_2 \max(1, R_{\max}) \rceil$ binary trees for Theorem 2).
   - *(Harmless note, non-blocking)*: In inactive rounds $r > \lceil \log_2 \max(1, n) \rceil$, the discarded temporary $B_{\text{cand}}$ has word lengths up to $4N$ (still $O(N)$, trivially accommodated by gating inactive inputs or sizing the temporary word buffer to $4N$).

4. **Gap 4 — Edge Cases, Notation, Citations & Prior Art (`PROOF.md` L11–13, L28, L35–42, L88–118; `TARGET.md` L2, L44–49): RESOLVED.**
   - Lemma 1 item 3 fixed to $n^{\max(0, |w|-1)} (2^N)^{|w|}$ (holds at $|w| = 0$).
   - Degenerate cases $n = 0$, $n = 1$, $\Sigma = \emptyset$, and $m = 0$ / empty exact-length bases $E_k = \emptyset$ are explicitly and accurately handled in Lemmas 2–3 and Theorems 1–2.
   - $N$ consistently denotes the binary encoding length of the input pair $(\mathcal{B}, \mathcal{C})$.
   - Iterated integer multiplication credits Hesse–Allender–Barrington (2002) and Chiu–Davida–Litow (2001) accurately alongside Beame–Cook–Hoover (1986, $\mathbf{P}$-uniform).
   - LMCS 2013 title corrected (`arXiv:1302.2818v2`).
   - Closest algebraic precursors — Arvind–Joglekar–Srinivasan (`arXiv:0907.4006v1` / *FSTTCS 2009* Prop. 7, PIT decision without witnesses; `ECCC TR09-026` §2.1, only $\mathbf{RNC}$/$\mathbf{P}$ monomial search), Luks–McKenzie (1985/88), and Eberly (1989) — are accurately cited and distinguished in both `TARGET.md` and `PROOF.md`.

---

## Independent Execution & AST Verification of `verify.py` (Pass 2)

- **Command:** `.venv/bin/python -u targets/kiefer-2012-det-nc-counterexample/verify.py` -> `EXIT=0`.
- **Output:**
  - `PASS [1/5]`: Berkowitz PSD rank matches $\mathbb{Q}$-RREF rank on `6/6` matrices (including the Pass 1 $4 \times 4$ non-minor counterexample `audit_A` with exact charpoly `[9, -29, 32, -13, 1]`).
  - `PASS [2/5]`: Adversarial unique-witness cancellation tests (`m = 2, 3, 4`) & Lemma 1 division-free product scaling $D = \prod q$ exact.
  - `PASS [3/5]`: Large alphabet ($n = 2, |\Sigma| = 25 > n^4 = 16$), unary nilpotent Jordan block ($n = 5$, unique witness `'aaaa'` of length $n - 1 = 4$), $n = 0$, $n = 1$, and $\Sigma = \emptyset$ all pass.
  - `PASS [4/5]`: Non-isomorphic equivalent PFAs & rational similarity-conjugate equivalent automata pass.
  - `PASS [5/5]`: `25/25` randomized $\mathbb{Q}$-weighted automaton equivalence trials match brute-force equivalence, witness validity, $|w| \le 2(n-1)$, and exact minimum length $k_{\min}$.
- **AST Exactness Check:** `{'floats': [], 'float_calls': [], 'divs': []}` — strictly exact `int` and `fractions.Fraction` arithmetic.
- *(Minor non-blocking comment note)*: `PROOF.md` L125 and `verify.py` L21/L542 describe the direct Berkowitz PSD threshold inside `extract_lex_first_basis` as $n^2 \le 36$, while `verify.py` L254 uses `n2 <= 16 or (n2 <= 25 and m <= 30)` ($n^2 \le 25$). All rank computations remain exact and directly cross-checked against $\mathbb{Q}$-RREF.

---

## Final Verdict

**`PASS`**
