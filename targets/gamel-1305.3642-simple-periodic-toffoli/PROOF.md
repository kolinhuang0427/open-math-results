# Settlement of Gamel & James (2013/2014) Conjecture on Simple Periodic Functions

**Target:** `gamel-1305.3642-simple-periodic-toffoli`
**Primary source:** Omar Gamel and Daniel F. V. James, *"Synthesizing Quantum Circuits for Simple Periodic Functions"*, `arXiv:1305.3642v3 [quant-ph]` (Oct 5, 2013), Section 4, `periodic.tex` lines 436–441; published as *Quantum Information and Computation* 14(9&10), 0763–0776 (2014), `DOI:10.26421/qic14.9-10-4`.

## Main Theorem (Summary of Settlement)

Let $p \ge 1$ be an integer and $n = \lceil \log_2 p \rceil$ (for $p$ not a power of two, in particular every odd $p \ge 3$, $n$ equals the binary bit-length of $p$ and $2^{n-1} < p < 2^n$). Let $N_T(S_p)$ denote the minimum number of Toffoli gates required to synthesize a monoperiodic function $G_p : \{0, \dots, 2^n-1\} \to \{0, \dots, 2^n-1\}$ of period $p$ using CNOT and Toffoli gates (even restricted to standard positive controls only, zero NOT gates, zero extra ancilla qubits, and strictly read-only input qubits $x_1, \dots, x_n$).

**Theorem.**
1. For every integer $p \ge 2$,
   $$N_T(S_p) \le n - 1$$
   (and for $p = 1$, $n = 0$ and $N_T(S_1) = 0$). More precisely, writing $p = 2^k q$ with $k \ge 0$ and $q \ge 1$ odd, we have $N_T(S_p) = 0$ if $q = 1$, and $N_T(S_p) \le n - k - 1$ if $q \ge 3$ (with explicit gate count $N_T = m - 1$ and $N_{CN} = n + 6 w(r) - 5$, where $m = n - k$, $r = 2^m - q$, and $w(r)$ is the Hamming weight of $r$).
2. **Consequence for the main conjecture (`periodic.tex` lines 436–438):** **TRUE**, with the strictly tighter upper bound $n - 1$ for all $p \ge 2$ (and $0 \le n$ for $p = 1$, and also $0 \le \lfloor \log_2 p \rfloor < \lfloor \log_2 p \rfloor + 1$ if bit-length is used for $p = 2^k$).
3. **Consequence for the refined type A / type B conjecture (`periodic.tex` line 441):** **FALSE.** Every odd integer $p$ of type A (i.e., $[c]_2$ contains `01`, where $[c]_2$ is $[p]_2$ with its least significant bit dropped) satisfies $N_T(S_p) \le n - 1 < n$, refuting the claim that *"exactly $n$ Toffoli gates are needed"* for type A periods. The smallest counterexample is $p = 11$ ($n = 4$, $[p]_2 = 1011$, $[c]_2 = 101$), for which we give an explicit 3-Toffoli, 11-CNOT circuit (versus 4 Toffoli gates in Table 1 of Gamel & James).
4. **Consequence for the optimality remark (`periodic.tex` line 168):** Table 1 of Gamel & James reports $N_T = n$ for $p \in \{11, 19, 21, 23, 27\}$, none of which minimizes $N_T$ since $n - 1$ Toffoli gates suffice.
5. **Partial sharpness for type B:** For $p = 2^{n-1} + 1$ ($n \ge 2$) we have $N_T(S_p) = n - 1$ in the read-only-$x$ model (by collision-difference $\mathbb{F}_2$-rank), and for $p = 2^n - 1$ ($n \ge 2$) we have $N_T(S_p) = n - 1$ unconditionally (by algebraic degree over $\mathbb{F}_2$).

---

## Proof of Theorem 1

### Step 1: Reduction to odd $q \ge 3$

Write $p = 2^k q$ with $k \ge 0$ and $q \ge 1$ odd.

