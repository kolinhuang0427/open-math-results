# Proof: Exact Double-Negation Avoidance in Condensed-Detachment Proofs from L1–L3

## Theorem

Let L be Łukasiewicz's three-axiom system for two-valued sentential calculus over $\{i, n\}$:
- $\mathrm{L1} = i(i(x, y), i(i(y, z), i(x, z)))$,
- $\mathrm{L2} = i(i(n(x), x), x)$,
- $\mathrm{L3} = i(x, i(n(x), y))$,

with condensed detachment $D$ as the sole inference rule (renaming variables of premisses apart, computing the most general unifier $\sigma$ of $p$ and $r$ for major premiss $i(p, q)$ and minor premiss $r$, and deducing $q\sigma$).

Let $\mathcal{B}$ be any finite set of theorems (classical tautologies) of L. Then there exists a condensed-detachment proof of $\mathcal{B}$ from L1–L3 **such that no deduced step exhibits double negation (contains a subformula of the form $n(n(t))$) except the exact syntactic formulas belonging to $\mathcal{B}$**.

*(More generally, by the corollary at `cs/0301026` `L1010–1016`, the same statement holds with any set $T$ of axioms for two-valued sentential calculus from which L1–L3 have double-negation-free condensed-detachment proofs.)*

---

## Proof

Call a formula *$nn$-free* if it contains no subformula of the form $n(n(t))$.

### Step 1: Double-negation-free conjunction encoding

For any sequence of formulas $X_1, \dots, X_m$ ($m \ge 1$), define $\mathrm{AND}(X_1, \dots, X_m)$ recursively by:
- $\mathrm{AND}(X_1) := X_1$,
- $\mathrm{AND}(X_1, X_2, \dots, X_m) := n\bigl(i\bigl(\mathrm{AND}(X_2, \dots, X_m),\; n(X_1)\bigr)\bigr)$ for $m \ge 2$.

**Claim 1.** For every $m \ge 1$ and any formulas $X_1, \dots, X_m$:
1. *(Classical semantics)* Under every truth assignment $\nu$, $\nu(\mathrm{AND}(X_1, \dots, X_m)) = \mathrm{True}$ iff $\nu(X_k) = \mathrm{True}$ for all $k \in \{1, \dots, m\}$.
2. *($nn$-freeness)* If every $X_k$ is $nn$-free and has outermost connective $i$, then $\mathrm{AND}(X_1, \dots, X_m)$ is $nn$-free and has outermost connective in $\{i, n\}$ with any outermost $n$ applied directly to an $i$-formula.

*Proof.* By induction on $m$. Base $m = 1$ is immediate. For $m \ge 2$, let $R := \mathrm{AND}(X_2, \dots, X_m)$.
1. $\nu(n(i(R, n(X_1)))) = \neg(\nu(R) \to \neg\nu(X_1)) = \nu(R) \land \nu(X_1)$, which by the induction hypothesis equals $\bigwedge_{k=1}^m \nu(X_k)$.
2. By the induction hypothesis, $R$ is $nn$-free. Since $X_1$ is $nn$-free and starts with $i$ (not $n$), $n(X_1)$ is $nn$-free. Hence $i(R, n(X_1))$ is $nn$-free and starts with $i$ (not $n$), so $n(i(R, n(X_1)))$ is $nn$-free and has outermost $n$ applied to an $i$-formula. $\square$

---

### Step 2: Double-negation-free premisses $(P_B, Q_B)$ with $D(P_B, Q_B) = B$

