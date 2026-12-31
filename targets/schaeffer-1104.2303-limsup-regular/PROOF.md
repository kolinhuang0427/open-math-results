# Proof: $\limsup_{x \in L} \mathrm{quo}_k(x)$ Is Rational or Infinite, and Computable, for Every Regular Language $L$

**Theorem.** Let $k \ge 2$ be an integer and let $\Sigma_k = \{0, 1, \dots, k-1\}$. For a finite word $w \in \Sigma_k^*$, let $[w]_k \in \mathbb{Z}_{\ge 0}$ denote its base-$k$ value with most significant digit first ($[\varepsilon]_k = 0$, $[wa]_k = k[w]_k + a$). Let $\pi_1, \pi_2 : (\Sigma_k^2)^* \to \Sigma_k^*$ be the coordinate projections, and for $x \in (\Sigma_k^2)^*$ with $[\pi_2(x)]_k > 0$, define $\mathrm{quo}_k(x) = [\pi_1(x)]_k / [\pi_2(x)]_k$.

Let $L \subseteq (\Sigma_k^2)^*$ be a regular language given by a DFA $M$. Let $L_{\mathrm{pos}} = \{x \in L : [\pi_2(x)]_k > 0\}$ and $S = \mathrm{quo}_k(L_{\mathrm{pos}}) \subseteq \mathbb{Q}_{\ge 0}$. Define $\limsup \mathrm{quo}_k(L)$ to be the largest accumulation point of the set $S$ in $[0, \infty]$ (with the convention that $\infty$ is an accumulation point iff $S$ is unbounded above, and there is no accumulation point, written $-\infty$, iff $S$ is finite).

Then:
1. If $S$ is unbounded above, then $\limsup \mathrm{quo}_k(L) = \infty$.
2. If $S$ is infinite and bounded above, then $\limsup \mathrm{quo}_k(L) \in \mathbb{Q}_{\ge 0}$ (and in fact lies in an explicit finite set $T$ computed directly from $M$).
3. There is an algorithm that, given $M$, decides which of the three cases holds ($S$ finite, $\limsup \mathrm{quo}_k(L) = \infty$, or $S$ infinite and bounded above) and, in the third case, computes the exact rational value $\limsup \mathrm{quo}_k(L)$.

*(Remark on LSD-first convention.)* If words encode pairs in reversed (least significant digit first) base-$k$ notation, replace $L$ by $L^R$ first; since regular languages are effectively closed under reversal, the exact same theorem and algorithm apply.

---

## 1. Notation and Self-Contained Preliminaries

Throughout, fix $k \ge 2$ and let $0_2 = [0, 0] \in \Sigma_k^2$. For $u, v \in (\Sigma_k^2)^*$ and $l \in \{1, 2\}$, define
$$A_l(u, v) := [\pi_l(uv)]_k - [\pi_l(u)]_k = [\pi_l(u)]_k (k^{|v|} - 1) + [\pi_l(v)]_k \ge 0.$$
When $A_2(u, v) > 0$, define
$$\gamma(u, v) := \frac{A_1(u, v)}{A_2(u, v)} \in \mathbb{Q}_{\ge 0}.$$
Notice that for any $u, v, w \in (\Sigma_k^2)^*$ and any integer $i \ge 0$,
$$[\pi_l(uv^{i+1}w)]_k - [\pi_l(uv^i w)]_k = \bigl([\pi_l(uv^{i+1})]_k - [\pi_l(uv^i)]_k\bigr) k^{|w|} = A_l(u, v)\, k^{i|v| + |w|}. \tag{1}$$
Indeed, $[\pi_l(uv^{i+1})]_k - [\pi_l(uv^i)]_k = [\pi_l(uv)]_k k^{i|v|} + [\pi_l(v^i)]_k - ([\pi_l(u)]_k k^{i|v|} + [\pi_l(v^i)]_k) = A_l(u, v) k^{i|v|}$. Note also that for $|v| \ge 1$ we have $k^{|v|} - 1 \ge 1$, so
$$A_2(u, v) = 0 \iff [\pi_2(u)]_k = 0 \text{ and } [\pi_2(v)]_k = 0 \iff [\pi_2(uv)]_k = 0. \tag{2}$$

### Lemma 1 (Regularity of threshold languages)
For every $\beta = P/Q \in \mathbb{Q}_{\ge 0}$ ($P \in \mathbb{Z}_{\ge 0}$, $Q \in \mathbb{Z}_{\ge 1}$) and every relation $\mathrel{\diamond} \in \{<, \le, =, \ne, \ge, >\}$, the language
$$L_{\mathrel{\diamond} \beta} := \{x \in (\Sigma_k^2)^* : [\pi_2(x)]_k > 0 \text{ and } \mathrm{quo}_k(x) \mathrel{\diamond} \beta\}$$
is effectively regular.

*Proof.* Set $B := \max(P, Q)(k - 1)$. Maintain the signed integer $d(x) := Q[\pi_1(x)]_k - P[\pi_2(x)]_k$. On reading $[a, b] \in \Sigma_k^2$, $d(x[a,b]) = k\,d(x) + (Qa - Pb)$, where $|Qa - Pb| \le B$. If $d(x) > B$ (resp. $d(x) < -B$), then since $k \ge 2$,
$$d(x[a,b]) \ge k(B+1) - B = (k-1)B + k > B \quad \text{(resp. } d(x[a,b]) \le -k(B+1) + B < -B\text{)},$$
so the sign of $d$ can never change again. Clamping states outside $[-B, B]$ to two absorbing states $+\infty$ and $-\infty$ and tracking a boolean bit indicating whether any digit $b > 0$ has been seen yields an explicit DFA with at most $2(2B+3)$ states for $L_{\mathrel{\diamond} \beta}$. $\square$

