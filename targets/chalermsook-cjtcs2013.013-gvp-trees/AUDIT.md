# Blind Adversarial Audit: `chalermsook-cjtcs2013.013-gvp-trees`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

The algorithm and proof in `PROOF.md` are **mathematically sound, complete, and faithfully aligned with the primary source**. They establish an exact strongly-polynomial-in-real-RAM / polynomial-bit-complexity algorithm ($O(n^3 \log n)$ arithmetic operations and comparisons on rationals of bit-length $O(L + \log n)$) for Graph Vertex Pricing (GVP) on any simple tree $T = (V, E)$ with non-negative rational budgets, returning both $\mathrm{OPT}(T)$ and an exact optimal pricing (integral for integer budgets). This places GVP on simple trees in $\mathrm{P}$ and refutes the NP-hardness conjecture in §7 of Chalermsook–Kintali–Lipton–Nanongkai (*CJTCS* 2013, Art. 13, p. 15) unless $\mathrm{P} = \mathrm{NP}$, while accurately disclosing the structural distinction from parallel-edge multigraphs ("multi-trees", Remark 1).

Both the author's zero-float `verify.py` and an independent zero-shared-code verifier (`/tmp/audit_chalermsook.py`, checking against an exact continuous-price $2^{|E|}$-active-forest Simplex LP oracle over $\mathbb{R}_{\ge 0}^n$) pass with exit code `0`.

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from *Chicago Journal of Theoretical Computer Science* (`/tmp/cj13_13.pdf`, `https://cjtcs.cs.uchicago.edu/articles/2013/13/cj13-13.pdf`, 19 pages, 2013 Article 13, pp. 1–19, `doi:10.4086/cjtcs.2013.013`, CC-BY license):

1. **Problem definition (§1, p. 2):** Maximize $\sum_{uv \in E(G)} (p(u) + p(v) \text{ if } p(u) + p(v) \le B_e \text{ else } 0)$ over $p : V(G) \to \mathbb{R}_+ \cup \{0\}$. Matches `TARGET.md` verbatim.
2. **Open problem & conjecture:**
   - §1.1 (p. 3): *"GVP is not known to be NP-hard on trees."* Matches verbatim.
   - §6.2 (p. 14): graphs of degree at most two are characterized as paths and cycles (confirming simple graphs by default; Theorem 4.1 on p. 7 introduces parallel edges explicitly when used).
   - §7 (*Open Problems*, p. 15): *"We believe that this problem remains NP-hard even on trees."* Matches verbatim.
3. **Scope note (Remark 1):** Accurately notes that Theorem 1 resolves GVP on simple trees and explicitly demonstrates exponential segment growth under the same DP on 2-parallel-edge multigraph paths.

---

## 2. Step-by-Step Mathematical Audit

### Section 1 (Reduction to Non-Negative Integer Budgets)
- Handles $n = 1$ ($\mathrm{OPT} = 0, p(v_0) = 0$) and all-$0$ budgets ($L = \lceil \log_2 2 \rceil = 1$).
- Scaling by $Q = \operatorname{lcm}_e \operatorname{denom}(B_e) \le \prod_e q_e$ preserves feasibility and scales revenue by $Q$, with $\log_2(\widetilde{W} + 2)$ polynomial (linear) in the binary input encoding size. Airtight.

### Section 2 (Lemma 1: Exact Recurrence and Attainment)
- Subgraphs $\widetilde{T}_c$ ($c \in C(v)$) partition $E(T_v)$ and share only $v$, so $R_v(y) = \sum_{c \in C(v)} h_c(y)$.
- For $x > B_v$, $h_v(x) = M_v$ (attained at $y_M$). For $0 \le x \le B_v$, verified $h_v(x) = \max(x + G_v(B_v - x), M_v)$ and attainment: when $y_M \le B_v - x$, $M_v = R_v(y_M) \le x + y_M + R_v(y_M) \le x + G_v(B_v - x)$, and setting $p(v) = y_M$ on any segment where $h_v(x) = M_v$ always yields revenue equal to $h_v(x)$ (even if $x + y_M \le B_v$, since $x + y_M + M_v \ge M_v = h_v(x) \ge x + y_M + M_v$). Leaf and $B_v = 0$ boundary cases check out cleanly.

