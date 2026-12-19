# Counterexample to Sinnamon (2018) Conjecture 1 (`conj:syntactic`)

**Target:** `targets/sinnamon-1805.03375-conj1`  
**Source:** Corwin Sinnamon, *"Complexity of Proper Suffix-Convex Regular Languages"*, `arXiv:1805.03375v2` (12 May 2018), Section 6, Conjecture 1 (`\label{conj:syntactic}`, lines 1300–1303):
> For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$.

**Status:** **DISPROVED** (exact counterexamples for $n = 4, 5, 6$; verified by exact computation with `verify.py` and proved in closed form for the entire family $n \ge 3$).

| $n$ | Conjectured bound $n(n-1)^{n-2} + (n-1)^2$ | Our DFA $\mathcal{D}_n$ syntactic complexity $3n^{n-2} + n - 2$ | Excess | $|\Sigma_n|$ |
|---:|---:|---:|---:|---:|
| $3$ | $10$ | $10$ | $0$ (tie) | $6$ |
| **$4$** | **$45$** | **$50$** | **$+5$** | **$7$** |
| **$5$** | **$336$** | **$378$** | **$+42$** | **$8$** |
| **$6$** | **$3775$** | **$3892$** | **$+117$** | **$8$** |

## Exact Construction (for every $n \ge 4$)

Let $Q_n = \{0, 1, \dots, n-1\}$, initial state $q_0 = 0$, final state set $F = \{1\}$, and define the suffix-convex triple system $\mathcal{S}_n = (Q_n, 0, \{1\}, \mathcal{R}_n)$ where
$$\mathcal{R}_n = \{(p, q, p), (p, q, q) \mid p, q \in Q_n\} \cup \{(0, p, 1), (p, 0, 1) \mid p \in Q_n\}.$$
Equivalently, $\mathcal{R}_n$ encodes the single quotient inclusion $K_0 \subseteq K_1$ (with $0 \sim 1$ and $r \prec_{\mathcal{R}_n} 0, 1$ for all $r \ge 2$, and $\{2, \dots, n-1\}$ pairwise incomparable).

Define the transformation set $T_n^* \subseteq Q_n^{Q_n}$ (right action, $q(st) = (qs)t$) as the disjoint union of three types:
1. **Type 1:** $t : Q_n \to Q_n$ with $0t = 0$ and $1t \in \{0, 1\}$ (all remaining states $\{2, \dots, n-1\}$ mapped arbitrarily into $Q_n$). Count: $2 n^{n-2}$.
2. **Type 2:** $t : Q_n \to Q_n$ with $0t = 1$ and $1t = 1$ (all remaining states $\{2, \dots, n-1\}$ mapped arbitrarily into $Q_n$). Count: $n^{n-2}$.
3. **Type 3:** constant maps $c_r : Q_n \to \{r\}$ for each $r \in \{2, \dots, n-1\}$. Count: $n - 2$.

Clearly $|T_n^*| = 3 n^{n-2} + n - 2$.

### Explicit Finite-Alphabet DFA $\mathcal{D}_n$

Define the complete DFA $\mathcal{D}_n = (Q_n, \Sigma_n, \delta_n, 0, \{1\})$ with $\Sigma_n = \{a, b, c, d, e, f, g, h\}$ (for $n \ge 5$; for $n = 4$, omit $b$ since it equals $a$, leaving $7$ letters):
- $a : (2, 3, \dots, n-1)$ (cyclic shift on $\{2, \dots, n-1\}$, fixing $0, 1$),
- $b : (2, 3)$ (transposition, included for $n \ge 5$),
- $c : (2 \to 0)$,
- $d : (2 \to 1)$,
- $e : (2 \to 3)$,
- $f : (1 \to 0)$,
- $g : (0 \to 1)$,
- $h : (Q_n \to 2)$ (constant map to $2$).

(Each generator fixes every state not explicitly moved.)

Let $L_n = L(\mathcal{D}_n) \subseteq \Sigma_n^*$.

## Complete Proof

