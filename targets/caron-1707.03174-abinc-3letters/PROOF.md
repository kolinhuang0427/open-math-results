# Alphabet Size `3` Is Strictly Optimal for $A \cdot (B \cap C)$

*(Status: written proof, internally audited — Report `#460`, not externally peer-reviewed or Lean-formalized. Resolves the alphabet-optimality problem from Caron–Luque–Patrou, `arXiv:1707.03174v1` / TCS 800:15–30, 2019, `doi:10.1016/j.tcs.2019.10.013`, Theorem at `arxiv.tex` L1377 and §6 Conclusion L2102–2104, for the operation $A \cdot (B \cap C)$.)*

## Theorem 1 (No Binary Witness for $A \cdot (B \cap C)$)

For every alphabet $\Sigma$ with $|\Sigma| \le 2$, all integers $m, n, p \ge 2$, and every triple of complete DFAs $A = (Q_A, \Sigma, \delta_A, q_{0,A}, F_A)$, $B = (Q_B, \Sigma, \delta_B, q_{0,B}, F_B)$, $C = (Q_C, \Sigma, \delta_C, q_{0,C}, F_C)$ with $|Q_A| = m$, $|Q_B| = n$, $|Q_C| = p$,
$$\mathrm{sc}\bigl(L(A) \cdot (L(B) \cap L(C))\bigr) \;<\; U(m, n, p) \;:=\; (m - 1)2^{np} + 2^{np - 1}.$$

Consequently, combined with Caron–Luque–Patrou's 3-letter witness $W_{m,n,p}^{\star\cdot(\star\cap\star)}$ achieving $\mathrm{sc} = U(m,n,p)$ for all $m, n, p \ge 3$ (`arXiv:1707.03174v1`, Theorem L1377), alphabet size **`3` is strictly optimal** for $A \cdot (B \cap C)$ among all complete DFAs (with no Brzozowski restriction).

## Proof

Write $x \cdot \sigma := \delta(x, \sigma)$ and $S \cdot \sigma := \{x \cdot \sigma : x \in S\}$. Assume for contradiction that $|\Sigma| \le 2$ and $\mathrm{sc}(L(A) \cdot (L(B) \cap L(C))) \ge U(m, n, p)$ for some complete DFAs $(A, B, C)$ with $m, n, p \ge 2$. Note $np \ge 4$ and $U(m, n, p) \ge 24$.

Consider the standard complete DFA $\mathcal{D} = (Q_{\mathcal{D}}, \Sigma, \delta_{\mathcal{D}}, s_0, F_{\mathcal{D}})$ recognizing $L(A) \cdot (L(B) \cap L(C))$, constructed via the product DFA $B \times C$ on $Q_{BC} := Q_B \times Q_C$ (size $np$) with start pair $x_0 := (q_{0,B}, q_{0,C})$, transition $(j, k) \cdot \sigma := (j \cdot \sigma, k \cdot \sigma)$, and accepting set $F_{BC} := F_B \times F_C$:
$$Q_{\mathcal{D}} := \bigl\{(i, S) \in Q_A \times 2^{Q_{BC}} : i \in F_A \implies x_0 \in S\bigr\},$$
$$s_0 := \begin{cases} (q_{0,A}, \{x_0\}) & \text{if } q_{0,A} \in F_A,\\ (q_{0,A}, \emptyset) & \text{if } q_{0,A} \notin F_A, \end{cases} \qquad F_{\mathcal{D}} := \bigl\{(i, S) \in Q_{\mathcal{D}} : S \cap F_{BC} \ne \emptyset\bigr\},$$
$$\delta_{\mathcal{D}}((i, S), \sigma) := \begin{cases} (i \cdot \sigma,\, (S \cdot \sigma) \cup \{x_0\}) & \text{if } i \cdot \sigma \in F_A,\\ (i \cdot \sigma,\, S \cdot \sigma) & \text{if } i \cdot \sigma \notin F_A. \end{cases}$$

**Step 1 (Language correctness and parameter constraints).**
By induction on $|w|$, $\delta_{\mathcal{D}}(s_0, w) = (i, S)$ where $i = q_{0,A} \cdot w$ and $S = \{x_0 \cdot v : w = uv,\, u \in L(A)\}$. Hence $w \in L(\mathcal{D}) \iff S \cap F_{BC} \ne \emptyset \iff \exists\, w = uv$ with $u \in L(A)$ and $v \in L(B) \cap L(C)$. Thus $L(\mathcal{D}) = L(A) \cdot (L(B) \cap L(C))$.

We check $|F_A| = 1$ and $F_{BC} \ne \emptyset$:
- If $F_A = \emptyset$ or $F_{BC} = \emptyset$, then $L(\mathcal{D}) = \emptyset$, so $\mathrm{sc}(L(\mathcal{D})) = 1 < 24 \le U(m,n,p)$, impossible.
- If $|F_A| \ge 2$, then $|Q_{\mathcal{D}}| = (m - |F_A|)2^{np} + |F_A|2^{np-1} = m 2^{np} - |F_A|2^{np-1} \le (m - 1)2^{np} < U(m, n, p)$, impossible.

