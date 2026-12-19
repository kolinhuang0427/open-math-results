# Pure $\mathrm{SAT}(\{\mathsf{S}\}, \mathcal{L}_0)$ Is $\mathsf{PSPACE}$-Complete (All `16/16` $\mathsf{S}$-Containing $\mathcal{L}_0$ Cells)

## Main Theorem

Let $\mathcal{L}_0 := [\{\oplus\}]$ and $\mathcal{L} := [\{\oplus, 1\}]$ be the two linear Post clones of Bauland, Schneider, Schnoor, Schnoor, and Vollmer (*The Complexity of Generalized Satisfiability for Linear Temporal Logic*, `ECCC TR06-153`, 2006; *FoSSaCS* 2007, `doi:10.1007/978-3-540-71389-0_5`; *LMCS* **5**(1):1, 2009, `doi:10.2168/LMCS-5(1:1)2009`; `arXiv:0812.4848v3`). Recall that a temporal formula $\varphi$ is in $\mathrm{SAT}(M, B)$ iff there exist an infinite structure $S = (s, V, \xi)$ ($s = (s_t)_{t \in \mathbb{N}}$) and an index $q \in \mathbb{N}$ such that $(S, s_q) \models \varphi$, with non-strict `Since`:
$$(S, s_t) \models \alpha \mathbin{\mathsf{S}} \beta \iff \exists r \in \{0, \dots, t\}:\; (S, s_r) \models \beta \;\land\; \forall q \in (r, t]:\; (S, s_q) \models \alpha.$$

**Theorem 1.** *For every finite set of Boolean functions $B$ with $[B] = \mathcal{L}_0$ and **every** subset $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\mathsf{S} \in M$ (all `16/16` $\mathsf{S}$-containing $\mathcal{L}_0$ fragments, in particular the `4` $\mathsf{S}$-only fragments $\{\mathsf{S}\}, \{\mathsf{S}, \mathsf{X}\}, \{\mathsf{U}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}, \mathsf{X}\}$ and the `8` $\{\mathsf{F}, \mathsf{S}\}/\{\mathsf{G}, \mathsf{S}\}$ fragments of `bauland-0812.4848-ltl-fs-gs-l0`), $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete**.*

*(Upper bound: `arXiv:0812.4848v3` Lemma 3.1(1). It suffices to prove $\mathsf{PSPACE}$-hardness for the single minimal fragment $M = \{\mathsf{S}\}$ over any finite $B$ with $[B] = \mathcal{L}_0$ — **no $\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, 0, 1$**!)*

---

## Proof

Let $L \in \mathsf{PSPACE}$ be decided by a deterministic Turing machine $M$ in space $S(n) = \mathrm{poly}(n)$ (assuming WLOG $q_0 \ne q_{\mathrm{acc}}$ as in Report `#233`). Start from the formula $\Phi_x \in \mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ of Report `#233` (`targets/bauland-0812.4848-s-pspace/PROOF.md`, Theorem 1), strengthened by one fresh guard variable $p_{\mathrm{pre}}$: replace the inner triple comparator $Y(b_j)$ in Corollary 1 by the quadruple comparator
$$Y^{\mathrm{pre}}(b_j) \;:=\; L_{\mathsf{S}}\Bigl(\mathsf{P}b_j,\; L_{\mathsf{S}}\bigl(\mathsf{P}p_{\mathrm{acc}},\; L_{\mathsf{S}}(\mathsf{P}p_{\mathrm{start}},\, \mathsf{P}p_{\mathrm{pre}})\bigr)\Bigr),$$
denoting the resulting formula by $\Phi_x^{\mathrm{pre}} \in \mathcal{L}(\{\mathsf{S}\}, \{\oplus, 1\})$ (size $\mathrm{poly}(n)$). Observe:
1. **Outermost operator:** $\Phi_x^{\mathrm{pre}} = T_l(P_1, \dots, P_{2^l})$ has outermost connective $L_{\mathsf{S}}(X, Y) = X \oplus \mathsf{P}(Y \oplus \mathsf{P}(X \oplus Y))$ (note $r = 1 + |\mathcal{B}^{\mathrm{raw}}| \ge 2$, so $l \ge 1$ and $T_l$ has at least one $L_{\mathsf{S}}$ node; indeed even for $l = 0$, $P_1 = L_{\mathsf{S}}(S_1, S_2)$!).
2. **Exact vanishing of $\Phi_x^{\mathrm{pre}}(r)$ for $r < k$ on the witness trace:** In Completeness of Report `#233`, setting $p_{\mathrm{pre}}(t) := \mathbf{1}_{t = 2}$, $p_{\mathrm{start}}(t) := \mathbf{1}_{t = 3}$, $p_{\mathrm{acc}}(t) := \mathbf{1}_{t = 3 + 4 T_M}$, $\mathrm{sent}(t) := \mathbf{1}_{t = t_{\mathrm{acc}} + 1}$, $k := \max(t_{\mathrm{acc}} + 1 + r,\; K - 1)$, $z_j(t) := \mathbf{1}_{t = k - (j - 1)}$, and $d_j(t) := \mathbf{1}_{t = k - (j - 1)}$ gives $(S, s_k) \models \Phi_x^{\mathrm{pre}}$; moreover, for **every** $r \in \{0, \dots, k - 1\}$, $z_1 = \mathbf{1}_{t = k}$ is $0$ on $[0, r]$, so $\mathsf{P}z_1(r) = 0 \implies \mathrm{STAMP}_{\mathsf{S}}(Y_1, z_1)(r) = 0 \implies S_1(r) = 0 \implies P_1(r) = 0 \implies$ **$\Phi_x^{\mathrm{pre}}(r) = 0$ for all $r \in \{0, \dots, k - 1\}$**!

