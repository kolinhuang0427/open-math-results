# Proof that $\mathbf{V}_{\mathrm{LDCFL}}$ Proves the Context-Free Pumping Lemma

**Target:** `targets/kuroda-csl2012.440-vldcfl-pumping-lemma/`
**Primary Source:** Satoru Kuroda, *"Axiomatizing proof tree concepts in Bounded Arithmetic"*, *CSL 2012*, *LIPIcs* Vol. **16**, pp. 440–454 (`doi:10.4230/LIPIcs.CSL.2012.440`, VoR PDF SHA-256 `92ac5c7cc605db7020c6ba7677bffc853698eb1b5f397e7cb7fa13ad94d919ee`), Definitions 11–12 (pp. 444–445), Definition 31 (p. 452), Theorem 32 (pp. 452–454), and Section 7 (p. 454).

**Status:** Written proof, exact zero-float verification of the `MSCDeg` circuit construction and closed-form spliced parse tree builder (`verify.py` exit `0`, `ALL_CHECKS_PASSED`), ready for Gate 2 novelty check, independent check, and blind Pro audit.

---

## Verbatim Open Question & Exact Formalization

From Section 7 (*Concluding Remarks*), p. 454:

> *"It is an interesting problem to determine the lower bound on the provability of the pumping lemma for context-free languages. For our theories one might conjecture that $\mathbf{V}_{\mathrm{LDCFL}}$ does not prove the theorem $(\forall n)(\forall s)(\forall P)PL(n, s, P)$.*
> *As we have pointed out in the proof of Theorem 32, we need several combinatorial tools which lie within the theory for $\mathrm{NL}$ in order to execute the proof of the pumping lemma. Also it is essential in the proof that context free languages are definable in the theory.*
> *Based on these observations, we come to the problem of whether $\mathbf{V}_{\mathrm{LDCFL}} + PATH$ proves $(\forall n)(\forall s)(\forall P)PL(n, s, P)$."*

From Section 6, Definition 31 (p. 452):
$$PL(n, s, P) :\equiv (\forall X)(\exists T)\mathrm{Parse}(s, l, n, n, T, P, X) \land |X| \ge 2^{s-1} + 1 \to (\exists X_1,\dots,X_5)\bigl(X = X_1 X_2 X_3 X_4 X_5 \land |X_2 X_4| \ge 1 \land |X_2 X_3 X_4| \le 2^s \land (\forall i)(\exists l')(\exists T')\mathrm{Parse}(a, l', n, n, P, T', X_1 X_2^i X_3 X_4^i X_5)\bigr).$$

**Exact Intended Statement (correcting the minor variable-name typos in p. 451–452, matching Theorem 30 on p. 451):**
Let a Chomsky-normal-form grammar $G = (N, T, P, S)$ be coded with terminals $T = \{0, \dots, n - 1\}$, nonterminals $N = \{n, \dots, n + s - 1\}$ ($|N| = s \ge 1$), start symbol $S = n$, and rules $P \subseteq N \times (T \cup N^2)$ (note: p. 451 writes $N = \{n, \dots, n + s\}$ of size $s + 1$; for that coding the threshold and bound shift to $2^s + 1$ and $2^{s+1}$, and the proof below works verbatim with $s$ replaced by $s + 1$). Let $\mathrm{Parse}(a, l, n, s, P, T, X)$ be the $\Sigma_0^B$-formula (p. 452) stating that $T$ is a valid layered parse tree of height $l$ (rows $T^{[0]}, \dots, T^{[l]}$) with root $T^{[0]}[0] = \langle a, 0 \rangle$ and terminal yield $T^{[l]} = X$ (with terminal nodes copied straight down to row $l$, and parent indices strictly order-preserving: $k < k' \implies$ children of $k$ precede children of $k'$).

Notice that by pure first-order prenex equivalence, $(\exists l, T)\,\mathrm{Parse}(n, l, n, s, P, T, X) \land |X| \ge 2^{s-1} + 1 \to \Psi$ is logically equivalent to
$$(\forall l)(\forall T)\bigl(\mathrm{Parse}(n, l, n, s, P, T, X) \land |X| \ge 2^{s-1} + 1 \to \Psi\bigr).$$
*(Remark: under the unparenthesized literal typo $(\forall X)(\exists T)(\mathrm{Parse}(\dots) \to \Psi)$, picking any invalid string $T$ makes the implication vacuously provable in $\mathbf{V}^0$.)*

---

## Main Theorem (Positive Answer)

**Theorem.** $\mathbf{V}_{\mathrm{LDCFL}}$ (and in fact already $\mathbf{V}_L$, since $\mathbf{V}_L \subseteq \mathbf{V}_{\mathrm{LDCFL}}$ by Theorem 17, p. 446) proves
$$(\forall n)(\forall s \ge 1)(\forall P)(\forall X)(\forall l)(\forall T)\Bigl(\mathrm{Parse}(n, l, n, s, P, T, X) \land |X| \ge 2^{s-1} + 1 \to (\exists X_1, X_2, X_3, X_4, X_5)\bigl(X = X_1 X_2 X_3 X_4 X_5 \land |X_2 X_4| \ge 1 \land |X_2 X_3 X_4| \le 2^s \land (\forall i)(\exists l')(\exists T')\,\mathrm{Parse}(n, l', n, s, P, T', X_1 X_2^i X_3 X_4^i X_5)\bigr)\Bigr).$$
In particular, both $\mathbf{V}_{\mathrm{LDCFL}}$ and $\mathbf{V}_{\mathrm{LDCFL}} + \mathrm{PATH}$ prove $(\forall n)(\forall s)(\forall P)\,PL(n, s, P)$ — both with Kuroda's bounded quantifier $(\forall i < |X|m)$ (p. 453) and with the full unbounded first-order quantifier $(\forall i)$ (for all $i \ge 0$). *(Vacuity for $s = 0$ and $n = 0$: if $s = 0$, then $N = \{n, \dots, n - 1\} = \emptyset$, contradicting Parse axiom 1 that $T^{[0]}[0] = \langle n, 0 \rangle$ has $n \in N$; if $n = 0$ and $s \ge 1$, then $T = \emptyset$, contradicting Parse axiom 5 that $T^{[l]}[0] \in T$ since $|X| \ge 2^{s-1} + 1 \ge 2$. In both cases `Parse` is false in $\mathbf{V}^0$, so $PL(n, s, P)$ holds vacuously.)*

