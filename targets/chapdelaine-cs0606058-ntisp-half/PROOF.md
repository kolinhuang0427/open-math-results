# Proof: Time-Space Separation for $\mathrm{NTISP}(n, n^{1/2})$ and $\mathrm{LC}(2,1)$ (Part 2 of `cs/0606058`)

> **Exact Scope Statement:** This proof settles **Part 2** of the open problem in Chapdelaine–Grandjean (`arXiv:cs/0606058v1`, `mixed_polynomial.tex`, L1555–1562): establishing a Fortnow–van Melkebeek-style polynomial time-space separation for $\mathrm{NTISP}(n, n^{1/2})$ — and hence for the paper's complete problem $\mathrm{LC}(2, 1)$ — below the $q > 0.619$ threshold of Fortnow–van Melkebeek (2000) Corollary 4.8. **Part 1** (discovering a *"more natural"* complete problem in $\mathrm{NTISP}(n, n^{1/2})$) is **explicitly NOT claimed** and remains open.

---

## 1. Computational Models & Exact Theorems

To close the model gap with Chapdelaine–Grandjean (`mixed_polynomial.tex:591–672, 1394–1504`) without handwaving, we separate the two machine models explicitly and prove the **stronger** asymmetric separation $\mathrm{NTISP}_{\text{succ-NRAM}} \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}$:

1. **Successor-only `NRAM` (`cs/0606058`, `mixed_polynomial.tex:591–672`):** Operates on a unary $\{f\}$-structure $S = \langle [N], f \rangle$ ($f : [N] \to [N]$, domain $[N] = \{0, 1, \dots, N-1\}$, read-only input register $L = N$), with accumulators $A, B_1$ ($d = 1$ for unary $\{f\}$) and main-memory registers $R(0), R(1), \dots$ initialized to $0$. The instruction set is **strictly** the 12 instructions of `mixed_polynomial.tex:631–639`:
   `A := L`, `A := 0`, `A := A + 1`, `A := A - 1`, `guess(A)`, `A := f(B_1)`, `A := R(A)`, `B_1 := A`, `R(A) := B_1`, `if A = B_1 then goto I(i_0) else goto I(i_1)`, `accept`, `reject` (no $+, -, \times, \mathrm{div}, \mathrm{mod}, <$; multiple `accept` outcomes jump to the single trailing `accept` instruction $\mathcal{I}(\lambda)$, `mixed_polynomial.tex:647`).
   A set of unary $\{f\}$-structures belongs to $\mathrm{NTISP}_{\text{succ-NRAM}}(T(N), S(N))$ iff it is accepted by such an `NRAM` in $O(T(N))$ instructions using only main-memory addresses $O(S(N))$ and register contents $O(\max\{N, S(N)\})$.
2. **Standard deterministic word-RAM / bit-space `RATM`:** Random-access read-only input of length $N$ (either binary strings in $\{0,1\}^N$ or unary $\{f\}$-structures $\langle [N], f \rangle$), unit-time arithmetic/comparison/bitwise operations ($+, -, \times, \mathrm{div}, \mathrm{mod}, <, \land, \lor, \oplus$) on $K \lceil \log_2(T+2) \rceil$-bit words (where $K \ge 1$ is a fixed constant per machine). $\mathrm{DTISP}_{\text{word-RAM}}(T(N), S(N))$ bounds running time by $O(T(N))$ and active work-memory by $O(S(N))$ word-cells (hence $O(S(N)\log T(N))$ bits). Because all inequalities below are strict, replacing $T(N)$ or $S(N)$ by $T(N)\,\mathrm{polylog}\,N$ or $S(N)\,\mathrm{polylog}\,N$ leaves every theorem unchanged; hence all results apply identically to bit-space random-access Turing machines ($\mathrm{DTISP}_{\text{RATM}}$) and to deterministic successor-only RAMs ($\mathrm{DTISP}_{\text{succ-NRAM}} \subseteq \mathrm{DTISP}_{\text{word-RAM}}$).

**Theorem 1 (Subpolynomial-space separation for all $q \in (0, 1]$).**
For every constant $q \in (0, 1]$ and every constant $c \ge 1$ satisfying
$$c < \min\!\left(\sqrt{2},\; \frac{q + \sqrt{q^2 + 4}}{2}\right)$$
(equivalently, $c^2 < 2$ and $c^2 - qc - 1 < 0$; for $q \le 1/\sqrt{2}$, including $q = 1/2$, the minimum equals $\frac{q + \sqrt{q^2+4}}{2}$), we have
$$\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^q) \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}(n^c \cdot \mathrm{polylog}\,n,\; n^{o(1)}).$$
Consequently, the same non-inclusion holds for $\mathrm{NTISP}_{\text{succ-NRAM}}$ vs. $\mathrm{DTISP}_{\text{succ-NRAM}}$, $\mathrm{NTISP}_{\text{word-RAM}}$ vs. $\mathrm{DTISP}_{\text{word-RAM}}$, and $\mathrm{NTISP}_{\text{succ-NRAM}}$ (resp. $\mathrm{NTISP}_{\text{word-RAM}}$) vs. $\mathrm{DTISP}_{\text{RATM}}$. In particular, at $q = 1/2$ ($\frac{1+\sqrt{17}}{4} \approx 1.2807764 < \sqrt{2}$), for every $c < \frac{1+\sqrt{17}}{4}$,
$$\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^{1/2}) \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}(n^c, n^{o(1)}), \qquad \mathrm{LC}(2, 1) \notin \mathrm{DTISP}_{\text{word-RAM}}(n^c, n^{o(1)}) \cup \mathrm{DTISP}_{\text{RATM}}(n^c, n^{o(1)}).$$

