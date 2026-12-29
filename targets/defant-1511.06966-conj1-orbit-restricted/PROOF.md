# Proof of Conjecture `\ref{Conj1}` of Defant (`arXiv:1511.06966v4`, *Discrete Mathematics* **341**(9):2367–2379, 2018)

## Statement

Fix any integer $m \ge 2$. Let $f_m, (1+f)_m : (\mathbb{Z}/m\mathbb{Z})^3 \to \mathbb{Z}/m\mathbb{Z}$ be defined by
$$f_m(x_1, x_2, x_3) = x_1 + x_2 + x_3, \qquad (1+f)_m(x_1, x_2, x_3) = 1 + x_1 + x_2 + x_3$$
in $\mathbb{Z}/m\mathbb{Z}$. For each integer $n \ge 3$, let $C_n$ be the cycle graph on vertices $v_1, \dots, v_n$ with $v_i$ adjacent to $v_j$ iff $i - j \equiv \pm 1 \pmod n$, and let $F_{m,n} = [C_n, f_m, \mathrm{id}]$ and $G_{m,n} = [C_n, (1+f)_m, \mathrm{id}]$ be the sequential dynamical system (SDS) maps on $(\mathbb{Z}/m\mathbb{Z})^n$ with identity update order $\mathrm{id} = 12\cdots n$.

**Theorem (Conjecture `\ref{Conj1}`).** For every integer $m \ge 2$, the collections $\{F_{m,n}\}_{n \ge 3}$ and $\{G_{m,n}\}_{n \ge 3}$ are each orbit-restricted; in fact, for every integer $r \ge 1$, every integer $n \ge 3$, and every $T \in \{F_{m,n}, G_{m,n}\}$,
$$0 \le |\mathrm{Per}_r(T)| \le |\mathrm{Per}_1(T^r)| \le m^{2r},$$
so $\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\}$ and $\mathcal{R}_r(\{G_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\}$ are finite.

---

## Proof

Fix an integer $m \ge 2$, a constant $c \in \{0, 1\}$, and a positive integer $r \ge 1$. For any integer $n \ge 3$, write $T = T_{m,n,c} = [C_n, g_{m,c}, \mathrm{id}]$ on $(\mathbb{Z}/m\mathbb{Z})^n$, where $g_{m,c}(a, b, d) = c + a + b + d \in \mathbb{Z}/m\mathbb{Z}$. Thus $T_{m,n,0} = F_{m,n}$ and $T_{m,n,1} = G_{m,n}$.

Let $x \in \mathrm{Per}_1(T^r)$, i.e., $T^r(x) = x$. For each $t \in \{0, 1, \dots, r\}$, denote
$$x^{(t)} = T^t(x) = \bigl(x^{(t)}_1, x^{(t)}_2, \dots, x^{(t)}_n\bigr) \in (\mathbb{Z}/m\mathbb{Z})^n.$$
Because $x^{(r)} = T^r(x) = x = x^{(0)}$, the tuple $x^{(t)}$ is well-defined for $t \in \mathbb{Z}/r\mathbb{Z}$.

### Step 1: Interior sequential update recurrence

Let $t \in \{0, 1, \dots, r-1\}$ and let $i \in \{2, \dots, n-1\}$. (This set is nonempty because $n \ge 3$.) By definition, $T = F_{v_n} \circ \cdots \circ F_{v_2} \circ F_{v_1}$, where $F_{v_j}$ replaces coordinate $j$ with $g_{m,c}$ applied to the current states of $v_j$ and its two neighbors in $C_n$, leaving all other coordinates unchanged.

At the moment $F_{v_i}$ is applied to compute $x^{(t+1)} = T(x^{(t)})$:
1. Vertices $v_1, \dots, v_{i-1}$ have already been updated to their new states $x^{(t+1)}_1, \dots, x^{(t+1)}_{i-1}$.
2. Vertices $v_i, \dots, v_n$ have not yet been updated and still hold their previous states $x^{(t)}_i, \dots, x^{(t)}_n$.
3. Because $2 \le i \le n-1$, the two neighbors of $v_i$ in $C_n$ are precisely $v_{i-1}$ (with $1 \le i-1 < i$) and $v_{i+1}$ (with $i < i+1 \le n$). No wraparound occurs.
4. Subsequent local updates $F_{v_{i+1}}, \dots, F_{v_n}$ do not alter coordinate $i$.

Since $g_{m,c}$ is symmetric and $(\mathbb{Z}/m\mathbb{Z}, +)$ is an abelian group, it follows that
$$x^{(t+1)}_i = c + x^{(t+1)}_{i-1} + x^{(t)}_i + x^{(t)}_{i+1} \qquad \text{in } \mathbb{Z}/m\mathbb{Z}.$$
Rearranging in $(\mathbb{Z}/m\mathbb{Z}, +)$ (which requires only subtraction modulo $m$, with no assumption that $m$ is prime or that any element is invertible under multiplication) yields
\begin{equation}\tag{1}
x^{(t)}_{i+1} = x^{(t+1)}_i - x^{(t+1)}_{i-1} - x^{(t)}_i - c \qquad \text{in } \mathbb{Z}/m\mathbb{Z}
\end{equation}
for all $i \in \{2, \dots, n-1\}$ and all $t \in \mathbb{Z}/r\mathbb{Z}$ (using $x^{(r)}_j = x^{(0)}_j$ for $t = r-1$).

### Step 2: Injectivity of the two-vertex orbit trace

Define the map $\Phi : \mathrm{Per}_1(T^r) \to (\mathbb{Z}/m\mathbb{Z})^{2r}$ by
$$\Phi(x) = \bigl(x^{(0)}_1, x^{(1)}_1, \dots, x^{(r-1)}_1,\; x^{(0)}_2, x^{(1)}_2, \dots, x^{(r-1)}_2\bigr).$$

We claim that $\Phi$ is injective. Suppose $x, y \in \mathrm{Per}_1(T^r)$ satisfy $\Phi(x) = \Phi(y)$, and write $x^{(t)} = T^t(x)$ and $y^{(t)} = T^t(y)$ with superscripts indexed in $\mathbb{Z}/r\mathbb{Z}$. We prove by strong induction on $j \in \{1, 2, \dots, n\}$ that
$$x^{(t)}_j = y^{(t)}_j \qquad \text{for all } t \in \mathbb{Z}/r\mathbb{Z}.$$

- **Base cases ($j = 1$ and $j = 2$):** Since $\Phi(x) = \Phi(y)$, we have $x^{(t)}_1 = y^{(t)}_1$ and $x^{(t)}_2 = y^{(t)}_2$ for every $t \in \{0, 1, \dots, r-1\}$, and hence for all $t \in \mathbb{Z}/r\mathbb{Z}$ (as $x^{(r)} = x^{(0)}$ and $y^{(r)} = y^{(0)}$).
- **Inductive step:** Let $j \in \{3, \dots, n\}$, and assume the claim holds for all indices strictly smaller than $j$. Set $i = j - 1 \in \{2, \dots, n-1\}$. By the induction hypothesis, $x^{(s)}_{i-1} = y^{(s)}_{i-1}$ and $x^{(s)}_i = y^{(s)}_i$ for every $s \in \mathbb{Z}/r\mathbb{Z}$. Applying $(1)$ to both $x$ and $y$, we obtain, for every $t \in \mathbb{Z}/r\mathbb{Z}$,
  $$x^{(t)}_j = x^{(t)}_{i+1} = x^{(t+1)}_i - x^{(t+1)}_{i-1} - x^{(t)}_i - c = y^{(t+1)}_i - y^{(t+1)}_{i-1} - y^{(t)}_i - c = y^{(t)}_{i+1} = y^{(t)}_j.$$

This completes the induction. Evaluating at $t = 0$ yields $x_j = x^{(0)}_j = y^{(0)}_j = y_j$ for all $j \in \{1, \dots, n\}$, so $x = y$. Thus $\Phi$ is injective.

### Step 3: Finiteness of $\mathcal{R}_r$

Since $\Phi : \mathrm{Per}_1(T^r) \to (\mathbb{Z}/m\mathbb{Z})^{2r}$ is injective,
$$|\mathrm{Per}_1(T^r)| \le |(\mathbb{Z}/m\mathbb{Z})^{2r}| = m^{2r}.$$
Every periodic point of $T$ of minimal period $r$ satisfies $T^r(x) = x$, so $\mathrm{Per}_r(T) \subseteq \mathrm{Per}_1(T^r)$. Therefore, for every integer $n \ge 3$,
$$0 \le |\mathrm{Per}_r(T_{m,n,c})| \le |\mathrm{Per}_1(T_{m,n,c}^r)| \le m^{2r}.$$
Because this bound $m^{2r}$ is independent of $n$, we have
$$\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\} \quad \text{and} \quad \mathcal{R}_r(\{G_{m,n}\}_{n \ge 3}) \subseteq \{0, 1, \dots, m^{2r}\}.$$
Both sets are finite for every positive integer $r$. Hence $\{F_{m,n}\}_{n \ge 3}$ and $\{G_{m,n}\}_{n \ge 3}$ are each orbit-restricted for every integer $m \ge 2$. $\square$