Now introduce **two** fresh propositions $u, z$ (not occurring in $\Phi_x^{\mathrm{pre}}$). Write $\mathsf{P}_u(\alpha) := u \mathbin{\mathsf{S}} \alpha$, and set
$$A \;:=\; \Phi_x^{\mathrm{pre}}[1 \mapsto u], \qquad W \;:=\; \mathsf{P}_u(z) \oplus \mathsf{P}_u(A \oplus z), \qquad \Psi^{\mathsf{S}}_x \;:=\; W \oplus \mathsf{P}_u(W) \;\in\; \mathcal{L}(\{\mathsf{S}\}, \{\oplus\}).$$

**Polynomial size.** $A$ appears once in $W$, and $W$ appears twice in $\Psi^{\mathsf{S}}_x$, so $\mathrm{size}(\Psi^{\mathsf{S}}_x) \le 2\,\mathrm{size}(\Phi_x^{\mathrm{pre}}) + 19 = \mathrm{poly}(n)$. Only $\mathsf{S}$ and $\oplus$ appear — zero constants and zero other temporal operators!

**Lemma 1 (1-line vanishing identity).** *For any formulas $X, Y, u$ and any state $s_r$ with $u(r) = 0$, we have $L_{\mathsf{S}, u}(X, Y)(r) = 0$. In particular, **$u(r) = 0 \implies A(r) = 0$**.*

*Proof.* Since $u(r) = 0$, the definition of `Since` yields $\mathsf{P}_u(\beta)(r) = (u \mathbin{\mathsf{S}} \beta)(r) = \beta(r)$ for every formula $\beta$. Hence
$$L_{\mathsf{S}, u}(X, Y)(r) \;=\; X(r) \oplus \bigl(Y(r) \oplus (X(r) \oplus Y(r))\bigr) \;=\; X(r) \oplus X(r) \;=\; 0. \qquad \square$$

