# `check-2` Report — `wli-1207.1838-multipartite-kappa-con29`

**Verdict: `PASS`** (zero blocking mathematical defects; 2 minor non-blocking notes on `PROOF.md` L111/L113 script description and `Li-Mao_R2_.tex` L869 typo context).

## 1. Primary Source & Statement Verification

Inspected the extracted arXiv LaTeX source `tools/.arxiv_cache/eprint/1207.1838.src` → `Li-Mao_R2_.tex` (4,029 lines):

- **Shared theorem counter & numbering (`Li-Mao_R2_.tex` L48, L733–918):** `\newtheorem{con}[thm]{Conjecture}`. Section 2 (`\section{Results for some graph classes}`, L733) contains `th2-3, th2-4, th2-5, th2-6, th2-7, con2-8, con2-9` — confirming `\label{con2-9}` is **Conjecture 2.9** (L910–915), citing `\bibitem{WLi}` (L3807–3810): W. Li, *On the generalized connectivity of complete multipartite graphs*, Thesis for Doctor Degree, Nankai University, 2012.
- **Verbatim conjecture (`Li-Mao_R2_.tex` L910–915):**
  > For a complete multipartite graph $G$, we have $\kappa_k(G)=\kappa(S)$, where $S$ is a $k$-subset of $V(G)$ such that the number of vertices in each part but not in $S$ are almost the same.
  Exact verbatim match with `TARGET.md` L22 and `PROOF.md` L11.
- **Definitions (`Li-Mao_R2_.tex` L202–220):** $S$-Steiner tree, internally disjoint, $\kappa_G(S)$, and $\kappa_k(G)$ ($2 \le k \le n$) match `TARGET.md` L25 and `PROOF.md` L7–8 verbatim (including `"is a such subgraph"` in `TARGET.md`).
- **Context (`Li-Mao_R2_.tex` L865–896):** Preceding paragraphs explain *"almost the same"* / *"the same"* for the outside part counts $s_i = |V_i \setminus S|$. Both counterexample families achieve **exact equality** $s_1 = s_2 = s_3$, so they refute Conjecture 2.9 under every possible interpretation of *"almost the same"*.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional disproof (**FALSE**) of Conjecture 2.9 (Theorem 1 gives an infinite family with unbounded gap; Theorem 2 additionally satisfies $|S_{\mathrm{bal}} \cap V_i| \ge 1$ for all $i$ and $k = 6 > (n_1 - n_3) + 2 = 4$). Conjecture 2.8 (`\label{con2-8}`) is explicitly excluded.

## 2. Analytical Verification

- **Uniqueness of $S_{\mathrm{bal}}$ (`PROOF.md` L15–17):** In $K_{b+2,b+1,b}$ ($n = 3b+3$), whenever $k \in \{3, 6\}$ we have $3 \mid (n-k)$ with $q = (n-k)/3$. Any nonnegative integers $s_1, s_2, s_3$ summing to $3q$ with $|s_i - s_j| \le 1$ must satisfy $s_1 = s_2 = s_3 = q$ (else sum $\ge 3q+1$ or $\le 3q-1$). Thus $(|S \cap V_i|) = (b+2-q, b+1-q, b-q)$ uniquely determines $S$ up to automorphism. **Sound.**
- **Theorem 1 (`PROOF.md` L21–56, $k=3, b \ge 2$):**
  - Lower bound $\kappa(S_{\mathrm{bal}}) \ge 2b+1$: $T_0$ ($P_3$ inside $S_{\mathrm{bal}}$), $U_i$ ($K_{1,3}$ on $S_{\mathrm{bal}} \cup \{c_i\}$, $1 \le i \le b$), and $W_i$ ($5$-vertex, $4$-edge tree on $S_{\mathrm{bal}} \cup \{a_{2+i}, b_{1+i}\}$, $1 \le i \le b$) all lie in $G$, are connected with $|E| = |V|-1$, partition $V(G)\setminus S_{\mathrm{bal}}$, and have pairwise disjoint edge sets (only $T_0$ uses edges in $G[S_{\mathrm{bal}}]$). **Exact.**
  - Upper bound $\kappa(S_{\mathrm{bal}}) \le 2b+1$: total weight $2 \cdot 1 + b \cdot 2 + 2b \cdot 1 = 4b+2$. Every case ($U_T = \emptyset$, $U_T \cap V_3 \neq \emptyset$, $U_T = \{u\} \subset V_1\setminus S_{\mathrm{bal}}$ forcing $e_T \ge 2$ and weight $\ge 3$, $U_T = \{u\} \subset V_2\setminus S_{\mathrm{bal}}$ forcing $e_T \ge 1$ and weight $\ge 2$, and $|U_T| \ge 2$) yields weight $\ge 2$, so $2\kappa(S_{\mathrm{bal}}) \le 4b+2$. **Exact.**
  - Upper bound $\kappa(S_1) \le \lfloor (3b+3)/2 \rfloor$: total weight $3 + 3b$. Every case ($|U_T|=0$, $|U_T|=1$, $|U_T|\ge 2$) yields $e_T + |U_T| \ge 2$, so $2\kappa(S_1) \le 3b+3$. Gap identity $2b+1 - \lfloor (3b+3)/2 \rfloor = \lceil (b-1)/2 \rceil \ge 1$ for all $b \ge 2$. Explicit $4$ trees for $K_{4,3,2}$ checked by hand and script. **Exact.**
