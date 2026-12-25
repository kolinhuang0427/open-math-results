# Proof: Undecidability and Non-Automaticity of Semi-Automatic Tree Shares

## 1. Setup and Definitions (`FSTTCS.2016.19`, §2 & §5)

Let $\mathbb{T}$ be the set of **canonical tree shares**: finite binary trees inductively built from $\circ$ (empty leaf), $\bullet$ (full leaf), and $\mathrm{Node}(\tau_0, \tau_1)$ with no subtrees of the form $\mathrm{Node}(\circ, \circ)$ or $\mathrm{Node}(\bullet, \bullet)$.

Every canonical tree $\tau \in \mathbb{T}$ is uniquely determined by its **full-leaf path set** $U(\tau) \subseteq \{0, 1\}^*$:
- $U(\circ) = \emptyset$, $U(\bullet) = \{\varepsilon\}$, and $U(\mathrm{Node}(\tau_0, \tau_1)) = 0 \cdot U(\tau_0) \cup 1 \cdot U(\tau_1)$.

A finite subset $U \subseteq \{0, 1\}^*$ equals $U(\tau)$ for a (unique) canonical tree $\tau \in \mathbb{T}$ if and only if $U$ is **prefix-free** (no $u \in U$ is a proper prefix of another $v \in U$) and **sibling-free** (there is no $v \in \{0, 1\}^*$ with $\{v0, v1\} \subseteq U$). (This is equivalent to the clopen-set semantics $\mathrm{cl}(\tau) = \bigcup_{u \in U(\tau)} u\{0, 1\}^\omega \subseteq \{0, 1\}^\omega$, under which $\sqcup, \sqcap, \overline{\,\cdot\,}$ correspond to $\cup, \cap$, and complement, and $\tau_1 \sqsubseteq \tau_2 \iff \tau_1 \sqcap \tau_2 = \tau_1 \iff \mathrm{cl}(\tau_1) \subseteq \mathrm{cl}(\tau_2)$.)

Tree multiplication $\tau_1 \triangleleft\triangleright \tau_2$ replaces every $\bullet$-leaf of $\tau_1$ by $\tau_2$ (keeping every $\circ$-leaf as $\circ$) and refolds to canonical form. Equivalently,
$$\mathrm{cl}(\tau_1 \triangleleft\triangleright \tau_2) = \bigcup_{u \in U(\tau_1)} u \cdot \mathrm{cl}(\tau_2).$$

Define the two half-share constants
$$L := \mathrm{Node}(\bullet, \circ) \quad (U(L) = \{0\}), \qquad R := \mathrm{Node}(\circ, \bullet) \quad (U(R) = \{1\}),$$
and the three unary operations
$$f_L(x) := L \triangleleft\triangleright x, \qquad g_L(x) := x \triangleleft\triangleright L, \qquad g_R(x) := x \triangleleft\triangleright R.$$

For every $t \in \mathbb{N}$ (throughout this proof, $\mathbb{N} := \mathbb{N}_0 = \{0, 1, 2, \dots\}$), let $L^t \in \mathbb{T}$ be the $t$-fold $\triangleleft\triangleright$-power of $L$, with $L^0 := \bullet$ and $L^{t+1} := L \triangleleft\triangleright L^t$.

## 2. Main Theorem

**Theorem 1.** Let $\mathcal{T}_{LR} = (\mathbb{T}, \sqcap, \sqcup, f_L, g_L, g_R)$. Its first-order theory $\mathrm{FO}(\mathcal{T}_{LR})$ (and indeed its $\exists\forall$-fragment) is **undecidable** ($\Sigma^0_1$-hard), via a computable many-one reduction from the halting problem for deterministic 2-counter Minsky machines.

**Corollary 2 (Negative answer to the `FSTTCS.2016.19` §5 open question).** There exists **no** string-automatic, tree-automatic, $\omega$-automatic, or $\omega$-tree-automatic representation (nor any representation in any class with decidable first-order theory) of the combined semi-automatic tree-share structure
$$\mathcal{T}_{\mathrm{full}} = \bigl(\mathbb{T},\, \sqcap,\, \sqcup,\, \overline{\,\cdot\,},\, \{{\triangleleft\triangleright}\tau\}_{\tau\in\mathbb{T}},\, \{\tau{\triangleleft\triangleright}\}_{\tau\in\mathbb{T}}\bigr),$$
nor even of its finite-signature reduct $(\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, L{\triangleleft\triangleright}, {\triangleleft\triangleright}L, {\triangleleft\triangleright}R)$ or $\mathcal{T}_{LR}$.