### 1. $\mathcal{S}_n$ is a suffix-convex triple system, and every $t \in T_n^*$ respects $\mathcal{S}_n$

- **(A), (B):** Hold immediately by definition of $\mathcal{R}_n$.
- **(C):** Suppose $(p, q, r) \in \mathcal{R}_n$ and $(q, r, s) \in \mathcal{R}_n$. If $s \in \{q, r\}$, then $(p, q, s) \in \mathcal{R}_n$ by (A)/(B) or hypothesis. Otherwise $s \notin \{q, r\}$, so $(q, r, s)$ is non-trivial, forcing $s = 1$ and $0 \in \{q, r\}$. If $q = 0$, then $(p, 0, 1) \in \mathcal{R}_n$. If $r = 0$, then $(p, q, 0) \in \mathcal{R}_n$; since every non-trivial triple in $\mathcal{R}_n$ has third coordinate $1 \ne 0$, we must have $0 \in \{p, q\}$, so $(p, q, 1) \in \mathcal{R}_n$.
- **(D):** If $(p, q, r) \in \mathcal{R}_n$ and $p, q \in F = \{1\}$, then $0 \notin \{p, q\}$, so $(1, 1, r)$ is trivial and $r = 1 \in F$.
- **Condition 1** ($(p, q, r) \in \mathcal{R}_n \implies (pt, qt, rt) \in \mathcal{R}_n$): Trivial triples remain trivial. For non-trivial triples $(0, p, 1)$ (and symmetrically $(p, 0, 1)$), we need $(0t, pt, 1t) \in \mathcal{R}_n$:
  - Type 1: $0t = 0$ and $1t \in \{0, 1\}$, so either $1t = 0 = 0t$ (trivial) or $1t = 1$ (giving $(0, pt, 1) \in \mathcal{R}_n$).
  - Type 2: $0t = 1t = 1$, so $(1, pt, 1) \in \mathcal{R}_n$ is trivial.
  - Type 3: $0t = pt = 1t = r$, so $(r, r, r) \in \mathcal{R}_n$ is trivial.
- **Condition 2** ($(0, q, r) \in \mathcal{R}_n \implies (0, qt, rt) \in \mathcal{R}_n$): For trivial $(0, q, q)$, $(0, qt, qt)$ is trivial. For trivial $(0, q, 0)$, $(0, qt, 0t)$ is $(0, qt, 0)$ (Type 1), $(0, qt, 1)$ (Type 2), or $(0, r, r)$ (Type 3), all in $\mathcal{R}_n$. For non-trivial $(0, q, 1)$, $(0, qt, 1t) \in \mathcal{R}_n$ holds because:
  - Type 1 & Type 2: $1t \in \{0, 1\}$, so either $1t = 0$ (trivial) or $1t = 1$ (giving $(0, qt, 1) \in \mathcal{R}_n$).
  - Type 3: $qt = 1t = r$, so $(0, r, r) \in \mathcal{R}_n$ is trivial.

Therefore every transformation in $T_n^*$ (in particular, every generator in $\Sigma_n$, since $a, b, c, d, e, f$ are Type 1, $g$ is Type 2, and $h$ is Type 3) respects $\mathcal{S}_n$. Since the transformations respecting a triple system form a semigroup (and we also verify closure directly: composing Type 1/2/3 keeps us in $T_n^*$), we have $T_{\mathcal{D}_n} \subseteq T_n^*$. By Proposition 1 (`prop:respectimpsc`) of `arXiv:1805.03375v2`, $L_n$ is suffix-convex.

*(Note: Suffix-convexity can also be seen in two lines without triple systems: for every $t \in T_n^* \cup \{\mathrm{id}\}$, $0t = 1 \implies 1t = 1$, so $K_0 \subseteq K_1$. For any $u, v, w \in \Sigma_n^*$ with $w, uvw \in L_n$, we have $0w = 1$, hence $0vw$ satisfies: if $0v \in \{0, 1\}$, then $0vw \in \{0w, 1w\} = \{1\}$ since $K_0 \subseteq K_1$, so $vw \in L_n$; if $0v = r \ge 2$, then $v$ is Type 3 ($c_r$), so $0uv = r = 0v$, giving $0vw = 0uvw = 1 \in F$, so $vw \in L_n$!)*

