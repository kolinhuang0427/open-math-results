# Proof: `CP-COMPLETE` Is `PSPACE`-Complete (`goldsmith-jair10577-cpnet-complete`)

- **Primary Source:** J. Goldsmith, J. Lang, M. Truszczyński, and N. Wilson, *"The Computational Complexity of Dominance and Consistency in CP-Nets"*, *JAIR* **33** (2008), pp. 403–432 (`doi:10.1613/jair.2627`, `jair:10577`, `arXiv:1401.3453`, §8 p. 430).
- **Exact Representation Check (`doi:10.1613/jair.2627`, Def. 4–5 p. 407 & size convention p. 408):** Every emitted preference rule sets $p^+(w)$ to a pure $\{\land, \lor, \neg\}$ propositional formula over $V \setminus \{w\}$ (zero Tseitin variables, zero self-dependencies) and $p^-(w) := \neg p^+(w)$, matching the paper's verbatim Definition 5 and total-formula-size convention $\sum_{x \in V} (|p^-(x)| + |p^+(x)|)$ (p. 408).
- **Verification & Disclaimer:** Verified computationally by [verify.py](verify.py) and the literal pure-`{AND, OR, NOT}` tree-AST verifier [verify_ast.py](verify_ast.py) (both run from this directory with `PYTHONHASHSEED=1 .venv/bin/python -u`). This proof is **not** externally peer-reviewed and **not** formalized in Lean 4.

---

## Theorem & Exact Scope

**Theorem (`CP-COMPLETE` is `PSPACE`-complete).**
Given a propositional CP-net $N$ (Goldsmith–Lang–Truszczyński–Wilson, *JAIR* **33**, 2008, Definition 5, p. 407: a locally consistent and locally complete GCP-net represented by propositional formulas $p^+(v), p^-(v)$ over $V \setminus \{v\}$ for each $v \in V$, with input size $\sum_{v \in V} (|p^+(v)| + |p^-(v)|)$, p. 408), deciding whether its induced strict-transitive-closure preference relation $\prec_N$ is *complete* — i.e., for all distinct outcomes $\alpha \neq \beta \in \{0,1\}^V$, either $\alpha \prec_N \beta$ or $\beta \prec_N \alpha$ — is **`PSPACE`-complete**.

Equivalently, $\prec_N$ is complete iff the condensation DAG of strongly connected components (SCCs) of the improving-flip digraph $G(N)$ is a total order (a chain).

**Non-claims / separate open problems (p. 430):** This proof uses the paper's standard compact formula representation (the same representation used in Theorems 2, 4 and Propositions 7–9, 11, plus Corollary 1; Proposition 10 is in $\mathsf{P}$ for any representation), in fact using only $\{\land, \lor, \neg\}$ with zero auxiliary Tseitin variables. It does **not** settle completeness for bounded-parent CP-nets, explicit tabular CPTs, or conjunctive-form CP-nets (nor the two `coNP`-completeness conjectures at the end of §7).

*(Note on `p. 406–407`: Definition 2 defines $\alpha \prec_N \beta$ as existence of a non-empty improving flip sequence $\alpha = \alpha_0, \dots, \alpha_m = \beta$, $m \ge 1$. For two distinct outcomes $\alpha \neq \beta$ in the same SCC of $G(N)$, both $\alpha \prec_N \beta$ and $\beta \prec_N \alpha$ hold; for outcomes in distinct SCCs $S_1 \neq S_2$, $\alpha \prec_N \beta$ iff $S_2$ is reachable from $S_1$ in the condensation DAG. Thus completeness holds iff the condensation DAG is a chain.)*

---

## 1. Membership in `PSPACE`

To decide *non-completeness*, iterate deterministically over all ordered pairs of distinct outcomes $\alpha \neq \beta \in \{0, 1\}^V$ (space $O(|V|)$) and run a deterministic $\mathsf{PSPACE}$ reachability subroutine verifying $\alpha \not\prec_N \beta$ and $\beta \not\prec_N \alpha$. Since each improving flip in $N$ is testable in polynomial time, dominance $\alpha \prec_N \beta$ lies in $\mathsf{NPSPACE} = \mathsf{PSPACE} = \mathsf{coPSPACE}$ (cf. §4, p. 415 of the paper). Hence non-completeness — and therefore its complement, `CP-COMPLETE` — lies in $\mathsf{PSPACE}$.

---

## 2. Lemma 1: The 3-Bit `(z_1, z_2, z_3)` Collapse Wrapper

**Lemma 1.** Let $K \ge 1$ and let $\mathrm{valid} \subseteq \{0, 1\}^K$ be partitioned into $c \ge 1$ vertex-disjoint directed cycles $C_1, \dots, C_c$ such that:
1. every cycle has length $|C_a| \ge 3$;
2. for every $u \in \mathrm{valid}$, the Hamming distance $\mathrm{dist}_H(u, \mathrm{succ}(u)) = 1$;
3. for all distinct $a \neq b$ and all $u \in C_a, v \in C_b$, $\mathrm{dist}_H(u, v) \ge 2$.