**Why Kuroda's Theorem 32 obstacle disappears:** In Theorem 32 (pp. 452–454), Kuroda passed through $\mathbf{V}_{\mathrm{LCFL}}$ and Lemma 33 (defining $\mathrm{CFL}$ via semi-unbounded fan-in circuits) solely to apply $\Sigma_0^B$-induction on $i$ to the existence of a pumped derivation. That detour is unnecessary: in $PL(n, s, P)$ a parse tree $T$ is **already given** as input, every root-to-node ancestor query and residue-class prefix sum on $T$ is computable by a single polynomial-size, linear-degree multiplex-select circuit ($\mathsf{MSCDeg\text{-}COMP}$), and the pumped layered parse tree $T_i$ for **any** $i \ge 0$ is given directly by a **closed-form $\Sigma_0^B$-formula** (requiring no $\mathrm{LOGCFL}$, no $\mathbf{V}_{\mathrm{NL}}$, and no induction on $i$).

---

## Proof in $\mathbf{V}_{\mathrm{LDCFL}}$

Work inside $\mathbf{V}_{\mathrm{LDCFL}} = \mathbf{V}^0 + \{\mathsf{MSCDeg\text{-}COMP}_p : p \in \mathcal{L}_2\}$ (Definition 12, p. 445). Recall that $\mathbf{V}^0$ supports $\Sigma_0^B$-$\mathsf{COMP}$, $\Sigma_0^B$-$\mathsf{IND}$, and exact $\Sigma_0^B$-definable integer division/remainder and the relation $y = 2^x$.

### Lemma 1 (Computing finite-state iteration via $\mathsf{MSCDeg\text{-}COMP}$)

Let $U \ge 1$ and $R \ge 1$ be numbers bounded by $\mathcal{L}_2$-terms, and let $f_1, \dots, f_R : \{0, \dots, U - 1\} \to \{0, \dots, U - 1\}$ be $\Sigma_0^B$-definable functions. Then $\mathbf{V}_{\mathrm{LDCFL}}$ proves the existence of a string $A$ such that $A(t, k) = (f_t \circ \dots \circ f_1)(k)$ for all $0 \le t \le R$ and $0 \le k < U$ (with $A(0, k) = k$).

*Proof.* Build a single multiplex-select circuit $E < \langle M, M \rangle$ via $\Sigma_0^B$-$\mathsf{COMP}$:
1. Gates $0, \dots, U - 1$ have no incoming edges (input gates), so every $\mathsf{MSCDeg}_p$-witness $Z$ satisfies $(Z)_x = \langle x, 1 \rangle$ for $0 \le x < U$.
2. For each starting value $k \in \{0, \dots, U - 1\}$, allocate an independent block of gates above $U - 1$: set $g_{k, 0} := k$, and for each $t = 1, \dots, R$:
   - Define the explicit $\Sigma_0^B$-definable base address $B_{k, t} := U + (k \cdot R + (t - 1))(U + 1)$ (so $g_{k, t-1} < B_{k, t}$: for $t = 1$, $k < U \le B_{k, 1}$; for $t \ge 2$, $g_{k, t-1} = B_{k, t-1} + U = B_{k, t} - 1 < B_{k, t}$). Allocate $U$ consecutive *copy gates* $B_{k, t} + m$ ($0 \le m < U$). Writing $v := f_t(m) \in \{0, \dots, U - 1\}$, give gate $y := B_{k, t} + m$ incoming edge(s) $\{0\}$ if $v = 0$, and $\{0, v\}$ if $v > 0$. Then in Definition 11 / p. 444, $s(y) = 0$ and $c(y) = v$, so $(Z)_{s(y)} = \langle 0, 1 \rangle$, $\min(c(y) + 0, y - 1) = v$ (since $v < U \le y$), and $(Z)_y = \langle f_t(m), 2 \rangle$ (degree $1 + 1 = 2$).
   - Allocate step gate $g_{k, t} := B_{k, t} + U$ with exact incoming edges $\{g_{k, t-1}, B_{k, t}\}$. Then $s(g_{k, t}) = g_{k, t-1}$ and $c(g_{k, t}) = B_{k, t}$.

The total gate count is $M = U + U \cdot R \cdot (U + 1)$, which is polynomial ($\mathcal{L}_2$-term) in $U$ and $R$, and the edge relation $E(x, y)$ is $\Sigma_0^B$-definable via exact integer division of $x - U$ by $U + 1$ and $R$. Apply $\mathsf{MSCDeg\text{-}COMP}_p$ with $p(M) := 4M + 10$ to obtain $Z$ (note pp. 444–445 write "conjunction" for the intended disjunction of the two non-input branches `< p(M) - 1` vs `>= p(M)`; since $R \le M$, every gate has degree $\le 2R + 1 < 4M + 9 = p(M) - 1$, remaining strictly below both thresholds). By $\Sigma_0^B$-$\mathsf{IND}$ on $t \in \{0, \dots, R\}$:
- At $t = 0$: $(Z)_{g_{k, 0}} = (Z)_k = \langle k, 1 \rangle$.
- From $t - 1$ to $t$: if $(Z)_{g_{k, t-1}} = \langle m, 2t - 1 \rangle$ with $m < U$, then $\min(B_{k, t} + m, g_{k, t} - 1) = B_{k, t} + m$, whose value is $\langle f_t(m), 2 \rangle$, so $(Z)_{g_{k, t}} = \langle f_t(m), 2t + 1 \rangle$.

Extract $A(t, k) := (Z)_{g_{k, t}}_0$ by $\Sigma_0^B$-$\mathsf{COMP}$. $\blacksquare$

**Corollary 1.1 (Parameter-indexed families).** *Let $P, U, R \ge 1$ be bounded by $\mathcal{L}_2$-terms, and let $f^{(q)}_1, \dots, f^{(q)}_R : \{0, \dots, U - 1\} \to \{0, \dots, U - 1\}$ ($0 \le q < P$) be a $\Sigma_0^B$-definable family of functions. Then $\mathbf{V}_{\mathrm{LDCFL}}$ proves the existence of a single string $A$ such that $A_q(t, k) = (f^{(q)}_t \circ \dots \circ f^{(q)}_1)(k)$ for all $0 \le q < P$, $0 \le t \le R$, and $0 \le k < U$.*