- **Case $q = 1$ ($p = 2^k$):** If $k = 0$ ($p = 1$), $n = 0$ and the empty circuit has $N_T = 0$. If $k \ge 1$, then $n = \lceil \log_2 2^k \rceil = k$, and applying `CNOT(x_i, y_i)` for $i = 1, \dots, k$ maps $|x, 0^k\rangle \mapsto |x, x\rangle$, which is injective on $\{0, \dots, 2^k - 1\}$ with $N_T = 0 \le k - 1 = n - 1$ (and vacuously satisfies the periodicity clause since no $x < 2^k$ satisfies $x \ge 2^k$). Note that under the alternative reading of "$n$-bit number" as bit-length $n = k + 1$, copying $x_1, \dots, x_k$ to $y_1, \dots, y_k$ (leaving $y_{k+1} = 0$) gives $G_{2^k}(x) = x \bmod 2^k$, which is monoperiodic of period $2^k$ with $N_T = 0 \le k = n - 1$.
- **Case $q \ge 3$ odd:** Let $m = \lceil \log_2 q \rceil$. Since $q \ge 3$ is odd, $q$ is not a power of $2$, so $m \ge 2$ and $2^{m-1} < q < 2^m$. Multiplying by $2^k$ gives $2^{k+m-1} < p < 2^{k+m}$, so $n = \lceil \log_2 p \rceil = k + m$ (which also equals the binary bit-length of $p$).

### Step 2: Explicit monoperiodic function $G_p$

Set $r = 2^m - q$. Because $q$ is odd and $2^{m-1} < q < 2^m$, the integer $r$ is odd and satisfies $1 \le r < 2^{m-1}$. Writing $r$ in $m$-bit binary as $r = \sum_{j=1}^{m} r_j 2^{j-1}$ ($r_j \in \{0,1\}$), we have
$$r_1 = 1 \quad \text{and} \quad r_m = 0.$$

Define $h : \{0, \dots, 2^m - 1\} \to \{0, \dots, 2^m - 1\}$ by
$$h(u) = (u + u_m r) \bmod 2^m,$$
where $u_m \in \{0,1\}$ is the most significant bit of $u$ (i.e., $u_m = 0$ iff $u < 2^{m-1}$).

**Lemma 1.** *$h$ is a monoperiodic function of period $q$ on $m$ bits.*

*Proof.* Consider the three intervals partitioning $\{0, \dots, 2^m - 1\}$:
1. For $0 \le u < 2^{m-1}$: $u_m = 0$, so $h(u) = u \in [0, 2^{m-1})$.
2. For $2^{m-1} \le u < q$: $u_m = 1$, and $u + r = u + 2^m - q$. Since $q < 2^m$, we have $u + r > 2^{m-1}$; since $u < q$, we have $u + r < 2^m$. Hence $h(u) = u + r \in (2^{m-1}, 2^m - 1]$.
3. For $q \le u < 2^m$: $u_m = 1$, and $u + r = (u - q) + 2^m$. Since $0 \le u - q < 2^m - q = r < 2^{m-1}$, we have $h(u) = u - q = h(u - q)$ (using case 1 on $u - q$).

From (1) and (2), $h$ is strictly increasing on $[0, 2^{m-1})$ with image in $[0, 2^{m-1})$, and strictly increasing on $[2^{m-1}, q)$ with image in $(2^{m-1}, 2^m - 1]$. These two images are disjoint, so $h$ is injective on $\{0, \dots, q-1\}$. Together with (3), $h$ is monoperiodic of period $q$. $\square$

Now write each $x \in \{0, \dots, 2^n - 1\}$ uniquely as $x = 2^k u + v$ with $0 \le v < 2^k$ and $0 \le u < 2^m$ (so the bits of $x$ are $v_1,\dots,v_k = x_1,\dots,x_k$ and $u_1,\dots,u_m = x_{k+1},\dots,x_n$, with $u_m = x_n$), and define
$$G_p(x) = 2^k h(u) + v.$$

**Corollary 2.** *$G_p$ is a monoperiodic function of period $p$ on $n = k + m$ bits.*

*Proof.* Clearly $0 \le G_p(x) < 2^k \cdot 2^m = 2^n$. If $p \le x < 2^n$, then $q \le u < 2^m$ and $x - p = 2^k(u - q) + v$, so $G_p(x) = 2^k h(u) + v = 2^k h(u - q) + v = G_p(x - p)$. If $0 \le x_1, x_2 < p$ with $x_t = 2^k u^{(t)} + v^{(t)}$ ($0 \le v^{(t)} < 2^k$, $0 \le u^{(t)} < q$) and $G_p(x_1) = G_p(x_2)$, reducing modulo $2^k$ yields $v^{(1)} = v^{(2)}$, and then dividing by $2^k$ yields $h(u^{(1)}) = h(u^{(2)})$, hence $u^{(1)} = u^{(2)}$ by Lemma 1, so $x_1 = x_2$. $\square$