Hence $F_A = \{f_A\}$ is a singleton, $F_{BC} \ne \emptyset$, and $|Q_{\mathcal{D}}| = U(m, n, p)$. Since $\mathrm{sc}(L(\mathcal{D})) = U(m, n, p) = |Q_{\mathcal{D}}|$, **every** state of $Q_{\mathcal{D}}$ must be reachable from $s_0$ and all states of $Q_{\mathcal{D}}$ must be pairwise inequivalent. Also note that the second coordinate of $s_0$ has size at most $1 < np - 1$ (as $np \ge 4$).

If $\Sigma = \emptyset$, then $\mathrm{sc} \le 1 < 24$. Write $\Sigma = \{a, b\}$ (if $|\Sigma| = 1$, set $b := a$). Define $Q_{\mathrm{full}} := \{(i, Q_{BC}) : i \in Q_A\} \subseteq Q_{\mathcal{D}}$ (size $m \ge 2$).

**Step 2 (Case analysis on bijectivity on $Q_{BC}$).**

*Case 1: Both $a$ and $b$ act bijectively on $Q_{BC}$.*
Then $Q_{BC} \cdot \sigma = Q_{BC}$ for every $\sigma \in \Sigma$, so $(i, Q_{BC}) \cdot \sigma = (i \cdot \sigma, Q_{BC}) \in Q_{\mathrm{full}}$ for all $i \in Q_A$ and $\sigma \in \Sigma$. Moreover, since $F_{BC} \ne \emptyset$, every state of $Q_{\mathrm{full}}$ is accepting. Thus every state of $Q_{\mathrm{full}}$ accepts $\Sigma^*$, so all $m \ge 2$ states of $Q_{\mathrm{full}}$ are pairwise equivalent, contradicting minimality of $\mathcal{D}$.