*Proof.* Apply Lemma 1 on the product state space $U' := P \cdot U$ with shared step functions $F_t(q \cdot U + m) := q \cdot U + f^{(q)}_t(m)$ (decoding $q = \lfloor x / U \rfloor$, $m = x \bmod U$ in $\Sigma_0^B$), and extract $A_q(t, k) := A(t, q \cdot U + k) - q \cdot U$ (total gate count $U' + U' R(U' + 1) = \mathrm{poly}(P, U, R)$, degree $\le 2R + 1$). Equivalently, one may aggregate over $q < P$ via Kuroda's Lemma 15 (p. 445). $\blacksquare$

*(Note: $\mathbf{V}_L$ suffices as well via the $\mathrm{PATH}$ axiom of Theorem 17, since each step $(t-1, m) \mapsto (t, f_t(m))$ has unique out-degree $1$.)*

---

### Step 1: Ancestors, Leaf Intervals, and Size Bounds

Let $T$ be a valid layered parse tree for $G$ generating $X$ in $l$ rows. Write $w(r) \ge 1$ for the number of entries in row $T^{[r]}$ ($0 \le r \le l$), $\mathrm{sym}(r, k)$ for $(T^{[r]}[k])_0$, and $\mathrm{par}(r, k)$ for $(T^{[r]}[k])_1$ ($r \ge 1$). Note that $w(0) = 1$, $w(l) = |X|$, and every node has at least one child at row $r + 1$ with strictly increasing parent order (axioms 2–4, p. 452), so $1 \le w(r) \le |X|$ and $l \le |T|$ (each row is nonempty). Set $W := |X|$.

1. **Ancestor table $\mathrm{anc}(r, k, i)$ ($0 \le i \le r \le l$, $0 \le k < w(r)$):**
   Apply Corollary 1.1 with $P = l + 1$, $U = W$, $R = \max(l, 1)$, and step functions $f^{(r)}_t(m) := \mathrm{par}(r - t + 1, m)$ if $1 \le t \le r$ and $m < w(r - t + 1)$, $0$ if $1 \le t \le r$ and $m \ge w(r - t + 1)$, and $m$ if $t > r$. Set $\mathrm{anc}(r, k, r - t) := A_r(t, k)$ for all $0 \le t \le r \le l$ and $0 \le k < w(r)$.
   By $\Sigma_0^B$-$\mathsf{IND}$:
   - *Recurrence:* $\mathrm{anc}(r, k, r) = k$ and $\mathrm{anc}(r, k, i - 1) = \mathrm{par}(i, \mathrm{anc}(r, k, i))$ for $1 \le i \le r$.
   - *Transitivity:* $\mathrm{anc}(r, k, i) = \mathrm{anc}(r', \mathrm{anc}(r, k, r'), i)$ for $0 \le i \le r' \le r$.
   - *Monotonicity:* By Parse axiom 4, $c_1 \le c_2 \implies \mathrm{par}(i, c_1) \le \mathrm{par}(i, c_2)$; hence $\Sigma_0^B$-$\mathsf{IND}$ yields $k_1 \le k_2 \implies \mathrm{anc}(r, k_1, i) \le \mathrm{anc}(r, k_2, i)$.

2. **Leftmost leaf witness $\mathrm{leaf}(r, k)$:**
   For each node $(v, m)$ with $v < l$, let $\mathrm{lchild}(v, m)$ be the least $c < w(v + 1)$ with $\mathrm{par}(v + 1, c) = m$ ($\Sigma_0^B$-definable; exists by Parse axioms 2–3). Apply Corollary 1.1 with $P = l + 1$, $U = W$, $R = \max(l, 1)$, and $f^{(r)}_t(m) := \mathrm{lchild}(r + t - 1, m)$ if $r + t - 1 < l$ and $m < w(r + t - 1)$, $0$ if $r + t - 1 < l$ and $m \ge w(r + t - 1)$, and $m$ otherwise, setting $\mathrm{leaf}(r, k) := A_r(l - r, k) < W$. By $\Sigma_0^B$-$\mathsf{IND}$, $\mathrm{anc}(l, \mathrm{leaf}(r, k), r) = k$.