### Step 3: Carry recurrence for $h(u) = (u + u_m r) \bmod 2^m$

Write $s = h(u) = \sum_{j=1}^m s_j 2^{j-1}$ with $s_j \in \{0,1\}$. Define the ripple-carry bits $c_1, \dots, c_m \in \{0,1\}$ by $c_1 = 0$ and, for $j = 1, \dots, m - 1$,
$$c_{j+1} = \mathrm{MAJ}(u_j, u_m r_j, c_j),$$
where $\mathrm{MAJ}(a, b, c) = 1$ iff $a + b + c \ge 2$ (equivalently $\lfloor (a+b+c)/2 \rfloor$). By standard binary addition,
$$\sum_{j=1}^m u_j 2^{j-1} + \sum_{j=1}^m (u_m r_j) 2^{j-1} \equiv \sum_{j=1}^m (u_j \oplus (u_m r_j) \oplus c_j) 2^{j-1} \pmod{2^m},$$
so $s_j = u_j \oplus (u_m r_j) \oplus c_j$ for all $1 \le j \le m$. Since $c_1 = 0, r_1 = 1$, and $r_m = 0$, this simplifies to:
$$s_1 = u_1 \oplus u_m, \qquad s_j = u_j \oplus (u_m r_j) \oplus c_j \;\; (2 \le j \le m - 1), \qquad s_m = u_m \oplus c_m.$$

**Lemma 3 (Carry formulas).** *For all $u \in \{0, \dots, 2^m - 1\}$:*
1. *$c_j \le u_m$ for all $1 \le j \le m$ (i.e., $u_m = 0 \implies c_j = 0$).*
2. *$c_2 = u_m \wedge u_1$.*
3. *For each $j \in \{2, \dots, m - 1\}$:*
   - *if $r_j = 0$, then $c_{j+1} = u_j \wedge c_j$;*
   - *if $r_j = 1$, then $c_{j+1} = c_j \oplus \bigl((u_m \oplus c_j) \wedge (u_j \oplus c_j)\bigr)$.*

*Proof.*
1. By induction on $j$: $c_1 = 0 \le u_m$. If $u_m = 0$ and $c_j = 0$, then $u_j + u_m r_j + c_j = u_j \le 1$, so $c_{j+1} = 0$.
2. Since $c_1 = 0$ and $r_1 = 1$, $c_2 = \mathrm{MAJ}(u_1, u_m, 0) = u_m \wedge u_1$.
3. If $r_j = 0$, then $c_{j+1} = \mathrm{MAJ}(u_j, 0, c_j) = u_j \wedge c_j$.
   If $r_j = 1$, then $c_{j+1} = \mathrm{MAJ}(u_j, u_m, c_j)$. By (1), $(u_m, c_j) \neq (0, 1)$. Check the remaining three pairs $(u_m, c_j) \in \{0,1\}^2$:
   - $(u_m, c_j) = (0, 0)$: $c_j \oplus ((u_m \oplus c_j) \wedge (u_j \oplus c_j)) = 0 \oplus (0 \wedge u_j) = 0 = \mathrm{MAJ}(u_j, 0, 0)$.
   - $(u_m, c_j) = (1, 0)$: $0 \oplus (1 \wedge u_j) = u_j = \mathrm{MAJ}(u_j, 1, 0)$.
   - $(u_m, c_j) = (1, 1)$: $1 \oplus (0 \wedge (u_j \oplus 1)) = 1 = \mathrm{MAJ}(u_j, 1, 1)$. $\square$

### Step 4: Explicit zero-ancilla circuit with $m - 1 \le n - 1$ Toffoli gates

The circuit acts on $2n$ qubits: read-only input qubits $x_1, \dots, x_n$ (never targeted by any gate) and output qubits $y_1, \dots, y_n$ initialized to $0$. We write $\mathrm{CNOT}(c \to t)$ for $|c, t\rangle \mapsto |c, t \oplus c\rangle$ and $\mathrm{TOFF}(c_1, c_2 \to t)$ for $|c_1, c_2, t\rangle \mapsto |c_1, c_2, t \oplus (c_1 \wedge c_2)\rangle$ (all positive controls, pairwise distinct wires). Recall $u_j = x_{k+j}$ for $1 \le j \le m$ and $u_m = x_n$, with $m \ge 2$.

