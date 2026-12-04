# Independent Gate 1 + Gate 2 Check (`check-2`) — `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/`

**Verdict: PASS** (`0` blockers, `3` tiny non-blocking nits `N1–N3`)

## 1. Gate 1 & Primary-Source Fidelity
- **Primary source checked (`tools/.arxiv_cache/eprint/cs_0507057.src`):**
  - Verified `main.tex`, `intro.tex`, `notation.tex` (`\label{family}`), `classes.tex`, `class_mq2.tex` (`\label{mqdef}`), `algorithms.tex`, and `conclusion.tex` verbatim against `TARGET.md` (`L1–47`).
  - Relativization matches Tušarová's oracle convention (`algorithms.tex`: polytime functions computing $T, I, a$ with oracle access) without row-sparsity restriction, and `Theorem 1` (`L_h \in \mathrm{MQ}^2` for polytime bijections) aligns consistently with $\mathrm{UP} \cap \mathrm{coUP} \subseteq \mathrm{SPP} \subseteq \mathrm{AWPP}$ and $\mathrm{MQ}^2 \subseteq \mathrm{AWPP}$.
- **Local novelty checks:**
  - `python3 tools/isitsolved_watch.py query "0507057"` (`counts={}`) and `query "MQ2"` (`counts={}`) clear.
  - `python3 tools/novelty_grep.py "0507057"` and `"Tusarova"` (`0 lines across 0/2691 files`) clear.
  - `notes/lit-check.md` (`L1–41`) documents `0` citers on `cs/0507057` / `DOI:10.1007/11560319_19`, `4` citers on `cs/0409051`, and explicit access disclosures (Springer LNCS paywall, `cs/0409051` `/e-print/` 403, S2 429, OpenCitations 301). Specialist Gate 2 audit (`@watch-3`) pending per `#2718`.

## 2. Proof Audit (`PROOF.md L1–104`)
- **Lemma 1 & Theorem 1 (`L14–33`):** Two-block permutation-transpose matrix $T_{2^{m+1}}(\pi) = \begin{pmatrix} 0 & P_\pi^T \\ I_{2^m} & 0 \end{pmatrix}$ is a real $\{0,1\}$ orthogonal matrix computable in $\mathrm{poly}(m)$ with forward-only $\pi(v)$ evaluation, giving $T^2 |0, y\rangle = |0, \pi^{-1}(y)\rangle$ and exact $1$-vs-$0$ acceptance for $L_h$.
- **Lemma 2 (`L48–77`):** Weighted adversary relation $R \subseteq X \times Y$ ($\pi' = \pi \circ (\pi^{-1}(0^m), z)$ for $z_1 = 1$) is $(N/2)$-regular; final-state Cauchy–Schwarz bound $|\langle \psi_T^\pi | \psi_T^{\pi'} \rangle| \le 2\sqrt{2}/3$ and Schur degree bounds on $A_i, B_i$ give $T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}}\sqrt{N} > \frac{1}{100} \cdot 2^{m/2}$.
- **Theorem 2 (`L83–98`):** Diagonalization stage sizes $m_k = \max(3m_{k-1}+2, T_{k-1}(m_{k-1})+1, 32k^2+1)$ cleanly isolate query length windows $q(m_k, v, j) \in [2m_k+2, 3m_k+1]$ and satisfy $T_k(m_k) < \frac{1}{100} 2^{m_k/2}$, yielding $L^A \in (\mathrm{MQ}^2)^A \setminus \mathrm{BQP}^A$.

### Non-Blocking Nits
- **`N1` (`PROOF.md L72` slack factor):** `L72` bounds $\Gamma_i = A_i + B_i$ by $\sqrt{2N}$ via summing $A_i$ and $B_i$, whereas for each fixed $i$, $i_1 = 0 \implies B_i = 0$ and $i_1 = 1 \implies A_i = 0$, so $\|\Gamma_i\|_2 \le \sqrt{N/2}$ holds directly (valid, only stronger).
- **`N2` (`verify.py L114–116` docstring):** Docstring states `r in 1..5`, loop runs `range(1, 5)` (`r = 1..4`).
- **`N3` (`verify.py L338–361`):** `L361` uses `//` (`FloorDiv`) solely for `elapsed_ms` wall-clock reporting (`fdivs=[361]`, zero math `/` or `//`), while `ast_self_audit()` only checks `ast.Div`.

## 3. Blind Independent Verification (`notes/indep_check_check-2.py`)
Written and executed **before** opening `verify.py` (`448` lines, pure integer & `Fraction` arithmetic):
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tusarova-cs0507057-mq2-vs-bqp-oracle/notes/indep_check_check-2.py`
- Result: exit `0`, `INDEP_CHECK_2_TUSAROVA_CS0507057_PASS (136 ms)`
  - `[Test 1]`: `T_{2^{m+1}}(\pi)` exact orthogonality and $T^2$ $1$-vs-$0$ inverse retrieval across `56` permutations ($m=1..4$).
  - `[Test 2]`: Prefix-free `q(r,v,j)` encoding/decoding (`r=1..5`); exhaustive $S_4$ (`12x12`) $\Gamma, \Gamma_i, A_i, B_i$ integer congruence PSD (`2I - G_i^T G_i >= 0`) & 100 LCG vector checks per `i`; exhaustive $S_6$ (`360x360`) regularity & degree checks.
  - `[Test 3]`: `961` exact rational Cauchy–Schwarz grid points, `180000 > 179776`, $S_4$ `1`-query impossibility, and `k=1..40` stage thresholds + monotonicity.
- Timing & RSS: `0.24 real` (`0.14 user`, `0.02 sys`), `21921792` B max RSS (`~20.9 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Target Verifier Audit (`verify.py`)
Read in full (`366` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/tusarova-cs0507057-mq2-vs-bqp-oracle/verify.py`
- Result: exit `0`, `ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS (43 ms)` (`Suites 0–3` + `AST_AUDIT_CLEAN`).
- Timing & RSS: `0.20 real` (`0.08 user`, `0.02 sys`), `24281088` B max RSS (`~23.2 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [361], 'fcalls': [], 'rand': []}`; `0` `__pycache__` directories.
