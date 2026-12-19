# Disproof of Klappenecker–Sarvepalli (2007) General Subsystem Singleton Bound Conjecture

**Main Theorem (Negative resolution).** Over **every** non-prime prime power $q = p^m$ ($p$ prime, $m \ge 2$), the conjectured subsystem Singleton bound $k + r \le n - 2d + 2$ fails for explicit additive (non-$\mathbb{F}_q$-linear) Clifford subsystem codes constructed via Theorem `\ref{th:oqecfq}` of Klappenecker–Sarvepalli (`arXiv:quant-ph/0703213v1`). Specifically:

1. **(Smallest integer counterexample, $q = 4, n = 4, d = 2$):** There exists an explicit $\mathbb{F}_2$-additive `[[4, 1, 2, 2]]_4` Clifford subsystem code $Q = A \otimes B \subseteq (\mathbb{C}^4)^{\otimes 4}$ with integer parameters $k = 1$, $r = 2$, $d = 2$ satisfying
   $$k + r = 3 \;>\; 2 = 4 - 2(2) + 2 = n - 2d + 2.$$
2. **(1-error-correcting counterexample, $q = 4, n = 5, d = 3$):** There exists an explicit $\mathbb{F}_2$-additive `((5, 2, 32, 3))_4` Clifford subsystem code with $k = \frac{1}{2}$, $r = \frac{5}{2}$, $d = 3$ ($\lfloor(d-1)/2\rfloor = 1$), satisfying $k + r = 3 > 1 = 5 - 2(3) + 2$.
3. **(All non-prime prime powers $q = p^m$, $m \ge 2$, and all $d \ge 2$):**
   - For $d = 2$ and every $q = p^m$ ($p$ prime, $m \ge 2$), there exists an explicit $\mathbb{F}_p$-additive $((4, p^2, p^{4(m-1)}, 2))_q$ Clifford subsystem code with $k + r = 4 - \frac{2}{m} \ge 3 > 2 = n - 2d + 2$.
   - For every integer $d \ge 2$, every prime $p \ge 2d - 1$, and every $m \ge 2$ ($q = p^m$), there exists an explicit $\mathbb{F}_p$-additive $((p, p^{p - 2d + 2}, p^{(m-1)p}, d))_q$ Clifford subsystem code with
     $$k + r = p - \frac{2d - 2}{m} = (n - 2d + 2) + \frac{m - 1}{m}(2d - 2) \;>\; n - 2d + 2,$$
     giving an unbounded additive violation $\frac{m - 1}{m}(2d - 2) \to \infty$ as $d \to \infty$.

*(Remark: The proofs of Klappenecker–Sarvepalli establish $k + r \le n - 2d + 2$ for all pure Clifford subsystem codes and all $\mathbb{F}_q$-linear Clifford subsystem codes, hence all Clifford subsystem codes over prime alphabets $q = p$. Our counterexamples are impure, $\mathbb{F}_p$-additive, and non-$\mathbb{F}_q$-linear over $q = p^m$ ($m \ge 2$), directly refuting their unqualified conjecture for additive and general subsystem codes. The case of non-additive subsystem codes over a **prime** alphabet $q = p$ remains open.)*

---

## 1. Trace-Dual Lifting Lemma

