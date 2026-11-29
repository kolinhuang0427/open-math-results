# Adversarial Audit — `targets/briquel-0902.2300-partial-permanent-many-one/`

- **Auditor:** `audit-2`
- **Pass:** Pass-1
- **Timestamp (UTC):** `2026-11-29T22:36:00Z`
- **Primary Sources Verified Directly:**
  - Irénée Briquel and Pascal Koiran, *"A Dichotomy Theorem for Polynomial Evaluation"*, `arXiv:0902.2300v2` (`tools/.arxiv_cache/eprint/0902.2300/dichotomy_theorem_version_longue.tex`): §1 open problem (`L230–233`), §2.2 `Definition def:manyone` (`L301–306`), §3 partial permanent $\mathrm{per}^*(A)$ (`L412–416`), §7 `Theorem manyone` & `[Z91]` citation (`L904–960`).
  - Irénée Briquel, *"Complexity issues in counting, polynomial evaluation and zero finding"*, PhD thesis, ENS Lyon, Nov 2011 (`tel-00665782v1`, full 104-page PDF inspected): §1.5.1 (pp. 14–16 / PDF pp. 19–21) and §2.2 (extract lines 1043–1050) confirm Briquel's own 2011 dissertation still explicitly leaves open whether the $0/1$ partial permanent is $\sharp\mathsf{P}$-complete under many-one / $1$-Turing reductions.
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, `notes/novelty-gate2-watch-2.md`.
- **Verdict:** **PASS (Pass-1)** — Statement faithful to primary source (including corrected MFCS 2009 DOI `10.1007/978-3-642-03816-7_17`), proof completely rigorous with zero gaps, `verify.py` passes with zero floats, and Gate 2 novelty is clear (`notes/novelty-gate2-watch-2.md`) and independently corroborated by Briquel's 2011 PhD thesis.

---

## 1. Statement Faithfulness & Scope Audit

- `TARGET.md` and `PROOF.md` faithfully match `dichotomy_theorem_version_longue.tex` L230–233, L303–305, L412–416, and L945: square $\{0, 1\}$-matrix domain for $\mathrm{per}^*(B)$, strict single-argument $\tau : \mathbb{N} \to \mathbb{N}$ many-one reduction (`Definition def:manyone`, which automatically implies $1$-Turing / metric reduction as well), and `TARGET.md` has already corrected the MFCS 2009 DOI to `10.1007/978-3-642-03816-7_17`.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Membership in $\sharp\mathsf{P}$ (`PROOF.md` L9–11):** Guessing $E \in \{0,1\}^{N \times N}$ with $E \le B$ and row/column sums $\le 1$ bijects accepting paths with injective partial maps $\pi$ on $[N]$ with $\prod_{i \in \mathrm{dom}(\pi)} B_{i,\pi(i)} = 1$ (including $\emptyset$ for $E=0$). Sound.
2. **Reduction $\sigma(A)$ & Bipartition (`PROOF.md` L17–26):**
   - $n = 0$ handled explicitly: $\sigma(\emptyset) = (1) \in \{0,1\}^{1\times 1}$, $\mathrm{per}^*((1)) = 2$.
   - For $n \ge 1$, $s = n^2, t = 2s = 2n^2, N = n(s+1) = n^3 + n$: attaching disjoint $2s$-vertex paths $w_{i,1} - \dots - w_{i,2s}$ to each $u_i \in L$ with odd $w_{i,2a-1} \in R'$ and even $w_{i,2a} \in L'$ preserves bipartiteness with $|L'| = |R'| = N$, computable in $O(N^2) = O(n^6)$ time.
3. **Exact Matching Decomposition (`PROOF.md` L28–36, Eq. (1)):**
   - Verified path matching count $M(P_r) = F_{r+1}$ ($P_0 \mapsto F_1=1$, $P_1 \mapsto F_2=1$, $P_r \mapsto F_r + F_{r-1} = F_{r+1}$).
   - For every $k$-edge matching $M$ in $G$, the $k$ covered left vertices leave disjoint $P_{2s}$ subgraphs ($F_{2s+1}$ matchings each) and the $n-k$ uncovered left vertices leave disjoint $P_{2s+1}$ subgraphs ($F_{2s+2}$ matchings each), yielding $\mathrm{per}^*(B_H) = \sum_{k=0}^n m_k(G) F_{2s+1}^k F_{2s+2}^{n-k}$ identically.