**Soundness ($\Psi^{\mathsf{S}}_x \in \mathrm{SAT}(\{\mathsf{S}\}, \{\oplus\}) \implies x \in L$).**
Suppose $(S, s_t) \models \Psi^{\mathsf{S}}_x$ for some structure $S$ and $t \in \mathbb{N}$.
1. **$u(t) = 1$:** If $u(t) = 0$, then $\mathsf{P}_u(W)(t) = W(t)$, giving $\Psi^{\mathsf{S}}_x(t) = W(t) \oplus W(t) = 0$, a contradiction.
2. **Witness $k' < t$ with $W(k') = 1$ and $u \equiv 1$ on $(k', t]$:** Because $W(t) \oplus \mathsf{P}_u(W)(t) = 1$ and $W(t) = 1 \implies \mathsf{P}_u(W)(t) = 1$ (reflexivity of $\mathsf{S}$), we have $W(t) = 0$ and $\mathsf{P}_u(W)(t) = 1$. Hence there exists $k' \in \{0, \dots, t - 1\}$ such that $W(k') = 1$ and $u(q) = 1$ for every $q \in (k', t]$.
3. **$u(k') = 1$:** If $u(k') = 0$, then $\mathsf{P}_u(\beta)(k') = \beta(k')$, giving $W(k') = z(k') \oplus (A(k') \oplus z(k')) = A(k') = 0$ by Lemma 1, contradicting $W(k') = 1$.
4. **Uniform all-1s suffix $[a^*, t]$ and witness $k \in [a^*, k']$ with $A(k) = 1$:** Define $a^* := \min\{q \in \{0, \dots, k'\} : \forall q' \in [q, k'],\; u(q') = 1\}$ and $a := \max(0, a^* - 1)$. Then $u(q) = 1$ for every $q \in [a^*, t]$, and either $a = 0$ or $u(a) = 0$.
   Because every $\mathsf{P}_u(\beta)(k')$ inspects only positions in $[a, k']$ (if $a > 0$, $u(a) = 0$ blocks any witness $< a$!), the inequality $\mathsf{P}_u(z)(k') \ne \mathsf{P}_u(A \oplus z)(k')$ (i.e., $W(k') = 1$) implies there exists $k \in [a, k']$ with $A(k) = 1$. By Lemma 1, we cannot have $u(k) = 0$; hence **$k \in [a^*, k']$** and **$u(q) = 1$ for every $q \in [a^*, k]$**!
5. **Exactness of Corollary 1 on $[a, k]$:** Every `L_S`, `STAMP_S`, `Y^{pre}`, `S_j`, `P_j`, and `T_l` node in $A = \Phi_x^{\mathrm{pre}}[1 \mapsto u]$ uses only $\mathsf{P}_u(\alpha) = u \mathbin{\mathsf{S}} \alpha$ and $\oplus$. On the interval $[a, k]$, each $\mathsf{P}_u(\alpha)$ is suffix-monotone (with value $1$ on $[\min_{[a, k]} \alpha,\, k]$ if nonempty, and $0$ otherwise — because for every $q \in [a^*, k]$ we have $\mathsf{P}_u(\alpha)(q) = \bigvee_{r' \in [a, q]} \alpha(r')$, and at $q = a$ with $u(a) = 0$ we have $\mathsf{P}_u(\alpha)(a) = \alpha(a) = \bigvee_{r' \in [a, a]} \alpha(r')$!). Thus Corollary 1 holds verbatim on $[a, k]$, yielding:
   $$a \;\le\; \min_{[a, k]} p_{\mathrm{pre}} \;<\; t_{\mathrm{start}} \;<\; t_{\mathrm{acc}} \;<\; \min_{[a, k]} b_j \;\le\; k \qquad \text{for every } j = 0, \dots, r - 1,$$
   where $t_{\mathrm{start}} := \min_{[a, k]} p_{\mathrm{start}}$ and $t_{\mathrm{acc}} := \min_{[a, k]} p_{\mathrm{acc}}$.
   **Crucially, $t_{\mathrm{start}} \ge a + 1 \ge a^*$ strictly!** (Note: even if $a = a^* = 0$, $t_{\mathrm{start}} > \min_{[0, k]} p_{\mathrm{pre}} \ge 0 = a^*$!) Therefore **$u(q) = 1$ for every $q \in [t_{\mathrm{start}}, k]$**!
6. **Every raw invariant holds strictly on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$:** Since $\mathrm{sent} = 0$ on $[a, t_{\mathrm{acc}}]$ and $\mathsf{P}_u(p_{\mathrm{start}})(q) = 1$ on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$, we have $\mathrm{gate\_bad}_u(\mathsf{P}_u(p_{\mathrm{start}}), b)(q) = 0$ for every $b \in \mathcal{B}^{\mathrm{raw}}[1 \mapsto u]$ and every $q \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$. Because $u(q) = 1$, reflexivity of $\mathsf{S}$ forces $b(q) = 0$ unconditionally! Inspecting items 1–7 of Report `#233` on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$:
   - `gate_bad_u(c, W)(q) = 0` with $u(q) = 1$: if $c(q) = W(q) = 1$, reflexivity fails (`Since = 0`, output `1`), contradiction; hence $c(q) = 1 \implies W(q) = 0$ strictly!
   - `cyc_bad_u(c_r, c_{r-1})(q) = 0` with $c_r(q) = 1$: walking left stays at $c_r$ until hitting $c_{r-1}$ (whether in $[t_{\mathrm{start}}, q]$ or in $[0, t_{\mathrm{start}})$), so every step $q' - 1 \to q'$ in $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ obeys $c_r(q') \implies c_r(q' - 1) \lor c_{r-1}(q' - 1)$!
   - `plat_bad_u(P, w)(q) = 0` with $P(q) = 1$: since $P = u \oplus c_* = 1 \oplus c_*$ on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$, $w$ stays constant across every contiguous $P = 1$ block in $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$!
   - `a_m S c_3` at $c_1(q) = 1$ in $(t_{\mathrm{start}}, t_{\mathrm{acc}}]$: since $c_3(t_{\mathrm{start}}) = 1$ and phases cycle $c_3^+ \to c_0^+ \to c_1^+ \to c_2^+ \to c_3^+$, the preceding $c_3$ lies strictly in $[t_{\mathrm{start}}, q)$, so $a_m \mathbin{\mathsf{S}} c_3$ never crosses $t_{\mathrm{start}}$!
   Thus $M$ executes a valid accepting run from $C^{(0)} = \mathrm{init}(x)$ at $t_{\mathrm{start}}$ to $q_{\mathrm{acc}}$ at $t_{\mathrm{acc}}$, so **$x \in L$**!

**Completeness ($x \in L \implies \Psi^{\mathsf{S}}_x \in \mathrm{SAT}(\{\mathsf{S}\}, \{\oplus\})$).**
Take the witness trace $S$ of $\Phi_x^{\mathrm{pre}}$ at $k$ (with $p_{\mathrm{pre}}(t) = \mathbf{1}_{t = 2}$, $p_{\mathrm{start}}(t) = \mathbf{1}_{t = 3}$, $p_{\mathrm{acc}}(t) = \mathbf{1}_{t = 3 + 4 T_M}$, $\mathrm{sent}(t) = \mathbf{1}_{t = t_{\mathrm{acc}} + 1}$, $z_j = d_j = \mathbf{1}_{t = k - (j - 1)}$), and set $u(t) := 1$ for all $t \in \mathbb{N}$ and $z(t) := \mathbf{1}_{t = k + 1}$. Then $A = \Phi_x^{\mathrm{pre}}$ everywhere, so $A(r) = 0$ for all $r \in \{0, \dots, k - 1\}$ and $A(k) = 1$.
- At $t = k$: $\mathsf{P}_u(z)(k) = 0$ and $\mathsf{P}_u(A \oplus z)(k) = 1$ (witnessed at $r = k$), so $W(k) = 1$.
- At $t = k + 1$: $\mathsf{P}_u(z)(k + 1) = 1$ (at $r = k + 1$) and $\mathsf{P}_u(A \oplus z)(k + 1) = 1$ (at $r = k$), so $W(k + 1) = 0$, while $\mathsf{P}_u(W)(k + 1) = 1$ (at $r = k$).
Hence $(S, s_{k+1}) \models W \oplus \mathsf{P}_u(W) = \Psi^{\mathsf{S}}_x$! $\square$

**Arbitrary finite bases $B$ with $[B] = \mathcal{L}_0$.** By the Read-Once `XOR` Lemma (since $[B] = \mathcal{L}_0 \subseteq \mathcal{R}_0$, every $f \in B$ has $c_f = 0$; $B \not\subseteq \mathcal{I}_0$ gives some $h \in B$ with $|S_h| \ge 2$, and $B \not\subseteq \mathcal{R}_1$ gives some $f_0 \in B$ with $|S_{f_0}|$ even; either some $h \in B$ has $|S_h| \ge 2$ even giving $Z := h(v, \dots, v) \equiv 0$ and read-once $g(x, y)$ by plugging $x, y$ at $p, q \in S_h$ and $Z$ elsewhere, or else every $|S_h| \ge 2$ is odd ($\ge 3$) and $f_0$ is a constant-$0$ function of some arity $d_0 \ge 0$, giving $Z := f_0(v, \dots, v) \equiv 0$ and read-once $g(x, y)$ by plugging $x, y$ at $p, q \in S_h$ and $Z$ elsewhere), replacing every $\oplus$ in $\Psi^{\mathsf{S}}_x$ by $g(\cdot, \cdot)$ (with one fresh dummy variable $v$) yields a $\mathcal{L}(\{\mathsf{S}\}, B)$-formula of size $O_B(\mathrm{poly}(n))$ with identical semantics. Therefore $\mathrm{SAT}(M, B)$ is $\mathsf{PSPACE}$-complete for every $[B] = \mathcal{L}_0$ and every $M \ni \mathsf{S}$! $\blacksquare$

---

## Verification

`verify.py` (exact `int` + `z3`, AST-checked zero floats/complex and zero true divisions, `.venv/bin/python -B -W error -u`) verifies:
1. `Z3` proof on $L = 6$ of Lemma 1 ($u(t) = 0 \implies L_{\mathsf{S}, u}(X, Y)(t) = 0$ identically for all $X, Y, u, t$).
2. `Z3` proof on $L = 6$ of Soundness Steps 1–4 ($\Psi^{\mathsf{S}}(t) = 1 \implies \exists 0 \le a^* \le k < t$ with $u \equiv 1$ on $[a^*, t]$, ($a^* = 0 \lor u(a^* - 1) = 0$), and $A(k) = 1$).
3. Full end-to-end literal **pure $\mathcal{L}(\{\mathsf{S}\}, \{\oplus\})$** AST evaluation (asserting operator set is literally `{'S', 'v', 'x'}` — zero `c1, F, G, X, U`!) on accepting 1-step (`mode=0`) and 2-step (`mode=1`) DTMs: witness `= 1` at `k + 1`, all 4 negative controls `= 0` everywhere (`b1` corruption, `u=0`, $T^* = 4$ leak at $p_{\mathrm{start}} = 3$, $p_{\mathrm{acc}}$ at $q_0$), and prefix-independence $T^* = 1$ (`u(0) = 0`) still `= 1`!
4. Exhaustive Read-Once `XOR` Lemma verification across all $[B] = \mathcal{L}_0$ affine generators of arity $\le 4$.
