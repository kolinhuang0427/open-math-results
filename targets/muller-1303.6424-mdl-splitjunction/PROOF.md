# Complexity of Modal Dependence Logic Model Checking with Splitjunction ($\CloneN$ and $\CloneL$)

## Preliminaries (`mdlpost.tex` L130–270)

Let $\Model = (W, R, \pi)$ be a finite Kripke structure and $T \subseteq W$ a team, with $R(T) := \{s \in W \mid \exists t \in T : (t,s) \in R\}$ and $R\langle T\rangle := \{T' \subseteq R(T) \mid \forall t \in T\,\exists s \in T' : (t,s) \in R\}$. For a finite set $B$ of classical Boolean connectives and $U \subseteq \{\Box, \Diamond, \lDep, \otimes\}$, $(B,U)$-formulas are evaluated by:
- $\Model, T \models p \iff \forall w \in T : p \in \pi(w)$ (and $\Model, T \models \overline{p} \iff \forall w \in T : p \notin \pi(w)$ if atomic negations are allowed).
- $\Model, T \models \lDep[p_1,\dots,p_r,q] \iff \forall w,w' \in T : \big(\pi(w)\cap\{p_1,\dots,p_r\} = \pi(w')\cap\{p_1,\dots,p_r\} \implies (q \in \pi(w) \Leftrightarrow q \in \pi(w'))\big)$.
- $\Model, T \models f(\phi_1,\dots,\phi_k) \iff f(\langle\phi_1\rangle_T^\Model, \dots, \langle\phi_k\rangle_T^\Model) = 1$, where $\langle\phi\rangle_T^\Model = 1$ iff $\Model, T \models \phi$.
- $\Model, T \models \phi_1 \otimes \phi_2 \iff \exists T_1, T_2 \subseteq T$ with $T_1 \cup T_2 = T$ such that $\Model, T_1 \models \phi_1$ and $\Model, T_2 \models \phi_2$.
- $\Model, T \models \Box\phi \iff \Model, R(T) \models \phi$; $\Model, T \models \Diamond\phi \iff \exists T' \in R\langle T\rangle : \Model, T' \models \phi$.

An everywhere-true atom $p_W$ ($\pi(w) \ni p_W$ for all $w \in W$) satisfies $\Model, T \models p_W$ for **all** teams $T \subseteq W$ including $\emptyset$, so $\mathbf{1} := p_W$ synthesizes exact classical $1$. By contrast, an everywhere-false atom $p_\emptyset$ ($\pi(w) \not\ni p_\emptyset$ for all $w \in W$) satisfies $\Model, \emptyset \models p_\emptyset$ (`True` on $\emptyset$, `False` on all $T \neq \emptyset$); hence $p_\emptyset$ does **not** simulate classical constant $0$ on $\emptyset$ when splitjunction $\otimes$ is present (since $T = T \cup \emptyset$ always evaluates one split component on $\emptyset$, unlike the $\otimes$-free setting of `mdlpost.tex` §2 `L253–270`). A formula $\phi$ is **downwards closed (DC)** if $\forall\Model\,\forall T' \subseteq T: (\Model, T \models \phi \implies \Model, T' \models \phi)$, and **upwards closed (UC)** if $\forall\Model\,\forall T' \supseteq T: (\Model, T \models \phi \implies \Model, T' \models \phi)$. We write $\phi \sqcap \psi$ and $\phi \sqcup \psi$ for classical (pointwise-on-team) conjunction and disjunction.

---

## Theorem 1: $\MDLMC(\CloneN, \{\Box, \lDep, \otimes\})$ is $\mathbf{P}^{\mathbf{NP}[1]}$-complete

### 1.1 Base Reduction & Empty-Team Four-Type Collapse (`DC1 / UC0 / T0 / T1`)
Let $[B \cup \{0,1\}] = \CloneN = [\{\lNeg, 0, 1\}]$. In Post's lattice, the only clones $C$ satisfying $[C \cup \{0, 1\}] = \CloneN$ are $\CloneN_2 = [\{\lNeg\}]$ and $\CloneN = [\{\lNeg, 0, 1\}]$ (since $[B]$ must contain a non-constant essentially unary negation); hence $\lNeg$ is always realizable from $B$ without constants, and every $k$-ary function $f \in B$ depends on at most one essential coordinate (`0`, `1`, `x_i`, or `\lNeg x_i`), determinable from $B$'s fixed finite truth tables. Thus in $O(|\phi|)$ time we rewrite any $(B, \{\Box,\lDep,\otimes\})$-formula into an equivalent $\{\lNeg, 0, 1, \Box, \lDep, \otimes\}$-formula of size $\le |\phi|$.

Note that on $T = \emptyset$: every atom $p$, atomic negation $\overline{p}$, and dependence atom $\lDep[\vec{p},q]$ holds vacuously; $R(\emptyset) = \emptyset$; $\Model, \emptyset \models \phi_1 \otimes \phi_2 \iff (\Model,\emptyset\models\phi_1) \land (\Model,\emptyset\models\phi_2)$; and $\Model,\emptyset\models \lNeg\psi \iff \Model,\emptyset\not\models\psi$. Constant $1$ holds on all $T$ (including $\emptyset$), while constant $0$ fails on all $T$ (or if represented by an atom $p_\emptyset$ false on all worlds, $p_\emptyset$ is DC and holds on $\emptyset$, which still fits `DC1` below).

