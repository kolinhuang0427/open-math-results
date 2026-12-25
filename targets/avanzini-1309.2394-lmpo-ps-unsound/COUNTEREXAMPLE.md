# Counterexample: LMPO with Parameter Substitution Is Unsound for FP

## 1. Conjecture Statement

In *Polynomial Path Orders*, *LMCS* **9**(4:9):1–42, 2013 (`arXiv:1309.2394v2`, VoR §9 p. 38), Martin Avanzini and Georg Moser conjecture:

> "LMPO could benefit from parameter substitution, we conjecture that the resulting order is still sound for $\mathsf{FP}$."

The same open question is recorded in Avanzini, Eguchi, and Moser (`arXiv:1201.2553`, `experiments.tex:40`):

> "Whether this extension is also possible for LMPO remains currently unknown."

Here, *parameter substitution* replaces the safe-argument comparison in the equal-precedence clause (Definition 3.5(3), VoR p. 11) by the clause introduced in Definition 7.1 (VoR p. 31) for $\mathrm{POP}^*_{\mathrm{ps}}$:
for $s = f(s_1,\dots,s_k;\, s_{k+1},\dots,s_{k+l})$ and $t = g(t_1,\dots,t_m;\, t_{m+1},\dots,t_{m+n})$ with $f \in \mathcal{D}$ and $f \approx g$:
- normal arguments strictly decrease: $\{s_1,\dots,s_k\} \succ_{\mathrm{lmpo}_{\mathrm{ps}}}^{\mathrm{mul}} \{t_1,\dots,t_m\}$ (or via the product extension in the authors' `TcT` implementation `source/Tct/Method/PopStar.hs`, where `forcePROD = knd == SPOP || knd == LMPO` and `allowMulRecP = knd == LMPO`);
- safe arguments satisfy $s \succ_{\mathrm{lmpo}_{\mathrm{ps}}} t_j$ and $t_j \in \mathcal{T}(\Sigma_{<f}, \mathcal{V})$ for all $j = m+1,\dots,m+n$.

In the precedence-decrease clause (Definition 3.5(2), VoR p. 11), $\mathrm{LMPO}$ drops the linearity condition "$t_j \notin \mathcal{T}(\Sigma_{<f}, \mathcal{V})$ for at most one safe argument position $j$" (allowing multiple recursive calls, as in Example 1.2, VoR p. 4, rule 27, where $\mathrm{bin}(\mathrm{s}(x),\mathrm{s}(y)) \to \mathsf{+}(\mathrm{bin}(x,\mathrm{s}(y)),\mathrm{bin}(x,y))$).

The authors' own `TcT` implementation (`mzini/TcT`, `source/Tct/Method/PopStar.hs`, lines 109, 218–221, 283, 330–332, 384–395, 536–582) already models $\mathrm{LMPO}$ together with an `argPS` boolean flag (default `False`) implementing this exact modification.

## 2. Counterexample TRS $\mathcal{R}_{\mathrm{gen}}$

Partition the signature $\Sigma = \mathcal{D} \uplus \mathcal{C}$ into:
- **Defined symbols $\mathcal{D}$:** `main` (arity $1$), `gen` (arity $4$).
- **Constructors $\mathcal{C}$:** `0`, `T`, `F`, `nil` (arity $0$); `s`, `leaf` (arity $1$); `cons`, `node` (arity $2$).

**Safe mapping** (satisfying Definition 3.1, VoR p. 10, where all constructor argument positions are safe):
- $\mathrm{safe}(\mathrm{main}) = \emptyset$ (argument $1$ is normal);
- $\mathrm{safe}(\mathrm{gen}) = \{2, 3, 4\}$ (argument $1$ is normal; arguments $2, 3, 4$ are safe);
- $\mathrm{safe}(c) = \{1, \dots, \mathrm{arity}(c)\}$ for every $c \in \mathcal{C}$.

**Admissible precedence** (satisfying Definition 3.3, VoR p. 11, with all constructors equivalent and minimal as in §8.1, VoR p. 33):
$$
\mathrm{main} \succ \mathrm{gen} \succ \mathrm{0} \approx \mathrm{T} \approx \mathrm{F} \approx \mathrm{nil} \approx \mathrm{s} \approx \mathrm{leaf} \approx \mathrm{cons} \approx \mathrm{node}.
$$

**Rules $\mathcal{R}_{\mathrm{gen}}$** (writing normal arguments before `;` and safe arguments after `;`):
$$
\begin{aligned}
\text{(R1)}\quad & \mathrm{main}(x;\,) &&\to \mathrm{gen}(x;\, \mathrm{T}, \mathrm{F}, \mathrm{nil}) \\
\text{(R2)}\quad & \mathrm{gen}(\mathrm{0};\, b_0, b_1, \mathit{env}) &&\to \mathrm{leaf}(;\, \mathit{env}) \\
\text{(R3)}\quad & \mathrm{gen}(\mathrm{s}(x);\, b_0, b_1, \mathit{env}) &&\to \mathrm{node}(;\, \mathrm{gen}(x;\, b_0, b_1, \mathrm{cons}(;\, b_0, \mathit{env})),\, \mathrm{gen}(x;\, b_0, b_1, \mathrm{cons}(;\, b_1, \mathit{env})))
\end{aligned}
$$

**Structural properties:**
1. **Constructor TRS:** every proper subterm of every LHS belongs to $\mathcal{T}(\mathcal{C}, \mathcal{V})$.
2. **Orthogonal (hence confluent):** every LHS is left-linear, and there are no critical pairs (`main` vs `gen` have distinct roots; (R2) and (R3) have disjoint constructors `0` vs `s` at position $1$).
3. **Simply typed** with four disjoint sorts: $\mathrm{0} : \mathsf{Nat}$, $\mathrm{s} : \mathsf{Nat} \to \mathsf{Nat}$, $\mathrm{T}, \mathrm{F} : \mathsf{Bool}$, $\mathrm{nil} : \mathsf{List}$, $\mathrm{cons} : \mathsf{Bool} \times \mathsf{List} \to \mathsf{List}$, $\mathrm{leaf} : \mathsf{List} \to \mathsf{Tree}$, $\mathrm{node} : \mathsf{Tree} \times \mathsf{Tree} \to \mathsf{Tree}$, $\mathrm{gen} : \mathsf{Nat} \times \mathsf{Bool} \times \mathsf{Bool} \times \mathsf{List} \to \mathsf{Tree}$, $\mathrm{main} : \mathsf{Nat} \to \mathsf{Tree}$.
4. **Terminating** (every rule strictly decreases under a recursive path order with the above precedence and normal-then-safe status, and every basic term `main(s^n(0))` reaches a unique constructor normal form in $2^{n+1}$ steps).

*(Remark: Even the 2-rule variant $\mathrm{gen}(\mathrm{0};\,\mathit{env}) \to \mathit{env}$, $\mathrm{gen}(\mathrm{s}(x);\,\mathit{env}) \to \mathrm{c}(;\,\mathrm{gen}(x;\,\mathrm{c}(;\,\mathrm{T},\mathit{env})),\,\mathrm{gen}(x;\,\mathrm{c}(;\,\mathrm{F},\mathit{env})))$ suffices. The 3-rule form above additionally keeps every recursive safe argument $\mathrm{cons}(;\,b_i,\mathit{env})$ free of constants — the exact shape of Example 7.3 (VoR p. 31) — separates all four sorts, and makes $\mathrm{main}$ a unary function with no safe inputs.)*

## 3. Orientation Proof in $\mathrm{LMPO}_{\mathrm{ps}}$

We verify all three rules under $\succ_{\mathrm{lmpo}_{\mathrm{ps}}}$ (both multiset and product extensions on normal arguments; note $\mathrm{gen}$ has only one normal argument, so multiset, product, and lexicographic extensions coincide).

- **Rule (R1):** $\mathrm{main}(x;\,) \succ \mathrm{gen}(x;\, \mathrm{T}, \mathrm{F}, \mathrm{nil})$.
  Apply clause (2) (`ia`) with $\mathrm{main} \succ \mathrm{gen}$:
  - Normal arg $1$ (`x`): $\mathrm{main}(x;\,) \succ_{\mathrm{sq}} x$ by Definition 3.4(1) (position $1$ of $\mathrm{main}$ is normal and $x \equiv_{\mathrm{is}} x$).
  - Safe args $2,3,4$ (`T`, `F`, `nil`): each is a nullary constructor $< \mathrm{main}$, so $\mathrm{main}(x;\,) \succ \mathrm{T}, \mathrm{F}, \mathrm{nil}$ by clause (2) (`ia`).

- **Rule (R2):** $\mathrm{gen}(\mathrm{0};\, b_0, b_1, \mathit{env}) \succ \mathrm{leaf}(;\, \mathit{env})$.
  Apply clause (2) (`ia`) with $\mathrm{gen} \succ \mathrm{leaf}$ (only safe arg `env`):
  - $\mathrm{gen}(\mathrm{0};\, b_0, b_1, \mathit{env}) \succ \mathit{env}$ by clause (1) (`st`), since argument $4$ is $\mathit{env} \equiv_{\mathrm{is}} \mathit{env}$.

- **Rule (R3):** Let $s = \mathrm{gen}(\mathrm{s}(x);\, b_0, b_1, \mathit{env})$ and $t_i = \mathrm{gen}(x;\, b_0, b_1, \mathrm{cons}(;\, b_i, \mathit{env}))$ for $i \in \{0, 1\}$.
  Apply clause (2) (`ia`) to $s \succ \mathrm{node}(;\, t_0, t_1)$ with $\mathrm{gen} \succ \mathrm{node}$:
  - Both arguments of `node` are safe, and $\mathrm{LMPO}$ permits multiple recursive calls (`atmostOne` is dropped). Thus it suffices to show $s \succ t_i$ for both $i \in \{0, 1\}$.
  - For each $i \in \{0, 1\}$, apply clause (3) (`ep` with parameter substitution) with $\mathrm{gen} \approx \mathrm{gen}$:
    - **Normal argument:** $\{\mathrm{s}(x)\} \succ^{\mathrm{mul}} \{x\}$ (and $(\mathrm{s}(x)) \succ^{\mathrm{prod}} (x)$), because $\mathrm{s}(x) \succ x$ by clause (1) (`st`).
    - **Safe arguments belong to $\mathcal{T}(\Sigma_{<\mathrm{gen}}, \mathcal{V})$:** $b_0, b_1 \in \mathcal{V}$, and $\mathrm{cons}(;\, b_i, \mathit{env})$ contains only the constructor $\mathrm{cons} < \mathrm{gen}$ and variables.
    - **$s$ dominates every safe argument:** $s \succ b_0$ and $s \succ b_1$ by clause (1) (`st`); $s \succ \mathrm{cons}(;\, b_i, \mathit{env})$ by clause (2) (`ia`), since $\mathrm{gen} \succ \mathrm{cons}$ and both arguments $b_i, \mathit{env}$ are safe with $s \succ b_i$ and $s \succ \mathit{env}$ by clause (1) (`st`).
    - *(For `PopStar.hs`'s outer check on $t_i$'s normal arg $x$: $s \succ_{\mathrm{sq}} x$ by Definition 3.4(1) since position $1$ of $\mathrm{gen}$ is normal and $\mathrm{s}(x) \succ_{\mathrm{sq}} x$ by Definition 3.4(1) since $\mathrm{s} \in \mathcal{C}$ is a constructor.)*

For comparison, `verify.py` also checks:
- $\mathcal{R}_{\mathrm{gen}}$ is **not** orientable by $\mathrm{LMPO}$ without parameter substitution (`ps=False`), because no safe argument of $s$ dominates $\mathrm{cons}(;\, b_i, \mathit{env})$;
- $\mathcal{R}_{\mathrm{gen}}$ is **not** orientable by $\mathrm{POP}^*_{\mathrm{ps}}$ (`allowMulRec=False, ps=True`), because both arguments $t_0, t_1$ of `node` contain $\mathrm{gen} \not< \mathrm{gen}$, violating the single-recursive-call restriction.

*(Notice also why $\mathrm{POP}^*_{\mathrm{ps}}$ avoids this counterexample while $\mathrm{LMPO}_{\mathrm{ps}}$ does not: in $\mathrm{POP}^*_{\mathrm{ps}}$, the at-most-one restriction forces linear recursion depth, so $\mathrm{gen}$ cannot branch on two distinct parameter values; in $\mathrm{LMPO}$ without parameter substitution, safe arguments are never enlarged during recursive calls, so memoisation caps the number of distinct calls polynomially. Combining multiple recursive calls with parameter substitution breaks memoisation completely.)*

## 4. Unconditional Proof That $\mathcal{R}_{\mathrm{gen}}$ Computes a Function Outside $\mathsf{FP}$

For each $n \ge 0$ and each list term $e \in \mathcal{T}(\mathcal{C}, \emptyset)$ representing a binary word over $\{\mathrm{T}, \mathrm{F}\}$, define inductively:
- $B(0, e) = \mathrm{leaf}(e)$,
- $B(k+1, e) = \mathrm{node}(B(k, \mathrm{cons}(\mathrm{T}, e)),\, B(k, \mathrm{cons}(\mathrm{F}, e)))$.

**Lemma (Normal form).** For every $n \ge 0$ and every ground list term $e$, $\mathrm{gen}(\mathrm{s}^n(\mathrm{0}), \mathrm{T}, \mathrm{F}, e) \to_{\mathcal{R}_{\mathrm{gen}}}^{+} B(n, e)$, and $B(n, e)$ is a constructor term (hence a normal form). By confluence, $N_n := B(n, \mathrm{nil})$ is the **unique** normal form of $\mathrm{main}(\mathrm{s}^n(\mathrm{0}))$.

*Proof.* Immediate induction on $n$:
- $n = 0$: $\mathrm{gen}(\mathrm{0}, \mathrm{T}, \mathrm{F}, e) \to_{\text{(R2)}} \mathrm{leaf}(e) = B(0, e)$.
- $n = k+1$: $\mathrm{gen}(\mathrm{s}^{k+1}(\mathrm{0}), \mathrm{T}, \mathrm{F}, e) \to_{\text{(R3)}} \mathrm{node}(\mathrm{gen}(\mathrm{s}^k(\mathrm{0}), \mathrm{T}, \mathrm{F}, \mathrm{cons}(\mathrm{T}, e)),\, \mathrm{gen}(\mathrm{s}^k(\mathrm{0}), \mathrm{T}, \mathrm{F}, \mathrm{cons}(\mathrm{F}, e))) \to^{+} \mathrm{node}(B(k, \mathrm{cons}(\mathrm{T}, e)),\, B(k, \mathrm{cons}(\mathrm{F}, e))) = B(k+1, e)$.
One initial step (R1) gives $\mathrm{main}(\mathrm{s}^n(\mathrm{0})) \to \mathrm{gen}(\mathrm{s}^n(\mathrm{0}), \mathrm{T}, \mathrm{F}, \mathrm{nil}) \to^{+} N_n$. $\square$

**Theorem (Exponential maximally shared DAG size).** For every $n \ge 1$, the set of distinct subterms of $N_n$ (i.e., the number of nodes in the **maximally shared DAG** representing $N_n$) has exact cardinality
$$
|\mathrm{Sub}(N_n)| = 4 \cdot 2^n.
$$
(For $n = 0$, $\mathrm{Sub}(N_0) = \{\mathrm{nil}, \mathrm{leaf}(\mathrm{nil})\}$, of size $2$.)

*Proof.* For any binary word $w = b_1 b_2 \dots b_m \in \{\mathrm{T}, \mathrm{F}\}^m$, write $\langle w \rangle := \mathrm{cons}(b_m, \mathrm{cons}(b_{m-1}, \dots, \mathrm{cons}(b_1, \mathrm{nil})\dots))$. By induction on $k$, the leaves of $B(k, \langle u \rangle)$ are precisely $\mathrm{leaf}(\langle u v \rangle)$ for all $v \in \{\mathrm{T}, \mathrm{F}\}^k$, and the internal `node` subterms at depth $d \in \{0, \dots, k-1\}$ are indexed bijectively by $v \in \{\mathrm{T}, \mathrm{F}\}^d$ as $B(k - d, \langle u v \rangle)$ (they are pairwise distinct because the first-leaf word $\langle u v \mathrm{T}^{k-d} \rangle$ and height $k-d$ uniquely recover $(d, v)$). Setting $k = n$ and $u = \varepsilon$, $\mathrm{Sub}(N_n)$ is the disjoint union of four sets (disjoint by root constructor and, for `cons`, list length / argument sort):
1. All list terms $\langle w \rangle$ with $|w| \le n$: $\sum_{m=0}^{n} 2^m = 2^{n+1} - 1$ distinct terms.
2. The Boolean constants $\{\mathrm{T}, \mathrm{F}\}$ (present since $n \ge 1$): $2$ distinct terms.
3. The leaf terms $\{\mathrm{leaf}(\langle w \rangle) : w \in \{\mathrm{T}, \mathrm{F}\}^n\}$: $2^n$ distinct terms.
4. The internal tree terms $\{B(n - d, \langle v \rangle) : 0 \le d \le n - 1,\; v \in \{\mathrm{T}, \mathrm{F}\}^d\}$: $\sum_{d=0}^{n-1} 2^d = 2^n - 1$ distinct terms.

Summing gives $(2^{n+1} - 1) + 2 + 2^n + (2^n - 1) = 4 \cdot 2^n$. $\square$

*(Tree size and derivation length: the unshared tree size of $N_n$ is $(2n + 3)2^n - 1$, and the innermost derivation length from $\mathrm{main}(\mathrm{s}^n(\mathrm{0}))$ to $N_n$ is $2^{n+1}$.)*

**Corollary.** The function $f : \mathbb{N} \to \mathcal{T}(\mathcal{C}, \emptyset)$ computed by $\mathcal{R}_{\mathrm{gen}}$ maps an input $\mathrm{s}^n(\mathrm{0})$ of size $n + 1$ (or `main(s^n(0))` of size $n + 2$) to a unique normal form $N_n$ whose **even maximally shared DAG representation** has size $4 \cdot 2^n = \Omega(2^n)$. Since no polynomial-time Turing machine can write an output of size $\Omega(2^n)$ (whether encoded as a term tree, string, or maximally shared DAG), $f \notin \mathsf{FP}$. Therefore $\mathrm{LMPO}_{\mathrm{ps}}$ is **not** sound for $\mathsf{FP}$. $\square$

## 5. Computational Verification

Run `python3 -W error targets/avanzini-1309.2394-lmpo-ps-unsound/verify.py` (pure integer/tuple/set/dict/string arithmetic; zero floats, zero `complex`, zero `ast.Div`, AST-audited):
1. Checks $\mathcal{R}_{\mathrm{gen}}$ is a constructor, left-linear, non-overlapping (orthogonal), simply-typed TRS with an admissible precedence and valid safe mapping.
2. Implements $\equiv_{\mathrm{is}}$, $\succ_{\mathrm{sq}}$, and $\succ$ matching both `1309.2394` (Definitions 3.5 and 7.1, VoR pp. 11, 31; multiset extension) and `mzini/TcT`'s `source/Tct/Method/PopStar.hs` (product extension) across all 4 flag combinations `(allowMulRec, allowPS) ∈ {False, True}²`:
   - confirms $\mathcal{R}_{\mathrm{gen}}$ is oriented by **both** `LMPO+PS (mul)` and `LMPO+PS (prod)`,
   - confirms $\mathcal{R}_{\mathrm{gen}}$ fails `LMPO (ps=False)` and `POP*_ps (allowMulRec=False)`,
   - sanity-checks `ex:RSrev` (oriented by `POP*_ps`/`LMPO+PS`, rejected by `POP*`/`LMPO`) and `ex:RS2` (`bin`, oriented by `LMPO`, rejected by `POP*`/`POP*_ps`).
3. Also confirms the 2-rule constant-argument variant `R_gen2` is oriented by both `LMPO+PS` variants and rejected by `LMPO` and `POP*_ps`.
4. Rewrites `main(s^n(0))` to its exact normal form $N_n$ using hash-consed DAG rewriting for $n = 0, \dots, 10$ (and unshared term rewriting for $n = 0, \dots, 8$), verifying:
   - left-to-right leaves are all $2^n$ distinct length-$n$ binary lists in exact order,
   - maximally shared DAG size $= 2$ ($n=0$) and $4 \cdot 2^n$ ($n = 1, \dots, 10$; $4096$ at $n=10$),
   - unshared tree size $= (2n+3)2^n - 1$,
   - innermost derivation length $= 2^{n+1}$.