Define a CP-net $N$ on $K + 3$ binary variables $(z_1, z_2, z_3, x_1, \dots, x_K)$ by assigning each variable $w$ a single preferred-value function $\mathrm{pref}(w) \in \{0, 1\}$ depending only on $V \setminus \{w\}$ (setting $p^+(w) := (\mathrm{pref}(w) = 1)$ and $p^-(w) := \neg p^+(w)$):
- $\mathrm{pref}(z_3) := 0$ if $(z_1, z_2) = (1, 0)$ or $\bigl((z_1, z_2) = (0, 0) \land x \in \mathrm{valid}\bigr)$, else $1$.
- $\mathrm{pref}(z_1) := 1 - z_2$ if $z_3 = 1$, else $0$.
- $\mathrm{pref}(z_2) := z_1$.
- For each $i \in \{1, \dots, K\}$, letting $u := x|_{x_i = 0}$ and $v := x|_{x_i = 1}$:
  - if $z_3 = 1$: $\mathrm{pref}(x_i) := z_1$;
  - if $z_3 = 0 \land (z_1, z_2) = (0, 0)$:
    $$\mathrm{pref}(x_i) := \begin{cases} 0 & \text{if } u \in \mathrm{valid} \land v \notin \mathrm{valid}, \\ 1 & \text{if } u \notin \mathrm{valid} \land v \in \mathrm{valid}, \\ 0 & \text{if } u, v \in \mathrm{valid} \land \mathrm{succ}(v) = u, \\ 1 & \text{if } u, v \in \mathrm{valid} \land \mathrm{succ}(v) \neq u, \\ 0 & \text{if } u, v \notin \mathrm{valid}; \end{cases}$$
  - if $z_3 = 0 \land (z_1, z_2) \neq (0, 0)$: $\mathrm{pref}(x_i) := 0$.

Then $N$ is a **CP-net** (Definition 5), and $N$ is **complete if and only if $c = 1$**. Moreover, if $\mathrm{valid}$ and the single-bit predicates $[\mathrm{succ}(v) = u]$ admit propositional formulas of size $S$, then $N$ has total formula size $O(K \cdot S)$.

**Proof.**
- *Definition 5 CP-net:* Every $\mathrm{pref}(w)$ omits $w$, so $p^+(w) \land p^-(w) \equiv \bot$ and $p^+(w) \lor p^-(w) \equiv \top$.
- *`S_top := {z_3 = 1}` is one SCC:* On $z_3 = 1$, for any $x, y \in \{0, 1\}^K$, $(0,0,1,x) \to^* (0,0,1,0^K)$ (since $\mathrm{pref}(x_i) = z_1 = 0$), $\to (1,0,1,0^K)$ (since $\mathrm{pref}(z_1) = 1 - z_2 = 1$), $\to^* (1,0,1,y)$ (since $\mathrm{pref}(x_i) = z_1 = 1$). Also from every $(1,0,1,y)$ we have $(1,0,1,y) \to (1,1,1,y) \to (0,1,1,y) \to (0,0,1,y)$ (by $\mathrm{pref}(z_2)=1$, $\mathrm{pref}(z_1)=0$, $\mathrm{pref}(z_2)=0$). Hence all states in $\{z_3 = 1\}$ are mutually reachable.
- *Every $g \in \mathrm{garb} := \{z_3 = 0\} \setminus (\{(0,0,0)\} \times \mathrm{valid})$ lies in the SCC of `S_top`:*
  - $(1,0,0,x)$: $(1,0,1,x) \to (1,0,0,x)$ ($\mathrm{pref}(z_3)=0$) and $(1,0,0,x) \to (1,1,0,x) \to (1,1,1,x)$ ($\mathrm{pref}(z_2)=1$, $\mathrm{pref}(z_3)=1$).
  - $(1,1,0,x)$: $(1,0,0,x) \to (1,1,0,x) \to (1,1,1,x)$.
  - $(0,1,0,x)$: $(1,1,0,x) \to (0,1,0,x)$ ($\mathrm{pref}(z_1)=0$) and $(0,1,0,x) \to (0,1,1,x)$ ($\mathrm{pref}(z_3)=1$).
  - $(0,0,0,x)$ with $x \notin \mathrm{valid}$: $(1,0,0,x) \to (0,0,0,x)$ ($\mathrm{pref}(z_1)=0$) and $(0,0,0,x) \to (0,0,1,x)$ ($\mathrm{pref}(z_3)=1$ since $x \notin \mathrm{valid}$).
  Thus $\mathcal{S} := S_{\mathrm{top}} \cup \mathrm{garb}$ is a single SCC of $G(N)$.
- *Edges involving $V^*_a := \{(0,0,0)\} \times C_a$:*
  - For every $x \in C_a$: $\mathrm{pref}(z_1) = \mathrm{pref}(z_2) = \mathrm{pref}(z_3) = 0$ at $(0,0,0,x)$, so no $z_j$-flip leaves $V^*_a$, and $(1,0,0,x) \to (0,0,0,x)$ enters $V^*_a$ from $\mathcal{S}$.
  - For any $x \in C_a$ and $i$ with $x' := x \oplus e_i \notin \mathrm{valid}$: $\mathrm{pref}(x_i)$ chooses the value of $x_i$ in $x$, so $(0,0,0,x') \to (0,0,0,x)$ (points inward, never outward).
  - By assumption (3), no flip connects $V^*_a$ to $V^*_b$ for $a \neq b$.
  - For any $x, y \in C_a$ differing in bit $i$: since $|C_a| \ge 3$, $\mathrm{succ}(x) = y$ and $\mathrm{succ}(y) = x$ cannot both hold. Thus every cycle step $x \to \mathrm{succ}(x)$ is oriented forward in $G(N)$, and any Hamming-1 chord inside $C_a$ stays inside $V^*_a$. Hence each $V^*_a$ is a **closed sink SCC** of $G(N)$.