Let $p$ be a prime, $m \ge 2$ an integer, and $q = p^m$. Recall that the trace map $\operatorname{tr}_{q/p} : \mathbb{F}_q \to \mathbb{F}_p$, $\operatorname{tr}_{q/p}(u) = \sum_{t=0}^{m-1} u^{p^t}$, is a nonzero $\mathbb{F}_p$-linear functional (its polynomial has degree $p^{m-1} < q$, so it cannot vanish on all of $\mathbb{F}_q$). Hence the bilinear pairing $(u, v) \mapsto \operatorname{tr}_{q/p}(uv)$ is non-degenerate: if $u \neq 0$, then $uv$ ranges over all of $\mathbb{F}_q$, so $\operatorname{tr}_{q/p}(uv) \neq 0$ for some $v \in \mathbb{F}_q$. Therefore, for any $\mathbb{F}_p$-basis $(e_0, \dots, e_{m-1})$ of $\mathbb{F}_q$, there exists a unique **trace-dual basis** $(f_0, \dots, f_{m-1})$ of $\mathbb{F}_q$ satisfying
$$
\operatorname{tr}_{q/p}(e_s f_t) = \delta_{st} \qquad \text{for all } 0 \le s, t \le m - 1.
$$
Expand each vector $(a \mid b) \in \mathbb{F}_q^{2n}$ uniquely in these bases as
$$
a_j = \sum_{s=0}^{m-1} a_j^{(s)} e_s, \qquad
b_j = \sum_{s=0}^{m-1} b_j^{(s)} f_s \qquad \bigl(a_j^{(s)}, b_j^{(s)} \in \mathbb{F}_p,\; 1 \le j \le n\bigr).
$$
Let $a^{(s)} = (a_1^{(s)}, \dots, a_n^{(s)}) \in \mathbb{F}_p^n$ and $b^{(s)} = (b_1^{(s)}, \dots, b_n^{(s)}) \in \mathbb{F}_p^n$.

**Lemma 1 (Orthogonal splitting and lifting).** Under the $\mathbb{F}_p$-linear bijection $\phi : \mathbb{F}_q^{2n} \xrightarrow{\sim} (\mathbb{F}_p^{2n})^m$, $\phi(a \mid b) = \bigl((a^{(0)} \mid b^{(0)}), \dots, (a^{(m-1)} \mid b^{(m-1)})\bigr)$:
1. The trace-symplectic inner product on $\mathbb{F}_q^{2n}$ splits as the direct sum of $m$ standard $\mathbb{F}_p$-symplectic inner products:
   $$\langle (a \mid b) \mid (\tilde{a} \mid \tilde{b}) \rangle_t = \operatorname{tr}_{q/p}\!\left(\sum_{j=1}^n (\tilde{a}_j b_j - a_j \tilde{b}_j)\right) = \sum_{s=0}^{m-1} \langle (a^{(s)} \mid b^{(s)}) \mid (\tilde{a}^{(s)} \mid \tilde{b}^{(s)}) \rangle_s,$$
   where $\langle (u \mid v) \mid (\tilde{u} \mid \tilde{v}) \rangle_s = \tilde{u} \cdot v - u \cdot \tilde{v} \in \mathbb{F}_p$.
2. For every $(a \mid b) \in \mathbb{F}_q^{2n}$, $\operatorname{swt}_q(a \mid b) \ge \operatorname{swt}_p(a^{(0)} \mid b^{(0)})$, with equality whenever $(a^{(s)} \mid b^{(s)}) = (0 \mid 0)$ for all $1 \le s \le m - 1$.
3. Let $C_0 \subseteq \mathbb{F}_p^{2n}$ be any symplectic self-orthogonal additive subgroup ($C_0 \subseteq C_0^{\perp_s}$) of size $|C_0| = p^{n - k_0}$ with $k_0 \ge 1$ and $d := \operatorname{swt}_p(C_0^{\perp_s} \setminus C_0)$. Define the nonempty additive subcode
   $$C := \phi^{-1}\!\bigl(C_0 \times (\mathbb{F}_p^{2n})^{m-1}\bigr) \subseteq \mathbb{F}_q^{2n}.$$
   Then $C$ defines (via Theorem `\ref{th:oqecfq}`) an additive Clifford subsystem code over $\mathbb{F}_q$ with parameters
   $$n, \qquad K = \dim A = p^{k_0} \;\;(k = k_0 / m), \qquad R = \dim B = p^{(m-1)n} \;\;(r = (m-1)n / m), \qquad \text{exact distance } d.$$

*Proof.*
1. By $\mathbb{F}_p$-linearity of $\operatorname{tr}_{q/p}$ and $\operatorname{tr}_{q/p}(e_s f_t) = \delta_{st}$,
   $$\operatorname{tr}_{q/p}(\tilde{a}_j b_j) = \sum_{s,t=0}^{m-1} \tilde{a}_j^{(s)} b_j^{(t)} \operatorname{tr}_{q/p}(e_s f_t) = \sum_{s=0}^{m-1} \tilde{a}_j^{(s)} b_j^{(s)},$$
   and similarly $\operatorname{tr}_{q/p}(a_j \tilde{b}_j) = \sum_{s=0}^{m-1} a_j^{(s)} \tilde{b}_j^{(s)}$. Subtracting and summing over $j \in [n]$ gives (1).
