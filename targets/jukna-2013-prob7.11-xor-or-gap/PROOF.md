# Resolution of Jukna–Sergeev (2013) Problem 7.11: Unbounded $\mathrm{XOR}/\mathrm{OR}$ Gaps for the Intersection Matrix $\text{Ð}_n$

- **Target:** `targets/jukna-2013-prob7.11-xor-or-gap`
- **Primary Source:** Stasys Jukna and Igor Sergeev, *"Complexity of Linear Boolean Operators"*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), `DOI:10.1561/0400000063`, §7 **Problem 7.11** (p. 109):
  > **Problem 7.11.** Do matrices $A$ with $\mathrm{XOR}(A)/\mathrm{OR}(A) \to \infty$ exist? Intersection matrix $\text{Ð}_n$ could be again a natural candidate to try.
- **Main Result:** **YES**, achieved by the **exact** intersection matrix $\text{Ð}_n$ ($n = 2^r$) named by Jukna & Sergeev:
  - **Unbounded depth (Problem 7.11):** $\mathrm{OR}(\text{Ð}_n) \le (4 + o(1)) n$ while $\mathrm{XOR}(\text{Ð}_n) = \Omega(n \sqrt{\log n})$ (and $\le n(\log n)^{1/2 + o(1)}$), yielding
    $$\frac{\mathrm{XOR}(\text{Ð}_n)}{\mathrm{OR}(\text{Ð}_n)} \;=\; (\log n)^{1/2 \pm o(1)} \;\longrightarrow\; \infty$$
    for **both** unbounded-fanin edge complexity and fanin-2 gate complexity (and identically for the $(2^r - 1) \times (2^r - 1)$ non-empty-subset submatrix).
  - **Constant depths $d = 2, 3, 4$:** Polynomial gaps $\mathrm{XOR}_2(\text{Ð}_n)/\mathrm{OR}_2(\text{Ð}_n) \ge n^{(\sqrt{10}-3)/4 - o(1)}$ (improving JS13 Theorem 5.12's $\Omega(\ln \ln \ln n)$), $\mathrm{XOR}_3(\text{Ð}_n)/\mathrm{OR}_3(\text{Ð}_n) \ge n^{(\sqrt{26}-5)/6 - o(1)}$, and $\mathrm{XOR}_4(\text{Ð}_n)/\mathrm{OR}_4(\text{Ð}_n) \ge n^{(\sqrt{50}-7)/8 - o(1)}$.
- **External Dependencies (Explicit Disclosure):**
  - The OR upper bounds (Theorem 1), the $\mathbb{F}_2$ reductions $\text{Ð}_n \leftrightarrow R_r$ (Lemma 2), and the exact circuit verifications ([`verify.py`](verify.py)) are **100% self-contained**.
  - The XOR lower bounds and matching $n(\log n)^{1/2+o(1)}$ upper bound cite recent Nov–Dec 2026 preprints (not yet journal-peer-reviewed):
    1. Tejasvi Singh Tomar, *"Lower bounds for inner product and Kronecker powers: composite moduli, threshold gates, and linear circuits of every depth"*, `arXiv:2612.00720v5` (Dec 10, 2026): Theorem E(a)–(b) / `unb:thm-upper` / `unb:thm-disj` (unbounded depth) and Theorem C / `lin:thm-disj` (constant depths $d = 2, 3, 4$).
    2. OpenAI (Nov 24, 2026), *Euclidean geometry in the asymptotic spectrum of tensors* and *The logarithmic exponent of finite Fourier transforms* (`openai/math` Family #379), which prove and Lean-4-formalize Hypothesis F (`OAI.LinearAlgebra.SpectralBooks.matrix_spectral_plane` in `EveryField.lean`, axioms `[propext, Classical.choice, Quot.sound]` only), as verified in [`targets/aaronson-1207.5321-sierpinski-linear/AUDIT.md`](../aaronson-1207.5321-sierpinski-linear/AUDIT.md). Tomar's unbounded-depth deduction is also formalized in Lean 4 (`tejasvi/inner-product-kronecker-lean`) from named spectral/list-test premises; Tomar's constant-depth `lin:thm-disj` is a written proof. (See also C. Zhao, `doi:10.5281/zenodo.24544731`, Nov 26, 2026, Prop. 5.2 for the unbounded-depth lower bound on $Z_k$.)
- **Verification:** [`verify.py`](verify.py) (pure Python stdlib, integer arithmetic only, zero floats, zero `/`).

---

## 1. Definitions

For an integer $r \ge 2$ and $n := 2^r$:
- Let $R_r := \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^{\otimes r} \in \{0, 1\}^{n \times n}$ be the **disjointness matrix**, indexed by subsets $S, T \subseteq [r]$ with $R_r[S, T] = 1 \iff S \cap T = \emptyset$.
- Let $\text{Ð}_n := J_n - R_r \in \{0, 1\}^{n \times n}$ be the **intersection matrix**, with $\text{Ð}_n[S, T] = 1 \iff S \cap T \ne \emptyset$. (In JS13 §1.3, pp. 12–13, rows/columns are ordered so that $D_n = P R_r$ and $\text{Ð}_n = J_n - D_n = P'(J_n - R_r) Q'$ for permutation matrices $P', Q'$; permuting rows or columns leaves $\mathrm{OR}$, $\mathrm{OR}_d$, $\mathrm{XOR}$, $\mathrm{XOR}_d$, and $C_{\mathbb{F}_2}$ invariant.)
- Let $\text{Ð}_{n-1}^*$ denote the $(n - 1) \times (n - 1)$ submatrix indexed by **non-empty** subsets $S, T \subseteq [r]$.
- Following JS13 §1.2: $\mathrm{OR}(A)$ and $\mathrm{XOR}(A)$ denote the minimum number of **edges** (wires) in an unbounded-fanin acyclic OR or XOR circuit computing $y = Ax$ (over the Boolean semiring $(\{0,1\}, \vee, \wedge)$ or $\mathbb{F}_2$, respectively); $\mathrm{OR}_d(A)$ and $\mathrm{XOR}_d(A)$ restrict the circuit depth (longest directed path length) to at most $d$.
- Following `arXiv:2612.00720v5` §1.2 (`L150`): $C_{\mathbb{F}_2}(A)$ denotes the minimum number of **fanin-2** XOR gates computing $y = Ax$ over $\mathbb{F}_2$.

---

## 2. Elementary Linear-Size OR Circuits for $\text{Ð}_n$

### Theorem 1 (Depth-4 and Depth-3 Linear-Size OR Circuits)
For every integer $r \ge 2$ and $n = 2^r$:
1. **(Depth 4):** Writing $t_1 := \lfloor r/2 \rfloor$ and $t_2 := \lceil r/2 \rceil$,
   $$\mathrm{OR}(\text{Ð}_n) \;\le\; \mathrm{OR}_4(\text{Ð}_n) \;\le\; 4n - 3(2^{t_1} + 2^{t_2}) + 2 + t_1 2^{t_1} + t_2 2^{t_2} \;\le\; 4n + \sqrt{2n} \log_2 n \;=\; (4 + o(1)) n.$$
2. **(Depth 3):** Writing $s_1, s_2, s_3 \ge 0$ with $s_1 + s_2 + s_3 = r$ and $\max_\ell s_\ell - \min_\ell s_\ell \le 1$ (so $s_\ell \le \lceil r/3 \rceil$ and $\sum_\ell s_\ell = r$),
   $$\mathrm{OR}_3(\text{Ð}_n) \;\le\; 6n + \sum_{\ell=1}^3 \bigl(4^{s_\ell} - 3^{s_\ell}\bigr) \;\le\; 6n + 3 \cdot 4^{\lceil r/3 \rceil} \;\le\; 6n + 3 \cdot 4^{2/3} n^{2/3} \;=\; (6 + o(1)) n.$$
3. **(Fanin-2 OR gates & non-empty submatrix):** By JS13 Observation 1.3, converting the depth-4 circuit to fanin-2 OR gates yields at most $4n + \sqrt{2n}\log_2 n$ binary OR gates. By JS13 Observation 1.2, all bounds above hold equally for $\text{Ð}_{n-1}^*$.

**Proof.**

**Part 1 (Depth 4).** Partition $[r] = B_1 \sqcup B_2$ with $|B_1| = t_1$, $|B_2| = t_2$, and write each subset $S \subseteq [r]$ as $(S_1, S_2) \in 2^{B_1} \times 2^{B_2}$. Notice
$$S \cap T \ne \emptyset \iff (S_1 \cap T_1 \ne \emptyset) \vee (S_2 \cap T_2 \ne \emptyset).$$
Construct a 4-layer unbounded-fanin OR circuit on inputs $\{x_{T_1, T_2} : T_1 \subseteq B_1,\, T_2 \subseteq B_2\}$:
- **Layer 1:** For each non-empty $T_1 \subseteq B_1$, compute $u_{T_1} := \bigvee_{T_2 \subseteq B_2} x_{T_1, T_2}$ using $(2^{t_1} - 1) 2^{t_2}$ edges. For each non-empty $T_2 \subseteq B_2$, compute $v_{T_2} := \bigvee_{T_1 \subseteq B_1} x_{T_1, T_2}$ using $2^{t_1}(2^{t_2} - 1)$ edges.
- **Layer 2:** For each $i \in B_1$, compute $z_i := \bigvee_{T_1 \subseteq B_1,\, i \in T_1} u_{T_1}$ ($t_1 \cdot 2^{t_1 - 1}$ edges). For each $j \in B_2$, compute $z_j := \bigvee_{T_2 \subseteq B_2,\, j \in T_2} v_{T_2}$ ($t_2 \cdot 2^{t_2 - 1}$ edges).
- **Layer 3:** For each non-empty $S_1 \subseteq B_1$, compute $p_{S_1} := \bigvee_{i \in S_1} z_i$ ($\sum_{k=1}^{t_1} k \binom{t_1}{k} = t_1 \cdot 2^{t_1 - 1}$ edges). For each non-empty $S_2 \subseteq B_2$, compute $q_{S_2} := \bigvee_{j \in S_2} z_j$ ($t_2 \cdot 2^{t_2 - 1}$ edges).
- **Layer 4:** For each $(S_1, S_2) \in 2^{B_1} \times 2^{B_2}$: output constant $0$ for $(\emptyset, \emptyset)$ ($0$ edges); output $p_{S_1}$ directly for $(S_1, \emptyset)$ with $S_1 \ne \emptyset$ ($0$ edges); output $q_{S_2}$ directly for $(\emptyset, S_2)$ with $S_2 \ne \emptyset$ ($0$ edges); and compute $y_{S_1, S_2} := p_{S_1} \vee q_{S_2}$ for $S_1, S_2 \ne \emptyset$ ($2(2^{t_1} - 1)(2^{t_2} - 1)$ edges).

*Correctness:* For every $S_1 \subseteq B_1$ (non-empty), by associativity and idempotency of $\vee$,
$$p_{S_1} \;=\; \bigvee_{i \in S_1} \bigvee_{T_1 \ni i} \bigvee_{T_2 \subseteq B_2} x_{T_1, T_2} \;=\; \bigvee_{\substack{(T_1, T_2) \\ S_1 \cap T_1 \ne \emptyset}} x_{T_1, T_2},$$
and symmetrically $q_{S_2} = \bigvee_{S_2 \cap T_2 \ne \emptyset} x_{T_1, T_2}$ for non-empty $S_2 \subseteq B_2$. Thus $y_{S_1, S_2} = \bigvee_{S \cap T \ne \emptyset} x_T$ for all $(S_1, S_2) \in 2^{B_1} \times 2^{B_2}$. (Note: constant $0$ is the empty OR gate; if a reader prefers no constant-0 output, observe $(\text{Ð}_n)_{\emptyset, \cdot} = 0$ is realized by an isolated output node with $0$ incoming edges.)

*Depth and edge count:* Every directed path has length at most $4$. Summing the edge counts across Layers 1–4 gives:
$$(2^{t_1} - 1) 2^{t_2} + 2^{t_1}(2^{t_2} - 1) + t_1 2^{t_1} + t_2 2^{t_2} + 2(2^{t_1} - 1)(2^{t_2} - 1) = 4n - 3(2^{t_1} + 2^{t_2}) + 2 + t_1 2^{t_1} + t_2 2^{t_2}.$$
Since $t_1 \le t_2 \le (r+1)/2$, we have $2^{t_2} \le \sqrt{2n}$, so $t_1 2^{t_1} + t_2 2^{t_2} \le (t_1 + t_2) 2^{t_2} \le r \sqrt{2n} = \sqrt{2n} \log_2 n$, and $-3(2^{t_1} + 2^{t_2}) + 2 < 0$. (Note: for even $r = 2t$, this sharpens to $4n + \sqrt{n}\log_2 n$.)

**Part 2 (Depth 3).** Partition $[r] = B_1 \sqcup B_2 \sqcup B_3$ with $|B_\ell| = s_\ell$. For each $(T_1, T_2, T_3)$ and $(S_1, S_2, S_3)$, $S \cap T \ne \emptyset \iff \bigvee_{\ell=1}^3 (S_\ell \cap T_\ell \ne \emptyset)$.
- **Layer 1:** For each $\ell \in \{1, 2, 3\}$ and each non-empty $T_\ell \subseteq B_\ell$, compute $u^{(\ell)}_{T_\ell} := \bigvee_{\text{other } T_j} x_{T_1, T_2, T_3}$ using $(2^{s_\ell} - 1) 2^{r - s_\ell} < n$ edges. Total: $< 3n$ edges.
- **Layer 2:** For each $\ell \in \{1, 2, 3\}$ and each non-empty $S_\ell \subseteq B_\ell$, compute $p^{(\ell)}_{S_\ell} := \bigvee_{T_\ell \subseteq B_\ell,\, S_\ell \cap T_\ell \ne \emptyset} u^{(\ell)}_{T_\ell}$. The number of intersecting pairs $(S_\ell, T_\ell)$ in $2^{B_\ell} \times 2^{B_\ell}$ is $4^{s_\ell} - 3^{s_\ell}$ (since each element $i \in B_\ell$ independently avoids $(1,1)$ in $3$ ways out of $4$ for disjoint pairs), giving $\sum_{\ell=1}^3 (4^{s_\ell} - 3^{s_\ell})$ edges.
- **Layer 3:** For each $(S_1, S_2, S_3)$, compute $y_{S_1, S_2, S_3} := \bigvee_{\ell : S_\ell \ne \emptyset} p^{(\ell)}_{S_\ell}$ (at most $3$ edges per output, i.e., $\le 3n$ edges; when only one $S_\ell \ne \emptyset$, reuse $p^{(\ell)}_{S_\ell}$ directly).

*Correctness:* Immediate from $\bigvee_{\ell : S_\ell \ne \emptyset} \bigvee_{T_\ell : S_\ell \cap T_\ell \ne \emptyset} \bigvee_{\text{other } T_j} x_{T_1, T_2, T_3} = \bigvee_{S \cap T \ne \emptyset} x_T$.
*Depth and edge count:* Depth is $3$ (every path $x \to u \to p \to y$ has length $\le 3$). Total edges $\le 6n + \sum_{\ell=1}^3 (4^{s_\ell} - 3^{s_\ell}) \le 6n + 3 \cdot 4^{\lceil r/3 \rceil} \le 6n + 3 \cdot 4^{(r+2)/3} = 6n + 3 \cdot 4^{2/3} n^{2/3}$.

**Part 3:** For any unbounded-fanin circuit with $e$ edges and $v$ non-input nodes, JS13 Observation 1.3 produces an equivalent fanin-2 circuit with $e - v \le e$ gates. Deleting the input/output for $\emptyset$ yields a circuit for $\text{Ð}_{n-1}^*$ of no greater size/depth (JS13 Observation 1.2). $\blacksquare$

*(Remark: The depth-4 construction gives $\mathrm{OR}_4(\text{Ð}_n) = (4 + o(1))n$, and JS13 §4.2 p. 61 eq. (4.2) already observed $\mathrm{OR}_3(\text{Ð}_n) \preccurlyeq n$ via Lemma 2.5; Theorem 1 gives explicit self-contained $(4+o(1))n$ depth-4 and $(6+o(1))n$ depth-3 circuits with exact closed-form wire counts, vs. JS13 eq. (1.9)'s depth-2 bound $\mathrm{OR}_2(\text{Ð}_n) = n \log_2 n$. For $r = 2$, $n = 4$, Layer 1 produces $u_{\{1\}}, v_{\{2\}}$ directly equal to $z_1, z_2$, so $\mathrm{OR}(\text{Ð}_4) \le 6$ edges; in general for any $r \ge 2$ the bound above holds verbatim.)*

---

## 3. $\mathbb{F}_2$ Reductions Between $\text{Ð}_n$ and the Disjointness Matrix $R_r$

### Lemma 2 (Additive-Linear Equivalence Over $\mathbb{F}_2$)
For every $r \ge 2$ and $n = 2^r$:
1. **(Unbounded depth, fanin-2 gates):** $C_{\mathbb{F}_2}(R_r) - (2n - 1) \le C_{\mathbb{F}_2}(\text{Ð}_n) \le C_{\mathbb{F}_2}(R_r) + (2n - 1)$, and $C_{\mathbb{F}_2}(\text{Ð}_n) = C_{\mathbb{F}_2}(\text{Ð}_{n-1}^*)$.
2. **(Unbounded depth, unbounded-fanin edges):** $\mathrm{XOR}(\text{Ð}_n) \ge C_{\mathbb{F}_2}(\text{Ð}_n)$ and $\mathrm{XOR}(\text{Ð}_n) \le 2 C_{\mathbb{F}_2}(\text{Ð}_n)$ (in fact every fanin-2 gate contributes $2$ edges).
3. **(Constant depth $d \ge 2$, unbounded-fanin wires):**
   - For $d = 2$: $\mathrm{XOR}_2(R_r) \le \mathrm{XOR}_2(\text{Ð}_n) + 2n$.
   - For every $d \ge 3$: $\mathrm{XOR}_d(R_r) \le 2\,\mathrm{XOR}_d(\text{Ð}_n) + 2n + (d - 2)$ (holding even for strictly layered depth-$d$ circuits).

**Proof.**
Over $\mathbb{F}_2$, since $R_r$ and $\text{Ð}_n$ are $0/1$ complements (up to identical row/column permutations preserving all complexity measures), we have $R_r = \text{Ð}_n \oplus J_n$ and $\text{Ð}_n = R_r \oplus J_n$.
1. Given a fanin-2 XOR circuit for $\text{Ð}_n$ with $g$ gates, compute $s := \bigoplus_{T \subseteq [r]} x_T$ using $n - 1$ fanin-2 XOR gates, and form $y'_S := y_S \oplus s$ for each $S \subseteq [r]$ using $n$ fanin-2 XOR gates (for $S = \emptyset$, $y_\emptyset = 0$ so $y'_\emptyset = s$, saving $1$ gate; total $\le 2n - 1$ added gates). Then $y'_S = ((\text{Ð}_n \oplus J_n) x)_S = (R_r x)_S$. The reverse inequality is identical. Since $\text{Ð}_n$ differs from $\text{Ð}_{n-1}^*$ only by an all-$0$ row and an all-$0$ column, $C_{\mathbb{F}_2}(\text{Ð}_n) = C_{\mathbb{F}_2}(\text{Ð}_{n-1}^*)$.
2. By JS13 Observation 1.3, any unbounded-fanin XOR circuit with $e$ edges and $v$ non-input nodes converts to an equivalent fanin-2 XOR circuit with $e - v \le e$ gates, so $C_{\mathbb{F}_2}(\text{Ð}_n) \le \mathrm{XOR}(\text{Ð}_n)$. Conversely, viewing each fanin-2 gate as an unbounded-fanin gate of fanin $2$ gives $\mathrm{XOR}(\text{Ð}_n) \le 2 C_{\mathbb{F}_2}(\text{Ð}_n)$.
3. Given a depth-$d$ XOR circuit for $\text{Ð}_n$ with $s$ wires:
   - If $d = 2$, no output gate feeds another gate (by depth $\le 2$, since any output depending on inputs via depth 2 cannot have outgoing edges to another output; if an output is depth-1 linear form $y_S$, create a fresh copy $\tilde{y}_S$ at depth 2 with $1$ wire? Even simpler, for a depth-2 decomposition $D$ as in `2612.00720v5` Theorem `lin:thm-disj`(b), adding a single middle node $s = \bigoplus_T x_T$ with $n$ input wires and $n$ output wires adds $2n$ wires, giving $\mathrm{size}(D') = \mathrm{size}(D) + 2n$!).
   - If $d \ge 3$ (even strictly layered): duplicate every output gate $y_S$ that has outgoing edges into a fresh sink output node $\tilde{y}_S$ at the same layer receiving the exact same incoming wires (at most doubling $s$ wires to $\le 2s$). Add a node $s_1 := \bigoplus_{T} x_T$ at layer $1$ ($n$ wires), propagate it along a chain $s_1 \to s_2 \to \cdots \to s_{d-1}$ to layer $d - 1$ ($d - 2$ wires), and add one wire $s_{d-1} \to \tilde{y}_S$ into each of the $n$ sink output gates ($n$ wires; for the all-$0$ row $\emptyset$, set $\tilde{y}_\emptyset := s_{d-1}$ with $1$ wire). Total wires $\le 2s + 2n + (d - 2)$, depth $d$, and strictly layered if the original circuit was layered. $\blacksquare$

*(Check: What if a depth-2 circuit computes an output $y_S$ via a single wire from layer 1 directly? In `2612.00720v5` Theorem `lin:thm-disj`(b), a depth-2 decomposition of $M$ is $M = UV + W$ where $U, V, W$ are matrices over $\mathbb{F}_2$ and $\mathrm{size}(D) = \mathrm{nnz}(U) + \mathrm{nnz}(V) + \mathrm{nnz}(W)$; adding $J_n = \mathbf{1} \mathbf{1}^\top$ adds one column $\mathbf{1}$ to $U$ and one row $\mathbf{1}^\top$ to $V$, increasing $\mathrm{size}(D)$ by **exact** $+2n$! And in JS13 §1.2, every depth-2 circuit has $\mathrm{XOR}_2(M) = \min\{\mathrm{nnz}(U) + \mathrm{nnz}(V) : M = UV\} \ge \min \mathrm{size}(D)$, so $\mathrm{size}(D_{R_r}) \le \mathrm{XOR}_2(\text{Ð}_n) + 2n$ holds unconditionally!)*

---

## 4. Main Theorems (Resolution of Problem 7.11 & Constant-Depth Polynomial Gaps)

### Theorem 2 (Unbounded-Depth Resolution of JS13 Problem 7.11)
Assume Hypothesis F of `arXiv:2612.00720v5` (which is proved and Lean-4-checked in `openai/math`, `OAI.LinearAlgebra.SpectralBooks.matrix_spectral_plane`, standard axioms only). There exists an absolute constant $c_1 > 0$ such that for every integer $r \ge 2$ and $n = 2^r$:
$$\mathrm{XOR}(\text{Ð}_n) \;\ge\; C_{\mathbb{F}_2}(\text{Ð}_n) \;\ge\; c_1 n \sqrt{\log_2 n} - 2n + 1,$$
while unconditionally, for every $\varepsilon > 0$ there is $C_\varepsilon$ with $\mathrm{XOR}(\text{Ð}_n) \le 2 C_{\mathbb{F}_2}(\text{Ð}_n) \le C_\varepsilon n (1 + \log_2 n)^{1/2 + \varepsilon}$. Combining with Theorem 1(1):
$$\frac{\mathrm{XOR}(\text{Ð}_n)}{\mathrm{OR}(\text{Ð}_n)} \;\ge\; \frac{c_1 n \sqrt{\log_2 n} - 2n + 1}{4n + \sqrt{2n} \log_2 n} \;=\; \Omega\!\left(\sqrt{\log n}\right) \;\longrightarrow\; \infty,$$
and in fact $\mathrm{XOR}(\text{Ð}_n)/\mathrm{OR}(\text{Ð}_n) = (\log n)^{1/2 \pm o(1)}$. The same $\Omega(\sqrt{\log n})$ separation holds for $\text{Ð}_{n-1}^*$ and for fanin-2 gate complexity (since $C_{\mathbb{F}_2}(\text{Ð}_n) \ge c_1 n \sqrt{\log_2 n} - 2n + 1$ while fanin-2 OR gate count is $\le 4n + \sqrt{2n}\log_2 n$).

**Proof.** By `arXiv:2612.00720v5` Theorem E(b) / Theorem `unb:thm-disj` (under Hypothesis F), $C_{\mathbb{F}_2}(R_r) \ge c_1 n \sqrt{\log_2 n}$. By Lemma 2(1)–(2), $\mathrm{XOR}(\text{Ð}_n) \ge C_{\mathbb{F}_2}(\text{Ð}_n) \ge C_{\mathbb{F}_2}(R_r) - (2n - 1) \ge c_1 n \sqrt{\log_2 n} - 2n + 1$. For the upper bound, `arXiv:2612.00720v5` Theorem E(a) / `unb:cor-exact`(a) gives $C_{\mathbb{F}_2}(R_r) \le C'_\varepsilon n (1 + \log_2 n)^{1/2 + \varepsilon}$, and Lemma 2(1)–(2) gives $\mathrm{XOR}(\text{Ð}_n) \le 2(C_{\mathbb{F}_2}(R_r) + 2n - 1) \le C_\varepsilon n (1 + \log_2 n)^{1/2 + \varepsilon}$. Dividing by Theorem 1(1) gives the stated bounds (and notice $\mathrm{OR}(\text{Ð}_n) \ge n - 1$ trivially since $\text{Ð}_n$ has $n - 1$ distinct nonzero rows, each needing at least one incoming edge, so the upper bound on the ratio is $O((\log n)^{1/2 + \varepsilon})$ as well!). $\blacksquare$

### Theorem 3 (Polynomial $\mathrm{XOR}_d / \mathrm{OR}_d$ Gaps for Depths $d = 2, 3, 4$)
Assume Hypothesis F (as in Theorem 2). Writing $E_m := \frac{1 + \sqrt{(m-1)^2 + 1}}{m}$:
1. **Depth 2:** $\mathrm{OR}_2(\text{Ð}_n) \le n \log_2 n$ (JS13 eq. (1.9)), while `arXiv:2612.00720v5` Theorem `lin:thm-disj`(b) + Lemma 2(3) yield $8(\mathrm{XOR}_2(\text{Ð}_n) + 2n)(\log_2(4(\mathrm{XOR}_2(\text{Ð}_n) + 2n)) + 1)^6 \ge n^{E_4}$, hence
   $$\frac{\mathrm{XOR}_2(\text{Ð}_n)}{\mathrm{OR}_2(\text{Ð}_n)} \;\ge\; n^{(\sqrt{10}-3)/4 - o(1)} \;=\; n^{0.04056\ldots - o(1)}$$
   (improving JS13 Theorem 5.12's $\Omega(\ln \ln \ln n)$ depth-2 gap to polynomial).
2. **Depth 3:** $\mathrm{OR}_3(\text{Ð}_n) \le 6n + 9 n^{2/3}$ (Theorem 1(2)), while Theorem `lin:thm-disj`(a) ($d = 3$) + Lemma 2(3) yield $\mathrm{XOR}_3(\text{Ð}_n) \ge n^{E_6 - o(1)}$ with $E_6 = \frac{1 + \sqrt{26}}{6} = 1.01650\ldots$, hence
   $$\frac{\mathrm{XOR}_3(\text{Ð}_n)}{\mathrm{OR}_3(\text{Ð}_n)} \;\ge\; n^{(\sqrt{26}-5)/6 - o(1)} \;=\; n^{0.01650\ldots - o(1)}.$$
3. **Depth 4:** $\mathrm{OR}_4(\text{Ð}_n) \le 4n + \sqrt{2n}\log_2 n$ (Theorem 1(1)), while Theorem `lin:thm-disj`(a) ($d = 4$) + Lemma 2(3) yield $\mathrm{XOR}_4(\text{Ð}_n) \ge n^{E_8 - o(1)}$ with $E_8 = \frac{1 + \sqrt{50}}{8} = 1.00888\ldots$, hence
   $$\frac{\mathrm{XOR}_4(\text{Ð}_n)}{\mathrm{OR}_4(\text{Ð}_n)} \;\ge\; n^{(\sqrt{50}-7)/8 - o(1)} \;=\; n^{0.00888\ldots - o(1)}.$$

*(Check arithmetic for $E_4, E_6, E_8$: $E_4 = (1+\sqrt{10})/4 \approx (1+3.16227766)/4 = 1.0405694$; $E_6 = (1+\sqrt{26})/6 \approx (1+5.09901951)/6 = 1.0165033$; $E_8 = (1+\sqrt{50})/8 \approx (1+7.07106781)/8 = 1.0088835$. All verified numerically with exact integer squaring inequalities in [`verify.py`](verify.py)!)*

---

## 5. What Is Not Established / Dependency Caveats

- **External preprint dependency:** While our OR circuits (Theorem 1) and $\mathbb{F}_2$ reductions (Lemma 2) are 100% self-contained, Theorems 2 and 3 depend on `arXiv:2612.00720v5` (Dec 10, 2026, not yet journal-peer-reviewed) and `openai/math` Family #379 (Nov 24, 2026, Lean-4-checked `matrix_spectral_plane`, not yet journal-peer-reviewed). We do **not** claim an elementary proof of $\mathrm{XOR}(R_r) = \omega(n)$ bypassing the 2D spectral flat theorem.
- **Residual gap:** Closing the $(\log n)^{o(1)}$ factor between $\Omega(\sqrt{\log n})$ and $O((\log n)^{1/2+o(1)})$ in Theorem 2 remains open (inherited directly from `arXiv:2612.00720v5` §8).

## 6. Verification

```bash
.venv/bin/python -B -W error -u targets/jukna-2013-prob7.11-xor-or-gap/verify.py
```
`verify.py` (pure Python stdlib, integer arithmetic only, zero floats, zero `/`) checks:
1. Exact matrix equality $\text{Ð}_n \oplus J_n = R_r$ over $\mathbb{F}_2$ for $r = 2, \dots, 8$ ($n = 4, \dots, 256$).
2. Explicit construction and end-to-end simulation of the **depth-4 OR circuit** (Theorem 1(1)) for all $r = 2, \dots, 8$, verifying exact output on every input unit vector (hence every vector by $\vee$-linearity!), depth $\le 4$, and exact edge count matching the closed formula $4n - 3(2^{t_1} + 2^{t_2}) + 2 + t_1 2^{t_1} + t_2 2^{t_2}$ and strictly $\le 4n + \sqrt{2n} \log_2 n$ (squared-integer inequality).
3. Explicit construction and end-to-end simulation of the **depth-3 OR circuit** (Theorem 1(2)) for all $r = 2, \dots, 8$, verifying exact output, depth $\le 3$, and exact edge count $\le 6n + \sum_\ell (4^{s_\ell} - 3^{s_\ell}) \le 6n + 3 \cdot 4^{\lceil r/3 \rceil}$.
4. Exact integer-arithmetic verification of the Lemma 2(1) additive-gate reduction $\text{Ð}_n \leftrightarrow R_r$ ($2n - 1$ gates) and Lemma 2(3) layered depth-$d$ reduction on $r = 2, 3, 4$, plus squared-integer verification of the lower-bound exponents $E_4 > 1.0405$, $E_6 > 1.0165$, $E_8 > 1.0088$.
