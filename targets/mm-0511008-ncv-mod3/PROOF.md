# Disproof of Maslov–Miller (2005) NCV Controlled-$V/V^+$ Divisibility-by-3 Conjecture

**Target:** `mm-0511008-ncv-mod3` (Dmitri Maslov and D. Michael Miller, *"Comparison of the Cost Metrics for Reversible and Quantum Logic Synthesis"*, `arXiv:quant-ph/0511008v3`, 2005; `costs3.tex` §4).
**Verifiers:** `verify.py` (exact zero-float Gaussian-rational Python verifier) + `notes/prove_ncv012.cpp` (exact $\mathbb{Z}[i]$ meet-in-the-middle certificate for the $\#\mathrm{c}V = 6, \#\mathrm{CNOT} \le 1$ case).

---

## Setting and Definitions

Following `costs3.tex` §2, the `NCV` gate library consists of:
- $\mathrm{NOT}$: $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ ($x \mapsto x \oplus 1$),
- $\mathrm{CNOT}(c, t)$: $(c, t) \mapsto (c, c \oplus t)$,
- controlled-$V$ ($\mathrm{c}V(c, t)$) and controlled-$V^+$ ($\mathrm{c}V^+(c, t)$), applying $V$ or $V^+ = V^{-1}$ to wire $t$ iff wire $c$ is $1$, where
  $$V = \frac{1 + i}{2}\begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix} = \frac{1+i}{2} I + \frac{1-i}{2} X, \qquad V^+ = \frac{1-i}{2} I + \frac{1+i}{2} X.$$
Note that $V^2 = (V^+)^2 = X$, $V V^+ = V^+ V = I$, $V^4 = I$, and $V$ commutes with $X$.

The **`NCV-012` cost** assigns weights $0, 1, 2, 2$ to $\mathrm{NOT}, \mathrm{CNOT}, \mathrm{c}V, \mathrm{c}V^+$, respectively. For any `NCV` circuit $C$, write $n_{\mathrm{cV}}(C)$ for the total number of $\mathrm{c}V$ and $\mathrm{c}V^+$ gates in $C$, and $n_{\mathrm{C}}(C)$ for the number of $\mathrm{CNOT}$ gates in $C$.

*(A circuit $C$ implements a reversible Boolean function $g : \{0, 1\}^n \to \{0, 1\}^n$ **up to phase** if for every $x \in \{0, 1\}^n$, $C|x\rangle = e^{i\theta(x)} |g(x)\rangle$ for some real $\theta(x)$; it implements $g$ **exactly** if $\theta(x) \equiv 0 \pmod{2\pi}$ for all $x$.)*

---

## Theorem

Define the $5$-wire reversible function $g_4 : \{0, 1\}^5 \to \{0, 1\}^5$ (with wires ordered $(a, b, c, d, t) = (0, 1, 2, 3, 4)$) by
$$g_4(a, b, c, d, t) := \bigl(a,\; a \oplus b,\; a \oplus b \oplus c,\; a \oplus b \oplus c \oplus d,\; t \oplus e_2(a, b, c, d)\bigr),$$
where $e_2(a, b, c, d) := ab \oplus ac \oplus ad \oplus bc \oplus bd \oplus cd = \binom{a+b+c+d}{2} \bmod 2$.

1. **(Upper bound, $n_{\mathrm{cV}} = 5$):** The $8$-gate `NCV` circuit (written in execution order, left applied first)
   $$C^* := \mathrm{c}V(a, t)\;\mathrm{c}V(b, t)\;\mathrm{c}V(c, t)\;\mathrm{c}V(d, t)\;\mathrm{CNOT}(a, b)\;\mathrm{CNOT}(b, c)\;\mathrm{CNOT}(c, d)\;\mathrm{c}V^+(d, t)$$
   implements $g_4$ **exactly** (with global phase $+1$ on every $x \in \{0, 1\}^5$), has $n_{\mathrm{cV}}(C^*) = 5 \not\equiv 0 \pmod 3$, $n_{\mathrm{C}}(C^*) = 3$, and has cost $\mathrm{cost}_{012}(C^*) = 5 \cdot 2 + 3 \cdot 1 = 13$ (and `NCV-111` $= 8$, `NCV-155` $= 40$).
2. **(Lower bound for multiples of $3$):** Every $5$-wire ancilla-free `NCV` circuit $C$ implementing $g_4$ (even up to arbitrary input-dependent phases $e^{i\theta(x)}$) with $n_{\mathrm{cV}}(C) \equiv 0 \pmod 3$ satisfies $\mathrm{cost}_{012}(C) \ge 14$.