Fix any single theorem $B \in \mathcal{B}$. If $B$ is already $nn$-free, then by the theorem of Beeson–Veroff–Wos (`cs/0301026`, `L935–937`: *Łukasiewicz's system L1–L3 admits strong double-negation elimination*, definition `L655–660`), $B$ has an $nn$-free condensed-detachment proof from L1–L3 (taking $B^* = B$).

Now suppose $B$ exhibits double negation. We recursively define a bottom-up procedure `strip_nn` that eliminates all double negations from $B$ while recording a strictly ordered list `eqs` of defining equations:
- Maintain a counter $j$, initially $0$, and a list `eqs`, initially empty, using fresh variables $y_1, z_1, y_2, z_2, \dots$ disjoint from $\mathrm{vars}(B)$.
- `strip_nn(v) := v` for any variable $v$.
- `strip_nn(i(t1, t2)) := i(strip_nn(t1), strip_nn(t2))`.
- `strip_nn(n(t))`: compute $u := \mathrm{strip\_nn}(t)$.
  - If $u$ does not start with $n$: return $n(u)$.
  - If $u = n(s)$ (for some formula $s$): increment $j \leftarrow j + 1$, append $(z_j, n(s))$ and then $(y_j, n(z_j))$ to `eqs`, and return $y_j$.

Let $B_0 := \mathrm{strip\_nn}(B)$, and write `eqs` $= \bigl((v_1, r_1), \dots, (v_{2\ell}, r_{2\ell})\bigr)$ where $\ell \ge 1$ (since $B$ contains at least one double negation).

**Claim 2 (Structural invariants of `strip_nn`).**
1. $B_0$ is $nn$-free.
2. For every $a \in \{1, \dots, 2\ell\}$, the formula $r_a$ is $nn$-free.
3. For every $a \in \{1, \dots, 2\ell\}$, every variable occurring in $r_a$ lies in $\mathrm{vars}(B) \cup \{v_1, \dots, v_{a-1}\}$ (strict triangularity), and the variables $v_1, \dots, v_{2\ell}$ are pairwise distinct and disjoint from $\mathrm{vars}(B)$.
4. Let $\tau$ be the unique substitution fixing $\mathrm{vars}(B)$ and defined sequentially for $a = 1, \dots, 2\ell$ by $\tau(v_a) := r_a\tau$. Then for every recursive call `strip_nn(t)`, we have $(\mathrm{strip\_nn}(t))\tau = t$. In particular, $B_0\tau = B$.
5. Under every truth assignment $\nu$ to $\mathrm{vars}(B) \cup \{v_1, \dots, v_{2\ell}\}$, if $\nu(v_a) = \nu(r_a)$ for all $a \in \{1, \dots, 2\ell\}$, then $\nu(\mathrm{strip\_nn}(t)) = \nu(t)$ for every recursive call; in particular, $\nu(B_0) = \nu(B)$.

*Proof.* By structural induction on $t$.
- Variables and $i(t_1, t_2)$ are immediate.
- For $t = n(t')$, let $u = \mathrm{strip\_nn}(t')$. By IH, $u$ is $nn$-free, $u\tau = t'$, and under $\nu(v_a) = \nu(r_a)$ we have $\nu(u) = \nu(t')$.
  - If $u$ does not start with $n$, then $n(u)$ is $nn$-free, $(n(u))\tau = n(u\tau) = n(t') = t$, and $\nu(n(u)) = \nu(n(t')) = \nu(t)$.
  - If $u = n(s)$: since $u$ is $nn$-free, $s$ is $nn$-free **and does not start with $n$** (otherwise $u = n(n(\cdots))$ would contain a double negation). Hence $n(s)$ is $nn$-free; and since $z_j$ is a variable, $n(z_j)$ is $nn$-free. This proves (1) and (2). All variables of $s$ are in $\mathrm{vars}(B)$ or were created in earlier calls (hence in $\{v_1, \dots, v_{2j-2}\}$), and $z_j$ is at index $2j-1$ while $y_j$ is at index $2j$, proving (3). For (4): $\tau(z_j) = n(s\tau)$ and $\tau(y_j) = n(\tau(z_j)) = n(n(s\tau)) = n(u\tau) = n(t') = t$. For (5): $\nu(y_j) = \nu(n(z_j)) = \nu(n(n(s))) = \nu(n(u)) = \nu(n(t')) = \nu(t)$. $\square$

Now set $m := 4\ell$, pick $m$ pairwise distinct fresh variables $w_1, \dots, w_m$ disjoint from $\mathrm{vars}(B) \cup \{v_1, \dots, v_{2\ell}\}$, and define:
$$X_{2a - 1} := i(v_a, r_a), \qquad X_{2a} := i(r_a, v_a) \qquad (a = 1, \dots, 2\ell),$$
$$A_B := \mathrm{AND}(X_1, \dots, X_m), \qquad P_B := i(A_B, B_0), \qquad Q_B := \mathrm{AND}\bigl(i(w_1, w_1), \dots, i(w_m, w_m)\bigr).$$