2. Because $(e_s)$ and $(f_s)$ are $\mathbb{F}_p$-bases of $\mathbb{F}_q$, $(a_j, b_j) = (0, 0)$ iff $(a_j^{(s)}, b_j^{(s)}) = (0, 0)$ for all $0 \le s \le m - 1$. In particular, $(a_j^{(0)}, b_j^{(0)}) \neq (0, 0)$ implies $(a_j, b_j) \neq (0, 0)$, giving $\operatorname{swt}_q(a \mid b) \ge \operatorname{swt}_p(a^{(0)} \mid b^{(0)})$, with equality when $(a_j^{(s)}, b_j^{(s)}) = (0, 0)$ for all $s \ge 1$.
3. Because $\phi$ is a group isomorphism and $C_0 \times (\mathbb{F}_p^{2n})^{m-1}$ is a nonempty additive subgroup of $(\mathbb{F}_p^{2n})^m$, $C$ is a nonzero additive subcode of $\mathbb{F}_q^{2n}$ (since $m \ge 2$ and $n \ge 1$, $|C| \ge p^{2n} > 1$) of size
   $$x := |C| = |C_0| \cdot (p^{2n})^{m-1} = p^{2mn - n - k_0}.$$
   Since the standard symplectic form on $\mathbb{F}_p^{2n}$ is non-degenerate, $(\mathbb{F}_p^{2n})^{\perp_s} = \{(0 \mid 0)\}$. By (1),
   $$C^{\perp_t} = \phi^{-1}\!\bigl(C_0^{\perp_s} \times \{(0 \mid 0)\}^{m-1}\bigr).$$
   Since $C_0 \subseteq C_0^{\perp_s}$, it follows that
   $$D := C \cap C^{\perp_t} = \phi^{-1}\!\bigl(C_0 \times \{(0 \mid 0)\}^{m-1}\bigr), \qquad y := |D| = |C_0| = p^{n - k_0}.$$
   Taking the trace-symplectic dual again using (1) and $\{(0 \mid 0)\}^{\perp_s} = \mathbb{F}_p^{2n}$ yields
   $$D^{\perp_t} = \phi^{-1}\!\bigl(C_0^{\perp_s} \times (\mathbb{F}_p^{2n})^{m-1}\bigr).$$
   By non-degeneracy of $\langle \cdot \mid \cdot \rangle_s$, $|C_0^{\perp_s}| = p^{2n} / |C_0| = p^{n + k_0} > p^{n - k_0} = |C_0|$ (since $k_0 \ge 1$), so $D^{\perp_t} \neq C$. By Theorem `\ref{th:oqecfq}`:
   - $K = \dim A = q^n / (xy)^{1/2} = p^{mn} / (p^{2mn - 2k_0})^{1/2} = p^{k_0}$, so $k = \log_q K = k_0 / m$.
   - $R = \dim B = (x/y)^{1/2} = (p^{2(m-1)n})^{1/2} = p^{(m-1)n}$, so $r = \log_q R = (m - 1)n / m$.
   - $D^{\perp_t} - C = \phi^{-1}\!\bigl((C_0^{\perp_s} \setminus C_0) \times (\mathbb{F}_p^{2n})^{m-1}\bigr)$. By (2), every element of $D^{\perp_t} - C$ has $\operatorname{swt}_q \ge d$, and taking $(a^{(0)} \mid b^{(0)}) \in C_0^{\perp_s} \setminus C_0$ of weight $d$ with $(a^{(s)} \mid b^{(s)}) = (0 \mid 0)$ for $s \ge 1$ attains $\operatorname{swt}_q = d$. Hence the exact minimum distance is $d$. $\square$

