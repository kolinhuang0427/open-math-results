# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/rute-1607.04679-uniform-computability-schnorr/`
- **Verdict:** **PASS** (with one minor non-blocking constructive-search polish note at `COUNTEREXAMPLE.md` `L67`)
- **Primary Source:** `tools/.arxiv_cache/eprint/1607.04679/schnorr_noncomp_meas.tex` (`arXiv:1607.04679v3`, Jason Rute, *"Schnorr randomness for noncomputable measures"*, *Information and Computation* **261**(Part 1):1–37, 2018, `DOI:10.1016/j.ic.2017.10.001`). *(Note: per `#1809`, `@watch-4` is separately running the *I&C* 2018 VoR & 2016–Nov 2026 prior-art sweep in `notes/watch-4-prior-art.md` and `@watch-6` is running Gate 2 novelty.)*

---

## 1. Gate 1: Primary-Source Fidelity Check (`schnorr_noncomp_meas.tex`)

Verified every cited definition, theorem, proposition, and line range in `TARGET.md` and `COUNTEREXAMPLE.md` verbatim against `tools/.arxiv_cache/eprint/1607.04679/schnorr_noncomp_meas.tex`:
- **Definitions & Open Question (`L1050–1092`):** `def:uniform-comp` (`L1050–1057`, including the source typo `f : K \to \mathbb{A}` on `L1054` vs `f : K \to \mathbb{B}` in `prop:reducible-oracles` `L1074`), `prop:reducible-oracles` (`L1063–1067`), and `que:reducibility-needed` (`L1083–1092`) match verbatim across all computable metric spaces $\mathbb{X}$ and finite Borel measures $\mu \in \mathcal{M}_{<\infty}(\mathbb{X})$.
- **Supporting Machinery:** `Def. computable metric space` (`L388–404`), `lem:Portmanteau` (`L577–580`, computable bounds independent of $x$), `def:SR-noncomp-meas` (`L690–700`), `prop:.zero-meas` (`L761`), `def:SR-unif-int-test-K` (`L776–788`), `rem:normalized` (`L791–800`), `thm:SR-over-K` (`L805–811`), `lem:approx-below` (`L847–876`), `I^{-1}(r, a, \mu)` (`L929–944`), `thm:SR-name` (`L2013–2023`), `lem:a.e.-basis` (`L2099–2118`), and `lem:a.e.-basis-facts` (`L2120–2133`) all match verbatim.

No statement drift found.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

