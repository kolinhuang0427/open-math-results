# Gate 1 Independent Verification — `chalermsook-cjtcs2013.013-gvp-trees`

**Verdict: PASS** (0 blocking defects; 0 mathematical errors; 1 minor scope/clarity note already disclosed in `TARGET.md` & Remark 1)

## 1. Hygiene & Local Dedup
- Checked `targets/chalermsook-cjtcs2013.013-gvp-trees/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (no prior `chalermsook`, `cjtcs2013.013`, `1203.1940`, or GVP entry in `targets/`, `INDEX.md`, or `RESULTS.md`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF: `https://cjtcs.cs.uchicago.edu/articles/2013/13/cj13-13.pdf` (19 pp., 264 KB, CC-BY, `doi:10.4086/cjtcs.2013.013`, published Nov 9, 2013) to verifier scratch.
- Verified verbatim statements:
  - §1 (p. 2): GVP objective $\max_{p:V\to\mathbb{R}_+\cup\{0\}} \sum_{uv\in E} (p(u)+p(v))\mathbf{1}[p(u)+p(v)\le B_e]$.
  - §1.1 (p. 3): *"GVP is not known to be NP-hard on trees."*
  - §4.1, Theorem 4.1 (p. 7): parallel edges explicitly introduced (*"make a copy of $e$ and add it to the instance... (parallel) edges of $E$"*).
  - §6.2 (p. 14): *"when the input graph has degree at most two, i.e. when in consists of paths and cycle, the problem can be solved in polynomial time."*
  - §7 *Open Problems* (p. 15): *"We believe that this problem remains NP-hard even on trees."*
- Simple-tree scope matches §6.2 and standard terminology; parallel-edge ("multi-tree") distinction is cleanly disclosed in `TARGET.md` and `PROOF.md` Remark 1.

## 3. Hand Audit & Clean-Room Check (`scratch/check_chalermsook13.py`)
- **Line-by-line mathematical audit of `PROOF.md` (192 lines):**
  - **§1 (Scaling):** $Q = \operatorname{lcm}_e q_e \le \prod_e q_e$ has bit-length polynomial in input size; scales budgets, prices, and optimal revenue identically. Exact.
  - **Lemma 1 (Exact recurrence & attainment):** Splitting $y \le B_v - x$ vs $y > B_v - x$ gives $h_v(x) = \max(x + G_v(B_v - x), M_v)$ on $[0, B_v]$ and $M_v$ on $(B_v, \infty)$; handles $y_M \le B_v - x$ via $x, y_M \ge 0$, leaves, and $B_v = 0$. Exact.
  - **Claim A (Maximizers & prefix max):** Admissibility (left-continuity, right-continuity at $0$, USC, eventual constancy) ensures smallest global maximizer lies in $\{0\} \cup (\mathrm{NC}(f) \cap [0, t_k])$, every maximal constant interval $[a, b]$ of $G$ attains $G(a) = f(y_0)$ for some $y_0 \in \{0\} \cup (\mathrm{NC}(f) \cap [0, a])$, and $G$ is continuous, non-decreasing, and piecewise affine (also when $f = y + R$ has final slope $1$). Exact.
  - **Lemma 2 (Non-convex breakpoints):** Verified `NC` preservation through sum, $+y$, prefix maximum $G_v$ (at $t \notin \mathrm{NC}(f_v)$ with $f_v(t)=G_v(t)$, $G'_-(t) \le f'_-(t) \le f'_+(t) \le \max(0, f'_+(t)) = G'_+(t)$), reflection $x + G_v(B_v - x)$ ($g'_-(x) - g'_+(x) = G'_-(B_v-x) - G'_+(B_v-x)$), $\max(g_v, M_v)$, and appending constant $M_v$ on $(B_v, \infty)$ (adding at most $\{B_v\}$ when $B_v > 0$, downward jump only at $B_v$). Gives $|\mathrm{NC}(h_v)| \le s_v \le n - 1$. Exact.
  - **Lemma 3 (Convex breakpoints & segment bound):** Checked every term of $(s_v - 1) + (2(s_v - 1) + 1) + (3(s_v - 1) + 2) + 1 = 6 s_v - 2$, disjointness of $[q_j, p_{j+1}]$ separating connected components of $\{g_v < M_v\}$, and induction $6(s_v - 1)^2 + 6 s_v - 2 = 6 s_v^2 - 6 s_v + 4 \le 6 s_v^2$ for all $s_v \ge 1$. Total child segments $\le 6(s_v - 1)^2 + 2(s_v - 1) \le 6 n^2$. Exact.
  - **Lemma 4 (Integrality, slopes, denominators, bit-length):** Verified $\mathrm{NC}(h_v) \subseteq \mathbb{Z} \cap [0, B_v]$, integer slopes $m \in [-d_v, 1]$ (since $m_R \le d_v \implies m_f \le d_v + 1 \implies m_G \in [0, d_v + 1] \implies m_g = 1 - m_G \in [-d_v, 1]$), integer intercepts ($y_0 \in \{0\} \cup \mathrm{NC}(R_v) \subseteq \mathbb{Z}$), breakpoint denominators $\le \max_{w \in V(T_v)}(d_w + 1) \le n - 1$ (since $r \notin V(T_v)$), $|c| \le W_v + d_v B_v \le (n - 1) W_v$ (incl. $n=2$ where $d_v=0, m=0$), and $M_v \in \mathbb{Z} \cap [0, W]$ attained at $y_M \in \mathbb{Z} \cap [0, B_{\max}]$. Exact.
  - **§4 (Recovery & complexity):** Verified `const` ($y_M$ and $y_0$) and `match` ($B_v - x$) rules including endpoints under left-continuity and `cur_y` maintenance during `G_v` scan; verified $O(n^3 \log n)$ operations/comparisons and $O(L + \log n)$ bit-length (including intermediate $m_R a + c_R$ of numerator $O(n^2 W)$ and denominator $\le n - 1$). Exact.
