# Proof: The $3n - 2$ Subword-Convexity Witness Bound Is Never Achievable

**Target:** `brzozowski-0808.1928-subword-convex-witness`  
**Primary source:** Janusz Brzozowski, Jeffrey Shallit, and Zhi Xu, *"Decision Problems For Convex Languages"*, `arXiv:0808.1928v2` (v1: 14 Aug 2008; v2: 12 Dec 2008; *LATA 2009*, LNCS 5457, `doi:10.1007/978-3-642-00982-2_21`; *Information and Computation* **209**(3):353–367, 2011, `doi:10.1016/j.ic.2010.11.009`), §3.3.3 Corollary `\ref{subwordcontcor}` (L1264–1274) and §6 Conclusions (L1479–1482, Table 1).  
**Answer:** **NO** — for every integer $n \ge 2$ and every alphabet $\Sigma$, the $3n - 2$ upper bound is neither best possible nor achievable.

---

## Theorem

Let $M = (Q, \Sigma, \delta, q_0, F)$ be a complete deterministic finite automaton (DFA) with $|Q| = n \ge 2$ states, and let $L = L(M) \subseteq \Sigma^*$. If $L$ is not subword-convex, then there exists a witness $(u, v, w) \in \Sigma^* \times \Sigma^* \times \Sigma^*$ (meaning $u \unlhd v \unlhd w$, $u, w \in L$, and $v \notin L$) satisfying
$$|w| \le \max(2n - 1,\, 3n - 4) = \begin{cases} 3 & \text{if } n = 2, \\ 3n - 4 & \text{if } n \ge 3. \end{cases}$$
In particular, $|w| \le 3n - 3 < 3n - 2$ for every $n \ge 2$ (and for $n = 2, 3$ the upper bound matches the unary lower bound $2n - 1$ exactly: $3$ and $5$).

---

## Notation

For a word $w = a_1 \cdots a_m \in \Sigma^*$ and integers $1 \le i \le j \le m$, let $w[i, j] := a_i \cdots a_j$; if $i > j$, let $w[i, j] := \epsilon$ (the empty word). The relation $\unlhd$ denotes the (scattered) subword relation, and $\delta$ is extended to $Q \times \Sigma^*$ in the standard way ($\delta(q, \epsilon) = q$ and $\delta(q, xa) = \delta(\delta(q, x), a)$).

---

## Lemma 1 (Self-contained proof of Brzozowski–Shallit–Xu Lemma `\ref{Lsubwordclosed}`)

Let $M = (Q, \Sigma, \delta, q_0, F)$ be a complete DFA with $|Q| = n \ge 2$ states, and let $L = L(M)$. If $(v_0, w_0) \in \Sigma^* \times \Sigma^*$ satisfies $v_0 \unlhd w_0$, $w_0 \in L$, and $v_0 \notin L$, then there exist $v', w' \in \Sigma^*$ such that $v' \unlhd w' \unlhd w_0$, $w' \in L$, $v' \notin L$, and $|w'| \le n$.

**Proof.** Among all pairs $(v', w')$ satisfying $v' \unlhd w' \unlhd w_0$, $w' \in L$, and $v' \notin L$, choose one minimizing $|w'|$, and subject to that minimizing $|v'|$. Suppose for contradiction that $|w'| \ge n + 1$.

Consider the state sequence $(\delta(q_0, w'[1, 0]), \delta(q_0, w'[1, 1]), \dots, \delta(q_0, w'[1, |w'|]))$. Since $|w'| \ge n + 1 > |Q|$, some state repeats. Let $j \in \{1, \dots, |w'|\}$ be the smallest index such that $\delta(q_0, w'[1, j])$ appears earlier in the sequence, and let $i \in \{0, \dots, j - 1\}$ be the unique index with $\delta(q_0, w'[1, i]) = \delta(q_0, w'[1, j])$. Note that the $j$ states $\delta(q_0, w'[1, 0]), \dots, \delta(q_0, w'[1, j - 1])$ are pairwise distinct, so $j \le n$. Write $w' = xyz$ where $x := w'[1, i]$, $y := w'[i+1, j]$, and $z := w'[j+1, |w'|]$. Then:
- $|xy| = j \le n$, $|y| = j - i \ge 1$, $|z| = |w'| - j \ge 1$, and $\delta(q_0, x) = \delta(q_0, xy)$.