### Lemma 2 (Monotonicity and limit under pumping)
Let $u, v, w \in (\Sigma_k^2)^*$ with $|v| \ge 1$ and $[\pi_2(uv^i w)]_k > 0$ for all $i \ge 0$.
- (a) If $A_2(u, v) = 0$ and $[\pi_1(uv)]_k > 0$, then $A_1(u, v) > 0$ and $\lim_{i \to \infty} \mathrm{quo}_k(uv^i w) = \infty$.
- (b) If $A_2(u, v) > 0$, then $\lim_{i \to \infty} \mathrm{quo}_k(uv^i w) = \gamma(u, v)$, and exactly one of the following holds:
  - (i) $\mathrm{quo}_k(uw) < \mathrm{quo}_k(uvw) < \mathrm{quo}_k(uv^2 w) < \cdots < \gamma(u, v)$;
  - (ii) $\mathrm{quo}_k(uv^i w) = \gamma(u, v)$ for all $i \ge 0$;
  - (iii) $\mathrm{quo}_k(uw) > \mathrm{quo}_k(uvw) > \mathrm{quo}_k(uv^2 w) > \cdots > \gamma(u, v)$.

*Proof.* Write $P_i = [\pi_1(uv^i w)]_k$ and $Q_i = [\pi_2(uv^i w)]_k > 0$. By (1), $P_i = P_0 + A_1(u,v) k^{|w|} c_i$ and $Q_i = Q_0 + A_2(u,v) k^{|w|} c_i$, where $c_i = (k^{i|v|} - 1)/(k^{|v|} - 1) \to \infty$.

For (a), $A_2(u,v) = 0$ gives $Q_i = Q_0$ for all $i$, while $[\pi_1(uv)]_k > 0$ and $|v| \ge 1$ give $A_1(u,v) = [\pi_1(u)]_k(k^{|v|} - 1) + [\pi_1(v)]_k \ge 1$, so $P_i / Q_0 \to \infty$.

For (b), $A_2(u,v) > 0$ gives $P_i/Q_i \to A_1(u,v)/A_2(u,v) = \gamma(u,v)$ since $c_i \to \infty$. Moreover, for any $i \ge 0$, setting $t_i = k^{i|v|+|w|} > 0$, we have $P_{i+1} = P_i + t_i A_1$ and $Q_{i+1} = Q_i + t_i A_2$ (writing $A_l = A_l(u,v)$). Direct cross-multiplication yields:
$$P_{i+1} Q_i - P_i Q_{i+1} = t_i (A_1 Q_i - P_i A_2), \qquad A_1 Q_{i+1} - P_{i+1} A_2 = A_1 Q_i - P_i A_2.$$
Thus the sign of $\gamma(u,v) - \mathrm{quo}_k(uv^i w)$ is independent of $i$ and equals the sign of $\mathrm{quo}_k(uv^{i+1} w) - \mathrm{quo}_k(uv^i w)$. This establishes (i), (ii), or (iii) according as $A_1 Q_0 - P_0 A_2$ is positive, zero, or negative. $\square$

*(Remark: Notice Lemma 2(b) holds even when $[\pi_2(u)]_k = 0$ provided $A_2(u, v) = [\pi_2(v)]_k > 0$ and $Q_0 = [\pi_2(uw)]_k > 0$.)*

### Lemma 3 (Limit lemma)
Let $u, v \in (\Sigma_k^2)^*$ with $|v| \ge 1$ and $A_2(u, v) > 0$, let $i \ge 0$ be fixed, and let $(w_j)_{j \ge 1}$ be a sequence of words in $(\Sigma_k^2)^*$ with $[\pi_2(uv^i w_j)]_k > 0$ for all $j$. If
$$\lim_{j \to \infty} \mathrm{quo}_k(uv^i w_j) = \lim_{j \to \infty} \mathrm{quo}_k(uv^{i+1} w_j) = \alpha \in \mathbb{R},$$
then $\alpha = \gamma(u, v)$.

*Proof.* Set $A_l = A_l(u, v)$ and $D_{l,j} = [\pi_l(uv^i w_j)]_k\, k^{-(i|v| + |w_j|)}$ for $l = 1, 2$. By (1),
$$\mathrm{quo}_k(uv^{i+1} w_j) = \frac{A_1 + D_{1,j}}{A_2 + D_{2,j}}, \qquad \mathrm{quo}_k(uv^i w_j) = \frac{D_{1,j}}{D_{2,j}}.$$
Note that $0 < D_{2,j} < [\pi_2(u)]_k + 1$ for every $j$, since $[\pi_2(v^i w_j)]_k < k^{i|v|+|w_j|}$. Given any $\varepsilon > 0$, for all sufficiently large $j$ we have
$$\left|\frac{A_1 + D_{1,j}}{A_2 + D_{2,j}} - \frac{D_{1,j}}{D_{2,j}}\right| < \varepsilon.$$
Multiplying through by $(A_2 + D_{2,j}) D_{2,j} / A_2 > 0$ gives
$$\left|\frac{A_1}{A_2} - \frac{D_{1,j}}{D_{2,j}}\right| < \varepsilon \cdot \frac{A_2 + D_{2,j}}{A_2} < \varepsilon\left(1 + \frac{[\pi_2(u)]_k + 1}{A_2}\right).$$
Since the factor on the right is independent of $j$ and $\varepsilon > 0$ is arbitrary, $\lim_{j \to \infty} \mathrm{quo}_k(uv^i w_j) = A_1/A_2 = \gamma(u, v)$. $\square$

---

