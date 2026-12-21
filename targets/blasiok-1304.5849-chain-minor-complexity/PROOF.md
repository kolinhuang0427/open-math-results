# Exact Complexity of `Chain Minor` and `Chain Minor Witness`

This settles Item 3 of Section 4 (*Conclusions*, `chainminors.tex` L185/L198) in Jarosław Błasiok and Marcin Kamiński, *"Chain minors are FPT"*, `arXiv:1304.5849v1` (*IPEC 2013*, LNCS 8246, pp. 78–83; *Algorithmica* 79(3):698–707, 2017, Section 5, Item 3; originally Gustedt 1992/1995):

- **Theorem 1.** $\mathrm{Chain Minor}$ is **$\Sigma_2^p$-complete**. In particular, $\mathrm{Chain Minor}$ is not in $\mathrm{NP}$ (and therefore not $\mathrm{NP}$-complete) unless $\mathrm{NP} = \mathrm{coNP}$ (more sharply, $\Sigma_2^p = \mathrm{NP}$).
- **Theorem 2.** $\mathrm{Chain Minor Witness}$ — given finite posets $P=(V_P, <_P)$, $Q=(V_Q, <_Q)$ and a partial (or total) function $w: V_Q \to V_P$, decide whether $P \preceq^w Q$ — is **$\mathrm{coNP}$-complete**. In particular, it has no deterministic polynomial-time algorithm unless $\mathrm{P} = \mathrm{NP}$.