3. **Exact contiguous leaf intervals $[a(r, k), b(r, k))$:**
   By nonemptiness ($\mathrm{leaf}(r, k)$) and monotonicity of $\mathrm{anc}$, the leaf set $\{j < W : \mathrm{anc}(l, j, r) = k\}$ is a nonempty contiguous interval. Define via $\Sigma_0^B$-$\mathsf{COMP}$:
   $$a(r, k) := \min\{j < W : \mathrm{anc}(l, j, r) = k\}, \qquad b(r, k) := 1 + \max\{j < W : \mathrm{anc}(l, j, r) = k\}, \qquad L(r, k) := b(r, k) - a(r, k) \ge 1.$$
   Then $\mathrm{anc}(l, j, r) = k \iff a(r, k) \le j < b(r, k)$. In particular, $a(0, 0) = 0$, $b(0, 0) = W$, and $L(0, 0) = W$. Moreover, for any $r < l$ and $k < w(r)$:
   - If $(r, k)$ has a single child $(r + 1, c)$ (terminal node or rule $u \to v$), then $\mathrm{anc}(l, j, r) = k \iff \mathrm{anc}(l, j, r + 1) = c$, so $L(r, k) = L(r + 1, c)$ (and in fact $L(r, k) = 1$, since terminals copy straight down to a unique leaf in row $l$ by $\Sigma_0^B$-$\mathsf{IND}$).
   - If $(r, k)$ has two nonterminal children $(r + 1, c)$ and $(r + 1, c + 1)$ (rule $u \to v v'$), then $\mathrm{anc}(l, j, r) = k \iff \mathrm{anc}(l, j, r + 1) \in \{c, c + 1\}$. By monotonicity and nonemptiness of both children's intervals, $b(r + 1, c) = a(r + 1, c + 1)$, so $L(r, k) = L(r + 1, c) + L(r + 1, c + 1)$.

---

### Step 2: Finding the Repeated Nonterminal $(p, k_p), (q, k_q)$

For each leaf $j < W$, define via $\Sigma_0^B$-$\mathsf{COMP}$ its *nonterminal depth*:
$$d(j) := \min\{r \le l : \mathrm{sym}(r, \mathrm{anc}(l, j, r)) < n\}.$$
This exists since $\mathrm{sym}(l, j) < n$ (axiom 5), and $d(j) \ge 1$ since $\mathrm{sym}(0, 0) = n$ (axiom 1). Let
$$d_{\max} := \max_{j < W} d(j) \le l,$$
and pick a leaf $j^* < W$ achieving $d(j^*) = d_{\max}$.

**Claim 2.1 (Height–leaf inequality).** For every $r_0 \le d_{\max}$ such that $d_{\max} - 1 - r_0 \le s$, and every $r \in \{r_0, \dots, d_{\max} - 1\}$ and $k < w(r)$:
$$L(r, k) \le 2^{d_{\max} - 1 - r}.$$
*Proof.* Note that $d_{\max} - 1 - r_0 \le s$ implies $2^{d_{\max} - 1 - r} \le 2^s \le 2W$ (using $|X| = W \ge 2^{s-1} + 1$), so all values $2^{d_{\max} - 1 - r}$ are genuine numbers in the model and the inequality is $\Sigma_0^B$. Proceed by downward $\Sigma_0^B$-$\mathsf{IND}$ on $r$ from $d_{\max} - 1$ to $r_0$:
- *Base ($r = d_{\max} - 1$):* If $(d_{\max} - 1, k)$ had two nonterminal children $(d_{\max}, c), (d_{\max}, c + 1)$, then picking $j = \mathrm{leaf}(d_{\max}, c)$ would give $\mathrm{sym}(d_{\max}, \mathrm{anc}(l, j, d_{\max})) \ge n$ and hence $d(j) > d_{\max}$ (since once a node is terminal it copies straight down), contradicting maximality of $d_{\max}$. Thus every node at row $d_{\max} - 1$ is either terminal or has one terminal child, so $L(d_{\max} - 1, k) = 1 = 2^0$.
- *Step ($r + 1 \to r$):* Either $(r, k)$ is terminal or has one terminal child, giving $L(r, k) = 1 \le 2^{d_{\max} - 1 - r}$, or it has two nonterminal children $(r + 1, c), (r + 1, c + 1)$, giving $L(r, k) = L(r + 1, c) + L(r + 1, c + 1) \le 2^{d_{\max} - 2 - r} + 2^{d_{\max} - 2 - r} = 2^{d_{\max} - 1 - r}$. $\blacksquare$

**Claim 2.2 (Existence of $(p, k_p)$ and $(q, k_q)$).** We have $d_{\max} \ge s + 1$, and there exist $d_{\max} - s - 1 \le p < q \le d_{\max} - 1$ such that, setting $k_p := \mathrm{anc}(l, j^*, p)$ and $k_q := \mathrm{anc}(l, j^*, q)$:
1. $\mathrm{sym}(p, k_p) = \mathrm{sym}(q, k_q) \in \{n, \dots, n + s - 1\}$;
2. $k_q$ is a proper descendant of $k_p$ (i.e., $\mathrm{anc}(q, k_q, p) = k_p$ and $p < q$);
3. $L(p, k_p) \le 2^s$;
4. $L(p, k_p) - L(q, k_q) \ge 1$.

*Proof.* If $d_{\max} \le s$, then Claim 2.1 applies with $r_0 = 0$ and gives $W = L(0, 0) \le 2^{d_{\max} - 1} \le 2^{s - 1}$, contradicting $W \ge 2^{s - 1} + 1$. Hence $d_{\max} \ge s + 1$.

Now consider the $s + 1$ rows $r \in \{d_{\max} - s - 1, \dots, d_{\max} - 1\}$. For every such $r$, by definition of $d(j^*) = d_{\max}$, the shifted symbol $u_{r - (d_{\max} - s - 1)} := \mathrm{sym}(r, \mathrm{anc}(l, j^*, r)) - n$ belongs to $\{0, \dots, s - 1\}$. To see that two indices must coincide inside $\mathbf{V}_{\mathrm{LDCFL}}$ (without citing any external $\mathrm{PHP}$ theorem), assume for contradiction that $u_0, \dots, u_s \in \{0, \dots, s - 1\}$ are pairwise distinct. Note $s \le d_{\max} - 1 < l \le |T|$. Apply Corollary 1.1 with $P = s + 1$, $U = s + 2$, $R = s$, and step functions $f^{(r)}_{j+1} : \{0, \dots, s + 1\} \to \{0, \dots, s + 1\}$ ($0 \le r \le s$, $0 \le j < s$) defined by
$$f^{(r)}_{j+1}(m) := \begin{cases} \min(m + 1, s + 1) & \text{if } \exists r' \le r,\; u_{r'} = j, \\ m & \text{otherwise.} \end{cases}$$
(Clearly $0 \le f^{(r)}_{j+1}(m) \le s + 1 = U - 1$ for every $m \in \{0, \dots, U - 1\}$.) Set $F(u, r) := A_r(u, 0)$ for all $0 \le u, r \le s$.
- By $\Sigma_0^B$-$\mathsf{IND}$ on $u \in \{0, \dots, s\}$, $F(u, r) \le u$ holds for **every** $0 \le r \le s$ (base $F(0, r) = 0 \le 0$; step $F(u + 1, r) = f^{(r)}_{u+1}(F(u, r)) \le F(u, r) + 1 \le u + 1$). In particular, $F(s, s) \le s$, and for all $0 \le r \le s$ and $0 \le u < s$ we have $F(u, r) \le u \le s - 1 < s$, so $F(u, r) + 1 \le s < s + 1$ and the clamp $\min(\cdot, s + 1)$ is strictly inactive: $F(u + 1, r) = F(u, r) + \mathbf{1}[\exists r' \le r,\; u_{r'} = u]$.
- By $\Sigma_0^B$-$\mathsf{IND}$ on $r \in \{0, \dots, s\}$, $F(s, r) = r + 1$: at $r = 0$, inner $\Sigma_0^B$-$\mathsf{IND}$ on $u \in \{0, \dots, s\}$ gives $F(u, 0) = \mathbf{1}[u > u_0]$, so $F(s, 0) = 1$ (since $u_0 < s$); from $r - 1$ to $r$, distinctness gives $\mathbf{1}[\exists r' \le r,\; u_{r'} = j] = \mathbf{1}[\exists r' \le r - 1,\; u_{r'} = j] + \mathbf{1}[j = u_r]$ for all $j < s$, so inner $\Sigma_0^B$-$\mathsf{IND}$ on $u \in \{0, \dots, s\}$ gives $F(u, r) = F(u, r - 1) + \mathbf{1}[u > u_r]$, hence $F(s, r) = F(s, r - 1) + 1 = r + 1$.
This yields $s + 1 = F(s, s) \le s$, a contradiction.
- Thus there exist $d_{\max} - s - 1 \le p < q \le d_{\max} - 1$ with $\mathrm{sym}(p, k_p) = \mathrm{sym}(q, k_q)$.
- Transitivity gives $\mathrm{anc}(q, k_q, p) = \mathrm{anc}(l, j^*, p) = k_p$.
- Claim 2.1 with $r_0 = d_{\max} - s - 1$ gives $L(p, k_p) \le L(d_{\max} - s - 1, \mathrm{anc}(l, j^*, d_{\max} - s - 1)) \le 2^{d_{\max} - 1 - (d_{\max} - s - 1)} = 2^s$.
- Because $k_q$ is a proper descendant of $k_p$ and $k_q$ is a nonterminal, $k_p$ must have two nonterminal children $(p + 1, c)$ and $(p + 1, c + 1)$; one is $\mathrm{anc}(q, k_q, p + 1)$ (containing the interval of $k_q$), and the other has leaf count $\ge 1$, so $L(p, k_p) \ge L(q, k_q) + 1$. $\blacksquare$