Consequently, **every** `NCV-012`-optimal $5$-wire implementation of $g_4$ satisfies $n_{\mathrm{cV}}(C) \not\equiv 0 \pmod 3$, disproving Maslov–Miller's divisibility-by-3 conjecture. *(Note: the literal statement for non-optimal implementations is also trivially false via $\mathrm{CNOT}(a, b) = \mathrm{c}V(a, b)\,\mathrm{c}V(a, b)$ with $n_{\mathrm{cV}} = 2$.)*

---

## Proof

### Part 1: Correctness and Cost of $C^*$

Let $(a, b, c, d, t) \in \{0, 1\}^5$ and write $s := a + b + c + d \in \{0, 1, 2, 3, 4\}$.
- The first four gates $\mathrm{c}V(a, t)\,\mathrm{c}V(b, t)\,\mathrm{c}V(c, t)\,\mathrm{c}V(d, t)$ apply $V^s$ to wire $t$ while leaving $(a, b, c, d)$ unchanged.
- The three `CNOT` gates transform $(a, b, c, d)$ sequentially to $(a, a \oplus b, a \oplus b \oplus c, a \oplus b \oplus c \oplus d)$ while leaving wire $t$ unchanged. In particular, wire $d$ now carries $p := a \oplus b \oplus c \oplus d = s \bmod 2 \in \{0, 1\}$.
- The final gate $\mathrm{c}V^+(d, t)$ multiplies the operator on wire $t$ by $(V^+)^p = V^{-p}$, so the total operator applied to wire $t$ is $V^{s - p}$.

Check $s - p = s - (s \bmod 2)$ for all $s \in \{0, 1, 2, 3, 4\}$:
- $s = 0$: $s - p = 0$, $V^0 = I$, $e_2 = \binom{0}{2} \bmod 2 = 0$.
- $s = 1$: $s - p = 0$, $V^0 = I$, $e_2 = \binom{1}{2} \bmod 2 = 0$.
- $s = 2$: $s - p = 2$, $V^2 = X$, $e_2 = \binom{2}{2} \bmod 2 = 1$.
- $s = 3$: $s - p = 2$, $V^2 = X$, $e_2 = \binom{3}{2} \bmod 2 = 1$.
- $s = 4$: $s - p = 4$, $V^4 = I$, $e_2 = \binom{4}{2} \bmod 2 = 0$.

In every case $V^{s - p} = X^{e_2(a, b, c, d)}$ with exact phase $+1$. Clearly $n_{\mathrm{cV}}(C^*) = 5$, $n_{\mathrm{C}}(C^*) = 3$, and $\mathrm{cost}_{012}(C^*) = 13$. $\square$

*(Remark: $C^*$ also generalizes to any even $m = 2k \ge 4$, using $m + 1$ controlled-$V/V^+$ gates and $m - 1$ `CNOT`s to compute $e_2(x_1, \dots, x_m)$ because $s - (s \bmod 2) \equiv 2 \binom{s}{2} \pmod 4$ for all integers $s \ge 0$!)*

---

### Part 2: No $5$-Wire `NCV` Circuit with $n_{\mathrm{cV}} \equiv 0 \pmod 3$ Has `NCV-012` Cost $\le 13$

First establish the standard `NOT`-pushing normal form: define polarized $2$-qubit gates $\mathrm{CNOT}_p(c, t)$ and $\mathrm{c}V_p^\pm(c, t)$ ($p \in \{0, 1\}$), which act on wire $t$ iff wire $c$ equals $p$. For any single-qubit $X_w$ gate:
- if $w = t$, then $G \circ X_t = X_t \circ G$ (since $X$ commutes with $X$, $V$, and $V^+$);
- if $w = c$, then $G_p \circ X_c = X_c \circ G_{1-p}$;
- if $w \notin \{c, t\}$, then $G_p \circ X_w = X_w \circ G_p$.

Since $X_w^2 = I$, any `NCV` circuit $C$ equals $X^m \circ C'$ (exact unitary equality) for some mask $m \in \{0, 1\}^n$ and a circuit $C'$ of polarized `CNOT` and `cV/cV+` gates having the **exact same** gate counts $n_{\mathrm{cV}}(C') = n_{\mathrm{cV}}(C)$ and $n_{\mathrm{C}}(C') = n_{\mathrm{C}}(C)$, the same target sequence, and the same controls and adjoint flags.

