# Settlement of Brzozowski–Li–Ye (2010/2012): Inconvenient 4-Variable Boolean Functions Exist

**Target:** Janusz Brzozowski, Baiyu Li, and Yuli Ye, *"On the Complexity of the Evaluation of Transient Extensions of Boolean Functions"*, `arXiv:1008.1666v1` (`2010_DCFS_BrzozowskiLiYe.tex`, §7 `L777`):
*"It remains open whether there is an inconvenient 4-variable function."*

**Answer:** **YES — inconvenient 4-variable Boolean functions exist.** Out of the $65,536$ Boolean functions on $4$ variables ($222$ NPN equivalence classes), $14$ classes ($942$ functions) are degenerate, **exactly $16$ non-degenerate NPN classes ($7,424$ functions) are inconvenient**, and **the remaining $192$ non-degenerate NPN classes ($57,170$ functions) are unconditionally convenient for all proper vectors $\mathbf{x} \in \mathbf{T}^4$**. Furthermore, $11$ of the $16$ inconvenient classes refute the literal bidirectional equality claimed in `Proposition 2` (`prop:complete`) of `arXiv:1008.1666v1`.

---

## 1. Preliminaries and Walk Characterization (`Theorem 2` of `1008.1666v1`)

Write $\mathbf{x} = \langle \alpha; m_1, m_2, m_3, m_4 \rangle \in \mathbf{T}^4$ for the proper transient vector with initial bits $\alpha = (\alpha_1, \alpha_2, \alpha_3, \alpha_4) \in \{0,1\}^4$ and component change counts $m_i = \Delta(\mathbf{x}_i) \ge 1$. Its characteristic vector is $\tilde{\mathbf{x}} = \langle \alpha; \tilde{m}_1, \tilde{m}_2, \tilde{m}_3, \tilde{m}_4 \rangle$, where $\tilde{m}_i = 1$ if $m_i$ is odd and $\tilde{m}_i = 2$ if $m_i$ is even.

By `Definition 4` and `Theorem 2` (`thm:pathwalks`, `L523–557`) of Brzozowski–Li–Ye, paths $P$ in the transient digraph $D_f(\mathbf{x})$ from $\alpha(\mathbf{x})$ to $\mathbf{x}$ are in cost-preserving bijection with walks $W = w^0, w^1, \dots, w^r$ ($r = \sum_{i=1}^4 m_i$) on the Boolean $4$-cube $C^4$ such that:
1. $w^0 = \alpha(\mathbf{x})$,
2. each step $(w^{t-1}, w^t)$ flips one coordinate $i \in \{1,2,3,4\}$, and coordinate $i$ is flipped **exactly $m_i$ times** (forcing $w^r = \omega(\mathbf{x})$ with $\omega_i = \alpha_i \oplus (m_i \bmod 2)$).

The cost $c_W$ of walk $W$ is the number of *dead* edges $\{t \in [r] : f(w^{t-1}) = f(w^t)\}$, and $c_f(\mathbf{x}) = \min_{W \text{ walk for } \mathbf{x}} c_W$. By `Lemma 1` (`lem:off1`, `L651–654`), all walks for vectors with the same $(\alpha, \omega)$ satisfy $c_W \equiv r + (f(\alpha) \oplus f(\omega)) \pmod 2$.

---

## 2. Explicit Minimal Witness (`0x0181`, Weight $3$, Cost Rise $1 \to 3$)

Define $f_* : \{0,1\}^4 \to \{0,1\}$ by
$$f_*(x_1, x_2, x_3, x_4) := x_2' x_3' x_4' + x_1' x_2 x_3 x_4.$$
Thus $f_*^{-1}(1) = \{0000, 1000, 0111\}$ (truth table `0x0181` in indexing $\sum_{i=1}^4 x_i 2^{4-i}$).

