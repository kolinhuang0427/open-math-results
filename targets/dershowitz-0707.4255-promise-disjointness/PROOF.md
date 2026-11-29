# Proof: Provable Injectivity Is a Real Restriction in Promise Resolution (and $\mathsf{AC}^0$-Frege)

## 1. Statement

In §5 (*Conclusion*, `arXiv:0707.4255v1` `main.tex` L1800–1813), Dershowitz and Tzameret ask:

> *Does requiring the Boolean circuits in the promise axioms to be provably injective and to provably possess disjoint images inside resolution constitute a real restriction? Specifically, is there a sequence of circuits $C^{(1)}, \dots, C^{(t)}$ ($t = \lceil (1-\delta)n \rceil$, $C^{(k)} : \{0,1\}^{n-k} \to \{0,1\}^n$) for which adding the axiom $\mathrm{RST} := \bigvee_{k=1}^t (C^{(k)}(\vec W_k) \equiv X)$ to resolution (or a stronger proof system) gives a super-polynomial speed-up for some contradictory family of formulas over standard resolution (or the stronger proof system), while one cannot prove efficiently in resolution (or the stronger proof system) that $C^{(1)}, \dots, C^{(t)}$ are injective or that they have pairwise disjoint images?*

We prove that the answer is **YES**, unconditionally, both for **Resolution** and for **bounded-depth Frege ($\mathsf{AC}^0$-Frege)** of any fixed depth $d \ge 1$, using a sequence of circuits $C^{(1)}, \dots, C^{(t)}$ that are genuinely (semantically) injective and have pairwise disjoint images covering $\ge 2^n - 2^{\delta n}$ assignments (so $\mathrm{RST}$ is sound under the promise $\Lambda = 2^{\delta n}$).

---

## 2. Construction

