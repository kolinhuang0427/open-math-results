# Gate 1+2 Independent Verification Report (`check-2`) — `blasiak-1004.1379-projective-hadamard-scalar`

**Verdict:** **PASS** (`0` blocking defects; `1` tiny non-blocking nit `N1` at [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/PROOF.md#L93)).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Local novelty:**
  - `tools/isitsolved_watch.py query "1004.1379" "projective Hadamard" "beta_1" "minrk"` returned `0` settlements (`0` hits on `1004.1379` or `minrk`).
  - `tools/novelty_grep.py "1004.1379" "projective-hadamard" "bkl-beta" "beta_1" --max-total 30` returned `0` prior index-coding targets/solutions across `2,668` files.
- **Primary source `tools/.arxiv_cache/eprint/1004.1379/bkl-beta.tex` (`arXiv:1004.1379v2`):**
  - Verified verbatim: Section 1 (`L178–225`, `L246–249`: $\beta_1$, $\beta_t$, $\beta$, $\beta^*$, $\alpha \le \beta \le \beta_1 \le \overline{\chi}$), Section 5.1 (`L1815–1853`: $H(\mathbb{F}_q)$, $\beta = 3$, and the minor denominator sign slip `q - \sqrt{q} + 1` at `L1849`), and Section 6 Open Problem 4 (`L2285`: whether $\beta_1(H(\mathbb{F}_q))$ is unbounded as $q \to \infty$).
- **Mathematical audit of [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/PROOF.md#L1-L96):**
  - **Lemma 1 & Corollary 2 (`L21–35`):** For every simple undirected graph $G$, $\Gamma_1(G)[\{e_1, \dots, e_n\}] \cong \overline{G}$ holds cleanly, giving $\beta_1(G) = \lceil \log_2 \chi(\Gamma_1(G)) \rceil \ge \beta^*(G) \ge \log_2 \overline{\chi}_f(G)$ and $\beta_1(G) \ge \lceil \log_2 \overline{\chi}(G) \rceil$.
  - **Lemma 3 & Lemma 4 (`L41–63`):** Projective isotropic counts $|C| = q + 1$ and $|V(H(\mathbb{F}_q))| = q^2$ hold across both $\operatorname{char} = 2$ and odd $\operatorname{char}$. Polarity matrix $A$ satisfies $A^2 = qI + J$ and $\mathbf{1}_S^T A \mathbf{1}_S = 0$ for cliques $S \subseteq V(H(\mathbb{F}_q))$, yielding $\omega(H(\mathbb{F}_q)) \le \frac{(q^2+q+1)\sqrt{q}}{q+\sqrt{q}+1} = q^{3/2} - q + \sqrt{q}$ (sharp at $q = 4$, $\omega = 6$) and $\overline{\chi}_f(H(\mathbb{F}_q)) \ge \frac{q^{3/2}}{q - \sqrt{q} + 1} > \sqrt{q}$ for every prime power $q \ge 2$.
  - **Theorem 5 (`L69–86`):** Combines Corollary 2 + Lemma 4 with the $q \ge 64$ threshold ($\frac{512}{57} > 8 \implies \beta_1 \ge 4 > 3 = \beta$), the $\mathbb{F}_q$-Gram scalar encoder $\mathrm{Encode}(x) = \sum_u x_u v_u \in \mathbb{F}_q^3$ ($\lceil \log_2 q^3 \rceil \le \lceil 3 \log_2 q \rceil$ bits, exact decoding using $(v_u \cdot v_u)^{-1}$), and the fixed-field linear minrank lower bound $\mathrm{minrk}_{\mathbb{F}_r}(H(\mathbb{F}_q)) \ge \frac{1}{2}\log_r \overline{\chi} > \frac{1}{4}\log_r q$ plus $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$.
  - **Nit `N1` (Non-blocking, [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/PROOF.md#L93)):** `PROOF.md L93` lists $q \in \{2, 3, 4, 5, 7, 8, 9, 11\}$ for Suite 1, whereas [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py#L182) runs Suite 1 on `(2, 3, 4, 5, 7, 8, 9)` (and Suite 3 `L257` includes `11`).

## 2. Independent Blind Verification (`notes/indep_check_check-2.py`)
Written and run **before** opening [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py):
- File: [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-2.py) (`537` lines).
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_BLASIAK_1004_PROJECTIVE_HADAMARD_PASS (9348 ms)`, `exit 0`, `9.45s` real, `20,398,080` B max RSS (`~19.45 MB`), AST clean `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
- Coverage:
  - `[Test 1]` Exact prime-power $\mathbb{F}_q$ construction (`q in {2,3,4,5,7,8,9,11,13}`): $|C| = q + 1$, $|V| = q^2$, $\alpha \ge 3$, and $A^2 = qI + J$.
  - `[Test 2]` `Lemma 1` verified on full $2^n$ confusion graphs $\Gamma_1$ for $H(\mathbb{F}_2)$, $H(\mathbb{F}_3)$, $C_5$, $C_7$, and deterministic irregular graphs; exact $\chi(\Gamma_1(H(\mathbb{F}_2))) = 8$ and $\chi(\Gamma_1(C_5)) = 8$; exact $(\omega, \overline{\chi})$ for $H(\mathbb{F}_2)=(2,3)$, $H(\mathbb{F}_3)=(3,3)$, $H(\mathbb{F}_4)=(6,4)$; polynomial identity & integer squared Hoffman bound across $q = 2..200$ + $q = 64$ threshold ($4096 > 8 \cdot 456$).
  - `[Test 3]` $\mathbb{F}_q$-Gram encoder/decoder (exhaustive $2^{q^2}$ for $q=2,3$; structured + $128$ LCG inputs for $q \in \{4,5,7,8,9,11,13\}$) and explicit $\mathbb{F}_2$-linear fitting matrices proving $\mathrm{minrk}_2(H(\mathbb{F}_{2^k})) \le 3k$ for $q \in \{2, 4, 8\}$ (ranks $3, 5, 7$).

## 3. Target Verifier Run (`verify.py`)
Read in full (`387` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/blasiak-1004.1379-projective-hadamard-scalar/verify.py`
- Output: `AST_CLEAN`, `SUITE1_INDUCED_COMPLEMENT_AND_EXACT_CHIBAR_PASS`, `SUITE2_SPECTRAL_HOFFMAN_AND_Q64_THRESHOLD_PASS`, `SUITE3_FQ_GRAM_SCALAR_CODING_PASS`, `SUITE4_FINITE_FIELD_MINRK_PASS`, `PASS` (`exit 0`, `4.53s` real, `34,095,104` B max RSS, `~32.52 MB`).
- Independent AST audit: `{'floats': [], 'divs': [], 'float_calls': [], 'random': []}`.