## 2. Normal-Form NFA $M'$ (No Zero Denominators, No Leading $[0,0]$s)

Given a DFA $M = (Q, \Sigma_k^2, \delta, q_0, F)$ accepting $L$:
1. First form a DFA $M_1 = (Q_1, \Sigma_k^2, \delta_1, q_{1,0}, F_1)$ accepting $L_{\mathrm{pos}} = \{x \in L : [\pi_2(x)]_k > 0\}$ by taking the product with the 2-state DFA checking that at least one symbol has second coordinate $> 0$ (so $|Q_1| \le 2|Q|$).
2. Let $S_0 = \{\delta_1(q_{1,0}, 0_2^m) : m \ge 0\} \subseteq Q_1$. Define the NFA $M' = (Q', \Sigma_k^2, \Delta, q_{\mathrm{start}}, F_1)$ with $Q' = \{q_{\mathrm{start}}\} \sqcup Q_1$ by:
   - $\Delta(q_{\mathrm{start}}, 0_2) = \emptyset$;
   - $\Delta(q_{\mathrm{start}}, c) = \{\delta_1(s, c) : s \in S_0\}$ for all $c \in \Sigma_k^2 \setminus \{0_2\}$;
   - $\Delta(q, c) = \{\delta_1(q, c)\}$ for all $q \in Q_1$ and $c \in \Sigma_k^2$.
3. Trim $M'$ to states that are both reachable from $q_{\mathrm{start}}$ and co-accessible to $F_1$. Denote the trimmed state set by $Q'$ with $m := |Q'| \le 2|Q| + 1$, and $Q_{\mathrm{tail}} := Q' \setminus \{q_{\mathrm{start}}\}$ with $|Q_{\mathrm{tail}}| = m - 1$.