**Claim 3 (Properties of $P_B$ and $Q_B$).**
1. Both $P_B$ and $Q_B$ are $nn$-free.
2. Both $P_B$ and $Q_B$ are classical tautologies (hence theorems of L1–L3).
3. $\mathrm{vars}(P_B) \cap \mathrm{vars}(Q_B) = \emptyset$.
4. The most general unifier $\sigma$ of $A_B$ and $Q_B$ exists and satisfies $B_0\sigma = B$ (literal syntactic equality, with no variable renaming needed). Hence $D(P_B, Q_B) = B$.

*Proof.*
1. Every $X_k$ starts with $i$ and is $nn$-free by Claim 2(2). Every $i(w_k, w_k)$ starts with $i$ and is $nn$-free. By Claim 1(2), $A_B$ and $Q_B$ are $nn$-free; since $B_0$ is $nn$-free by Claim 2(1), $P_B = i(A_B, B_0)$ is $nn$-free.
2. For $Q_B$: every $i(w_k, w_k)$ is a classical tautology, so $Q_B$ is a tautology by Claim 1(1). For $P_B$: let $\nu$ be any truth assignment. If $\nu(A_B) = \mathrm{False}$, then $\nu(P_B) = \mathrm{True}$. If $\nu(A_B) = \mathrm{True}$, then by Claim 1(1), $\nu(i(v_a, r_a)) = \nu(i(r_a, v_a)) = \mathrm{True}$, hence $\nu(v_a) = \nu(r_a)$ for every $a \in \{1, \dots, 2\ell\}$. By Claim 2(5), $\nu(B_0) = \nu(B) = \mathrm{True}$ (as $B$ is a classical tautology), so $\nu(P_B) = \mathrm{True}$.
3. Immediate since $w_1, \dots, w_m$ are fresh and disjoint from $\mathrm{vars}(P_B) = \mathrm{vars}(B) \cup \{v_1, \dots, v_{2\ell}\}$.
4. Because $A_B$ and $Q_B$ are both built by $\mathrm{AND}$ over sequences of length $m$ with identical tree skeleton $n(i(\cdots, n(\cdots)))$, unifying $A_B$ with $Q_B$ decomposes uniquely into simultaneously unifying $X_k$ with $i(w_k, w_k)$ for $k = 1, \dots, m$. Notice that the variables $w_1, \dots, w_m$ are pairwise distinct and appear nowhere else. Define the substitution $\sigma^*$ extending $\tau$ (from Claim 2(4)) to $\{w_1, \dots, w_m\}$ by $\sigma^*(w_{2a-1}) := \sigma^*(w_{2a}) := v_a\tau = r_a\tau$.
   - *$\sigma^*$ is a unifier of $A_B$ and $Q_B$:* for every $a \in \{1, \dots, 2\ell\}$, $X_{2a-1}\sigma^* = i(v_a\tau, r_a\tau) = i(r_a\tau, r_a\tau) = i(w_{2a-1}, w_{2a-1})\sigma^*$, and similarly $X_{2a}\sigma^* = i(r_a\tau, v_a\tau) = i(w_{2a}, w_{2a})\sigma^*$.
   - *$\sigma^*$ is a most general unifier:* let $\rho$ be any unifier of $A_B$ and $Q_B$. Then for every $a$, $i(v_a\rho, r_a\rho) = i(w_{2a-1}\rho, w_{2a-1}\rho)$, which forces $v_a\rho = r_a\rho = w_{2a-1}\rho$ (and similarly $w_{2a}\rho = r_a\rho$). Define $\eta$ on all variables by $\eta(x) := x\rho$ for $x \in \mathrm{vars}(B)$, and $\eta(u) := u$ (arbitrary) elsewhere. By induction on $a = 1, \dots, 2\ell$ using Claim 2(3), we have $v_a(\tau\eta) = (r_a\tau)\eta = r_a(\tau\eta) = r_a\rho = v_a\rho$, so $(v_a\sigma^*)\eta = v_a\rho$ and $(w_k\sigma^*)\eta = w_k\rho$ for all $k$, and $(x\sigma^*)\eta = x\eta = x\rho$ for all $x \in \mathrm{vars}(B)$. Thus $\rho = \sigma^*\eta$.
   - Since any two MGUs differ only by a bijective variable renaming, choosing $\sigma = \sigma^*$ directly gives $B_0\sigma^* = B_0\tau = B$ by Claim 2(4). $\square$

