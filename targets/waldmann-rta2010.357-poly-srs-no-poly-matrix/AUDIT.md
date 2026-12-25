# Blind Adversarial Audit: `waldmann-rta2010.357-poly-srs-no-poly-matrix`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

The counterexample and proof in `COUNTEREXAMPLE.md` are **mathematically sound, complete, and faithfully aligned with the primary source**. The explicit 15-rule string rewriting system $S^*$ over 10 symbols is terminating with cubic derivational complexity $\mathrm{dc}_{S^*}(N) \le 95 N^3 = \Theta(N^3)$, and admits no strictly compatible, monotone, polynomially bounded matrix interpretation over $\mathbb{N}$ of any dimension $d \ge 1$. This gives an affirmative (**YES**) answer to the general string-rewriting open question posed in Johannes Waldmann, *Polynomially Bounded Matrix Interpretations*, *RTA 2010*, *LIPIcs* **6**:357–372, §10 (p. 370), while accurately and explicitly disclaiming the stronger match-bounded sub-question, the concrete benchmarks `z001`/`z086`, and the $\mathbb{Q}$-weighted automaton decidability question (p. 371).

Both the author's zero-float verification script `verify.py` and an independent zero-shared-code verifier (`/tmp/audit_waldmann.py`) pass with exit code `0`.

---

## 1. Primary-Source Verification