- **Phase 0 (low $k$ bits):** For $i = 1, \dots, k$, apply $\mathrm{CNOT}(x_i \to y_i)$. (Now $y_i = v_i$ for $1 \le i \le k$.)
- **Phase 1 (initialization):**
  1. Apply $\mathrm{CNOT}(x_n \to y_{k+1})$. (Note $k+1 < n$ since $m \ge 2$.)
  2. Apply $\mathrm{TOFF}(x_n, x_{k+1} \to y_{k+2})$. (Note $k+1 < n$, $k+2 \le n$, so $x_n, x_{k+1}, y_{k+2}$ are distinct.)
  After Phase 1, $y_{k+1} = u_m$, $y_{k+2} = u_m \wedge u_1 = c_2$, and $y_{k+\ell} = 0$ for $3 \le \ell \le m$.
- **Phase 2 (carry loop):** For $j = 2, 3, \dots, m - 1$ (let $i = k + j$, so $k + 2 \le i \le n - 1$ and $i + 1 \le n$):
  *Loop invariant on entry to iteration $j$:* $y_{k+1} = u_m$, $y_{k+\ell} = c_\ell$ for $2 \le \ell \le j$, and $y_{k+\ell} = 0$ for $j + 1 \le \ell \le m$.
  - If $r_j = 0$: apply $\mathrm{TOFF}(x_i, y_i \to y_{i+1})$. Since $y_{i+1} = 0$ and $y_i = c_j$, this sets $y_{i+1} = u_j \wedge c_j = c_{j+1}$ (Lemma 3.3), preserving all other wires. (1 Toffoli, 0 CNOTs.)
  - If $r_j = 1$: apply the 6 gates (note $k + 1 < i < i + 1 \le n$, so all wires below are distinct):
    1. $\mathrm{CNOT}(y_i \to y_{i+1})$: $y_{i+1} \leftarrow 0 \oplus c_j = c_j$.
    2. $\mathrm{CNOT}(y_i \to y_{k+1})$: $y_{k+1} \leftarrow u_m \oplus c_j$.
    3. $\mathrm{CNOT}(x_i \to y_i)$: $y_i \leftarrow c_j \oplus u_j$.
    4. $\mathrm{TOFF}(y_{k+1}, y_i \to y_{i+1})$: $y_{i+1} \leftarrow c_j \oplus ((u_m \oplus c_j) \wedge (u_j \oplus c_j)) = c_{j+1}$ (Lemma 3.3).
    5. $\mathrm{CNOT}(x_i \to y_i)$: $y_i \leftarrow (c_j \oplus u_j) \oplus u_j = c_j$.
    6. $\mathrm{CNOT}(y_i \to y_{k+1})$: $y_{k+1} \leftarrow (u_m \oplus c_j) \oplus c_j = u_m$.
    All other wires are untouched, so the invariant holds for $j + 1$. (1 Toffoli, 5 CNOTs.)
  On exit ($j = m$), we have $y_{k+1} = u_m$ and $y_{k+\ell} = c_\ell$ for $2 \le \ell \le m$.
- **Phase 3 (output completion):**
  1. Apply $\mathrm{CNOT}(x_{k+1} \to y_{k+1})$, giving $y_{k+1} = u_m \oplus u_1 = s_1$.
  2. For $j = 2, \dots, m - 1$ (with $i = k + j$): apply $\mathrm{CNOT}(x_i \to y_i)$, and if $r_j = 1$ apply $\mathrm{CNOT}(x_n \to y_i)$. This gives $y_{k+j} = c_j \oplus u_j \oplus (u_m r_j) = s_j$.
  3. Apply $\mathrm{CNOT}(x_n \to y_n)$, giving $y_n = c_m \oplus u_m = s_m$.

At termination, every input qubit $x_1, \dots, x_n$ is unchanged (never targeted), and the output register holds $\sum_{i=1}^k v_i 2^{i-1} + \sum_{j=1}^m s_j 2^{k+j-1} = v + 2^k h(u) = G_p(x)$.

**Gate counts:**
- Phase 1 uses $1$ Toffoli gate and Phase 2 executes $m - 2$ iterations using $1$ Toffoli gate each; Phases 0 and 3 use $0$ Toffoli gates. Hence
  $$N_T = 1 + (m - 2) = m - 1 = n - k - 1 \le n - 1.$$