**Scope & explicit non-claims.**
- All separations from $\mathrm{P}$ or $\mathrm{NP}$ are conditional on standard complexity-theoretic assumptions ($\mathrm{P} \neq \mathrm{NP}$, resp. $\Sigma_2^p \neq \mathrm{NP}$); we do not claim unconditional separations.
- We do not claim $\Sigma_2^p$-completeness for constant-height posets (Gustedt proved height $\le 3$ is $\mathrm{NP}$-complete; Theorem 1 uses height $n+2$ and Theorem 2 uses height $n$).
- Note that the definition of $P \preceq^f Q$ in `chainminors.tex` L90 (*for every chain $(c_1,\dots,c_k)$ in $P$ there is a chain $(c'_1,\dots,c'_k)$ in $Q$ with $f(c'_i)=c_i$*) is equivalent to saying $f|_{C_Q} : C_Q \to C_P$ is an order isomorphism of chains, because both tuples are strictly increasing chains of the same length $k$. Also note the empty chain ($k=0$) is always lifted by the empty chain.

**Self-containedness of input posets.** Throughout, a finite poset $(V, <)$ is represented explicitly (e.g. by its vertex set and strict comparability relation, or equivalently by its Hasse DAG; since transitive closure is computable in polynomial time, both encodings are polynomial-time equivalent). In our reductions, we construct layered DAGs $G_P, G_Q$ whose edges strictly advance the layer index by $+1$, and define $<_P, <_Q$ as their transitive closures. Irreflexivity, antisymmetry, and transitivity hold automatically.

---

## 1. Preliminaries & Membership

**Lemma 1 (Chain-lifting check in $\mathrm{P}$).** Given finite posets $P=(V_P,<_P)$, $Q=(V_Q,<_Q)$, a partial function $f: V_Q \to V_P$, and a single chain $C = (c_1, \dots, c_k)$ in $P$ ($k \ge 0$), deciding whether there exists a chain $C' = (c'_1, \dots, c'_k)$ in $Q$ with $f(c'_i) = c_i$ for all $1 \le i \le k$ is solvable in deterministic polynomial time.

*Proof.* If $k = 0$, accept. Otherwise set $S_1 = f^{-1}(c_1) \subseteq V_Q$ (meaning $\{v \in \mathrm{dom}(f) : f(v) = c_1\}$). For $i = 2, \dots, k$, set
$$S_i = \{y \in f^{-1}(c_i) : \exists x \in S_{i-1} \text{ with } x <_Q y\}.$$
Accept iff $S_k \neq \emptyset$. Correctness follows by induction on $i$: $y \in S_i$ iff there exists a sequence $(c'_1, \dots, c'_i)$ with $c'_1 <_Q c'_2 <_Q \dots <_Q c'_i = y$ and $f(c'_t) = c_t$ for all $1 \le t \le i$. By transitivity of $<_Q$, such a sequence satisfies $c'_t <_Q c'_{t'}$ for all $1 \le t < t' \le i$, so it is a chain in $Q$. Computation takes $O(k |V_Q|^2) \le O(|V_P| |V_Q|^2)$ time. $\square$

**Lemma 2 (Subchain closure).** A partial function $f: V_Q \to V_P$ is a witness for $P \preceq^f Q$ if and only if every maximal chain of $P$ (under inclusion) lifts to a chain in $Q$ under $f$.

*Proof.* Every finite chain in $P$ extends to a maximal chain; restricting a lifted chain in $Q$ to the corresponding positions gives a lift of the original chain. $\square$

**Corollary (Upper bounds).**
- $\mathrm{Chain Minor Witness} \in \mathrm{coNP}$: to reject $(P, Q, w)$, guess a chain $C = (c_1, \dots, c_k)$ in $P$ (checking $c_i <_P c_j$ for all $1 \le i < j \le k$, with $k \le |V_P|$) and verify in polynomial time via Lemma 1 that $C$ does not lift under $w$.
- $\mathrm{Chain Minor} \in \Sigma_2^p$: $P \preceq Q$ iff $\exists f: V_Q \to V_P$ (partial — or equivalently total, by mapping any undefined vertex arbitrarily, since adding extra mapped values can only help or preserve chain lifts — encoded in size $O(|V_Q|\log(|V_P|+2))$) $\forall C \in \text{Chains}(P)$ ($|C| \le |V_P|$), $C$ lifts under $f$ (polynomial time by Lemma 1). $\square$

*(Remark: $\Sigma_2^p = \exists \text{poly} \, \forall \text{poly} \, \mathrm{P}$; note that verifying that a guessed sequence $C$ is a valid chain of $P$ takes $O(|V_P|^2)$ time.)*

---

## 2. Proof of Theorem 2 ($\mathrm{Chain Minor Witness}$ is $\mathrm{coNP}$-complete)

Membership in $\mathrm{coNP}$ holds by Section 1. For $\mathrm{coNP}$-hardness, we reduce from $\mathrm{DNF Tautology}$ (the complement of $\mathrm{SAT}$): given a DNF formula $\Phi(x_1, \dots, x_n) = \bigvee_{j=1}^m t_j$ over variables $x_1, \dots, x_n$ (with $n \ge 1$, $m \ge 1$; discard any term containing both $x_i$ and $\neg x_i$, returning a fixed NO-instance if none remain, and return a fixed YES-instance if an empty term appears), decide whether every assignment $\alpha \in \{0, 1\}^n$ satisfies at least one term $t_j$.

**Construction.**
- Define $P = (V_P, <_P)$ by $V_P = \{(i, b) : 1 \le i \le n,\; b \in \{0, 1\}\}$ with $(i, b) <_P (i', b') \iff i < i'$. Clearly $P$ is a poset of size $2n$ and height $n$.
- For each term $t_j$ ($1 \le j \le m$), define the forbidden vertex set
  $$F_j = \{(i, 0) : x_i \in t_j\} \cup \{(i, 1) : \neg x_i \in t_j\} \subseteq V_P.$$
  Let $Q_j$ be the induced subposet of $P$ on $V_P \setminus F_j$, labeled with copy index $j$: vertices $\{(j, i, b) : (i, b) \in V_P \setminus F_j\}$ with $(j, i, b) <_{Q_j} (j, i', b') \iff i < i'$.
- Let $Q = \bigsqcup_{j=1}^m Q_j$ (disjoint union; vertices in distinct $Q_j, Q_{j'}$ are incomparable). Thus $|V_Q| \le 2nm$ and $Q$ is a poset.
- Define the total function $w: V_Q \to V_P$ by $w(j, i, b) = (i, b)$.

This reduction clearly runs in polynomial time.

**Correctness ($P \preceq^w Q \iff \Phi$ is a tautology).**
- **($\Leftarrow$)** Assume $\Phi$ is a tautology. Every maximal chain of $P$ has the form $C_\alpha = ((1, \alpha_1), (2, \alpha_2), \dots, (n, \alpha_n))$ for some assignment $\alpha \in \{0, 1\}^n$ (where $\alpha_i = 1$ represents $x_i = \text{true}$ and $\alpha_i = 0$ represents $x_i = \text{false}$). Since $\Phi(\alpha) = 1$, some term $t_j$ is satisfied by $\alpha$. Hence for every $1 \le i \le n$: if $x_i \in t_j$ then $\alpha_i = 1$ so $(i, \alpha_i) \notin F_j$; if $\neg x_i \in t_j$ then $\alpha_i = 0$ so $(i, \alpha_i) \notin F_j$. Thus $C' = ((j, 1, \alpha_1), \dots, (j, n, \alpha_n))$ is a chain in $Q_j \subseteq Q$ with $w(j, i, \alpha_i) = (i, \alpha_i)$ for all $i$. By Lemma 2, $P \preceq^w Q$.
- **($\Rightarrow$)** Assume $P \preceq^w Q$, and let $\alpha \in \{0, 1\}^n$ be arbitrary. The chain $C_\alpha = ((1, \alpha_1), \dots, (n, \alpha_n))$ in $P$ lifts to a chain $C' = (c'_1, \dots, c'_n)$ in $Q$ with $w(c'_i) = (i, \alpha_i)$. Because distinct components $Q_j, Q_{j'}$ are pairwise incomparable, all elements of $C'$ lie in a single component $Q_j$. Thus $(i, \alpha_i) \notin F_j$ for every $1 \le i \le n$, which means $\alpha$ satisfies every literal of $t_j$, so $\Phi(\alpha) = 1$. Hence $\Phi$ is a tautology. $\square$

*(Note: $w$ is a total function, so hardness holds both for total-function and partial-function variants of $\mathrm{Chain Minor Witness}$.)*

---

## 3. Proof of Theorem 1 ($\mathrm{Chain Minor}$ is $\Sigma_2^p$-complete)

Membership in $\Sigma_2^p$ holds by Section 1. For $\Sigma_2^p$-hardness, we give a polynomial-time many-one reduction from $\Sigma_2$-$\mathrm{DNF-QBF}$: given a closed formula
$$\Psi = \exists x_1 \dots \exists x_r \, \forall y_1 \dots \forall y_s \, \bigvee_{j=1}^{m_0} t_j(x, y),$$
where each $t_j$ is a conjunction of literals over $\{x_1, \dots, x_r, y_1, \dots, y_s\}$, decide whether $\Psi$ is true.

*(Standard completeness of $\Sigma_2$-$\mathrm{DNF-QBF}$: its negation is $\forall x \, \exists y \, \bigwedge_{j=1}^{m_0} (\neg t_j)$, which is $\Pi_2$-$\mathrm{CNF-QBF}$, known to be $\Pi_2^p$-complete; cf. Meyer–Stockmeyer / Stockmeyer 1976.)*

### 3.1. Normalization
1. Discard any term containing both a variable and its negation.
2. If no terms remain, $\Psi$ is false: output the fixed NO-instance $(C_2, C_1)$ (a 2-element chain is not a chain minor of a 1-element poset).
3. If an empty term (identically true) remains, $\Psi$ is true: output the fixed YES-instance $(C_1, C_1)$.
4. If $r = 0$, introduce a dummy unused existential variable $x_1$ (preserves truth). If $s = 0$, introduce a dummy unused universal variable $y_1$ (preserves truth).
5. Set $n = r + s \ge 2$. Index the variables by $\ell \in \{1, \dots, n\}$, where $\ell \in \{1, \dots, r\}$ denotes $x_\ell$ and $\ell \in \{r+1, \dots, n\}$ denotes $y_{\ell-r}$. Represent each term $t_j$ as a partial function $t_j: \{1, \dots, n\} \to \{0, 1\}$ (with $t_j(\ell) = 1$ for positive literal, $0$ for negative literal).
6. If $m_0 < n + 1$, duplicate term $t_1$ until the number of terms is $m = \max(m_0, n + 1)$. Duplicating a term does not change $\bigvee_j t_j$ and guarantees $m \ge n + 1$.

Now write $[m] = \{1, \dots, m\}$ and $[n] = \{1, \dots, n\}$. Both $P$ and $Q$ are defined as the strict transitive closures of layered directed acyclic graphs with layers $0, 1, \dots, n, n+1$, where every directed edge goes from layer $t$ to layer $t+1$ ($0 \le t \le n$). We denote layer $t$ of $P$ by $L_t$ and layer $t$ of $Q$ by $M_t$.

### 3.2. Construction of $P$
**Vertices of $P$ (by layer):**
- Layer $0$ ($L_0$, size $2 + mn$): $\bot$, $\bot^*$, and $A_{j, \ell}$ for all $j \in [m], \ell \in [n]$.
- Layer $n+1$ ($L_{n+1}$, size $1 + 2n + m$): $\top$, $Z_j$ for all $j \in [m]$, and $B_{\ell, b}$ for all $\ell \in [n], b \in \{0, 1\}$.
- Layers $1, \dots, n$:
  - Variable vertices $V_{\ell, b}$ at layer $\ell$, for all $\ell \in [n], b \in \{0, 1\}$.
  - Shared suffix spacers $D_{\ell, b, t}$ at layer $t$, for all $\ell \in [n], b \in \{0, 1\}, \ell + 1 \le t \le n$.
  - Prefix spacers $DA_{j, \ell, t}$ at layer $t$, for all $j \in [m], \ell \in [n], 1 \le t \le \ell - 1$.
  - $Z$-wire spacers $DZ_{j, \ell, t}$ at layer $t$, for all $j \in [m], \ell \in [n], 1 \le t \le n$.
  - Top-breaking spacers $S_t$ at layer $t$, for all $1 \le t \le n$.

**Directed edges of $G_P$ (strictly layer $t \to t+1$):**
1. *(Suffix paths to $B_{\ell, b}$)* For every $\ell \in [n], b \in \{0, 1\}$:
   - if $\ell = n$: $V_{n, b} \to B_{n, b}$;
   - if $\ell < n$: $V_{\ell, b} \to D_{\ell, b, \ell+1} \to D_{\ell, b, \ell+2} \to \dots \to D_{\ell, b, n} \to B_{\ell, b}$.
2. *(Pin-prefix paths from $A_{j, \ell}$)* For every $j \in [m], \ell \in [n]$:
   - if $\ell = 1$: $A_{j, 1} \to V_{1, 0}$ and $A_{j, 1} \to V_{1, 1}$;
   - if $\ell > 1$: $A_{j, \ell} \to DA_{j, \ell, 1} \to \dots \to DA_{j, \ell, \ell-1}$, and $DA_{j, \ell, \ell-1} \to V_{\ell, 0}$, $DA_{j, \ell, \ell-1} \to V_{\ell, 1}$.
3. *($Z$-wires)* For every $j \in [m], \ell \in [n]$:
   $$A_{j, \ell} \to DZ_{j, \ell, 1} \to DZ_{j, \ell, 2} \to \dots \to DZ_{j, \ell, n} \to Z_j.$$
4. *(Main skeleton — asymmetric on existential layers $1 \dots r$, symmetric on universal layers $r+1 \dots n$)*:
   - $\bot \to V_{1, 0}$ and $\bot \to V_{1, 1}$.
   - For every $1 \le \ell \le n - 1$:
     - if $\ell \le r$ (existential): $V_{\ell, 1} \to V_{\ell+1, 0}$ and $V_{\ell, 1} \to V_{\ell+1, 1}$ (note: $V_{\ell, 0}$ has **no** outgoing edge to layer $\ell+1$ variable vertices!);
     - if $\ell > r$ (universal): $V_{\ell, c} \to V_{\ell+1, c'}$ for all $c, c' \in \{0, 1\}$.
   - $V_{n, 0} \to \top$ and $V_{n, 1} \to \top$ (well-defined because $s \ge 1 \implies n > r$).
5. *(Top tie-breaker path)* $\bot^* \to S_1 \to S_2 \to \dots \to S_n \to \top$.

### 3.3. Construction of $Q$
**Vertices of $Q$ (by layer):**
- Layer $0$ ($M_0$, size $2 + mn$): $\bot_Q$, $\bot^*_Q$, and $a_{j, \ell}$ for all $j \in [m], \ell \in [n]$.
- Layer $n+1$ ($M_{n+1}$, size $1 + 2n + m$): $\top_Q$, $z_j$ for all $j \in [m]$, and $b_{\ell, b}$ for all $\ell \in [n], b \in \{0, 1\}$.
- Layers $1, \dots, n$:
  - Lower-half copy $w_{\ell, b}$, upper-half copy $v_{\ell, b}$, and lower-bridge vertex $u'_{\ell, b}$ at layer $\ell$, for all $\ell \in [n], b \in \{0, 1\}$.
  - Shared suffix spacers $d_{\ell, b, t}$ at layer $t$, for all $\ell \in [n], b \in \{0, 1\}, \ell + 1 \le t \le n$.
  - For all $j \in [m], \ell \in [n]$: prefix spacers $da_{j, \ell, t}$ ($1 \le t \le \ell - 1$), $Z$-wire spacers $dz_{j, \ell, t}$ ($1 \le t \le n$), term-check vertices $u_{j, \ell, b}$ ($b \in \{0, 1\}$), and upper-bridge vertices $u''_{j, \ell, b}$ ($b \in \{0, 1\}$), each at its indicated layer ($t$ or $\ell$).
  - Top-breaking spacers $s_t$ at layer $t$, for all $1 \le t \le n$.

**Directed edges of $G_Q$ (strictly layer $t \to t+1$):**
1. *(Suffix paths to $b_{\ell, b}$)* For every $\ell \in [n], b \in \{0, 1\}$:
   - if $\ell = n$: $u'_{n, b} \to b_{n, b}$ and $v_{n, b} \to b_{n, b}$;
   - if $\ell < n$: $d_{\ell, b, \ell+1} \to d_{\ell, b, \ell+2} \to \dots \to d_{\ell, b, n} \to b_{\ell, b}$, plus $u'_{\ell, b} \to d_{\ell, b, \ell+1}$ and $v_{\ell, b} \to d_{\ell, b, \ell+1}$.
2. *(Lower-half $W$ reaching $b_{\ell, b}$, never $\top_Q$)*:
   - $\bot_Q \to w_{1, c}$ and $\bot_Q \to u'_{1, c}$ for all $c \in \{0, 1\}$.
   - For every $1 \le \ell \le n - 1$ and all $c, c' \in \{0, 1\}$: $w_{\ell, c} \to w_{\ell+1, c'}$ and $w_{\ell, c} \to u'_{\ell+1, c'}$.
3. *(Upper-half $V$ reaching $b_{\ell', b'}$ and $\top_Q$, never entered from $\bot_Q$)*:
   - For every $1 \le \ell \le n - 1$ and all $c, c' \in \{0, 1\}$: $v_{\ell, c} \to v_{\ell+1, c'}$.
   - $v_{n, 0} \to \top_Q$ and $v_{n, 1} \to \top_Q$.
4. *(Pin prefixes, $u_{j, \ell, b}$, $u''_{j, \ell, b}$, and $z$-wires)* For every $j \in [m], \ell \in [n]$:
   - $a_{j, \ell} \to dz_{j, \ell, 1} \to \dots \to dz_{j, \ell, n} \to z_j$.
   - Prefix $p_{j, \ell}$: if $\ell = 1$, set $p_{j, 1} = a_{j, 1}$; if $\ell > 1$, add $a_{j, \ell} \to da_{j, \ell, 1} \to \dots \to da_{j, \ell, \ell-1}$ and set $p_{j, \ell} = da_{j, \ell, \ell-1}$.
   - For each $b \in \{0, 1\}$:
     - $p_{j, \ell} \to u_{j, \ell, b}$, and $u_{j, \ell, b} \to d_{\ell, b, \ell+1}$ (if $\ell < n$) or $u_{j, n, b} \to b_{n, b}$ (if $\ell = n$).
     - $p_{j, \ell} \to u''_{j, \ell, b}$, and $u''_{j, \ell, b} \to v_{\ell+1, 0}, v_{\ell+1, 1}$ (if $\ell < n$) or $u''_{j, n, b} \to \top_Q$ (if $\ell = n$).
5. *(Term gadgets $Q_j$ connecting $\bot_Q$ to $\top_Q$)* For every $j \in [m]$, let $\mathrm{Allowed}_j(\ell) = \{b \in \{0, 1\} : \ell \notin \mathrm{dom}(t_j) \text{ or } t_j(\ell) = b\}$ (nonempty because $t_j$ is consistent):
   - For all $b \in \mathrm{Allowed}_j(1)$: $\bot_Q \to u_{j, 1, b}$.
   - For all $1 \le \ell \le n - 1$, $b \in \mathrm{Allowed}_j(\ell)$, $b' \in \mathrm{Allowed}_j(\ell + 1)$: $u_{j, \ell, b} \to u_{j, \ell+1, b'}$.
   - For all $b \in \mathrm{Allowed}_j(n)$: $u_{j, n, b} \to \top_Q$.
