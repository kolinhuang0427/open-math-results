# Formula Tractability vs. Circuit Intractability for Unimodal $\mathbf{S5}$ Affine Modal Logic

## 1. Preliminaries & Affine-Hull Invariance Lemma (`0804.2729`, `L207–258`)

In unimodal $\mathbf{S5}$ ($k = 1$), a model $(M, w_0)$ with $M = (W, R, \xi)$ has an equivalence relation $R \subseteq W \times W$. Since formulas and circuits in $\multform{M}{1}{B}$ / $\multcirc{M}{1}{B}$ ($M \subseteq \{\Box, \Diamond\}$) only access worlds inside the equivalence class $R(w_0)$, we restrict w.l.o.g. to a single complete graph $R = W \times W$ over a finite/arbitrary nonempty world set $W \ni w_0$. Over $n$ propositions $x_1, \dots, x_n$, let $u(w) := (\xi(w, x_1), \dots, \xi(w, x_n)) \in \mathbb{F}_2^n$, let $u_0 := u(w_0)$, and let $S := \{u(w) : w \in W\} \subseteq \mathbb{F}_2^n$ ($u_0 \in S$).

**Lemma 1 (Affine-Hull Invariance Lemma).** *For any nonempty $\mathbf{S5}_1$-model $(W, W \times W, \xi, w_0)$ with induced set $S \subseteq \mathbb{F}_2^n$ and $u_0 \in S$, define the linear subspace*
$$W_S := \big(\mathrm{span}_{\mathbb{F}_2}\{u \oplus u_0 : u \in S\}\big)^\perp \subseteq \mathbb{F}_2^n.$$
*Then for every affine form $\ell(x) = a \cdot x \oplus b$ ($a \in \mathbb{F}_2^n, b \in \mathbb{F}_2$):*
1. *$\ell(x)$ is constant on $S$ (equivalently $\Diamond\ell \oplus \Diamond(1 \oplus \ell) = 1$, or $\Box\ell \oplus \Box(1 \oplus \ell) = 1$) if and only if $a \in W_S$;*
2. *$\Diamond\ell = 1 \iff (a \notin W_S) \lor (a \cdot u_0 \oplus b = 1)$, and $\Box\ell = 1 \iff (a \in W_S) \land (a \cdot u_0 \oplus b = 1)$.*

*Consequently, $(W, W \times W, \xi, w_0)$ satisfies the exact same formulas and circuits in $\multform{\{\Box,\Diamond\}}{1}{\cL}$ / $\multcirc{\{\Box,\Diamond\}}{1}{\cL}$ as the canonical affine-subspace model $V := u_0 + W_S^\perp$ (`Suite 1` in `verify.py`). Conversely, every pair $(u_0, W) \in \mathbb{F}_2^n \times \mathrm{Sub}(\mathbb{F}_2^n)$ is realized by a finite $\mathbf{S5}_1$-model of size at most $n + 1$: take worlds $\{u_0\} \cup \{u_0 \oplus d_1, \dots, u_0 \oplus d_r\}$ where $\{d_1, \dots, d_r\}$ is a basis of $W^\perp$ ($r \le n$).*

**Proof.** $\ell(u) = \ell(u_0) \oplus a \cdot (u \oplus u_0)$ is constant over $u \in S$ iff $a \cdot (u \oplus u_0) = 0$ for all $u \in S$, iff $a \perp \mathrm{span}_{\mathbb{F}_2}\{u \oplus u_0 : u \in S\}$, i.e. $a \in W_S$. If $a \notin W_S$, there exists $u \in S$ with $a \cdot (u \oplus u_0) = 1$, so $\ell$ takes both $0$ and $1$ on $S$, making $\Diamond\ell = 1$ and $\Box\ell = 0$. If $a \in W_S$, then $\ell(u) = a \cdot u_0 \oplus b$ for all $u \in S$, giving $\Diamond\ell = \Box\ell = a \cdot u_0 \oplus b$. For the converse, $\mathrm{span}_{\mathbb{F}_2}\{d_1, \dots, d_r\} = W^\perp$ so $(W^\perp)^\perp = W$. $\square$