*(Remark on exactness of the MGU: notice $\sigma^*$ does not even alter variable names in $\mathrm{vars}(B)$, so if one applies condensed detachment without renaming $\mathrm{vars}(B)$ — which is valid since $\mathrm{vars}(P_B) \cap \mathrm{vars}(Q_B) = \emptyset$ — the deduced formula is literally $B$, not merely an alphabetic variant of $B$.)*

---

### Step 3: Assembling the proof of $\mathcal{B}$

For each theorem $B \in \mathcal{B}$:
- If $B$ is $nn$-free, take an $nn$-free condensed-detachment proof $\pi_B$ of $B$ from L1–L3 (guaranteed by `cs/0301026`, `L935–937`, with $B^* = B$).
- If $B$ exhibits double negation, form $P_B, Q_B$ from Step 2. By Claim 3(1)–(2) and `cs/0301026`, `L935–937` (with $B^* = P_B$ and $B^* = Q_B$), there exist $nn$-free condensed-detachment proofs $\pi_{P_B}$ of $P_B$ and $\pi_{Q_B}$ of $Q_B$ from L1–L3. Form $\pi_B$ by concatenating $\pi_{P_B}$, $\pi_{Q_B}$, and the single condensed-detachment step $D(P_B, Q_B) = B$. (Every deduced step in $\pi_B$ other than the final step $B$ belongs to $\pi_{P_B}$ or $\pi_{Q_B}$ and is therefore $nn$-free.)

Concatenating $\pi_B$ for all $B \in \mathcal{B}$ produces a valid condensed-detachment proof of $\mathcal{B}$ from L1–L3 (since L1–L3 themselves are $nn$-free, no axiom or intermediate deduced step exhibits double negation) whose **only** deduced steps exhibiting double negation are the formulas of $\mathcal{B}$ that exhibit double negation. $\square$

---

## Remarks

1. **Why the paper means condensed detachment, not raw modus ponens:** In raw modus ponens (counting instantiated major premisses $i(A, B)\sigma$ as deduced steps), no proof of $B = i(n(n(x)), x)$ from L1–L3 can avoid exhibiting double negation before $B$, because $B$ is not a substitution instance of L1, L2, or L3 (L1 and L2 have antecedent $i(\cdots)$, L3 has consequent $i(\cdots)$), so its final modus ponens step must take a premise $i(A, i(n(n(x)), x))$ that already contains $n(n(x))$ and differs from $B$. Indeed, `cs/0301026` explicitly restricts proofs to condensed detachment (`L57–59`, `L70`, `L242`) and cites the Frege derivation (`L740`) whose only doubly negated deduced steps are $i(n(n(x)), x)$ and $i(x, n(n(x)))$.
2. **Even shorter proof for `i(n(n(x)), x)` itself:** For $B = i(n(n(x)), x)$, a 2-conjunct version suffices:
   $P = i(n(i(i(y, n(z)), n(i(n(x), z)))), i(y, x))$ and $Q = n(i(i(w_1, w_1), n(i(w_2, w_2))))$, both $nn$-free classical tautologies with $D(P, Q) = i(n(n(x)), x)$.
3. **Reliance on `cs/0301026`:** Step 3 invokes Beeson–Veroff–Wos's own theorem (`cs/0301026`, `L935–937`) that L1–L3 admits strong double-negation elimination, together with classical completeness of L1–L3 (so every $nn$-free classical tautology $A$ has an $nn$-free condensed-detachment proof from L1–L3). Note that `verify.py` also independently verifies the OTTER $nn$-free condensed-detachment proofs of D1, L4, L5, $K = i(x, i(y, x))$, and $C = i(i(x, i(y, z)), i(y, i(x, z)))$ from L1–L3 given in `cs/0301026` (`L779–982`, fixing the missing closing parenthesis on `L980`).
4. **Generalization to other axiom systems:** For any axiom system $T$ for two-valued sentential calculus admitting $nn$-free condensed-detachment proofs of L1–L3 (or any system $T$ admitting strong double-negation elimination and proving all classical tautologies), the exact same Step 3 gives the same conclusion for $T$. (If $T$ itself contains a doubly negated axiom, that axiom is still not a deduced step, matching `L68`.)