- Counting CNOT gates: Phase 0 uses $k$; Phase 1 uses $1$; Phase 2 uses $5(w(r) - 1)$ (since $r_1 = 1$, $r_m = 0$, so exactly $w(r) - 1$ indices $j \in \{2, \dots, m-1\}$ satisfy $r_j = 1$); Phase 3 uses $1 + (m - 2) + (w(r) - 1) + 1 = m + w(r) - 1$. Total:
  $$N_{CN} = k + 1 + 5(w(r) - 1) + m + w(r) - 1 = n + 6 w(r) - 5.$$

*(Note: gate 5 of Phase 2 does not cancel with Phase 3 because gate 6 of Phase 2 reads $y_i$ as a control before Phase 3 runs; we keep the exact un-canceled circuit above, which has $N_{CN} = n + 6w(r) - 5$.)*

This completes the proof of Theorem 1 and therefore proves the main conjecture (`periodic.tex` lines 436–438) with the sharper bound $n - 1$ for all $p \ge 2$. $\square$

---

## Explicit Refutation of the Refined Conjecture (Type A Clause)

For $p = 11$: $n = \lceil \log_2 11 \rceil = 4$, $[p]_2 = 1011$, $[c]_2 = 101$. Because $[c]_2$ contains the substring `01`, $p = 11$ is **type A**. The refined conjecture (`periodic.tex` line 441) asserts that $N_T(S_{11}) = n = 4$ exactly.

However, with $k = 0, m = 4, r = 16 - 11 = 5 = 0101_2$ ($r_1 = 1, r_2 = 0, r_3 = 1, r_4 = 0$), our construction yields the following 14-gate circuit on $(x_1, x_2, x_3, x_4, y_1, y_2, y_3, y_4)$ with **only $N_T = 3$ Toffoli gates** (and $11$ CNOT gates, quantum cost $Q = 11 + 6 \cdot 3 = 29$):