**Theorem 2 (Positive polynomial-space separation for all $q \in (0, 1]$).**
For every constant $q \in (0, 1]$ and constants $c \ge 1$, $s > 0$, and $\alpha \in (0, 1)$ satisfying
$$\alpha + s < q c (1 - \alpha), \qquad \alpha + s < 1 - \alpha, \qquad s < q c, \qquad c^2 (1 - \alpha) < 1,$$
we have
$$\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^q) \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}(n^c \cdot \mathrm{polylog}\,n,\; n^s \cdot \mathrm{polylog}\,n).$$
In particular, at $q = 1/2$, $c = 6/5 = 1.2$, $s = 1/20 = 0.05$ (witnessed by $\alpha = 8/25 = 0.32$),
$$\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^{1/2}) \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}(n^{1.2}, n^{0.05}), \qquad \mathrm{LC}(2, 1) \notin \mathrm{DTISP}_{\text{word-RAM}}(n^{1.2}, n^{0.05}) \cup \mathrm{DTISP}_{\text{RATM}}(n^{1.2}, n^{0.05}).$$

---

## 2. Parametric Feasibility of Exponents (Lemma 1)

Since every inequality in Theorems 1 and 2 is strict and continuous in $(q, c, s)$, using $\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^{q'}) \subseteq \mathrm{NTISP}_{\text{succ-NRAM}}(n, n^q)$ for $0 < q' \le q$ and $\mathrm{DTISP}_{\text{word-RAM}}(n^c\,\mathrm{polylog}\,n, n^s\,\mathrm{polylog}\,n) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(n^{c'}\,\mathrm{polylog}\,n, n^{s'}\,\mathrm{polylog}\,n)$ for $c' \ge c$ and $s' \ge s$, we replace $q$ without loss of generality by a fixed rational $q = q_{\mathrm{num}} / q_{\mathrm{den}} \in \mathbb{Q} \cap (0, 1]$, replace $c$ by a fixed rational $c' \in \mathbb{Q} \cap [c, \infty)$ (renamed $c$), and in Theorem 2 replace $s$ by a fixed rational $s' \in \mathbb{Q} \cap [s, \infty)$ (renamed $s$), preserving all strict hypotheses.

Assume for contradiction that for some rational constants $q \in \mathbb{Q} \cap (0, 1]$, $c \in \mathbb{Q} \cap [1, \infty)$, and either $s = 0$ (meaning $N^{o(1)}$ space, Theorem 1) or $s \in \mathbb{Q} \cap (0, \infty)$ (Theorem 2),
$$\mathrm{NTISP}_{\text{succ-NRAM}}(N, N^q) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(N^c \cdot \mathrm{polylog}\,N,\; N^s \cdot \mathrm{polylog}\,N) \qquad (\star)$$
holds for all languages of unary $\{f\}$-structures (with $N^s \cdot \mathrm{polylog}\,N$ replaced by $N^{o(1)}$ in Theorem 1). Since $\mathrm{DTISP}_{\text{word-RAM}}$ is closed under complement, $(\star)$ implies the same upper bound for $\mathrm{coNTISP}_{\text{succ-NRAM}}(N, N^q)$.

Consider the following system of **strict** rational inequalities in rational parameters $a > 1$, $\alpha \in (0, 1)$, $\varepsilon_1, \varepsilon_2 > 0$, $d_0 > 0$, $d_{\mathrm{cut}} \in (0, d_0)$, and $a_{\mathrm{cut}} \in (0, a)$:
1. $a(1 - \alpha) + \varepsilon_1 > 1$ and $a\alpha + d_0 < a(1 - \alpha) + \varepsilon_1$ *(input $x$ and all $b(n)-1$ checkpoints fit in $N_1$)*.
2. $d_0 < q(a(1 - \alpha) + \varepsilon_1)$ and **$1 < q(a(1 - \alpha) + \varepsilon_1)$** *(both $x$ and $\ell(n) = O(n^{d_0}\log n)$ are $o(N_1^q)$, so $\overline{V_1}$'s work-memory fits in $o(N_1^q)$)*.
3. $a c (1 - \alpha) + c \varepsilon_1 < a c (1 - \alpha) + c \varepsilon_1 + \varepsilon_2$ *(strict slack $\varepsilon_2 > 0$ absorbs all $\mathrm{polylog}(N_1)$ overheads)*.
4. $a\alpha + d_0 < q(a c (1 - \alpha) + c \varepsilon_1 + \varepsilon_2)$ *(all guessed checkpoints fit in $o(N_2^q)$)*.
5. $s(a(1 - \alpha) + \varepsilon_1) < q(a c (1 - \alpha) + c \varepsilon_1 + \varepsilon_2)$ *($W_1$'s work-memory fits in $o(N_2^q)$; automatic when $s = 0$ since $N_1^{o(1)}\log N_1 = n^{o(1)} = o(N_2^q)$)*.
6. $c(a c (1 - \alpha) + c \varepsilon_1 + \varepsilon_2) < a_{\mathrm{cut}} < a$ *($W_2$ runs in $o(n^{a_{\mathrm{cut}}})$ time)*.
7. $s(a c (1 - \alpha) + c \varepsilon_1 + \varepsilon_2) < d_{\mathrm{cut}} < d_0$ *($W_2$ uses $o(n^{d_{\mathrm{cut}}})$ space; in Theorem 1, $N_2^{o(1)}\log N_2 = n^{o(1)} = o(n^{d_{\mathrm{cut}}})$ holds for any $d_{\mathrm{cut}} \in (0, d_0)$)*.

**Lemma 1 (Exact parametric feasibility).**
*(a) Under the hypotheses of Theorem 1 ($q \in \mathbb{Q} \cap (0, 1]$, $c \in \mathbb{Q} \cap [1, \infty)$, $c^2 < 2$, $c^2 - qc - 1 < 0$, $s = 0$), there exist rational parameters $(a, \alpha, \varepsilon_1, \varepsilon_2, d_0, d_{\mathrm{cut}}, a_{\mathrm{cut}})$ satisfying (1)–(7).*
*(b) Under the hypotheses of Theorem 2 ($q \in \mathbb{Q} \cap (0, 1]$, $c \in \mathbb{Q} \cap [1, \infty)$, $s \in \mathbb{Q} \cap (0, \infty)$, $\alpha \in (0, 1)$ with $\alpha + s < qc(1-\alpha)$, $\alpha + s < 1-\alpha$, $s < qc$, $c^2(1-\alpha) < 1$), there exist rational parameters $(a, \varepsilon_1, \varepsilon_2, d_0, d_{\mathrm{cut}}, a_{\mathrm{cut}})$ (with $\alpha$ replaced if needed by a nearby rational preserving the four strict inequalities) satisfying (1)–(7).*

*Proof.*
**(a) Theorem 1:** Since $c^2 < 2$ we have $1 - 1/c^2 < 1/2$, and since $c^2 - qc - 1 < 0$ we have $(c^2 - 1)(1 + qc) = c^2 - 1 + qc^3 - qc < qc^3$, hence $1 - 1/c^2 < \frac{qc}{1 + qc}$. Therefore the open interval
$$I \;=\; \left(1 - \frac{1}{c^2},\; \min\!\left(\frac{1}{2},\; \frac{qc}{1 + qc}\right)\right) \subseteq (0, 1/2)$$
is nonempty. Fix any rational $\alpha \in I$; then $\alpha < 1 - \alpha$, $\alpha < qc(1 - \alpha)$, and $c^2(1 - \alpha) < 1$. Pick any rational $a > \frac{1}{q(1 - \alpha)}$ (since $q \le 1$, we automatically have $q a(1 - \alpha) > 1$ and $a(1 - \alpha) > 1$). Set
$$\delta \;=\; \min\!\Big(a(1 - 2\alpha),\; q a(1 - \alpha),\; a(qc(1-\alpha) - \alpha),\; a(1 - c^2(1-\alpha))\Big) \;>\; 0.$$
Choose rational $d_0 \in (0, \delta/2)$, rational $\varepsilon_1, \varepsilon_2 > 0$ with $c^2\varepsilon_1 + c\varepsilon_2 < \delta/2$, $d_{\mathrm{cut}} = d_0 / 2 \in (0, d_0)$, and $a_{\mathrm{cut}} = \frac{1}{2}\big(c(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2) + a\big)$. Then:
- (1) $a(1-\alpha)+\varepsilon_1 > 1$ and $a\alpha + d_0 < a\alpha + \delta/2 < a(1-\alpha) < a(1-\alpha)+\varepsilon_1$;
- (2) $d_0 < \delta/2 < qa(1-\alpha) < q(a(1-\alpha)+\varepsilon_1)$ and $1 < qa(1-\alpha) < q(a(1-\alpha)+\varepsilon_1)$;
- (3) holds since $\varepsilon_2 > 0$;
- (4) $a\alpha + d_0 < a\alpha + \delta/2 < qac(1-\alpha) < q(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2)$;
- (5) and (7) hold with $s = 0$ since $N_1^{o(1)}\log N_1 = n^{o(1)} = o(N_2^q)$ and $N_2^{o(1)}\log N_2 = n^{o(1)} = o(n^{d_{\mathrm{cut}}})$;
- (6) $c(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2) = c^2 a(1-\alpha) + c^2\varepsilon_1 + c\varepsilon_2 < a - \delta + \delta/2 < a_{\mathrm{cut}} < a$.

**(b) Theorem 2:** First replace $\alpha$ if necessary by a nearby rational in $(0, 1)$ (all four hypotheses are strict and open in $\alpha$). We derive two consequences of the hypotheses:
- **Derived inequality (A):** Since $c \ge 1$, $c(1-\alpha) \le c^2(1-\alpha) < 1$.
- **Derived inequality (B):** $s < q(1 - \alpha)$. Indeed, $c^2(1-\alpha) < 1$ gives $1 - \alpha < 1/c^2$ and $\alpha > 1 - 1/c^2 = \frac{(c-1)(c+1)}{c^2}$. If $c = 1$, then $q(c-1)(1-\alpha) = 0 < \alpha$. If $c > 1$, then $q \le 1 < c + 1$ and $1 - \alpha < 1/c^2$ imply $q(c-1)(1-\alpha) < \frac{q(c-1)}{c^2} < \frac{(c-1)(c+1)}{c^2} < \alpha$. In both cases $q(c-1)(1-\alpha) < \alpha$, so
  $$s \;<\; qc(1 - \alpha) - \alpha \;=\; q(1 - \alpha) + q(c - 1)(1 - \alpha) - \alpha \;<\; q(1 - \alpha).$$
Now choose any rational $a > \frac{1}{q(1-\alpha)}$ and set $d_0 = a s$. Note that for **every** $\varepsilon_1, \varepsilon_2 > 0$:
- (1) $a(1-\alpha) + \varepsilon_1 > 1/q \ge 1$ and $a\alpha + d_0 = a(\alpha + s) < a(1-\alpha) < a(1-\alpha) + \varepsilon_1$;
- (2) $d_0 = as < qa(1-\alpha) < q(a(1-\alpha) + \varepsilon_1)$ by (B), and $1 < qa(1-\alpha) < q(a(1-\alpha) + \varepsilon_1)$;
- (3) holds since $\varepsilon_2 > 0$;
- (4) $a\alpha + d_0 = a(\alpha + s) < qac(1-\alpha) < q(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2)$;
- (5) $s(a(1-\alpha)+\varepsilon_1) < qc(a(1-\alpha)+\varepsilon_1) < q(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2)$ since $s < qc$.
Finally, because $\delta_{\mathrm{time}} = a(1 - c^2(1-\alpha)) > 0$ and $\delta_{\mathrm{space}} = as(1 - c(1-\alpha)) > 0$ (by (A)), choose rational $\varepsilon_1, \varepsilon_2 > 0$ satisfying $c^2\varepsilon_1 + c\varepsilon_2 < \delta_{\mathrm{time}}$ and $s(c\varepsilon_1 + \varepsilon_2) < \delta_{\mathrm{space}}$, and set
$$a_{\mathrm{cut}} = \frac{c(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2) + a}{2}, \qquad d_{\mathrm{cut}} = \frac{s(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2) + d_0}{2}.$$
Then (6) and (7) hold strictly. $\square$

*(Concrete rational witnesses verified by `verify.py`: at $q = 1/2, c = 51/40, s = 0$: $a = 5, \alpha = 389/1000, d_0 = 1/1000, d_{\mathrm{cut}} = 1/2000, \varepsilon_1 = \varepsilon_2 = 1/1000, a_{\mathrm{cut}} = 498/100$; at $q = 1/2, c = 6/5, s = 1/20, \alpha = 8/25$: $a = 5, d_0 = 1/4, d_{\mathrm{cut}} = 9/40, \varepsilon_1 = \varepsilon_2 = 1/1000, a_{\mathrm{cut}} = 495/100$. Both satisfy $qa(1-\alpha) > 1.5 > 1$.)*

---

## 3. Literal Successor-Only `NRAM` Simulation Toolkit (Lemma 2)

To place $\overline{V_1}$ and $L_{\mathrm{pad}}$ inside literal $\mathrm{NTISP}_{\text{succ-NRAM}}(N, N^q)$ using **only** instructions `(1)`–`(12)` of `mixed_polynomial.tex:631–639` with accumulators $A, B_1$, we establish the following deterministic preprocessing and simulation primitives. Reserve the first $C = 32$ main-memory cells $R[0], \dots, R[C-1]$ as fixed $O(1)$-time scratch registers $S_0, \dots, S_{C-1}$ (reading or writing $S_r$ takes $r + 2 = O(1)$ instructions via `A := 0`, $r$ copies of `A := A + 1`, and `A := R(A)` / `R(A) := B_1`; testing `S_r = S_t`, `A = c`, `S_r := S_r ± 1`, indirect loads `A := R(S_p)`, indirect stores `R(S_p) := S_v`, and input queries `A := f(S_p)` each take $O(1)$ instructions using only $A$ and $B_1$).

**Lemma 2 (Exact successor-only `NRAM` primitives in $O(N)$ time and $O(N^q)$ space).**
Fix a rational $q = q_{\mathrm{num}}/q_{\mathrm{den}} \in \mathbb{Q} \cap (0, 1]$. On any unary $\{f\}$-structure $\langle [N], f \rangle$ (with $N$ sufficiently large so $k = \lfloor q \cdot (\lfloor \log_2 N \rfloor + 1) \rfloor \ge 2$ and $P = 2^k > L_{\mathrm{bits}} = \lfloor \log_2 N \rfloor + 1$, so Scan 1 leaves no stale `1`s in `MEM` and Scan 1b fits in `MEM`), a literal successor-only `NRAM` using only instructions `(1)`–`(12)` of `mixed_polynomial.tex:631–639` can deterministically execute:
1. **Scan 1 & Power-of-2 Table Size ($O(N)$ instructions, $O(\log N)$ space):** Loop $p$ from $0$ up to $L = N$ (`A := A + 1`), incrementing an LSB-first binary counter stored at $R[C], R[C+1], \dots, R[C + L_{\mathrm{bits}} - 1]$ (where $L_{\mathrm{bits}} = \lfloor \log_2 N \rfloor + 1$). Because bit $j$ flips $\lfloor N / 2^j \rfloor$ times, the total number of bit-flips is $< 2N$, giving strictly $O(N)$ instructions and max address $C + L_{\mathrm{bits}} = O(\log N)$. Compute $k = \lfloor q_{\mathrm{num}} L_{\mathrm{bits}} / q_{\mathrm{den}} \rfloor$ into scratch register $S_k$ by repeated $+1$/$-1$ in $O(\log N)$ instructions. Then $P = 2^k$ satisfies $\frac{1}{2} N^q < P \le 2 N^q$, so $P = \Theta(N^q)$.
2. **Shifted Doubling Table `DOUBLE` ($O(P) = O(N^q)$ instructions, addresses $< C + P$, contents $\le C + 2P$):** Overwrite $R[C \dots C + P - 1]$ with $R[C + v] = 2v + C$ for all $0 \le v < P$: initialize $R[C] := C$, $R[C+1] := C + 2$, `ptr := C + 2`, `val := C + 4`, `limit := C + 2`, and repeat $k - 1$ times:
   - Compute `new_limit := R[limit - 1] + 2` (by invariant, `limit` $= C + 2^j$, so `R[limit - 1]` $= 2(2^j - 1) + C = C + 2^{j+1} - 2$ and `new_limit` $= C + 2^{j+1}$);
   - While `ptr != new_limit`: set `R[ptr] := val`, `ptr := ptr + 1`, `val := val + 2`;
   - Set `limit := new_limit`.
   At termination, `mem_base` $= C + P$ and $R[C + v] = 2v + C$ for every $0 \le v < P$. Allocate general work-memory $\mathrm{MEM}[0 \dots P - 1]$ at main-memory addresses $R[C + P \dots C + 2P - 1]$ (all addresses $< C + 2P = O(N^q)$).
3. **Random Access to $\mathrm{MEM}[u]$ ($O(\log N)$ instructions per access):** Given any $k$-bit binary index $u = (b_{k-1}, \dots, b_0)$ stored in $k$ consecutive cells of $\mathrm{MEM}$, initialize `cur := C + 1` (representing the implicit leading bit $1$ for the $+P$ offset) and loop $j = k - 1$ down to $0$:
   - Execute `cur := R[cur]` (maps $C + v \mapsto C + 2v$ in one `A := R(A)` instruction; at every step $1 \le v < P$, so `cur` lies strictly inside `DOUBLE`);
   - If $b_j = 1$, execute `cur := cur + 1` (maps $C + 2v \mapsto C + 2v + 1$).
   After $k$ iterations, `cur` $= C + (P + u) = (C + P) + u$, giving direct `A := R(cur)` / `R(cur) := B_1` access to $\mathrm{MEM}[u]$ in $O(k) = O(\log N)$ instructions.
4. **Scan 1b, Exact Binary Arithmetic, and Binary-to-Integer Conversion ($O(N)$ instructions):** Re-run the $O(N)$-instruction binary counter from $0$ to $L = N$ to store the $L_{\mathrm{bits}}$-bit binary representation of $N$ in $\mathrm{MEM}[0 \dots L_{\mathrm{bits}} - 1]$. Using fixed $O(\log N)$-bit binary register slots in $\mathrm{MEM}$, ripple-carry addition/subtraction, comparison, bitwise ops, grade-school multiplication, and binary long division (`div`, `mod`) run in $O(\mathrm{polylog}\,N)$ instructions and $O(\log N)$ bits of $\mathrm{MEM}$. For any fixed rational exponent $e = u/v > 1$ ($u, v \in \mathbb{Z}_{>0}$ constants), exact integer powering checks $\lceil n^{u/v} \rceil = N \iff (N - 1)^v < n^u \le N^v$ in $O(\mathrm{polylog}\,N)$ instructions, recovering $n$ uniquely via binary search. Any binary integer $m < N$ stored in $\mathrm{MEM}$ is converted into an integer scratch register in strictly $O(m + \log N) \le O(N)$ instructions by counting $r$ up from $0$ with a binary counter (zeroed in $O(\log N)$ afterward) while maintaining an integer scratch register `mis` tracking the Hamming distance between the counter and $m$ ($O(1)$ update per bit-flip; halt when `mis = 0`).
5. **Deterministic Word-RAM Simulation inside $\mathrm{MEM}$:** Any fixed deterministic word-RAM (with fixed word-width factor $K$) executing $T$ steps and $\le S$ active cells (where $O(S \log N) < P / 2$ and all input queries are served from $\mathrm{MEM}$ or constants) is simulated deterministically inside $\mathrm{MEM}$ — representing all registers and a balanced BST of active nonzero cells (deleting zeroed cells onto a free list so the allocated node pool stays $\le S$) using bit-arrays in $\{0, 1\}$ — in $O(T \cdot \mathrm{polylog}\,N)$ instructions, max main-memory address $< C + 2P = O(N^q)$, and max register content $\le \max(N, C + 2P) = O(N)$. $\square$

*(All core primitives of Lemma 2 — Scan 1, `DOUBLE` table build, arbitrary $k$-bit `MEM[u]` read/write, and Scan 2 below — are directly executed on a literal 12-instruction `NRAM` interpreter in `verify.py`.)*

---

## 4. Indirect Diagonalization (Steps 0–4) & Transfer to $\mathrm{LC}(2, 1)$

Fix rational parameters $(a, \alpha, \varepsilon_1, \varepsilon_2, d_0, d_{\mathrm{cut}}, a_{\mathrm{cut}})$ from Lemma 1, and fix a finite threshold $n_0 \ge 16$ large enough that for all $n \ge n_0$: $b(n) \ge 2$, $N_1(n)$ and $N_2(n)$ satisfy the threshold of Lemma 2 ($k \ge 2$ and $P > L_{\mathrm{bits}}$), $N_1(n)$ and $N_2(n)$ are strictly increasing (indeed $(n+1)^e - n^e > e > 1$ for any $e > 1, n \ge 1$), and $\overline{V_1}$'s $o(N_1^q)$ memory allocation fits strictly inside $P/2$. *(A second threshold $n_1 \ge n_0$, depending on $W_1$, is fixed in Step 3 below.)*

### Step 0: Diagonalization language $L$
Construct a deterministic word-RAM $M$ (with fixed integer word-width multiplier $\lceil a + 2 \rceil$, i.e., $\lceil a + 2 \rceil \lceil \log_2(n + 2) \rceil$ bits) deciding a language $L \subseteq \{0,1\}^*$ in
$$\mathrm{DTISP}_{\text{word-RAM}}(n^a, n^{d_0}) \;\setminus\; \mathrm{DTISP}_{\text{word-RAM}}\big(o(n^{a_{\mathrm{cut}}}),\; o(n^{d_{\mathrm{cut}}})\big).$$
Fix an effective enumeration of all pairs $(P_e, K_e)$ of deterministic word-RAM programs $P_e$ and word-width multipliers $K_e \in \mathbb{Z}_{\ge 1}$ (each pair appearing infinitely often). On input $x \in \{0,1\}^n$ (for $n \ge 16$), decode the pair $(P_e, K_e)$ encoded in the first $\lceil \log_2 \log_2 \log_2 n \rceil$ bits of $x$, so both $|P_e|$ and $K_e$ are $O(\log\log n)$. Compute $\lfloor n^{a_{\mathrm{cut}}} \rfloor$ and $\lfloor n^{d_{\mathrm{cut}}} \rfloor$ via exact integer powering/binary search in $O(\mathrm{polylog}\,n)$ time. Simulate $P_e(x)$ for at most $\lfloor n^{a_{\mathrm{cut}}} \rfloor$ steps, storing each $K_e \lceil \log_2(n^{a_{\mathrm{cut}}} + 2) \rceil$-bit word of $P_e$ as $O(K_e)$ machine words of $M$ and maintaining at most $\lfloor n^{d_{\mathrm{cut}}} \rfloor$ active work-cells in a balanced BST. If $P_e(x)$ halts within both bounds (and within word width $K_e \lceil \log_2(n^{a_{\mathrm{cut}}}+2) \rceil$), output $1 - P_e(x)$; else output $0$.
- **Upper bound:** Each simulated step takes $O(K_e^2 + K_e \log n) = O(\log n \cdot \log\log n)$ steps of $M$ and each active cell uses $O(K_e) = O(\log\log n)$ machine words of $M$. Thus $M$ runs in time $O(n^{a_{\mathrm{cut}}} \log n \log\log n) \le O(n^a)$ (since $a_{\mathrm{cut}} < a$) and active space $O(n^{d_{\mathrm{cut}}} \log\log n) \le O(n^{d_0})$ (since $d_{\mathrm{cut}} < d_0$). Hence $L \in \mathrm{DTISP}_{\text{word-RAM}}(n^a, n^{d_0})$.
- **Lower bound:** Suppose some deterministic word-RAM $P^*$ with word-width constant $K^*$ decides $L$ in time $o(n^{a_{\mathrm{cut}}})$ and active space $o(n^{d_{\mathrm{cut}}})$. Pick an index $e$ encoding $(P^*, K^*)$ and a sufficiently large $n$ such that the code of $e$ fits in $\lceil \log_2\log_2\log_2 n \rceil$ bits and $P^*$ uses strictly fewer than $\lfloor n^{a_{\mathrm{cut}}} \rfloor$ steps and $\lfloor n^{d_{\mathrm{cut}}} \rfloor$ active cells on all inputs of length $n$. On $x \in \{0,1\}^n$ prefixed by $e$, $M(x)$ faithfully simulates $P^*(x)$ and outputs $1 - P^*(x)$, a contradiction.

### Step 1: Block decomposition
Modify $M$ (preserving $L$ and its asymptotic bounds) so that upon halting it self-loops in its halting state indefinitely (leaving the accept/reject flag and memory unchanged, hence through step $b(n)t_1(n) \ge T(n) = \lceil n^a \rceil$) while never exceeding $S(n) = \lceil n^{d_0} \rceil$ active cells. Split $M(x)$'s run into $b(n) = \lceil n^{a\alpha} \rceil$ blocks of length $t_1(n) = \lceil T(n) / b(n) \rceil = \Theta(n^{a(1-\alpha)})$.
Encode each configuration $C_j$ ($1 \le j \le b(n)-1$) as a canonical bitstring of fixed length $\ell(n) = \Theta(n^{d_0} \log n)$ bits containing: a valid instruction pointer, register contents, step counter equal to $j \cdot t_1(n)$, an active-cell count $r \le S(n)$, and a strictly ascending list of $r$ nonzero `(address, value)` pairs followed by $S(n) - r$ all-zero dummy entries. Let $C_0(x)$ be the unique initial configuration on $x$ (step $0$). Then for every $n \ge n_0$ and $x \in \{0,1\}^n$,
$$x \in L \iff \exists\, C_1, \dots, C_{b(n)-1} \in \{0,1\}^{\ell(n)} \;:\; \forall\, i \in \{1, \dots, b(n)\},\; \mathrm{Valid}_M(x, C_{i-1}, C_i, i),$$
where for $i < b(n)$, $\mathrm{Valid}_M(x, C_{i-1}, C_i, i)$ holds iff $C_{i-1}$ (for $i > 1$; $C_0(x)$ for $i = 1$) and $C_i$ are canonical and simulating $M$ on $x$ from $C_{i-1}$ for $t_1(n)$ steps never exceeds $S(n)$ active cells and produces $C_i$; for $i = b(n)$, $C_{b(n)}$ is omitted and $\mathrm{Valid}_M$ checks canonicity of $C_{b(n)-1}$, simulates $M$ for $t_1(n)$ steps (within $S(n)$ cells), and verifies that the resulting state is accepting.

### Step 2: Eliminate $\forall$ via $(\star)$ on literal successor-only `NRAM`
Let $N_1(n) = \lceil n^{a(1-\alpha) + \varepsilon_1} \rceil$. Define the language $V_1$ of unary $\{f\}$-structures $\langle [N_1], f \rangle$ such that $N_1 = N_1(n)$ for some $n \ge n_0$, the sequence $(f(0), \dots, f(N_1 - 1))$ has the exact format
$$x \;,\; 2 \;,\; C_1 \;,\; 2 \;,\; \cdots \;,\; 2 \;,\; C_{b(n)-1} \;,\; 3 \;,\; 0^{N_1(n) - (n + (b(n)-1)(\ell(n)+1) + 1)}$$
(encoding `#` as $2$, `$` as $3$, and bits of $x, C_j$ as $\{0, 1\} \subseteq [N_1]$; well-defined for all $n \ge n_0$ by inequality (1)), and $\forall i \in \{1, \dots, b(n)\},\; \mathrm{Valid}_M(x, C_{i-1}, C_i, i)$.

**Claim 1:** $\overline{V_1} \in \mathrm{NTISP}_{\text{succ-NRAM}}(N_1, N_1^q)$.
*Proof:* On input $\langle [N_1], f \rangle$:
1. First perform an $O(1)$-instruction check accepting immediately if $N_1 < N_1(n_0)$. Otherwise apply Lemma 2(1–4) to build `DOUBLE` ($P = 2^k = \Theta(N_1^q)$), obtain $N_1$ in binary, and test whether $N_1 = N_1(n)$ for some $n \ge n_0$ (if not, **accept immediately** since the structure is not in $V_1$). Compute $b(n), t_1(n), \ell(n)$ in binary ($O(\mathrm{polylog}\,N_1)$ instructions).
2. Nondeterministically guess $i \in \{1, \dots, b(n)\}$ bit-by-bit in binary using `guess(A)` (checking each bit is $0$ or $1$, rejecting if out of range). Using Lemma 2(4)'s Hamming-distance converter, convert $n, \ell(n), b(n), i$ (all $< N_1$) into integer scratch registers $S_n, S_\ell, S_b, S_i$ (and $S_{i-1} := S_i - 1$) in $O(N_1)$ instructions.
3. **Single linear Scan 2 ($p = 0, \dots, N_1 - 1$, strictly $O(N_1)$ instructions):**
   - *Phase 0 ($x$, length $n$):* Count `rem` from $S_n$ down to $0$; for each $p$, read `sym := f(p)`, **accept immediately** if `sym` $\notin \{0,1\}$, and store `sym` sequentially into $\mathrm{MEM}[\mathrm{base}_x + \dots]$. At $p = n$, read `f(p)` and **accept** if $\neq 2$.
   - *Phase 1 (blocks `blk` $= 1, \dots, b(n)-1$):* For each `blk`, count `rem` from $S_\ell$ down to $0$; verify every `f(p)` $\in \{0,1\}$ (**accept** on mismatch), copying sequentially into $\mathrm{MEM}[\mathrm{base}_{\mathrm{prev}} + \dots]$ when `blk` $= S_{i-1}$ and into $\mathrm{MEM}[\mathrm{base}_{\mathrm{next}} + \dots]$ when `blk` $= S_i$. After the $\ell(n)$ bits, increment `blk`; verify the trailing delimiter is $3$ (`$`) if `blk` $= S_b$, else $2$ (`#`), **accepting** on mismatch.
   - *Phase 2 (zero padding, remaining $p < L$):* Verify `f(p) = 0` for every remaining $p$, **accepting** on mismatch.
   Note that Phase 0–2 deterministically catch **every** format error in $O(N_1)$ instructions and copy $x$ (length $n$), $C_{i-1}$ (if $i > 1$), and $C_i$ (if $i < b(n)$) into $\mathrm{MEM}$; the total $\mathrm{MEM}$ footprint is $n + 2\ell(n) + O(\log N_1) = O(n + n^{d_0}\log n) = o(N_1^q) < P/2$ by inequalities (2).
4. **Block simulation inside $\mathrm{MEM}$:** Never querying $f$ again, use Lemma 2(5) to check canonicity of $C_{i-1}$ (checking valid instruction pointer, step counter $= (i-1)t_1(n)$, $r \le S(n)$, strictly ascending addresses, all $r$ listed values nonzero, and zero padding; synthesizing $C_0(x)$ if $i = 1$) and $C_i$ (if $i < b(n)$, with step counter $= i t_1(n)$) — accepting immediately if malformed — and simulate deterministic word-RAM $M$ on $x$ from $C_{i-1}$ for $t_1(n)$ steps via a balanced BST in $\mathrm{MEM}$ (accepting if active cells exceed $S(n)$). For $i < b(n)$, compare the final BST in-order against $C_i$ (in $O(S(n)\,\mathrm{polylog}\,N_1) = o(N_1)$ instructions) and accept iff they differ; for $i = b(n)$, accept iff the resulting state is non-accepting.
- **Time:** $O(N_1 + P + t_1(n)\,\mathrm{polylog}\,N_1) = O(N_1)$ since $t_1(n)\,\mathrm{polylog}\,N_1 = O(n^{a(1-\alpha)}\,\mathrm{polylog}\,n) = o(N_1)$ by $\varepsilon_1 > 0$.
- **Space:** All addresses $< C + 2P = O(N_1^q)$ and all register contents $\le \max(N_1, C + 2P) = O(N_1)$. $\square$

Applying $(\star)$ to $\overline{V_1}$ and complementing yields a **fixed** deterministic word-RAM $W_1$ deciding $V_1$ in time $O(N_1^c\,\mathrm{polylog}\,N_1)$ and active space $O(N_1^s\,\mathrm{polylog}\,N_1)$ cells (or $N_1^{o(1)}$ cells in Theorem 1).

### Step 3: Eliminate $\exists$ via $(\star)$ on literal successor-only `NRAM`
Let $N_2(n) = \lceil n^{ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2} \rceil$. Define the language $L_{\mathrm{pad}}$ of unary $\{f\}$-structures $\langle [N_2], f \rangle$ such that $N_2 = N_2(n)$ for some $n \ge n_0$, $f(0 \dots n-1) \in \{0,1\}^n$ defines $x \in L$, $f(n) = 2$, and $f(p) = 0$ for all $n < p < N_2$.

**Claim 2:** $L_{\mathrm{pad}} \in \mathrm{NTISP}_{\text{succ-NRAM}}(N_2, N_2^q)$.
*Proof:* Given the fixed machine $W_1$, fix a second constant threshold $n_1 \ge n_0$ large enough that for all $n \ge n_1$, $W_1$'s simulated space (plus $x$ and all $b(n)-1$ checkpoints) fits strictly inside $P/2$ for $P = \Theta(N_2(n)^q)$. On input $\langle [N_2], f \rangle$:
1. First handle the finitely many sizes $N_2 < N_2(n_1)$ directly via a fixed constant-size branching tree checking $N_2 = N_2(n)$ ($n_0 \le n < n_1$) and the hardcoded finite set $L \cap \{0,1\}^{< n_1}$ ($O(1)$ instructions, $0$ main memory). For $N_2 \ge N_2(n_1)$, apply Lemma 2(1–4) to build `DOUBLE` ($P = 2^k = \Theta(N_2^q)$), recover $n \ge n_1$ uniquely from $N_2 = N_2(n)$ (rejecting if none exists), compute $b(n), \ell(n), N_1(n)$ in binary, and convert $n$ into integer scratch register $S_n$ ($O(N_2)$ instructions).
2. **Single linear Scan 2 ($p = 0, \dots, N_2 - 1$, strictly $O(N_2)$ instructions):** Verify $f(p) \in \{0,1\}$ for $p < n$ while copying $x[p] = f(p)$ sequentially into $\mathrm{MEM}[\mathrm{base}_x + p]$, verify $f(n) = 2$, and verify $f(p) = 0$ for $p > n$ (rejecting on any mismatch). Never query $f$ again.
3. **Guess checkpoints:** Nondeterministically guess $(b(n)-1)\ell(n)$ bits via `guess(A)` (checking each bit is $0$ or $1$, else rejecting), storing $C_1, \dots, C_{b(n)-1}$ sequentially into $\mathrm{MEM}[\mathrm{base}_C + \dots]$. Time and space: $O(b(n)\ell(n)) = O(n^{a\alpha + d_0}\log n) = o(N_2^q)$ by inequality (4).
4. **Simulate $W_1$ inside $\mathrm{MEM}$:** Using Lemma 2(5), deterministically simulate word-RAM $W_1$ on virtual unary structure $\langle [N_1(n)], f_y \rangle$ encoding $(x, 2, C_1, 2, \dots, 2, C_{b(n)-1}, 3, 0^{\mathrm{pad}})$ without materializing it: each read query $f_y(p)$ ($p \in [N_1(n)]$) is served in $O(\mathrm{polylog}\,N_1)$ instructions via $O(\log N_1)$-bit offset arithmetic and `DOUBLE`-indexed lookup into $\mathrm{MEM}[\mathrm{base}_x + \dots]$ or $\mathrm{MEM}[\mathrm{base}_C + \dots]$ (or returning constants $2, 3, 0$). Accept iff $W_1$ accepts.
- **Time:** $O(N_2 + P + b(n)\ell(n) + N_1(n)^c\,\mathrm{polylog}\,N_1) = O(N_2)$ by inequalities (1) and (3).
- **Space:** Total $\mathrm{MEM}$ cells used is $O(n + b(n)\ell(n) + N_1(n)^s\,\mathrm{polylog}\,N_1 + \log N_2) = o(N_2^q) < P/2$ by inequalities (2), (4), and (5) (since $N_1^q \le N_2^q$, $n = o(N_1^q) \subseteq o(N_2^q)$; in Theorem 1, $N_1^{o(1)}\log N_1 = n^{o(1)} = o(N_2^q)$). All addresses are $< C + 2P = O(N_2^q)$ and all register contents are $\le \max(N_2, C + 2P) = O(N_2)$. $\square$

### Step 4: Contradiction
Applying $(\star)$ to $L_{\mathrm{pad}}$ yields a **fixed** deterministic word-RAM $W_2$ deciding $L_{\mathrm{pad}}$ in time $O(N_2^c\,\mathrm{polylog}\,N_2)$ and active space $O(N_2^s\,\mathrm{polylog}\,N_2)$ cells (or $N_2^{o(1)}$ in Theorem 1).
To decide $x \in L$ (for $|x| = n$) on a deterministic word-RAM: hardcode the finite set $L \cap \{0,1\}^{< n_0}$ in $O(1)$ time/space; for $n \ge n_0$, simulate $W_2$ on the virtual unary $\{f\}$-structure $\langle [N_2(n)], f_z \rangle$ where $f_z(p) = x[p]$ for $p < n$, $f_z(n) = 2$, and $f_z(p) = 0$ for $n < p < N_2(n)$ (each virtual query takes $O(1)$ word-RAM time, or $O(\mathrm{polylog}\,n)$ on a bit-space `RATM`). This decides $L$ in:
- **Time:** $O(N_2(n)^c\,\mathrm{polylog}\,n) = O(n^{c(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2)}\,\mathrm{polylog}\,n) = o(n^{a_{\mathrm{cut}}})$ by strict inequality (6).
- **Space:** $O(N_2(n)^s\,\mathrm{polylog}\,n) = O(n^{s(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2)}\,\mathrm{polylog}\,n) = o(n^{d_{\mathrm{cut}}})$ by strict inequality (7) (and $n^{o(1)} = o(n^{d_{\mathrm{cut}}})$ in Theorem 1).

This directly contradicts Step 0's lower bound $L \notin \mathrm{DTISP}_{\text{word-RAM}}(o(n^{a_{\mathrm{cut}}}), o(n^{d_{\mathrm{cut}}}))$, completing the proof of Theorems 1 and 2. $\square$

*(Remark on binary-string languages: For standard $\mathrm{NTISP}_{\text{word-RAM}}$ vs. $\mathrm{DTISP}_{\text{word-RAM}}$ / $\mathrm{DTISP}_{\text{RATM}}$ classes over $\{0,1\}^*$, encoding $\{0, 1, 2, 3\}$ as 2-bit blocks replaces $N_1(n), N_2(n)$ by $2N_1(n), 2N_2(n)$, preserving strict monotonicity and all asymptotic bounds.)*

### Transfer to $\mathrm{LC}(2, 1)$
In `cs/0606058` (`Theorem \ref{big th}(i)`, `mixed_polynomial.tex:1394–1504`), Chapdelaine and Grandjean prove that if a deterministic RAM $\mathcal{R}$ decides $\mathrm{LC}(2, 1)$ in time $O(T(O(m)))$ and space $O(S(O(m)))$, then **every** unary $\{f\}$-structure language $\mathcal{P} \in \mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2})$ is decided by a deterministic word-RAM $\mathcal{R}'$ in time $O(T(O(m)))$ and space $O(S(O(m)))$ (via constant-time, constant-space on-the-fly computation of the linear-sized reduction using `div`/`mod` at `L1491`, aligning `L1485` with `L1217`'s $n - 1 = \lceil m^{1/2} \rceil$; under binary encoding of length $M_{\mathrm{bit}} = \Theta(m \log m)$ on a bit-space `RATM`, `div`/`mod` and the length factor add $O(\mathrm{polylog}\,m)$ time — e.g., $O(m^c \log^{c+2} m)$ — and $O(\log m)$ bits per query). Hence:
- If $\mathrm{LC}(2, 1) \in \mathrm{DTISP}_{\text{word-RAM}}(m^c, m^{o(1)}) \cup \mathrm{DTISP}_{\text{RATM}}(m^c, m^{o(1)})$, then $\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(m^c\,\mathrm{polylog}\,m, m^{o(1)})$, contradicting Theorem 1 for every $c < \frac{1+\sqrt{17}}{4}$.
- If $\mathrm{LC}(2, 1) \in \mathrm{DTISP}_{\text{word-RAM}}(m^{1.2}, m^{0.05}) \cup \mathrm{DTISP}_{\text{RATM}}(m^{1.2}, m^{0.05})$, then $\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(m^{1.2}\,\mathrm{polylog}\,m, m^{0.05}\,\mathrm{polylog}\,m)$, contradicting Theorem 2. $\square$