Now suppose for contradiction that a $5$-wire `NCV` circuit $C$ implements $g_4$ (up to arbitrary phases $e^{i\theta(x)}$) with $n_{\mathrm{cV}}(C) \equiv 0 \pmod 3$ and $\mathrm{cost}_{012}(C) \le 13$.

#### Case 1: $n_{\mathrm{cV}}(C) = 0$
Then $C$ consists solely of $\mathrm{NOT}$ and $\mathrm{CNOT}$ gates, so every output coordinate of $C$ is an affine function over $\mathbb{F}_2$. This contradicts that $(g_4)_t = t \oplus e_2(a, b, c, d)$ has degree $2$.

#### Case 2: $n_{\mathrm{cV}}(C) \ge 9$
Then $\mathrm{cost}_{012}(C) \ge 2 n_{\mathrm{cV}}(C) \ge 18 > 13$, contradiction.

#### Case 3: $n_{\mathrm{cV}}(C) = 3$ (Ruled Out for ALL $n_{\mathrm{C}}(C)$)

**Lemma 1 (3-$\mathrm{c}V$ Hyperplane Affineness Lemma).** *If an $n$-qubit `NCV` circuit $C$ with $n_{\mathrm{cV}}(C) = 3$ implements a reversible function $g : \{0, 1\}^n \to \{0, 1\}^n$ (up to arbitrary input-dependent phases), then there exists an affine hyperplane $H \subset \mathbb{F}_2^n$ on which $g|_H$ is affine over $\mathbb{F}_2$.*

**Proof.** Write $C = A_3 \circ G_3 \circ A_2 \circ G_2 \circ A_1 \circ G_1 \circ A_0$ (right-to-left composition), where $A_0, A_1, A_2, A_3 \in \mathrm{AGL}(n, \mathbb{F}_2)$ are invertible affine maps generated by `NOT` and `CNOT`, and each $G_r = \mathrm{c}V^{s_r}(c_r, t_r)$ ($s_r \in \{+1, -1\}$, $c_r \ne t_r$). Define $\tilde{g} := A_3^{-1} \circ g \circ A_0^{-1}$ (implemented up to phases by $G_3 \circ A_2 \circ G_2 \circ A_1 \circ G_1$), and let $H_0 := \{z \in \mathbb{F}_2^n : z_{c_1} = 0\}$.