We establish three closure properties:
1. For every $z' \unlhd z$, we have $xyz' \in L$. Indeed, if $xyz' \notin L$, then since $\delta(q_0, x) = \delta(q_0, xy)$ we have $\delta(q_0, xz') = \delta(q_0, xyz') \notin F$ (so $xz' \notin L$) and $\delta(q_0, xz) = \delta(q_0, xyz) \in F$ (so $xz \in L$). Then $(xz', xz)$ satisfies $xz' \unlhd xz \unlhd w' \unlhd w_0$ and $|xz| = |w'| - |y| < |w'|$, contradicting minimality of $|w'|$.
2. Fix an embedding of $v'$ as a subword of $w' = xyz$, inducing a factorization $v' = v_x v_y v_z$ with $v_x \unlhd x$, $v_y \unlhd y$, and $v_z \unlhd z$. If $v_z \neq z$, then by (1) we have $xyv_z \in L$, and $(v', xyv_z)$ satisfies $v' \unlhd xyv_z \unlhd w' \unlhd w_0$ and $|xyv_z| < |xyz| = |w'|$, contradicting minimality of $|w'|$. Hence $v_z = z$, so $v' = v_x v_y z$.
3. Taking $z' = \epsilon$ in (1) gives $xy \in L$. For every $y' \unlhd y$, we have $xy' \in L$ (otherwise $(xy', xy)$ satisfies $xy' \unlhd xy \unlhd w' \unlhd w_0$ and $|xy| = j < |w'|$, a contradiction). Taking $y' = \epsilon$ gives $x \in L$. For every $x' \unlhd x$, we have $x' \in L$ (otherwise $(x', x)$ satisfies $x' \unlhd x \unlhd w' \unlhd w_0$ and $|x| < |w'|$, a contradiction).

Now define two tuples of states:
$$S := \bigl(\delta(q_0, w'[1, 0]),\, \dots,\, \delta(q_0, w'[1, j - 1])\bigr),$$
$$S' := \bigl(\delta(q_0, v_x v_y z[1, 1]),\, \dots,\, \delta(q_0, v_x v_y z[1, |z| - 1])\bigr)$$
(with $S'$ empty if $|z| = 1$).
- **All states in $S$ are pairwise distinct and in $F$:** distinctness holds by choice of $j$. For $0 \le t \le i$, $w'[1, t] \unlhd x$, so $w'[1, t] \in L$ by (3); for $i < t \le j - 1$, $w'[1, t] = x y[1, t - i]$ with $y[1, t - i] \unlhd y$, so $w'[1, t] \in L$ by (3). Thus $S$ consists of $|xy| = j$ distinct accepting states.
- **All states in $S'$ are pairwise distinct and in $F$:** for each $1 \le k \le |z| - 1$, we have $xyz[1, k] \in L$ by (1), so if $\delta(q_0, v_x v_y z[1, k]) \notin F$, then $(v_x v_y z[1, k], xyz[1, k])$ satisfies $v_x v_y z[1, k] \unlhd xyz[1, k] \unlhd w' \unlhd w_0$ and $|xyz[1, k]| < |w'|$, contradicting minimality of $|w'|$. If $\delta(q_0, v_x v_y z[1, k_1]) = \delta(q_0, v_x v_y z[1, k_2])$ for some $1 \le k_1 < k_2 \le |z| - 1$, then $v'' := v_x v_y z[1, k_1] z[k_2 + 1, |z|]$ ends in the same state as $v' = v_x v_y z$ (so $v'' \notin L$) and satisfies $v'' \unlhd v' \unlhd w' \unlhd w_0$ with $|v''| < |v'|$, contradicting minimality of $|v'|$. Thus $S'$ consists of $|z| - 1$ distinct accepting states.
- **$S$ and $S'$ are disjoint:** suppose $\delta(q_0, w'[1, t]) = \delta(q_0, v_x v_y z[1, k])$ for some $0 \le t \le j - 1$ and $1 \le k \le |z| - 1$. Set $v'' := w'[1, t] z[k + 1, |z|]$. Then $\delta(q_0, v'') = \delta(q_0, v_x v_y z[1, k] z[k + 1, |z|]) = \delta(q_0, v') \notin F$, so $v'' \notin L$.
  - If $0 \le t \le i$, then $w'[1, t] = x[1, t] \unlhd x$, so $v'' \unlhd xz \unlhd w' \unlhd w_0$. Since $\delta(q_0, xz) = \delta(q_0, xyz) \in F$, we have $xz \in L$, and $|xz| = |w'| - |y| < |w'|$, contradicting minimality of $|w'|$.
  - If $i < t \le j - 1$, then $w'[1, t] \unlhd w'[1, j] = xy$, so $v'' \unlhd xy z[k + 1, |z|] \unlhd w' \unlhd w_0$. Since $z[k + 1, |z|] \unlhd z$, property (1) gives $xy z[k + 1, |z|] \in L$, and $|xy z[k + 1, |z|]| = |xy| + |z| - k < |w'|$ (as $k \ge 1$), contradicting minimality of $|w'|$.