- **Construction & `Lemma 1` ($a$ does not uniformly compute $b$):** Verified. At stage $e$, $z_e = \sigma_e 0^\omega$ satisfies Case 1 ($z_e \notin K_e \implies [\sigma_e 0^{d_e}] \cap K_e = \varnothing$), Case 2 ($f_e$ non-total/non-computable), or Case 3 (by continuity of $f_e$ on $K_e$ at $z_e$, constant $v_e = f_e(a')(q_e)$ on $K_e \cap [\sigma_e 0^{d_e}]$ vs $c_e = 1 - v_e$). Since $a \in [\sigma_e 0^{d_e}]$ ($d_e \ge 1$) and $b(q_e) = c_e$, no $(K_e, f_e)$ witnesses uniform computability.
- **Lemma 2 (Constant-width trace $|T_L(a')| \in \{1, 2\}$):** Verified across all length regimes ($L = 0$; $m \le L - 2$; $m \in \{L - 1, L\}$ where appended length is $1 + (L-1-q) = L - q$; and $m > L$ outputting two strings of length $q + 1 + (L - q - 1) = L$), reading only $a' \upharpoonright (L+2)$ and containing $b \upharpoonright L$ for every $L \ge 0$.
- **Step 1 (Normalized increment decomposition):** Verified. $\mu_0 = 0$ is handled by `prop:.zero-meas` ($\mathrm{SR}_0^a = \varnothing$). On $K_0 = 2^{\mathbb{N}} \times \{d(\nu, 0) \ge r_0\}$, $B_m(z,\nu,x) \ge 0$ and $D_m(w,\nu,x) = \min_{z \in [w]} B_m(z,\nu,x)$ is computable (min over compact $[w]$) and bounded above uniformly in $x$ by $I^{-1}(1-2^{-2m}, w0^\omega, \nu) + 1$, so `lem:Portmanteau(4)` gives computable $\int D_m\,d\nu \le 3 \cdot 2^{-2m}$.
- **Step 2 (`thm:SR-name` & compact localization):** Verified. `K_C` is $\Pi^0_1$ in $\mathbb{N}^{\mathbb{N}} \times \mathcal{M}_{<\infty}(\mathbb{X})$, `a'(h')` and `\nu(h')` are computable on `K_C`, and `u_\nu^{h'}(x) = \sum_{j=1}^\infty 2^j \mathbf{1}_{U_j^{h'}}(x)` forces $x_0 \in C_{j_0}^{h_0}$ for some $j_0 \ge 1$.
  - *Minor non-blocking constructive polish note (`L67`):* Searching for *"the least $N_j(h')$"* satisfying $\nu(\mathbb{X} \setminus \bigcup_{i=0}^N \overline{B}_{j,i}^{h'}) < 2^{-2j}$ could hang if some $N' < N$ hit exact equality $= 2^{-2j}$; replacing *"least $N_j(h')$"* with *"first $(N, s)$ in a fixed dovetailed enumeration certifying $\nu(\dots) < 2^{-2j}$"* makes $N_j(h')$ strictly computable on all of $K_C$ without changing any bound or later step.
- **Step 3 (Computable modulus on $\tilde{C}_{j_0}^{h'}$):** Verified. $\mathcal{T}^{h'}$ is $\Pi^0_1[h']$ finitely branching with $d(p_{J,i_J}^{h'}, p_{k,i_k}^{h'}) < 3 \cdot 2^{-J}$, so $\tilde{C}_{j_0}^{h'}$ (continuous image of $[\mathcal{T}^{h'}]$) is compact and contains $C_{j_0}^{h'}$. By compactness of $2^{\mathbb{N}} \times \tilde{C}_{j_0}^{h'}$ and König's Lemma on dead depth-$J$ tuples (certified in $\Sigma^0_1[h']$ at depth $J'$), the deterministic search for $(L, J, J')$ terminates on every $(h',\nu) \in K_C$ and yields $|B_m(z,\nu(h'),x) - D_m(z \upharpoonright L_m(h'), \nu(h'), x)| < 2^{-m}$ for all $x \in \tilde{C}_{j_0}^{h'}$.
- **Step 4 (Uniform Schnorr test contradiction):** Verified. $|T_{L_m(h')}(a'(h'))| \le 2$ bounds $\int s_\nu^{h'}\,d\nu$ by $\sum_{m=1}^\infty 6 \cdot 2^{-2m} = 2$ with uniform computable tail $\le 2 \cdot 2^{-2M}$, giving a valid uniform Schnorr integral test on $K_C$, while $s_{\mu_0}^{h_0}(x_0) \ge \sum_{m=1}^\infty (B_m(b,\mu_0,x_0) - 2^{-m}) = \infty$ contradicts $x_0 \in \mathrm{SR}_{\mu_0}^{h_0}$ via `thm:SR-over-K`.

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/verify.py`):
   - **Exit code:** `0`, printed `ALL VERIFICATION SUITES PASS` (`0.19s` real, `23.33 MB` max RSS).
   - **AST audit:** `floats: []`, `truedivs: []`, `imports: ['import ast', 'from fractions import Fraction', 'import inspect']`.
   - **Suites:** `Suite 1` (`|T_L(a')| \in \{1,2\}` exhaustive over `8,188` inputs `L=0..10`, `b[:L] \in T_L(a)` over `66` checks), `Suite 2` (Lemma 1 stage diagonalization across 5 stages), `Suite 3` (exact `Fraction` integral bounds, Weierstrass M-test tails, Cauchy tree diameter).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK, imports: ['from __future__ import annotations', 'from fractions import Fraction', 'import itertools']` (zero floats, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/rute-1607.04679-uniform-computability-schnorr/notes/indep_check_check-3.py` -> **Exit code:** `0`, `0.60s` real, `19.87 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Exhaustive check of `T_L(a')` across ALL `16,380` binary prefixes of length `L + 2` for `L = 0..11`, plus `69,632` prefix-inclusion checks (`b[:L] \in T_L(a)`) across all `4,096` four-stage schedules $(d_0..d_3 \in \{1..4\}, c_0..c_3 \in \{0,1\})$.
     - `Check 2 PASS`: Multi-stage Lemma 1 diagonalization verification across Cases 1, 2, and 3.
     - `Check 3 PASS`: Exact `Fraction` telescoping ($3\cdot 2^{-2m}$), total integral bound ($< 2$), Weierstrass M-test tails ($< 2\cdot 2^{-2M}$), Cauchy tree diameter ($< 3\cdot 2^{-J}$), and dyadic modulus tree-pruning model.