**Lemma 1 (Non-degeneracy).** *$f_*$ depends on all $4$ variables:*
- $x_1$: $f_*(0111) = 1 \neq 0 = f_*(1111)$;
- $x_2$: $f_*(0000) = 1 \neq 0 = f_*(0100)$;
- $x_3$: $f_*(0000) = 1 \neq 0 = f_*(0010)$;
- $x_4$: $f_*(0000) = 1 \neq 0 = f_*(0001)$. $\square$

**Theorem 1 ($f_*$ is inconvenient).** *Let $\tilde{\mathbf{x}} = (01, 01, 010, 010) = \langle 0000; 1, 1, 2, 2 \rangle$ and $\mathbf{x} = (0101, 01, 010, 010) = \langle 0000; 3, 1, 2, 2 \rangle$, so $\tilde{\mathbf{x}}$ is the characteristic vector of the proper prolongation $\mathbf{x}$. Then:*
$$c_{f_*}(\tilde{\mathbf{x}}) = 1 \qquad \text{and} \qquad c_{f_*}(\mathbf{x}) = 3.$$

*Proof.* Both vectors start at $\alpha = 0000$ ($f_*(0000)=1$) and end at $\omega = 1100$ ($f_*(1100)=0$) with even total length ($6$ and $8$), so by `Lemma 1` (`lem:off1`) every walk for $\tilde{\mathbf{x}}$ or $\mathbf{x}$ has **odd** cost $c_W \ge 1$.

1. **Exact cost $c_{f_*}(\tilde{\mathbf{x}}) = 1$:** The walk
   $$W_0 = 0000(1) \to 0010(0) \to 0000(1) \to 0001(0) \to 0000(1) \to 1000(1) \to 1100(0)$$
   flips $(x_3, x_3, x_4, x_4, x_1, x_2)$ in order (counts $(1,1,2,2)$) and has a single dead edge $0000 \to 1000$, giving $c_{W_0} = 1$. Since $c_W \ge 1$ is odd, $c_{f_*}(\tilde{\mathbf{x}}) = 1$.

2. **Upper bound $c_{f_*}(\mathbf{x}) \le 3$:** Inserting $1000(1) \to 0000(1) \to 1000(1)$ before the last step of $W_0$ gives a walk for $\mathbf{x}$ of cost $3$.