*Case 2: At least one letter, without loss of generality $b$, is not bijective on $Q_{BC}$.*
Then $|Q_B \cdot b| \le n - 1$ or $|Q_C \cdot b| \le p - 1$. Since $n, p \ge 2$,
$$|Q_{BC} \cdot b| = |Q_B \cdot b| \cdot |Q_C \cdot b| \le \max\bigl((n - 1)p,\, n(p - 1)\bigr) = np - \min(n, p) \le np - 2.$$
Therefore, for every $(i', S') \in Q_{\mathcal{D}}$, letting $(i, S) := \delta_{\mathcal{D}}((i', S'), b)$:
- if $i \ne f_A$, then $|S| = |S' \cdot b| \le |Q_{BC} \cdot b| \le np - 2$;
- if $i = f_A$, then $|S| = |(S' \cdot b) \cup \{x_0\}| \le |Q_{BC} \cdot b| + 1 \le np - 1$.

In particular, **no $b$-transition enters $Q_{\mathrm{full}}$** from any state of $Q_{\mathcal{D}}$, and **no $b$-transition enters any state $(i, S)$ with $i \ne f_A$ and $|S| = np - 1$**.

*Subcase 2a: $a$ is also not bijective on $Q_{BC}$.*
By the same bound applied to $a$, no $a$-transition enters $Q_{\mathrm{full}}$ either. Since $s_0 \notin Q_{\mathrm{full}}$ (as its second coordinate has size $\le 1 < np$), no state of $Q_{\mathrm{full}}$ is reachable from $s_0$, contradiction.

*Subcase 2b: $a$ acts bijectively on $Q_{BC}$.*
Consider any transition $\delta_{\mathcal{D}}((i', S'), a) = (i, Q_{BC}) \in Q_{\mathrm{full}}$ from a state $(i', S') \in Q_{\mathcal{D}} \setminus Q_{\mathrm{full}}$. Since $a$ is bijective on $Q_{BC}$ and $|S'| \le np - 1$, we have $|S' \cdot a| = |S'| \le np - 1$, so $S' \cdot a \ne Q_{BC}$. Thus attaining $Q_{BC}$ forces $i = f_A$. Hence **every** transition entering $Q_{\mathrm{full}}$ from $Q_{\mathcal{D}} \setminus Q_{\mathrm{full}}$ (none on $b$, and all on $a$) lands at the single state $q^* := (f_A, Q_{BC})$.

Since $s_0 \notin Q_{\mathrm{full}}$ and every state of $Q_{\mathrm{full}}$ is reachable from $s_0$, taking the suffix of a path to any $(i, Q_{BC}) \in Q_{\mathrm{full}}$ after its last entry into $Q_{\mathrm{full}}$ gives a path from $q^*$ to $(i, Q_{BC})$ using only $a$-transitions (as any $b$-transition leaves $Q_{\mathrm{full}}$). Therefore
$$Q_{\mathrm{full}} \subseteq \bigl\{\delta_{\mathcal{D}}(q^*, a^t) : t \ge 0\bigr\} = \bigl\{(f_A \cdot a^t,\, Q_{BC}) : t \ge 0\bigr\}.$$
Consequently, $Q_A = \{f_A \cdot a^t : t \ge 0\}$. Every element $f_A \cdot a^t$ with $t \ge 1$ lies in $Q_A \cdot a$. If $f_A \notin Q_A \cdot a$, then no $a$-transition enters any state $(f_A, S) \in Q_{\mathcal{D}}$, while every $b$-transition into $(f_A, S)$ satisfies $S = (S' \cdot b) \cup \{x_0\} \subseteq (Q_{BC} \cdot b) \cup \{x_0\}$ with $|Q_{BC} \cdot b| \le np - 2$, so $b$-transitions enter **at most one** state $(f_A, S)$ with $|S| = np - 1$ and $x_0 \in S$ (namely $S = (Q_{BC} \cdot b) \cup \{x_0\}$ when $|Q_{BC} \cdot b| = np - 2$ and $x_0 \notin Q_{BC} \cdot b$). Since $np \ge 4$, there are $np - 1 \ge 3 > 1$ subsets $S \subseteq Q_{BC}$ with $|S| = np - 1$ and $x_0 \in S$ (none equal to $s_0$, whose second coordinate has size $\le 1 < 3$), leaving at least $np - 2 \ge 2$ states unreachable, a contradiction. Hence $f_A \in Q_A \cdot a$, so $Q_A \subseteq Q_A \cdot a$; because $Q_A$ is finite of size $m$, the transition map $i \mapsto i \cdot a$ on $Q_A$ is a **bijection** (a single $m$-cycle) on $Q_A$. Since $m \ge 2$, we have $f_A \cdot a \ne f_A$.

Now define the state
$$u_1 := \bigl(f_A \cdot a,\, Q_{BC} \setminus \{x_0 \cdot a\}\bigr).$$
Since $f_A \cdot a \ne f_A$, we have $u_1 \in Q_{\mathcal{D}}$ with $|Q_{BC} \setminus \{x_0 \cdot a\}| = np - 1$. We claim $u_1$ is unreachable from $s_0$:
1. $u_1 \ne s_0$, since the second coordinate of $s_0$ has size $\le 1 < 3 \le np - 1$.
2. No $b$-transition enters $u_1$, since $f_A \cdot a \ne f_A$ and every $b$-transition into $f_A \cdot a$ produces a subset of size at most $np - 2 < np - 1$.
3. No $a$-transition from any $(i', S') \in Q_{\mathcal{D}}$ enters $u_1$: if $\delta_{\mathcal{D}}((i', S'), a) = u_1$, then $i' \cdot a = f_A \cdot a$, which forces $i' = f_A$ because $a$ is bijective on $Q_A$. Furthermore, since $f_A \cdot a \ne f_A$, we have $S' \cdot a = Q_{BC} \setminus \{x_0 \cdot a\}$, which forces $S' = Q_{BC} \setminus \{x_0\}$ because $a$ is bijective on $Q_{BC}$. Hence $x_0 \notin S'$, contradicting $(f_A, S') \in Q_{\mathcal{D}}$.

Thus $u_1$ has no incoming transitions from $Q_{\mathcal{D}} \setminus \{u_1\}$ and is not $s_0$, so $u_1$ is unreachable, contradicting minimality of $\mathcal{D}$. $\blacksquare$

## Computational Verification

[`verify.py`](verify.py) (zero floats, zero divisions, `-B -W error -u`) verifies:
1. **Suite 1:** Exhaustive verification of ALL $24^3 = 13{,}824$ triples of connected complete 2-letter DFAs at $(m, n, p) = (2, 2, 2)$ (both $f \in \{0, 1\}$): $\max \mathrm{sc} = 20 < 24 = U(2, 2, 2)$ (and confirms `max_reach = 24` occurs only in Case 1 where $Q_{\mathrm{full}}$ collapses).
2. **Suite 2:** Caron–Luque–Patrou's 3-letter witness $W_{m,n,p}^{\star\cdot(\star\cap\star)}$ attains exact $U(m, n, p)$ at $(3, 3, 2) \to 160/160$ and $(3, 3, 3) \to 1280/1280$.
3. **Suite 3:** Exhaustive proof-step verification of Case 2 ($|Q_{BC} \cdot b| \le np - 2$ across all non-bijective pairs on $Q_B \times Q_C$ for $(2,2)$, $(2,3)$, $(3,2)$, $(3,3)$) and Subcase 2b (unreachability of $u_1$ across all 2-letter $(m, n, p) = (2, 2, 2)$ triples with $a$ bijective on $Q_{BC}$ and $b$ non-bijective on $Q_{BC}$).