---

## Remarks

1. **No ring/field structure needed:** The proof uses only the abelian group structure of $(\mathbb{Z}/m\mathbb{Z}, +)$, so it applies uniformly to prime and composite $m \ge 2$ alike. In fact, the identical argument proves $|\mathrm{Per}_1(T^r)| \le m^{2r}$ for any mixed assignment of vertex functions $f_{v_i} \in \{f_m, (1+f)_m\}$ (replace $c$ in $(1)$ by $c_i \in \{0, 1\}$), and for any abelian group $(A, +)$ of finite order $|A|$ with bound $|A|^{2r}$.
2. **Sharpness of the bound $m^{2r}$:** The upper bound $|\mathrm{Per}_1(T^r)| \le m^{2r}$ is attained at $n = 4, r = 1, c = 0$ for every $m \ge 2$ (specifically, $(x_1, x_2, x_3, x_4) \in (\mathbb{Z}/m\mathbb{Z})^4$ is a fixed point of $F_{m,4}$ iff $x_3 = -x_1$ and $x_4 = -x_2$, giving $m^2$ fixed points: $F_{m,4}(a, b, -a, -b)$ updates $v_1 \mapsto -b + a + b = a$, $v_2 \mapsto a + b - a = b$, $v_3 \mapsto b - a - b = -a$, $v_4 \mapsto -a - b + a = -b$), and at $m = 3, n = 4, r = 2, c = 0$, where $F_{3,4}^2 = \mathrm{id}$ so $|\mathrm{Per}_1(F_{3,4}^2)| = 3^4 = 81 = m^{2r}$ (checked in `verify.py`).
3. **Out-of-scope conjectures:** Conjecture `\ref{Conj2}` is not claimed here; Conjecture `\ref{Conj3}` is settled separately in `targets/defant-1511.06966-conj3-period-divisibility/`.
