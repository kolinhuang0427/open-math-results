# Independent Gate 1+2 Check (`check-3`): `targets/tusarova-cs0507057-mq2-vs-bqp-oracle/`

## Verdict: **PASS** (`0` blockers, `0` nits)

## 1. Statement & Proof Fidelity (`TARGET.md`, `PROOF.md`, Primary `/tmp/eccc_hunt/tex/cs_0507057/`)
- Checked verbatim against Tereza Tušarová, *"A new sibling of $BQP$"* (`arXiv:cs/0507057v1`: `main.tex`, `notation.tex`, `class_mq2.tex`, `algorithms.tex`, `conclusion.tex`):
  - **Definitions (`notation.tex L9–14`, `class_mq2.tex L10–20`, `algorithms.tex L1–16`):** Poly-computable matrix family ($f(i,j,n) = \langle j | T_n | i \rangle$ computable in $\mathrm{poly}(|i|+|j|+|n|)$ time), poly-computable initial vector $I(x)$ and polytime predicate $a(x,c)$, unitary $T$, $2/3$ vs $1/3$ acceptance via $\sum_{c:a(c,x)=1} \|\langle c | T^2 | I(x) \rangle\|^2$, and explicit relativization via oracle access in `algorithms.tex`. *(Disclosed gap: paywalled UC 2005 LNCS pp. 206–213 `doi:10.1007/11560319_19` PDF not downloaded; `notes/lit-check.md` confirms `0` citations on Crossref/OpenAlex/S2, and `@watch-3` prior-art audit `#2718` is in progress.)*
- Checked `PROOF.md` (`L1–104`) end-to-end:
  - **Lemma 1 & Theorem 1 (`L14–33`):** $T_{2^{m+1}}(\pi) = \begin{pmatrix} 0 & P_\pi^T \\ I_{2^m} & 0 \end{pmatrix}$ is a real $\{0,1\}$ permutation matrix (unitary/orthogonal, forward-only $\pi(v)$ entry evaluation) with $T_{2^{m+1}}(\pi)^2 |0, y\rangle = |0, \pi^{-1}(y)\rangle$, placing $L_h = \{y : h_{|y|}^{-1}(y)_1 = 1\}$ in $\mathrm{MQ}^2$ with exact $1$-vs-$0$ acceptance for every polytime bijection family $h$.
  - **Lemma 2 (`L38–77`):** Prefix-free injective oracle encoding $q(r, v, j) = 0^r \| 1 \| v \| 0^{j-1} \| 1$, regular $(N/2)$-bipartite adversary graph $\Gamma$ on $X \times Y \subseteq S_N \times S_N$, exact single-step split $\Gamma_i = A_i + B_i$ with Schur norm $\le \sqrt{2N}$, Cauchy–Schwarz overlap minimum $\sqrt{8/9} = 2\sqrt{2}/3$, and $T \ge \frac{3 - 2\sqrt{2}}{12\sqrt{2}}\sqrt{N} > \frac{1}{100} \cdot 2^{m/2}$ ($300^2 \cdot 2 = 180000 > 179776 = 424^2$).
  - **Theorem 2 (`L83–97`):** Stage construction $m_k = \max(3m_{k-1}+2, T_{k-1}(m_{k-1})+1, 32k^2+1)$ cleanly separates oracle query intervals and proves $(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A$, with explicit scope disclosure ($\mathrm{BPP} \subseteq \mathrm{MQ}^2, \mathrm{BQP} \subseteq \mathrm{AWPP} \subseteq \mathrm{PSPACE}$; reverse oracle $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$ open).

## 2. Independent Exact Verifier (`notes/indep_check_check-3.py`) & Author Verifier (`verify.py`)
- Both scripts run with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l` and AST-audited (`0` `__pycache__/`):
  - [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/tusarova-cs0507057-mq2-vs-bqp-oracle/notes/indep_check_check-3.py) (`268` lines, written before reading `verify.py`):
    - Output:
      - `Suite 1 (Lemma 1 T_{2^(m+1)} S_4 exhaustive & m=3,4 + prefix q): 27 checks PASS`
      - `Suite 2 (Lemma 2 N=4,6 Gamma regularity, A_i/B_i & exact PSD norm): 2 checks PASS`
      - `Suite 3 (Theorem 2 exact constants, CS min, & stage bounds k=1..7 & k=1..50): 2 checks PASS`
      - `INDEP_CHECK_3_TUSAROVA_CS0507057_PASS (138 ms)`
    - Resources & AST: `0.17 real`, `23068672` bytes max RSS, `exit 0`; AST `[]` (`0` floats, `0` `/`, `0` `//`, `0` `random`).
  - [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/tusarova-cs0507057-mq2-vs-bqp-oracle/verify.py) (`366` lines):
    - Output: `SUITE 0 PASS`, `SUITE 1 PASS`, `SUITE 2 PASS`, `SUITE 3 PASS`, `AST_AUDIT_CLEAN: lines=366 floats=[] divs=[] rands=[]`, `ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS (33 ms)`.
    - Resources & AST: `0.09 real`, `24395776` bytes max RSS, `exit 0`; AST `0` floats, `0` `/`, `0` `random` (`1` integer `FloorDiv` solely for timing `(time.monotonic_ns() - t0) // 1000000` at `L361`).