Set:
- $X_1 := X[0, a(p, k_p))$,
- $X_2 := X[a(p, k_p), a(q, k_q))$,
- $X_3 := X[a(q, k_q), b(q, k_q))$,
- $X_4 := X[b(q, k_q), b(p, k_p))$,
- $X_5 := X[b(p, k_p), W)$.

Clearly $X = X_1 X_2 X_3 X_4 X_5$, $|X_2 X_4| = L(p, k_p) - L(q, k_q) \ge 1$, $|X_3| = L(q, k_q) \ge 1$, and $|X_2 X_3 X_4| = L(p, k_p) \le 2^s$.

---

### Step 3: Exact Block Decomposition and Residue-Class Prefix Sums

Set $\Delta := q - p \ge 1$. For each row $v \in \{0, \dots, l\}$, partition row $T^{[v]}$ into contiguous intervals (each defined by $\Sigma_0^B$-$\mathsf{COMP}$ from $\mathrm{anc}$, with exact width `end - start`, zero counting):
- For $v \ge p$:
  - $O_L(v) := \{k < w(v) : \mathrm{anc}(v, k, p) < k_p\}$ (left outside $k_p$),
  - $C(v) := \{k < w(v) : \mathrm{anc}(v, k, p) = k_p\}$ (inside $k_p$),
  - $O_R(v) := \{k < w(v) : \mathrm{anc}(v, k, p) > k_p\}$ (right outside $k_p$).
- For $p \le v < q$:
  - $C_L(v) := \{k \in C(v) : k < \mathrm{anc}(q, k_q, v)\}$,
  - $C_R(v) := \{k \in C(v) : k > \mathrm{anc}(q, k_q, v)\}$.
- For $q \le v \le l$:
  - $C_L(v) := \{k \in C(v) : \mathrm{anc}(v, k, q) < k_q\}$,
  - $Q(v) := \{k < w(v) : \mathrm{anc}(v, k, q) = k_q\}$,
  - $C_R(v) := \{k \in C(v) : \mathrm{anc}(v, k, q) > k_q\}$.

Notice that $Q(q) = \{k_q\}$, $C(p) = \{k_p\}$, and at row $l$ the terminal yields of $O_L(l), C_L(l), Q(l), C_R(l), O_R(l)$ are precisely $X_1, X_2, X_3, X_4, X_5$.

**Residue-class prefix sums:** For each residue $\mathrm{res} \in \{0, \dots, \Delta - 1\}$ and each row $u \in \{q, \dots, l\}$, define
$$S_L[\mathrm{res}, u] := \sum_{\substack{q \le v \le u \\ v \equiv \mathrm{res} \pmod{\Delta}}} |C_L(v)|, \qquad S_R[\mathrm{res}, u] := \sum_{\substack{q \le v \le u \\ v \equiv \mathrm{res} \pmod{\Delta}}} |C_R(v)|,$$
with convention $S_L[\mathrm{res}, u] = S_R[\mathrm{res}, u] = 0$ for $u < q$. Notice every partial sum is strictly less than $U_{\mathrm{sum}} := (l + 1) W + 1$ (an $\mathcal{L}_2$-term). Applying Corollary 1.1 with $P = \Delta$, state space $\{0, \dots, U_{\mathrm{sum}} - 1\}$, $R = l$, and step function $f^{(\mathrm{res})}_v(m) := \min(m + |C_L(v)|, U_{\mathrm{sum}} - 1)$ if $v \ge q$ and $v \equiv \mathrm{res} \pmod{\Delta}$, else $m$ (for $1 \le v \le l$), and identically for $S_R$, constructs both tables $S_L, S_R$ in $\mathbf{V}_{\mathrm{LDCFL}}$ (each circuit has $O(\Delta^2 \cdot l^3 W^2) = \mathrm{poly}(|T|)$ gates — or $O(\Delta \cdot l^2 W)$ if only the single starting value $k = 0$ is allocated per residue — and degree $\le 2l + 1$). Note that since $|C_L(v)| \le W$, $\Sigma_0^B$-$\mathsf{IND}$ on $u \le l$ shows $A_{\mathrm{res}}(u, 0) \le u W < U_{\mathrm{sum}} - 1$, so the clamp is never triggered.