6. *(Top tie-breaker path)* $\bot^*_Q \to s_1 \to s_2 \to \dots \to s_n \to \top_Q$.

**Size and runtime.**
$|V_P| = 3 + m + mn + 5n + n(n-1) + \frac{1}{2}mn(n-1) + mn^2 = O(mn^2)$, and $|V_Q| = 3 + m + mn + 9n + n(n-1) + \frac{1}{2}mn(n-1) + mn^2 + 4mn = O(mn^2)$. The number of edges in both DAGs is $O(mn^2)$, and computing their transitive closures takes $O(|V|^3) = O(m^3 n^6)$ polynomial time.

---

### 3.4. Structural Properties

Let $E_P = \{(x, y) \in L_0 \times L_{n+1} : x <_P y\}$ and $E_Q = \{(x, y) \in M_0 \times M_{n+1} : x <_Q y\}$.

**Claim 1 (Every vertex and maximal chain of $P$ has length $n+2$).** Every vertex of $P$ lies on at least one directed path from $L_0$ to $L_{n+1}$ in $G_P$, and every maximal chain of $P$ is a directed path $(p_0, p_1, \dots, p_{n+1})$ from $L_0$ to $L_{n+1}$ in $G_P$.

*Proof.* Since every edge of $G_P$ goes from layer $t$ to layer $t+1$, no chain in $P$ has length $> n+2$, and any chain skipping a layer can be strictly refined (a comparability $u <_P w$ with $\mathrm{layer}(w) - \mathrm{layer}(u) \ge 2$ yields a directed path in $G_P$ of length $\ge 2$ passing through an intermediate vertex $v$). One checks directly that every vertex in layers $1 \dots n$ has at least one in-neighbor and at least one out-neighbor in $G_P$:
- $V_{\ell, b}$: in-neighbor via Rule 2 (from $A_{1, \ell}$), out-neighbor via Rule 1 (to $B_{\ell, b}$).
- $D_{\ell, b, t}$, $DA_{j, \ell, t}$, $DZ_{j, \ell, t}$, $S_t$: lie on their defining paths in Rules 1, 2, 3, 5.
- Layer-$0$ vertices have out-neighbors (Rules 2, 3, 4, 5); layer-$(n+1)$ vertices have in-neighbors (Rules 1, 3, 4, 5).
Hence every maximal chain starts in $L_0$, ends in $L_{n+1}$, and visits exactly one vertex in each layer $0, 1, \dots, n+1$. $\square$

