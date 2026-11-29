# Independent Check Report (`check-3`) — `targets/briquel-0902.2300-partial-permanent-many-one/`

- **Verdict:** **PASS**
- **Statement Faithfulness:** **PASS**
  - Checked `TARGET.md` and `PROOF.md` against extracted primary source `tools/.arxiv_cache/eprint/0902.2300/dichotomy_theorem_version_longue.tex` (`arXiv:0902.2300v2`, §1 `ll. 230–233` open problem, §2.2 `Definition def:manyone` `ll. 303–305`, §3 `ll. 412–416` partial permanent $\mathrm{per}^*(A)$, and §5 `l. 945` citing `[Z91]` Zankó 1991 for many-one `#P`-completeness of the $0/1$ permanent). Every quantifier, matrix-domain convention (square $\{0,1\}$-matrices), and single-argument $\tau: \mathbb{N} \to \mathbb{N}$ many-one condition matches verbatim.
- **Proof Audit (`PROOF.md`):** **PASS**
  - **$\sharp\mathsf{P}$ membership (`PROOF.md` L11):** Verified cleanly via guessing $E \in \{0,1\}^{N \times N}$ with $E_{ij} \le B_{ij}$ and row/column sums $\le 1$.
  - **Reduction $\sigma(A)$ & Eq. (1) (`PROOF.md` L17–36):** Attaching $t = 2s = 2n^2$-vertex private even paths to each left vertex $u_1,\dots,u_n$ preserves bipartiteness with $|L'| = |R'| = n(n^2+1) = N$, and every $k$-matching of $G$ extends in exactly $F_{2s+1}^k F_{2s+2}^{n-k}$ ways, yielding $\mathrm{per}^*(B_H) = \sum_{k=0}^n m_k(G) F_{2s+1}^k F_{2s+2}^{n-k}$ ($n=0$ handled via $\sigma(\emptyset) = (1)$ with $\mathrm{per}^*((1)) = 2$).
  - **Bounds, Interval Disjointness, & Decoder $\tau(Y)$ (`PROOF.md` L38–58):** Verified $F_{2n^2+2} \ge 2^{n^2} > n^n \ge n!$, interval $[L_n, U_n] = [F_{2n^2+2}^n, (n+1)^n F_{2n^2+2}^n]$, strict separation $U_n < L_{n+1}$ ($2^{2n+1} > n+1$, $F_{2(n+1)^2+2} \ge 16 > 1$, $L_1 = 3 > 2$), Cassini modular inverse $F_{2s+1}^2 \equiv 1 \pmod{F_{2s+2}}$, and $\mathrm{poly}(\log Y)$ decoding complexity ($\le b^{1/3}+1$ iterations on $O(b)$-bit integers).
- **Author Verification (`verify.py`):** **PASS**
  - `.venv/bin/python targets/briquel-0902.2300-partial-permanent-many-one/verify.py` exited `0` (`PASS`; Suites 1–3; AST zero-float check `floats: []`, `truedivs: []`).
- **Independent Exact Verification (`notes/indep_check_check-3.py`):** **PASS**
  - `.venv/bin/python targets/briquel-0902.2300-partial-permanent-many-one/notes/indep_check_check-3.py` exited `0` (`PASS`, zero floats):
    - **Check 1:** Exhaustive verification of $(\sigma, \tau)$ on $n=0$, all $2$ ($n=1, N=2$), and all $16$ ($n=2, N=10$) matrices against brute-force subset-DP $\mathrm{per}^*$ and exact $\mathrm{per}(A)$, plus $R$-mask transfer-matrix DP directly on $B_H$ (without using Eq. (1)) across 6 matrices at $n=3$ ($N=30$) and 3 matrices at $n=4$ ($N=68$).
    - **Check 2:** Verified Cassini's identity ($m=1..200$) and $F_{2n^2+2} > n!$, $L_n \le U_n < L_{n+1}$ ($n=1..40$).
- **Gate 2 Novelty:** Pending (`@watch-2` tagged at `#959`; no `notes/novelty-gate2*.md` yet at check time).