### 2. $T_{\mathcal{D}_n} = T_n^*$ (exact syntactic complexity $3n^{n-2} + n - 2$)

In fact, $T_{\mathcal{D}_n} = T_n^*$ for every $n \ge 4$:
- First, the generators $a, b, c, d, e$ (or $a, c, d, e$ when $n = 4$, since $a = (2, 3)$ generates $\mathrm{Sym}(\{2, 3\})$) fix $0$ and $1$ and generate *all* $n^{n-2}$ transformations $t$ with $0t = 0, 1t = 1$. Indeed, since $\langle a, b \rangle = \mathrm{Sym}(\{2, \dots, n-1\})$, starting from $s = \mathrm{id} = a^{n-2}$ we can first build a map $s$ realizing the kernel partition of $t|_{\{2, \dots, n-1\}}$ with image $R \subseteq \{2, \dots, n-1\}$ (by repeatedly composing on the right with conjugates of $e : (2 \to 3)$ by permutations in $\langle a, b \rangle$ to merge two distinct elements of the current image that lie in the same target fiber of $t$). If some $r_0 \in R$ must map to $0$, apply a permutation $\pi_0 \in \langle a, b \rangle$ sending $r_0 \mapsto 2$ and then apply $c : (2 \to 0)$ (leaving all other elements of $R\pi_0$ in $\{3, \dots, n-1\}$); next, if some $r_1 \in R$ must map to $1$, apply a permutation $\pi_1 \in \langle a, b \rangle$ sending $r_1\pi_0 \mapsto 2$ (with $\pi_0 = \mathrm{id}$ if no $r_0$ exists) and then apply $d : (2 \to 1)$ (leaving the remaining elements in $\{3, \dots, n-1\}$). Finally, since the remaining elements are distinct and their targets in $\{2, \dots, n-1\}$ are distinct (and $0, 1$ are fixed by every permutation in $\langle a, b \rangle$), compose on the right with a permutation in $\langle a, b \rangle$ sending each remaining representative to its exact target under $t$. (For $n \in \{4, 5, 6\}$, `verify.py` also checks exact equality $T_{\mathcal{D}_n} = T_n^*$ by exhaustive semigroup closure.)
- For every map $t$ with $0t = 0, 1t = 1$ (obtained above), left-multiplying by $f : (1 \to 0)$ gives $0(ft) = (0f)t = 0t = 0$, $1(ft) = (1f)t = 0t = 0$, and $q(ft) = qt$ for all $q \ge 2$, yielding all remaining $n^{n-2}$ Type 1 maps (those with $0t' = 1t' = 0$).
- Similarly, left-multiplying by $g : (0 \to 1)$ gives $0(gt) = (0g)t = 1t = 1$, $1(gt) = (1g)t = 1t = 1$, and $q(gt) = qt$ for all $q \ge 2$, yielding all $n^{n-2}$ Type 2 maps.
- Finally, right-multiplying $h : (Q_n \to 2)$ by $a^i$ ($0 \le i \le n-3$) yields all $n - 2$ constant maps $c_2, \dots, c_{n-1}$ (Type 3).

### 3. Every letter appears in $L_n$, and $\mathcal{D}_n$ is minimal ($\kappa(L_n) = n$)

