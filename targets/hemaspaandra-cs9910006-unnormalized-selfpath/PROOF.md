# Proof: Unnormalized $\mathrm{SelfPath}$ Equals $\mathrm{P}^{\#\mathrm{P}}$ (`hemaspaandra-cs9910006-unnormalized-selfpath`)

*(Settles the open characterization question in Hemaspaandra, Hempel, and Wechsung, `"Self-Specifying Machines"`, `arXiv:cs/9910006v1` / *IJFCS* 10(3):263–276 (1999), Section 6, lines 1709–1719.)*

---

## 1. Definitions and Main Theorems

Let $M$ be a (not necessarily normalized) nondeterministic polynomial-time Turing machine (NPTM) whose nondeterministic steps make binary choices $\{0, 1\}$, and whose runtime on every input $x$ and every choice sequence is bounded by a polynomial $q(|x|)$. On input $x$, the computation of $M(x)$ forms a finite full binary tree $T_M(x)$ of depth at most $q(|x|)$, whose leaves correspond bijectively to the root-to-leaf computation paths ordered lexicographically from left (`0`-first) to right (`1`-last). Let $\mathrm{acc}_M(x)$ be the set of accepting leaves, $\#\mathrm{acc}_M(x) := |\mathrm{acc}_M(x)|$, and $N_M(x)$ be the total number of leaves of $T_M(x)$.