**Claim 2 (Exact endpoint reachability in $P$ and $Q$).**
1. In $G_P$:
   - $\mathrm{out}_P(\bot^*) = \{\top\}$ (size $1$).
   - $\mathrm{out}_P(\bot) = \{\top\} \cup \{B_{\ell, b} : \ell \in [n], b \in \{0, 1\}\}$ (size $2n + 1$).
     *(Proof: $\bot \to V_{1, 0} \to \dots \to B_{1, 0}$; $\bot \to V_{1, 1} \to \dots \to B_{1, 1}$; and for all $\ell \ge 2$, $\bot \to V_{1, 1} \to V_{2, 1} \to \dots \to V_{\ell-1, 1} \to V_{\ell, b} \to \dots \to B_{\ell, b}$ since $V_{t, 1}$ reaches both $V_{t+1, 0}$ and $V_{t+1, 1}$ for all $t \le n-1$; and $V_{n, 0} \to \top$. No path from $\bot$ reaches any $Z_j$ since only $DZ_{j, \ell, n}$ enters $Z_j$.)*
   - For all $j \in [m], \ell \in [n]$: $\mathrm{out}_P(A_{j, \ell}) = \{Z_j, \top\} \cup \{B_{\ell', b'} : \ell \le \ell' \le n, b' \in \{0, 1\}\}$ (size $2(n - \ell + 2)$).
     *(Proof: $A_{j, \ell}$ reaches $Z_j$ via Rule 3, and reaches $V_{\ell, 0}, V_{\ell, 1}$ via Rule 2. From $V_{\ell, b}$ one reaches $B_{\ell, b}$ via Rule 1. From $V_{\ell, 1}$ one reaches both $V_{\ell+1, 0}$ and $V_{\ell+1, 1}$, hence inductively all $V_{\ell', b'}$ for $\ell' > \ell$, hence all $B_{\ell', b'}$ ($\ell' > \ell$) and $\top$. No path from $A_{j, \ell}$ reaches any $Z_{j'}$ with $j' \ne j$ or any $B_{\ell', b'}$ with $\ell' < \ell$, because Rule 2 ends at layer $\ell$ and all subsequent edges stay in $V$/$D$/$\top$/$B_{\ge \ell}$.)*
   - Consequently, in $G_P$: $\mathrm{indeg}_{E_P}(Z_j) = n$, $\mathrm{indeg}_{E_P}(B_{\ell, b}) = 1 + m\ell$ (from $\bot$ and all $A_{j, \ell'}$ with $\ell' \le \ell$), and $\mathrm{indeg}_{E_P}(\top) = 2 + mn$ (from $\bot$, $\bot^*$, and all $A_{j, \ell}$).
2. In $G_Q$:
   - $\mathrm{out}_Q(\bot^*_Q) = \{\top_Q\}$ (size $1$).
   - $\mathrm{out}_Q(\bot_Q) = \{\top_Q\} \cup \{b_{\ell, b} : \ell \in [n], b \in \{0, 1\}\}$ (size $2n + 1$).
     *(Proof: since $\mathrm{Allowed}_1(\ell) \neq \emptyset$ for all $\ell$, $Q_1$ contains a path from $\bot_Q$ to $\top_Q$. Via Rule 2 + Rule 1, $\bot_Q$ reaches every $b_{\ell, b}$. Only $dz_{j, \ell, n}$ enters $z_j$, unreachable from $\bot_Q$.)*
   - For all $j \in [m], \ell \in [n]$: $\mathrm{out}_Q(a_{j, \ell}) = \{z_j, \top_Q\} \cup \{b_{\ell', b'} : \ell \le \ell' \le n, b' \in \{0, 1\}\}$ (size $2(n - \ell + 2)$).
     *(Proof: $a_{j, \ell}$ reaches $z_j$ via $dz$, reaches $b_{\ell, 0}, b_{\ell, 1}$ via $u_{j, \ell, b}$ and Rule 1, and reaches $u''_{j, \ell, b}$ which goes to $\top_Q$ (if $\ell = n$) or to $v_{\ell+1, 0}, v_{\ell+1, 1}$ (if $\ell < n$), from which all $b_{\ell', b'}$ ($\ell' > \ell$) and $\top_Q$ are reachable via Rules 3 and 1. Outgoing edges from $u_{j, \ell, b}$ in Rule 5 reach only $u_{j, \ell', b'}$ ($\ell' > \ell$), $d_{\ell', b', \cdot}$, $b_{\ell', b'}$ ($\ell' \ge \ell$), and $\top_Q$. No path from $a_{j, \ell}$ enters any $dz_{j', \cdot}$ ($j' \ne j$) or any $u', w, v_{\le \ell}, d_{\le \ell, \cdot}, s_{\cdot}$.)*
   - Consequently, in $G_Q$: $\mathrm{indeg}_{E_Q}(z_j) = n$, $\mathrm{indeg}_{E_Q}(b_{\ell, b}) = 1 + m\ell$, and $\mathrm{indeg}_{E_Q}(\top_Q) = 2 + mn$.
3. Therefore $|E_P| = |E_Q| = 2 + 2n + mn(n + 3)$. $\square$

**Claim 3 (Forced vertex pinning in $Q$).** For every $j \in [m], \ell \in [n], b \in \{0, 1\}$, the unique vertex $y \in M_\ell$ satisfying $a_{j, \ell} <_Q y <_Q b_{\ell, b}$ is $y = u_{j, \ell, b}$.

*Proof.* Every vertex in $M_\ell$ reachable from $a_{j, \ell}$ is one of $\{dz_{j, \ell, \ell}, u_{j, \ell, 0}, u_{j, \ell, 1}, u''_{j, \ell, 0}, u''_{j, \ell, 1}\}$.
- $dz_{j, \ell, \ell}$ reaches only $z_j$ in $M_{n+1}$.
- $u''_{j, \ell, c}$ goes to $\top_Q$ (if $\ell = n$) or to $v_{\ell+1, 0}, v_{\ell+1, 1}$ (if $\ell < n$), which reach only $\top_Q$ and $\{b_{\ell', b'} : \ell' > \ell\}$ in $M_{n+1}$, never $b_{\ell, b}$.
- $u_{j, \ell, c}$ goes to $d_{\ell, c, \ell+1}$ (or $b_{n, c}$ if $\ell = n$), which reaches only $b_{\ell, c}$ in $M_{n+1}$, and possibly (in Rule 5) to $u_{j, \ell+1, c'}$, which reaches only $\top_Q$ and $\{b_{\ell', b'} : \ell' > \ell\}$ in $M_{n+1}$.
Hence $u_{j, \ell, c}$ reaches $b_{\ell, b}$ iff $c = b$. $\square$

**Claim 4 (Term characterization of $\bot_Q \to \top_Q$ paths).** The directed paths from $\bot_Q$ to $\top_Q$ in $G_Q$ are precisely the paths $(\bot_Q, u_{j, 1, c_1}, u_{j, 2, c_2}, \dots, u_{j, n, c_n}, \top_Q)$ with $j \in [m]$ and $c \in \{0, 1\}^n$ satisfying term $t_j$ (i.e., $c_\ell \in \mathrm{Allowed}_j(\ell)$ for all $\ell \in [n]$).

*Proof.* From $\bot_Q$, edges in Rule 2 enter $w_{1, \cdot}$ or $u'_{1, \cdot}$, from which only $W$, $u'$, $d$, and $b_{\ell, b}$ are reachable (never $\top_Q$). Thus the first step must go to $u_{j, 1, c_1}$ for some $j \in [m]$ and $c_1 \in \mathrm{Allowed}_j(1)$. Inductively, from $u_{j, \ell, c_\ell}$ with $c_\ell \in \mathrm{Allowed}_j(\ell)$, Rule 4 exits into $d_{\ell, c_\ell, \ell+1} \to \dots \to b_{\ell, c_\ell}$ (or $b_{n, c_n}$ if $\ell = n$), never reaching $\top_Q$; only Rule 5 can continue toward $\top_Q$, moving to $u_{j, \ell+1, c_{\ell+1}}$ with the same $j$ and $c_{\ell+1} \in \mathrm{Allowed}_j(\ell+1)$ (or to $\top_Q$ when $\ell = n$). $\square$

---

### 3.5. Correctness ($P \preceq Q \iff \Psi$ is true)

#### Backward direction ($P \preceq Q \implies \Psi$ is true)
Suppose $P \preceq^f Q$ for a partial function $f: V_Q \to V_P$.

1. **Layer locking and endpoint bijections.** Because every chain in $Q$ has strictly increasing layer index in $\{0, 1, \dots, n+1\}$, any lift $(c'_0, \dots, c'_{n+1})$ of a length-$(n+2)$ chain $(c_0, \dots, c_{n+1})$ in $P$ must satisfy $c'_t \in M_t$ for all $0 \le t \le n+1$. By Claim 1, every vertex of $L_0$ and $L_{n+1}$ belongs to a length-$(n+2)$ chain in $P$, so $L_0 \subseteq f(M_0 \cap \mathrm{dom}(f))$ and $L_{n+1} \subseteq f(M_{n+1} \cap \mathrm{dom}(f))$. Since $|M_0| = |L_0| = 2 + mn$ and $|M_{n+1}| = |L_{n+1}| = 1 + 2n + m$, we have $M_0, M_{n+1} \subseteq \mathrm{dom}(f)$, and $f_0 = f|_{M_0}: M_0 \to L_0$ and $f_{n+1} = f|_{M_{n+1}}: M_{n+1} \to L_{n+1}$ are total bijections.

2. **Bipartite endpoint isomorphism.** For every $(u, v) \in E_P$, $u <_P v$ yields a length-$(n+2)$ chain from $u$ to $v$ in $P$, whose lift gives $f_0^{-1}(u) <_Q f_{n+1}^{-1}(v)$, i.e., $(f_0^{-1}(u), f_{n+1}^{-1}(v)) \in E_Q$. Since $f_0, f_{n+1}$ are bijections and $|E_P| = |E_Q|$ (Claim 2), we have
   $$(x, y) \in E_Q \iff (f_0(x), f_{n+1}(y)) \in E_P \qquad \forall x \in M_0,\; y \in M_{n+1}.$$
   In particular, $f_{n+1}$ preserves in-degrees and $f_0$ preserves out-degrees between $E_Q$ and $E_P$.

3. **Rigid identification of endpoints.** Because $m \ge n + 1$ and $n \ge 2$, the in-degrees in $E_P$ (and $E_Q$) satisfy
   $$n < 1 + m < 1 + 2m < \dots < 1 + nm < 2 + nm.$$
   Hence:
   - $f(\top_Q) = \top$ (unique vertex of in-degree $2 + nm$).
   - For each $\ell \in [n]$, $f$ maps $\{b_{\ell, 0}, b_{\ell, 1}\}$ bijectively onto $\{B_{\ell, 0}, B_{\ell, 1}\}$ (unique pair of vertices of in-degree $1 + m\ell$). Thus there exists a unique bit $\tau_\ell \in \{0, 1\}$ such that
     $$f(b_{\ell, b}) = B_{\ell, b \oplus \tau_\ell} \qquad \text{for both } b \in \{0, 1\}.$$
   - $f$ maps $\{z_1, \dots, z_m\}$ bijectively onto $\{Z_1, \dots, Z_m\}$ (unique $m$ vertices of in-degree $n$). Thus there exists a permutation $\pi \in S_m$ such that $f(z_j) = Z_{\pi(j)}$ for all $j \in [m]$.

   Next, the out-degrees in $E_P$ (and $E_Q$) are $1$ for $\bot^*, \bot^*_Q$, $2n + 1$ (odd, $\ge 5$) for $\bot, \bot_Q$, and $2(n - \ell + 2) \in \{4, 6, \dots, 2n + 2\}$ (all even and pairwise distinct) for $A_{j, \ell}, a_{j, \ell}$. Hence:
   - $f(\bot^*_Q) = \bot^*$ and $f(\bot_Q) = \bot$.
   - For each $\ell \in [n]$, $f$ maps $\{a_{1, \ell}, \dots, a_{m, \ell}\}$ bijectively onto $\{A_{1, \ell}, \dots, A_{m, \ell}\}$.
   - For each $j \in [m], \ell \in [n]$, $z_j$ is the unique element of $\{z_1, \dots, z_m\}$ reachable from $a_{j, \ell}$ in $E_Q$, and $Z_{\pi(j)}$ is the unique element of $\{Z_1, \dots, Z_m\}$ reachable from $A_{\pi(j), \ell}$ in $E_P$. By Step 2, $f(a_{j, \ell})$ must reach $f(z_j) = Z_{\pi(j)}$, forcing
     $$f(a_{j, \ell}) = A_{\pi(j), \ell} \qquad \forall j \in [m],\; \ell \in [n].$$

4. **Pinning of $u_{j, \ell, b}$.** For every $j \in [m], \ell \in [n], b \in \{0, 1\}$, consider the length-$(n+2)$ chain in $P$:
   $$C_{j, \ell, b} = (A_{\pi(j), \ell},\; DA_{\pi(j), \ell, 1},\; \dots,\; DA_{\pi(j), \ell, \ell-1},\; V_{\ell, b \oplus \tau_\ell},\; D_{\ell, b \oplus \tau_\ell, \ell+1},\; \dots,\; D_{\ell, b \oplus \tau_\ell, n},\; B_{\ell, b \oplus \tau_\ell})$$
   (omitting the $DA$ segment if $\ell = 1$ and the $D$ segment if $\ell = n$). Any lift $(c'_0, \dots, c'_{n+1})$ in $Q$ satisfies $c'_t \in M_t$ for all $t$, $c'_0 = f_0^{-1}(A_{\pi(j), \ell}) = a_{j, \ell}$, and $c'_{n+1} = f_{n+1}^{-1}(B_{\ell, b \oplus \tau_\ell}) = b_{\ell, b}$. Thus $c'_\ell \in M_\ell$ satisfies $a_{j, \ell} <_Q c'_\ell <_Q b_{\ell, b}$. By Claim 3, $c'_\ell = u_{j, \ell, b}$, so
   $$f(u_{j, \ell, b}) = V_{\ell, b \oplus \tau_\ell} \qquad \forall j \in [m],\; \ell \in [n],\; b \in \{0, 1\}.$$

5. **Extracting the existential witness $\alpha$.** Define $\alpha = (\alpha_1, \dots, \alpha_r) \in \{0, 1\}^r$ by $\alpha_i = 1 \oplus \tau_i$ for $1 \le i \le r$. Let $\beta = (\beta_1, \dots, \beta_s) \in \{0, 1\}^s$ be arbitrary. Set $\gamma_k = \beta_k \oplus \tau_{r+k}$ for $1 \le k \le s$, and consider the length-$(n+2)$ chain in $P$:
   $$C_\gamma = (\bot,\; V_{1, 1}, \dots, V_{r, 1},\; V_{r+1, \gamma_1}, \dots, V_{n, \gamma_s},\; \top).$$
   Its lift $(c'_0, \dots, c'_{n+1})$ in $Q$ satisfies $c'_0 = f_0^{-1}(\bot) = \bot_Q$ and $c'_{n+1} = f_{n+1}^{-1}(\top) = \top_Q$, and forms a directed path from $\bot_Q$ to $\top_Q$ in $G_Q$ (since consecutive elements lie in consecutive layers $t, t+1$). By Claim 4, there exist $j \in [m]$ and $c = (c_1, \dots, c_n) \in \{0, 1\}^n$ satisfying $t_j$ such that $c'_\ell = u_{j, \ell, c_\ell}$ for all $\ell \in [n]$. By Step 4, $f(u_{j, \ell, c_\ell}) = V_{\ell, c_\ell \oplus \tau_\ell}$, so:
   - for $1 \le i \le r$: $c_i \oplus \tau_i = 1 \implies c_i = 1 \oplus \tau_i = \alpha_i$;
   - for $1 \le k \le s$: $c_{r+k} \oplus \tau_{r+k} = \gamma_k = \beta_k \oplus \tau_{r+k} \implies c_{r+k} = \beta_k$.
   Hence $(\alpha, \beta) = c$ satisfies $t_j$. Since $\beta \in \{0, 1\}^s$ was arbitrary, $\Psi$ is true. $\square$

#### Forward direction ($\Psi$ is true $\implies P \preceq Q$)
Suppose $\Psi$ is true, and pick $\alpha = (\alpha_1, \dots, \alpha_r) \in \{0, 1\}^r$ such that for every $\beta \in \{0, 1\}^s$, some $t_j$ is satisfied by $(\alpha, \beta)$.

Define $\tau \in \{0, 1\}^n$ by $\tau_i = 1 \oplus \alpha_i$ for $1 \le i \le r$, and $\tau_{r+k} = 0$ for $1 \le k \le s$. Define the total function $f: V_Q \to V_P$ by:
- $f(\bot_Q) = \bot$, $f(\bot^*_Q) = \bot^*$, $f(\top_Q) = \top$;
- $f(s_t) = S_t$ ($1 \le t \le n$);
- $f(a_{j, \ell}) = A_{j, \ell}$, $f(z_j) = Z_j$, $f(da_{j, \ell, t}) = DA_{j, \ell, t}$, $f(dz_{j, \ell, t}) = DZ_{j, \ell, t}$;
- $f(b_{\ell, b}) = B_{\ell, b \oplus \tau_\ell}$, $f(d_{\ell, b, t}) = D_{\ell, b \oplus \tau_\ell, t}$;
- $f(w_{\ell, b}) = f(v_{\ell, b}) = f(u'_{\ell, b}) = f(u_{j, \ell, b}) = f(u''_{j, \ell, b}) = V_{\ell, b \oplus \tau_\ell}$.

By Lemma 2 and Claim 1, it suffices to lift every directed path $p = (p_0, p_1, \dots, p_{n+1})$ from $L_0$ to $L_{n+1}$ in $G_P$ to a directed path in $G_Q$ mapped by $f$ to $p$. We check all five exhaustive cases for $(p_0, p_{n+1}) \in E_P$:

- **Case E ($p_0 = \bot^*$, $p_{n+1} = \top$).** The only path from $\bot^*$ is $(\bot^*, S_1, \dots, S_n, \top)$. Lift: $(\bot^*_Q, s_1, \dots, s_n, \top_Q)$.

- **Case A ($p_{n+1} = Z_j$).** The only path to $Z_j$ in $G_P$ is $(A_{j, \ell}, DZ_{j, \ell, 1}, \dots, DZ_{j, \ell, n}, Z_j)$ for some $\ell \in [n]$. Lift: $(a_{j, \ell}, dz_{j, \ell, 1}, \dots, dz_{j, \ell, n}, z_j)$.
- **Case B ($p_0 = \bot$, $p_{n+1} = \top$).** Because $V_{i, 0}$ ($i \le r$) has no edge to any $V_{i+1, c}$, we must have $p = (\bot, V_{1, 1}, \dots, V_{r, 1}, V_{r+1, \beta_1}, \dots, V_{n, \beta_s}, \top)$ for some $\beta \in \{0, 1\}^s$. By choice of $\alpha$, some $t_j$ is satisfied by $c = (\alpha_1, \dots, \alpha_r, \beta_1, \dots, \beta_s)$, so $c_\ell \in \mathrm{Allowed}_j(\ell)$ for all $\ell \in [n]$. Lift: $(\bot_Q, u_{j, 1, c_1}, \dots, u_{j, n, c_n}, \top_Q)$. Check: $c_i \oplus \tau_i = \alpha_i \oplus (1 \oplus \alpha_i) = 1$ for $i \le r$, and $c_{r+k} \oplus \tau_{r+k} = \beta_k$ for $k \le s$.
- **Case C ($p_0 = \bot$, $p_{n+1} = B_{\ell, c}$).** Since only $D_{\ell, c, \ell+1} \to \dots \to D_{\ell, c, n} \to B_{\ell, c}$ (or $V_{n, c} \to B_{n, c}$ if $\ell = n$) reaches $B_{\ell, c}$, $p$ has the form $(\bot, V_{1, c_1}, \dots, V_{\ell-1, c_{\ell-1}}, V_{\ell, c}, D_{\ell, c, \ell+1}, \dots, D_{\ell, c, n}, B_{\ell, c})$. Set $b_t = c_t \oplus \tau_t$ ($t < \ell$) and $b_\ell = c \oplus \tau_\ell$. Lift: $(\bot_Q, w_{1, b_1}, \dots, w_{\ell-1, b_{\ell-1}}, u'_{\ell, b_\ell}, d_{\ell, b_\ell, \ell+1}, \dots, d_{\ell, b_\ell, n}, b_{\ell, b_\ell})$ (omitting the $w$ segment when $\ell = 1$ and the $d$ segment when $\ell = n$). All edges exist in Rules 1 and 2 of $G_Q$, and $f$ maps it exactly to $p$.
- **Case D ($p_0 = A_{j, \ell}$, $p_{n+1} \in \{\top\} \cup \{B_{\ell', c'} : \ell' \ge \ell\}$).** By Rule 2 of $G_P$, $p$ begins $(A_{j, \ell}, DA_{j, \ell, 1}, \dots, DA_{j, \ell, \ell-1}, V_{\ell, c})$ (empty $DA$ segment if $\ell = 1$). Let $b_\ell = c \oplus \tau_\ell$, and let $\tilde{p}$ be the prefix $(a_{j, \ell}, da_{j, \ell, 1}, \dots, da_{j, \ell, \ell-1})$ ending at $p_{j, \ell}$.
  - *Subcase D1 ($p_{n+1} = B_{\ell, c'}$):* Because $V_{\ell, c}$ reaches only $B_{\ell, c}$ among $\{B_{\ell, 0}, B_{\ell, 1}\}$, we have $c' = c$, and the rest of $p$ is $(D_{\ell, c, \ell+1}, \dots, D_{\ell, c, n}, B_{\ell, c})$. Lift: $(\tilde{p}, u_{j, \ell, b_\ell}, d_{\ell, b_\ell, \ell+1}, \dots, d_{\ell, b_\ell, n}, b_{\ell, b_\ell})$ (omitting $d$ if $\ell = n$). All edges exist in Rules 4 and 1 of $G_Q$ (regardless of whether $b_\ell \in \mathrm{Allowed}_j(\ell)$).
  - *Subcase D2 ($p_{n+1} = \top$ or $p_{n+1} = B_{\ell', c'}$ with $\ell' > \ell$):* After $V_{\ell, c}$, the path continues $(V_{\ell+1, c_{\ell+1}}, \dots, V_{n, c_n}, \top)$ (if $p_{n+1} = \top$) or $(V_{\ell+1, c_{\ell+1}}, \dots, V_{\ell', c'}, D_{\ell', c', \ell'+1}, \dots, D_{\ell', c', n}, B_{\ell', c'})$ (if $p_{n+1} = B_{\ell', c'}$; note $c_{\ell'} = c'$). Setting $b_t = c_t \oplus \tau_t$, lift by $(\tilde{p}, u''_{j, \ell, b_\ell}, v_{\ell+1, b_{\ell+1}}, \dots, v_{n, b_n}, \top_Q)$ in the former case (just $(\tilde{p}, u''_{j, n, b_n}, \top_Q)$ when $\ell = n$), and $(\tilde{p}, u''_{j, \ell, b_\ell}, v_{\ell+1, b_{\ell+1}}, \dots, v_{\ell', b_{\ell'}}, d_{\ell', b_{\ell'}, \ell'+1}, \dots, d_{\ell', b_{\ell'}, n}, b_{\ell', b_{\ell'}})$ in the latter case (omitting $d$ when $\ell' = n$). All edges exist in Rules 4, 3, and 1 of $G_Q$, and $f$ maps the path exactly to $p$.

Since every edge of the lifted path lies in $G_Q$, by transitivity of $<_Q$ it is a chain in $Q$. Thus $P \preceq^f Q$. $\square$

---

## 4. Computational Verification

The standalone zero-float stdlib script [verify.py](file:///Users/kolin/Documents/open-math/targets/blasiok-1304.5849-chain-minor-complexity/verify.py) independently checks:
1. **Suite 1 (`Chain Minor Witness` $\mathrm{coNP}$-completeness):** exact construction, poset axioms (irreflexive, antisymmetric, transitive), and full exhaustive verification of $P \preceq^w Q \iff \Phi$ is a tautology (via the Lemma 1 DP chain-lifting verifier on ALL maximal chains of $P$) across 20 DNF formulas including all boundary cases ($n=1,2,3,4$) and random instances.
2. **Suite 2 (`Chain Minor` $\Sigma_2^p$-completeness structural & algebraic checks):** across 16 $\Sigma_2$-DNF-QBF instances (TRUE and FALSE, covering $(r,s) \in \{(1,1),(1,2),(2,1),(2,2),(1,3),(3,1)\}$, boundary $m_0 < n+1$ and $m_0 \ge n+1$, duplicate/contradictory terms, and random formulas): poset axioms, Claim 1 (every vertex and Hasse edge lies on a length-$(n+2)$ chain), Claim 2 (exact $|L_0|=|M_0|$, $|L_{n+1}|=|M_{n+1}|$, exact endpoint sets, exact degree formulas, $|E_P|=|E_Q|=2+2n+mn(n+3)$, strict distinctness of degree classes), Claim 3 (unique $u_{j,\ell,b}$ in $M_\ell$ between $a_{j,\ell}$ and $b_{\ell,b}$), and Claim 4 (exact enumeration of all $\bot_Q \to \top_Q$ paths equals satisfying assignments of $\bigvee_j t_j$).
3. **Suite 3 (Forward & backward witness checks):** for every tested $\Sigma_2$-DNF-QBF instance, verifies the explicit forward map $f_\alpha$ lifts ALL maximal chains of $P$ (via Lemma 1 DP) iff $\alpha$ satisfies $\forall y \, \bigvee_j t_j(\alpha, y)$, AND verifies every $(\pi, \tau) \in S_m \times \{0,1\}^n$ exhaustively for all 11 cases with $n \le 3, m \le 4$ (6 cases with $m=3, n=2$ at $24$ pairs each and 5 cases with $m=4, n=3$ at $192$ pairs each, totaling $1104$ pairs): no partial map $f$ extending any $(\pi, \tau)$ (with forced $f(u_{j,\ell,b})=V_{\ell, b\oplus\tau_\ell}$) can lift all main chains $C_\gamma$ when $\Psi$ is false, and a lift exists iff $\alpha = (1\oplus\tau_1, \dots, 1\oplus\tau_r)$ is a valid existential witness!
4. **Suite 4 (AST & normalization edge cases):** checks zero-float purity and verifies normalization outputs valid YES/NO instances on empty/all-contradictory/empty-term/$r=0$/$s=0$ inputs.

## References
1. J. Błasiok and M. Kamiński, *"Chain minors are FPT"*, `arXiv:1304.5849v1` (2013); *Parameterized and Exact Computation (IPEC 2013)*, LNCS 8246, pp. 78–83 (2013) (`doi:10.1007/978-3-319-03898-8_8`); *Algorithmica* 79(3), pp. 698–707 (2017) (`doi:10.1007/s00453-016-0220-1`).
2. J. Gustedt, *"Algorithmic Aspects of Ordered Structures"*, PhD thesis, TU Berlin (1992).
3. J. Gustedt, *"Well Quasi Ordering Finite Posets and Formal Languages"*, *J. Combin. Theory Ser. B* 65(1), pp. 111–124 (1995) (`doi:10.1006/jctb.1995.1045`).
4. L. J. Stockmeyer, *"The polynomial-time hierarchy"*, *Theor. Comput. Sci.* 3(1), pp. 1–22 (1976) (`doi:10.1016/0304-3975(76)90061-X`).