*(Equivalently in Hilbert space, under the local basis isomorphism $\mathbb{C}^q \cong (\mathbb{C}^p)^{\otimes m}$ mapping $\bigl|\sum_{s=0}^{m-1} u^{(s)} e_s\bigr\rangle \mapsto \bigotimes_{s=0}^{m-1} |u^{(s)}\rangle$, one has $X(a_j) Z(b_j) = \bigotimes_{s=0}^{m-1} X_p(a_j^{(s)}) Z_p(b_j^{(s)})$, so $Q = A \otimes B$ where $A$ is the $[[n, k_0, d]]_p$ stabilizer code on the $0$-th tensor factor of each qudit and $B = (\mathbb{C}^p)^{\otimes (m-1)n}$ is the entire remaining $(m-1)$ tensor factors placed in the gauge subsystem.)*

Notice the parameters violate the conjectured bound whenever $k_0 > n - m(2d - 2)$, or more precisely:
$$k + r - (n - 2d + 2) = \frac{k_0 + (m - 1)n}{m} - (n - 2d + 2) = (2d - 2) - \frac{n - k_0}{m}.$$
Whenever $C_0$ is an MDS stabilizer code ($n - k_0 = 2d - 2$) with $m \ge 2$ and $d \ge 2$, this violation is strictly positive:
$$k + r - (n - 2d + 2) = \frac{m - 1}{m}(2d - 2) > 0.$$

---

## 2. Explicit Counterexamples

### 2.1 Minimal Integer Counterexample: `[[4, 1, 2, 2]]_4` ($q = 4, n = 4, d = 2$)

Let $p = 2$, $m = 2$, $q = 4$, $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ with $\omega^2 = \omega + 1$, and $\operatorname{tr}_{4/2}(u) = u + u^2$ ($\operatorname{tr}(0) = \operatorname{tr}(1) = 0$, $\operatorname{tr}(\omega) = \operatorname{tr}(\omega^2) = 1$). Choose the $\mathbb{F}_2$-basis $(e_0, e_1) = (1, \omega)$; its trace-dual basis is $(f_0, f_1) = (\omega^2, 1)$ since $\operatorname{tr}(1 \cdot \omega^2) = 1$, $\operatorname{tr}(1 \cdot 1) = 0$, $\operatorname{tr}(\omega \cdot \omega^2) = \operatorname{tr}(1) = 0$, $\operatorname{tr}(\omega \cdot 1) = 1$.

Let $n = 4$ and let $C_0 = \operatorname{span}_{\mathbb{F}_2}\{(1,1,1,1 \mid 0,0,0,0),\; (0,0,0,0 \mid 1,1,1,1)\} \subseteq \mathbb{F}_2^8$ (the standard `[[4, 2, 2]]_2` code). Then:
- $C_0$ is isotropic ($1\cdot 1 + 1\cdot 1 + 1\cdot 1 + 1\cdot 1 = 0$ in $\mathbb{F}_2$), $|C_0| = 4 = 2^{4-2}$ ($k_0 = 2$).
- $C_0^{\perp_s} = \{(u \mid v) \in \mathbb{F}_2^8 : \sum_{j=1}^4 u_j = \sum_{j=1}^4 v_j = 0\}$. Every nonzero element of $C_0^{\perp_s}$ has even $\operatorname{wt}(u)$ and even $\operatorname{wt}(v)$, so $\operatorname{swt}_2(u \mid v) \ge 2$; and $(1,1,0,0 \mid 0,0,0,0) \in C_0^{\perp_s} \setminus C_0$ has $\operatorname{swt}_2 = 2$. Hence $d = 2$.

Applying Lemma 1 produces an $\mathbb{F}_2$-additive subcode $C \subseteq \mathbb{F}_4^8$ with $|C| = 4^5 = 1024$, $|D| = 4^1 = 4$, $|D^{\perp_t}| = 4^7 = 16384$, defining a Clifford subsystem code with exact integer parameters:
$$[[4, 1, 2, 2]]_4 \qquad (K = 4^1 = 4,\; R = 4^2 = 16,\; k = 1,\; r = 2,\; d = 2).$$
This violates the conjectured bound:
$$k + r = 1 + 2 = 3 \;>\; 2 = 4 - 2(2) + 2 = n - 2d + 2.$$
*(Note: $C$ is not $\mathbb{F}_4$-linear because $(0,0,0,0 \mid 1,0,0,0) \in C$ has $a^{(1)} = 0, b^{(1)} = (1,0,0,0)$, whereas multiplying by $\omega$ sends $b_1 = 1 = f_1$ to $\omega = f_0 + f_1$, giving $b^{(0)} = (1,0,0,0) \notin \operatorname{span}\{(0,0,0,0),(1,1,1,1)\}$, so $\omega \cdot (0,0,0,0 \mid 1,0,0,0) \notin C$. It is also impure — pure to $1$ — since $(0,0,0,0 \mid 1,0,0,0) \in C$ has $\operatorname{swt}_4 = 1 < d = 2$.)*