Fix any constant $0 < \delta < 1$. For sufficiently large $n$, set
$$t := \lceil (1-\delta) n \rceil, \qquad r' := \left\lfloor \sqrt{\lfloor \delta n / 2 \rfloor} \right\rfloor - 1, \qquad m := r'(r'+1).$$
For sufficiently large $n$, we have $r' \ge 2$, $r' = \Theta(\sqrt{n})$, and $m \le \lfloor \delta n / 2 \rfloor \le n - t - 1$.

Let $\mathrm{PHP}_{r'}(\vec P)$ denote the standard Pigeonhole Principle CNF on $m = r'(r'+1)$ variables $\vec P = \{p_{a,b} : a \in [r'+1],\, b \in [r']\}$:
- **Pigeon axioms:** $P_a := \bigvee_{b=1}^{r'} p_{a,b}$ for $a \in [r'+1]$ (width $r'$);
- **Hole axioms:** $H_{a,a',b} := (\neg p_{a,b} \lor \neg p_{a',b})$ for $1 \le a < a' \le r'+1$ and $b \in [r']$ (width $2$).

There are $M := (r'+1) + \binom{r'+1}{2} r' = O(n^{3/2})$ clauses in $\mathrm{PHP}_{r'}$. By Haken (1985), Resolution requires $2^{\Omega(r')} = 2^{\Omega(\sqrt{n})}$ size to refute $\mathrm{PHP}_{r'}$; by Pitassi–Beame–Impagliazzo (1993, Thm. 4.1 / Main Thm.) and Krajíček–Pudlák–Woods (1995, Thm. 1.1), every depth-$d$ $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_{r'}$ requires size $2^{\Omega((r')^{\epsilon_d})} = 2^{\Omega(n^{\epsilon_d/2})}$ for a constant $\epsilon_d > 0$ depending only on $d$.

### 2.1 The Circuits $C^{(1)}, \dots, C^{(t)}$
We construct polynomial-size circuits over fan-in-$2$ $\{\land, \lor\}$ and fan-in-$1$ $\{\neg\}$ following `defEnc` (`main.tex` L1865–1888), and encode each $n$-output circuit $C^{(k)}(\vec W_k)$ as **$n$ distinct single-output circuits** $\bigwedge_{j=1}^n \|C_j^{(k)}(\vec W_k)\|(y_j^{(k)})$ with **disjoint internal extension variables**, exactly matching `main.tex` §2 (`L598–602`) and Appendix A (`L1920–1927`):

1. **$C^{(1)}(\vec W_1)$** on $n-1$ inputs $\vec W_1 = (w_1, \dots, w_{n-1})$:
   For each output coordinate $j \in \{1, \dots, n-1\}$, the single-output circuit $C_j^{(1)}(\vec W_1)$ contains its own independent copy $C_{\Phi, j}(w_2, \dots, w_{m+1})$ evaluating $\mathrm{PHP}_{r'}(w_2, \dots, w_{m+1})$ (identifying $\vec P$ with $(w_2, \dots, w_{m+1})$):
   - for each variable $p_{a,b}$, a $\neg$-gate $\bar{p}_{a,b}^{(j)} := \neg p_{a,b}$;
   - for each hole clause $H_{a,a',b}$, a fan-in-$2$ $\lor$-gate $g_{a,a',b}^{(j)} := \bar{p}_{a,b}^{(j)} \lor \bar{p}_{a',b}^{(j)}$;
   - for each pigeon clause $P_a = \bigvee_{b=1}^{r'} p_{a,b}$, a balanced binary tree $T_a^{(j)}$ of $r'-1$ fan-in-$2$ $\lor$-gates (depth $\lceil \log_2 r' \rceil$), where each internal node $\alpha$ corresponds to its leaf subset $S_\alpha \subseteq [r']$ ($|S_\alpha| \ge 2$) with gate variable $g_{a, S_\alpha}^{(j)} := g_{a, S_\beta}^{(j)} \lor g_{a, S_\gamma}^{(j)}$ ($S_\alpha = S_\beta \sqcup S_\gamma$, identifying $g_{a,\{b\}}^{(j)} \equiv p_{a,b}$ for singletons) and root $g_{P_a}^{(j)} := g_{a,[r']}^{(j)}$;
   - a balanced binary $\land$-tree combining all $M$ clause gates $\{g_{P_a}^{(j)}\} \cup \{g_{a,a',b}^{(j)}\}$ to an output bit $y_{\mathrm{out}, j}$.
   Then define the $n$ single-output circuits of $C^{(1)}(\vec W_1)$ by:
   - $C_j^{(1)}(\vec W_1)$ computes $y_j^{(1)} := w_j \land \neg y_{\mathrm{out}, j}$ for $1 \le j \le n-1$;
   - $C_n^{(1)}(\vec W_1)$ computes $y_n^{(1)} := w_1 \land \neg w_1$ (constantly $0$, using its own $\neg$- and $\land$-gate).

2. **$C^{(k)}(\vec W_k)$ for $2 \le k \le t$** on $n-k$ inputs $\vec W_k = (w_1, \dots, w_{n-k})$ (each $j \in [n]$ as a distinct single-output circuit):
   - $y_j^{(k)} := \neg \neg w_j$ for $1 \le j \le n-k$;
   - $y_{n-k+1}^{(k)} := w_1 \land \neg w_1$ (constantly $0$);
   - $y_j^{(k)} := w_1 \lor \neg w_1$ (constantly $1$) for $n-k+2 \le j \le n$.

*(Note: Every $C^{(k)}$ semantically equals $(\vec W_k, 0, 1^{k-1})$ and thus depends on every one of its $n-k$ input bits, matching `main.tex` L1928–1935.)*

### 2.2 The Contradictory Family $K_n(X)$
On $n$ variables $X = (x_1, \dots, x_n)$, define:
$$K_n(X) := \mathrm{PHP}_{r'}(x_1, \dots, x_m) \;\cup\; \{\{x_{n-t+1}\}, \{x_{n-t+2}\}, \dots, \{x_n\}\}.$$
Because $m \le n - t - 1 < n - t$, $\mathrm{PHP}_{r'}(x_1,\dots,x_m)$ and $\{x_{n-t+1}, \dots, x_n\}$ are on **disjoint** variable sets. (If a constant-width 3-CNF is desired instead of $\mathrm{PHP}_{r'}$ in $K_n(X)$, note Lemma 3 works unchanged for any unsatisfiable CNF $\Psi(x_1,\dots,x_m)$, and $\mathrm{PHP}_{r'}$ itself has $O(n^{3/2})$ size and is hard for both Resolution and $\mathsf{AC}^0$-Frege.)

---

## 3. Verification of All Required Properties

### Lemma 1 (Semantic Injectivity, Disjointness, and Soundness)
*The circuits $C^{(1)}, \dots, C^{(t)}$ are semantically injective, have pairwise disjoint images, and satisfy $|\mathrm{Im}(C)| = 2^n - 2^{n-t} \ge 2^n - 2^{\delta n}$.*

**Proof.** Because $\mathrm{PHP}_{r'}$ is unsatisfiable, $y_{\mathrm{out}, j} = C_{\Phi, j}(\vec W_1) = 0$ for every $j \in [n-1]$ and every $\vec W_1 \in \{0,1\}^{n-1}$. Hence $C^{(1)}(\vec W_1) = (\vec W_1, 0)$ identically, and $C^{(k)}(\vec W_k) = (\vec W_k, 0, 1^{k-1})$ for all $k \in [t]$. Each $C^{(k)}$ is therefore injective, and two elements in $\mathrm{Im}(C^{(k)})$ and $\mathrm{Im}(C^{(k')})$ ($k \neq k'$) differ at the coordinate of their rightmost $0$ ($n-k+1$ vs $n-k'+1$). Thus $|\mathrm{Im}(C)| = \sum_{k=1}^t 2^{n-k} = 2^n - 2^{n-t} \ge 2^n - 2^{\delta n}$. $\square$

### Lemma 2 (Super-Polynomial Lower Bound Without $\mathrm{RST}$)
*Standard Resolution requires $2^{\Omega(\sqrt{n})}$ size to refute $K_n(X)$, and depth-$d$ $\mathsf{AC}^0$-Frege requires $2^{\Omega(n^{\epsilon_d/2})}$ size to refute $K_n(X)$.*

**Proof.** Restricting $x_{n-t+1} = \dots = x_n := 1$ satisfies all unit clauses $\{x_j\}$ ($j > n-t$) without touching any variable of $\mathrm{PHP}_{r'}(x_1,\dots,x_m)$, turning any refutation of $K_n(X)$ into a refutation of $\mathrm{PHP}_{r'}(x_1,\dots,x_m)$ of no larger size and no larger depth. The bounds then follow from Haken (1985) for Resolution and Pitassi–Beame–Impagliazzo (1993) / Krajíček–Pudlák–Woods (1995) for depth-$d$ $\mathsf{AC}^0$-Frege. $\square$

### Lemma 3 ($O(n)$-Step Resolution Speed-Up With $\mathrm{RST}$)
*Adding the CNF encoding $\mathrm{RST}$ (`defRST`, `main.tex` L2042–2060) of $\bigvee_{k=1}^t (C^{(k)}(\vec W_k) \equiv X)$ to $K_n(X)$ yields a Resolution refutation of size $O(n)$ (specifically $14t + 1$ steps).*

**Proof.** Fix any $k \in \{1, \dots, t\}$ and let $j_k := n - k + 1 \in \{n-t+1, \dots, n\}$. In $\|C_{j_k}^{(k)}(\vec W_k)\|(y_{j_k}^{(k)})$, coordinate $j_k$ is computed as $y_{j_k}^{(k)} = w_1^{(k)} \land \neg w_1^{(k)}$ via its own $\neg$-gate $\bar{w}_1^{(k)}$ and $\land$-gate. From the `defEnc` clauses $(w_1^{(k)} \lor \bar{w}_1^{(k)})$, $(\neg w_1^{(k)} \lor \neg \bar{w}_1^{(k)})$ and the $\land$-clauses $(w_1^{(k)} \lor \bar{w}_1^{(k)} \lor \neg y_{j_k}^{(k)})$, $(w_1^{(k)} \lor \neg \bar{w}_1^{(k)} \lor \neg y_{j_k}^{(k)})$, $(\neg w_1^{(k)} \lor \bar{w}_1^{(k)} \lor \neg y_{j_k}^{(k)})$, four Resolution steps derive $\{\neg y_{j_k}^{(k)}\}$.

In `defRST`, we have $(\neg f_{j_k}^{(k)} \lor y_{j_k}^{(k)} \lor \neg x_{j_k})$ and $(\neg h_k \lor f_{j_k}^{(k)})$, while $K_n(X)$ contains the unit clause $\{x_{j_k}\}$. Resolving these with $\{\neg y_{j_k}^{(k)}\}$ yields $\{\neg f_{j_k}^{(k)}\}$ and then $\{\neg h_k\}$. Finally, resolving $\{h_1 \lor \dots \lor h_t\}$ with $\{\neg h_1\}, \dots, \{\neg h_t\}$ yields $\Box$ in $t$ steps. Total: $14t + 1 = O(n)$ steps. $\square$

### Lemma 4 (Super-Polynomial Hardness of Proving Injectivity of $C^{(1)}$)
*For both the literal `main.tex` `defINJ` (`L1977–1986`) and the prose-aligned bidirectional `defINJ`, refuting the CNF encoding $\neg \mathrm{INJ}_1$ of $\neg(C^{(1)}(\vec W_1) \equiv C^{(1)}(\vec W_2) \to \vec W_1 \equiv \vec W_2)$ requires $2^{\Omega(n^{\epsilon'})}$ size in Resolution (for some constant $\epsilon' > 0$) and $2^{\Omega(n^{\epsilon'_d})}$ size in depth-$d$ $\mathsf{AC}^0$-Frege for every fixed depth $d \ge 1$.*

*(Polarity note on `0707.4255v1` `defINJ` L1977–1986: `itINJ3` writes $(v_i \lor w_i^{(1)} \lor w_i^{(2)})$, $(v_i \lor \neg w_i^{(1)} \lor \neg w_i^{(2)})$ and `itINJ5` writes $(\neg v_1 \lor \dots \lor \neg v_{n-1})$, encoding $v_i = 0 \implies w_i^{(1)} \neq w_i^{(2)}$, the opposite sign of `v_i` from L1979's prose parenthetical. Our proof handles both polarities uniformly.)*

**Proof.** Let $\pi$ be any Resolution refutation (viewed as a depth-$1$ Frege refutation in the unbounded-fan-in De Morgan basis $\{\bigvee, \bigwedge\}$ over literals $\{p, \neg p\}$) or any depth-$d$ $\mathsf{AC}^0$-Frege refutation of $\neg \mathrm{INJ}_1$. Apply the following partial assignment restriction $\rho$ to $\pi$:
1. Set $\vec W_1 := \vec 0^{n-1}$ and propagate all deterministic gate values through each single-output circuit $\|C_j^{(1)}(\vec W_1)\|(y_j^{(1)})$ ($1 \le j \le n$), yielding $\vec Y_1 = \vec 0^n$ and satisfying every clause of $\|C^{(1)}(\vec W_1)\|(\vec Y_1)$.
2. Set $u_1 = \dots = u_n := 1$ and $\vec Z_1 := \vec 0^n$ (satisfying item 2 and item 4 of `defINJ`).
3. Set $w_1^{(2)} := 1$ and $w_r^{(2)} := 0$ for all unused inputs $r \in \{m+2, \dots, n-1\}$, leaving $w_2^{(2)}, \dots, w_{m+1}^{(2)}$ (i.e. $\vec P = \{p_{a,b}\}$) free.
   - For the **literal `main.tex` `defINJ` (`L1977–1986`)**, set $v_1 := 0$ and $v_i := 1$ for all $2 \le i \le n-1$. Since $w_1^{(1)} = 0 \neq 1 = w_1^{(2)}$, $v_1 = 0$ satisfies `itINJ5` ($\neg v_1 \lor \dots \lor \neg v_{n-1}$) and `itINJ3` for $i=1$; for every $i \ge 2$, $v_i = 1$ satisfies both `itINJ3` clauses $(v_i \lor w_i^{(1)} \lor w_i^{(2)})$ and $(v_i \lor \neg w_i^{(1)} \lor \neg w_i^{(2)})$.
   - For the **prose-aligned / bidirectional `defINJ`** ($\neg v_i \leftrightarrow (w_i^{(1)} \equiv w_i^{(2)})$ and $v_1 \lor \dots \lor v_{n-1}$), set $v_1 := 1$ and $v_r := 0$ for $r \ge m+2$ (and extend $\sigma$ below by $\sigma(v_i) := w_i^{(2)}$ for $2 \le i \le m+1$, under which $(\neg v_i \lor w_i^{(1)} \lor w_i^{(2)})$ and $(v_i \lor w_i^{(1)} \lor \neg w_i^{(2)})$ become the $O(1)$-step tautologies $(\neg w_i^{(2)} \lor w_i^{(2)})$ and $(w_i^{(2)} \lor \neg w_i^{(2)})$, while the other two `defINJ` clauses are satisfied by $\neg w_i^{(1)} = 1$).
4. In $\|C_n^{(1)}(\vec W_2)\|(z_n^{(1)})$, since $w_1^{(2)} = 1$ and $z_n^{(1)} = 0$, set $\bar{w}_1^{(2)} := 0$, satisfying all its `defEnc` clauses.
5. In $\|C_j^{(1)}(\vec W_2)\|(z_j^{(1)})$ for every $j \in \{1, \dots, n-1\}$: set $y_{\mathrm{out}, j} := 1$, $\neg y_{\mathrm{out}, j} := 0$, every internal $\land$-tree gate of $C_{\Phi, j}$ to $1$, and every top clause-gate $g_{P_a}^{(j)} := 1$ ($a \in [r'+1]$) and $g_{a,a',b}^{(j)} := 1$ ($1 \le a < a' \le r'+1,\, b \in [r']$).

Check all remaining clauses of $\neg\mathrm{INJ}_1|_\rho$:
- For every $j \in \{1, \dots, n-1\}$, $z_j^{(1)} = 0$ and $\neg y_{\mathrm{out}, j} = 0$ satisfy all 4 `defEnc` clauses of $z_j^{(1)} = w_j^{(2)} \land \neg y_{\mathrm{out}, j}$.
- Every internal $\land$-tree gate of $C_{\Phi, j}$ has inputs $1, 1$ and output $1$, so all its `defEnc` clauses are satisfied.
- The only surviving non-tautological clauses in $\neg\mathrm{INJ}_1|_\rho$ are, for each $j \in \{1, \dots, n-1\}$:
  1. the `defEnc` clauses for $\bar{p}_{a,b}^{(j)} := \neg p_{a,b}$: $(p_{a,b} \lor \bar{p}_{a,b}^{(j)})$ and $(\neg p_{a,b} \lor \neg \bar{p}_{a,b}^{(j)})$;
  2. from each hole clause-gate $g_{a,a',b}^{(j)} = 1$, the single clause $(\bar{p}_{a,b}^{(j)} \lor \bar{p}_{a',b}^{(j)})$;
  3. from each pigeon tree root $g_{P_a}^{(j)} = 1$, the single clause $(g_{a, S_{\mathrm{left}}}^{(j)} \lor g_{a, S_{\mathrm{right}}}^{(j)})$ (where $[r'] = S_{\mathrm{left}} \sqcup S_{\mathrm{right}}$);
  4. for each non-root internal $\lor$-gate $g_{a, S_\alpha}^{(j)} = g_{a, S_\beta}^{(j)} \lor g_{a, S_\gamma}^{(j)}$ in $T_a^{(j)}$ ($|S_\alpha| \ge 2$, $S_\alpha \subsetneq [r']$, $S_\alpha = S_\beta \sqcup S_\gamma$), its 4 `defEnc` clauses.

Now view $\pi|_\rho$ as a depth-$d$ $\mathsf{AC}^0$-Frege refutation (with $d = 1$ when $\pi$ is a Resolution refutation) in the standard unbounded-fan-in De Morgan Frege basis $\{\bigvee, \bigwedge\}$ over literals $\{p, \neg p\}$, and apply the formula substitution $\sigma$ mapping:
- $\sigma(\bar{p}_{a,b}^{(j)}) := \neg p_{a,b}$ (depth $0$, a literal), and
- $\sigma(g_{a, S_\alpha}^{(j)}) := \bigvee_{b \in S_\alpha} p_{a,b}$ (depth $1$, an unbounded-fan-in disjunction of $|S_\alpha| < r'$ literals; with $\sigma(\neg g_{a, S_\alpha}^{(j)}) := \bigwedge_{b \in S_\alpha} \neg p_{a,b}$ in De Morgan normal form).

Because every formula substituted for a variable has depth at most $1$ (or at most $2$ in bases where $\neg$ is a separate connective rather than pushed to literals), $\sigma(\pi|_\rho)$ is a valid Frege derivation of $\bot$ from the $\sigma$-substituted leaves of $\neg\mathrm{INJ}_1|_\rho$, having constant depth at most $d + 1$ (resp. $d + 2$ if $\neg$ counts as a gate layer) and symbol size at most $|\pi| \cdot \mathrm{poly}(n)$ (since each substituted formula has size $< r' < n$). It remains to derive each $\sigma$-substituted leaf of $\neg\mathrm{INJ}_1|_\rho$ from $\mathrm{PHP}_{r'}$ in constant depth ($\le 2$) and $\mathrm{poly}(n)$ size:
1. **$\bar{p}_{a,b}^{(j)}$ clauses:** $(p_{a,b} \lor \neg p_{a,b})$ and $(\neg p_{a,b} \lor p_{a,b})$ are $O(1)$-step tautologies.
2. **Hole leaves:** $\sigma(\bar{p}_{a,b}^{(j)} \lor \bar{p}_{a',b}^{(j)}) = (\neg p_{a,b} \lor \neg p_{a',b}) = H_{a,a',b} \in \mathrm{PHP}_{r'}$.
3. **Pigeon root leaves:** $\sigma(g_{a, S_{\mathrm{left}}}^{(j)} \lor g_{a, S_{\mathrm{right}}}^{(j)}) = \bigl(\bigvee_{b \in S_{\mathrm{left}}} p_{a,b}\bigr) \lor \bigl(\bigvee_{b \in S_{\mathrm{right}}} p_{a,b}\bigr)$ follows from the pigeon axiom $P_a = \bigvee_{b=1}^{r'} p_{a,b} \in \mathrm{PHP}_{r'}$ in $O(r')$ depth-$2$ Frege steps (associativity/merging of $\bigvee$, or explicitly by deriving $p_{a,b} \to \bigvee_{c \in S_{\mathrm{left}}} p_{a,c} \lor \bigvee_{c \in S_{\mathrm{right}}} p_{a,c}$ for each $b \in [r']$ and eliminating $\bigvee_{b=1}^{r'} p_{a,b}$).
4. **Internal $\lor$-gate `defEnc` leaves:** For each internal node $S_\alpha = S_\beta \sqcup S_\gamma$, write $A := \bigvee_{b \in S_\beta} p_{a,b}$, $B := \bigvee_{b \in S_\gamma} p_{a,b}$, $C := \bigvee_{b \in S_\alpha} p_{a,b}$ (depth-$1$ disjunctions of literals, $|S_\alpha| < r'$). Their 4 `defEnc` clauses under $\sigma$ (with $\neg(\bigvee_{b\in S} p_{a,b}) \equiv \bigwedge_{b\in S} \neg p_{a,b}$) are:
   - $A \lor B \lor \bigwedge_{b\in S_\alpha} \neg p_{a,b}$: for each $b \in S_\alpha$, weakening $p_{a,b} \lor \neg p_{a,b}$ gives $A \lor B \lor \neg p_{a,b}$; applying $\bigwedge$-introduction across $b \in S_\alpha$ derives $A \lor B \lor \bigwedge_{b\in S_\alpha} \neg p_{a,b}$ in $O(r')$ depth-$2$ steps.
   - $\bigl(\bigwedge_{b\in S_\beta} \neg p_{a,b}\bigr) \lor B \lor C$, $\bigl(\bigwedge_{b\in S_\beta} \neg p_{a,b}\bigr) \lor \bigl(\bigwedge_{b\in S_\gamma} \neg p_{a,b}\bigr) \lor C$, and $A \lor \bigl(\bigwedge_{b\in S_\gamma} \neg p_{a,b}\bigr) \lor C$: for each $b \in S_\alpha$, weakening $p_{a,b} \lor \neg p_{a,b}$ yields $\neg p_{a,b} \lor C$; applying $\bigwedge$-introduction over $b \in S_\beta$ (resp. $b \in S_\gamma$) yields $\bigl(\bigwedge_{b\in S_\beta} \neg p_{a,b}\bigr) \lor C$ (resp. $\bigl(\bigwedge_{b\in S_\gamma} \neg p_{a,b}\bigr) \lor C$), and weakening with $B$ (or $\bigwedge_{b\in S_\gamma} \neg p_{a,b}$, resp. $A$) derives all three remaining clauses in $O(r')$ depth-$2$ steps.

Summing over all $j \in [n-1]$ and all internal pigeon-tree nodes ($O(n^2)$ leaves total), appending these tautology and axiom-flattening derivations yields a valid depth-$(d+O(1))$ $\mathsf{AC}^0$-Frege refutation of $\mathrm{PHP}_{r'}$ of size at most $|\pi| \cdot \mathrm{poly}(n) + O(n^{2.5})$ (and specifically of constant depth $d' \le 3$ when $\pi$ is a Resolution refutation). By Pitassi–Beame–Impagliazzo (1993) and Krajíček–Pudlák–Woods (1995), any depth-$d'$ Frege refutation of $\mathrm{PHP}_{r'}$ has size $2^{\Omega((r')^{\epsilon_{d'}})} = 2^{\Omega(n^{\epsilon_{d'}/2})}$. Hence $|\pi| \ge 2^{\Omega(n^{\epsilon'_d})}$ (with $\epsilon' = \epsilon_3/2 > 0$ for Resolution). $\square$

### Conclusion
By Lemmas 1–4, adding $\mathrm{RST} = \bigvee_{k=1}^t (C^{(k)}(\vec W_k) \equiv X)$ to Resolution (or any fixed-depth $\mathsf{AC}^0$-Frege system) yields a super-polynomial — in fact sub-exponential $O(n)$ vs $2^{\Omega(n^{\epsilon'_d})}$ — speed-up on $K_n(X)$, while proving injectivity of $C^{(1)}$ requires $2^{\Omega(n^{\epsilon'_d})}$ size in Resolution (and in depth-$d$ $\mathsf{AC}^0$-Frege). This settles the §5 open question of Dershowitz–Tzameret affirmatively. $\blacksquare$