- **Theorem 2 (`PROOF.md` L60–104, $k=6, b = 6$ or $b \ge 9$):**
  - $q = b-1$, $k = 6 > (b+2) - b + 2 = 4$, $(|S_{\mathrm{bal}} \cap V_i|) = (3,2,1)$, $(|S_{\mathrm{eq}} \cap V_i|) = (2,2,2)$ (valid since $b-2 \ge 4$).
  - Upper bound $\kappa(S_{\mathrm{eq}}) \le \lfloor (3b+3)/2 \rfloor = \lfloor (3q+6)/2 \rfloor$: $|E(G[S_{\mathrm{eq}}])| = 12$, $|V\setminus S_{\mathrm{eq}}| = 3q = 3b-3$, total weight $12 + 6q = 6b+6$; every regime ($|U_T|=0 \Rightarrow w=5$, $|U_T|=1 \Rightarrow e_T\ge 2, w\ge 4$, $|U_T|\ge 2 \Rightarrow w\ge 4$) has weight $\ge 4$. **Exact.**
  - Type-2 helper $P(u, v)$ ($u \in V_i\setminus S_{\mathrm{bal}}, v \in V_j\setminus S_{\mathrm{bal}}, i \neq j$): $7$ edges on $8$ vertices, all between distinct parts, zero edges in $G[S_{\mathrm{bal}}]$, connected. **Exact.**
  - $b = 6$ ($K_{8,7,6}$): $5$ trees on $c_2,\dots,c_6$ + $1$ on $a_4$ + $1$ on $b_3$ + $4$ Type-2 trees $P(a_{4+i}, b_{3+i})$ = $11$ internally disjoint trees (using $10/11$ inside edges, only $a_1 b_2$ unused) $> 10 = \lfloor 21/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$. **Exact.**
  - $b \ge 9$ ($q \ge 8$): $5$ trees on $c_2,\dots,c_6$ + $3$ trees on $b_3,b_4,b_5$ (using all $6$ edges between $\{a_1,a_2,a_3\}$ and $\{b_1,b_2\}$) + Type-2 trees with $t_{23} = \lceil (q-8)/2 \rceil \ge 0$, $t_{13} = (q-5) - t_{23} = \lfloor (q-2)/2 \rfloor \ge 3$, $t_{12} = (q-3) - t_{23} = t_{13}+2 \ge 5$; unused pools have sizes $(q, q-3, q-5)$, demands are $(t_{12}+t_{13} \in \{q-1,q\}, q-3, q-5)$, and total tree count is $8 + (2q - 8 - t_{23}) = \lfloor (3q+8)/2 \rfloor = \lfloor (3b+5)/2 \rfloor = \lfloor (3b+3)/2 \rfloor + 1 > \lfloor (3b+3)/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$. **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_wli1207.py` (written purely from `Li-Mao_R2_.tex` and `PROOF.md`, before reading `verify.py`). Verifies exhaustive subset uniqueness on $K_{4,3,2}, K_{5,4,3}, K_{6,5,4}, K_{8,7,6}$, full Theorem 1 packings ($b=2..35$) + $4$ trees on $S_1 \subset K_{4,3,2}$, Theorem 2 $b=6$ ($11$ trees, $10/11$ inside edges, only $a_1b_2$ unused) and $b=9..45$ ($\lfloor(3b+5)/2\rfloor$ trees), degree-deficit charging checks for $|U_T| \le 1$, and gap arithmetic for $b=2..200$.
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] Exhaustive subset uniqueness of S_bal (K_{4,3,2}, K_{5,4,3}, K_{6,5,4}, K_{8,7,6})
  [PASS] Theorem 1: 2b+1 trees + charging + gap for b=2..35, and 4 trees for S_1 in K_{4,3,2}
  [PASS] Theorem 2 (b=6, K_{8,7,6}): 11 trees, 10/11 inside edges (only a1b2 unused), 11 > 10
  [PASS] Theorem 2 (b=9..45): exact (3b+5)//2 internally disjoint trees > (3b+3)//2 >= kappa(S_eq)
  [PASS] Gap checks b=2..200 and S_eq charging exactness on K_{8,7,6}
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  SUITE 1 PASSED: Thm 1 (K_{4,3,2} (84, 18), K_{5,4,3} (220, 40); packings b=2..30; bounds b=2..200)
  SUITE 2 PASSED: Thm 2 (K_{8,7,6} (54264, 7056), 11>10; packings b=9..40)
  SUITE 3 PASSED: Charging weights & closed-form identities b=2..200
  ALL 3 SUITES PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_wli1207.py: bad=[]
  verify.py: bad=[]
  ```

## 4. Minor Non-Blocking Notes

1. **`PROOF.md` L111 & L113 description of `verify.py`:**
   - L111 states `verify.py` checks exhaustive subset uniqueness *"for $b = 2, 3, 4$, $k = 3$ and $b = 6$, $k = 6$"*, whereas `verify.py` L157–158 checks $b = 2$ ($K_{4,3,2}$) and $b = 3$ ($K_{5,4,3}$) (not $b = 4$, $K_{6,5,4}$). Note that $b = 4$ is independently checked by `check2_wli1207.py` and the general proof at L17 holds for all $b \ge 2$.
   - L113 says `verify.py` verifies *"Every case of the charging upper bounds"*; in code (`verify.py` L293–302), `suite_charging_checks()` checks the arithmetic minima of the hardcoded case totals (the analytical proofs themselves at L41–55 and L72–77 are completely sound).
2. **Primary-source typo (`Li-Mao_R2_.tex` L869–871):** In the $K_{a,b}$ context paragraph, Li–Mao prints $\frac{a-b+k-1}{2}$ twice for the outside counts when $a-b+k$ is odd (clearly a typo for differing by $1$). Unaffected here because Theorems 1 and 2 have strict equality $s_1 = s_2 = s_3$.