*Proof of Corollary 2.* If $\mathcal{T}_{\mathrm{full}}$ admitted an automatic (or tree-automatic, $\omega$-automatic, $\omega$-tree-automatic) presentation, then so would its reduct $\mathcal{T}_{LR}$ (since the two fixed constants $L, R \in \mathbb{T}$ are first-order definable—indeed, the maps $f_L, g_L, g_R$ are directly in the signature of $\mathcal{T}_{\mathrm{full}}$). Every such structure has a decidable first-order theory (e.g., Lemma 15 of `FSTTCS.2016.19` for tree-automatic structures), contradicting Theorem 1. $\square$

*(Remark: Even if the signature only contains binary $\sqcap, \sqcup$ and the three unary functions $f_L, g_L, g_R$ with no constants, the elements $\circ, \bullet, L, R$ and the order $\sqsubseteq$ are first-order definable: $\circ$ is the unique $z$ with $\forall y\,(z \sqcap y = z)$; $\bullet$ is the unique $z$ with $\forall y\,(z \sqcup y = z)$; $L = f_L(\bullet)$; $R = g_R(\bullet)$; and $u \sqsubseteq v \iff u \sqcap v = u$. We write $\circ, \bullet, L, R, \sqsubseteq$ below as abbreviations for these FO definitions.)*

## 3. Basic Lemmas on $f_L, g_L, g_R$

**Lemma 3 (Leaf-set action and injectivity).** For every $\tau \in \mathbb{T}$:
1. $U(f_L(\tau)) = \{0u : u \in U(\tau)\}$.
2. $U(g_L(\tau)) = \{u0 : u \in U(\tau)\}$.
3. $U(g_R(\tau)) = \{u1 : u \in U(\tau)\}$.
4. $g_L$ is **injective**, and no element of $\mathrm{im}(g_L)$ has a full-leaf path ending in $1$.

*Proof.* For (1), $\mathrm{cl}(f_L(\tau)) = 0 \cdot \mathrm{cl}(\tau)$, and $\{0u : u \in U(\tau)\}$ is clearly prefix-free and sibling-free (since $U(\tau)$ is), so by uniqueness of canonical forms $U(f_L(\tau)) = \{0u : u \in U(\tau)\}$. (If $\tau = \circ$, both sides are $\emptyset$.)

For (2), replacing every $\bullet$-leaf of $\tau$ by $L = \mathrm{Node}(\bullet, \circ)$ yields a tree with leaf set $V = \{u0 : u \in U(\tau)\}$. Since $U(\tau)$ is prefix-free, so is $V$. Since every word in $V$ ends in $0$, $V$ contains no sibling pair $\{v0, v1\}$. Hence $V$ is canonical, so $U(g_L(\tau)) = V$.

Item (3) is symmetric to (2) (every word in $\{u1 : u \in U(\tau)\}$ ends in $1$).

Item (4) follows immediately from (2): every word in $U(g_L(\tau)) = \{u0 : u \in U(\tau)\}$ ends in $0$, and stripping the trailing $0$ from every element of $U(g_L(\tau))$ uniquely recovers $U(\tau)$ and hence $\tau$. $\square$