- *Conclusion:* The condensation DAG of $G(N)$ consists solely of $\mathcal{S}$ with directed edges $\mathcal{S} \to V^*_a$ for every $a \in \{1, \dots, c\}$. This DAG is a chain iff $c = 1$ (and has $c \ge 2$ incomparable sink SCCs otherwise). $\square$

---

## 3. Lemma 2: Cyclic `A_5` Barrington DFS `R_Ψ` for Prenex `TQBF`

Fix any prenex quantified Boolean formula $\Psi = Q_0 x_0 Q_1 x_1 \cdots Q_{m-1} x_{m-1}\, \varphi(x_0, \dots, x_{m-1})$ with $m \ge 1$ (pad quantifier-free formulas with a dummy $\forall x_0$), $Q_k \in \{\forall, \exists\}$, and $\varphi$ a propositional formula over $\{\land, \lor, \neg\}$ of size $|\varphi|$.

### 3.1. `A_5` 5-Cycle Commutator Decomposition
Fix an ordering of the $24$ 5-cycles in $A_5$ (indexed by $5$-bit codes $0, \dots, 23$), and fix $\sigma_0 := (0\;1\;2\;3\;4)$. Under standard function composition $(p \circ q)(x) = p(q(x))$ (applying $g_1$, then $g_2$, then $g_1^{-1}$, then $g_2^{-1}$), the explicit 5-cycles $g_1 := (0\;2\;4\;3\;1)$ and $g_2 := (0\;1\;4\;2\;3)$ satisfy $g_2^{-1} g_1^{-1} g_2 g_1 = (0\;1\;2\;3\;4) = \sigma_0$. Because all $24$ 5-cycles are conjugate in $S_5$, conjugating $(g_1, g_2)$ yields for every 5-cycle $g \in A_5$ a pair $\mathrm{COMM}[g] = (g_1', g_2')$ of 5-cycles satisfying:
$$(g_2')^{-1} (g_1')^{-1} g_2' g_1' = g.$$