1. `CNOT(x_4 -> y_1)`
2. `TOFF(x_4, x_1 -> y_2)`   *(Toffoli #1)*
3. `TOFF(x_2, y_2 -> y_3)`   *(Toffoli #2)*
4. `CNOT(y_3 -> y_4)`
5. `CNOT(y_3 -> y_1)`
6. `CNOT(x_3 -> y_3)`
7. `TOFF(y_1, y_3 -> y_4)`   *(Toffoli #3)*
8. `CNOT(x_3 -> y_3)`
9. `CNOT(y_3 -> y_1)`
10. `CNOT(x_1 -> y_1)`
11. `CNOT(x_2 -> y_2)`
12. `CNOT(x_3 -> y_3)`
13. `CNOT(x_4 -> y_3)`
14. `CNOT(x_4 -> y_4)`

It implements $G_{11}(x) = x$ for $0 \le x \le 7$, $G_{11}(x) = x + 5$ for $8 \le x \le 10$ (values $13, 14, 15$), and $G_{11}(x) = x - 11$ for $11 \le x \le 15$ (values $0, 1, 2, 3, 4$). This matches the exact truth table of Table 5 (`S11table`) in `periodic.tex` lines 379–394, using $3$ Toffoli gates instead of $4$. Moreover, by Theorem 1, **every** type A odd $p$ violates the claimed equality $N_T(S_p) = n$.

---

## Bonus: Sharpness for Two Type B Families (Not Claimed as Full Type B Classification)

1. **$p = 2^{n-1} + 1$ ($n \ge 2$):** For $x = p + i$ with $0 \le i \le 2^{n-1} - 2$, the difference vector is $d_i = (p+i) \oplus i$. For $n = 2$ ($p = 3$), $d_0 = 3$ gives $\mathrm{rank}_{\mathbb{F}_2}(D_3) = 1 = n - 1$. For $n \ge 3$, consider $d_0 = 2^{n-1} + 1$ together with $d_{2^s - 1}$ for $s = 1, \dots, n - 2$ (noting $1 \le 2^s - 1 \le 2^{n-2} - 1 \le 2^{n-1} - 2$). We have $p + (2^s - 1) = 2^{n-1} + 2^s$, so $d_{2^s - 1} = (2^{n-1} + 2^s) \oplus (2^s - 1) = 2^{n-1} + 2^{s+1} - 1$, whose highest bit below bit $n$ is bit $s + 1 \in \{2, \dots, n - 1\}$ (1-indexed), whereas $d_0$ has only bits $1$ and $n$. Thus $\{d_0, d_1, d_3, \dots, d_{2^{n-2}-1}\}$ are $n - 1$ linearly independent vectors over $\mathbb{F}_2$, so $\mathrm{rank}_{\mathbb{F}_2}(D_p) \ge n - 1$. (Every $d_i$ has bits $1$ and $n$ equal to $1$, so $\mathrm{rank}_{\mathbb{F}_2}(D_p) = n - 1$.) In any read-only-$x$ circuit with $t$ Toffoli gates (even with arbitrary ancillas), every output bit lies in $\mathrm{span}_{\mathbb{F}_2}\{1, x_1, \dots, x_n, g_1, \dots, g_t\}$, where $g_1, \dots, g_t$ are the Toffoli outputs. Let $V_p = \{f : \mathbb{F}_2^n \to \mathbb{F}_2 \mid f(x) = f(x - p) \text{ for all } p \le x < 2^n\}$, and consider the linear map $\Delta : \mathbb{F}_2^{\{0,1\}^n} \to \mathbb{F}_2^{2^n - p}$ given by $(\Delta f)_i = f(p+i) \oplus f(i)$, so $V_p = \ker \Delta$. On $W_0 = \mathrm{span}_{\mathbb{F}_2}\{x_1, \dots, x_n\}$, we have $\mathrm{rank}(\Delta|_{W_0}) = \mathrm{rank}_{\mathbb{F}_2}(D_p) = n - 1$, so $\dim(V_p \cap W_0) = 1$. Adding $t$ functions $g_1, \dots, g_t$ increases $\dim(\mathrm{span}) - \mathrm{rank}(\Delta|_{\mathrm{span}}) = \dim(V_p \cap \mathrm{span})$ by at most $t$ (since $\dim$ increases by at most $t$ while $\mathrm{rank}$ cannot decrease). Therefore, modulo constant functions $1$, $\dim(V_p \cap \mathrm{span}\{1, x_1, \dots, x_n, g_1, \dots, g_t\}) / \langle 1 \rangle \le 1 + t$. Because $p > 2^{n-1}$, the $n$ output functions $y_1, \dots, y_n \in V_p$ must be affinely independent (otherwise their image has size $\le 2^{n-1} < p$, contradicting injectivity on $\{0, \dots, p-1\}$), so $1 + t \ge n$, i.e. $t \ge n - 1$. Combined with Theorem 1, $N_T(S_{2^{n-1}+1}) = n - 1$ (in the read-only-$x$ model).
2. **$p = 2^n - 1$ ($n \ge 2$):** Any monoperiodic $G_{2^n - 1} : \mathbb{F}_2^n \to \mathbb{F}_2^n$ hits one value $v$ twice (at $0$ and $2^n - 1$), misses one value $u \neq v$, and hits every other value once. Picking a coordinate $j$ with $u_j \neq v_j$, $\sum_{x \in \mathbb{F}_2^n} y_j(x) \equiv \bigl(\sum_{z \in \mathbb{F}_2^n} z_j\bigr) - u_j + v_j \equiv 1 \pmod 2$, so the algebraic normal form of $y_j$ has degree $n$. A circuit with $t$ Toffoli gates (even allowing gates to target $x_i$ and arbitrary ancillas!) only computes polynomials of $\mathbb{F}_2$-degree at most $t + 1$ (by induction on $t$: if the first Toffoli computes $\ell_1 \ell_2$ for nonconstant affine $\ell_1$, restricting $\ell_1 = 0$ and $\ell_1 = 1$ each leaves $t - 1$ Toffoli gates, so $f = f_0 \oplus \ell_1(f_0 \oplus f_1)$ has degree $\le t + 1$). Thus $t \ge n - 1$, and combined with Theorem 1, $N_T(S_{2^n - 1}) = n - 1$ (unconditionally, even with ancillas and writable $x_i$).

---

## What Is Not Established

- We do **not** determine the exact minimum $N_T(S_p)$ for general odd $p$ (in particular, we do not prove or disprove the type B equality claim $N_T(S_p) = n - 1$ for all type B odd $p$ outside $p = 2^{n-1} + 1$ and $p = 2^n - 1$, nor whether some type A $p$ admits $N_T(S_p) \le n - 2$).
- We do **not** minimize the CNOT count $N_{CN}$ or the combined quantum cost $Q = N_{CN} + 6N_T$.
- This is a written proof with exact machine verification (`verify.py`) over $p = 1..256$, **not** yet Lean-checked or externally peer-reviewed.