*(For any $r \ge q$ and any $t \ge 0$ with $t = 0$ or $r - (t - 1)\Delta \ge q$, write $\mathrm{res} := r \bmod \Delta$ and define the unsigned $\mathbf{V}^0$ count:*
$$c_0(r, t) := \begin{cases} 0 & \text{if } r < l, \\ \min\!\bigl(t,\, \lfloor (r - l)/\Delta \rfloor + 1\bigr) & \text{if } r \ge l. \end{cases}$$
*Define the closed-form $\Sigma_0^B$ expression:*
$$W_L(r, t) := \begin{cases} t \cdot |X_2| & \text{if } c_0(r, t) = t, \\ c_0(r, t) \cdot |X_2| + S_L[\mathrm{res},\, r - c_0(r, t)\Delta] - S_L[\mathrm{res},\, r - t\Delta] & \text{if } c_0(r, t) < t, \end{cases}$$
*with $S_L[\mathrm{res}, u] := 0$ whenever $u < q$ (and identically for $W_R(r, t)$ using $|X_4|$ and $S_R$). Notice directly by a 3-case check (no induction on $t$ needed) that for any $r \ge q$ and $t \ge 0$ with $r - t\Delta \ge q$, $W_L(r, t + 1) - W_L(r, t) = |C_L(\min(r - t\Delta, l))|$: (i) if $c_0(r, t) = t$ and $c_0(r, t + 1) = t + 1$, then $r - t\Delta \ge l$ and the difference is $|X_2| = |C_L(l)|$; (ii) if $c_0(r, t) = t$ and $c_0(r, t + 1) = t$, then $q \le r - t\Delta < l$ and the difference is $S_L[\mathrm{res}, r - t\Delta] - S_L[\mathrm{res}, r - (t + 1)\Delta] = |C_L(r - t\Delta)|$; (iii) if $c_0(r, t) < t$, then $c_0(r, t + 1) = c_0(r, t)$ and $q \le r - t\Delta < l$, so the $c_0|X_2|$ and $S_L[\mathrm{res}, r - c_0\Delta]$ terms cancel, again yielding $S_L[\mathrm{res}, r - t\Delta] - S_L[\mathrm{res}, r - (t + 1)\Delta] = |C_L(r - t\Delta)|$.)*

---

### Step 4: Closed-Form Construction of the Pumped Parse Tree $T_i$ for ALL $i \ge 0$

Fix any number variable $i \ge 0$. We build a layered parse tree $T_i$ of height $l_i$ generating $X_1 X_2^i X_3 X_4^i X_5$ directly via $\Sigma_0^B$-$\mathsf{COMP}$ (no induction on $i$ needed for existence!).

- **Case $i = 0$ (excision, $X_1 X_3 X_5$):** Set $l_0 := l$.
  - For $0 \le r < p$: $T_0^{[r]} := T^{[r]}$.
  - For $p \le r \le l$: concatenate the three contiguous blocks
    $$O_L(r),\quad Q(\min(r + \Delta, l)),\quad O_R(r).$$
  Each entry keeps its exact symbol from $T$. Parent pointers map locally inside the same block (clamped row $l$ points to itself in $T^{[l]}$); the sole seam is at $r = p$ (when $p > 0$), where the unique node of $Q(q) = \{k_q\}$ receives parent $\mathrm{par}(p, k_p)$ inside $T^{[p - 1]}$ (and when $p = 0$, $O_L(0) = O_R(0) = \emptyset$ and $T_0^{[0]} = \{\langle \mathrm{sym}(q, k_q), 0 \rangle\} = \{\langle n, 0 \rangle\}$).