**Lemma 1.1 (Four-Type Dichotomy).** Every $\{\lNeg, 0, 1, \Box, \lDep, \otimes\}$-formula $\psi$ has one of four computable types in $O(|\psi|)$ time, preserving exact semantic equivalence across all $(\Model, T)$:
- **`T0`:** $\psi \equiv 0$ (identically false on all $T$).
- **`T1`:** $\psi \equiv 1$ (identically true on all $T$).
- **`DC1`:** $\psi$ is DC and $\Model, \emptyset \models \psi$ holds universally.
- **`UC0`:** $\psi$ is UC and $\Model, \emptyset \not\models \psi$ holds universally.

*Proof.* By structural induction on $\psi$:
- Base cases: $0$ is `T0`; $1$ is `T1`; $p$, $\overline{p}$, and $\lDep[\vec{p},q]$ are `DC1`.
- Negation $\lNeg\chi$: swaps `T0` $\leftrightarrow$ `T1` and `DC1` $\leftrightarrow$ `UC0` (since the complement of a DC predicate is UC and vice versa, flipping truth on $\emptyset$).
- Box $\Box\chi$: since $T' \subseteq T \implies R(T') \subseteq R(T)$ and $R(\emptyset) = \emptyset$, $\Box$ preserves `T0`, `T1`, `DC1`, and `UC0`.
- Splitjunction $\psi_1 \otimes \psi_2$:
  - If either is `T0`, $\psi_1 \otimes \psi_2 \equiv 0$ (`T0`).
  - If $\psi_1$ is `T1` and $\psi_2$ is `T1` or `DC1`, then taking $T_1 = T$ (valid since $\Model, T \models 1$) and $T_2 = \emptyset$ (valid since $\Model,\emptyset\models\psi_2$) yields $\psi_1 \otimes \psi_2 \equiv 1$ (`T1`; symmetrically if $\psi_2$ is `T1` and $\psi_1$ is `T1` or `DC1`).
  - If $\psi_1$ is `T1` and $\psi_2$ is `UC0`, then $T_1 = \emptyset, T_2 = T$ shows $T \models \psi_2 \implies T \models \psi_1 \otimes \psi_2$, while $T_2 \subseteq T$ and upwards closure show the converse; hence $\psi_1 \otimes \psi_2 \equiv \psi_2$ (`UC0`; symmetrically if $\psi_2$ is `T1` and $\psi_1$ is `UC0`).
  - (`DC1` $\otimes$ `DC1`): If $T = T_1 \cup T_2$ witnesses $\psi_1 \otimes \psi_2$, any $T' \subseteq T$ splits as $(T' \cap T_1) \cup (T' \cap T_2)$, so $\psi_1 \otimes \psi_2$ is DC and true on $\emptyset$ (`DC1`).
  - (`UC0` $\otimes$ `UC0`): If $T = T_1 \cup T_2$ with $T_1 \models \psi_1, T_2 \models \psi_2$, upwards closure gives $T \models \psi_1$ and $T \models \psi_2$; conversely if $T \models \psi_1$ and $T \models \psi_2$, $T_1 = T_2 = T$ witnesses $\psi_1 \otimes \psi_2$. Hence $\psi_1 \otimes \psi_2 \equiv \psi_1 \sqcap \psi_2$, which is UC and false on $\emptyset$ (`UC0`).
  - (`DC1` $\otimes$ `UC0`, and symmetric `UC0` $\otimes$ `DC1`): Let $\psi_1$ be `DC1` and $\psi_2$ be `UC0`. If $T \models \psi_2$, taking $T_1 = \emptyset$ (valid since $\Model,\emptyset\models\psi_1$) and $T_2 = T$ yields $T \models \psi_1 \otimes \psi_2$. Conversely if $T = T_1 \cup T_2$ with $T_2 \models \psi_2$, upwards closure of $\psi_2$ yields $T \models \psi_2$. Thus $\psi_1 \otimes \psi_2 \equiv \psi_2$ (`UC0`). $\square$

### 1.2 Membership in $\mathbf{P}^{\mathbf{NP}[1]}$
Define a nondeterministic polynomial-time procedure $\mathrm{CheckDC}(\Model, T, \psi)$ for any formula $\psi$ of type `DC1`:
- $\psi = 1$, $p$, $\overline{p}$, or $\lDep[\vec{p},q]$: verify directly on $T$ in deterministic polynomial time.
- $\psi = \Box\psi'$: deterministically replace $T$ by $R(T)$ and recurse on $\mathrm{CheckDC}(\Model, R(T), \psi')$.
- $\psi = \psi_1 \otimes \psi_2$: since $\psi$ has type `DC1`, Lemma 1.1 guarantees both $\psi_1$ and $\psi_2$ have type `DC1`. Existentially guess $T_1, T_2 \subseteq T$ with $T_1 \cup T_2 = T$ and accept iff $\mathrm{CheckDC}(\Model, T_1, \psi_1) \land \mathrm{CheckDC}(\Model, T_2, \psi_2)$.
- $\psi = \lNeg\chi$: since $\psi$ is `DC1`, $\chi$ has type `UC0`. Consider the syntactic head of $\chi$:
  - $\chi = \lNeg\psi'$: $\psi'$ is `DC1`, recurse on $\mathrm{CheckDC}(\Model, T, \psi')$.
  - $\chi = \Box\chi'$: $\chi'$ is `UC0`, recurse on $\mathrm{CheckDC}(\Model, R(T), \lNeg\chi')$ (using $\lNeg\Box\chi' \equiv \Box\lNeg\chi'$).
  - $\chi = \chi_1 \otimes \chi_2$:
    - If $\chi_1 \in \{\mathtt{T1}, \mathtt{DC1}\}$ (so $\chi_2$ is `UC0`), $\chi \equiv \chi_2$, recurse on $\mathrm{CheckDC}(\Model, T, \lNeg\chi_2)$ (symmetrically if $\chi_2 \in \{\mathtt{T1}, \mathtt{DC1}\}$).
    - If both $\chi_1, \chi_2$ are `UC0`, then $\chi \equiv \chi_1 \sqcap \chi_2$, so $\lNeg\chi \equiv (\lNeg\chi_1) \sqcup (\lNeg\chi_2)$. Existentially guess $b \in \{1, 2\}$ and recurse on $\mathrm{CheckDC}(\Model, T, \lNeg\chi_b)$.

Every recursive step descends strictly along the parse tree of $\phi$, so $\mathrm{CheckDC}(\Model, T, \psi)$ runs in $\NPTIME$. At the top level: if $\phi$ is `T0` reject in $\PTIME$; if `T1` accept in $\PTIME$; if `DC1` make a single query $\mathrm{CheckDC}(\Model, T, \phi)$ to an $\NPTIME$ oracle; if `UC0` make a single query $\mathrm{CheckDC}(\Model, T, \lNeg\phi)$ and output its complement. Hence $\MDLMC(\CloneN, \{\Box, \lDep, \otimes\}) \in \mathbf{P}^{\mathbf{NP}[1]}$.

### 1.3 Hardness for $\mathbf{P}^{\mathbf{NP}[1]}$
We invoke the Ebbing–Lohmann (`eblo12`, `arXiv:1104.1034v2` Theorem `box-vee-np-complete`) polynomial-time reduction $g$ from $\ThreeSAT$ to $\MDLMC(\emptyset, \{\Box, \lDep, \otimes\})$: given a 3-CNF $\varphi = \bigwedge_{i=1}^m C_i$ over $x_1,\dots,x_n$ (dropping tautological clauses containing both $x_j, \overline{x}_j$), define $W = \{s_i : 1\le i\le m\} \cup \{r_i^j, \overline{r}_i^j : 1\le i\le m,\, 1\le j\le n\}$ where each $s_i$-chain branches to $\{r_i^j, \overline{r}_i^j\}$ iff $x_j$ does not appear in $C_i$ (forcing single successor $r_i^j$ when $x_j$ appears in $C_i$, labeled $p_j$ iff positive, and labeling $p_j \in \pi(r_i^j) \setminus \pi(\overline{r}_i^j)$ when $x_j$ does not appear in $C_i$, cf. `mdl-mc.tex L835–837`), with $T = \{s_1,\dots,s_m\}$ and $\psi_\varphi = \bigotimes_{j=1}^n \Box^j \lDep[p_j]$. Any satisfying assignment $\theta$ splits $T = \bigcup_j T_j$ by putting $s_i \in T_j$ when $\theta$ satisfies $C_i$ via $x_j$; conversely any witness $T = \bigcup_j T_j$ induces a well-defined satisfying valuation $\theta(x_j)$ (`1` iff $T_j \models \Box^j p_j$).

Now let $A \in \mathbf{P}^{\mathbf{NP}[1]}$ be decided by a polynomial-time TM querying an $\NPTIME$-complete $\ThreeSAT$ oracle once (`mdlpost.tex` L476–573). On input $x$, simulate the polynomial pre-computation to produce the oracle query $\varphi$ and determine which of the four post-query modes occurs:
1. Accept iff $\varphi \in \ThreeSAT$ $\mapsto (\Model_\varphi, T_\varphi, \psi_\varphi)$;
2. Accept iff $\varphi \notin \ThreeSAT$ $\mapsto (\Model_\varphi, T_\varphi, \lNeg\psi_\varphi)$;
3. Always accept $\mapsto (\Model_0, \{w_0\}, 1)$ (or everywhere-true atom $p_W$);
4. Always reject $\mapsto (\Model_0, \{w_0\}, \lNeg 1)$ (or $\lNeg p_W$).

All four outputs lie in $\MDL(\CloneN, \{\Box, \lDep, \otimes\})$ (even with arity-0 $\lDep$ only), establishing $\mathbf{P}^{\mathbf{NP}[1]}$-completeness. $\blacksquare$

---

## Theorem 2: $\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$ is $\mathbf{PSPACE}$-complete

### 2.1 Membership in $\mathbf{PSPACE}$
By `mdlpost.tex` Algorithm `alg:pspace` (`L744–812`) extended with splitjunction: recursively evaluating $\Model, T \models \psi$ maintains only the current team $T \subseteq W$ (`|W|` bits) per call frame of depth $\le |\psi|$. At $\psi = \psi_1 \otimes \psi_2$, loop deterministically over all $T_1 \subseteq T$ (and for each, over $T_2 = (T \setminus T_1) \cup S'$ with $S' \subseteq T_1$); at $f(\psi_1,\dots,\psi_k)$ evaluate $\langle\psi_i\rangle_T^\Model$ sequentially and apply $f \in B$. Total space is $O(|\psi| \cdot |W|)$, placing $\MDLMC(B, \{\Box,\lDep,\otimes\}) \in \mathbf{PSPACE}$ for every finite Boolean basis $B$.

### 2.2 Hardness for $\mathbf{PSPACE}$ Across All 5 Affine Clones ($[B \cup \{0,1\}] = \CloneL$) via $O(n+m)$-Size $\QBF$ Reduction
In Post's lattice, there are five affine clones $C$ satisfying $[C \cup \{0, 1\}] = \CloneL$: non-1-preserving $\CloneL = [\{\oplus, 0, 1\}]$, $\CloneL_0 = [\{\oplus\}]$, $\CloneL_3 = [\{x \oplus y \oplus z \oplus 1\}]$; and 1-preserving $\CloneL_1 = [\{\leftrightarrow\}]$, $\CloneL_2 = [\{x \oplus y \oplus z\}]$. We handle both cases explicitly.

#### Case 1: $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$ ($B \not\subseteq \CloneL_1$, non-1-preserving)
Pick any $h(x_1,\dots,x_r) \in B$ with $h(1,\dots,1) = 0$; then $\mathbf{1} := p_W$ and $\mathbf{0} := h(p_W, \dots, p_W)$ synthesize exact classical $1$ and $0$ on **all** teams including $\emptyset$. Plugging $\mathbf{0}, \mathbf{1}$ into any essentially $\ge 2$-ary affine $f \in B$ yields single-occurrence formulas for $\oplus$ and $\lNeg\chi \equiv \chi \oplus \mathbf{1}$ valid on all teams including $\emptyset$.

**Lemma 2.1 (Algebraic Conjunction Identities in $\CloneL$).** For all teams $T$:
1. For any DC formula $D$ and UC formula $U$:
   $$D \sqcap U \;\equiv\; U \;\oplus\; \big(U \otimes (D \oplus \mathbf{1})\big).$$
   *Proof:* Since $D$ is DC, $D \oplus \mathbf{1} \equiv \lNeg D$ is UC. As both $U$ and $\lNeg D$ are UC, $U \otimes (\lNeg D) \equiv U \sqcap (\lNeg D)$ by Lemma 1.1. Then $U \oplus (U \sqcap \lNeg D) = U \sqcap (1 \oplus \lNeg D) = U \sqcap D$.
2. For any two DC formulas $D_1, D_2$:
   $$D_1 \sqcap D_2 \;\equiv\; \big(\mathbf{1} \oplus ((D_1 \oplus \mathbf{1}) \otimes (D_2 \oplus \mathbf{1}))\big) \;\oplus\; D_1 \;\oplus\; D_2.$$
   *Proof:* Again $(D_1 \oplus \mathbf{1}) \otimes (D_2 \oplus \mathbf{1}) \equiv (\lNeg D_1) \sqcap (\lNeg D_2)$, so $\mathbf{1} \oplus \dots \equiv D_1 \sqcup D_2$, and $(a \lor b) \oplus a \oplus b \equiv a \land b$. $\square$

**Reduction from $\QBF$ (Case 1):** Given a quantified 3-CNF $\Phi = Q_1 x_1\, Q_2 x_2 \dots Q_n x_n \bigwedge_{j=1}^m C_j$ ($Q_k \in \{\exists, \forall\}$), let $E = \{k : Q_k = \exists\}$ and $A = \{k : Q_k = \forall\}$. Construct $\Model = (W, R, \pi)$ as follows:
- **Literal worlds:** $L = \{x_k, \overline{x}_k : 1 \le k \le n\}$ ($2n$ worlds), with starting team $T_{\mathrm{init}} := L$.
- **Auxiliary $\Box$-selection worlds:** for each $1 \le k \le n$, add 4 sink worlds $\{a_k, b_k, d_{k,0}, d_{k,1}\}$:
  - $R(x_k)$ includes $a_k$; $R(\overline{x}_k)$ includes $b_k$; and for every $w \in L \setminus \{x_k, \overline{x}_k\}$, $R(w)$ includes both $d_{k,0}$ and $d_{k,1}$.
  - Label $u_k$ on $\{a_k, b_k, d_{k,0}, d_{k,1}\}$ (and nowhere else), and label $p_k$ on $\{a_k, d_{k,1}\}$.
  - **Claim A:** For any $S \subseteq L$, $\Model, S \models \Box\lDep[u_k, p_k] \iff S \in \{\emptyset, \{x_k\}, \{\overline{x}_k\}\}$.
    *Proof:* If $S$ contains any $w \in L \setminus \{x_k, \overline{x}_k\}$, $R(S)$ contains $d_{k,0}, d_{k,1}$ (same $u_k=1$, different $p_k$), failing $\lDep[u_k, p_k]$. If $S = \{x_k, \overline{x}_k\}$, $R(S)$ contains $a_k, b_k$ (same $u_k=1$, different $p_k$), failing $\lDep[u_k, p_k]$. Otherwise $R(S)$ contains at most one of $\{a_k, b_k\}$ and no $d_{k,\cdot}$ (other $d_{j,\cdot}$ have $u_k=0, p_k=0$), satisfying $\lDep[u_k, p_k]$.
- **Leaf labels:**
  - Label $v_k$ on $\{x_k, \overline{x}_k\}$ for each $1 \le k \le n$.
  - Label $q_E$ on $\{x_k : k \in E\}$ and $q_A$ on $\{x_k : k \in A\}$.
  - For each clause $C_j$ ($1 \le j \le m$), label $\mathrm{not\_C}_j$ on every $w \in L$ that is *not* a literal of $C_j$.
  - Label $\mathbf{1} := p_W$ on all of $W$.

Define the leaf formula $\mathrm{Leaf}$ of size $O(n + m)$:
- $D_{\mathrm{noE}} := \lDep[\{v_k : k \in E\}, q_E]$ (`DC1`, holds on $S \subseteq L$ iff no $k \in E$ has $\{x_k, \overline{x}_k\} \subseteq S$; note $A$-worlds all have $v_k=0, q_E=0$ for $k \in E$).
- $D_{\mathrm{noA}} := \lDep[\{v_k : k \in A\}, q_A]$ (`DC1`, holds on $S \subseteq L$ iff no $k \in A$ has $\{x_k, \overline{x}_k\} \subseteq S$).
- $U_{\mathrm{cl}} := \bigotimes_{j=1}^m (\mathbf{1} \oplus \mathrm{not\_C}_j)$ (`UC0`, equivalent to $\sqcap_{j=1}^m (\mathbf{1} \oplus \mathrm{not\_C}_j)$ by Lemma 1.1, holding iff every clause $C_j$ has at least one literal in $S$).
- Set $D_{\neg\mathrm{cl}} := \mathbf{1} \oplus U_{\mathrm{cl}}$ (`DC1`), $D_{\mathrm{bothBad}} := D_{\mathrm{noA}} \sqcap D_{\neg\mathrm{cl}}$ (`DC1`, via Lemma 2.1(2) with $O(1)$ formula duplication of size $O(n+m)$), $U_{\mathrm{win}} := \mathbf{1} \oplus D_{\mathrm{bothBad}}$ (`UC0`, holding iff $\neg D_{\mathrm{noA}} \lor U_{\mathrm{cl}}$), and finally $\mathrm{Leaf} := D_{\mathrm{noE}} \sqcap U_{\mathrm{win}}$ (via Lemma 2.1(1)).

Define the quantifier prefix iteratively from $k = n$ down to $1$ with $G_n := \mathrm{Leaf}$ (size $O(n+m)$ total):
$$G_{k-1} := \begin{cases} (\Box\lDep[u_k, p_k]) \otimes G_k & \text{if } Q_k = \exists, \\ \mathbf{1} \oplus \big((\Box\lDep[u_k, p_k]) \otimes (\mathbf{1} \oplus G_k)\big) & \text{if } Q_k = \forall. \end{cases}$$

**Correctness Proof (Case 1, $\Phi$ true $\iff \Model, L \models G_0$):**
By backward induction on $k = n, n-1, \dots, 0$, let $T_k \subseteq L$ be any team reached after $k$ steps such that $\{x_i, \overline{x}_i\} \subseteq T_k$ for all $i > k$, and $T_k \cap \{x_i, \overline{x}_i\} \neq \emptyset$ for all $i \le k$. At step $k$, Claim A forces every witness split $A_k \cup T'_{k} = T_{k-1}$ satisfying $A_k \models \Box\lDep[u_k, p_k]$ to satisfy $A_k \in \{\emptyset, \{x_k\}, \{\overline{x}_k\}\}$, hence preserving $\{x_i, \overline{x}_i\} \subseteq T'_k$ for all $i > k$, guaranteeing $T'_k \cap \{x_k, \overline{x}_k\} \neq \emptyset$, and preserving $T'_k \cap \{x_i, \overline{x}_i\} = T_{k-1} \cap \{x_i, \overline{x}_i\}$ for all $i < k$. A clean move at step $k$ picks $A_k = \{\overline{x}_k\}$ ($x_k = 1$) or $\{x_k\}$ ($x_k = 0$) with $T'_k = T_{k-1} \setminus A_k$; an empty/overlap move leaves $\{x_k, \overline{x}_k\} \subseteq T'_k$ (`cheating` on $x_k$), and at the leaf $T_n = S \subseteq L$ monotonically $x_k$ was cheated iff $\{x_k, \overline{x}_k\} \subseteq S$.
- **If $\Phi$ is true:** Player $\exists$ plays clean Skolem moves (`bad_E = 0`, $D_{\mathrm{noE}}(S) = 1$). Against any $\forall$-moves, either $\forall$ cheated on some $k \in A$ ($D_{\mathrm{noA}}(S) = 0 \implies U_{\mathrm{win}}(S) = 1$) or $\forall$ played cleanly and $S$ encodes a satisfying assignment ($U_{\mathrm{cl}}(S) = 1 \implies U_{\mathrm{win}}(S) = 1$), so $\Model, S \models \mathrm{Leaf}$.
- **If $\Phi$ is false:** Player $\forall$ plays clean counter-strategy moves (`bad_A = 0`, $D_{\mathrm{noA}}(S) = 1$). Against any $\exists$-moves, either $\exists$ cheated on some $k \in E$ ($D_{\mathrm{noE}}(S) = 0 \implies \Model, S \not\models \mathrm{Leaf}$) or $\exists$ played cleanly and $S$ falsifies some clause ($U_{\mathrm{cl}}(S) = 0 \implies U_{\mathrm{win}}(S) = 0 \implies \Model, S \not\models \mathrm{Leaf}$).

#### Case 2: $[B] \in \{\CloneL_1, \CloneL_2\}$ ($B \subseteq \CloneL_1$, $1$-preserving without classical $0$)
Here every $f \in B$ satisfies $f(1,\dots,1) = 1$, so every $(B, \{\Box, \lDep, \otimes\})$-formula holds on $\emptyset$. Plugging $\mathbf{1} := p_W$ and $p_\emptyset$ (`0` on every non-empty team, `1` on $\emptyset$) into any essentially $\ge 2$-ary affine $f \in B$ yields single-occurrence formulas $\oplus_0$ and $\lNeg_0\chi \equiv \chi \oplus_0 \mathbf{1}$ (e.g. $\lNeg_0\chi := \chi \leftrightarrow p_\emptyset$ in $\CloneL_1$, or $\chi \oplus p_\emptyset \oplus p_W$ in $\CloneL_2$) that agree with $\oplus$ and $\lNeg$ on **all non-empty teams $S \neq \emptyset$** (and evaluate to `1` on $\emptyset$). For any non-empty $S \neq \emptyset$, any DC formulas $D, D_1, D_2$ (`1` on $\emptyset$), and any formula $U$ that is UC on non-empty teams (`1` on $\emptyset$):
- Every split $S = T_1 \cup T_2$ has $T_1 \neq \emptyset$ or $T_2 \neq \emptyset$, so $(\lNeg_0 D_1) \otimes (\lNeg_0 D_2) \equiv (\lNeg_0 D_1) \sqcup (\lNeg_0 D_2)$ on non-empty $S$ (taking $T_1 = \emptyset, T_2 = S$ and symmetrically), giving $D_1 \sqcap D_2 \equiv \lNeg_0((\lNeg_0 D_1) \otimes (\lNeg_0 D_2))$ on non-empty $S$;
- Taking $T_1 = \emptyset, T_2 = S$ (since $D(\emptyset) = 1$) and $T_1 = S, T_2 = \emptyset$ (since $U(\emptyset) = 1$) gives $D \otimes U \equiv D \sqcup U$ on non-empty $S$, hence $D \sqcap U \equiv (D \otimes U) \oplus_0 D \oplus_0 U$ on non-empty $S$.

**Trailing-$\forall$-Clause-Selector $\QBF$ Reduction (Case 2):** Assume w.l.o.g. $n, m \ge 1$ (padding a tautological clause $(x_1 \lor \overline{x}_1)$ or dummy quantifier if $0$). Extend Case 1's $\Model$ by adding clause worlds $C = \{c_1,\dots,c_m\}$ to $T_{\mathrm{init}} := L \cup C$:
- Add $R(c_j) \supseteq \{d_{k,0}, d_{k,1}\}$ for all $1 \le k \le n$ and $1 \le j \le m$, so no $c_j$ can enter any variable split $A_k \models \Box\lDep[u_k, p_k]$; hence variable steps $G_0 \dots G_{n-1}$ keep $C \subseteq T_n$ and $|T_n \cap L| \ge n \ge 1$.
- Add clause-selector sink worlds $\{d_{C,0}, d_{C,1}\}$ with $R(w) \supseteq \{d_{C,0}, d_{C,1}\}$ for all $w \in L$ (and $R(c_j) \cap \{d_{C,0}, d_{C,1}\} = \emptyset$), labeled $u_C$ on $\{d_{C,0}, d_{C,1}\}$ and $p_C$ on $\{d_{C,1}\}$; thus for $S \subseteq L \cup C$, $\Model, S \models \Box\lDep[u_C, p_C] \iff S \subseteq C$.
- Add clause-hit sink worlds $\{w_{j,0}, w_{j,1}\}$ ($1 \le j \le m$) with $R(c_j) \ni w_{j,0}$ ($\pi(w_{j,0}) = \{\mathrm{tag}_j\}$) and $R(\ell) \ni w_{j,1}$ ($\pi(w_{j,1}) = \{\mathrm{tag}_j, \mathrm{hit}\}$) for every literal $\ell \in C_j$ (and no $u_k, p_k, u_C, p_C$ labels; symmetrically existing $d$-worlds carry no $\mathrm{tag}_j, \mathrm{hit}$). Then $D_{\mathrm{fail}} := \Box\lDep[\mathrm{tag}_1,\dots,\mathrm{tag}_m,\mathrm{hit}]$ (`DC`) holds on $S \subseteq L \cup C$ iff no $c_j \in S \cap C$ is satisfied by $S \cap L$.
- Label positive atom $\mathrm{is\_L}$ on $L$ only; then $U_{\mathrm{hasC}} := \lNeg_0(\mathrm{is\_L})$ is `UC-on-nonempty` and holds on non-empty $S \subseteq L \cup C$ iff $S \cap C \neq \emptyset$. Keep $v_k, q_E, q_A$ off $C$, so $D_{\mathrm{noE}}, D_{\mathrm{noA}}$ depend only on $S \cap L$.

Set $D_{\mathrm{bad}} := D_{\mathrm{noA}} \sqcap D_{\mathrm{fail}}$ (`DC`), $D^* := D_{\mathrm{noE}} \sqcap D_{\mathrm{bad}}$ (`DC`), $\mathrm{Leaf} := D_{\mathrm{noE}} \oplus_0 (D^* \sqcap U_{\mathrm{hasC}}) \equiv D_{\mathrm{noE}} \sqcap \lNeg_0(D_{\mathrm{noA}} \sqcap D_{\mathrm{fail}} \sqcap U_{\mathrm{hasC}})$ on non-empty $S$, prepend the trailing universal step $G_n := \lNeg_0((\Box\lDep[u_C, p_C]) \otimes \lNeg_0\mathrm{Leaf})$, and define $G_{k-1}$ for $k = n, \dots, 1$ as in Case 1 using $\oplus_0, \lNeg_0$. Since $T_n = S_L \cup C$ has $|S_L| \ge n \ge 1$ and $A_C \subseteq C$, every split $S = T_n \setminus A_C$ in $G_n$ satisfies $S \cap L = S_L \neq \emptyset$ (guaranteeing $S \neq \emptyset$ at every $\mathrm{Leaf}$ evaluation, as well as every variable step $T_k \neq \emptyset$). If $\Phi$ is true and $\exists$ plays cleanly (`no_bad_E`), then for any $S \cap C = \emptyset$ we have $U_{\mathrm{hasC}}(S)=0 \implies \mathrm{Leaf}(S)=D_{\mathrm{noE}}(S)=1$, while for $S \cap C \neq \emptyset$ either $\forall$ cheated (`D_noA=0`) or every $c_j \in S \cap C$ is satisfied (`D_fail=0`), giving $\mathrm{Leaf}(S)=1$. Conversely if $\Phi$ is false and $\forall$ plays cleanly on $A$, whenever $\exists$ avoids cheating on $E$, $S_L$ falsifies some clause $C_{j^*}$, so $\forall$'s move $A_C = C \setminus \{c_{j^*}\}$ yields $S \cap C = \{c_{j^*}\} \neq \emptyset$ (`U_hasC=1`, `D_noA=1`, `D_fail=1`), falsifying $\mathrm{Leaf}(S)$ (`Suite 2b`).

Hence across all five affine clones $[B \cup \{0, 1\}] = \CloneL$, $\Phi$ is true iff $\Model, T_{\mathrm{init}} \models G_0$, proving $\mathbf{PSPACE}$-completeness of $\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$. $\blacksquare$

---

## Theorem 3: Lower & Upper Bounds for $\MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\})$ ($\mathbf{\Theta}_2^p$-hardness $\subseteq \mathbf{PSPACE}$)

Whereas adding $\otimes$ to $(\CloneN, \{\Box, \lDep\})$ stays $\mathbf{P}^{\mathbf{NP}[1]}$-complete (`Theorem 1`), adding $\otimes$ to $(\CloneN, \{\Diamond, \lDep\})$ jumps strictly above $\mathbf{P}^{\mathbf{NP}[1]}$ (unless $\mathbf{P}^{\mathbf{NP}[1]} = \mathbf{\Theta}_2^p$) and breaks DC/UC monotonicity:
1. **Non-(co)convexity witness:** On the 3-world structure $W = \{0, 1, 2\}$ with $R(0)=\{0\}$, $R(1)=\{2\}$, $R(2)=\emptyset$, and an everywhere-false atom $p_\emptyset$ ($\pi(w) = \emptyset$ for all $w \in W$, so $\Model, T \models \lNeg p_\emptyset \iff T \neq \emptyset$), the $\MDL(\CloneN, \{\Diamond, \lDep, \otimes\})$ formula $\big(\lNeg\Diamond(\lNeg p_\emptyset)\big) \otimes \big(\Diamond\Diamond(\lNeg p_\emptyset)\big)$ evaluates to `(False, True, False, True)` along the 4-element chain $\emptyset \subset \{0\} \subset \{0,1\} \subset \{0,1,2\}$ (exhibiting both non-convexity `(True, False, True)` and non-co-convexity `(False, True, False)`; `Suite 4`).
2. **$\mathbf{\Theta}_2^p$-hardness ($\mathbf{P}^{\mathbf{NP}[O(\log n)]}$-hardness) via Disjoint Submodel `AND`/`NOT`:** By Buss–Hay (1991) / Wagner (1990), $\mathbf{\Theta}_2^p$ reduces in polynomial time to evaluating an arbitrary polynomial-size Boolean formula $F(\varphi_1, \dots, \varphi_r)$ over $\{\lNeg, \land\}$ whose leaves are $\ThreeSAT$ instances $\varphi_\ell$ (padded w.l.o.g. with a tautological clause $(x_1 \lor \overline{x}_1)$ so each leaf has $m_\ell \ge 1$ clauses and $T_\ell \neq \emptyset$). We compile $F$ inductively into a single $\MDL(\CloneN, \{\Diamond, \lDep, \otimes\})$ instance $(\Model_F, T_F, \psi_F)$ of size $|W_F| = O(|F| \cdot \sum_\ell |\varphi_\ell|)$ and $|\psi_F| = O(|F|^2 + \sum_\ell |\varphi_\ell|)$ using the weak box shorthand $\boxdot\alpha := \lNeg\Diamond\lNeg\alpha$ (`mdlpost.tex L176`; note $\boxdot\alpha \not\equiv \Box\alpha$ on non-DC formulas, so Theorem 3 never invokes $\Box = \lAll$):
   - **Leaf $\varphi_\ell$ ($m_\ell \ge 1$):** Encode $\varphi_\ell \in \ThreeSAT$ as in `mdlpost.tex` Theorem `\ref{N}` (`L545–566`) with one deterministic pre-hop $c_i \to c'_i \to \{s_j, \overline{s}_j\}$ (`\psi_\ell := \Diamond\Diamond\lDep[p_1,\dots,p_{v_\ell}, q]`, height $h_\ell = 2$).
   - **Negation $\lNeg A$:** Keep $(\Model_A, T_A)$ unchanged and wrap $\lNeg\psi_A$ (height unchanged).
   - **Conjunction $A \land B$:** Let $h = h_A$. On component $\Model_A$, prepend 2 deterministic edges to each root of $T_A$ (so $\boxdot\Diamond\psi_A = \lNeg\Diamond\lNeg\Diamond\psi_A$ on $T_A$ equals $\psi_A$ on the original roots, and every path from $T_A$ has length $\le h + 2$, dying by depth $h+3$). On component $\Model_B$, replace each root $r \in T_B$ by a root $\hat{r}$ with a dead-end trap edge $(\hat{r}, \mathrm{trap}_r)$ ($R(\mathrm{trap}_r) = \emptyset$) and a live chain of length $h+3$ leading to $r$. Set:
     $$\psi_{A \land B} := \big(\boxdot(\Diamond\psi_A)\big) \;\otimes\; \big(\Diamond^{h+3} \psi_B\big) = \big(\lNeg\Diamond\lNeg\Diamond\psi_A\big) \;\otimes\; \big(\Diamond^{h+3} \psi_B\big).$$
     For any split $T_1 \cup T_2 = T_A \sqcup T_B$: since every $w \in T_A$ dies by depth $h+2$, no $w \in T_A$ can enter $T_2$ (which requires survival across $\Diamond^{h+3}$), forcing $T_A \subseteq T_1$. Conversely, if any $\hat{r} \in T_B$ enters $T_1$, picking $T' \in R\langle T_1 \rangle$ containing $\mathrm{trap}_r$ (along with valid successors of $T_1 \cap T_A$) yields $\mathrm{trap}_r \in T'$ with $R(\mathrm{trap}_r) = \emptyset$, so $R\langle T'\rangle = \emptyset$ and $\Model_{A\land B}, T' \not\models \Diamond\psi_A$ unconditionally regardless of the polarity of $\psi_A$; hence $\Model_{A\land B}, T_1 \not\models \lNeg\Diamond\lNeg(\Diamond\psi_A)$. Thus $T_1 = T_A$ and $T_2 = T_B$ are uniquely forced, so $\Model_{A\land B}, T_A \sqcup T_B \models \psi_{A\land B} \iff (\Model_A, T_A \models \psi_A) \land (\Model_B, T_B \models \psi_B)$ (with height $h_{A\land B} = \max(h_A + 2,\, h_B + h_A + 3) = h_A + h_B + 3$). By induction on the binary formula tree $F$ with $L(F)$ leaves and $h_\ell = 2$, $h_F = 5L(F) - 3 = O(|F|)$, giving $|\psi_F| = O(|F|^2 + \sum_\ell |\varphi_\ell|)$. Moreover, for every fixed leaf $\ell$, the left subtrees $A_v$ over all ancestor `AND` nodes $v$ with $\ell \in B_v$ are pairwise disjoint, so $\sum_{v : \ell \in B_v} (h_{A_v} + 4) = O(|F|)$ even on arbitrarily unbalanced trees, bounding total model size $|W_F| = O(|F| \cdot \sum_\ell |\varphi_\ell|)$.

3. **Open Gap:** Closing $\mathbf{\Theta}_2^p \subseteq \MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\}) \subseteq \mathbf{PSPACE}$ remains open (`Suite 3–4` confirm exactness of the composition gadget and non-convex separation). $\blacksquare$