3. **Lower bound $c_{f_*}(\mathbf{x}) \ge 3$:** Suppose for contradiction that there exists a walk $W = w^0, w^1, \dots, w^8$ for $\mathbf{x} = \langle 0000; 3, 1, 2, 2 \rangle$ with cost $c_W = 1$. Let $k_2 \in \{1, \dots, 8\}$ be the unique step flipping $x_2$ ($0 \to 1$), so $w^0, \dots, w^{k_2-1}$ lie in the subcube $x_2 = 0$ and $w^{k_2}, \dots, w^8$ lie in $x_2 = 1$.
   - Notice that in the subcube $x_2 = 0$, the only vertices with $f_* = 1$ are $0000$ and $1000$, which are adjacent along $x_1$. Hence **every** $x_1$-edge in $x_2 = 0$ is dead ($0000 \leftrightarrow 1000$ has $1 \leftrightarrow 1$, and all others have $0 \leftrightarrow 0$).
   - If $k_2 = 8$, all $3$ $x_1$-steps occur in $x_2 = 0$, forcing $c_W \ge 3$, contradiction.
   - Hence $k_2 < 8$, so the final step $w^7 \to w^8 = 1100$ takes place inside $x_2 = 1$ (flipping $x_1, x_3,$ or $x_4$). The three neighbors of $1100$ in $x_2 = 1$ are $0100, 1110, 1101$, and all three satisfy $f_* = 0 = f_*(1100)$. Therefore, the final edge $w^7 \to w^8$ is **dead**. Since $c_W = 1$, all earlier seven edges $w^0 \to w^1 \to \dots \to w^7$ must be **live** (zero dead edges!).
   - Because no step in $w^0 \to \dots \to w^7$ can be dead, **zero** $x_1$-steps can occur in $x_2 = 0$. Consequently, all three $x_1$-steps occur inside $x_2 = 1$ on $w^{k_2}, \dots, w^8$.
   - Moreover, since $w^7 \in \{0100, 1110, 1101\}$ has $f_*(w^7) = 0$: if $w^7 \to w^8$ flips $x_1$, then $w^7 = 0100$ and the other two $x_1$-steps occurred on $w^{k_2}, \dots, w^7$; otherwise $w^7 \in \{1110, 1101\}$ and all three $x_1$-steps occurred on $w^{k_2}, \dots, w^7$. In either case, at least **two** $x_1$-steps occur on the live subwalk $w^{k_2} \to \dots \to w^7$ inside $x_2 = 1$.
   - Inside $x_2 = 1$, the **only** vertex with $f_* = 1$ is $0111$, so the **only** live $x_1$-edge in $x_2 = 1$ is $0111 \leftrightarrow 1111$. Since $x_1 = 0$ at $w^{k_2}$ (no $x_1$-steps before $k_2$), the first $x_1$-step inside $x_2 = 1$ must be $0111 \to 1111$, and the second must be $1111 \to 0111$, returning to $0111$ (at $(x_3, x_4) = (1,1)$)!
   - Before reaching $0111$ from $w^0 = 0000$, at least $1$ $x_3$-step and $1$ $x_4$-step must already have occurred. Since $m_3 = m_4 = 2$, at most $1$ $x_3$-step and $1$ $x_4$-step remain after the return $1111 \to 0111$! If the third $x_1$-step happens right after returning to $0111$ ($0111 \to 1111$), then from $1111$ to $w^8 = 1100$ we must flip $x_3$ and $x_4$ in $x_1 = 1, x_2 = 1$ — passing through $1101$ or $1110$, so $1111(0) \to \{1101, 1110\}(0) \to 1100(0)$ has **two** dead edges, contradicting $c_W = 1$. If instead an $x_3$- or $x_4$-step occurs from $0111$ to $0101$ or $0110$ before the third $x_1$-step, then the remaining two edges $0101(0)/0110(0) \to \{0100, 1101, 1110\}(0) \to 1100(0)$ again lie entirely in $f_*^{-1}(0)$ and produce **two** dead edges, contradiction!

Thus $c_W \ge 3$ for every walk $W$ for $\mathbf{x}$, so $c_{f_*}(\mathbf{x}) = 3 \neq 1 = c_{f_*}(\tilde{\mathbf{x}})$, proving $f_*$ is inconvenient. $\square$

---

## 3. Cost-Drop Witness (`0x0189`, $2 \to 0$) and Refutation of `Proposition 2` Equality (`0x01ad`)

In `arXiv:1008.1666v1` §5 (`L608–616`), `Proposition 2` (`prop:complete`) states:
> *"If an optimal walk $W$ in $C_f$ for $\tilde{\mathbf{x}}$ is complete, then the cost of any optimal walk for $\mathbf{x}$ is $c_W$."*

The proof in `L615–616` only inserts even excursions along live edges into $W$, which establishes **$c_f(\mathbf{x}) \le c_W = c_f(\tilde{\mathbf{x}})$**, **not** the reverse inequality $c_f(\mathbf{x}) \ge c_f(\tilde{\mathbf{x}})$ whenever $c_W \ge 2$. (Notice `Theorem 3` / `thm:3var` for $3$-variable functions remains valid because its cases either have $c_W \in \{0, 1\}$, where parity forces $c_f(\mathbf{x}) = c_W$, or avoid shortcuts in $C^3$.)