Following `arXiv:cs/9910006v1` (Section 2, lines 921–926, and Section 6, lines 1709–1719), define **unnormalized $\mathrm{SelfPath}$** ($\mathrm{SelfPath}_{\mathrm{unnorm}}$) as the class of languages $L \subseteq \{0,1\}^*$ for which there exists an unnormalized NPTM $M$ such that for every $x \in \{0,1\}^*$:
$$x \in L \quad\Longleftrightarrow\quad \#\mathrm{acc}_M(x) > 0 \;\land\; \text{the lexicographically }(\#\mathrm{acc}_M(x))\text{-th leaf of } T_M(x) \text{ is accepting.}$$
*(Note: In $T_M(x)$, leaves are $1$-indexed from $1$ to $N_M(x)$. Since $0 \le \#\mathrm{acc}_M(x) \le N_M(x)$ always, whenever $\#\mathrm{acc}_M(x) > 0$, the $(\#\mathrm{acc}_M(x))$-th leaf always exists.)*

**Theorem 1 (Exact Characterization).** *Unconditionally, and relative to every oracle $O \subseteq \{0,1\}^*$:*
$$\mathrm{SelfPath}_{\mathrm{unnorm}} = \mathrm{P}^{\#\mathrm{P}} = \mathrm{P}^{\text{``NameofMiddlePath''}[1]}, \qquad \text{and} \qquad \mathrm{SelfPath}_{\mathrm{unnorm}}^O = \mathrm{P}^{\#\mathrm{P}^O}.$$

**Corollary 1 (Exact Criterion for Normalization Removal).** *Since normalized $\mathrm{SelfPath}^O = \mathrm{P}^{\#\mathrm{P}^O[1]}$ (`cs/9910006v1` Theorem 2.1(1), relativizingly), removing the normalization requirement leaves $\mathrm{SelfPath}$ unchanged if and only if $\mathrm{P}^{\#\mathrm{P}[1]} = \mathrm{P}^{\#\mathrm{P}}$ (and $\mathrm{SelfPath}_{\mathrm{unnorm}}^O = \mathrm{SelfPath}^O \iff \mathrm{P}^{\#\mathrm{P}^O[1]} = \mathrm{P}^{\#\mathrm{P}^O}$ for every oracle $O$).*

*(Scope remark on the alternative `int`-reading: If one instead literally retains the leading-zero-blind decoding `#acc_M(x) - 1 in iacc_M(x)` where `int(0^t z) = int(z)` without normalization, then testing `exists z in acc_M(x): int(z) = #acc_M(x) - 1` is an $\mathrm{NP}$ check after $1$ query to $\#\mathrm{P}$, giving $\mathrm{SelfPath} \subseteq \mathrm{SelfPath}_{\mathrm{unnorm}}^{\mathrm{int}} \subseteq \mathrm{P}^{\#\mathrm{P}[1]:\mathrm{NP}[1]_+} = \mathrm{SelfOutput} \subseteq \mathrm{P}^{\#\mathrm{P}[2]}$. However, Section 6 lines 1711–1719 explicitly notes that even Vollmer–Wagner's $\mathrm{P}^{\text{``NameofMiddlePath''}[1]} = \mathrm{P}^{\#\mathrm{P}}$ only bounds unnormalized `SelfPath` by $\mathrm{P}^{\#\mathrm{P}}$, confirming that the Section 6 open question refers to the lexicographic path-index semantics above.)*

---

## 2. Upper Bound: $\mathrm{SelfPath}_{\mathrm{unnorm}}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O}$

*(Recorded for completeness, matching `cs/9910006v1` Section 6 lines 1711–1712.)*

Let $L \in \mathrm{SelfPath}_{\mathrm{unnorm}}^O$ be witnessed by an unnormalized NPTM $M^O$ with runtime bound $q(|x|)$ (for general $O(1)$-ary branching factor $c \ge 2$, the search below costs at most $c \cdot q(|x|)$ queries; we write the binary case $c = 2$). On input $x$:
1. Make one $\#\mathrm{P}^O$ query for $k := \#\mathrm{acc}_{M^O}(x)$. If $k = 0$, reject.
2. Otherwise, trace the root-to-leaf path to the $k$-th leaf by prefix binary search of depth at most $q(|x|)$. Maintain current choice prefix $w \in \{0,1\}^{\le q(|x|)}$ (initially $w = \varepsilon$) and residual $1$-based rank $r \in \{1, \dots, N_{M^O}(x, w)\}$ (initially $r = k$):
   - Simulate $M^O(x)$ deterministically along choice prefix $w$ (making any $O$-queries along $w$). If $M^O(x)$ halts at $w$, terminate the search and accept iff $w$ is an accepting leaf.
   - Otherwise, $M^O(x)$ reaches a binary choice node at prefix $w$. Query the $\#\mathrm{P}^O$ oracle for $L(w0)$, the total number of leaves (accepting or rejecting) of $T_{M^O}(x)$ in the `0`-subtree extending $w0$ (computed by an NPTM that follows $w0$ deterministically and accepts on every halting leaf).
   - If $r \le L(w0)$, set $w \leftarrow w0$; otherwise set $r \leftarrow r - L(w0)$ and $w \leftarrow w1$.

This makes at most $1 + q(|x|) = \mathrm{poly}(|x|)$ queries to $\#\mathrm{P}^O$ (plus polynomial-time $O$-queries along one path, which also fold into $\mathrm{P}^{\#\mathrm{P}^O}$) and accepts iff $x \in L$. $\square$

---

## 3. Lower Bound: $\mathrm{P}^{\#\mathrm{P}^O} \subseteq \mathrm{SelfPath}_{\mathrm{unnorm}}^O$

We give an explicit, constructive polynomial-time unnormalized binary NPTM $M^O(x)$ simulating an arbitrary $\mathrm{P}^{\#\mathrm{P}^O}$ machine $D^{\#\mathrm{P}^O}(x)$.

### Step 3.1: Normalized Adaptive $\#\mathrm{P}$ Normal Form and Boundary Padding
Let $L \in \mathrm{P}^{\#\mathrm{P}^O}$ be decided by a deterministic polynomial-time machine $D^{\#\mathrm{P}^O}(x)$ with runtime at most $T(|x|)$. Without loss of generality (by forcing dummy queries after halting and padding every query machine to the same branching depth), there exist polynomials $d = d(|x|) \ge 1$ and $m_{\mathrm{pad}} = m_{\mathrm{pad}}(|x|) \ge 1$, together with a deterministic polynomial-time oracle evaluator $H^O(x, i, u_1, \dots, u_{i-1}; y) \in \{0, 1\}$ (for $1 \le i \le d$, $u_j \in \{0, \dots, 2^{m_{\mathrm{pad}}}\}$, $y \in \{0,1\}^{m_{\mathrm{pad}}}$) and a deterministic polynomial-time final predicate $D_{\mathrm{out}}^O(x, u_1, \dots, u_d) \in \{0, 1\}$, such that:
- For each step $i = 1, \dots, d$, the true $i$-th query answer is
  $$h_i^*(x, u_1, \dots, u_{i-1}) := \sum_{y \in \{0,1\}^{m_{\mathrm{pad}}}} H^O(x, i, u_1, \dots, u_{i-1}; y) \in \{0, 1, \dots, 2^{m_{\mathrm{pad}}}\}.$$
- Setting $u_i^* := h_i^*(x, u_1^*, \dots, u_{i-1}^*)$ recursively for $i = 1, \dots, d$, we have $x \in L \iff D_{\mathrm{out}}^O(x, u_1^*, \dots, u_d^*) = 1$.

Now shift the answer alphabet by $+1$ and add boundary zeros so telescoping sums vanish across whole blocks:
$$m_0 := m_{\mathrm{pad}} + 1, \qquad m := m_0 + 2 = m_{\mathrm{pad}} + 3, \qquad M := 2^m = 4 \cdot 2^{m_0} = 8 \cdot 2^{m_{\mathrm{pad}}}.$$
Notice $2^{m_{\mathrm{pad}}} + 1 \le 2^{m_0} < M$. For every $i \in \{1, \dots, d\}$ and $\vec{v} = (v_1, \dots, v_{i-1}) \in \{0, \dots, M\}^{i-1}$, define:
$$g_i(\vec{v}) := \begin{cases} 1 + h_i^*(x, v_1 - 1, \dots, v_{i-1} - 1) \in \{1, \dots, 2^{m_{\mathrm{pad}}} + 1\} & \text{if } \forall j < i,\; 1 \le v_j \le 2^{m_{\mathrm{pad}}} + 1, \\ 0 & \text{otherwise.} \end{cases}$$
In particular, whenever any coordinate $v_j$ equals $0$ or $M$ (or exceeds $2^{m_{\mathrm{pad}}} + 1$), $g_i(\vec{v}) = 0$, whereas every true transcript $v_j^* := 1 + u_j^* \in \{1, \dots, 2^{m_{\mathrm{pad}}} + 1\}$ stays strictly inside the valid region $\{1, \dots, M - 1\}$. (For $i = 1$, $\vec{v} = ()$ is vacuously valid, so $g_1(()) = 1 + h_1^*(x)$.)

### Step 3.2: Deterministic Leaf-Count Gadgets (Exact Binary Trees)

We use three elementary binary-tree gadgets (all polynomial depth and polynomial deterministic path time):

1. **Exact integer tree $T_{\mathrm{fixed}}(C, \lambda)$ ($C \ge 1$, $\lambda \in \{\mathrm{ACC}, \mathrm{REJ}\}$):**
   Write $C = \sum_{t=1}^s 2^{a_t}$ with $0 \le a_1 < a_2 < \dots < a_s$. If $s = 1$, output a complete binary tree of depth $a_1$ with all leaves labeled $\lambda$. If $s \ge 2$, branch `0` to a complete binary tree of depth $a_1$ (all $\lambda$) and `1` recursively to $T_{\mathrm{fixed}}(C - 2^{a_1}, \lambda)$. This builds a binary tree with **exactly $C$ leaves**, all labeled $\lambda$, depth at most $2 \lfloor \log_2 C \rfloor + 1$, and path time $\mathrm{poly}(\log C)$.

2. **Additive leaf gadget $P_+(S, i, \vec{u})$ (`REJ`-only, $S = 2^e$ a power of $2$):**
   First branch $e$ bits (giving $S$ parallel copies). Then check whether $\vec{u} \in \{1, \dots, 2^{m_{\mathrm{pad}}} + 1\}^{i-1}$:
   - If invalid ($g_i(\vec{u}) = 0$): run $T_{\mathrm{fixed}}(2^{m_0}, \mathrm{REJ})$ ($= 2^{m_0}$ leaves).
   - If valid: branch $m_{\mathrm{pad}}$ bits to guess $w \in \{0,1\}^{m_{\mathrm{pad}}}$, evaluate $a := H^O(x, i, u_1 - 1, \dots, u_{i-1} - 1; w) \in \{0, 1\}$, set $c := 2 + a + \mathbf{1}[w = 0^{m_{\mathrm{pad}}}] \in \{2, 3, 4\}$, and run $T_{\mathrm{fixed}}(c, \mathrm{REJ})$.
   Total `REJ` leaves across all $w \in \{0,1\}^{m_{\mathrm{pad}}}$ per copy is $2 \cdot 2^{m_{\mathrm{pad}}} + h_i^* + 1 = 2^{m_0} + g_i(\vec{u})$. Thus $P_+(S, i, \vec{u})$ has **exactly $S \cdot (2^{m_0} + g_i(\vec{u}))$ `REJ` leaves** and $0$ `ACC` leaves.

3. **Subtractive leaf gadget $P_-(S, i, \vec{u})$ (`REJ`-only, $S = 2^e$ a power of $2$):**
   First branch $e$ bits ($S$ copies), then check validity of $\vec{u}$:
   - If invalid ($g_i(\vec{u}) = 0$): run $T_{\mathrm{fixed}}(3 \cdot 2^{m_0}, \mathrm{REJ})$.
   - If valid: branch $m_{\mathrm{pad}}$ bits ($w \in \{0,1\}^{m_{\mathrm{pad}}}$), evaluate $a := H^O(x, i, u_1 - 1, \dots, u_{i-1} - 1; w)$, set $c := 6 - a - \mathbf{1}[w = 0^{m_{\mathrm{pad}}}] \in \{4, 5, 6\}$ (strictly $\ge 1$ on every path!), and run $T_{\mathrm{fixed}}(c, \mathrm{REJ})$.
   Since $6 \cdot 2^{m_{\mathrm{pad}}} = 3 \cdot 2^{m_0}$, total `REJ` leaves per copy is $3 \cdot 2^{m_0} - h_i^* - 1 = 3 \cdot 2^{m_0} - g_i(\vec{u})$. Thus $P_-(S, i, \vec{u})$ has **exactly $S \cdot (3 \cdot 2^{m_0} - g_i(\vec{u}))$ `REJ` leaves** and $0$ `ACC` leaves.

### Step 3.3: Alternating-Parity Telescoping Hierarchy $T^{(i)}(x, \vec{v})$

Define exact powers of $2$ backward from level $d + 1$ down to $1$:
$$e_{d+1} := 1, \qquad e_i := 1 + m + e_{i+1} \quad (2 \le i \le d), \qquad e_1 := m + e_2,$$
and set $N'_i := 2^{e_i}$ for $1 \le i \le d+1$, and $S_i := N'_{i+1} = 2^{e_{i+1}}$ for $1 \le i \le d$. Notice $e_i \le d(m+1) + 1 = \mathrm{poly}(|x|)$ for all $i$.

Construct subtree $T^{(i)}(x, \vec{v})$ for $i = 1, \dots, d + 1$ and $\vec{v} = (v_1, \dots, v_{i-1}) \in \{0, \dots, M\}^{i-1}$:
- **Base ($i = d + 1$):** Set $b := D_{\mathrm{out}}^O(x, v_1 - 1, \dots, v_d - 1)$ if all $v_j \in \{1, \dots, 2^{m_{\mathrm{pad}}} + 1\}$, else $b := 0$. Branch $1$ bit: if $b = 1$, output `ACC` on `0` and `REJ` on `1`; if $b = 0$, output `REJ` on `0` and `ACC` on `1`.
  Thus $T^{(d+1)}(\vec{v})$ has **$2 = N'_{d+1}$ leaves**, **exactly $1$ `ACC` leaf**, and its first ($0$-indexed) leaf is `ACC` iff $b = 1$.
- **Inductive levels ($1 \le i \le d$):**
  - Build $\mathrm{Core}_i(x, \vec{v})$ by branching $m$ bits $u \in \{0, 1, \dots, M - 1\}$ (lexicographically $u = 0, \dots, M - 1$):
    - If $i$ is **odd** (forward order), recurse on $T^{(i+1)}(x, \vec{v} \mathbin{\Vert} (u))$ ($v_i = u \in \{0, \dots, M - 1\}$).
    - If $i$ is **even** (reverse order), recurse on $T^{(i+1)}(x, \vec{v} \mathbin{\Vert} (M - u))$ ($v_i = M - u \in \{M, M - 1, \dots, 1\}$).
  - For $i = 1$, set $T^{(1)}(x, ()) := \mathrm{Core}_1(x, ())$.
  - For $2 \le i \le d$, branch $1$ bit: `0` enters $\mathrm{Core}_i(x, \vec{v})$, and `1` enters $\mathrm{Pad}_i(x, \vec{v})$ (all-`REJ`), where $\mathrm{Pad}_i(x, \vec{v})$ branches $1$ bit between $P_+$ and $P_-$:
    - If $i$ is **odd** (so parent $i - 1$ is even/reverse), let $\vec{v}_{\mathrm{prev}} := (v_1, \dots, v_{i-2}, v_{i-1} - 1)$ and set
      $$\mathrm{Pad}_i(x, \vec{v}) := P_+(S_i, i, \vec{v}) \;\Vert\; P_-(S_i, i, \vec{v}_{\mathrm{prev}}),$$
      which has $S_i \cdot \bigl(M + g_i(\vec{v}) - g_i(\vec{v}_{\mathrm{prev}})\bigr)$ `REJ` leaves (since $2^{m_0} + 3 \cdot 2^{m_0} = M$).
    - If $i$ is **even** (so parent $i - 1$ is odd/forward), let $\vec{v}_{\mathrm{next}} := (v_1, \dots, v_{i-2}, v_{i-1} + 1)$ and set
      $$\mathrm{Pad}_i(x, \vec{v}) := P_+(S_i, i, \vec{v}_{\mathrm{next}}) \;\Vert\; P_-(S_i, i, \vec{v}),$$
      which has $S_i \cdot \bigl(M + g_i(\vec{v}_{\mathrm{next}}) - g_i(\vec{v})\bigr)$ `REJ` leaves.

**Lemma 1 (Exact Subtree Counts and Boundary Cancellation).**
*For every $i \in \{1, \dots, d + 1\}$ and every $\vec{v}$:*
1. *Every $T^{(i)}(x, \vec{v})$ has exactly $A_i := M^{d + 1 - i}$ accepting leaves (independent of $x, \vec{v}$, and $O$); in particular $A(\mathrm{Core}_1) = M^d = 2^{md}$.*
2. *Total leaves satisfy $N\bigl(T^{(d+1)}(\vec{v})\bigr) = N'_{d+1} = 2$, $N\bigl(\mathrm{Core}_i(x, \vec{v})\bigr) = M \cdot N'_{i+1}$ for all $1 \le i \le d$, and for $2 \le i \le d$:*
   $$N\bigl(T^{(i)}(x, \vec{v})\bigr) = \begin{cases} N'_i + S_i \cdot \bigl(g_i(\vec{v}) - g_i(\vec{v}_{\mathrm{prev}})\bigr) & \text{if } i \text{ is odd}, \\ N'_i + S_i \cdot \bigl(g_i(\vec{v}_{\mathrm{next}}) - g_i(\vec{v})\bigr) & \text{if } i \text{ is even}. \end{cases}$$

*Proof.* (1) Immediate by backward induction: $A(T^{(d+1)}) = 1$, $\mathrm{Pad}_i$ has $0$ accepting leaves, and $\mathrm{Core}_i$ sums $M$ children of $T^{(i+1)}$.
(2) True at $i = d+1$ ($N'_{d+1} = 2$). Fix $i \in \{1, \dots, d\}$ and assume the formula for $i+1$.
- If $i$ is odd, $\mathrm{Core}_i$ sums $T^{(i+1)}(\vec{v}, w)$ over $w = 0, \dots, M-1$. Since $i+1$ is even ($S_{i+1} = 0$ if $i=d$), the differences telescope:
  $$\sum_{w=0}^{M-1} \bigl(g_{i+1}(\vec{v}, w+1) - g_{i+1}(\vec{v}, w)\bigr) = g_{i+1}(\vec{v}, M) - g_{i+1}(\vec{v}, 0) = 0 - 0 = 0.$$
  Hence $N(\mathrm{Core}_i) = M \cdot N'_{i+1}$.
- If $i$ is even, $\mathrm{Core}_i$ sums $T^{(i+1)}(\vec{v}, M - r)$ over $r = 0, \dots, M-1$. Since $i+1$ is odd ($S_{i+1} = 0$ if $i=d$), the differences telescope:
  $$\sum_{r=0}^{M-1} \bigl(g_{i+1}(\vec{v}, M - r) - g_{i+1}(\vec{v}, M - r - 1)\bigr) = g_{i+1}(\vec{v}, M) - g_{i+1}(\vec{v}, 0) = 0 - 0 = 0.$$
  Hence $N(\mathrm{Core}_i) = M \cdot N'_{i+1}$ in this case as well.
Adding $N(\mathrm{Pad}_i)$ for $2 \le i \le d$ yields $M N'_{i+1} + M S_i + S_i \cdot \mathrm{diff} = 2 M N'_{i+1} + S_i \cdot \mathrm{diff} = N'_i + S_i \cdot \mathrm{diff}$. $\square$

### Step 3.4: Global Assembly and Exact Leaf-Tracking Proof

Define the constant shift sequence $C_d := 0$, and backward for $i = d - 1, \dots, 1$:
$$C_i := \begin{cases} M \cdot N'_{i+2} + C_{i+1} & \text{if } i \text{ is odd}, \\ C_{i+1} & \text{if } i \text{ is even}. \end{cases}$$
Notice $C_i$ depends only on $(d, m)$ and satisfies $0 \le C_i < N'_{i+1}$ for all $i$: indeed $C_d = 0 < N'_{d+1}$, and if $C_{i+1} < N'_{i+2}$, then for even $i$ we have $C_i = C_{i+1} < N'_{i+2} < N'_{i+1}$, while for odd $i$ we have $C_i = M N'_{i+2} + C_{i+1} < (M + 1) N'_{i+2} \le 2 M N'_{i+2} = N'_{i+1}$ (as $i+1 \ge 2$ when $i \le d-1$ and $M \ge 4$).

Construct the global binary NPTM $M^O(x)$ by combining three top-level subtrees $T_{\mathrm{left}} \;\Vert\; T^{(1)}(x, ()) \;\Vert\; T_{\mathrm{right}}$ (root branches `0` to $T_{\mathrm{left}}$, `10` to $T^{(1)}$, `11` to $T_{\mathrm{right}}$):
1. **$T_{\mathrm{left}}$ (`REJ`-only):** Run $T_{\mathrm{fixed}}\bigl(M^d + 2^{m_{\mathrm{pad}}} N'_2,\, \mathrm{REJ}\bigr)$, producing exactly $L_0 := 2^{md} + 2^{m_{\mathrm{pad}}} N'_2$ `REJ` leaves ($0$ `ACC` leaves).
2. **$T^{(1)}(x, ())$:** As in Step 3.3 ($M^d = 2^{md}$ `ACC` leaves).
3. **$T_{\mathrm{right}}$ (`ACC`-only):** Branch $1$ bit between two `ACC`-only trees:
   - On `0`: branch $m_{\mathrm{pad}}$ bits ($w \in \{0,1\}^{m_{\mathrm{pad}}}$), evaluate $a := H^O(x, 1, (); w) \in \{0, 1\}$, and branch $e_2 + a$ bits to output $N'_2$ `ACC` leaves if $a = 0$ or $2 N'_2$ `ACC` leaves if $a = 1$. Sum over $w$: $(2^{m_{\mathrm{pad}}} + h_1^*(x)) N'_2$ `ACC` leaves.
   - On `1`: run $T_{\mathrm{fixed}}(N'_2 + C_1 + 1, \mathrm{ACC})$.
   Total `ACC` leaves in $T_{\mathrm{right}}$ is $A_2 := 2^{m_{\mathrm{pad}}} N'_2 + (1 + h_1^*(x)) N'_2 + C_1 + 1 = 2^{m_{\mathrm{pad}}} N'_2 + v_1^* N'_2 + C_1 + 1$ ($0$ `REJ` leaves).

Every root-to-leaf path of $M^O(x)$ makes $\mathrm{poly}(|x|)$ binary choices and runs in $\mathrm{poly}(|x|)$ deterministic time (since $m_{\mathrm{pad}}, d, e_1 = \mathrm{poly}(|x|)$ and $L_0, N'_2 + C_1 + 1$ are $\mathrm{poly}(|x|)$-bit integers). Moreover,
$$k := \#\mathrm{acc}_{M^O}(x) = A\bigl(T^{(1)}\bigr) + A_2 = M^d + 2^{m_{\mathrm{pad}}} N'_2 + v_1^* N'_2 + C_1 + 1 = L_0 + v_1^* N'_2 + C_1 + 1 > 0.$$

**Tracking the $k$-th leaf.** Since $T_{\mathrm{left}}$ has $L_0$ leaves, the $1$-indexed $k$-th leaf of $M^O(x)$ lies inside $T^{(1)}(x, ())$ at $0$-indexed local leaf offset
$$\mathrm{off}_1 := k - 1 - L_0 = v_1^* N'_2 + C_1.$$
Let $v_i^* := g_i(v_1^*, \dots, v_{i-1}^*) = 1 + u_i^* \in \{1, \dots, 2^{m_{\mathrm{pad}}} + 1\} \subset \{1, \dots, M - 1\}$ be the shifted true transcript. We prove by induction on $i = 1, \dots, d + 1$ that the target leaf enters $T^{(i)}(x, v_1^*, \dots, v_{i-1}^*)$ at $0$-indexed local offset
$$\mathrm{off}_i = \begin{cases} 0 & \text{if } i = d + 1, \\ v_i^* N'_{i+1} + C_i & \text{if } 1 \le i \le d \text{ and } i \text{ is odd}, \\ (M - v_i^*) N'_{i+1} + C_i & \text{if } 1 \le i \le d \text{ and } i \text{ is even}. \end{cases}$$

- **Base ($i = 1$):** Holds immediately since $1$ is odd and $\mathrm{off}_1 = v_1^* N'_2 + C_1$.
- **Inductive step ($i \to i + 1$, $1 \le i \le d$):** Note first that because $0 \le C_i < N'_{i+1}$ and $1 \le v_i^* \le M - 1$, we have $0 \le \mathrm{off}_i < M N'_{i+1} = N(\mathrm{Core}_i)$, so the target leaf always lies inside $\mathrm{Core}_i$ (never entering $\mathrm{Pad}_i$ when $i \ge 2$). Set $S'_{i+1} := S_{i+1}$ if $i < d$, and $S'_{d+1} := 0$.
  - **If $i$ is odd:** $\mathrm{Core}_i$ orders children $w = 0, \dots, M-1$. By Lemma 1(2) (and $g_{i+1}(\vec{v}^*, 0) = 0$ when $i < d$), the total leaves preceding child $w = v_i^*$ is
    $$\sum_{w=0}^{v_i^* - 1} N\bigl(T^{(i+1)}(x, \vec{v}^*, w)\bigr) = v_i^* N'_{i+1} + S'_{i+1} \cdot g_{i+1}(\vec{v}^*, v_i^*).$$
    Subtracting this prefix sum from $\mathrm{off}_i = v_i^* N'_{i+1} + C_i$ yields residual offset
    $$\mathrm{off}_{i+1} := \mathrm{off}_i - \bigl(v_i^* N'_{i+1} + S'_{i+1} g_{i+1}(\vec{v}^*, v_i^*)\bigr) = C_i - S'_{i+1} v_{i+1}^*,$$
    which falls strictly inside $\mathrm{Core}_{i+1} \subseteq T^{(i+1)}(\vec{v}^*, v_i^*)$ (hence inside child $w = v_i^*$), as checked by the two subcases:
    - If $i = d$: $S'_{d+1} = 0$, $C_d = 0$, so $\mathrm{off}_{d+1} = 0 \in [0, 2)$.
    - If $i < d$: $i+1$ is even, $S'_{i+1} = N'_{i+2}$, and $C_i = M N'_{i+2} + C_{i+1}$, so
      $$\mathrm{off}_{i+1} = (M - v_{i+1}^*) N'_{i+2} + C_{i+1} \in \bigl[N'_{i+2},\, M N'_{i+2}\bigr) = \bigl[N'_{i+2},\, N(\mathrm{Core}_{i+1})\bigr) \subseteq \bigl[0,\, N(T^{(i+1)}(\vec{v}^*, v_i^*))\bigr).$$
  - **If $i$ is even:** $\mathrm{Core}_i$ orders $r = 0, \dots, M-1$ with $u = M - r$, reaching $u = v_i^*$ at $r^* := M - v_i^*$. By Lemma 1(2) (and $g_{i+1}(\vec{v}^*, M) = 0$ when $i < d$), the leaves preceding $r^*$ are
    $$\sum_{r=0}^{r^* - 1} N\bigl(T^{(i+1)}(x, \vec{v}^*, M - r)\bigr) = r^* N'_{i+1} + S'_{i+1} \cdot \bigl(g_{i+1}(\vec{v}^*, M) - g_{i+1}(\vec{v}^*, v_i^*)\bigr) = (M - v_i^*) N'_{i+1} - S'_{i+1} v_{i+1}^*.$$
    Subtracting from $\mathrm{off}_i = (M - v_i^*) N'_{i+1} + C_i$ yields:
    $$\mathrm{off}_{i+1} = C_i + S'_{i+1} v_{i+1}^*.$$
    - If $i = d$: $S'_{d+1} = 0$, $C_d = 0$, so $\mathrm{off}_{d+1} = 0 \in [0, 2)$.
    - If $i < d$: $i+1$ is odd, $S'_{i+1} = N'_{i+2}$, and $C_i = C_{i+1}$, so
      $$\mathrm{off}_{i+1} = v_{i+1}^* N'_{i+2} + C_{i+1} \in [N'_{i+2}, M N'_{i+2}) \subseteq \bigl[0,\, N(\mathrm{Core}_{i+1})\bigr).$$

At $i = d + 1$, the target leaf is leaf $0$ of $T^{(d+1)}(x, v_1^*, \dots, v_d^*)$, which is `ACC` iff $D_{\mathrm{out}}^O(x, v_1^* - 1, \dots, v_d^* - 1) = D_{\mathrm{out}}^O(x, u_1^*, \dots, u_d^*) = 1$, i.e., iff $x \in L$. Thus $L \in \mathrm{SelfPath}_{\mathrm{unnorm}}^O$. $\blacksquare$
