# Proof: Relativized $\mathsf{CC}(f)$ vs $\mathsf{NC}(f)$ for Unstructured 1-Lipschitz Function Iteration ($F''$)

**Target:** `targets/cook-1208.2721-unstructured-lipschitz/`  
**Primary Source:** Stephen A. Cook, Yuval Filmus, and Dai Tri Man Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3` (`lfmmToct.tex`), Section 4.1, Remark (line 1983) after Theorem `thm:main` (ACM ToCT 2014, DOI `10.1145/2635822`).

---

## 1. Statement Solved

In `arXiv:1208.2721v3` (`lfmmToct.tex`, line 1983), after proving Theorem `thm:main` for the majority-blob function $F$, the authors ask:

> *"An even more natural target function has an unstructured $f$ as input, and $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$. We leave open the question of whether the method can be adapted to work in this case."*

We resolve this question in the affirmative for both **weakly 1-Lipschitz** and **strictly 1-Lipschitz** unstructured oracles $f\colon \{0,1\}^n \to \{0,1\}^n$.

**Theorem 1 (Unstructured Weakly 1-Lipschitz Lower Bound).**  
Let $a > 0$ be given. For all sufficiently large $n$, let
$$T = \left\lfloor \sqrt{\frac{n}{(a+2)\log_2 n}} \right\rfloor,$$
and let $N \ge T$ be any integer (for instance $N = \lfloor \sqrt{n} \rfloor$ or $N = n$). Then every Boolean oracle circuit $C(f)$ with at most $n^a$ oracle gates, nested less than $T$ deep, fails to compute $F''(f) = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$ for some (weakly) 1-Lipschitz function $f\colon \{0,1\}^n \to \{0,1\}^n$.

**Corollary 2 (Unstructured Strictly 1-Lipschitz Lower Bound & $\mathsf{CC}$ vs $\mathsf{NC}$ Separation).**  
For every $a > 0$ and all sufficiently large $n$, with $T' = \left\lfloor \sqrt{\frac{n-1}{(a+3)\log_2(n-1)}} \right\rfloor = \Omega\bigl(\sqrt{n/(a\log n)}\bigr)$ and every $N \ge T'$, every Boolean oracle circuit $C(f)$ with at most $n^a$ oracle gates nested less than $T'$ deep fails to compute $F''(f) = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$ for some **strictly 1-Lipschitz** function $f\colon \{0,1\}^n \to \{0,1\}^n$.  
In particular, since $T' = \omega(\log^k n)$ for every constant $k$, $F''$ (for $N = \lfloor \sqrt{n} \rfloor$ or $N = n$) is computable in uniform $\mathsf{CC}(f)$ (by chaining $N$ oracle gates in series) yet cannot be computed by any uniform $\mathsf{NC}(f)$ oracle circuit family (or any nonuniform circuit family of size $n^{O(1)}$ and oracle nesting depth $o(\sqrt{n/\log n})$) even when $f$ is promised to be strictly 1-Lipschitz.

---

## 2. Preliminaries and Notation

We match the definitions of `arXiv:1208.2721v3` (`lfmmToct.tex`, Section 4.1):
- For $x \in \{0,1\}^n$, $\|x\|$ is its Hamming weight, $d(x,y) = \|x \oplus y\|$ is the Hamming distance, $\mathbf{0} = 0^n$, and $\mathrm{Bit}(x, 1)$ is the least significant bit (LSB) of $x$.
- $V(b, d) = \sum_{j=0}^{\min(b,d)} \binom{b}{j}$ is the Hamming ball volume in $\{0,1\}^b$.
- **Weakly 1-Lipschitz** (`d:lipschitz`): $d(f(x), f(y)) \le 1$ whenever $d(x,y) = 1$.
- **Strictly 1-Lipschitz** (`d:lipschitz`): $d(f(x), f(y)) = 1$ whenever $d(x,y) = 1$.
- **Nesting depth** (`d:nesting`): the maximum number of oracle gates (counting $G$) on any path from a circuit input to $G$.

We reuse Lemma `lem:point` and Corollary `cor:volume` from `arXiv:1208.2721v3`:
- **Lemma A (`lem:point`, line 1880):** Suppose $g\colon \{0,1\}^b \rightharpoonup \{0,1\}^b$ satisfies $g(p) = \mathbf{0}$ for all $p \in \mathrm{dom}(g)$, and $x \in \{0,1\}^b$ has $d(p, x) \ge d$ for all $p \in \mathrm{dom}(g)$. Then for every $y \in \{0,1\}^b$ with $\|y\| \le d$, $g$ extends to a total weakly 1-Lipschitz function $h\colon \{0,1\}^b \to \{0,1\}^b$ with $h(x) = y$ (specifically, $h(z)$ equals $y$ with its first $\min(d(z,x), \|y\|)$ ones replaced by zeros).
- **Lemma B (`lem:volume` & `cor:volume`, lines 1894–1908):** $V(b, d+1)/V(b, d) \le b+1$; hence if $V(b, d) \ge r \ge 1$, there exists $d' \ge 0$ with $r \le V(b, d)/V(b, d') < (b+1)r$.

---

## 3. Cyclic-Block Construction and Proof of Theorem 1

### Step 1: Cyclic-block architecture
Let $a > 0$ be fixed and let $n$ be sufficiently large. Set
$$T = \left\lfloor \sqrt{\frac{n}{(a+2)\log_2 n}} \right\rfloor, \qquad b = \left\lfloor \frac{n}{T} \right\rfloor.$$
For large $n$, $T \ge 3$ and $b \ge n/T - 1 \ge \sqrt{(a+2)n\log_2 n} - 1$. Partition each $n$-bit string $u \in \{0,1\}^n$ into $T$ contiguous blocks of length $b$ together with $p_{\mathrm{pad}} = n - Tb \ge 0$ unused padding bits:
$$u = (u_0, u_1, \dots, u_{T-1}, u_{\mathrm{pad}}), \qquad u_j \in \{0,1\}^b,$$
ordered so that **$\mathrm{Bit}(u, 1)$ is the LSB of block $u_0$**.

Given any sequence of (partial or total) functions $g_1, \dots, g_T \colon \{0,1\}^b \rightharpoonup \{0,1\}^b$, define the cyclic-block map $f = \Phi(g_1, \dots, g_T)\colon \{0,1\}^n \rightharpoonup \{0,1\}^n$ by
$$f(u_0, u_1, \dots, u_{T-1}, u_{\mathrm{pad}}) := \bigl(g_T(u_{T-1}),\; g_1(u_0),\; g_2(u_1),\; \dots,\; g_{T-1}(u_{T-2}),\; 0^{p_{\mathrm{pad}}}\bigr).$$

**Claim 1 (1-Lipschitz preservation).** If $g_1, \dots, g_T\colon \{0,1\}^b \to \{0,1\}^b$ are total weakly 1-Lipschitz functions, then $f = \Phi(g_1, \dots, g_T)$ is a total weakly 1-Lipschitz function on $\{0,1\}^n$.  
*Proof.* Flipping a single input bit of $u$ either flips a bit of $u_{\mathrm{pad}}$ (changing $0$ output bits) or flips a single bit of $u_j$ for a unique $j \in \{0,\dots,T-1\}$. Only the single output block depending on $u_j$ (namely $g_{j+1}(u_j)$ if $j < T-1$, or $g_T(u_{T-1})$ if $j = T-1$) can change, and since $g_{j+1}$ (resp. $g_T$) is weakly 1-Lipschitz, that output block changes in at most $1$ bit. $\square$

### Step 2: Radius sequence
Set $r = n^a + 2$. We construct $b = d_0 \ge d_1 \ge \dots \ge d_{T-1} \ge 1$ satisfying
$$\frac{V(b, d_k)}{V(b, d_{k+1} - 1)} \ge n^a + 2 > n^a + 1 \qquad (0 \le k \le T - 2).$$
Inductively maintain $V(b, d_k) \ge 2^b / \bigl((b+1)(n^a + 2)\bigr)^k$. At $k=0$, $d_0 = b$ gives $V(b,b) = 2^b$. Given $d_k$, provided $2^b \ge \bigl((b+1)(n^a + 2)\bigr)^{T-1}$, we have $V(b, d_k) \ge (b+1)(n^a + 2) > n^a + 2$, so Lemma B gives $d' \ge 0$ with $n^a + 2 \le V(b, d_k)/V(b, d') < (b+1)(n^a + 2)$. Setting $d_{k+1} = d' + 1 \ge 1$ preserves the invariant:
$$V(b, d_{k+1}) > V(b, d') > \frac{V(b, d_k)}{(b+1)(n^a + 2)} \ge \frac{2^b}{\bigl((b+1)(n^a + 2)\bigr)^{k+1}}.$$
To verify $2^b \ge \bigl((b+1)(n^a + 2)\bigr)^{T-1}$ for large $n$: since $b+1 \le n$ and $n^a + 2 \le 2n^a$,
$$(T-1)\log_2\bigl((b+1)(n^a + 2)\bigr) \le T\bigl((a+1)\log_2 n + 1\bigr) \le \frac{a + 3/2}{\sqrt{a+2}}\sqrt{n\log_2 n},$$
whereas $b \ge \sqrt{(a+2)n\log_2 n} - 1$; since $\frac{a+3/2}{\sqrt{a+2}} < \sqrt{a+2}$, the exponent inequality holds for all sufficiently large $n$.

### Step 3: Stagewise adversary construction
Let $C(f)$ be any Boolean oracle circuit with at most $n^a$ oracle gates and oracle nesting depth at most $T - 1$. Let $\mathcal{G}_s$ denote the set of oracle gates of nesting depth exactly $s \in \{1, \dots, T-1\}$.

We inductively construct partial approximations $f^{(k)} = \Phi(g_1^{(k)}, \dots, g_T^{(k)})$ for $k = 1, \dots, T-1$, together with block points $y_1, \dots, y_k \in \{0,1\}^b$, maintaining for every $k \in \{1, \dots, T-1\}$:
1. $g_1^{(k)}, \dots, g_k^{(k)}\colon \{0,1\}^b \to \{0,1\}^b$ are **total** weakly 1-Lipschitz functions (fixed once and for all: $g_j^{(m)} = g_j^{(k)}$ for all $m \ge k$ and $j \le k$).
2. For all $j > k$, $g_j^{(k)}$ is a partial function satisfying $g_j^{(k)}(q) = 0^b$ for every $q \in \mathrm{dom}(g_j^{(k)})$, with $0^b \in \mathrm{dom}(g_j^{(k)})$ and $|\mathrm{dom}(g_j^{(k)})| \le 1 + \sum_{s=1}^k |\mathcal{G}_s| \le n^a + 1$.
3. $y_k \in \{0,1\}^b$ satisfies $\|y_k\| \le d_{k-1}$ (for $k \ge 2$; $\|y_1\| \le b = d_0$) and
   $$d(y_k, q) \ge d_k \qquad \text{for all } q \in \mathrm{dom}\bigl(g_{k+1}^{(k)}\bigr).$$
4. $f^{(k)}$ determines the input and output of every gate in $\bigcup_{s=1}^k \mathcal{G}_s$ (without ever needing $g_j^{(k)}$ outside $\mathrm{dom}(g_j^{(k)})$ for $j > k$).
5. Under any total extension $g_{k+1}, \dots, g_T$ satisfying $g_j(0^b) = 0^b$ ($j > k$) and $g_j(y_{j-1}) = y_j$ ($2 \le j \le k$), the first $k$ iterates from $\mathbf{0} = 0^n$ are
   $$x_m := f^{(m)}(\mathbf{0}) = (0^b,\; y_1,\; \dots,\; y_m,\; 0^b,\; \dots,\; 0^b,\; 0^{p_{\mathrm{pad}}}) \qquad (1 \le m \le k).$$

**Base Stage ($k = 1$):**  
The inputs $Q_1$ to all depth-1 gates $\mathcal{G}_1$ depend only on the circuit's non-oracle structure (hence are already fixed). For each $j \in \{2, \dots, T\}$, define $\mathrm{dom}(g_j^{(1)}) := \{0^b\} \cup \{u_{j-1} : u \in Q_1\}$ and set $g_j^{(1)} \equiv 0^b$ on $\mathrm{dom}(g_j^{(1)})$. Then $|\mathrm{dom}(g_j^{(1)})| \le 1 + |\mathcal{G}_1| \le n^a + 1$. Since $V(b, d_0) = 2^b > (n^a + 1) V(b, d_1 - 1)$, there exists $y_1 \in \{0,1\}^b$ with $d(y_1, q) \ge d_1$ for all $q \in \mathrm{dom}(g_2^{(1)})$. Set $g_1^{(1)}(u_0) := y_1$ (the constant function $y_1$ on $\{0,1\}^b$, trivially total weakly 1-Lipschitz). On input $\mathbf{0} = (0^b, \dots, 0^b)$, $g_1^{(1)}(0^b) = y_1$ and $g_j(0^b) = 0^b$ ($j \ge 2$) give $x_1 = (0^b, y_1, 0^b, \dots, 0^b, 0^{p_{\mathrm{pad}}})$. All invariants hold for $k=1$.

**Inductive Stage ($k \to k+1$, for $1 \le k \le T-2$):**  
By Invariant (4) at stage $k$, $f^{(k)}$ completely determines the inputs $Q_{k+1}$ to all depth-$(k+1)$ gates $\mathcal{G}_{k+1}$.
- For each $j \in \{k+2, \dots, T\}$, extend $g_j^{(k)}$ to $g_j^{(k+1)}$ on $\mathrm{dom}(g_j^{(k+1)}) := \mathrm{dom}(g_j^{(k)}) \cup \{u_{j-1} : u \in Q_{k+1}\}$ by setting $g_j^{(k+1)} \equiv 0^b$ on this domain. Note $|\mathrm{dom}(g_j^{(k+1)})| \le 1 + \sum_{s=1}^{k+1} |\mathcal{G}_s| \le n^a + 1$, and $g_j^{(k+1)}$ agrees with $g_j^{(k)}$ on $\mathrm{dom}(g_j^{(k)})$.
- Choose $y_{k+1} \in \{0,1\}^b$ with $\|y_{k+1}\| \le d_k$ and $d(y_{k+1}, q) \ge d_{k+1}$ for all $q \in \mathrm{dom}(g_{k+2}^{(k+1)})$. Such a $y_{k+1}$ exists because $B(0^b, d_k)$ contains $V(b, d_k)$ points while the balls of radius $d_{k+1}-1$ around $\mathrm{dom}(g_{k+2}^{(k+1)})$ cover at most $(n^a + 1)V(b, d_{k+1}-1) < V(b, d_k)$ points.
- By Invariants (2)–(3) at stage $k$, $g_{k+1}^{(k)}$ is $0^b$ on its domain and $d(y_k, q) \ge d_k$ for all $q \in \mathrm{dom}(g_{k+1}^{(k)})$. Since $\|y_{k+1}\| \le d_k$, Lemma A (`lem:point`) extends $g_{k+1}^{(k)}$ to a **total** weakly 1-Lipschitz function $g_{k+1}^{(k+1)}\colon \{0,1\}^b \to \{0,1\}^b$ satisfying $g_{k+1}^{(k+1)}(y_k) = y_{k+1}$.
- This determines $g_{k+1}^{(k+1)}(u_k)$ for all $u \in Q_{k+1}$, while agreeing with $f^{(k)}$ on all earlier gates $\bigcup_{s=1}^k \mathcal{G}_s$ (because $g_1,\dots,g_k$ are unchanged, $g_{k+1}^{(k+1)}$ extends $g_{k+1}^{(k)}$, and $g_j^{(k+1)}$ extends $g_j^{(k)}$ for $j \ge k+2$). Finally, on $x_k = (0^b, y_1, \dots, y_k, 0^b, \dots, 0^b, 0^{p_{\mathrm{pad}}})$, we have $g_1(0^b) = y_1$, $g_j(y_{j-1}) = y_j$ ($2 \le j \le k$), $g_{k+1}(y_k) = y_{k+1}$, and $g_j(0^b) = 0^b$ ($j > k+1$), yielding $x_{k+1} = (0^b, y_1, \dots, y_{k+1}, 0^b, \dots, 0^b, 0^{p_{\mathrm{pad}}})$. All invariants hold for $k+1$.

### Step 4: Splitting the $T$-th iterate and fixed-point invariance
At $k = T - 1$, every oracle gate of $C(f)$ (having nesting depth $\le T - 1$) is already determined by $f^{(T-1)}$, so the output bit of $C(f)$ is fixed. Meanwhile, $g_T^{(T-1)} \equiv 0^b$ on $\mathrm{dom}(g_T^{(T-1)})$, and by Invariant (3),
$$d(y_{T-1}, q) \ge d_{T-1} \ge 1 \qquad \text{for all } q \in \mathrm{dom}\bigl(g_T^{(T-1)}\bigr).$$
Applying Lemma A (`lem:point`) with $d = 1$ at $\vc{x} = y_{T-1}$ to the two targets $\vc{y}^{(0)} = 0^b$ and $\vc{y}^{(1)} = 0^{b-1}1$ (both of Hamming weight $\le 1$) gives two total weakly 1-Lipschitz extensions $g_T^{(T, 0)}, g_T^{(T, 1)}\colon \{0,1\}^b \to \{0,1\}^b$ of $g_T^{(T-1)}$ with $g_T^{(T, i)}(y_{T-1}) = \vc{y}^{(i)}$.

Let $f_i := \Phi(g_1^{(T-1)}, \dots, g_{T-1}^{(T-1)}, g_T^{(T, i)})$ for $i \in \{0,1\}$. By Claim 1, both $f_0$ and $f_1$ are total weakly 1-Lipschitz on $\{0,1\}^n$. Both extend $f^{(T-1)}$, so $C(f_0) = C(f_1)$. Yet at step $T$:
$$f_i^{(T)}(\mathbf{0}) = f_i(x_{T-1}) = \bigl(\vc{y}^{(i)},\; y_1,\; y_2,\; \dots,\; y_{T-1},\; 0^{p_{\mathrm{pad}}}\bigr) =: x_T^{(i)},$$
and applying $f_i$ once more (using that $g_1^{(T-1)} \equiv y_1$ is constant on all inputs, so $g_1^{(T-1)}(\vc{y}^{(i)}) = y_1$!) gives
$$f_i\bigl(x_T^{(i)}\bigr) = \bigl(g_T^{(T, i)}(y_{T-1}),\; g_1^{(T-1)}(\vc{y}^{(i)}),\; g_2^{(T-1)}(y_1),\; \dots,\; g_{T-1}^{(T-1)}(y_{T-2}),\; 0^{p_{\mathrm{pad}}}\bigr) = x_T^{(i)}.$$
Thus $x_T^{(i)}$ is a **fixed point** of $f_i$, so for **every** $N \ge T$,
$$f_i^{(N)}(\mathbf{0}) = x_T^{(i)} \implies \mathrm{Bit}\bigl(f_i^{(N)}(\mathbf{0}), 1\bigr) = \mathrm{Bit}(\vc{y}^{(i)}, 1) = i.$$
Hence $C$ cannot compute $F''$ correctly on both $f_0$ and $f_1$. This proves Theorem 1. $\square$

---

## 4. Proof of Corollary 2 (Strictly 1-Lipschitz Case)

Let $m = n - 1$ and apply Theorem 1 on $\{0,1\}^m$ with exponent $a + 1$ (since $n^a \le m^{a+1}$ for $n \ge 4$), obtaining $T' = \lfloor \sqrt{m / ((a+3)\log_2 m)} \rfloor$. Suppose a Boolean oracle circuit $C(f)$ with at most $n^a$ oracle gates nested less than $T'$ deep computes $\mathrm{Bit}(f^{(N)}(0^n), 1)$ for all strictly 1-Lipschitz $f\colon \{0,1\}^n \to \{0,1\}^n$.

Following Cook–Filmus–Lê (`lem:parity`, lines 1681–1693), for any weakly 1-Lipschitz $h\colon \{0,1\}^m \to \{0,1\}^m$, define $\widehat{h}\colon \{0,1\}^n \to \{0,1\}^n$ on $c \circ X \in \{0,1\} \times \{0,1\}^m$ (placing the parity bit in the MSB, bit $n$, and keeping bit $1$ = LSB inside $X$) by:
$$\widehat{h}(c \circ X) := \bigl(\mathrm{Par}(c \circ X) \oplus \mathrm{Par}(h(X))\bigr) \circ h(X).$$
As proved in `lem:parity`, $\widehat{h}$ is **strictly 1-Lipschitz** on $\{0,1\}^n$. Moreover, because the last $m$ bits of $\widehat{h}(c \circ X)$ equal $h(X)$ independently of $c$, induction on $N \ge 1$ gives
$$\widehat{h}^{(N)}(0^n) = c_N \circ h^{(N)}(0^m) \implies \mathrm{Bit}(\widehat{h}^{(N)}(0^n), 1) = \mathrm{Bit}(h^{(N)}(0^m), 1).$$
Replacing every $\widehat{h}$-gate in $C$ by a single $h$-gate on the last $m$ inputs plus Boolean parity/XOR gates for the MSB produces a Boolean oracle circuit $C'(h)$ with the **same number of oracle gates** ($\le n^a \le m^{a+1}$) and the **same oracle nesting depth** ($< T'$) that computes $\mathrm{Bit}(h^{(N)}(0^m), 1)$ for all weakly 1-Lipschitz $h\colon \{0,1\}^m \to \{0,1\}^m$, contradicting Theorem 1.

Finally, for $N = \lfloor \sqrt{n} \rfloor$ or $N = n$, $F''$ is computed in $\mathsf{CC}(f)$ by $N$ oracle gates in series, whereas for every uniform $\mathsf{NC}^k$ oracle circuit family (size $n^a$, oracle nesting depth $O(\log^{k-1} n) < T'$ for large $n$), standard diagonalization over uniform $\mathsf{NC}$ machines produces a single strictly 1-Lipschitz oracle $\alpha\colon \{0,1\}^* \to \{0,1\}^*$ with $L''(\alpha) \in \mathsf{CC}(\alpha) \setminus \mathsf{NC}(\alpha)$. $\square$