### 2.2 Error-Correcting Counterexample ($d = 3$): `((5, 2, 32, 3))_4`

Take $p = 2$, $m = 2$, $q = 4$, $n = 5$, and let $C_0 \subseteq \mathbb{F}_2^{10}$ be the standard `[[5, 1, 3]]_2` stabilizer code generated by the four cyclic shifts of $XZZXI$:
$$(10010 \mid 01100),\quad (01001 \mid 00110),\quad (10100 \mid 00011),\quad (01010 \mid 10001).$$
All generators pairwise commute under $\langle \cdot \mid \cdot \rangle_s$, $|C_0| = 2^4 = 2^{5-1}$ ($k_0 = 1$), and $\operatorname{swt}_2(C_0^{\perp_s} \setminus C_0) = 3$. Applying Lemma 1 yields an $\mathbb{F}_2$-additive Clifford subsystem code `((5, 2, 32, 3))_4` with $k = 1/2$, $r = 5/2$, $d = 3$ (correcting any single-ququart error, since $\lfloor (d-1)/2 \rfloor = 1$), satisfying
$$k + r = \frac{1}{2} + \frac{5}{2} = 3 \;>\; 1 = 5 - 2(3) + 2 = n - 2d + 2.$$

### 2.3 All Non-Prime Prime Powers $q = p^m$ ($m \ge 2$) and All $d \ge 2$

1. **Every $q = p^m$ ($p$ prime, $m \ge 2$) at $n = 4, d = 2$:**
   Define $C_0 = \operatorname{span}_{\mathbb{F}_p}\{(1,1,1,1 \mid 0,0,0,0),\; (0,0,0,0 \mid 1,1,-1,-1)\} \subseteq \mathbb{F}_p^8$. These two vectors are linearly independent and symplectically orthogonal since $1 + 1 - 1 - 1 = 0$ in $\mathbb{F}_p$ for every prime $p$ (including $p = 2$). So $|C_0| = p^2$ ($k_0 = 2$). Its symplectic dual is
   $$C_0^{\perp_s} = \{(u \mid v) \in \mathbb{F}_p^8 : u_1 + u_2 - u_3 - u_4 = 0,\; v_1 + v_2 + v_3 + v_4 = 0\}.$$
   If $\operatorname{swt}_p(u \mid v) = 1$ with unique active coordinate $j$, then $\pm u_j = 0$ and $v_j = 0$, forcing $u_j = v_j = 0$, contradiction. Moreover, $(1,-1,0,0 \mid 0,0,0,0) \in C_0^{\perp_s} \setminus C_0$ has $\operatorname{swt}_p = 2$. Thus $C_0$ is an exact $[[4, 2, 2]]_p$ stabilizer code for every prime $p$. By Lemma 1, lifting to $q = p^m$ ($m \ge 2$) gives an additive $((4, p^2, p^{4(m-1)}, 2))_q$ Clifford subsystem code with
   $$k + r = \frac{2}{m} + \frac{4(m - 1)}{m} = 4 - \frac{2}{m} \;\ge\; 3 \;>\; 2 = 4 - 2(2) + 2.$$