Therefore $F$ contains at least $|S| + |S'| = |xy| + (|z| - 1) = |w'| - 1$ distinct states. Since $v' \notin L$, we also have $|Q \setminus F| \ge 1$. Hence $n = |F| + |Q \setminus F| \ge |w'|$, contradicting $|w'| \ge n + 1$. $\square$

---

## Proof of the Theorem

Let $M = (Q, \Sigma, \delta, q_0, F)$ be a complete DFA with $|Q| = n \ge 2$ states such that $L = L(M)$ is not subword-convex.

Choose a witness $(u_0, v_0, w)$ for the non-subword-convexity of $L$ ($u_0 \unlhd v_0 \unlhd w$, $u_0, w \in L$, $v_0 \notin L$) such that $|w|$ is **globally minimal** among all witnesses for $L$.

Consider the complement DFA $\overline{M} := (Q, \Sigma, \delta, q_0, Q \setminus F)$, which is a complete $n$-state DFA accepting $\overline{L} = \Sigma^* \setminus L$. Since $u_0 \unlhd v_0$, $v_0 \in \overline{L}$, and $u_0 \notin \overline{L}$, applying Lemma 1 to $\overline{M}$ and $(u_0, v_0)$ yields words $u, v \in \Sigma^*$ such that
$$u \unlhd v \unlhd v_0, \qquad v \in \overline{L}\text{ (i.e., } v \notin L\text{)}, \qquad u \notin \overline{L}\text{ (i.e., } u \in L\text{)}, \qquad |v| \le n.$$
By transitivity of $\unlhd$, we have $u \unlhd v \unlhd w$, so $(u, v, w)$ is a witness for $L$ with $|v| \le n$ and $|w|$ still globally minimal among all witnesses for $L$.

Partition $Q = Q' \sqcup D$, where
$$D := \{q \in Q : \forall t \in \Sigma^*,\, \delta(q, t) \notin F\}, \qquad Q' := Q \setminus D.$$
Notice that $D$ is closed under all transitions: if $q \in D$ and $a \in \Sigma$, then $\delta(q, a) \in D$.

Let $r := \delta(q_0, v) \in Q \setminus F$. There are two cases.

### Case 1: $r \in Q'$ ($F$ is reachable from $r$).

By definition of $Q'$, there exists a word $t \in \Sigma^*$ such that $\delta(r, t) \in F$. Choose $t$ of minimum length. Then all $|t| + 1$ states visited along the run of $t$ from $r$ are pairwise distinct (otherwise removing a cycle gives a strictly shorter word reaching $F$ from $r$). Hence $|t| + 1 \le |Q| = n$, so $|t| \le n - 1$.

Define $w^* := vt$. Then:
- $u \unlhd v \unlhd vt = w^*$,
- $u \in L$ and $v \notin L$,
- $\delta(q_0, w^*) = \delta(\delta(q_0, v), t) = \delta(r, t) \in F$, so $w^* \in L$.

Thus $(u, v, w^*)$ is a witness for $L$. By global minimality of $|w|$,
$$|w| \le |w^*| = |v| + |t| \le n + (n - 1) = 2n - 1.$$

### Case 2: $r \in D$ ($F$ is unreachable from $r$).

Then $D \neq \emptyset$, so $m := |Q'| = n - |D| \le n - 1$. Also $w \in L$ implies $\delta(q_0, w) \in F \subseteq Q'$; since $D$ is closed under all transitions, **every** state visited along the run of $w$ from $q_0$ lies in $Q'$ (in particular $q_0 \in Q'$ and $m \ge 1$).