---

## 2. Theorem 1: $\formsat{\Sfive}{M}{1}{B} \in \mathbf{P}$ for All $M \neq \emptyset$ and All Finite $B \subseteq \cL$

**Theorem 1.** *For every non-empty $M \subseteq \{\Box, \Diamond\}$ and every finite set of Boolean functions $B$ with $[B] \subseteq \cL$ (including both open clones $[B] = \cL$ and $[B] = \cL_0$, as well as $\cL_1, \cL_2, \cL_3$), $\formsat{\Sfive}{M}{1}{B}$ is decidable in deterministic polynomial time ($O(|\varphi|^2 \cdot n^2)$ bit operations / $O(|\varphi|^2 \cdot n^3)$ elementary RREF operations).*

**Proof.** Let $\varphi \in \multform{M}{1}{B}$ be a modal $B$-formula over propositions $x_1, \dots, x_n$ (using $n=0$ if variable-free).
1. **Linear-time evaluation of arbitrary $B$-gates:** Since $B \subseteq \cL$ is finite, each $f \in B$ of arity $r$ is explicitly $f(y_1, \dots, y_r) = c_f \oplus \bigoplus_{i \in I_f} y_i$ for a fixed bit $c_f \in \{0, 1\}$ and subset $I_f \subseteq \{1, \dots, r\}$. Notice that in a formula (a tree with out-degree $\le 1$ at every node), every subformula occurs once, so no base-translation blowup can occur.
2. **Subspace-Lattice Normal Form Expansion:** On any $\mathbf{S5}_1$-model $(u_0, W)$ ($W \subseteq \mathbb{F}_2^n$ a linear subspace), every subformula starting with $\Diamond$ or $\Box$ takes a **constant** truth value across all worlds in the equivalence class. By structural induction on the formula tree $\psi$, we prove that $\psi$ evaluates at every world $w$ (`x(w) \in u_0 + W^\perp`) to:
   $$\psi(w) \;=\; \big(a_\psi \cdot x(w) \oplus b_\psi\big) \;\oplus\; \bigoplus_{U \in \mathcal{D}_\psi} [U \subseteq W] \cdot \big(c_{\psi, U} \cdot u_0 \oplus d_{\psi, U}\big) \pmod 2,$$
   where $a_\psi, c_{\psi, U} \in \mathbb{F}_2^n$, $b_\psi, d_{\psi, U} \in \mathbb{F}_2$, and $\mathcal{D}_\psi$ is a map from canonical RREF linear subspaces $U \subseteq \mathbb{F}_2^n$ to $(c_{\psi, U}, d_{\psi, U}) \neq (0, 0)$ (storing at most one entry per distinct subspace $U$, merging duplicates modulo $2$):
   - *Base cases:* A constant $c \in \{0, 1\}$ has $(a_\psi, b_\psi, \mathcal{D}_\psi) = (0, c, \emptyset)$; a variable $x_i$ has $(e_i, 0, \emptyset)$.
   - *Boolean gate $f(\psi_1, \dots, \psi_r)$ ($c_f \oplus \bigoplus_{i \in I_f} \psi_i$):* Add the vectors $a_{\psi_i}, b_{\psi_i}$ (plus $c_f$) modulo $2$ and XOR the maps $\mathcal{D}_{\psi_i}$ key-wise modulo $2$ (deleting keys whose $(c, d)$ cancels to $(0, 0)$).
   - *Modal gate $\mathrm{op}(\psi)$ ($\mathrm{op} \in \{\Diamond, \Box\}$):* Let $\ell(x) := a_\psi \cdot x \oplus b_\psi$ and let $K(u_0, W) := \bigoplus_{U \in \mathcal{D}_\psi} [U \subseteq W] \cdot (c_{\psi, U} \cdot u_0 \oplus d_{\psi, U})$, which is constant on $u_0 + W^\perp$.
     - If $a_\psi = 0$ ($\ell \equiv b_\psi$ is constant): $\mathrm{op}(b_\psi \oplus K) = b_\psi \oplus K$ identically (`(a, b, D) := (0, 0, D_\psi \oplus (\{\mathbf{0}\} \mapsto (0, b_\psi)))`).
     - If $a_\psi \neq 0$: by Lemma 1, if $a_\psi \notin W$ then $\ell$ takes both $0$ and $1$ on $u_0 + W^\perp$, so $\mathrm{op}(\ell \oplus K) = 1$ (for $\Diamond$) or $0$ (for $\Box$) regardless of $K$; if $a_\psi \in W$ (i.e. $\mathrm{span}(a_\psi) \subseteq W$), then $\ell(w) = a_\psi \cdot u_0 \oplus b_\psi$ is constant on $u_0 + W^\perp$, so $\mathrm{op}(\ell \oplus K) = a_\psi \cdot u_0 \oplus b_\psi \oplus K$. Writing $[a_\psi \notin W] = 1 \oplus [\mathrm{span}(a_\psi) \subseteq W]$ yields the exact $\mathbb{F}_2$-identities:
       $$\Diamond(\ell \oplus K) = 1 \;\oplus\; [\mathrm{span}(a_\psi) \subseteq W] \cdot \big(a_\psi \cdot u_0 \oplus b_\psi \oplus 1 \oplus K\big),$$
       $$\Box(\ell \oplus K) = [\mathrm{span}(a_\psi) \subseteq W] \cdot \big(a_\psi \cdot u_0 \oplus b_\psi \oplus K\big).$$
       Since $[\mathrm{span}(a_\psi) \subseteq W] \cdot [U \subseteq W] = [U + \mathrm{span}(a_\psi) \subseteq W]$ (another single subspace $U' = \mathrm{RREF}(U \cup \{a_\psi\})$!), the result has **at most $|\mathcal{D}_\psi| + 2$ terms** with $a_{\mathrm{op}(\psi)} = 0, b_{\mathrm{op}(\psi)} = 0$.
   By induction, $|\mathcal{D}_\varphi| \le 2|\varphi| + 1$ at the root $\varphi$, and evaluating at the root $x(w_0) = u_0$ absorbs $(a_\varphi \cdot u_0 \oplus b_\varphi)$ into key $U = \{\mathbf{0}\}$:
   $$\varphi(u_0, W) \;=\; \bigoplus_{U \in \mathcal{D}^*_\varphi} [U \subseteq W] \cdot (c_U \cdot u_0 \oplus d_U) \pmod 2.$$
   At each of the $|\varphi|$ nodes, $|\mathcal{D}_\psi| \le 2|\varphi| + 1$ subspaces are iterated and each RREF normalization of at most $n$ vectors in $\mathbb{F}_2^n$ takes $O(n^2)$ bit operations ($O(n^3)$ elementary scalar operations), so computing $\mathcal{D}^*_\varphi$ takes $O(|\varphi|^2 \cdot n^2)$ bit operations ($O(|\varphi|^2 \cdot n^3)$ elementary operations, `Suite 2` in `verify.py`).
3. **Subspace-Lattice Minimum-Dimension Criterion:**
   - If $\mathcal{D}^*_\varphi = \emptyset$, then $\varphi(u_0, W) = 0$ for all $(u_0, W)$, so by Lemma 1 $\varphi$ is $\mathbf{S5}_1$-unsatisfiable.
   - If $\mathcal{D}^*_\varphi \neq \emptyset$, pick any subspace $U^* \in \mathcal{D}^*_\varphi$ of **minimum dimension** ($\dim U^* = \min_{U \in \mathcal{D}^*_\varphi} \dim U$) and set $W := U^*$. For every $U \in \mathcal{D}^*_\varphi \setminus \{U^*\}$, we have $\dim U \ge \dim U^*$ and $U \neq U^*$, hence **$U \not\subseteq U^* = W$**. Therefore:
     $$\varphi(u_0, U^*) = c_{U^*} \cdot u_0 \oplus d_{U^*} \pmod 2.$$
     Since $(c_{U^*}, d_{U^*}) \neq (0, 0)$, set $u_0 := \mathbf{0}$ if $d_{U^*} = 1$, or $u_0 := e_t$ for any bit $t$ with $(c_{U^*})_t = 1$ if $d_{U^*} = 0$; then $\varphi(u_0, U^*) = 1$, realized by Lemma 1's $(\le n+1)$-world $\mathbf{S5}_1$-model!

*(Note that `Theorem 1` proves the `L1032` $\mathbf{P}$-conjecture for all formulas $\formsat{\Sfive}{M}{1}{B}$, completing the full Post-lattice dichotomy $\mathbf{P}$ vs. $\mathbf{NP}$-complete for unimodal $\mathbf{S5}_1$ formulas.)* $\blacksquare$

---

## 3. Theorem 2: $\circsat{\Sfive}{M}{1}{B}$ is $\mathbf{NP}$-complete for All $M \neq \emptyset$ and $[B] \in \{\cL, \cL_0\}$

**Theorem 2.** *For every non-empty $M \subseteq \{\Box, \Diamond\}$ and every finite $B$ with $[B] \in \{\cL, \cL_0\}$, $\circsat{\Sfive}{M}{1}{B}$ is $\mathbf{NP}$-complete (and thus $\circsat{\Sfive}{M}{1}{B} \not\equiv_m^p \formsat{\Sfive}{M}{1}{B}$ unless $\mathbf{P} = \mathbf{NP}$).*

**Proof.** Membership $\circsat{\Sfive}{M}{1}{B} \in \mathbf{NP}$ is `0804.2729` Theorem `th:circuit-to-formula` (`L464`, also directly witnessed by Lemma 1's $\le(n+1)$-world model). By `0804.2729` Lemma `360` (`\circsat{\Sfive}{M}{1}{B_1} \redlogm \circsat{\Sfive}{M}{1}{B_2}` whenever $B_1 \subseteq [B_2]$) and Proposition `prop:trivial reductions` (`L264–270`), it suffices to prove $\mathbf{NP}$-hardness for the **minimal constant-free basis $B = \{\oplus\}$ (`[B] = \cL_0`)** and both singleton modalities **$M = \{\Diamond\}$** and **$M = \{\Box\}$**!

Given any 3-CNF $\psi = \bigwedge_{j=1}^m C_j$ ($C_j = \ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3}$) over Boolean variables $y_1, \dots, y_n$:
1. **Circuit Construction (`L(\{\mathrm{op}\}, \{\oplus\})` for $\mathrm{op} \in \{\Diamond, \Box\}$):**
   Introduce $n + 1$ propositional variables $x_1, \dots, x_n, t$, define the anchor gate $H_0 := \mathrm{op}(t)$, and define for each $i \in \{1, \dots, n\}$ and any constant-on-$W$ circuit node $H$:
   $$\mathrm{Gate}(+i, H) := \mathrm{op}(x_i \oplus H) \oplus \mathrm{op}(x_i), \qquad \mathrm{Gate}(-i, H) := H \oplus \mathrm{Gate}(+i, H).$$
   Starting from $H_0$, build the DAG chain for $j = 1, \dots, m$ (reusing wire $H_{j-1}$ at fanout $2$ without formula blowup!):
   $$H_j := H_{j-1} \oplus \mathrm{Gate}\big(\overline{\ell}_{j, 1},\; \mathrm{Gate}\big(\overline{\ell}_{j, 2},\; \mathrm{Gate}(\overline{\ell}_{j, 3},\; H_{j-1})\big)\big),$$
   and set output gate $C_\psi := H_m$ (total circuit size $\le 22 m + 2 = O(m + n)$ gates, constructed in logspace).
2. **Gate Semantics on Any $\mathbf{S5}_1$-Model $(W, W \times W, \xi, w_0)$:**
   By Lemma 1, let $S = \{u(w) : w \in W\} \subseteq \mathbb{F}_2^{n+1}$ and $W_S \subseteq \mathbb{F}_2^{n+1}$, and define $g_i := [e_i \in W_S] \in \{0, 1\}$ ($1$ iff $x_i$ is constant on $W$).
   - *Case $H_0 = 0$:* When $\mathrm{op}(t) = 0$ across $W$, inductively every $H_j = 0$: if $H = 0$, then $\mathrm{Gate}(+i, 0) = \mathrm{op}(x_i) \oplus \mathrm{op}(x_i) = 0$ and $\mathrm{Gate}(-i, 0) = 0 \oplus 0 = 0$. Hence $C_\psi = H_m = 0$ (model cannot satisfy $C_\psi$).
   - *Case $H_0 = 1$:* Because $H_0 = 1$ constantly on $W$, every $H_j$ evaluates to a single constant bit $\in \{0, 1\}$ across all $w \in W$. Check $\mathrm{Gate}(+i, H)$ for $H \in \{0, 1\}$:
     - If $H = 0$: $\mathrm{op}(x_i \oplus 0) \oplus \mathrm{op}(x_i) = 0 = g_i \land 0$.
     - If $H = 1$: $\mathrm{op}(x_i \oplus 1) \oplus \mathrm{op}(x_i)$ equals:
       - for $\mathrm{op} = \Diamond$: $1$ if $x_i$ is constant on $W$ (one of $\Diamond x_i, \Diamond(1\oplus x_i)$ is $1$ and the other is $0$), and $1 \oplus 1 = 0$ if $x_i$ takes both $0$ and $1$ on $W$ — hence $= g_i = g_i \land 1$!
       - for $\mathrm{op} = \Box$: $1$ if $x_i$ is constant on $W$ (one of $\Box x_i, \Box(1\oplus x_i)$ is $1$ and the other is $0$), and $0 \oplus 0 = 0$ if $x_i$ takes both $0$ and $1$ on $W$ — hence $= g_i = g_i \land 1$!
     Thus in **both** $\mathrm{op} = \Diamond$ and $\mathrm{op} = \Box$, $\mathrm{Gate}(+i, H) = g_i \land H$ and $\mathrm{Gate}(-i, H) = (1 \oplus g_i) \land H$. Consequently:
     $$H_j = H_{j-1} \oplus \big(\overline{\ell}_{j,1}(g) \land \overline{\ell}_{j,2}(g) \land \overline{\ell}_{j,3}(g) \land H_{j-1}\big) = \big(\ell_{j,1}(g) \lor \ell_{j,2}(g) \lor \ell_{j,3}(g)\big) \land H_{j-1},$$
     so by induction $C_\psi = H_m = \psi(g_1, \dots, g_n)$!
3. **Soundness & Completeness:**
   - *Soundness:* If $(M, w_0) \models C_\psi$, then $H_0$ cannot be $0$, so $H_0 = 1$ and $1 = C_\psi = \psi(g_1, \dots, g_n)$, proving $\psi$ is satisfiable (`(g_1, \dots, g_n) \models \psi`).
   - *Completeness:* If $\alpha \in \{0, 1\}^n$ satisfies $\psi$, construct the **`2`-world $\mathbf{S5}_1$-model** $W = \{w_0, w_1\}$ ($R = W \times W$) setting $t(w_0) = t(w_1) = 1$, $x_i(w_0) = 0$, and $x_i(w_1) = 1 - \alpha(y_i)$ for $i = 1, \dots, n$. Then $H_0 = \mathrm{op}(t) = 1$ (for both $\Diamond$ and $\Box$), $x_i$ is constant iff $\alpha(y_i) = 1$ (giving $g_i = \alpha(y_i)$), and therefore $(M, w_0) \models C_\psi$ (`Suite 3` in `verify.py`). $\blacksquare$