On $H_0$, $G_1$ acts as the identity, so $(G_3 \circ A_2 \circ G_2 \circ A_1)|z\rangle = e^{i\theta'(z)} |\tilde{g}(z)\rangle$ for every $z \in H_0$. For each $z \in H_0$, write $y := A_1(z)$ and $w := A_2(y)$, and write $V^{s_r} = \alpha_r I + \beta_r X$ where $\alpha_r = \frac{1 + s_r i}{2}$, $\beta_r = \frac{1 - s_r i}{2}$ ($|\alpha_r|^2 = |\beta_r|^2 = 1/2$).

- If $y_{c_2} = 0$, then $G_2|y\rangle = |y\rangle$, so $G_3|w\rangle$ must be a single basis state (up to phase), which forces $w_{c_3} = 0$ and $\tilde{g}(z) = w$.
- If $y_{c_2} = 1$, then $A_2 G_2 |y\rangle = \alpha_2 |w\rangle + \beta_2 |w \oplus \Delta\rangle$, where $\Delta := A_2^{\mathrm{lin}}(e_{t_2}) \in \mathbb{F}_2^n \setminus \{0\}$ is independent of $z$ (since $A_2$ is affine and invertible). Applying $G_3 = \mathrm{c}V^{s_3}(c_3, t_3)$ yields a single basis state only if:
  - $w_{c_3} = (w \oplus \Delta)_{c_3} = 1$ (if neither equals $1$, two distinct basis states survive; if exactly one equals $1$, that state splits into two states of squared amplitude $1/4$ each, leaving at least two basis states with nonzero amplitude since $G_3$ preserves the two-element pair $\{u, u \oplus e_{t_3}\}$ and cannot cancel both against a single third state), and
  - $\Delta = e_{t_3}$ (otherwise $\{w, w \oplus e_{t_3}\}$ and $\{w \oplus \Delta, w \oplus \Delta \oplus e_{t_3}\}$ are disjoint, leaving nonzero amplitude on both!).
  When $w_{c_3} = 1$ and $\Delta = e_{t_3}$, we obtain
  $$G_3(\alpha_2 |w\rangle + \beta_2 |w \oplus e_{t_3}\rangle) = (\alpha_2 \alpha_3 + \beta_2 \beta_3)|w\rangle + (\alpha_2 \beta_3 + \beta_2 \alpha_3)|w \oplus e_{t_3}\rangle.$$
  Direct expansion gives $\alpha_2 \alpha_3 + \beta_2 \beta_3 = \frac{1 - s_2 s_3}{2}$ and $\alpha_2 \beta_3 + \beta_2 \alpha_3 = \frac{1 + s_2 s_3}{2}$, so $\tilde{g}(z) = w \oplus \mathbf{1}[s_2 = s_3]\, e_{t_3}$.

Therefore, if $y_{c_2} = 0$ for all $z \in H_0$ then $\tilde{g}(z) = A_2(A_1(z))$ on $H_0$; otherwise $\Delta = e_{t_3}$ and
$$\tilde{g}(z) = A_2(A_1(z)) \oplus \mathbf{1}[s_2 = s_3] \cdot (A_1(z))_{c_2} \cdot e_{t_3} \qquad \forall z \in H_0.$$
In both cases $\tilde{g}|_{H_0}$ is affine over $\mathbb{F}_2$, so $g = A_3 \circ \tilde{g} \circ A_0$ is affine on the affine hyperplane $H := A_0^{-1}(H_0) \subset \mathbb{F}_2^n$. $\square$

**Lemma 2 ($e_2$ is non-affine on every affine hyperplane of $\mathbb{F}_2^5$).** *There is no affine hyperplane $H \subset \mathbb{F}_2^5$ on which $(a, b, c, d, t) \mapsto t \oplus e_2(a, b, c, d)$ is affine.*

**Proof.** Since $t$ is linear, $t \oplus e_2$ is affine on $H$ iff $e_2(a, b, c, d)$ is affine on $H$. Write $H = \{(x, t) \in \mathbb{F}_2^4 \times \mathbb{F}_2 : \ell(x) = \gamma t + \delta\}$ with $(\ell, \gamma) \ne (0, 0)$.
- If $\ell = 0$ (so $t = \delta$), or if $\gamma = 1$ (so $t = \ell(x) \oplus \delta$ is eliminated freely), then $x = (a, b, c, d)$ ranges over all of $\mathbb{F}_2^4$, where $\deg(e_2) = 2$ (not affine).
- If $\gamma = 0$ and $\ell \ne 0$, then $x$ ranges over an affine hyperplane $H' = x^0 + W \subset \mathbb{F}_2^4$ with $\dim_{\mathbb{F}_2} W = 3$. The bilinear form of $e_2$ over $\mathbb{F}_2$ is
  $$B(u, v) := e_2(u \oplus v) \oplus e_2(u) \oplus e_2(v) = \sum_{1 \le i \ne j \le 4} u_i v_j = u^\top (J_4 - I_4) v \pmod 2.$$
  Observe $(J_4 - I_4)^2 = 3 I_4 + 2 (J_4 - I_4) \equiv I_4 \pmod 2$, so $J_4 - I_4$ is invertible over $\mathbb{F}_2$ (rank $4$). Thus $\dim W^\perp = 4 - \dim W = 1$, so $\dim(W \cap W^\perp) \le 1 < 3 = \dim W$. Hence $B|_{W \times W} \not\equiv 0$, meaning there exist $u, v \in W$ with $e_2(x^0 \oplus u \oplus v) \oplus e_2(x^0 \oplus u) \oplus e_2(x^0 \oplus v) \oplus e_2(x^0) = B(u, v) = 1$, so $e_2|_{H'}$ is not affine. $\square$

*(Lemmas 1 and 2 together rule out Case 3 completely — even with arbitrary `NOT`s, arbitrary `CNOT`s, and arbitrary phases.)*

#### Case 4: $n_{\mathrm{cV}}(C) = 6$
Since $\mathrm{cost}_{012}(C) \le 13$, we have $2 \cdot 6 + n_{\mathrm{C}}(C) \le 13$, so **$n_{\mathrm{C}}(C) \le 1$**. Apply `NOT`-pushing to write $C = X^m \circ C'$ where $C'$ consists of $n_{\mathrm{cV}}(C') = 6$ polarized $\mathrm{c}V/\mathrm{c}V^+$ gates and $n_{\mathrm{C}}(C') = c \in \{0, 1\}$ polarized $\mathrm{CNOT}$ gates (and $X^m \circ C'$ still computes $g_4$ up to phases $e^{i\theta(x)}$).

**Lemma 3 (No-Lone-$\mathrm{c}V$ Lemma).** *In any circuit $C'$ of polarized `CNOT` and `cV/cV+` gates such that $X^m \circ C'$ implements a reversible function up to phases, suppose wire $w$ is targeted by zero `CNOT` gates and exactly one $\mathrm{c}V_p^s(u, w)$ gate $G$ in $C'$. Then $G$ acts as the identity on every reachable basis-state execution, so deleting $G$ preserves the exact action of $X^m \circ C'$ on all $x \in \{0, 1\}^n$.*

**Proof.** Write $C' = B \circ G \circ A$, where neither $A$ nor $B$ contains any gate targeting wire $w$. Fix any $x \in \{0, 1\}^n$, and let $|\psi\rangle := A|x\rangle$. Because $A$ never targets $w$, $|\psi\rangle$ is supported entirely in $\{z : z_w = x_w\}$. Split $|\psi\rangle = |\psi_0\rangle + |\psi_1\rangle$ onto the orthogonal subspaces $\{z_u = 1 - p\}$ and $\{z_u = p\}$ (valid since $u \ne w$). Then
$$G|\psi\rangle = \underbrace{\bigl(|\psi_0\rangle + \tfrac{1 + si}{2}|\psi_1\rangle\bigr)}_{\text{in } \{z_w = x_w\}} \;+\; \underbrace{\tfrac{1 - si}{2} X_w |\psi_1\rangle}_{\text{in } \{z_w = 1 - x_w\}}.$$
Because $B$ is unitary and never targets $w$, $B$ preserves both subspaces $\{z_w = x_w\}$ and $\{z_w = 1 - x_w\}$ and their $\ell_2$-norms. Thus $(X^m \circ C')|x\rangle$ has total probability $\|\psi_0\|^2 + \frac{1}{2}\|\psi_1\|^2$ on $\{y_w = x_w \oplus m_w\}$ and $\frac{1}{2}\|\psi_1\|^2$ on $\{y_w = 1 - x_w \oplus m_w\}$. Since $(X^m \circ C')|x\rangle$ is a single computational basis state (up to phase), one of these two probabilities must vanish; since $\|\psi_0\|^2 + \frac{1}{2}\|\psi_1\|^2 \ge \frac{1}{2}(\|\psi_0\|^2 + \|\psi_1\|^2) = \frac{1}{2} > 0$, we must have $\frac{1}{2}\|\psi_1\|^2 = 0$, i.e., $|\psi_1\rangle = 0$. Therefore $G A |x\rangle = |\psi_0\rangle = A|x\rangle$ for all $x \in \{0, 1\}^n$, so deleting $G$ preserves $(X^m \circ C')|x\rangle$ identically for all $x$. $\square$

Repeatedly apply Lemma 3 to delete any lone-$\mathrm{c}V$ gate from $C'$; let $C''$ be the resulting circuit, with $v \le 6$ polarized $\mathrm{c}V/\mathrm{c}V^+$ gates and $c \le 1$ polarized $\mathrm{CNOT}$ gates, such that $X^m \circ C''$ still computes $g_4$ (up to phases) on all $32$ inputs.

Every wire $w \in \{b, c, d, t\} = \{1, 2, 3, 4\}$ of $g_4(a, b, c, d, t)$ depends nontrivially on input $a$ (flipping $a$ changes $(g_4)_w$ at $a=b=c=d=t=0$ for $b, c, d$, and at $a=0, b=1, c=d=t=0$ for $t$). Therefore each of the $4$ wires $\{1, 2, 3, 4\}$ must be targeted by at least one gate of $C''$.

- If $c = 0$, or if $c = 1$ with the `CNOT` targeting wire $a = 0$, then all $4$ wires $\{1, 2, 3, 4\}$ have $0$ `CNOT`s targeting them; by minimality of $C''$ (Lemma 3), each must be targeted by $\ge 2$ $\mathrm{c}V/\mathrm{c}V^+$ gates, forcing $v \ge 8 > 6$, contradiction!
- Therefore $c = 1$, and the single `CNOT` targets some wire $w_0 \in \{1, 2, 3, 4\}$. The remaining $3$ wires $\{1, 2, 3, 4\} \setminus \{w_0\}$ have $0$ `CNOT`s targeting them, so each is targeted by $\ge 2$ $\mathrm{c}V/\mathrm{c}V^+$ gates. Since $3 \cdot 2 = 6 \ge v$, we MUST have:
  1. $v = 6$ (total $7$ gates in $C''$);
  2. wire $a = 0$ is targeted by $0$ gates in $C''$, which forces $m_0 = 0$ (since $(X^m \circ C'')$ computes $(g_4(x))_0 = x_0$, whereas wire $0$ outputs $x_0 \oplus m_0$);
  3. wire $w_0 \in \{1, 2, 3, 4\}$ is targeted by **exactly $1$ `CNOT`** and $0$ $\mathrm{c}V/\mathrm{c}V^+$ gates;
  4. each of the remaining $3$ wires in $\{1, 2, 3, 4\} \setminus \{w_0\}$ is targeted by **exactly $2$ $\mathrm{c}V/\mathrm{c}V^+$ gates** and $0$ `CNOT`s.

There are exactly $4 \times \frac{7!}{2!\,2!\,2!} = 4 \times 630 = 2520$ such target-wire sequences of length $7$.

**Exact $\mathbb{Z}[i]$ Meet-in-the-Middle Elimination (`notes/prove_ncv012.cpp`):**
Split $C'' = R \circ M \circ L$ into the first $3$ gates $L$, middle $1$ gate $M$, and last $3$ gates $R$. Pushing $X^m$ past $R$ and $M$ gives $X^m \circ R \circ M \circ L = R' \circ M' \circ X^m \circ L$, where $R', M'$ have the same targets, controls, and adjoints as $R, M$ and possibly flipped control polarities. Thus $X^m \circ C''$ computes $g_4$ up to phases if and only if, for all $x \in \{0, 1\}^5$,
$$X^m L |x\rangle \propto (M')^{-1} (R')^{-1} |g_4(x)\rangle$$
(proportionality in $\mathbb{C}^*$). Restricting to the three test inputs $x \in \{0, 3, 15\}$ (i.e., $(0,0,0,0,0)$, $(1,1,0,0,0)$, $(1,1,1,1,0)$), we represent amplitudes exactly in $\mathbb{Z}[i]$ (scaling `cV`/`cV+` by $2$, so $2V = (1+i)I + (1-i)X$; entries have magnitude $\le 2^4 = 16$ on each half, so $0 < |z_0|^2 \le 512 < P_1 := 998244353$, guaranteeing $z_0 \not\equiv 0 \pmod{P_1}$ and zero false negatives). Hashing exact normalized ratios $z_j / z_0 \pmod{P_1}$ with $i \equiv 3^{(P_1-1)/4} \pmod{P_1}$ and verifying exact `int64_t` cross-multiplication on every hash hit, `notes/prove_ncv012.cpp` exhaustively tests:
- all $2520$ target sequences ($w_0 \in \{1, 2, 3, 4\}$),
- all $4$ control wires ($c \ne t$) per gate,
- all $2$ polarities ($p \in \{0, 1\}$) per gate,
- all $2$ adjoint choices ($\mathrm{c}V, \mathrm{c}V^+$) per $\mathrm{c}V$-gate,
- all $16$ output masks $m \in \{0, 1\}^5$ with $m_0 = 0$.

Result (including positive control confirming $C^*$ passes exact phase $+1$ on all $32$ inputs and the MITM identity with $x_m = 26$): **`seqs=2520 hits=0 partial_fp=0`**. (Not a single circuit even matches $g_4$ up to arbitrary phases on $\{0, 3, 15\}$.)

Hence no $5$-wire `NCV` circuit with $n_{\mathrm{cV}}(C) \equiv 0 \pmod 3$ computes $g_4$ with `NCV-012` cost $\le 13$. $\square$

---

## Scope Caveats

1. This refutes Maslov–Miller's conjecture for **optimal `NCV-012`** circuits (and trivially for arbitrary non-optimal `NCV` circuits via $\mathrm{CNOT} = \mathrm{c}V^2$), on the $5$-wire ancilla-free reversible function $g_4$.
2. We do not resolve whether $C^*$ is also optimal under `NCV-111` (cost $8$) or `NCV-155` (cost $40$), where $n_{\mathrm{cV}} = 6, n_{\mathrm{C}} = 2$ achieves the same cost $8$ / $40$ and would require checking $2$-`CNOT` circuits.
3. We do not rule out circuits using extra ancilla wires beyond the $5$ wires of $g_4$ (note Lemma 1 still rules out $n_{\mathrm{cV}} = 3$ for any number of clean or dirty ancillas, whereas in Case 4 a $0$-controlled $\mathrm{c}V(z_j, w)$ on a clean $|0\rangle$ ancilla would reduce to a $1$-qubit $V$ gate outside the pure `NCV` library).