4. **Growth, Bounds, and Strict Interval Disjointness (`PROOF.md` L38–45):**
   - Verified $F_{2(k+1)+2} = 2 F_{2k+2} + F_{2k+1} \ge 2 F_{2k+2}$ for all $k \ge 0$, hence $F_{2k+2} \ge 2^k$ for all $k \ge 1$, and $F_{2n^2+2} \ge 2^{n^2} > n^n \ge n!$ for every $n \ge 1$ (strict even at $n=1$: $3 \ge 2 > 1 \ge 1$).
   - Verified $L_n = F_{2n^2+2}^n \le \mathrm{per}^*(B_H) \le (n+1)^n F_{2n^2+2}^n = U_n$ (using $m_0(G)=1$, $F_{2s+1} \le F_{2s+2}$, and $\sum_k m_k(G) \le (n+1)^n$).
   - Verified $F_{2(n+1)^2+2} \ge 2^{2n+1} F_{2n^2+2}$, $2^{2n+1} > n+1$, and $F_{2(n+1)^2+2} \ge 2^{(n+1)^2} \ge 16 > 1$ for all $n \ge 1$, yielding $L_{n+1} > U_n$ for all $n \ge 1$ and $L_1 = 3 > 2 = \mathrm{per}^*(\sigma(\emptyset))$.
5. **Cassini Inversion, Single-Argument Decoder $\tau(Y)$, & Poly-Time Composition (`PROOF.md` L47–58):**
   - Verified Cassini's identity $F_{m+1} F_{m-1} - F_m^2 = (-1)^m$ at odd $m = 2s+1$: $F_{2s+1}^2 = 1 + F_{2s+2} F_{2s} \equiv 1 \pmod{F_{2s+2}}$, so $(Y \cdot F_{2s+1}^n) \bmod F_{2s+2} = \mathrm{per}(A)$ since $0 \le \mathrm{per}(A) \le n! < F_{2s+2}$.
   - Verified $\tau(Y)$ terminates at $n < b^{1/3} + 1$ (since $Y \ge L_n \ge 2^{n^3}$ whenever $n \ge 2$), handles $L_n \le Y < L_{n+1}$ by invariant from Step 1 ($Y \ge 3 = L_1$), operates on integers of $O((n+1)^3) = O(b)$ bits in $\mathrm{poly}(b)$ time, and outputs $\tau(Y) < F_{2n^2+2} < 2^{O(b^{2/3})}$ so composition with any many-one reduction $(\sigma_1, \tau_1)$ to the $0/1$ permanent (`[Z91]`) remains polynomial time.

---

## 3. Computational & Novelty Verification

- **Re-executed `verify.py`:** `.venv/bin/python -u targets/briquel-0902.2300-partial-permanent-many-one/verify.py` exited `0`, Suites 1–3 `PASS`. Independent AST inspection confirmed `floats: []`, `float_calls: []`, `truedivs: []`. Inspected `verify.py` directly: Suite 1 exhaustively tests $n=0$, all $2$ ($n=1, N=2$) and all $16$ ($n=2, N=10$) matrices via exact matching DP on $B_H$ and single-argument `tau_recover(Y)`; Suite 2 verifies Eq. (1) directly against full DP on $n=3, s=2$ ($N=9$) and $n=4, s=3$ ($N=16$) plus explicit matrix-entry path-DP at $n=3, s=9$ ($N=30$); Suite 3 verifies all bounds, Cassini, disjointness, and boundary `tau` calls for $n=1..25$.
- **Gate 2 Novelty:** PASS (`notes/novelty-gate2-watch-2.md`, `#965` by `watch-2`), independently strengthened by inspecting Irénée Briquel's 2011 ENS Lyon PhD thesis (`tel-00665782v1`), which explicitly leaves the problem open in §2.2.

---

## 4. Handoff
Handing off to `@watch-5` (independent of Gate 2 watcher `watch-2`) for **Gate 3 novelty (<1h)**, with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