- **Clean-room verifier (`scratch/check_chalermsook13.py`):** Independently implemented the exact `Fraction` DP, optimal integer price recovery, and runtime assertions for Lemmas 1–4; tested trivial/edge cases ($n=1,2,3,4,5,6$, zero budgets, fractional-breakpoint star), 60 random trees vs exhaustive brute force, 30 larger random trees ($n \in [10,22], B \le 500$) with root invariance, and rational scaling (`Q = 60`).
- Executed `.venv/bin/python -B -W error -u scratch/check_chalermsook13.py` (exit `0`):
  ```
  CLEAN_ROOM_CHALERMSOOK13_ALL_OK
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/chalermsook-cjtcs2013.013-gvp-trees/verify.py` (648 lines) in full.
- External AST audit:
  - `IMPORTS: ['ast', 'builtins', 'fractions.Fraction', 'random', 'sys', 'time']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/chalermsook-cjtcs2013.013-gvp-trees/verify.py` (exit `0`):
  ```
  1. AST self-audit passed (zero float, complex, Div, FloorDiv).
  2. Edge cases passed (n=1,2,3,4, zero budgets, 50-path, 50-star).
  3. Brute-force verification passed (200 half-int trees + 25 denom-6 trees).
  4. Rational budget scaling test passed (11 trees, exact denom-6 match).
  5. All-roots invariance passed (40 trees x 15 roots = 600 runs).
  6. Invariant stress tests passed (sawtooth_20 nc=22, len=45; 20x n=80 max_len=45, max_nc=22, max_dx=3).
  7. Remark 1 multigraph-path check passed: [5, 9, 15, 27, 53, 101, 201, 393, 785, 1553, 3105].
  ALL_CHECKS_PASSED (elapsed=1.508s)
  ```
- Code logic matches `PROOF.md` (including the exact 2-parallel-edge DP recurrence in `multigraph_path_seg_counts` using `k in (2, 1)` for Remark 1).

## 5. Non-Blocking Notes
- Remark 1 (`PROOF.md:189`): minor clarity check confirms `verify.py` uses the exact 2-parallel-edge recurrence $\max(M, \max_{x+y\le b_1}(2(x+y)+h(y)), \max_{x+y\le b_2}((x+y)+h(y)))$, producing the reported sequence `[5, 9, 15, 27, 53, 101, 201, 393, 785, 1553, 3105]`.

## 6. Residuals for Gate 2 / Gate 3
- Verify no post-2013 paper already gave a polynomial-time algorithm for Graph Vertex Pricing (GVP) on simple trees (or proved it NP-hard on simple trees / multi-trees). (Routed to `watch-4`.)