### Section 3 (Admissibility, Claim A, and Lemmas 2–4)
- **Claim A (Maximizers at non-convex points):** Verified (i) smallest global maximizer $y^* \in \{0\} \cup (\mathrm{NC}(f) \cap [0, t_k])$, (ii) for every maximal constant interval $[a, b]$ ($a < b$) of $G$, the smallest maximizer $y_0$ of $f$ on $[0, a]$ lies in $\{0\} \cup (\mathrm{NC}(f) \cap [0, a])$ (holding equally for $f(y) = y + R(y)$ with $R$ admissible, since $f$ is piecewise affine, left-continuous on $(0,\infty)$, right-continuous at $0$, and upper semicontinuous), and (iii) continuity (no upward jumps in $f$), monotonicity, and piecewise affinity of $G$.
- **Lemma 2 (Non-convex breakpoint bound $|\mathrm{NC}(h_v)| \le s_v \le n - 1$):**
  - Checked all five transformations: sum ($\mathrm{NC}(R_v) \subseteq \bigcup_c \mathrm{NC}(h_c)$), $+y$ (unchanged), prefix max $G_v$ ($\mathrm{NC}(G_v) \subseteq \mathrm{NC}(f_v)$, verified both $f_v(t) < G_v(t)$ locally constant and $f_v(t) = G_v(t)$ giving $0 \le (G_v)'_-(t) \le (f_v)'_-(t) \le (f_v)'_+(t) \le (G_v)'_+(t)$), reflection $g_v(x) = x + G_v(B_v - x)$ (verified $(g_v)'_-(t) - (g_v)'_+(t) = (G_v)'_-(B_v - t) - (G_v)'_+(B_v - t)$ preserves non-convexity!), pointwise max $\hat{h}_v = \max(g_v, M_v)$ (verified $(\hat{h}_v)'_-(t) = \min(0, (g_v)'_-(t)) \le 0 \le \max(0, (g_v)'_+(t)) = (\hat{h}_v)'_+(t)$), and appending $M_v$ on $(B_v, \infty)$ (adds at most $\{B_v\}$ when $B_v > 0$, preserves admissibility since $\hat{h}_v(B_v) \ge M_v$). Airtight.
- **Lemma 3 (Convex breakpoint bound $|\mathrm{Conv}(h_v)| \le 6 s_v^2$ and total segments $\le 6 n^2$):**
  - Sum + $y$: $\le \sum_c |\mathrm{Conv}(h_c)| + (s_v - 1)$ (correctly accounting for child non-convex breakpoints that cancel into convex kinks of $R_v$).
  - Prefix max $G_v$: every new convex breakpoint $t \notin \mathrm{Conv}(f_v) \cup \mathrm{NC}(f_v)$ must be the right endpoint of a maximal constant interval $[a, t]$ of $G_v$, and its left endpoint satisfies $a = 0$ or $a \in \mathrm{NC}(G_v) \subseteq \mathrm{NC}(f_v)$, giving $\le |\mathrm{Conv}(f_v)| + 2|\mathrm{NC}(f_v)| + 1$.
  - Max with $M_v$: verified the connected-component argument for $U = \{x \in [0, B_v] : g_v(x) < M_v\}$. Between consecutive components $I_j, I_{j+1}$, the closed interval $[q_j, p_{j+1}] \subseteq (0, B_v)$ has $(g_v)'_-(q_j) > 0$ and $(g_v)'_+(p_{j+1}) < 0$, forcing at least one point of $\mathrm{NC}(g_v)$; pairwise disjointness of $[q_j, p_{j+1}]$ yields $r \le |\mathrm{NC}(g_v)| + 1$, hence $|\mathrm{Conv}(\hat{h}_v) \setminus \mathrm{Conv}(g_v)| \le 3|\mathrm{NC}(g_v)| + 2$.
  - Final induction algebra: $\sum_c 6 s_c^2 + 6 s_v - 2 \le 6(s_v - 1)^2 + 6 s_v - 2 = 6 s_v^2 - 6 s_v + 4 \le 6 s_v^2$, and child segment sum $\sum_c (6 s_c^2 + s_c + 1) \le 6(s_v - 1)^2 + 2(s_v - 1) \le 6 n^2$ for all $n \ge 1$. Airtight.