For any 5-cycle $h$, negation bit $\mathrm{neg} \in \{0, 1\}$, quantifier $q \in \{\forall, \exists\}$, and branch digit $d \in \{0, 1, 2, 3, 4\}$, set $q_e := [q = \exists]$, $\mathrm{post\_flip} := q_e \oplus \mathrm{neg}$, and $\mathrm{sub\_neg} := q_e$. Define:
$$\mathrm{step\_child}(h, \mathrm{neg}, q, d) := \begin{cases} (\sigma_0, 0) & \text{if } d = 4, \\ (h_d', \mathrm{sub\_neg}) & \text{if } d \in \{0, 1, 2, 3\}, \end{cases}$$
where $(g_1, g_2) := \mathrm{COMM}[h^{-1}]$ if $\mathrm{post\_flip} = 1$ else $\mathrm{COMM}[h]$, and $(h_0', h_1', h_2', h_3') := (g_1, g_2, g_1^{-1}, g_2^{-1})$.

Define a *canonical DFS digit tuple* $(d_0, \dots, d_{m-1}) \in \{0, \dots, 4\}^m$ to satisfy: if some $d_k = 4$, then for the least such $D$, $d_{D+1} = \dots = d_{m-1} = 0$. There are exactly $T(m) = \frac{4^{m+1}-1}{3}$ canonical tuples ($T(0)=1$, $T(m) = 4T(m-1) + 1$). Each canonical tuple uniquely determines $(h_1, \mathrm{neg}_1, \dots, h_m, \mathrm{neg}_m)$ starting from $(h_0, \mathrm{neg}_0) = (\sigma_0, 0)$ via $(h_{k+1}, \mathrm{neg}_{k+1}) = \mathrm{step\_child}(h_k, \mathrm{neg}_k, Q_k, d_k)$ (stopping with dummy $(\sigma_0, 0)$ once $d_k = 4$). Write $\mathrm{DFS\_VALID}$ for the set of these $T(m)$ logical states $S = (d_0, \dots, d_{m-1}, h_1, \mathrm{neg}_1, \dots, h_m, \mathrm{neg}_m)$ of bit-length $M := 9m$ (each $d_k$ in $3$ bits, each $h_k$ in $5$ bits, each $\mathrm{neg}_k$ in $1$ bit).

At $S \in \mathrm{DFS\_VALID}$, let $D := \min\{k : d_k = 4\}$ if $4$ appears, else $D := m$. Define the step permutation:
$$\sigma_S := \begin{cases} h_D & \text{if } D < m \text{ and } ([Q_D = \exists] \oplus \mathrm{neg}_D) = 1, \\ \mathrm{id} & \text{if } D < m \text{ and } ([Q_D = \exists] \oplus \mathrm{neg}_D) = 0, \\ h_m & \text{if } D = m \text{ and } (\varphi(d_0 \bmod 2, \dots, d_{m-1} \bmod 2) \oplus \mathrm{neg}_m) = 1, \\ \mathrm{id} & \text{if } D = m \text{ and } (\varphi(d_0 \bmod 2, \dots, d_{m-1} \bmod 2) \oplus \mathrm{neg}_m) = 0. \end{cases}$$

**Claim (Barrington Evaluation).** Ordered lexicographically by $(d_0, \dots, d_{m-1})$ as $S_1, S_2, \dots, S_{T(m)}$ (wrapping from $(4, 0, \dots, 0)$ back to $(0, \dots, 0)$), the composed permutation $\sigma_{S_{T(m)}} \circ \dots \circ \sigma_{S_2} \circ \sigma_{S_1}$ (applying $\sigma_{S_1}$ first, then $\sigma_{S_2}$, …, then $\sigma_{S_{T(m)}}$) equals $\sigma_0$ if $\Psi$ is TRUE, and $\mathrm{id}$ if $\Psi$ is FALSE.

*Proof.* By downward induction on $d = m, m-1, \dots, 0$, for every prefix $x \in \{0, 1\}^d$, 5-cycle $h$, and $\mathrm{neg} \in \{0, 1\}$, the product over the subtree rooted at $(d, h, \mathrm{neg})$ equals $h^{\Psi_d(x) \oplus \mathrm{neg}}$.
- Base $d = m$: immediate from the definition of $\sigma_S$ at $D = m$.
- Step $d < m$: let $q_e = [Q_d = \exists]$, $\mathrm{post\_flip} = q_e \oplus \mathrm{neg}$, $\mathrm{tgt} = h^{-1}$ if $\mathrm{post\_flip}$ else $h$, and $F(b) := \Psi_{d+1}(x, b) \oplus q_e$ for $b \in \{0, 1\}$. Since $\mathrm{sub\_neg} = q_e$, by IH the four subtrees $d_d = 0, 1, 2, 3$ evaluate to $g_1^{F(0)}$, $g_2^{F(1)}$, $g_1^{-F(0)}$, $g_2^{-F(1)}$, whose product $g_2^{-F(1)} g_1^{-F(0)} g_2^{F(1)} g_1^{F(0)}$ equals $\mathrm{tgt}$ if $F(0) \land F(1) = 1$, and $\mathrm{id}$ otherwise. Node $d_d = 4$ left-multiplies by $h^{\mathrm{post\_flip}}$. Checking all four cases of $(Q_d, \mathrm{neg})$:
  - $(\forall, 0)$: $h^{\Psi_{d+1}(x,0) \land \Psi_{d+1}(x,1)} = h^{\Psi_d(x)}$.
  - $(\forall, 1)$: $h \cdot (h^{-1})^{\Psi_d(x)} = h^{\Psi_d(x) \oplus 1}$.
  - $(\exists, 0)$: $F(0) \land F(1) = \neg\Psi_{d+1}(x,0) \land \neg\Psi_{d+1}(x,1) = \neg\Psi_d(x)$, giving $h \cdot (h^{-1})^{\neg\Psi_d(x)} = h^{\Psi_d(x)}$.
  - $(\exists, 1)$: $F(0) \land F(1) = \neg\Psi_d(x) = \Psi_d(x) \oplus 1$, giving $h^{\Psi_d(x) \oplus 1}$.
Setting $d = 0, h = \sigma_0, \mathrm{neg} = 0$ proves the claim. $\square$

### 3.2. Non-Recursive $O(m^2)$ Local Successor/Predecessor Formulas
The lexicographic cyclic successor $\mathrm{next}(S)$ and predecessor $\mathrm{prev}(S)$ on $\mathrm{DFS\_VALID}$ admit non-recursive $O(m^2)$-size formulas in $\{\land, \lor, \neg\}$:
- **`next_digits(d)`:** Let $p_0 := \min\{k : d_k = 4\}$ if $4$ appears, else $m - 1$. Decrement from $p_0$ while $d_p = 4$ (setting those entries to $0$); if $p \ge 0$, increment $d_p$. (Wraps $(4, 0, \dots, 0) \mapsto (0, \dots, 0)$.) Because at most one $4$ appears in any canonical tuple, the carry propagates at most one position; factoring the $(m+1)$-way case split on $p_0$ (or no $4$) *outside* the conjunction over digit bits $j < \min(t, 6m)$ in Phase 5 ensures each bit predicate costs $O(1)$ per branch and hence $O(m^2)$ per tick (just as Phase 6 factors $p = \max\{k : d_k > 0\}$ outside its suffix conjunction).
- **`next(S)`:** Because $d_0, \dots, d_{m-1}$ precede $(h_1, \mathrm{neg}_1, \dots, h_m, \mathrm{neg}_m)$ in $S$, updating $d$ first and then $(h_k, \mathrm{neg}_k)$ left-to-right lets each $(h_{k+1}, \mathrm{neg}_{k+1})$ be computed in **one level** ($O(1)$ formula size) from the already-finalized $(h_k, \mathrm{neg}_k, d_k)$ in $S$ (or constant $(\sigma_0, 0)$ if $\bigvee_{j < k} (d_j = 4)$).
- **`prev(S)`:** If $d = 0^m$, return $(4, 0, \dots, 0)$ with all $(h_k, \mathrm{neg}_k) = (\sigma_0, 0)$. Otherwise let $p := \max\{k : d_k > 0\}$. Then in $\mathrm{prev}(S)$:
  - for $k < p$: $(d_k, h_{k+1}, \mathrm{neg}_{k+1})$ is **unchanged** from $S$;
  - for $k = p$: $d_p' := d_p - 1$, and $(h_{p+1}', \mathrm{neg}_{p+1}') := \mathrm{step\_child}(h_p, \mathrm{neg}_p, Q_p, d_p - 1)$ (**one level**, $O(1)$ size in frozen $S$!);
  - for $k = p + 1$ (if $p < m - 1$): $(d_{p+1}', h_{p+2}', \mathrm{neg}_{p+2}') := (4, \sigma_0, 0)$ (**constant**);
  - for $k \ge p + 2$: $(d_k', h_{k+1}', \mathrm{neg}_{k+1}') := (0, \sigma_0, 0)$ (**constant**).
This avoids any recursive composition across $m$ levels, keeping all formulas strictly polynomial without Tseitin variables.

### 3.3. Register Encoding, Johnson Counter, and `dist_H ≥ 2`
Define the $2\times$-repetition map $\mathrm{rep}_2(b_0 \dots b_{r-1}) := (b_0, b_0, \dots, b_{r-1}, b_{r-1})$. Encode $\{0,1,2,3,4\}$ in 3-bit binary and apply $\mathrm{rep}_2$ to obtain the 5 codewords $\mathrm{REP}_2 \subseteq \{0, 1\}^6$ (every pair $a \neq b$ has $\mathrm{dist}_H(\mathrm{rep}_2(a), \mathrm{rep}_2(b)) \ge 2$, and every codeword has even parity in each pair $(2j, 2j+1)$).

Use state $u = (rS, rS', r, r', J) \in \{0, 1\}^K$, where:
- $rS, rS' \in \{0, 1\}^{2M}$ ($2M = 18m$ bits each; logical $S$ in $d$-first order);
- $r, r' \in \{0, 1\}^6$;
- $J \in \{0, 1\}^L$ with $L := 2M + 12 = 18m + 12$, a Johnson counter with $2L$ valid words $J(\ell) = 1^\ell 0^{L-\ell}$ ($0 \le \ell < L$) and $J(L + k) = 0^k 1^{L-k}$ ($0 \le k < L$).
Total variables including $(z_1, z_2, z_3)$: $K + 3 = 54m + 27$.

Each tick $\ell \in \{0, \dots, 2L-1\}$ selects one active target bit `loc(ell)` with specified `(old, new)` values determined solely from frozen registers:
1. $\ell \in [0, 5]$ ($t = \ell$): $rS = rS' = \mathrm{rep}_2(S)$, $r = \mathrm{rep}_2(a)$, update $r'_t$ from $\mathrm{old}=0$ to $\mathrm{new}=\mathrm{rep}_2(\sigma_S(a))_t$.
2. $\ell \in [6, 11]$ ($t = \ell - 6$): $rS = rS' = \mathrm{rep}_2(S)$, $r' = \mathrm{rep}_2(b)$, update $r_t$ from $\mathrm{old}=\mathrm{rep}_2(\sigma_S^{-1}(b))_t$ to $\mathrm{new}=0$.
3. $\ell \in [12, 17]$ ($t = \ell - 12$): $rS = rS' = \mathrm{rep}_2(S)$, $r' = \mathrm{rep}_2(b)$, update $r_t$ from $\mathrm{old}=0$ to $\mathrm{new}=r'_t$.
4. $\ell \in [18, 23]$ ($t = \ell - 18$): $rS = rS' = \mathrm{rep}_2(S)$, $r = \mathrm{rep}_2(b)$, update $r'_t$ from $\mathrm{old}=r_t$ to $\mathrm{new}=0$.
5. $\ell \in [24, 24+2M-1]$ ($t = \ell - 24$): $rS' = \mathrm{rep}_2(S')$, $r = \mathrm{rep}_2(b)$, $r' = 0^6$, update $rS_t$ from $\mathrm{old}=rS'_t$ to $\mathrm{new}=\mathrm{rep}_2(\mathrm{next}(S'))_t$ (with earlier bits $j < t$ equal to $\mathrm{rep}_2(\mathrm{next}(S'))_j$ and later bits $j > t$ equal to $rS'_j$).
6. $\ell \in [24+2M, 2L-1]$ ($t = \ell - 24 - 2M$): $rS = \mathrm{rep}_2(S)$, $r = \mathrm{rep}_2(b)$, $r' = 0^6$, update $rS'_t$ from $\mathrm{old}=\mathrm{rep}_2(\mathrm{prev}(S))_t$ to $\mathrm{new}=rS_t$.

A tuple $u$ lies in $\mathrm{valid}$ iff $J = J(\ell)$ for some $\ell \in \{0, \dots, 2L-1\}$, the frozen registers satisfy the conditions above, all bits strictly before `loc(ell)` equal their `new` values, all bits strictly after equal their `old` values, and the active bit lies in $\{\mathrm{old}, \mathrm{new}\}$ (hence must equal `new` if $\mathrm{old} = \mathrm{new}$).
- `succ(u)`: if the active bit differs from `new`, flip it to `new`; else advance $J(\ell) \to J((\ell+1) \bmod 2L)$.
- `pred(u)`: if $\mathrm{old} \neq \mathrm{new}$ and the active bit equals `new`, flip it to `old`; else step $J(\ell) \to J((\ell-1) \bmod 2L)$.

**Verification of Lemma 1 hypotheses:**
1. *Exact cycle partition, zero stray states:* Every $u \in \mathrm{valid}$ has $\mathrm{pred}(\mathrm{succ}(u)) = u$ and $\mathrm{succ}(\mathrm{pred}(u)) = u$ (since $\sigma_S$ and $\mathrm{next}$ are bijections), and traces uniquely to a start state $(\mathrm{rep}_2(S_0), \mathrm{rep}_2(S_0), \mathrm{rep}_2(a), 0^6, J(0))$ for some $a \in \{0,1,2,3,4\}$. By the Barrington Evaluation Claim, one complete lap over all $T(m)$ DFS steps maps $a \mapsto \sigma_{\mathrm{tot}}(a)$, where $\sigma_{\mathrm{tot}} = \sigma_0$ (a 5-cycle: **$c = 1$** cycle) iff $\Psi$ is TRUE, and $\sigma_{\mathrm{tot}} = \mathrm{id}$ (**$c = 5$** disjoint cycles) iff $\Psi$ is FALSE.
2. *Single-bit flips and length $\ge 3$:* Every `succ` flips exactly one bit, and every cycle contains at least $2L \cdot T(m) \ge 60 \cdot 5 = 300 \ge 3$ states.
3. *Distance $\mathrm{dist}_H(C_a, C_b) \ge 2$ for all $a \neq b$:* Let $u = (rS_1, rS'_1, r_1, r'_1, J(\ell_1)) \in C_a$ and $v = (rS_2, rS'_2, r_2, r'_2, J(\ell_2)) \in C_b$ ($a \neq b$).
   - The Johnson counter satisfies $\mathrm{dist}_H(J(\ell_1), J(\ell_2)) = \min(|\ell_1 - \ell_2|, 2L - |\ell_1 - \ell_2|)$ (since $L \ge 30$). So if $|\ell_1 - \ell_2|_{\mathrm{cyc}} \ge 2$, then $\mathrm{dist}_H(u, v) \ge 2$.
   - Suppose $|\ell_1 - \ell_2|_{\mathrm{cyc}} \le 1$.
     - *Within the same phase (same or distinct DFS steps):* On $[0, 5]$, $rS$ is frozen at $\mathrm{rep}_2(S_i)$ and $r$ at $\mathrm{rep}_2(a_i)$; on $[6, 17]$, $rS$ at $\mathrm{rep}_2(S_i)$ and $r'$ at $\mathrm{rep}_2(b_i)$ ($\sigma_S$ bijective); on $[18, 23]$, $rS$ at $\mathrm{rep}_2(S_i)$ and $r$ at $\mathrm{rep}_2(b_i)$; on $[24, 24+2M-1]$, $rS'$ at $\mathrm{rep}_2(S_i)$ and $r$ at $\mathrm{rep}_2(b_i)$; on $[24+2M, 2L-1]$, $rS$ at $\mathrm{rep}_2(\mathrm{next}(S_i))$ and $r$ at $\mathrm{rep}_2(b_i)$. In each case, either $S_1 \neq S_2$ (giving $\mathrm{dist}_H \ge 2$ on the frozen $\mathrm{rep}_2(S_i)$ or $\mathrm{rep}_2(\mathrm{next}(S_i))$ register, as $\mathrm{next}$ is bijective) or $S_1 = S_2$ and $C_a \neq C_b$ (giving $\mathrm{dist}_H \ge 2$ on the frozen $\mathrm{REP}_2$ register $r$ or $r'$).
     - *At boundaries $11 \leftrightarrow 12$ and $23 \leftrightarrow 24$:* At $11 \leftrightarrow 12$, $(rS, r')$ are frozen at $(\mathrm{rep}_2(S_i), \mathrm{rep}_2(b_i))$; at $23 \leftrightarrow 24$, $(rS', r)$ are frozen at $(\mathrm{rep}_2(S_i), \mathrm{rep}_2(b_i))$. Again, $S_1 \neq S_2$ gives $\mathrm{dist}_H \ge 2$ on the state register, and $S_1 = S_2$ gives $\mathrm{dist}_H \ge 2$ on $r'$ or $r$.
     - *At boundaries $5 \leftrightarrow 6$, $17 \leftrightarrow 18$, $24+2M-1 \leftrightarrow 24+2M$, and $2L-1 \leftrightarrow 0$:* Write $u$ for the state at the earlier tick and $v$ for the state at the later tick (so $\mathrm{dist}_H(J_1, J_2) = 1$).
       - If $u$'s active bit disagrees with $\mathrm{new}$ (i.e., $u[\mathrm{loc}] = \mathrm{old} \neq \mathrm{new}$), then the immediately preceding bit $\mathrm{loc}-1$ already equals $\mathrm{new}$ (which matches the duplicate bit $\mathrm{loc}$ in any $\mathrm{rep}_2(\cdot)$ codeword), so the pair $(\mathrm{loc}-1, \mathrm{loc})$ has **odd parity** in $u$ versus **even parity** in $v$'s full $\mathrm{rep}_2$-encoded register (`r'`, `r`, `rS`, or `rS'`, respectively). That pair contributes $\ge 1$ bit difference on top of $\mathrm{dist}_H(J_1, J_2) = 1$, giving $\mathrm{dist}_H(u, v) \ge 2$.
       - If $u$'s active bit equals $\mathrm{new}$ (covering both after-flip and $\mathrm{old} = \mathrm{new}$), then $u$'s active register is a full $\mathrm{rep}_2(\cdot)$ codeword:
         - $5 \leftrightarrow 6$: $u$ has $(rS, r') = (\mathrm{rep}_2(S_1), \mathrm{rep}_2(\sigma_{S_1}(a_1)))$ and $v$ has $(\mathrm{rep}_2(S_2), \mathrm{rep}_2(b_2))$. If $S_1 \neq S_2$, $\mathrm{dist}_H(rS_1, rS_2) \ge 2$; if $S_1 = S_2$, distinct cycles give $\sigma_{S_1}(a_1) \neq b_2$, so $\mathrm{dist}_H(r'_1, r'_2) \ge 2$.
         - $17 \leftrightarrow 18$: $u$ has $(rS, r) = (\mathrm{rep}_2(S_1), \mathrm{rep}_2(b_1))$ and $v$ has $(\mathrm{rep}_2(S_2), \mathrm{rep}_2(b_2))$. If $S_1 \neq S_2$, $\mathrm{dist}_H(rS_1, rS_2) \ge 2$; if $S_1 = S_2$, distinct cycles give $b_1 \neq b_2$, so $\mathrm{dist}_H(r_1, r_2) \ge 2$.
         - $24+2M-1 \leftrightarrow 24+2M$: letting $S_1, S_2$ denote the Phase-5 $S'$ parameters (so Phase 6 freezes $rS$ at $\mathrm{rep}_2(\mathrm{next}(S_i))$), $u$ has $(rS, r) = (\mathrm{rep}_2(\mathrm{next}(S_1)), \mathrm{rep}_2(b_1))$ and $v$ has $(\mathrm{rep}_2(\mathrm{next}(S_2)), \mathrm{rep}_2(b_2))$. If $S_1 \neq S_2$, $\mathrm{next}(S_1) \neq \mathrm{next}(S_2)$ gives $\mathrm{dist}_H(rS_1, rS_2) \ge 2$; if $S_1 = S_2$, distinct cycles give $b_1 \neq b_2$, so $\mathrm{dist}_H(r_1, r_2) \ge 2$.
         - $2L-1 \leftrightarrow 0$: $u$ has $(rS', r) = (\mathrm{rep}_2(\mathrm{next}(S_1)), \mathrm{rep}_2(b_1))$ and $v$ has $(\mathrm{rep}_2(S_2), \mathrm{rep}_2(a_2))$. If $\mathrm{next}(S_1) \neq S_2$, $\mathrm{dist}_H(rS'_1, rS'_2) \ge 2$; if $\mathrm{next}(S_1) = S_2$, distinct cycles at step $S_2$ give $b_1 \neq a_2$, so $\mathrm{dist}_H(r_1, r_2) \ge 2$.
   - In every case, $\mathrm{dist}_H(u, v) \ge 2$. $\square$

### 3.4. Polynomial Formula Size (Pure $\{\land, \lor, \neg\}$, Zero Tseitin Variables)
- `johnson_decode` ($\ell$-indicator): $2L$ exact conjunctions of length $L$, total $O(m^2)$.
- `dfs_valid(S)` and `next_dfs_1level`/`prev_dfs_1level` (bit-agreement predicates using already-finalized prefix of $rS$ or $rS'$, with the outer $(m+1)$-way $p_0$-split in Phase 5 and outer $p$-split in Phase 6 factored outside the conjunction over digit bits): $O(m^2)$ per tick.
- `perm_at(S)`: $m + 1$ disjoint depth branches reading $h_D, \mathrm{neg}_D$ (or evaluating $\varphi$ at $D = m$ with $x_k$ substituted by the single bit $rS[6k+4]$), total $O(m^2 + |\varphi|)$.
- `valid(x)`: $24$ branches ($\ell < 24$) of size $O(m^2 + |\varphi|)$ plus $4M = O(m)$ branches ($\ell \ge 24$) of size $O(m^2)$, total $O(m^3 + |\varphi|)$.
- `succ(u) = v` for each single-bit coordinate $i$: active in at most $2$ values of $\ell$, size $O(m^2 + |\varphi|)$.
- Across all $K + 3 = 54m + 27$ variables, total CP-net formula size is $O(m^4 + m |\varphi|)$ — strictly polynomial in $m + |\varphi|$. *(Note: in the accompanying [verify_ast.py](verify_ast.py), `_p5_nds_digit_is` leaves the $p_0$-split unfactored inside each digit bit, giving a still-polynomial $O(m^4 + |\varphi|)$ tree size for `valid_ast` and $O(m^5 + m|\varphi|)$ total, dominated through $m \le 4$ by the $O(m^3)$ `STEP_TABLE` term.)*

Combining Lemmas 1 and 2, `TQBF` reduces in polynomial time to `CP-COMPLETE`, establishing **`PSPACE`-completeness** of `CP-COMPLETE`. $\blacksquare$

---

## Exact Verification Receipt

Script: [verify.py](verify.py) (run with `.venv/bin/python -B -W error -u verify.py`). Checks:
1. All $24/24$ `A_5` 5-cycle commutators `[g_1, g_2] = g_2^{-1} g_1^{-1} g_2 g_1 = g`;
2. Four exhaustive full-hypercube tests of the 3-bit `(z_1, z_2, z_3)` wrapper (`K=2, c=1`; `K=4, c=2`; `K=4, c=1` with internal chords; `K=5, c=3`);
3. `m=1`: all $8/8$ `(Q, φ)` instances — full cycle trace, exact cycle count ($1$ vs $5$), $\mathrm{dist}_H(C_a, C_b) \ge 2$ across all pairs, `pred(succ(u)) = succ(pred(u)) = u`, and exact wrapper boundary check on $4/4$ instances;
4. `m=2`: all $64/64$ `(Q, φ)` instances — exact DFS + 1-level `prev`/`next` + total permutation; full cycle trace + $\mathrm{dist}_H \ge 2$ on $8/8$ representative instances;
5. `m=3`: $8$ quantifiers $\times$ $20$ random $\varphi$ = $160/160$ exact DFS + 1-level `prev`/`next` + total permutation;
6. Exact Johnson cyclic distance identity $\mathrm{dist}_H(J(\ell_1), J(\ell_2)) = \min(|\ell_1-\ell_2|, 2L-|\ell_1-\ell_2|)$ for $L \in \{21, 30, 45\}$.

Verbatim stdout (`PYTHONHASHSEED=1 .venv/bin/python -B -W error -u verify.py`, exit `0`, duration `38s`, `2026-12-31T18:36:44Z` → `18:37:21Z`):

```text
Thu Dec 31 18:36:44 UTC 2026
a5_commutators=24
wrapper_K2_1cyc=PASS K=2 c=1 verts=32 complete=True nscc=2
wrapper_K4_2cyc=PASS K=4 c=2 verts=128 complete=False nscc=3
wrapper_K4_1cyc_chords=PASS K=4 c=1 verts=128 complete=True nscc=2
wrapper_K5_3cyc=PASS K=5 c=3 verts=256 complete=False nscc=4
r_psi_m1=PASS cases=8/8 full_trace=True dist_h>=2 wrapper_boundary=4/4
r_psi_m2=PASS cases=64/64 full_trace_dist_h=8/8
r_psi_m3=PASS cases=160/160
johnson_distance_identity=PASS
ALL_CHECKS_PASSED
Thu Dec 31 18:37:21 UTC 2026
```

### Literal Pure `{AND, OR, NOT}` Tree-AST Receipt

Script: [verify_ast.py](verify_ast.py) (uses `random.Random(2026)`, zero DAG sharing, zero Tseitin variables, zero XOR/ITE/IFF macros; checks `w not in vars(p^+(w))` and `p^-(w) = NOT(p^+(w))`; materializes all `81/81` `p^+(w)` trees on `2/8` `m=1` instances and evaluates `136,448` valid/boundary/random hypercube checks across `m=1, 2, 3`). Also caught and fixed a `+12` arithmetic typo in the variable-count summary (`K + 3 = 54m + 27`, not `54m + 15`, since `18m + 18m + 12 + (18m + 12) + 3 = 54m + 27`).

Verbatim stdout (`PYTHONHASHSEED=1 .venv/bin/python -B -W error -u verify_ast.py`, exit `0`, duration `1m25s`, `2026-12-31T18:35:44Z` → `18:37:09Z`):

```text
Thu Dec 31 18:35:44 UTC 2026
ast_m1=PASS cases=8/8 vars=81 materialized_all_vars=2/8 valid_nodes_range=75565..82035 total_cpnet_nodes_range=18103819..25360697 evals=133908
ast_m2=PASS cases=2/2 vars=135 valid_nodes=1975549,1962579 total_cpnet_nodes=1044998971,1038109801 evals=1500
ast_m3=PASS cases=1/1 vars=189 valid_nodes=5849800 total_cpnet_nodes=4356798131 evals=1040
AST_ALL_CHECKS_PASSED
Thu Dec 31 18:37:09 UTC 2026
```

Polynomial scaling from `m = 2` to `m = 3` (both with the full `240`-row `STEP_TABLE` active): `valid_nodes(3) / valid_nodes(2) = 2.961` (`<= (3/2)^3 = 3.375`), `total_cpnet_nodes(3) / total_cpnet_nodes(2) = 4.169` (`<= (3/2)^4 = 5.063`).