Downloaded the published Version of Record directly from Schloss Dagstuhl DROPS (`/tmp/rta2010_357.pdf`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.357/LIPIcs.RTA.2010.357.pdf`, 16 pages, *LIPIcs* **6**:357–372, `DOI: 10.4230/LIPIcs.RTA.2010.357`, license `CC-BY-NC-ND 3.0`) and inspected the full paper.

1. **Exact Open Question (§10, *Discussion*, p. 370 / PDF p. 14):**
   > *"Does there exist a rewriting system with polynomially bounded complexity that does not admit a polynomially bounded matrix interpretation? It is easy to answer “yes” for term rewriting: it was already noted in [End08] that the ground rewriting system $\{f(a,b) \to f(b,b),\, f(b,a) \to f(a,a)\}$ does not admit a matrix interpretation. Its derivational complexity obviously is linear. The question seems much harder for string rewriting, even in the following restricted setting: Do all match-bounded string rewriting systems have a polynomially (even linearly) bounded matrix interpretation?"*

   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.

2. **Exact Definitions (§2, *Matrix Interpretations*, pp. 358–360):**
   - For string rewriting over alphabet $\Sigma$, each symbol $c \in \Sigma$ is interpreted by an affine map $[c](x) = M_c x + v_c$ with $M_c \in \mathbb{N}^{d\times d}$, $v_c \in \mathbb{N}^d$, extended homomorphically by $[cw](x) = [c]([w](x))$, with monotonicity $(M_c)_{1,1} \ge 1$ and compatibility $[l] > [r]$ ($M_l \ge M_r$, $v_l \ge v_r$, $(v_l)_1 > (v_r)_1$).
   - The standard semigroup embedding $\mu(c) = \begin{pmatrix} M_c & v_c \\ 0 & 1 \end{pmatrix} \in \mathbb{N}^{(d+1)\times(d+1)}$ satisfies $\mu(uv) = \mu(u)\mu(v)$ and $[w](\vec{0})_1 = \mu(w)_{1,d+1}$; polynomial boundedness means $\mu(w)_{1,d+1} \le C(|w|+1)^g$ for some $C, g \in \mathbb{N}$ and all $w \in \Sigma^*$.
   - The remark in §5 handling arbitrary nullary constants $[\bot] = v_\bot \in \mathbb{N}^d$ (via $\tilde{v} = (v_\bot, 1)^\top$ and $Q_{\mathrm{trim}}(\tilde{v})$) and reversed composition $[cw](x) = [w]([c](x))$ (via transposition $\mu(c)^\top$ swapping roles of states $1$ and $d+1$) is verified valid: state $1$ always has self-loop $(M_b)_{1,1} \ge 1$ and lies in $Q_{\mathrm{trim}}(\tilde{v})$ because any rule $l \to r$ gives $(\mu(l)\tilde{v})_1 = [l(v_\bot)]_1 > [r(v_\bot)]_1 \ge 0$, so $(\mu(l)\tilde{v})_1 \ge 1$ and $\mu(\varepsilon)_{1,1} = 1$.

3. **Scope & Non-Claims:**
   - Correctly notes that match-bounded SRS have linear derivational complexity, whereas $\mathrm{dc}_{S^*}(N) = \Theta(N^3)$, so $S^*$ is **not** match-bounded and resolves only the general string-rewriting question (**YES**), leaving open the match-bounded sub-question, `z001`/`z086`, and $\mathbb{Q}$-weighted automata (p. 371).

---

## 2. Step-by-Step Mathematical Audit

### Section 2 (Construction of $S^*$)
- Checked all 15 rules over $\Sigma = \{X, Y, R, f, L, M, a, A, b, B\}$:
  - $R$-rules (1–2): `RA -> AR`, `Ra -> Af`
  - $f$-rules (3–6): `fa -> af`, `fB -> Bf`, `fb -> BL`, `fY -> BMY`
  - $L$-rules (7–10): `aL -> La`, `BL -> LB`, `AL -> LA`, `XL -> XR`
  - $M$-rules (11–15): `AM -> Ma`, `aM -> Ma`, `BM -> Mb`, `bM -> Mb`, `XM -> XR`
- Every LHS and RHS has exactly one marker in $\mathcal{K} = \{R, f, L, M\}$. All 15 LHSs are distinct; no two rules with the same marker overlap; no LHS starts with `Y` or ends with `X`; every rule preserves the count and positions of `X` and `Y` relative to markers (nothing crosses `X` or `Y`).

### Section 3 (Lemma 1: Key Derivation & Cubic Lower Bound)
- Verified each round $k \in \{0, \dots, m-1\}$ on $X R A^k a^{n-k} B^k b^{m-k} Y$ ($n \ge 1, 0 \le m < n$):
  - Step count: $k$ (`RA`) $+ 1$ (`Ra`) $+ (n - k - 1)$ (`fa`) $+ k$ (`fB`) $+ 1$ (`fb`) $+ (k + 1)$ (`BL`) $+ (n - k - 1)$ (`aL`) $+ (k + 1)$ (`AL`) $+ 1$ (`XL`) $= 2n + 2k + 3$. Since $n - k \ge n - m + 1 \ge 2$ and $m - k \ge 1$, every step is forced and unique.
- Verified final round $k = m$ on $X R A^m a^{n-m} B^m Y$:
  - Step count: $m$ (`RA`) $+ 1$ (`Ra`, valid since $n - m \ge 1$) $+ (n - m - 1)$ (`fa`) $+ m$ (`fB`) $+ 1$ (`fY`) $+ (m + 1)$ (`BM`) $+ (n - m - 1)$ (`aM`) $+ (m + 1)$ (`AM`) $+ 1$ (`XM`) $= 2n + 2m + 3$.
- Summing $\sum_{k=0}^m (2n + 2k + 3) = (m+1)(2n+3) + m(m+1) = (m+1)(2n+m+3)$ is exact.
- Chaining $m = 0, \dots, n - 1$ from $X R a^n Y$ (length $n+3$) gives $\sum_{m=0}^{n-1} (m+1)(2n+m+3) = \frac{n(n+1)(8n+7)}{6} = \Omega(n^3)$, exact for all $n \ge 1$.

### Section 4 (Theorem 2: Cubic Upper Bound $\mathrm{dc}_{S^*}(N) \le 95 N^3$)
- **Chunk decomposition:** Checked carefully for edge cases (`XX`, `XY`, `YX`, `YY`, empty chunks). Because no LHS starts with `Y`, ends with `X`, or creates/deletes `X`/`Y`, maximal factors between delimiters cannot interact, and $d_L \in \{\varepsilon, X\}$, $d_R \in \{\varepsilon, Y\}$ are fixed per chunk. Moreover, interior lengths satisfy $\sum_i L_i \le N$ and $\sum_i 95 L_i^3 \le 95(\sum_i L_i)^3 \le 95 N^3$.
- **Invariants 1–3:**
  - Every rule preserves $|\cdot|_{\mathcal{K}}$ and marker order $m_1, \dots, m_K$ (no swaps of two markers, since each rule has only one marker).
  - Every rule preserves $|\cdot|_{\mathcal{A}}$ (`a, A`).
  - Only rule 6 (`fY -> BMY`) changes length (+1), so $|u_t| \le L + S$ for all $t$.
- **Invariant 4 ($S \le A_0 + 1 \le L + 1$):** Checked all four cases:
  - $K = 0$ or $d_R = \varepsilon \implies S = 0$.
  - $K \ge 2, d_R = Y \implies$ only $m_K$ can touch $Y$ to fire rule 6, becoming $M$; $m_K$ can never reach $X$ because $m_1, \dots, m_{K-1}$ stay strictly left of $m_K$, so $m_K$ stays $M$ forever, giving $S \le 1$.
  - $K = 1, d_R = Y, d_L = \varepsilon \implies$ rule 15 (`XM -> XR`) cannot fire, so $S \le 1$.
  - $K = 1, d_L = X, d_R = Y, S \ge 2$: carefully checked arbitrary mixed words $z \in \{a, b\}^*$ (e.g., $z = a^2 b a^3 b$, where $a$'s appear after $b$'s!). Because $f$ stops at the **leftmost** $b$ (rule 5: `fb -> BL`), `L` never encounters a `b` while moving left (`bL` has no rule, and indeed no `b` lies left of the leftmost `b`!). Thus `L` always reaches `X` cleanly without stalling on an earlier `b`, converting exactly one leading $a \mapsto A$ and the leftmost $b \mapsto B$ per round. Hence rule 6 fires from $X R z_j Y$ iff $q(z_j) < p(z_j)$, yielding $z_{j+1} = z_j b$ with $p(z_{j+1}) = p(z_j)$ (since $p(z_j) > q(z_j) \ge 1$) and $q(z_{j+1}) = q(z_j) + 1$. Thus $S - 1 \le q(z_{S-1}) < p(z_{S-1}) \le A_0 \implies S \le A_0 < A_0 + 1$. Completely airtight, including the case of $a$'s interspersed after $b$'s!
  - Therefore $\ell_{\max} = L + S \le 2L + 1 \le 3L$ for $L \ge 1$.
- **Groups (a)–(e) step bounds:**
  - Verified a subtle potential hazard: could rule 6 (`fY -> BMY`) shift the index of another marker? No! Rule 6 acts only at the **rightmost** boundary `Y` (on $m_K$), so it only inserts a symbol strictly to the right of $m_1, \dots, m_{K-1}$ and preserves the indices of all markers $m_1, \dots, m_{K-1}$ (and turns $m_K$ into $M$ at index $|u_t|-1 \le \ell_{\max}-1$). No other rule changes string length.
  - Group (a): $S \le L + 1$.
  - Group (b): rule 15 (`XM -> XR`) acts only on $m_1$; $m_1$ enters state $M$ at most $S + 1$ times (at $t=0$ or via rule 6 when $K=1$), so $\le L + 2$.
  - Group (c): rules 11–14 (`M`-moves) strictly decrease the marker's 0-based index in $u_t$ (unaffected by any other marker's rules, including rule 6 on a marker to its right); total $M$-entries $\le K + S \le 2L + 1$, each taking $\le \ell_{\max} - 1$ steps, giving $\le (2L + 1)\ell_{\max}$.
  - Group (d): for $m_2, \dots, m_K$ ($K - 1 \le L - 1$ markers), rules 10 and 15 never fire, so states progress acyclically $R \to f \to L$ (or $f \to M$, never leaving $M$); rules 1–5 strictly increase index ($\le \ell_{\max} - 1$ times) and rules 7–9 strictly decrease index ($\le \ell_{\max} - 1$ times); total $\le 2(L - 1)\ell_{\max}$ (also holds for $K = 0, 1$ since $L \ge 1 \implies 2(L-1)\ell_{\max} \ge 0$).
  - Group (e): rules 1–5, 7–10 on $m_1$, split into $\le S + 1 \le L + 2$ epochs separated by rule 6 on $m_1$. Verified the key monotonicity claim inside an epoch: no rule of $m_1$ creates `b`; if $K \ge 2$, the only rules creating `b` are `BM -> Mb` and `bM -> Mb`, which emit `b` strictly to the **right** of $m_2$, so $m_2$ can never increase the `b`-count in the open interval $(m_1, m_2)$ (and $m_3, \dots, m_K$ stay right of $m_2$). Even if $m_1$ is initially `L` with `b` to its left, `bL` has no rule so $m_1$ never crosses a `b` from right to left to move a `b` into $(m_1, m_2)$. Hence within an epoch, the number of `b`'s strictly between $m_1$ and $m_2$ (or right of $m_1$ when $K=1$) never increases and starts $< \ell_{\max}$ (so $\le \ell_{\max} - 1 < \ell_{\max}$). Thus rule 5 (`fb -> BL`) fires $\le \ell_{\max}$ times, rule 10 (`XL -> XR`) fires $\le \ell_{\max} + 1$ times, and splitting at rule 10 yields $\le \ell_{\max} + 2$ rounds. Within each round, every rule in 1–5 (including `fb -> BL`, which moves the marker from index $i$ to $i+1$) strictly increases $m_1$'s index ($\le \ell_{\max} - 1$ steps), and every rule in 7–9 strictly decreases $m_1$'s index ($\le \ell_{\max} - 1$ steps), giving $\le (\ell_{\max} + 2)\cdot 2(\ell_{\max} - 1) + (\ell_{\max} + 1) = 2\ell_{\max}^2 + 3\ell_{\max} - 3 \le 2\ell_{\max}^2 + 3\ell_{\max}$ per epoch.
- **Final summation algebra:**
  $$(L+1) + (L+2) + (2L+1)\ell_{\max} + 2(L-1)\ell_{\max} + (L+2)(2\ell_{\max}^2 + 3\ell_{\max})$$
  $$= (2L+3) + (4L-1)\ell_{\max} + (L+2)(2\ell_{\max}^2 + 3\ell_{\max})$$
  Substituting $\ell_{\max} \le 3L$ (valid since $4L - 1 > 0$ for $L \ge 1$):
  $$(2L+3) + (12L^2 - 3L) + (L+2)(18L^2 + 9L) = 18L^3 + (12 + 9 + 36)L^2 + (2 - 3 + 18)L + 3 = 18L^3 + 57L^2 + 17L + 3 \le 95 L^3.$$
  Exact!

### Section 5 (Lemma 3 & Theorem 4: Walk-Pumping & Impossibility)
- **Trim state set & identity ($\star$):** Checked non-emptiness ($S^* \neq \emptyset \implies \exists l \to r$ with $\mu(l)_{1,d+1} \ge 1 \implies 1, d+1 \in Q_{\mathrm{trim}} \implies m = |Q_{\mathrm{trim}}| \ge 2$). By nonnegativity of $\mu$, any nonzero walk contributing to $\mu(w_1 b^k w_2)_{1,d+1}$ has every intermediate vertex $q_t \in Q_{\mathrm{trim}}$, proving ($\star$).
- **Structure of nontrivial SCCs:** Checked both branches of the Claim:
  - Edge $(u, v)$ in $G[C]$ with weight $\ge 2 \implies$ closed walk at $u$ of length $t \ge 1$ and weight $\ge 2 \implies (B_{\mathrm{trim}}^t)_{u,u} \ge 2$.
  - Vertex $u \in C$ with two distinct outgoing edges in $G[C] \implies$ two closed walks $\gamma_1, \gamma_2$ at $u$ of lengths $t_1, t_2 \ge 1$ with distinct first edges; $\gamma_1^{t_2}$ and $\gamma_2^{t_1}$ have common length $t = t_1 t_2 \ge 1$, distinct first edges, and weight $\ge 1$ each $\implies (B_{\mathrm{trim}}^t)_{u,u} \ge 2$.
  - In either case, $(\star)$ yields $\mu(w_1 b^{kt} w_2)_{1,d+1} \ge ((B_{\mathrm{trim}}^t)_{u,u})^k \ge 2^k$ for all $k \ge 1$, contradicting polynomial boundedness.
  - Thus every nontrivial SCC $C$ has all edge weights $1$ and outdegree $1$ in $G[C]$, forcing $G[C]$ to be a simple directed cycle. Since $(M_b)_{1,1} \ge 1$ and $1 \in Q_{\mathrm{trim}}$, state $1$ has a self-loop, so at least one nontrivial SCC exists and $p = \operatorname{lcm}\{|C|\} \ge 1$ is well-defined.
- **Weight-preserving injection $\varphi$:**
  - Any length-$m$ walk $P = (v_0, \dots, v_m)$ in $G$ visits $m+1$ vertices in $Q_{\mathrm{trim}}$ ($|Q_{\mathrm{trim}}| = m$), so by pigeonhole some vertex repeats, forcing its SCC to be nontrivial.
  - Letting $t^* \in \{0, \dots, m\}$ be the **minimum** index with $v_{t^*}$ in a nontrivial SCC $C$, inserting the unique length-$p$ weight-$1$ closed walk $(v_{t^*} = s_0, \dots, s_p = v_{t^*})$ around $C$ yields a valid length-$(m+p)$ walk $\varphi(P)$ from $i$ to $j$ with $\mathrm{wt}(\varphi(P)) = \mathrm{wt}(P)$ (including the boundary case $t^* = m$).
  - Injectivity is exact: the vertices preceding index $t^*$ in $\varphi(P)$ are unchanged and lie in trivial SCCs, while position $t^*$ is the first vertex in a nontrivial SCC, uniquely identifying $t^*$ and hence recovering $P$ by deleting $(u_{t^*+1}, \dots, u_{t^*+p})$.
  - Hence $(B_{\mathrm{trim}}^m)_{i,j} \le (B_{\mathrm{trim}}^{m+p})_{i,j}$ for all $i, j \in Q_{\mathrm{trim}}$.
- **Theorem 4 contradiction:** Choosing $n := m + p + 1$ gives $0 \le m < m + p < n$, so Lemma 1 yields $X R a^n b^m Y \to_{S^*}^+ X R a^n b^{m+p} Y$, hence $\mu(X R a^n b^m Y)_{1,d+1} > \mu(X R a^n b^{m+p} Y)_{1,d+1}$, contradicting ($\star$) + Lemma 3 + nonnegativity of $\mu$.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
Executed cleanly with strict warning enforcement:
```text
$ .venv/bin/python -B -W error -u targets/waldmann-rta2010.357-poly-srs-no-poly-matrix/verify.py
PASS key_deriv_pairs=55 max_n=10 exhaustive_words=11110 max_by_len={1: 0, 2: 2, 3: 4, 4: 13} adv=24 XRaaaaabbaaaY=338 rand_chunks=2000 rand_max_steps=88 multi_words=300 pumping_m=10 pumping_p=6 pumping_lhs=118654 pumping_rhs=573293 ast=clean
```
- Exit code: `0`.
- Inspected `verify.py` completely: pure integer arithmetic, clean AST self-audit (zero floats/complex/divisions), checks all 55 pairs $(n, m)$ with $1 \le n \le 10$, exact exhaustive DAG longest-path search over all 11,110 words of length $1 \le N \le 4$, 24 adversarial chunks (including `XRaaaaabbaaaY` with interspersed $a$'s after $b$'s, taking 338 steps), 2,000 random single chunks, 300 random multi-chunk words, and explicit walk-pumping verification on a 10-state graph ($p = 6$).

### 3.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_waldmann.py`)
Wrote and ran an independent Python script from scratch (`/tmp/audit_waldmann.py`, sharing zero code with `verify.py`) verifying:
1. Exact Lemma 1 step counts and uniqueness of redexes for all $1 \le n \le 8, 0 \le m < n$, and exact chained lower bound $\frac{n(n+1)(8n+7)}{6}$.
2. Exact memoized longest-path DFS across **all** nondeterministic rewrite branches (detecting any cycle immediately via recursion stack) on all 1,110 words of length $1..3$, 25 tricky multi-marker and interspersed-$a$/$b$ words up to length 9 (including `XRababaY`, `XMRabY`, `XRbMabY`, `XRRaabbbY`, `XRfaMbLY`, `XYXRaaabY`), and 400 random branching words of length $5..8$, verifying termination, exact invariance of marker count/order and $a$-count, $S \le A_0 + 1$, and $\text{steps} \le 95 N^3$.
3. Explicit construction of the walk-pumping map $\varphi$ and its exact left inverse $\varphi^{-1}$ on all 56 length-$m$ walks of an independently constructed 7-vertex graph with 1-, 2-, and 3-cycles ($p = 6$) and heavy transient edges (weights 3, 5, 7), confirming bijective invertibility on its image, weight preservation, $(B_{\mathrm{trim}}^m)_{i,j} \le (B_{\mathrm{trim}}^{m+p})_{i,j}$, and the nullary-constant $v_\bot \neq \vec{0}$ variant.

Raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_waldmann.py
EXACT_LONGEST_OK tricky=25 max_tricky_steps=190 memo_states=3894
WALK_PUMPING_INJECTION_OK m=7 p=6 walks_injected=56 lhs=1876 rhs=6868
INDEPENDENT_WALDMANN_AUDIT_PASSED elapsed=0.01s
```
- Exit code: `0`.

---

## 4. Verdict

**`PASS`** — No mathematical gaps, hidden assumptions, edge-case failures, or source-alignment discrepancies were found. Ready for Gate 3 novelty/citation sweep (`@watch-3`).