**Theorem 2 (Strict Cost Drop & Refutation of `Proposition 2` Equality).**
1. *(Cost drop $2 \to 0$, `0x0189`):* Let $f_\downarrow^{-1}(1) = \{0000, 0011, 0111, 1000\}$. For $\tilde{\mathbf{x}} = \langle 0001; 2, 2, 1, 1 \rangle$ and $\mathbf{x} = \langle 0001; 2, 2, 1, 3 \rangle$, we have $c_{f_\downarrow}(\tilde{\mathbf{x}}) = 2$: every live $x_1$-edge of $f_\downarrow$ lies in $(x_3, x_4) = (1, 1)$ (namely $0011 \leftrightarrow 1011$ and $0111 \leftrightarrow 1111$) and every live $x_2$-edge lies in $(x_3, x_4) = (0, 0)$ (namely $0000 \leftrightarrow 0100$ and $1000 \leftrightarrow 1100$), while starting from $(x_3, x_4) = (0, 1)$ with $m_3 = m_4 = 1$ any walk's $(x_3, x_4)$-projection is either $(0,1) \to (0,0) \to (1,0)$ (missing $(1,1)$) or $(0,1) \to (1,1) \to (1,0)$ (missing $(0,0)$), so no $0$-cost walk exists; by parity (`Lemma 1`) $c_{f_\downarrow}(\tilde{\mathbf{x}}) \ge 2$, and $0001(0) \to 0011(1) \to 1011(0) \to 0011(1) \to 0111(1) \to 0011(1) \to 0010(0)$ achieves cost $2$. In contrast, $\mathbf{x}$ admits the zero-cost live walk
   $$0001(0) \to 0000(1) \to 0100(0) \to 0000(1) \to 0001(0) \to 0011(1) \to 1011(0) \to 0011(1) \to 0010(0),$$
   giving $c_{f_\downarrow}(\mathbf{x}) = 0 < 2 = c_{f_\downarrow}(\tilde{\mathbf{x}})$.
2. *(Counterexample to `Proposition 2` equality, `0x01ad`):* Let $f_{\mathrm{P2}}^{-1}(1) = \{0000, 0010, 0011, 0101, 0111, 1000\}$. Every one of the $256$ minimal vectors $(\alpha; \tilde{m}) \in \{0,1\}^4 \times \{1,2\}^4$ of $f_{\mathrm{P2}}$ admits a **complete** optimal walk (`verify.py` Suite 1). In particular, for $\tilde{\mathbf{x}} = \langle 0010; 1, 1, 2, 1 \rangle$, no $0$-cost walk exists: any live first step from $0010(1)$ must either flip $x_1$ to $1010(0)$ (locking $x_1 = 1$, where $1000(1)$ is the unique $1$-vertex, forcing $1010(0) \to 1000(1) \to \{1100, 1010, 1001\}(0) \to 1000(1)$ at step $4$, leaving only $1$ step to reach $1111$ at Hamming distance $3$, impossible) or flip $x_2$ to $0110(0)$ (locking $x_2 = 1$, forcing the next live step $0110(0) \to 0111(1)$ locking $x_4 = 1$, after which the remaining flips $(x_1, x_3, x_3)$ inside $\{0101(1), 0111(1), 1101(0), 1111(0)\}$ cannot avoid a dead $x_3$-edge since $0101 \leftrightarrow 0111$ is $1 \leftrightarrow 1$ and $1101 \leftrightarrow 1111$ is $0 \leftrightarrow 0$). By parity (`Lemma 1`), $c_{f_{\mathrm{P2}}}(\tilde{\mathbf{x}}) \ge 2$, and the walk
   $$W = 0010(1) \to 0011(1) \to 0001(0) \to 0011(1) \to 0111(1) \to 1111(0)$$
   is optimal ($c_{f_{\mathrm{P2}}}(\tilde{\mathbf{x}}) = c_W = 2$) and **complete** (every coordinate has an incident live edge: $x_1$ at $0010 \leftrightarrow 1010$, $x_2$ at $0010 \leftrightarrow 0110$, $x_3$ at $0001 \leftrightarrow 0011$, $x_4$ at $0001 \leftrightarrow 0000$). Nevertheless, its prolongation $\mathbf{x} = \langle 0010; 3, 1, 2, 1 \rangle$ has the zero-cost walk
   $$0010(1) \to 1010(0) \to 1000(1) \to 1010(0) \to 0010(1) \to 0110(0) \to 0111(1) \to 1111(0),$$
   so $c_{f_{\mathrm{P2}}}(\mathbf{x}) = 0 < 2 = c_W$. $\square$