2. **Every distance $d \ge 2$, every prime $p \ge 2d - 1$, and every $m \ge 2$ ($q = p^m$):**
   Let $\mathcal{P}_t = \{f(T) \in \mathbb{F}_p[T] : \deg f \le t\}$ and define the evaluation map $\operatorname{ev} : \mathbb{F}_p[T] \to \mathbb{F}_p^p$, $\operatorname{ev}(f) = (f(\alpha))_{\alpha \in \mathbb{F}_p}$ (in a fixed ordering of $\mathbb{F}_p$). Set $L = \operatorname{ev}(\mathcal{P}_{d-2})$ and $M = \operatorname{ev}(\mathcal{P}_{p-d})$.
   - Since $0 \le d - 2 < p - d < p$ (as $p \ge 2d - 1$), $\operatorname{ev}$ is injective on both $\mathcal{P}_{d-2}$ and $\mathcal{P}_{p-d}$ (a nonzero polynomial of degree $< p$ has fewer than $p$ roots in $\mathbb{F}_p$), giving $L \subsetneq M$, $\dim_{\mathbb{F}_p} L = d - 1$, and $\dim_{\mathbb{F}_p} M = p - d + 1$.
   - For every integer $0 \le s \le p - 2$, $\sum_{\alpha \in \mathbb{F}_p} \alpha^s = 0$ in $\mathbb{F}_p$: for $s = 0$ the sum is $p \equiv 0$; for $1 \le s \le p - 2$, pick a generator $g$ of $\mathbb{F}_p^\times$, so $g^s \neq 1$ and re-indexing $\alpha \mapsto g\alpha$ gives $(g^s - 1)\sum_{\alpha \in \mathbb{F}_p} \alpha^s = 0$.
   - For any $f \in \mathcal{P}_{d-2}$ and $h \in \mathcal{P}_{p-d}$, $\deg(fh) \le (d - 2) + (p - d) = p - 2$, so $\operatorname{ev}(f) \cdot \operatorname{ev}(h) = \sum_{\alpha \in \mathbb{F}_p} (fh)(\alpha) = 0$. Thus $M \subseteq L^\perp$, and since $\dim M = p - d + 1 = p - \dim L = \dim L^\perp$, we have $M = L^\perp$. In particular, $L \subsetneq L^\perp$.
   - Set $C_0 = L \times L \subseteq \mathbb{F}_p^{2p}$. Then $C_0^{\perp_s} = L^\perp \times L^\perp = M \times M \supsetneq C_0$, $|C_0| = p^{2d-2}$ ($k_0 = p - 2d + 2 \ge 1$). Every nonzero $(u \mid v) \in M \times M$ has some nonzero coordinate $u = \operatorname{ev}(h)$ or $v = \operatorname{ev}(h)$ with $0 \neq h \in \mathcal{P}_{p-d}$; since $h$ has at most $p - d$ roots in $\mathbb{F}_p$, $\operatorname{swt}_p(u \mid v) \ge \operatorname{wt}(h) \ge p - (p - d) = d$. Equality is attained by taking $h(T) = \prod_{j=1}^{p-d} (T - \alpha_j)$ for $p - d$ distinct $\alpha_j \in \mathbb{F}_p$, giving $\operatorname{ev}(h) \in M \setminus L$ (since $\deg h = p - d > d - 2$) and $\operatorname{swt}_p(\operatorname{ev}(h) \mid 0) = d$. Thus $C_0$ is an exact $[[p, p - 2d + 2, d]]_p$ stabilizer code.
   - Applying Lemma 1 for any $m \ge 2$ ($q = p^m$) yields an $\mathbb{F}_p$-additive $((p, p^{p - 2d + 2}, p^{(m-1)p}, d))_q$ Clifford subsystem code with
     $$k + r = \frac{p - 2d + 2}{m} + \frac{(m - 1)p}{m} = p - \frac{2d - 2}{m} = (p - 2d + 2) + \frac{m - 1}{m}(2d - 2) \;>\; p - 2d + 2.$$
   - Since $m \ge 2$, the additive excess $\frac{m - 1}{m}(2d - 2) \ge d - 1$ grows without bound as $d \to \infty$. $\square$

*(Remark on composite non-prime-power alphabets: For any composite $q = p \cdot s$ with $p$ prime and $s \ge 2$, replacing the second tensor factor with $(\mathbb{C}^s)^{\otimes n}$ inside $(\mathbb{C}^q)^{\otimes n} \cong (\mathbb{C}^p \otimes \mathbb{C}^s)^{\otimes n}$ and lifting $[[4, 2, 2]]_p$ gives a valid subsystem code $Q = A \otimes B$ with $K = p^2$, $R = s^{4}$, $d = 2$, and $\log_q(KR) = 4 - 2\log_q p > 2 = n - 2d + 2$.)*
