# Blind Audit Report: `ms-1110.4077-listham-fvs`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1110.4077v3` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1110.4077v3` (`arXiv_ListProblems_Revised2.tex`, Kitty Meeks and Alexander Scott, *"The parameterised complexity of list problems on graphs of bounded treewidth"*, *Information and Computation* **249**:185–204, 2016, `DOI:10.1016/j.ic.2016.08.001`):

1. **Exact Definition (`arXiv_ListProblems_Revised2.tex` L85–88, L327–330):**
   - `List Hamilton Path`: graph $G = (V, E)$, lists $\mathcal{L} = \{L_v \subseteq \{1, \dots, |V|\} : v \in V\}$ of permitted positions; ask for a Hamiltonian path $P = P[1] \dots P[|G|]$ with $i \in L_{P[i]}$ for all $1 \le i \le |G|$.
2. **Exact Open Question (`arXiv_ListProblems_Revised2.tex` §Conclusions and Open Problems L531):**
   - *"A natural open question is whether `List Hamilton Path` may belong to FPT with respect to other parameters, such as the feedback vertex set size or the vertex cover number of the graph."*
3. **Exact Settlement & Honest Attribution:**
   - **Theorem 1 (main novel settlement):** Proves `List Hamilton Path` parameterized by feedback vertex set size $k = \mathrm{fvs}(H)$ (and even vertex-deletion distance to a linear forest of $6\binom{r}{2}$ paths) is **$\mathsf{W}[1]$-hard**, with an $\mathsf{ETH}$ lower bound ruling out $f(k)|V(H)|^{o(\sqrt{k})}$ for any computable $f$.
   - **Theorem 2 (tightened bound for `vc(H)`):** Honestly credits Gima–Hanaka–Kiyomi–Kobayashi–Otachi (`arXiv:2101.09414v2`, 2021, Obs. 0.G.1) for prior $\mathsf{FPT}$ membership via treedepth $\mathrm{td}(H) \le \mathrm{vc}(H) + 1$ ($|V(H)| < 2^{\mathrm{td}}$, brute-force $n!$), and tightens it to a linear $(2k + 1)$-vertex kernel and $O^*(4^k)$ time via Held–Karp DP.
   - `TARGET.md` L24–29 and `PROOF.md` L17 honestly disclose what is not established (exact $\mathsf{W}$-hierarchy membership, closing $\sqrt{k}$ vs $k$ in the $\mathsf{ETH}$ exponent, $\mathsf{XP}$ membership for $\mathrm{fvs}$, and the paper's second general remark).

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Theorem 2 (`L21–32`) | Linear $(2k + 1)$-vertex kernel and $O^*(4^k)$ time for $\mathrm{vc}(H) \le k$ | **PASS.** For any vertex cover $C$ ($|C| \le k$), $I = V \setminus C$ is independent so no two consecutive Hamiltonian-path vertices lie in $I$, forcing $|I| \le |C| + 1 \implies n \le 2k + 1$. *(Tiny harmless clarity note: under the promise $\mathrm{vc}(H) \le k$, the $(2k+1)$-vertex kernel is simply the $O(1)$-time check $n > 2k + 1$ without needing the $O^*(2^k)$ vertex-cover computation at `L23` at all — and Held–Karp DP runs directly in $O(k^2 4^k)$ time without using $C$.)* |
| §3.1 Construction (`L43–121`) | Simple graph $H$ on $n = M(2N^2 + 4N + 12) + 1$ vertices with modulator $S$ of size $12\binom{r}{2} + 1$ such that $H - S$ is a disjoint union of $6M$ simple induced paths | **PASS.** Verified exact vertex count, exact $|S| = (M+1) + 5M + 4M + 2M = 12M + 1$, exact sum $1 + M(\Delta_1 + 2\Delta_{2A} + \Delta_{2B}) = n$, strict simplicity of $H$ (including $r = 2$ where $q^+ = q = 0$, verifying $h_M$, $\beta_{i,q}$, and $\delta_e$ attach only to disjoint path families across phases), and exact linear-forest structure of $H - S$. |
| §3.2 Completeness (`L124–153`) | Multicolored $r$-clique $\implies$ valid list Hamiltonian path $\pi$ | **PASS.** Checked every single Phase-1 hub landing position (`m_e, z_e, w_e, y_{1,e}, y_{2,e}, u_e`) and every Phase-1 path list interval — including the tight boundary $N = 2$ on $C'_e$ (`B_e + N^2 + N + 7 = B_e + N^2 + 2N + 5 = B_e + 13`!). Checked all edge cases $a = 0$, $0 < a < N-1$, $a = N - 1$ in Phase 2A and $c = 0$, $c \ge 1$ in Phase 2B. Every forest path is partitioned into two complementary contiguous segments visited exactly once. |
| §3.3–3.4 Soundness & ETH (`L156–195`) | Valid list Hamiltonian path $\implies$ multicolored $r$-clique; $\mathsf{W}[1]$-hardness and $f(k)|V(H)|^{o(\sqrt{k})}$ ETH bound | **PASS.** Step 1: singleton boundary hubs lock all $4M$ open blocks with zero cross-block list leakage. Step 2: 5 internal hubs act as cut-vertices forcing the exact 6-segment series traversal $s_e \to C_e \to m_e \to P_e \to z_e \to R_e \to w_e \to R'_e \to y_{1,e} \to C'_e \to y_{2,e} \to P'_e \to u_e$; verified all base-$(N+1)$ and mod-$N$ uniqueness deductions ($|k_C - c_e| \le N-1 < N \implies k_C = k_P = c_e$; $w_e \implies \{v_{i, b_e}, v_{j, c_e}\} \in E_0$; $y_{1,e} \implies b'_e = b_e$; $y_{2,e} \implies c'_e = c_e$; $u_e \implies t_e = N^2 - 1 - N c_e$). Step 3: unconditional bijection counting inside each Phase-2A block $[T+1, T+N]$ forces $(N - 1 - a_L) + 1 + a_R = N \implies a_R = a_L$, cycling around each color class to unify $b_e = a_i, c_e = a_j$. Step 3.4: $|S| = \Theta(r^2), |V(H)| = O(r^2 N^2)$ yields $f(k)|V(H)|^{o(\sqrt{k})} \implies g(r) N^{o(r)}$, refuting $\mathsf{ETH}$. |

---

## 3. Independent Exact Zero-Float & SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_ms1110.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `pysat.solvers.Cadical195` pure-Boolean SAT encoding — completely independent of `ortools` CP-SAT):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & SAT CHECKS PASSED.`).
- **Theorem 2:** Verified Held–Karp DP against raw permutation brute-force across 25/25 random graphs ($n = 3..6$, arbitrary lists).
- **Theorem 1:** Independently built $(H, L, S)$ across 9 YES/NO instances ($r = 2, N = 2, 3$; $r = 3, N = 2, 3$ including triangle-free $C_6$ and dense 3-partite NO-instances up to $|V| = 127, |S| = 37$; and $r = 4, N = 2$ at $|V| = 169, |S| = 73$):
  - Verified zero duplicate edges / self-loops, exact $|V(H)|$, exact $|S| = 12\binom{r}{2} + 1$, exact $6M$-path linear-forest structure of $H - S$, and explicit §3.2 completeness paths on all YES instances.
  - Zero-assumption pure-Boolean `Cadical195` SAT solver certified exact `SAT == has_mc_clique` on **8/8** tested YES/NO instances (up to `r=3, N=3`, $|V| = 127, |S| = 37$).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/ms-1110.4077-listham-fvs/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks 13 global exact CP-SAT YES/NO instances up to `r=3, N=3`, $|V|=127, |S|=37$, plus `r=4, N=3` completeness at $|V|=253, |S|=73$).

---

## 5. Verdict

**Verdict: PASS.** Completely self-contained, elementary, and airtight (zero flaws and zero typos), unconditionally settling the 15.2-year-old feedback vertex set open question of Meeks and Scott (`arXiv:1110.4077v3` / *Information and Computation* 2016, L531) via $\mathsf{W}[1]$-hardness and an $\mathsf{ETH}$ $f(k)|V(H)|^{o(\sqrt{k})}$ lower bound (even for distance to linear forest), alongside the tightened $(2k + 1)$-vertex kernel and $O^*(4^k)$ time bound for vertex cover number.