Check the exact properties of $L' := L(M')$:
- **(P1) Same value set:** $w \in L'$ iff $w \ne \varepsilon$, $w_1 \ne 0_2$, and $\exists m \ge 0, 0_2^m w \in L_{\mathrm{pos}}$. Since $[\pi_l(0_2^m w)]_k = [\pi_l(w)]_k$, we have $\mathrm{quo}_k(L') = \mathrm{quo}_k(L_{\mathrm{pos}}) = S$ as sets (and every $w \in L'$ has $|w| \ge 1$, $w_1 \ne 0_2$, and $[\pi_2(w)]_k > 0$).
- **(P2) Deterministic tail & no return to $q_{\mathrm{start}}$:** $q_{\mathrm{start}}$ has no incoming transitions, and $\Delta$ is single-valued on $Q_{\mathrm{tail}}$.
- **(P3) Exact pumping bound:** For any $x \in L'$ with $|x| \ge m$, its run $p_0, p_1, \dots, p_{|x|}$ visits $p_1, \dots, p_m \in Q_{\mathrm{tail}}$ ($m$ states among $|Q_{\mathrm{tail}}| = m - 1$), so by pigeonhole there exist $1 \le s < t \le m$ with $p_s = p_t =: q_1 \in Q_{\mathrm{tail}}$, decomposing $x = uvw$ with $|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $|uv| \le m$, and $uv^r w \in L'$ for all $r \ge 0$.
- **(P4) Double pumping bound:** If moreover $|w| \ge m - 1$ (e.g. $|x| \ge 2m - 1$), the run of $w$ from $q_1$ visits $m$ states in $Q_{\mathrm{tail}}$, giving a further decomposition $w = aby$ with $|b| \ge 1$, $|ab| \le m - 1$, $p' = \delta_1(q_1, a) = \delta_1(q_1, ab) =: q_2 \in Q_{\mathrm{tail}}$, and $uv^r ab^i y \in L'$ for all $r \ge 0$ and all $i \ge 0$.

---

## 3. Deciding Unboundedness, Computing $\sup$, and Deciding Finiteness of $S$

### Proposition 4 (Unboundedness and $\sup$ computability for $M'$)
Let $M'$ be the trimmed NFA of §2 (with $L' = L(M') \ne \emptyset$, $m = |Q'|$).
- (a) $\sup S = \infty$ if and only if there is a reachable cycle $(u, v)$ in $M'$ ($|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1$) with $A_2(u, v) = 0$. (Since $M'$ is trimmed, $q_1$ is co-accessible to $F_1$.) In particular, $\sup S = \infty$ is decidable.
- (b) If $\sup S < \infty$, then every reachable cycle $(u, v)$ in $M'$ with $|u| \ge 1, u_1 \ne 0_2, |v| \ge 1$ satisfies $A_2(u, v) \ge 1$, and $\sup S$ is rational, lies in the explicit finite set
  $$S_{\mathrm{sup}} := \{\mathrm{quo}_k(x) : x \in L',\, |x| \le m - 1\} \;\cup\; \{\gamma(u, v) : |u| \ge 1,\, u_1 \ne 0_2,\, |v| \ge 1,\, |uv| \le m,\, q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1\},$$
  and equals $\min\{\beta \in S_{\mathrm{sup}} : L' \cap L_{> \beta} = \emptyset\}$, which is computable by Lemma 1.

*Proof.* (a) ($\Leftarrow$) Suppose $q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1$ with $u_1 \ne 0_2$, $|v| \ge 1$, and $A_2(u, v) = 0$. Since $M'$ is trimmed, there exists $w$ with $q_1 \xrightarrow{w} F_1$, so $uv^r w \in L'$ for all $r \ge 0$. By (2), $[\pi_2(u)]_k = [\pi_2(v)]_k = 0$; since $u_1 \ne 0_2$, we must have $u_1 = [d, 0]$ with $d \ge 1$, so $[\pi_1(uv)]_k > 0$. By Lemma 2(a), $\mathrm{quo}_k(uv^r w) \to \infty$, so $\sup S = \infty$. Note that $A_2(u, v) = 0$ holds iff every symbol of $u$ and $v$ has second coordinate $0$; thus this condition is decidable by reachability and cycle detection on the restriction of $M'$ to $\Sigma_k \times \{0\}$ (with first transition in $(\Sigma_k \setminus \{0\}) \times \{0\}$).

($\Rightarrow$) Suppose no such cycle exists. Then every reachable cycle $(u, v)$ in $M'$ with $|u| \ge 1, u_1 \ne 0_2, |v| \ge 1$ has $A_2(u, v) \ge 1$. For any $x \in L'$ with $|x| \ge m$, apply (P3) to write $x = uvw$ with $|uv| \le m$, $|v| \ge 1$, $uv^r w \in L'$. By Lemma 2(b), $\mathrm{quo}_k(uvw) \le \max(\mathrm{quo}_k(uw), \gamma(u, v))$ with $uw \in L'$ and $|uw| < |x|$. By strong induction on $|x|$, every $x \in L'$ satisfies $\mathrm{quo}_k(x) \le \max S_{\mathrm{sup}} < \infty$.

(b) Let $\sigma = \sup S < \infty$. We show $\sigma \in S_{\mathrm{sup}}$.
- If some $x \in L'$ attains $\mathrm{quo}_k(x) = \sigma$, choose one of minimal length. If $|x| \ge m$, write $x = uvw$ by (P3). By Lemma 2(b), $\mathrm{quo}_k(uvw) = \sigma$ implies either $\mathrm{quo}_k(uw) = \gamma(u,v) = \sigma$ (contradicting minimality of $|x|$), or $\mathrm{quo}_k(uv^2 w) > \sigma$ (impossible), or $\mathrm{quo}_k(uw) > \sigma$ (impossible). Thus $|x| \le m - 1$ and $\sigma \in S_{\mathrm{sup}}$.
- If no $x \in L'$ attains $\sigma$, pick $(x_j)_{j \ge 1}$ in $L'$ with $\mathrm{quo}_k(x_j) \to \sigma$ and $\mathrm{quo}_k(x_j)$ strictly increasing (so $|x_j| \to \infty$; assume $|x_j| \ge m$). By (P3) and pigeonhole, passing to a subsequence, $x_j = uvw_j$ with fixed $(u, v)$, $|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $|uv| \le m$, and $uv^r w_j \in L'$. By Lemma 2(b), for each $j$ we cannot have $\mathrm{quo}_k(uv^r w_j)$ increasing to $\gamma(u,v)$ with $\gamma(u,v) > \sigma$ (since $uv^r w_j \in L'$). So if Case (i) holds for infinitely many $j$, $\gamma(u,v) \le \sigma$, while $\mathrm{quo}_k(x_j) < \gamma(u,v)$ gives $\sigma \le \gamma(u,v)$, hence $\sigma = \gamma(u,v) \in S_{\mathrm{sup}}$. Case (ii) is impossible since $\mathrm{quo}_k(x_j) < \sigma$. If Case (iii) holds for all $j$, pass to a subsequence so $\beta := \lim_j \mathrm{quo}_k(uw_j)$ exists; since $\mathrm{quo}_k(x_j) < \mathrm{quo}_k(uw_j) \le \sigma$, we have $\beta = \sigma$. By Lemma 3 (with $i = 0$), $\sigma = \gamma(u, v) \in S_{\mathrm{sup}}$.

Finally, since $\sigma \in S_{\mathrm{sup}}$ and for any $\beta \in \mathbb{Q}_{\ge 0}$, $\beta \ge \sigma \iff L' \cap L_{>\beta} = \emptyset$, $\sigma$ is the least element of $S_{\mathrm{sup}}$ for which $L' \cap L_{>\beta} = \emptyset$ (effectively testable by Lemma 1). $\square$

*(Remark: Because (P3) chooses the **first** repeated state $p_s = p_t$ along $x$, the states $p_0, p_1, \dots, p_{t-1}$ are pairwise distinct; thus restricting $S_{\mathrm{sup}}$ to simple-prefix paths $u$ with simple cycle $v$ already suffices in Proposition 4(b), Proposition 5, and Type 1 of Theorem 6.)*

### Proposition 5 (Decidability of $|S| < \infty$)
Suppose $L' \ne \emptyset$ and $\sup S < \infty$. Then $|S| = \infty$ if and only if there exist $u, v, w \in (\Sigma_k^2)^*$ with $|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $|uv| \le m$, $p_0, \dots, p_{|uv|-1}$ pairwise distinct, $q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1 \xrightarrow{w} F_1$ in $M'$, and $\mathrm{quo}_k(uw) \ne \gamma(u, v)$. Consequently, $|S| < \infty$ is decidable.

*Proof.* ($\Leftarrow$) By Proposition 4(b), $A_2(u, v) \ge 1$. Since $uv^r w \in L'$ for all $r \ge 0$ and $\mathrm{quo}_k(uw) \ne \gamma(u, v)$, Lemma 2(b) gives a strictly monotone sequence $(\mathrm{quo}_k(uv^r w))_{r \ge 0}$ in $S$, so $|S| = \infty$.

($\Rightarrow$) Suppose no such $(u, v, w)$ exists. For any $x \in L'$ with $|x| \ge m$, decompose $x = uvw$ at the first repeated state in $Q_{\mathrm{tail}}$ as in (P3); then $p_0, \dots, p_{|uv|-1}$ are pairwise distinct and $|uv| \le m$, so by assumption $\mathrm{quo}_k(uw) = \gamma(u, v)$. By Lemma 2(b)(ii), $\mathrm{quo}_k(x) = \mathrm{quo}_k(uvw) = \mathrm{quo}_k(uw)$, with $uw \in L'$ and $|uw| < |x|$. By strong induction on $|x|$, $S = \{\mathrm{quo}_k(x) : x \in L',\, |x| \le m - 1\}$, which is finite.

*Decidability:* There are finitely many pairs $(u, v)$ with $|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $|uv| \le m$, simple $uv$ prefix, and $q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1$. For each such $(u, v)$, compute $\gamma(u, v) \in \mathbb{Q}_{\ge 0}$ and test whether the regular language $\{w \in (\Sigma_k^2)^* : \delta_1(q_1, w) \in F_1 \text{ and } uw \in L_{\ne \gamma(u,v)}\}$ is non-empty (using Lemma 1 and the DFA state reached by $L_{\ne \gamma(u,v)}$ after reading $u$; note $[\pi_2(uw)]_k > 0$ automatically since $uw \in L'$). $\square$

---

## 4. Main Theorem: Rationality and Computability of $\limsup \mathrm{quo}_k(L)$

Define the finite candidate set $T \subseteq \mathbb{Q}_{\ge 0}$ (when $\sup S < \infty$) by:
- **Type 1:** $\gamma(u, v)$ for every path $q_{\mathrm{start}} \xrightarrow{u} q_1 \xrightarrow{v} q_1$ in $M'$ with $|u| \ge 1$, $u_1 \ne 0_2$, $|v| \ge 1$, $|uv| \le m$, and distinct states along $u$ and the interior of $v$ (i.e., $p_0, \dots, p_{|uv|-1}$ pairwise distinct, $p_{|uv|} = p_{|u|} = q_1$).
- **Type 2:** $\gamma(uva, b)$ for every Type-1 pair $(u, v)$ ending at $q_1$ and every path $q_1 \xrightarrow{a} q_2 \xrightarrow{b} q_2$ in $Q_{\mathrm{tail}}$ with $|a| \ge 0$, $|b| \ge 1$, $|ab| \le m - 1$, and distinct states along $a$ and the interior of $b$ (i.e., $q_1 = r_0, r_1, \dots, r_{|ab|-1}$ pairwise distinct, $r_{|ab|} = r_{|a|} = q_2$).

Since $M'$ is trimmed and $\sup S < \infty$, Proposition 4(b) guarantees $A_2(u, v) \ge 1$ and $A_2(uva, b) \ge 1$ for every pair in $T$, so every element of $T$ is a well-defined non-negative rational number, and $T$ is finite and effectively computable from $M'$.

### Theorem 6 (Main Theorem)
Suppose $S = \mathrm{quo}_k(L')$ is infinite and $\sup S < \infty$. Then $\alpha := \limsup \mathrm{quo}_k(L)$ (the largest accumulation point of $S$) belongs to $T$ (in particular, $\alpha \in \mathbb{Q}_{\ge 0}$).

*Proof.* Since $S$ is an infinite bounded subset of $[0, \infty)$, the set of accumulation points of $S$ is non-empty, closed, and bounded above, so it attains its maximum $\alpha \in [0, \infty)$.

Choose a sequence $(x_j)_{j \ge 1}$ of words in $L'$ such that the rational numbers $\mathrm{quo}_k(x_j)$ are **pairwise distinct** and $\lim_{j \to \infty} \mathrm{quo}_k(x_j) = \alpha$. Since the values $\mathrm{quo}_k(x_j)$ are distinct, the words $x_j$ are distinct; because there are only finitely many words of length $< 2m - 1$, passing to a subsequence we may assume $|x_j| \ge 2m - 1$ for all $j \ge 1$.

For each $j \ge 1$, fix an accepting run of $x_j$ in $M'$.
1. By (P3), taking the first repeated state along $p_1, \dots, p_m \in Q_{\mathrm{tail}}$ decomposes $x_j = u_j v_j w_j$ with $|u_j| \ge 1$, $(u_j)_1 \ne 0_2$, $|v_j| \ge 1$, $|u_j v_j| \le m$, and $p_0, \dots, p_{|u_j v_j|-1}$ pairwise distinct, ending at $q_{1,j} \in Q_{\mathrm{tail}}$. Since there are finitely many such pairs $(u_j, v_j)$ and states $q_{1,j}$, by the infinite pigeonhole principle we may pass to a subsequence so that $u_j = u$, $v_j = v$, and $q_{1,j} = q_1$ are fixed for all $j$. Thus $\gamma(u, v) \in T$ (Type 1).
2. For each $j$, $|w_j| = |x_j| - |uv| \ge m - 1$. By (P4), taking the first repeated state along the run of $w_j$ from $q_1$ (states $r_0, \dots, r_{m-1} \in Q_{\mathrm{tail}}$) decomposes $w_j = a_j b_j y_j$ with $|a_j| \ge 0$, $|b_j| \ge 1$, $|a_j b_j| \le m - 1$, and $r_0, \dots, r_{|a_j b_j|-1}$ pairwise distinct, ending at $q_{2,j} \in Q_{\mathrm{tail}}$. Passing to a further subsequence by pigeonhole, $a_j = a$, $b_j = b$, and $q_{2,j} = q_2$ are fixed for all $j$. Thus $\gamma(uva, b) \in T$ (Type 2).

By construction, for all $j \ge 1$ and all integers $r, i \ge 0$:
$$uv^r w_j = uv^r ab y_j \in L', \qquad uv^r a b^i y_j \in L'.$$
In particular, all words $uw_j, uvw_j, uab^i y_j, uvab^i y_j$ lie in $L'$, hence have strictly positive second coordinates. Since $\sup S < \infty$, Proposition 4(b) gives $A_2(u, v) \ge 1$, $A_2(ua, b) \ge 1$, and $A_2(uva, b) \ge 1$ (noting $u_1 \ne 0_2$, $|ua| \ge |u| \ge 1$, $|uva| \ge 1$, $|v| \ge 1$, $|b| \ge 1$).

Now apply Lemma 2(b) to the sequence $(uv^r w_j)_{r \ge 0}$ for each $j$. By infinite pigeonhole, pass to a subsequence so that the same case (i), (ii), or (iii) holds for all $j \ge 1$:

- **Case (ii):** $\mathrm{quo}_k(x_j) = \mathrm{quo}_k(uvw_j) = \gamma(u, v)$ for all $j$, contradicting that the values $\mathrm{quo}_k(x_j)$ are pairwise distinct.

- **Case (i):** $\mathrm{quo}_k(uw_j) < \mathrm{quo}_k(uvw_j) < \mathrm{quo}_k(uv^2 w_j) < \cdots < \gamma(u, v)$ for all $j$, with $\lim_{r \to \infty} \mathrm{quo}_k(uv^r w_j) = \gamma(u, v)$. Taking $j = 1$, the values $(\mathrm{quo}_k(uv^r w_1))_{r \ge 0}$ are pairwise distinct elements of $S$ converging to $\gamma(u, v)$. Thus $\gamma(u, v)$ is an accumulation point of $S$, so $\gamma(u, v) \le \alpha$. Conversely, $\mathrm{quo}_k(x_j) = \mathrm{quo}_k(uvw_j) < \gamma(u, v)$ for all $j$ implies $\alpha = \lim_j \mathrm{quo}_k(x_j) \le \gamma(u, v)$. Therefore $\alpha = \gamma(u, v) \in T$.

- **Case (iii):** $\mathrm{quo}_k(uw_j) > \mathrm{quo}_k(uvw_j) > \mathrm{quo}_k(uv^2 w_j) > \cdots > \gamma(u, v)$ for all $j$. Since $S$ is bounded above, by Bolzano–Weierstrass we may pass to a subsequence so that $\beta := \lim_{j \to \infty} \mathrm{quo}_k(uw_j)$ exists. Since $\mathrm{quo}_k(uw_j) > \mathrm{quo}_k(x_j) > \gamma(u, v)$ for every $j$, taking limits yields
  $$\beta \ge \alpha \ge \gamma(u, v).$$

  - **Subcase (iii-a): $\beta = \alpha$.** Then $\lim_j \mathrm{quo}_k(uw_j) = \lim_j \mathrm{quo}_k(uvw_j) = \alpha$. By Lemma 3 applied to $(u, v)$ with $i = 0$, we obtain $\alpha = \gamma(u, v) \in T$.

  - **Subcase (iii-b): $\beta > \alpha$.** Because $\alpha$ is the largest accumulation point of $S$, the point $\beta$ is NOT an accumulation point of $S$. Hence there exists $\varepsilon > 0$ such that $S \cap (\beta - \varepsilon, \beta + \varepsilon) \subseteq \{\beta\}$. Since $\mathrm{quo}_k(uw_j) \to \beta$, discarding finitely many initial terms gives
    $$\mathrm{quo}_k(uw_j) = \mathrm{quo}_k(uab y_j) = \beta \qquad \text{for all } j \ge 1.$$
    In particular, $\beta \in \mathbb{Q}_{\ge 0}$ and $\beta > \alpha \ge \gamma(u, v)$.

    Next, apply Lemma 2(b) to $(uab^i y_j)_{i \ge 0}$ for each $j$. Passing to a subsequence by pigeonhole, one of the three cases holds for all $j \ge 1$:

    - **Subcase (iii-b-i):** $\mathrm{quo}_k(uay_j) < \mathrm{quo}_k(uaby_j) < \mathrm{quo}_k(uab^2 y_j) < \cdots < \gamma(ua, b)$. For $j = 1$, $(\mathrm{quo}_k(uab^i y_1))_{i \ge 0}$ are pairwise distinct elements of $S$ converging to $\gamma(ua, b)$, so $\gamma(ua, b)$ is an accumulation point of $S$. Yet $\gamma(ua, b) > \mathrm{quo}_k(uaby_1) = \beta > \alpha$, contradicting the maximality of $\alpha$.

    - **Subcase (iii-b-iii):** $\mathrm{quo}_k(uay_j) > \mathrm{quo}_k(uaby_j) > \mathrm{quo}_k(uab^2 y_j) > \cdots > \gamma(ua, b)$. By Bolzano–Weierstrass (as $S$ is bounded), pass to a subsequence so that $\beta_2 := \lim_{j \to \infty} \mathrm{quo}_k(uay_j)$ exists. Since $\mathrm{quo}_k(uay_j) > \mathrm{quo}_k(uaby_j) = \beta > \alpha$ for all $j$, we have $\beta_2 \ge \beta > \alpha$. Since $\beta_2$ is not an accumulation point of $S$, discarding finitely many terms gives $\mathrm{quo}_k(uay_j) = \beta_2$ for all $j \ge 1$; and since $\mathrm{quo}_k(uay_j) > \beta$ for every $j$, we have $\beta_2 > \beta$.

      For each $j \ge 1$, set $X_j := [\pi_1(y_j)]_k\, k^{-|y_j|}$ and $Y_j := [\pi_2(y_j)]_k\, k^{-|y_j|}$. For any prefix $p \in (\Sigma_k^2)^*$, dividing $[\pi_l(py_j)]_k = [\pi_l(p)]_k k^{|y_j|} + [\pi_l(y_j)]_k$ by $k^{|y_j|}$ gives:
      $$\mathrm{quo}_k(uay_j) = \beta_2 \implies [\pi_1(ua)]_k + X_j = \beta_2\bigl([\pi_2(ua)]_k + Y_j\bigr),$$
      $$\mathrm{quo}_k(uaby_j) = \beta \implies [\pi_1(uab)]_k + X_j = \beta\bigl([\pi_2(uab)]_k + Y_j\bigr).$$
      Subtracting the first equation from the second cancels $X_j$ and gives
      $$A_1(ua, b) = \beta [\pi_2(uab)]_k - \beta_2 [\pi_2(ua)]_k + (\beta - \beta_2) Y_j.$$
      Because $\beta \ne \beta_2$, the value $Y_j$ is uniquely determined (independent of $j$), and substituting back into the first equation shows $X_j$ is also independent of $j$. Therefore
      $$\mathrm{quo}_k(x_j) = \mathrm{quo}_k(uvaby_j) = \frac{[\pi_1(uvab)]_k + X_j}{[\pi_2(uvab)]_k + Y_j}$$
      is constant for all $j \ge 1$, contradicting that the values $\mathrm{quo}_k(x_j)$ are pairwise distinct.

    - **Subcase (iii-b-ii):** $\mathrm{quo}_k(uab^i y_j) = \gamma(ua, b) = \beta$ for all $i \ge 0$ and all $j \ge 1$. In particular, taking $i = 0$,
      $$\mathrm{quo}_k(uay_j) = \beta \qquad \text{for all } j \ge 1.$$
      Now apply Lemma 2(b) to $(uvab^i y_j)_{i \ge 0}$ for each $j$ (recall $uvaby_j = uvw_j = x_j$). Passing to a subsequence by pigeonhole, one of the three cases holds for all $j \ge 1$:

      - **(A) Strictly increasing:** $\mathrm{quo}_k(uvay_j) < \mathrm{quo}_k(uvaby_j) < \mathrm{quo}_k(uvab^2 y_j) < \cdots < \gamma(uva, b)$. Taking $j = 1$, $\gamma(uva, b)$ is an accumulation point of $S$, so $\gamma(uva, b) \le \alpha$. Conversely, $\mathrm{quo}_k(x_j) = \mathrm{quo}_k(uvaby_j) < \gamma(uva, b)$ gives $\alpha \le \gamma(uva, b)$. Thus $\alpha = \gamma(uva, b) \in T$.

      - **(B) Constant:** $\mathrm{quo}_k(x_j) = \mathrm{quo}_k(uvaby_j) = \gamma(uva, b)$ for all $j$, contradicting that the values $\mathrm{quo}_k(x_j)$ are pairwise distinct.

      - **(C) Strictly decreasing:** $\mathrm{quo}_k(uvay_j) > \mathrm{quo}_k(uvaby_j) > \mathrm{quo}_k(uvab^2 y_j) > \cdots > \gamma(uva, b)$. By Bolzano–Weierstrass, pass to a subsequence so that $\beta_2 := \lim_{j \to \infty} \mathrm{quo}_k(uvay_j)$ exists; since $\mathrm{quo}_k(uvay_j) > \mathrm{quo}_k(x_j)$, we have $\beta_2 \ge \alpha$.
        - If $\beta_2 = \alpha$: by Lemma 3 applied to $(uva, b)$ with $i = 0$, we obtain $\alpha = \gamma(uva, b) \in T$.
        - If $\beta_2 > \alpha$: since $\beta_2$ is not an accumulation point of $S$, discarding finitely many terms gives $\mathrm{quo}_k(uvay_j) = \beta_2$ for all $j \ge 1$. Again setting $X_j := [\pi_1(y_j)]_k\, k^{-|y_j|}$ and $Y_j := [\pi_2(y_j)]_k\, k^{-|y_j|}$, we have for all $j \ge 1$:
          $$[\pi_1(ua)]_k + X_j = \beta\bigl([\pi_2(ua)]_k + Y_j\bigr),$$
          $$[\pi_1(uva)]_k + X_j = \beta_2\bigl([\pi_2(uva)]_k + Y_j\bigr).$$
          Note that $[\pi_l(uva)]_k - [\pi_l(ua)]_k = ([\pi_l(uv)]_k - [\pi_l(u)]_k) k^{|a|} = A_l(u, v) k^{|a|}$ for $l = 1, 2$. Subtracting the first equation from the second cancels $X_j$ and gives
          $$A_1(u, v)\, k^{|a|} = \beta_2 A_2(u, v)\, k^{|a|} + (\beta_2 - \beta)\bigl([\pi_2(ua)]_k + Y_j\bigr).$$
          - If $\beta_2 \ne \beta$: then $Y_j$ is uniquely determined (independent of $j$), hence $X_j$ is also independent of $j$, so $\mathrm{quo}_k(x_j) = ([\pi_1(uvab)]_k + X_j)/([\pi_2(uvab)]_k + Y_j)$ is constant for all $j \ge 1$, contradicting pairwise distinctness.
          - If $\beta_2 = \beta$: then $A_1(u, v) k^{|a|} = \beta A_2(u, v) k^{|a|}$. Since $k^{|a|} \ge 1$ and $A_2(u, v) \ge 1$, dividing yields $\beta = A_1(u, v)/A_2(u, v) = \gamma(u, v)$, contradicting $\beta > \alpha \ge \gamma(u, v)$.

Every non-contradictory branch concludes $\alpha \in T \subseteq \mathbb{Q}_{\ge 0}$. $\square$

### Corollary 7 (Computability of $\limsup \mathrm{quo}_k(L)$)
There is an algorithm that, given a DFA $M$ accepting $L \subseteq (\Sigma_k^2)^*$, computes $\limsup \mathrm{quo}_k(L) \in \mathbb{Q}_{\ge 0} \cup \{\infty\}$ (or reports that $\mathrm{quo}_k(L_{\mathrm{pos}})$ is finite).

*Proof.* Construct the trimmed NFA $M'$ of §2.
1. If $L' = \emptyset$, report that $S$ is finite.
2. Run Proposition 4(a) to decide whether $\sup S = \infty$. If so, output $\infty$.
3. Run Proposition 5 to decide whether $|S| < \infty$. If so, report that $S$ is finite.
4. Otherwise $S$ is infinite and bounded above. Enumerate the finite rational set $T$ of Theorem 6. For each $\beta \in T$, decide whether $\beta$ is an accumulation point of $S$ as follows: a point $\beta \in \mathbb{Q}_{\ge 0}$ is an accumulation point of $S$ if and only if at least one of the following holds:
   - **(Left accumulation)** $\beta > 0$, $L' \cap L_{<\beta} \ne \emptyset$, and $\sup \mathrm{quo}_k(L' \cap L_{<\beta}) = \beta$;
   - **(Right accumulation)** $L' \cap L_{>\beta} \ne \emptyset$, and $\inf \mathrm{quo}_k(L' \cap L_{>\beta}) = \beta$.
   
   For left accumulation, $L' \cap L_{<\beta}$ is effectively regular by Lemma 1, and its supremum is computable by Proposition 4(b) (applied to the trimmed NFA obtained from a DFA for $L' \cap L_{<\beta}$).
   
   For right accumulation, every word $x \in L' \cap L_{>\beta}$ satisfies $\mathrm{quo}_k(x) > \beta \ge 0$, so both $[\pi_1(x)]_k > 0$ and $[\pi_2(x)]_k > 0$. Applying the letter-wise swap homomorphism $\sigma([a, b]) = [b, a]$ yields an effectively regular language $R_\beta := \sigma(L' \cap L_{>\beta})$ with no zero denominators and $\mathrm{quo}_k(R_\beta) = \{1/r : r \in \mathrm{quo}_k(L' \cap L_{>\beta})\}$. Thus:
   - if $\beta = 0$, $\inf \mathrm{quo}_k(L' \cap L_{>0}) = 0 \iff \sup \mathrm{quo}_k(R_0) = \infty$, decidable by Proposition 4(a);
   - if $\beta > 0$, $\inf \mathrm{quo}_k(L' \cap L_{>\beta}) = \beta \iff \sup \mathrm{quo}_k(R_\beta) = 1/\beta$, decidable by Proposition 4(b).
   
   *(Self-containedness: this does not even require citing Rowland & Shallit 2011/2015, only Lemma 1 and Proposition 4.)*
5. By Theorem 6, $\alpha \in T$ and $\alpha$ is the largest accumulation point of $S$, so the algorithm outputs $\max\{\beta \in T : \beta \text{ is an accumulation point of } S\}$. $\square$

---

## 5. Remarks Explaining the *WORDS 2011* Obstruction

1. **Isolated special points above $\alpha$:** Unlike the largest *special point* $\sigma \in S_2$ (`crit9.tex:657–807`), $\limsup \mathrm{quo}_k(L)$ can be strictly smaller than $\sigma$ and can even sit beneath infinitely many distinct isolated special points converging down to $\alpha$. For example, over $k = 2$, $L = [1,1]^+[1,0][0,0]^*$ gives $\mathrm{quo}_2([1,1]^n[1,0][0,0]^m) = (2^{n+1}-1)/(2^{n+1}-2) \downarrow 1$; every term $3/2, 7/6, 15/14, \dots$ is an isolated special point with infinitely many representations, so iteratively deleting isolated largest special points never terminates, whereas Theorem 6 identifies $\alpha = 1 \in T$ directly.
2. **Double-loop candidate $\gamma(uva, b)$:** For $k = 2$, take $L = [1,0][0,1]^* L_1$ where $L_1 = \{(2q - 2^r, q)_2 : r \ge 2,\, 2^{r-1} \le q < \frac{3}{4} \cdot 2^r\}$ (a 6-state DFA; see `verify.py` Test 4). Here:
   - $i = 0$ ($uw$) yields the constant value $2$ (isolated special point with infinitely many representations);
   - $i = 1$ ($uvw$) yields $(1 + 2t)/(1 + t)$ for $t = q/2^r \in [1/2, 3/4)$, accumulating from below at $10/7$;
   - $i \ge 2$ ($uv^i w$) yields values strictly below $5/4$.
   Thus $\sup = 2$, $\limsup = 10/7$, and $10/7$ does **not** appear among the simple-path Type-1 candidates $\{1, 2\}$, while it **does** appear as the Type-2 candidate $\gamma([1,0][0,1][0,1][1,0], [1,1]) = 10/7 \in T$.
3. **Why Subcase (iii-b) works:** Even when $\mathrm{quo}_k(uw_j) = \beta > \alpha$ is an isolated special point lying strictly above $\alpha$, pumping a second loop $w_j = aby_j$ forces either $\mathrm{quo}_k(uab^i y_j) \equiv \beta$ (in which case $\mathrm{quo}_k(uvay_j) = \beta_2$ together with $\mathrm{quo}_k(uay_j) = \beta$ produces a $2 \times 2$ linear system pinning $(X_j, Y_j)$ uniquely unless $\beta_2 = \beta = \gamma(u, v)$) or a strictly decreasing pair $\mathrm{quo}_k(uay_j) = \beta_2 > \beta = \mathrm{quo}_k(uaby_j)$ that already pins $(X_j, Y_j)$ uniquely.