Note that $m = 1$ is impossible: if $Q' = \{q_0\}$, then $\delta(q_0, w) \in F \subseteq Q'$ forces $q_0 \in F$, and every letter $a$ occurring in $w$ must satisfy $\delta(q_0, a) = q_0$ (otherwise the run of $w$ would enter $D$ and could never return to $Q'$). Then every subword of $w$—including $v$—would end in $q_0 \in F$, contradicting $v \notin L$. Hence $m \ge 2$ (and in particular $n = m + |D| \ge 3$, so Case 2 cannot occur when $n = 2$).

If $|w| \le 2m - 1$, then $|w| \le 2(n - 1) - 1 = 2n - 3 \le 3n - 4$ (as $n \ge 3$).

Assume now that $|w| \ge 2m$ (so $|w| \ge m + 1$). Because all states in the run of $w$ lie in $Q'$ and $|Q'| = m$, we factor $w$ as follows:

1. **First factor ($x_1 y_1$):** In the state sequence $(\delta(q_0, w[1, 0]), \dots, \delta(q_0, w[1, |w|]))$ in $Q'$, let $j_1 \in \{1, \dots, |w|\}$ be the smallest index whose state appeared earlier, and let $i_1 \in \{0, \dots, j_1 - 1\}$ satisfy $\delta(q_0, w[1, i_1]) = \delta(q_0, w[1, j_1])$. Set $x_1 := w[1, i_1]$, $y_1 := w[i_1 + 1, j_1]$, and $z_1 := w[j_1 + 1, |w|]$. Then $|x_1 y_1| = j_1 \le m \le n - 1$, $|y_1| \ge 1$, and $\delta(q_0, x_1) = \delta(q_0, x_1 y_1)$.

2. **Remaining factors ($x_2 y_2 \cdots x_k y_k z_k$):** Initialize $q_{\mathrm{cur}} := \delta(q_0, x_1 y_1) \in Q'$, $z := z_1$, and $\ell := 2$. While the state sequence $S(q_{\mathrm{cur}}, z) = (\delta(q_{\mathrm{cur}}, z[1, 0]), \dots, \delta(q_{\mathrm{cur}}, z[1, |z|]))$ contains a repeated state:
   - let $i \in \{0, \dots, |z| - 1\}$ be the **smallest** index such that $\delta(q_{\mathrm{cur}}, z[1, i])$ occurs again later in $S(q_{\mathrm{cur}}, z)$;
   - let $j \in \{i + 1, \dots, |z|\}$ be the **greatest** index such that $\delta(q_{\mathrm{cur}}, z[1, j]) = \delta(q_{\mathrm{cur}}, z[1, i])$;
   - set $x_\ell := z[1, i]$, $y_\ell := z[i + 1, j]$, $z := z[j + 1, |z|]$, $q_{\mathrm{cur}} := \delta(q_{\mathrm{cur}}, x_\ell y_\ell) = \delta(q_{\mathrm{cur}}, x_\ell)$, and increment $\ell$.

   Since $|y_\ell| = j - i \ge 1$ at each step, the loop terminates, producing a factorization
   $$w = x_1 y_1 x_2 y_2 \cdots x_k y_k z_k$$
   with $|y_\ell| \ge 1$ for all $1 \le \ell \le k$, and loop identities
   $$\delta(q_0, x_1) = \delta(q_0, x_1 y_1), \qquad \delta(q_0, x_1 y_1 \cdots x_\ell) = \delta(q_0, x_1 y_1 \cdots x_\ell y_\ell) \quad (2 \le \ell \le k).$$
   By induction on the number of iterations, all $|x_2 \cdots x_k z_k| + 1$ states of $S(\delta(q_0, x_1 y_1), x_2 \cdots x_k z_k)$ are pairwise distinct elements of $Q'$: at each step, the states on $x_\ell$ prior to $\delta(q_{\mathrm{cur}}, z[1, i])$ are pairwise distinct and absent from $z[i+1, |z|]$ (by minimality of $i$), while $\delta(q_{\mathrm{cur}}, z[1, i]) = \delta(q_{\mathrm{cur}}, z[1, j])$ is absent from the remaining suffix $z[j+1, |z|]$ (by maximality of $j$), and deleting the loop $y_\ell$ preserves all subsequent states. Therefore
   $$|x_2 \cdots x_k z_k| \le m - 1 \le n - 2.$$
   (In particular, $k \ge 2$: if $k = 1$, then $|w| = |x_1 y_1| + |z_1| \le m + (m - 1) = 2m - 1$, contradicting $|w| \ge 2m$.)

Because every $y_\ell$ ($1 \le \ell \le k$) induces a loop on the run of $w$, deleting any subset of $\{y_1, \dots, y_k\}$ leaves the final state equal to $\delta(q_0, w) \in F$. In particular:
$$x_1 x_2 \cdots x_k z_k \in L, \qquad x_1 x_2 y_2 \cdots x_k y_k z_k \in L.$$

Fix an embedding of $v$ as a subword of $w$, yielding a factorization
$$v = v_{x_1} v_{y_1} v_{x_2} v_{y_2} \cdots v_{x_k} v_{y_k} v_{z_k}$$
with $v_{x_\ell} \unlhd x_\ell$, $v_{y_\ell} \unlhd y_\ell$ ($1 \le \ell \le k$), and $v_{z_k} \unlhd z_k$.

- **Claim (a): $v_{y_1} \neq \epsilon$.** If $v_{y_1} = \epsilon$, then $v \unlhd x_1 x_2 y_2 \cdots x_k y_k z_k \in L$, so $(u, v, x_1 x_2 y_2 \cdots x_k y_k z_k)$ is a witness for $L$ whose third word has length $|w| - |y_1| < |w|$, contradicting global minimality of $|w|$.

- **Claim (b): $v_{y_\ell} = y_\ell$ for every $\ell \in \{2, \dots, k\}$.** Suppose for contradiction that $v_{y_\ell} \neq y_\ell$ for some $\ell \in \{2, \dots, k\}$, so $|v_{y_\ell}| < |y_\ell|$. Set
  $$w' := x_1 y_1 x_2 y_2 \cdots x_\ell v_{y_\ell} \cdots x_k y_k z_k, \qquad v' := x_1 x_2 y_2 \cdots x_\ell v_{y_\ell} \cdots x_k y_k z_k.$$
  Since $\delta(q_0, x_1) = \delta(q_0, x_1 y_1)$, we have $\delta(q_0, v') = \delta(q_0, w')$.
  - If $w' \in L$, then $(u, v, w')$ is a witness for $L$ (as $u \unlhd v \unlhd w'$) with $|w'| = |w| - (|y_\ell| - |v_{y_\ell}|) < |w|$, contradicting global minimality of $|w|$.
  - If $w' \notin L$, then $v' \notin L$. Setting $u' := x_1 x_2 \cdots x_k z_k \in L$ and $w'' := x_1 x_2 y_2 \cdots x_k y_k z_k \in L$, we have $u' \unlhd v' \unlhd w''$ (since $\epsilon \unlhd y_j$ for all $j \ge 2$ and $v_{y_\ell} \unlhd y_\ell$). Thus $(u', v', w'')$ is a witness for $L$ with $|w''| = |w| - |y_1| < |w|$, contradicting global minimality of $|w|$.

By Claims (a) and (b),
$$|y_2 \cdots y_k| = |v_{y_2} \cdots v_{y_k}| \le |v| - |v_{y_1}| \le |v| - 1 \le n - 1.$$
Summing the three bounds gives
$$|w| = |x_1 y_1| + |x_2 \cdots x_k z_k| + |y_2 \cdots y_k| \le (n - 1) + (n - 2) + (n - 1) = 3n - 4.$$

### Conclusion

Combining Cases 1 and 2, for every $n \ge 2$ and every alphabet $\Sigma$:
- for $n = 2$, Case 2 cannot occur, so $|w| \le 2(2) - 1 = 3 < 4 = 3(2) - 2$;
- for $n \ge 3$, $|w| \le \max(2n - 1, 3n - 4) = 3n - 4 < 3n - 2$.

In all cases $|w| \le 3n - 3 < 3n - 2$. Therefore the upper bound $3n - 2$ of Corollary `\ref{subwordcontcor}` is neither best possible nor achievable for any $n \ge 2$. (Moreover, for $n = 2$ and $n = 3$, this gives the exact tight bound $2n - 1$: $3$ and $5$, matching the unary witness $({\tt a}^{n-1}, {\tt a}^n, {\tt a}^{2n-1})$ for ${\tt a}^{n-1}({\tt a}^n)^*$.) $\square$

---

## Remarks (What Is Not Established)

1. For $n \ge 4$, closing the remaining gap between $2n - 1$ (unary lower bound) and $3n - 4$ (Case 2 upper bound) remains open. (Exact Z3/SAT verification in `verify.py` confirms that $|w| \le 2n - 1$ holds for $n = 2, 3, 4$ over arbitrary alphabets, and random/hill-climbing searches on dead-state DFAs up to $n = 9$ never exceeded $2n - 3$.)
2. Case 1 replaces $w$ by $w^* = vt$, which need not be a subword of $w$. Thus the stronger subword-preserving statement of Lemma `\ref{subwordconvex}` (whether some witness requires $|w'| = 3n - 2$ when $w' \unlhd w$ is required) is not resolved here for $n \ge 5$, though Z3 rules it out for $n = 2, 3, 4$ over arbitrary alphabets.