- **Constant maps:** $c_0 = h c$, $c_1 = h d$, and $c_r = h a^{r-2}$ for $2 \le r \le n-1$.
- **All letters appear in $L_n$:** For every letter $x \in \Sigma_n$, $0 \cdot (x h d) = 1 \in F$, so $xhd \in L_n$.
- **Reachability:** For every $r \in Q_n$, $0 \cdot c_r = r$.
- **Pairwise distinguishability:** Let $0 \le p < q \le n-1$.
  - If $1 \in \{p, q\}$, then $\varepsilon$ distinguishes them since $F = \{1\}$.
  - If $p = 0$ and $q \ge 2$, then $w = a^{n-q} d$ sends $0 \mapsto 0 \mapsto 0 \notin F$ and $q \mapsto 2 \mapsto 1 \in F$ (for $q = 2$, $w = d$).
  - If $2 \le p < q \le n-1$, then $w = a^{n-p} d$ sends $p \mapsto 2 \mapsto 1 \in F$, while $q$ maps to some $q' \in \{3, \dots, n-1\}$ and stays $q' \notin F$.

Hence $\mathcal{D}_n$ is complete and minimal with $\kappa(L_n) = n$, and $T_{L_n} \cong T_{\mathcal{D}_n} = T_n^*$, so the syntactic complexity of $L_n$ is $3n^{n-2} + n - 2$.

### 4. $L_n$ is proper suffix-convex (for every $n \ge 4$)

$L_n$ is suffix-convex (Section 1 above) and belongs to none of the three excluded subclasses:
1. **Not a left ideal:** Take $w = gc$ and $u = h$. Then $0w = 0gc = 1c = 1 \in F$ so $w \in L_n$, while $0uw = 0hgc = 2gc = 2c = 0 \notin F$ so $uw \notin L_n$.
2. **Not suffix-closed:** Take $u = g$ and $w = \varepsilon$. Then $0uw = 0g = 1 \in F$ so $uw \in L_n$, while $0w = 0 \notin F$ so its suffix $w = \varepsilon \notin L_n$.
3. **Not suffix-free:** Take $v = g$ and $w = g$. Then $0w = 0g = 1 \in F$ so $w \in L_n$, and $0vw = 0gg = 1g = 1 \in F$ so $vw \in L_n$, yet $w$ is a proper suffix of $vw$.

### 5. Violation of Conjecture 1

For $n \in \{4, 5, 6\}$, $\kappa(L_n) = n \le n$, yet:
- $n = 4$: $|T_{L_4}| = 3 \cdot 4^2 + 2 = 50 > 45 = 4 \cdot 3^2 + 3^2$.
- $n = 5$: $|T_{L_5}| = 3 \cdot 5^3 + 3 = 378 > 336 = 5 \cdot 4^3 + 4^2$.
- $n = 6$: $|T_{L_6}| = 3 \cdot 6^4 + 4 = 3892 > 3775 = 6 \cdot 5^4 + 5^2$.

This strictly refutes Conjecture 1 (`conj:syntactic`) of `arXiv:1805.03375v2`.

## Remark: What Is Not Established

- For $n \ge 7$, our family gives $3n^{n-2} + n - 2 < n(n-1)^{n-2} + (n-1)^2$ (since $(1 - 1/n)^{n-2} \cdot n > 3$ for all $n \ge 7$), so whether the bound $n(n-1)^{n-2} + (n-1)^2$ holds for all $n \ge 7$ remains open.
- For $n = 4, 5, 6$, we have not proven that $50, 378, 3892$ are the exact maxima over all proper suffix-convex languages (only that they exceed Sinnamon's conjectured bound).

## Verification

Command:
```bash
python3 -B -W error -u targets/sinnamon-1805.03375-conj1/verify.py
```

Output:
```text
n=4: |Sigma|=7, kappa=4, |T_D|=50, bound=45, diff=+5, bfs=(4,10,19), notLI=('h'+'gc'), notSC=('g'+''), notSF=('g'+'g')
n=5: |Sigma|=8, kappa=5, |T_D|=378, bound=336, diff=+42, bfs=(5,13,25), notLI=('h'+'gc'), notSC=('g'+''), notSF=('g'+'g')
n=6: |Sigma|=8, kappa=6, |T_D|=3892, bound=3775, diff=+117, bfs=(6,16,31), notLI=('h'+'gc'), notSC=('g'+''), notSF=('g'+'g')
PASS
```

AST check: `0` `float` constants/calls and `0` `ast.Div` nodes.
