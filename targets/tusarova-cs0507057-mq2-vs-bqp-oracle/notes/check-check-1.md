# Gate 1+2 Independent Verification Report — `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/TARGET.md`, `PROOF.md`, and `notes/lit-check.md` directly against the `.tex` members of `tools/.arxiv_cache/eprint/cs_0507057.src` (`main.tex`, `notation.tex`, `class_mq2.tex`, `algorithms.tex`, `conclusion.tex`):

- **Poly-computable matrix family (`notation.tex L9–14`):**
  - Sequence $\{T_n\}_{n=1}^\infty$ ($T_n \in \mathbb{R}^{n \times n}$) with $\langle j | T_n | i \rangle = f(i, j, n)$ computable in time polynomial in binary length of all arguments (no row-sparsity restriction).
- **Complexity class $\mathrm{MQ}^2$ & relativization (`class_mq2.tex L10–20`, `algorithms.tex L1–46`):**
  - Unitary poly-computable matrix family $T$, poly-computable unit vector $I(x)$, polytime acceptance predicate $a(x, c) \in \{0,1\}$, with $\sum_{c: a(x,c)=1} \|\langle c | T^2 | I(x) \rangle\|^2 \ge 2/3$ ($x \in L$) vs $\le 1/3$ ($x \notin L$), explicitly relativized via oracle-querying $T$ in `algorithms.tex`.
- **Open Question (`main.tex L44–46`):**
  - Verbatim matches: *"It contains both Deutsch-Jozsa's and Shor's algorithm, while its relation to BQP is unknown."*
- **Access Disclosures (`notes/lit-check.md §3`):**
  - Springer *UC 2005* LNCS proceedings PDF (`doi:10.1007/11560319_19`) is paywalled; `cs/0409051` PDF full text was not extracted on this host (`pdftotext` absent), mitigated by full `cs/0507057v1` LaTeX source (`\cite{vudipka}`) and arXiv/S2/Crossref/OpenAlex checks (`0` citers).

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–104`)

- **Lemma 1 & Theorem 1 (`L14–32`):**
  - $T_{2^{m+1}}(\pi) = \begin{pmatrix} 0 & P_\pi^T \\ I_{2^m} & 0 \end{pmatrix}$ is a real permutation matrix (orthogonal/unitary), each entry uses at most one forward call to $\pi(v)$ (never $\pi^{-1}$), and $T_{2^{m+1}}(\pi)^2 |0, y\rangle = |0, \pi^{-1}(y)\rangle$, yielding exact acceptance probability $1$ vs $0$ for $\pi^{-1}(y)_1$.
  - Handles non-power-of-$2$ dimensions ($I_M$) and empty string ($\varepsilon \mapsto |0\rangle$, $a=0$) cleanly, proving that any polytime bijection family $h = \{h_m\}$ has inverse-bit language $L_h \in \mathrm{MQ}^2$, so $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$ rules out worst-case quantum-hard polytime one-way permutations.
- **Lemma 2 Weighted Adversary Bound (`L36–78`):**
  - Prefix-free query strings $q(r, v, j) = 0^r \mathbin{\Vert} 1 \mathbin{\Vert} v \mathbin{\Vert} 0^{j-1} \mathbin{\Vert} 1$ decode $(r, v, j)$ unambiguously.
  - Partition $S_N = X \sqcup Y$ ($|X| = |Y| = N!/2$) and relation $R$ pairing $\pi \in X$ with $\pi' = \pi \circ (\pi^{-1}(0^m), z) \in Y$ ($z_1 = 1$) give exact $(N/2)$-biregularity.
  - $W_0 = N/2$, final overlap bound $1 - (\sqrt{(1-p)(1-q)} + \sqrt{pq})^2 = (\sqrt{q(1-p)} - \sqrt{p(1-q)})^2 \ge (2/3 - 1/3)^2 = 1/9$ for $p \le 1/3, q \ge 2/3 \implies |W_T| \le \frac{2\sqrt{2}}{3} \frac{N}{2}$.
  - Single-query decomposition separates $\pi(i) \neq \pi'(i)$ into mutually exclusive $A_i$ (`row <= N/2, col <= 1`) and $B_i$ (`row <= 1, col <= N/2`), giving $\|\Gamma_i\|_2 \le \sqrt{2N}$ and $|W_t - W_{t+1}| \le 2\sqrt{2N}$, hence $T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}} \sqrt{N} > \frac{1}{100} 2^{m/2}$ (since $300\sqrt{2} > 424 \iff 180000 > 179776$).
- **Theorem 2 Diagonalization (`L81–98`):**
  - Stage parameter $m_k = \max(3m_{k-1}+2, T_{k-1}(m_{k-1})+1, 32k^2+1)$ ensures zero query overlap between stages (since $|q(m_k, \cdot)| \ge 2m_k + 2 > T_{k-1}(m_{k-1})$ and $M_k^A(1^{m_k})$ queries length $\le T_k(m_k) < m_{k+1}$) and $T_k(m_k) < \frac{1}{100} 2^{m_k/2}$ for all $k \ge 1$.
  - $L^A = \{1^m : \pi_m^{-1}(0^m)_1 = 1\} \in (\mathrm{MQ}^2)^A \setminus \mathrm{BQP}^A$ ($O(m^2)$ oracle time per matrix entry).

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 290 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/tusarova-cs0507057-mq2-vs-bqp-oracle/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Lemma 1 T_pi orthogonality, T^2 inverse retrieval, & prefix-free q(r,v,j) PASS: perms=51, q_strings=98` (exhaustive `24` perms at `m=2` + sampled `m=1,3,4`)
  - `[2/4] Lemma 2 exact regularity, A_i/B_i bounds & Cholesky PSD (N=4,6) PASS: gram_psd=4` (exact `Fraction` LDL^T on $(N/2)I - A_i A_i^T$, $(N/2)I - B_i^T B_i$, $2NI - \Gamma_i \Gamma_i^T$)
  - `[3/4] Final inner-product bound (25 grid pts) & concrete N=4 query-drop check PASS`
  - `[4/4] Theorem 2 exact stage thresholds & 32k^2 bounds PASS: checks=46` (`k=1..6` tower bit-length + `k=1..40` boundary `32k^2`)
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `0.17 real` (`0.11 user`, `0.02 sys`), `20,398,080` B max RSS (`~19.5 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 366 lines)
Read in full (`L1–366`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/tusarova-cs0507057-mq2-vs-bqp-oracle/verify.py`
- Output:
  - `SUITE 0 PASS: Lemma 1, Theorem 1, prefix-free q, and MQ^2 gadget exact for m=2,3,4`
  - `SUITE 1 PASS: Adversary R, A_i, B_i exact Gram PSD (N=4) and degrees (N=4,6)`
  - `SUITE 2 PASS: Rational Cauchy-Schwarz overlap, 1/100 constant, and k=1..50 stage bounds`
  - `SUITE 3 PASS: N=4 T=1 exact simulation (3/8 > 1/3, 5/8 < 2/3)`
  - `AST_AUDIT_CLEAN: lines=366 floats=[] divs=[] rands=[]`
  - `ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS (53 ms)`
- Resources & AST: `0.26 real` (`0.09 user`, `0.03 sys`), `24,199,168` B max RSS (`~23.1 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`; `0` `__pycache__` directories.