**Lemma 4 (FO-definability of $\{L^t : t \in \mathbb{N}\}$ and its order).** Define
$$\mathrm{IsL}(x) \;\equiv\; (x \neq \circ) \;\wedge\; (f_L(x) = g_L(x)).$$
Then for all $x \in \mathbb{T}$:
1. $\mathcal{T}_{LR} \models \mathrm{IsL}(x) \iff \exists t \in \mathbb{N},\; x = L^t$.
2. For all $t \in \mathbb{N}$, $U(L^t) = \{0^t\}$ and $U(g_R(L^t)) = \{0^t 1\}$.
3. For all $t, H \in \mathbb{N}$, $L^H \sqsubseteq L^t \iff t \le H$, and $(L^H \sqsubseteq L^t \wedge L^t \neq L^H) \iff t < H$.
4. For all $t, c \in \mathbb{N}$, writing $e(t, c) \in \mathbb{T}$ for the unique canonical tree with $U(e(t, c)) = \{0^t 1 0^c\}$, we have:
   - $e(t, 0) = g_R(L^t)$ (in particular, $e(0, 0) = R$),
   - $f_L(e(t, c)) = e(t+1, c)$,
   - $g_L(e(t, c)) = e(t, c+1)$,
   - $e(t, c) \sqsubseteq g_R(L^t)$ for all $t, c \in \mathbb{N}$, and $e(t, c) = g_R(L^t) \iff c = 0$,
   - $g_R(L^t) \sqcap g_R(L^{t'}) = \circ$ whenever $t \neq t'$.

*Proof.* (2) follows by induction on $t$ from Lemma 3(1) and (3) ($U(L^0) = \{\varepsilon\}$, $U(L^{t+1}) = \{0^{t+1}\}$, $U(g_R(L^t)) = \{0^t 1\}$).

For (1): if $x = L^t$, then $U(x) = \{0^t\} \neq \emptyset$ and $U(f_L(x)) = \{0^{t+1}\} = U(g_L(x))$, so $x \neq \circ$ and $f_L(x) = g_L(x)$. Conversely, suppose $x \neq \circ$ and $f_L(x) = g_L(x)$. By Lemma 3(1)–(2), $\{0u : u \in U(x)\} = \{u0 : u \in U(x)\}$. Suppose for contradiction that some word in $U(x)$ contains the digit $1$. Choose $u \in U(x)$ containing $1$ that minimizes the number $m \ge 0$ of trailing $0$'s after its last $1$, so $u = p 1 0^m$ for some $p \in \{0, 1\}^*$. Then $0u = 0p10^m \in \{w0 : w \in U(x)\}$. Hence $0u$ must end in $0$, forcing $m \ge 1$, and $w := 0p10^{m-1} \in U(x)$. But $w$ contains $1$ and has only $m - 1 < m$ trailing $0$'s after its last $1$, contradicting minimality. Therefore $U(x) \subseteq \{0\}^*$. Since $x \neq \circ$, $U(x)$ is nonempty; since $U(x)$ is prefix-free, $|U(x)| = 1$, so $U(x) = \{0^t\}$ for a unique $t \in \mathbb{N}$, i.e., $x = L^t$.

For (3): $\mathrm{cl}(L^H) = 0^H\{0,1\}^\omega \subseteq 0^t\{0,1\}^\omega = \mathrm{cl}(L^t) \iff t \le H$, with equality iff $t = H$.

For (4): $\{0^t 1 0^c\}$ is a singleton set, hence trivially prefix-free and sibling-free, so $e(t, c)$ is well-defined and unique. The identities for $e(t,0)$, $f_L$, and $g_L$ follow directly from Lemma 3(1)–(3). Since $0^t 1 0^c \{0,1\}^\omega \subseteq 0^t 1 \{0,1\}^\omega$ with equality iff $c = 0$, we have $e(t, c) \sqsubseteq g_R(L^t)$ and $e(t, c) = g_R(L^t) \iff c = 0$. Finally, for $t < t'$, $0^t 1$ and $0^{t'} 1$ differ at index $t$, so $0^t 1 \{0,1\}^\omega \cap 0^{t'} 1 \{0,1\}^\omega = \emptyset$, giving $g_R(L^t) \sqcap g_R(L^{t'}) = \circ$. $\square$

## 4. Many-One Reduction from 2-Counter Minsky Machines