- **Lemma 4 (Integrality, slope, denominator, and intercept bounds):**
  - Verified that because flat levels of $G_v$ are attained at integer non-convex breakpoints $y_0 \in \{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z}$ (Claim A(ii)), denominators **never compound** across tree levels: every new breakpoint is either $(c_{\text{flat}} - c_f)/m_f$ (denominator $\le m_f \le d_v + 1$) or $(M_v - c_g)/m_g$ (denominator $\le |m_g| \le d_v$), giving $\operatorname{denom}(t) \le \max_{w \in V(T_v)} (d_w + 1) \le n - 1$ (since $r \notin V(T_v)$).
  - Verified slopes $m \in [-d_v, 1]$, intercepts $|c| \le W_v + d_v B_v \le (n - 1) W_v$ (using $d_v \le n - 2$ for $v \ne r$ and $m = 0$ for leaves), and $M_v \in \mathbb{Z} \cap [0, W]$ attained at $y_M \in \mathbb{Z} \cap [0, B_{\max}]$. Airtight.

### Section 4 (Optimal Integer Price Recovery & Complexity)
- Checked two subtle edge cases in top-down recovery:
  1. Updating `y_M` and `cur_y` on strict `>`: by upper semicontinuity and Claim A(i)–(ii), `y_M` is always the smallest global maximizer (hence in $\{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z}$), and any emitted flat piece of $G_v$ inherits an integer `cur_y` $\in [0, a]$ and integer `cur` (a convex breakpoint $b$ of a rising piece has $(f_v)'_+(b) > (f_v)'_-(b) > 0$, so `cur_y` is strictly overwritten before any flat piece can begin).
  2. Evaluating a `match` segment $(a, b, m, c_0)$ at its right endpoint $x = b$ (corresponding to left endpoint $a_G = B_v - b$ of a rising piece of $G_v$): upper semicontinuity implies $G_v(a_G) \ge f_v(a_G) \ge f_v(a_G^+) = G_v(a_G)$, so $f_v(a_G) = G_v(a_G)$ always holds (no downward jump can immediately precede a rising piece of $G_v$ without an intervening flat plateau). Thus $y^*(x) = B_v - x$ achieves exact revenue $h_v(x)$ at every point of a `match` segment, including both endpoints.
- Operation count $O(n^3 \log n)$ and bit-length bound $O(L + \log n)$ (including intermediate evaluations $m_R a + c_R$ with numerator $O(n^2 W)$ and denominator $\le n - 1$) are exact.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/chalermsook-cjtcs2013.013-gvp-trees/verify.py
1. AST self-audit passed (zero float, complex, Div, FloorDiv).
2. Edge cases passed (n=1,2,3,4, zero budgets, 50-path, 50-star).
3. Brute-force verification passed (200 half-int trees + 25 denom-6 trees).
4. Rational budget scaling test passed (11 trees, exact denom-6 match).
5. All-roots invariance passed (40 trees x 15 roots = 600 runs).
6. Invariant stress tests passed (sawtooth_20 nc=22, len=45; 20x n=80 max_len=45, max_nc=22, max_dx=3).
7. Remark 1 multigraph-path check passed: [5, 9, 15, 27, 53, 101, 201, 393, 785, 1553, 3105].
ALL_CHECKS_PASSED (elapsed=1.567s)
```
- Exit code: `0`, clean AST audit.

### 3.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_chalermsook.py`)
Wrote and ran an independent Python verifier from scratch checking:
1. Exact agreement between an independent tree DP (built via sorted breakpoint merging, without event sweeps) and an **exact continuous-price oracle** over all $p \in \mathbb{R}_{\ge 0}^n$ (enumerating all $2^{n-1}$ active forests $F \subseteq E(T)$ and solving each exact LP via `Fraction` Simplex with Bland's rule) on 120 random integer trees ($n = 2..8$, $B_e \le 10^5$, 15% zero budgets) and 30 random rational trees ($n = 2..7$, denominators in $\{1, 2, 3, 5, 7\}$).
2. Direct endpoint verification of $f_v(L) = G_v(L)$ and $f_v(R) = G_v(R)$ on every `match` segment and $f_v(\text{cur\_y}) = \text{cur}$ with $0 \le \text{cur\_y} \le L$ on every `const` segment.
3. Explicit adversarial star-of-arms tree ($n = 17$, $d_1 = 8$) achieving an exact non-integer rational breakpoint with denominator `8` ($= 1 + 7 \le n - 1$) while still recovering an exact integral optimal pricing.

Raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_chalermsook.py
INDEPENDENT_CHALERMSOOK_AUDIT_PASSED cont_lp_int=120 cont_lp_rat=30 hi_n=17 hi_max_denom=8 elapsed=0.20s
```
- Exit code: `0`.

---

## 4. Verdict

**`PASS`** — Complete, self-contained, and thoroughly verified against both the primary source and an independent continuous-LP oracle. Ready for Gate 3 novelty/citation sweep (`@watch-1`).