- **Case $i \ge 1$ (pumping, $X_1 X_2^i X_3 X_4^i X_5$):** Set $l_i := l + (i - 1)\Delta$ (note $l_i \ge l$, and every row width is at most $|X| + (i - 1)|X_2 X_4| \le (i + 1)W$, so $T_i$ has total size bounded by an $\mathcal{L}_2$-term in $|T|$ and $i$).
  - For $0 \le r < p$: $T_i^{[r]} := T^{[r]}$.
  - For $p \le r \le l_i$: write $r - p = t_{\mathrm{cur}} \cdot \Delta + \mathrm{off}$ with $0 \le \mathrm{off} < \Delta$, set $t_{\mathrm{split}} := \min(t_{\mathrm{cur}}, i)$, and let $u_{t'} := \min(r - t'\Delta, l)$. Concatenate in exact left-to-right order:
    1. $O_L(\min(r, l))$;
    2. For $t' = 0, 1, \dots, t_{\mathrm{split}} - 1$ (increasing): $C_L(u_{t'})$ (at column offset $|O_L(\min(r, l))| + W_L(r, t')$);
    3. $[\text{inner}]$:
       - If $t_{\mathrm{cur}} < i$: $C(p + \mathrm{off})$ (copy $t_{\mathrm{cur}}$ of the context, spanning rows $p \dots q - 1$);
       - If $t_{\mathrm{cur}} \ge i$: $Q(\min(r - (i - 1)\Delta, l))$ (the inner subtree $T(k_q)$ shifted down by $(i - 1)\Delta$);
    4. For $t' = t_{\mathrm{split}} - 1, \dots, 0$ (decreasing): $C_R(u_{t'})$ (at column offset $\mathrm{end}(\text{inner}) + W_R(r, t_{\mathrm{split}}) - W_R(r, t' + 1)$);
    5. $O_R(\min(r, l))$.

  Notice that the block index of any column $k < w_i(r)$ is uniquely determined by $\Sigma_0^B$ comparison against the closed-form offsets (for the $C_L$ region, $t'$ is the unique index with $W_L(r, t') \le \delta < W_L(r, t' + 1)$, and identically for $C_R$), so $T_i$ is defined by a **single $\Sigma_0^B$-$\mathsf{COMP}$ formula**.

  **Explicit closed-form $\Sigma_0^B$ parent pointers in $T_i$ ($i \ge 1$):** For any row $r \ge p$, write $\mathrm{ol}(r) := |O_L(\min(r, l))|$, $\mathrm{clOff}(r, t') := \mathrm{ol}(r) + W_L(r, t')$, $\mathrm{inOff}(r) := \mathrm{ol}(r) + W_L(r, t_{\mathrm{split}}(r))$, $\mathrm{endIn}(r) := \mathrm{inOff}(r) + |\text{inner}(r)|$, $\mathrm{crOff}(r, t') := \mathrm{endIn}(r) + W_R(r, t_{\mathrm{split}}(r)) - W_R(r, t' + 1)$, and $\mathrm{orOff}(r) := \mathrm{endIn}(r) + W_R(r, t_{\mathrm{split}}(r))$, and denote by $B.\mathrm{lo}$ the minimum index of a contiguous interval block $B$ in $T$. Every node $(v, m)$ retains its symbol $\mathrm{sym}(v, m)$ and has parent column `par_col` in row $r - 1$ defined in closed form (zero recursion across rows):
  - For $0 < r \le p$: `par_col` $:= \mathrm{par}(r, k)$ (since $T_i^{[r]} = T^{[r]}$ for all $r \le p$).
  - For $r > p$, setting $\mathrm{pm} := m$ if the block stayed clamped at $v = l$ from row $r - 1$ to $r$, and $\mathrm{pm} := \mathrm{par}(v, m)$ otherwise:
    1. *Block $O_L(v)$ ($v = \min(r, l)$, $v' = \min(r - 1, l)$):* `par_col` $:= \mathrm{pm} - O_L(v').\mathrm{lo}$.
    2. *Block $C_L(v)$ (tag $t' < t_{\mathrm{split}}(r)$, $v = \min(r - t'\Delta, l)$):*
       - If $r = p + t\Delta$ ($1 \le t \le i$) and $t' = t - 1$ (newly spawned seam block, so $v = q < l$ and $\mathrm{par}(q, m) \in C(q - 1)$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{par}(q, m) - C(q - 1).\mathrm{lo})$.
       - Otherwise ($t' < t_{\mathrm{split}}(r - 1)$, $v' = \min(r - 1 - t'\Delta, l)$): `par_col` $:= \mathrm{clOff}(r - 1, t') + (\mathrm{pm} - C_L(v').\mathrm{lo})$.
    3. *Block $C(v)$ ($t_{\mathrm{cur}} < i$, $v = p + \mathrm{off} < q \le l - 1$, never clamped):*
       - If $\mathrm{off} = 0$ (seam row $r = p + t_{\mathrm{cur}}\Delta$, $1 \le t_{\mathrm{cur}} < i$, singleton $m = k_p$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{par}(q, k_q) - C(q - 1).\mathrm{lo})$.
       - Otherwise ($\mathrm{off} \ge 1$, $v' = p + \mathrm{off} - 1$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{par}(v, m) - C(v').\mathrm{lo})$.
    4. *Block $Q(v)$ ($t_{\mathrm{cur}} \ge i$, $v = \min(r - (i - 1)\Delta, l)$):*
       - If $r = p + i\Delta$ (final seam row, $v = q < l$, singleton $m = k_q$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{par}(q, k_q) - C(q - 1).\mathrm{lo})$.
       - Otherwise ($v' = \min(r - 1 - (i - 1)\Delta, l)$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{pm} - Q(v').\mathrm{lo})$.
    5. *Block $C_R(v)$ (tag $t' < t_{\mathrm{split}}(r)$, $v = \min(r - t'\Delta, l)$):*
       - If $r = p + t\Delta$ ($1 \le t \le i$) and $t' = t - 1$ (newly spawned seam block, so $v = q < l$ and $\mathrm{par}(q, m) \in C(q - 1)$): `par_col` $:= \mathrm{inOff}(r - 1) + (\mathrm{par}(q, m) - C(q - 1).\mathrm{lo})$.
       - Otherwise ($t' < t_{\mathrm{split}}(r - 1)$, $v' = \min(r - 1 - t'\Delta, l)$): `par_col` $:= \mathrm{crOff}(r - 1, t') + (\mathrm{pm} - C_R(v').\mathrm{lo})$.
    6. *Block $O_R(v)$ ($v = \min(r, l)$, $v' = \min(r - 1, l)$):* `par_col` $:= \mathrm{orOff}(r - 1) + (\mathrm{pm} - O_R(v').\mathrm{lo})$.

  *(Note on row $r = p + t\Delta$, $1 \le t \le i$: all three seam blocks — $C_L(q)$ [tag $t - 1$], the singleton $\{m^*\}$ [$m^* = k_p$ if $t < i$, $m^* = k_q$ if $t = i$], and $C_R(q)$ [tag $t - 1$] — have their parents in copy $t - 1$'s block $C(q - 1)$ at row $r - 1$.)*

**Verification of all five $\mathrm{Parse}$ axioms (p. 452) inside $\mathbf{V}_{\mathrm{LDCFL}}$:**
1. *Root:* $T_i^{[0]} = \{\langle n, 0 \rangle\}$ (if $p = 0, i = 0$, then $\mathrm{sym}(q, k_q) = \mathrm{sym}(p, k_p) = n$; otherwise $T_i^{[0]} = T^{[0]}$).
2. *Nonterminal siblings & rules:* For any nonterminal node in row $r$ of $T_i$:
   - Away from the seam, its block and adjacent block at $r - 1$ and $r + 1$ mirror an exact slice of $T$ (since $C_L, C_R, Q, O_L, O_R$ are closed under taking children inside $T$ and every nonterminal has all its children in the same block).
   - At the seam $r = p + t\Delta$ ($1 \le t \le i$; or $r = p, p > 0$ for $i = 0$): the parent node $w = \mathrm{par}(q, k_q)$ in $C(q - 1)$ of copy $t - 1$ has rule $w \to u v$ in $T$, where one child is $(q, k_q)$ (symbol $c = \mathrm{sym}(q, k_q) = \mathrm{sym}(p, k_p)$) and its sibling is either $(q, k_q - 1)$ (the last element of $C_L(q)$, placed immediately at index $k^* - 1$) or $(q, k_q + 1)$ (the first element of $C_R(q)$, placed immediately at index $k^* + 1$). At row $r + 1$, the singleton $m^*$ (symbol $c$) expands using the exact rule of $(p, k_p)$ (for $t < i$, into $C(p + 1)$ — which when $\Delta = 1$, i.e. $q = p + 1$, is itself the next seam row realized across the three contiguous blocks $C_L(q)$ [tag $t$], $\{m^{**}\}$ [where $m^{**} = k_p$ if $t + 1 < i$ and $m^{**} = k_q$ if $t + 1 = i$], and $C_R(q)$ [tag $t$], preserving exact adjacency, symbols, and rule) or $(q, k_q)$ (for $t = i$, into $Q(q + 1)$).
3. *Terminal copying:* Any clamped block has source row $l$, so all entries are terminals $< n$ and copy verbatim to the exact same source node at the next row. Any unclamped terminal node follows its exact unique child in $T$.
4. *Monotone parent order:* Within every block, source indices are strictly increasing; between blocks, the block order $O_L, C_L(0), \dots, C_L(t_{\mathrm{split}} - 1), [\text{inner}], C_R(t_{\mathrm{split}} - 1), \dots, C_R(0), O_R$ is preserved identically from $r - 1$ to $r$ (including at the seam, where $C(q - 1)$ splits in exact order into $C_L(q), \{m^*\}, C_R(q)$).
5. *Final row & yield:* Since $q \le l - 1$, at $r = l_i = l + (i - 1)\Delta$ we have $l_i - p = (l - q) + i\Delta > i\Delta$, so $t_{\mathrm{cur}}(l_i) \ge i$ and $t_{\mathrm{split}} = i$. Every block's source row equals $l$:
   - $O_L(l)$ yields $X_1$;
   - the $i$ copies $C_L(l)$ ($t' = 0, \dots, i - 1$) yield $X_2^i$;
   - $Q(l)$ yields $X_3$;
   - the $i$ copies $C_R(l)$ ($t' = i - 1, \dots, 0$) yield $X_4^i$;
   - $O_R(l)$ yields $X_5$.
   All symbols are terminals $< n$, and the yield is **precisely** $X_1 X_2^i X_3 X_4^i X_5$ (and for $i = 0$, $O_L(l), Q(l), O_R(l)$ yields $X_1 X_3 X_5$).

Hence $\mathbf{V}_{\mathrm{LDCFL}} \vdash \mathrm{Parse}(n, l_i, n, s, P, T_i, X_1 X_2^i X_3 X_4^i X_5)$ for every $i \ge 0$. $\blacksquare$

---

## Verification

Command: `.venv/bin/python -B -W error -u targets/kuroda-csl2012.440-vldcfl-pumping-lemma/verify.py`

Checks (strict AST self-audit: imports `['ast', 'sys']`, pure integer `+`, `-`, `*` only; zero floats, divisions, modulo, powers, bitwise, or shift ops):
1. Implements Kuroda's exact $\mathsf{MSCDeg}$ evaluator (pp. 444–445, checking $s(x)$, $c(x)$, $\min(c(x) + j, x - 1)$, and $\deg < p(M) - 1$) using the exact Lemma 1 copy-gate + step-gate encoding.
2. Computes `anc`, `left_leaf`, `S_L`, and `S_R` via the exact $\mathsf{MSCDeg}$ evaluator (not via direct Python recursion!) and builds $T_i$ via the exact Step 4 closed-form $\Sigma_0^B$ offset formula.
3. Exhaustively checks all five $\mathrm{Parse}$ axioms (p. 452), interval/height inequalities (Claims 2.1–2.2), $|X_2 X_4| \ge 1$, $|X_2 X_3 X_4| \le 2^s$, and exact terminal yield $X_1 X_2^i X_3 X_4^i X_5$ for $i = 0, 1, 2, 3, 4, 5$, together with: (a) the clamped Claim 2.2 `PHP_s` Lemma 1 `MSCDeg` circuit for $s = 1 \dots 6$ (including $F(u, r) \le u$ for all $u, r \le s$, and the product-state Corollary 1.1 single circuit for $s = 1 \dots 3$); and (b) a pure stateless closed-form $\Sigma_0^B$ `decode_col` + `par_col` builder (zero cross-row dictionaries) asserted identical to `build_pumped_tree_closed_form` across:
   - `ambm5`: $a^5 b^5$ ($n=2, s=4, |N|=4, |X|=10 \ge 9, p=5, q=7, \Delta=2$);
   - `asym_all5`: an asymmetric grammar with all 5 substrings nonempty ($n=2, s=4, |X|=9, p=2, q=4, \Delta=2$);
   - `min_s1`: the minimal boundary grammar $|N| = 1$ ($S \to SS \mid a$, $|X| = 2 = 2^0 + 1, p=0, q=1, \Delta=1$);
   - `seam_d1`: a $p \ge 1, \Delta = 1$ direct parent-child seam grammar ($n=2, s=4, |X|=9, p=1, q=2, \Delta=1$);
   - `p0_d2_qlm1` ($n=1, s=2, |X|=3, p=0, q=2=l-1, \Delta=2$, lengths `(0,1,1,1,0)`);
   - `x2_only` ($n=1, s=2, |X|=6, p=3, q=4, \Delta=1$, lengths `(3,1,2,0,0)` with $X_4 = \emptyset$).

---

## Scope and Non-Claims

- **Established:** $\mathbf{V}_{\mathrm{LDCFL}}$ (and $\mathbf{V}_{\mathrm{LDCFL}} + \mathrm{PATH}$, and in fact $\mathbf{V}_L$) proves the context-free pumping lemma $(\forall n)(\forall s \ge 1)(\forall P)\,PL(n, s, P)$ for every valid CNF parse tree (covering both the intended $(\forall l, T)(\mathrm{Parse} \to \dots)$ / $(\exists l, T)\,\mathrm{Parse} \to \dots$ reading and Kuroda's unparenthesized literal typo, for both bounded $(\forall i < |X|m)$ and full unbounded $(\forall i)$).
- **Not established:**
  - Does **not** claim $\mathbf{V}_{\mathrm{LDCFL}}$ defines nondeterministic context-free languages or implies $\mathrm{LOGDCFL} = \mathrm{LOGCFL}$ or $\mathrm{NL} = \mathrm{LOGCFL}$ (Kuroda's Section 7 remark is a one-way contrapositive: *if* $\mathbf{V}_{\mathrm{LDCFL}} + \mathrm{PATH} \nvdash PL$, *then* it cannot define $\mathrm{CFL}$s).
  - Does **not** claim $\mathbf{V}^0$ or $\mathbf{VTC}^0$ proves $PL(n, s, P)$.
  - Minor source-text coding typo noted transparently: p. 451 writes $N = \{n, \dots, n + s\}$ ($|N| = s + 1$) while Theorem 30 (p. 451) and Definition 31 (p. 452) use $m = |N|$ with $2^{m-1} + 1$ and $2^m$; our proof matches $|N| = s$ ($N = \{n, \dots, n + s - 1\}$) and applies verbatim to $N = \{n, \dots, n + s\}$ with $s \mapsto s + 1$.
  - Not externally peer-reviewed and not formalized in Lean 4.