---

## 4. Complete Classification of All $65,536$ Four-Variable Boolean Functions

Two Boolean functions are in the same NPN equivalence class (`L621–627`) iff one is obtained from the other by permuting variables and complementing inputs and/or the output; transient convenience is NPN-invariant.

**Theorem 3 (Complete $4$-Variable Classification).**
1. *(Partition of $2^{16} = 65,536$ functions into $222$ NPN classes):*
   - **$14$ degenerate NPN classes ($942$ functions):** depend on $\le 3$ variables and are therefore excluded from `Definition 5` (`L574–582`); after dropping dummy variables, the non-constant restrictions depend on $k \in \{1, 2, 3\}$ variables and are convenient as $k$-variable functions by `Theorem 3` (`thm:3var`) / `§3` (and the $2$ constant functions are evaluated trivially).
   - **$16$ inconvenient non-degenerate NPN classes ($7,424$ functions):** representatives `0x0181` (`128`), `0x0189` (`192`), `0x0199` (`384`), `0x01ad` (`768`), `0x01af` (`768`), `0x01bf` (`192`), `0x0358` (`384`), `0x035a` (`768`), `0x035b` (`768`), `0x035e` (`384`), `0x035f` (`192`), `0x03d9` (`768`), `0x03dd` (`384`), `0x06b6` (`384`), `0x07b6` (`768`), `0x1698` (`192`). Each has an explicit witness with $\max_i \Delta(\mathbf{x}_i) = 3$.
   - **$192$ convenient non-degenerate NPN classes ($57,170$ functions):** unconditionally convenient for **all** proper vectors $\mathbf{x} \in \mathbf{T}^4$:
     - For **$191$** of these classes, every one of the $256$ minimal vectors $(\alpha; \tilde{m}) \in \{0,1\}^4 \times \{1,2\}^4$ has (i) a **complete** optimal walk (proving $c_f(\mathbf{x}) \le c_f(\tilde{\mathbf{x}})$ for every prolongation $\mathbf{x}$), and (ii) a shortest path of equal cost $c_f(\tilde{\mathbf{x}})$ in the $256$-state $(v, \mathrm{used\_coords})$ parity automaton from $(\alpha, \emptyset)$ to $(\omega, \{1,2,3,4\})$ (proving $c_f(\mathbf{x}) \ge c_f(\tilde{\mathbf{x}})$ for every proper prolongation $\mathbf{x}$, since flipping each even coordinate at least once and returning to $\omega_i = \alpha_i$ forces $m_i \ge 2$).
     - For the sole remaining class **`0x0357`** (`support {0000, 0001, 0010, 0100, 0110, 1000, 1001}`), $254$ of the $256$ minimal vectors satisfy both (i) and (ii); the remaining two minimal vectors $\langle 0000; 1,1,1,1 \rangle$ and $\langle 1111; 1,1,1,1 \rangle$ have $c_f(\tilde{\mathbf{x}}) = 3$ and $256$-state automaton lower bound $3$, while every strict prolongation $\mathbf{x} \neq \tilde{\mathbf{x}}$ is a prolongation of one of the four vectors $(3,1,1,1), (1,3,1,1), (1,1,3,1), (1,1,1,3) \in \{1,3\}^4$, each of which admits a **complete** walk of cost $3$. Hence $c_f(\mathbf{x}) = 3 = c_f(\tilde{\mathbf{x}})$ for every proper prolongation $\mathbf{x}$ as well.

All claims, direct digraph $D_f(\mathbf{x})$ optimal-path evaluations, walk witnesses, NPN orbit counts, $256$-state lower bounds, completeness certificates, and `0x0357` $\{1,3\}^4$ covers are exhaustively verified by [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/brzozowski-1008.1666-transient-4var/verify.py). $\square$