A **deterministic 2-counter Minsky machine** is a tuple $M = (Q, q_0, q_{\mathrm{halt}}, \delta)$ with finite state set $Q = \{0, 1, \ldots, s-1\}$, initial state $q_0 \in Q$, halting state $q_{\mathrm{halt}} \in Q$, and a function $\delta$ assigning to each non-halting state $q \in Q \setminus \{q_{\mathrm{halt}}\}$ one of two instructions (for a counter $i \in \{1, 2\}$, writing $\bar{i} := 3 - i$):
- $\mathrm{inc}(i, q')$: increment counter $i$ by $1$ and transition to state $q' \in Q$;
- $\mathrm{decjz}(i, q_0', q_1')$: if counter $i$ is $0$, transition to $q_0' \in Q$ leaving both counters unchanged; otherwise decrement counter $i$ by $1$ and transition to $q_1' \in Q$.

A configuration is a triple $(q, a_1, a_2) \in Q \times \mathbb{N} \times \mathbb{N}$. The machine $M$ **halts** if there exists a finite run $(q_0, 0, 0) = (r_0, a_{1,0}, a_{2,0}) \to (r_1, a_{1,1}, a_{2,1}) \to \cdots \to (r_H, a_{1,H}, a_{2,H})$ ($H \ge 0$) with $r_t \neq q_{\mathrm{halt}}$ for all $0 \le t < H$ and $r_H = q_{\mathrm{halt}}$. The halting problem for deterministic 2-counter Minsky machines is undecidable ($\Sigma^0_1$-complete; Minsky 1967).

Given $M$, construct the closed first-order sentence $\Phi_M$ in the language of $\mathcal{T}_{LR}$:
$$\Phi_M \;\equiv\; \exists h, Q_0, \ldots, Q_{s-1}, X_1, X_2 \;\Bigl(\mathrm{IsL}(h) \;\wedge\; \mathrm{Init} \;\wedge\; \mathrm{Part} \;\wedge\; \mathrm{Step} \;\wedge\; \mathrm{Halt}\Bigr),$$
where:
- $\mathrm{Init} \equiv (R \sqsubseteq Q_{q_0}) \;\wedge\; (X_1 \sqcap R = R) \;\wedge\; (X_2 \sqcap R = R)$.
- $\mathrm{Part} \equiv \displaystyle\bigwedge_{\substack{q, q' \in Q \\ q < q'}} (Q_q \sqcap Q_{q'} = \circ) \;\wedge\; \forall x\,\Bigl((\mathrm{IsL}(x) \wedge h \sqsubseteq x) \to \bigvee_{q \in Q} (g_R(x) \sqsubseteq Q_q)\Bigr)$.
- $\mathrm{Halt} \equiv g_R(h) \sqsubseteq Q_{q_{\mathrm{halt}}}$.
- Writing the abbreviations $A_i(x) := X_i \sqcap g_R(x)$ and $A_i'(x) := X_i \sqcap g_R(f_L(x))$ for $i \in \{1, 2\}$, define
  $$\mathrm{Step} \equiv \forall x\,\Bigl((\mathrm{IsL}(x) \wedge h \sqsubseteq x \wedge x \neq h) \to \bigl(\neg(g_R(x) \sqsubseteq Q_{q_{\mathrm{halt}}}) \wedge \bigwedge_{q \in Q \setminus \{q_{\mathrm{halt}}\}} (g_R(x) \sqsubseteq Q_q \to \theta_q(x))\bigr)\Bigr),$$
  where:
  - if $\delta(q) = \mathrm{inc}(i, q')$:
    $$\theta_q(x) \;\equiv\; \bigl(g_R(f_L(x)) \sqsubseteq Q_{q'}\bigr) \;\wedge\; \bigl(A_i'(x) = g_L(f_L(A_i(x)))\bigr) \;\wedge\; \bigl(A_{\bar{i}}'(x) = f_L(A_{\bar{i}}(x))\bigr);$$
  - if $\delta(q) = \mathrm{decjz}(i, q_0', q_1')$:
    $$\theta_q(x) \;\equiv\; \Bigl[(A_i(x) = g_R(x)) \to \bigl(g_R(f_L(x)) \sqsubseteq Q_{q_0'} \wedge A_1'(x) = f_L(A_1(x)) \wedge A_2'(x) = f_L(A_2(x))\bigr)\Bigr]$$
    $$\qquad\;\; \wedge\; \Bigl[(A_i(x) \neq g_R(x)) \to \bigl(g_R(f_L(x)) \sqsubseteq Q_{q_1'} \wedge g_L(A_i'(x)) = f_L(A_i(x)) \wedge A_{\bar{i}}'(x) = f_L(A_{\bar{i}}(x))\bigr)\Bigr].$$

(Notice that $\Phi_M$ is effectively computable from $M$ and is in $\exists\forall$ prenex form, because $\mathrm{Init}, \mathrm{Part}, \mathrm{Step}, \mathrm{Halt}$ use only universal quantifiers over $\mathbb{T}$—once $\circ, \bullet$ are existential/parameterized, note that $\exists z_\circ, z_\bullet\,(\forall y\,(z_\circ \sqcap y = z_\circ) \wedge \forall y\,(z_\bullet \sqcup y = z_\bullet) \wedge \cdots)$ keeps $\Phi_M$ strictly in $\exists\forall$!)

### Proof of Correctness: $\mathcal{T}_{LR} \models \Phi_M \iff M$ halts

**($\Leftarrow$) Completeness.** Suppose $M$ has a halting run $(r_t, a_{1,t}, a_{2,t})_{0 \le t \le H}$ with $r_0 = q_0$, $a_{1,0} = a_{2,0} = 0$, $r_t \neq q_{\mathrm{halt}}$ for $0 \le t < H$, and $r_H = q_{\mathrm{halt}}$. Define finite elements of $\mathbb{T}$ (using finite joins $\bigsqcup$, with empty join $\circ$):
$$h := L^H, \qquad Q_q := \bigsqcup_{\substack{0 \le t \le H \\ r_t = q}} g_R(L^t) \quad (q \in Q), \qquad X_i := \bigsqcup_{0 \le t \le H} e(t, a_{i,t}) \quad (i \in \{1, 2\}).$$
All are well-defined elements of $\mathbb{T}$ because each join is finite and $\mathbb{T}$ is closed under $\sqcup$.
- $\mathrm{IsL}(h)$ holds by Lemma 4(1).
- By Lemma 4(4), the trees $g_R(L^t)$ ($0 \le t \le H$) are pairwise disjoint, and $e(t, a_{i,t}) \sqsubseteq g_R(L^t)$. Hence for every $0 \le t \le H$ and $q \in Q$: $g_R(L^t) \sqsubseteq Q_q \iff r_t = q$, and $A_i(L^t) = X_i \sqcap g_R(L^t) = e(t, a_{i,t})$.
- $\mathrm{Init}$: $r_0 = q_0 \implies g_R(L^0) = R \sqsubseteq Q_{q_0}$, and $A_i(L^0) = e(0, 0) = R$ for $i = 1, 2$.
- $\mathrm{Part}$: for $q < q'$, $\{t : r_t = q\}$ and $\{t : r_t = q'\}$ are disjoint, so by distributivity and Lemma 4(4), $Q_q \sqcap Q_{q'} = \circ$. For any $x$ with $\mathrm{IsL}(x) \wedge h \sqsubseteq x$, Lemma 4(1),(3) gives $x = L^t$ with $0 \le t \le H$, so $g_R(x) \sqsubseteq Q_{r_t}$.
- $\mathrm{Halt}$: $r_H = q_{\mathrm{halt}} \implies g_R(h) = g_R(L^H) \sqsubseteq Q_{q_{\mathrm{halt}}}$.
- $\mathrm{Step}$: take any $x$ with $\mathrm{IsL}(x) \wedge h \sqsubseteq x \wedge x \neq h$, so $x = L^t$ with $0 \le t < H$, and $f_L(x) = L^{t+1}$. Then $r_t \neq q_{\mathrm{halt}}$, so $\neg(g_R(x) \sqsubseteq Q_{q_{\mathrm{halt}}})$. The unique $q$ with $g_R(x) \sqsubseteq Q_q$ is $q = r_t$, and $A_i(x) = e(t, a_{i,t})$, $A_i'(x) = e(t+1, a_{i,t+1})$.
  - If $\delta(r_t) = \mathrm{inc}(i, q')$, then $r_{t+1} = q'$, $a_{i,t+1} = a_{i,t} + 1$, $a_{\bar{i},t+1} = a_{\bar{i},t}$. By Lemma 4(4), $g_R(L^{t+1}) \sqsubseteq Q_{q'}$, $A_i'(x) = e(t+1, a_{i,t}+1) = g_L(f_L(e(t, a_{i,t}))) = g_L(f_L(A_i(x)))$, and $A_{\bar{i}}'(x) = e(t+1, a_{\bar{i},t}) = f_L(A_{\bar{i}}(x))$.
  - If $\delta(r_t) = \mathrm{decjz}(i, q_0', q_1')$: by Lemma 4(4), $A_i(x) = g_R(x) \iff a_{i,t} = 0$.
    - When $a_{i,t} = 0$: $r_{t+1} = q_0'$ and $a_{j,t+1} = a_{j,t}$ ($j = 1, 2$), so $g_R(L^{t+1}) \sqsubseteq Q_{q_0'}$ and $A_j'(x) = e(t+1, a_{j,t}) = f_L(A_j(x))$.
    - When $a_{i,t} > 0$: $r_{t+1} = q_1'$, $a_{i,t+1} = a_{i,t} - 1 \ge 0$, and $a_{\bar{i},t+1} = a_{\bar{i},t}$, so $g_R(L^{t+1}) \sqsubseteq Q_{q_1'}$, $g_L(A_i'(x)) = g_L(e(t+1, a_{i,t}-1)) = e(t+1, a_{i,t}) = f_L(A_i(x))$, and $A_{\bar{i}}'(x) = e(t+1, a_{\bar{i},t}) = f_L(A_{\bar{i}}(x))$.

Thus $\mathcal{T}_{LR} \models \Phi_M$.

**($\Rightarrow$) Soundness.** Conversely, suppose $h, Q_0, \ldots, Q_{s-1}, X_1, X_2 \in \mathbb{T}$ witness $\Phi_M$. By $\mathrm{IsL}(h)$ and Lemma 4(1), $h = L^H$ for a unique $H \in \mathbb{N}$. For each $0 \le t \le H$, by Lemma 4(3), $L^t$ satisfies $\mathrm{IsL}(L^t) \wedge h \sqsubseteq L^t$. By $\mathrm{Part}$, there exists at least one $q \in Q$ with $g_R(L^t) \sqsubseteq Q_q$; this $q$ is **unique**, because if $g_R(L^t) \sqsubseteq Q_q$ and $g_R(L^t) \sqsubseteq Q_{q'}$ with $q \neq q'$, then $g_R(L^t) \sqsubseteq Q_q \sqcap Q_{q'} = \circ$, contradicting $g_R(L^t) \neq \circ$. Call this unique state $r_t \in Q$.

We prove by induction on $t \in \{0, \ldots, H\}$ that there exist unique $a_{1,t}, a_{2,t} \in \mathbb{N}$ such that $X_i \sqcap g_R(L^t) = e(t, a_{i,t})$ for $i = 1, 2$, and that $(r_0, a_{1,0}, a_{2,0}) \to \cdots \to (r_t, a_{1,t}, a_{2,t})$ is a valid run of $M$ with $r_k \neq q_{\mathrm{halt}}$ for all $0 \le k < t$.

- **Base case $t = 0$:** By $\mathrm{Init}$, $R = g_R(L^0) \sqsubseteq Q_{q_0}$ so $r_0 = q_0$, and $X_i \sqcap g_R(L^0) = X_i \sqcap R = R = e(0, 0)$, so $a_{1,0} = a_{2,0} = 0$.
- **Inductive step $t \to t+1$ ($0 \le t < H$):** By IH, $A_i(L^t) = X_i \sqcap g_R(L^t) = e(t, a_{i,t})$. Applying $\mathrm{Step}$ to $x = L^t$ (which satisfies $\mathrm{IsL}(L^t) \wedge h \sqsubseteq L^t \wedge L^t \neq h$ by Lemma 4(1),(3)), we obtain $r_t \neq q_{\mathrm{halt}}$ and $\mathcal{T}_{LR} \models \theta_{r_t}(L^t)$. Note that $f_L(L^t) = L^{t+1}$, so $A_i'(L^t) = X_i \sqcap g_R(L^{t+1})$.
  - If $\delta(r_t) = \mathrm{inc}(i, q')$: $\theta_{r_t}(L^t)$ yields $g_R(L^{t+1}) \sqsubseteq Q_{q'}$ (hence $r_{t+1} = q'$), $A_i'(L^t) = g_L(f_L(e(t, a_{i,t}))) = e(t+1, a_{i,t}+1)$, and $A_{\bar{i}}'(L^t) = f_L(e(t, a_{\bar{i},t})) = e(t+1, a_{\bar{i},t})$, giving a valid increment step with $a_{i,t+1} = a_{i,t}+1$, $a_{\bar{i},t+1} = a_{\bar{i},t}$.
  - If $\delta(r_t) = \mathrm{decjz}(i, q_0', q_1')$: by Lemma 4(4), $A_i(L^t) = g_R(L^t) \iff a_{i,t} = 0$.
    - If $a_{i,t} = 0$: $\theta_{r_t}(L^t)$ gives $r_{t+1} = q_0'$ and $A_j'(L^t) = f_L(e(t, a_{j,t})) = e(t+1, a_{j,t})$ ($j = 1, 2$), a valid zero-branch step.
    - If $a_{i,t} \ge 1$: $\theta_{r_t}(L^t)$ gives $r_{t+1} = q_1'$, $A_{\bar{i}}'(L^t) = f_L(e(t, a_{\bar{i},t})) = e(t+1, a_{\bar{i},t})$, and $g_L(A_i'(L^t)) = f_L(e(t, a_{i,t})) = e(t+1, a_{i,t})$. Since $a_{i,t} - 1 \in \mathbb{N}$, Lemma 4(4) gives $g_L(e(t+1, a_{i,t}-1)) = e(t+1, a_{i,t}) = g_L(A_i'(L^t))$. By injectivity of $g_L$ (Lemma 3(4)), $A_i'(L^t) = e(t+1, a_{i,t}-1)$, a valid decrement step with $a_{i,t+1} = a_{i,t} - 1$.

Finally, $\mathrm{Halt}$ gives $g_R(L^H) \sqsubseteq Q_{q_{\mathrm{halt}}}$, so $r_H = q_{\mathrm{halt}}$. Therefore $M$ halts.

*(Note on quantifier alternation: $\Phi_M$ lies in the $\exists\forall$-fragment of $\mathrm{FO}(\mathcal{T}_{LR})$—even when $\circ, \bullet$ are eliminated via $\exists z_\circ, z_\bullet\,(\forall y\,(z_\circ \sqcap y = z_\circ) \wedge \forall y\,(z_\bullet \sqcup y = z_\bullet) \wedge \cdots)$—establishing that both $\mathrm{FO}(\mathcal{T}_{LR})$ and its $\exists\forall$-fragment are $\Sigma^0_1$-hard and hence undecidable. We do not assert $\Sigma^0_1$-completeness for the full $\exists\forall$-fragment.)* This proves Theorem 1 and Corollary 2. $\square$

## 5. Companion Positive Remark: The Pure Multiplicative Reduct

For completeness, if one drops the Boolean operations $\sqcap, \sqcup, \overline{\,\cdot\,}$ and asks only about the **pure multiplicative semi-automatic structure** $\mathcal{M}_{\mathrm{semi}} := (\mathbb{T}, \{{\triangleleft\triangleright}\tau\}_{\tau\in\mathbb{T}}, \{\tau{\triangleleft\triangleright}\}_{\tau\in\mathbb{T}})$, the answer is **YES**: it admits a synchronous string-automatic presentation over the alphabet $\Sigma = \{\texttt{0}, \texttt{1}, \texttt{\#}\}$ (with padding symbol $\diamond \notin \Sigma$).

*Proof.* By Lemma 8 of `FSTTCS.2016.19`, $(\mathbb{T} \setminus \{\circ\}, \triangleleft\triangleright, \bullet)$ is a free monoid on the set $\mathbb{T}_p$ of prime trees. Since any non-trivial factorization $\tau = \tau_1 \triangleleft\triangleright \tau_2$ has $\mathrm{height}(\tau_1), \mathrm{height}(\tau_2) < \mathrm{height}(\tau)$, $\mathbb{T}_p$ is decidable and countably infinite (Lemma 6 of `FSTTCS.2016.19`). Fix any computable bijection $\beta: \mathbb{N} \to \mathbb{T}_p$ and define the bijection $\mathrm{enc}: \mathbb{T} \to \mathcal{D} \subseteq \Sigma^*$ by:
- $\mathrm{enc}(\circ) := \texttt{0}$,
- $\mathrm{enc}(\bullet) := \varepsilon$,
- $\mathrm{enc}(\beta(i_1) \triangleleft\triangleright \cdots \triangleleft\triangleright \beta(i_k)) := \texttt{1}^{i_1+1}\texttt{\#}\cdots\texttt{1}^{i_k+1}\texttt{\#}$ ($k \ge 1$).

1. **Regular domain:** $\mathcal{D} = \{\texttt{0}\} \cup (\texttt{1}^+\texttt{\#})^*$ is regular.
2. **Automatic left multiplication $\tau{\triangleleft\triangleright}$:** For $\tau = \circ$, it is $\{(x, \texttt{0}) : x \in \mathcal{D}\}$, clearly regular. For $\tau = \bullet$, it is the identity on $\mathcal{D}$, clearly regular. For $\tau \in \mathbb{T} \setminus \{\circ, \bullet\}$, write $w := \mathrm{enc}(\tau) \in (\texttt{1}^+\texttt{\#})^+$ of length $\ell = |w| \ge 2$. Then $\tau{\triangleleft\triangleright}$ maps $\texttt{0} \mapsto \texttt{0}$ and $x \mapsto wx$ for $x \in (\texttt{1}^+\texttt{\#})^*$. Its convolution graph $\{(x, y) \in \mathcal{D}^2 : y = \mathrm{enc}(\tau \triangleleft\triangleright \mathrm{enc}^{-1}(x))\}$ is recognized by a synchronous 2-tape finite automaton: besides accepting $(\texttt{0}, \texttt{0})$, on $x \in (\texttt{1}^+\texttt{\#})^*$ it stores a FIFO buffer of length $\ell$ initialized to $w$; while reading $(a, b) \in \Sigma^2$, it checks that $b$ equals the oldest buffered symbol, pops it, and appends $a$ to the buffer; once it reads $(\diamond, b)$, it enters flush mode (forbidding any subsequent non-$\diamond$ on track 1), checks that the remaining track-2 symbols match the buffered symbols in order, and accepts iff both tracks reach $\diamond$ precisely as the buffer becomes empty. (Since $\ell$ is fixed for fixed $\tau$, there are only finitely many buffer states.)
3. **Automatic right multiplication ${\triangleleft\triangleright}\tau$:** For $\tau = \circ$ or $\bullet$ it is constant $\texttt{0}$ or the identity. For $w := \mathrm{enc}(\tau)$ of length $\ell \ge 2$, it maps $\texttt{0} \mapsto \texttt{0}$ and $x \mapsto xw$ for $x \in (\texttt{1}^+\texttt{\#})^*$. Its convolution graph is recognized by a synchronous 2-tape finite automaton that accepts $(\texttt{0}, \texttt{0})$, or else reads matching pairs $(a, a)$ with $a \in \Sigma$ (tracking membership in $(\texttt{1}^+\texttt{\#})^*$), then on seeing $(\diamond, b)$ enters suffix mode and checks that track 2 spells the fixed word $w$ while track 1 stays $\diamond$, accepting at the end of $w$. $\square$

*(Note: The pure multiplicative reduct result above was already established with exact complexity $\mathsf{STA}(*, 2^{O(n)}, n)$-completeness in the authors' follow-up work, Le–Hobor–Lin, APLAS 2018, `doi:10.1007/978-3-030-02768-1_5` / `arXiv:2010.02340`, Theorem `thm:rmodel`; the same follow-up's conclusion confirms that the combined Boolean + constant-multiplication question settled negatively by Theorem 1 and Corollary 2 remained open. Checking `FSTTCS.2016.19` §5, the paper asks this question inside §5 immediately after constructing the tree-automatic presentation of $(\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, {\triangleleft\triangleright}_-)$; therefore the primary answer is **NO** by Theorem 1 and Corollary 2.)*
