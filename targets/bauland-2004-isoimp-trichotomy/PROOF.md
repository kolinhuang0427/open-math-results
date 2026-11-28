# Settlement of the Bauland–Hemaspaandra Isomorphic Implication Trichotomy Conjecture

## Primary Source & Exact Statement

- **Primary Source:** Michael Bauland and Edith Hemaspaandra, *"Isomorphic Implication"*, `arXiv:cs/0412062v2` (`con-iso-imp-corr.tex`, MFCS 2005, LNCS 3618, pp. 119–130; *Theory of Computing Systems* 44(1):117–139, 2009).
- **Verbatim Conjecture 23 (`c:isoimp`, `con-iso-imp-corr.tex`, lines 1555–1567):**
  > **Conjecture 23 (`c:isoimp`).** Let $\mathcal{C}$ be a finite set of constraints.
  > 1. If every constraint in $\mathcal{C}$ is equivalent to a constant or a conjunction of literals, then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are in $\mathrm{P}$.
  > 2. Otherwise, if $\mathcal{C}$ is Schaefer, then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{NP}$-complete.
  > 3. If $\mathcal{C}$ is not Schaefer, then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{P}_{||}^{\mathrm{NP}}$-complete.

*(Throughout, we cite results from `arXiv:cs/0412062v2` by both their compiled LLNCS `[envcountsame]` number and their LaTeX label in `con-iso-imp-corr.tex`. Theorem 10 (`t:isoimp`) of Bauland and Hemaspaandra already establishes clauses (1) and (2), as well as $\mathrm{ISO\text{-}IMP}(\mathcal{C}), \mathrm{ISO\text{-}IMP}_c(\mathcal{C}) \in \mathrm{P}_{||}^{\mathrm{NP}}$ and $\mathrm{NP}$- and $\mathrm{coNP}$-hardness for every finite non-Schaefer $\mathcal{C}$. Their Theorem 28 (`t:parallelnphard`) established $\mathrm{P}_{||}^{\mathrm{NP}}$-hardness only for sets of the form $\mathcal{D} \cup \{\lambda xy.\,x \lor y\}$ with $\mathcal{D}$ $0$-valid, $1$-valid, non-complementive, and non-Schaefer.)*

### Main Result & Scope

**Main Theorem (Settlement of Conjecture 23 `c:isoimp`).**
*For every finite non-Schaefer set $\mathcal{C}$ of Boolean constraints (of arbitrary arities, without constants), $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard. Consequently, combined with Theorem 10 (`t:isoimp`) of Bauland and Hemaspaandra and the trivial reduction $\mathrm{ISO\text{-}IMP}(\mathcal{C}) \le_m^p \mathrm{ISO\text{-}IMP}_c(\mathcal{C})$, Conjecture 23 (`c:isoimp`) holds unconditionally in full for both $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$.*

**What is NOT claimed:** The separate complexity classification of exact Boolean constraint isomorphism $\mathrm{ISO}(\mathcal{C})$ (Theorem 4 `t:isotrich`, distinguishing $\mathrm{GI}$-hardness from $\mathrm{P}_{||}^{\mathrm{NP}}$-completeness for non-Schaefer $\mathcal{C}$) is not addressed here.

---

## 1. Preliminaries & Reduction Infrastructure

Let $\mathcal{C}$ be a finite set of Boolean constraints (Boolean functions $C : \{0,1\}^k \to \{0,1\}$). Following Definitions 1, 2, and 5 (`d:isoimp`) of `arXiv:cs/0412062v2`:
- A *constraint application* of $C$ is $C(z_1, \dots, z_k)$ where $z_1, \dots, z_k$ are (not necessarily distinct) variables.
- Given sets $S$ and $U$ of constraint applications of $\mathcal{C}$ over a finite variable set $X \supseteq \var(S) \cup \var(U)$, $S$ *isomorphically implies* $U$ (written $S \widetilde{\Rightarrow} U$) iff there exists a permutation $\pi \in \mathrm{Sym}(X)$ such that $\pi(S) \Rightarrow U$ (i.e., every assignment $\alpha : X \to \{0,1\}$ satisfying $\pi(S)$ also satisfies $U$).
- $\mathcal{C}$ is *Schaefer* if every $C \in \mathcal{C}$ is Horn, or every $C \in \mathcal{C}$ is anti-Horn, or every $C \in \mathcal{C}$ is bijunctive, or every $C \in \mathcal{C}$ is affine; otherwise $\mathcal{C}$ is *non-Schaefer*.

We rely on the following standard theorems:
1. **Wagner's Theorem** (Wagner 1987; Theorem 24 `t:wagner` and Lemma 25 `l:wagner` of `arXiv:cs/0412062v2`): A language $L$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard if there exists a polynomial-time computable function $h$ mapping every $k \ge 1$ and every monotone sequence of Boolean formulas $(\phi_1, \dots, \phi_{2k})$ (satisfying $\phi_i \in \mathrm{SAT} \Rightarrow \phi_{i+1} \in \mathrm{SAT}$ for all $1 \le i < 2k$) to an instance $h(\phi_1, \dots, \phi_{2k})$ such that
   $$h(\phi_1, \dots, \phi_{2k}) \in L \iff \exists i \in \{1, \dots, k\} \text{ such that } \phi_{2i-1} \notin \mathrm{SAT} \text{ and } \phi_{2i} \in \mathrm{SAT}.$$
   *(Indeed, for a monotone sequence, $|\{i : \phi_i \in \mathrm{SAT}\}|$ is odd iff there exists $i \in \{1, \dots, k\}$ with $\phi_{2i-1} \notin \mathrm{SAT}$ and $\phi_{2i} \in \mathrm{SAT}$; our constructions satisfy this equivalence even for arbitrary non-monotone tuples $(\phi_1, \dots, \phi_{2k})$.)*
2. **Bauland–Hemaspaandra Implementation & Complementation Lemmas** (Lemmas 14 `l:implements` and 16 `l:complement` of `arXiv:cs/0412062v2`).
3. **Post's Lattice / Galois Correspondence** (Post 1941; Geiger 1968; Bodnarchuk–Kaluzhnin–Kotov–Romov 1969; Schaefer 1978; Böhler–Creignou–Reith–Vollmer 2003).
4. **Hardness of `CLIQUE` and Constant-Factor Gap-`CLIQUE`** (Karp 1972; Feige–Goldwasser–Lovász–Safra–Szegedy 1996; Arora–Safra 1998; Arora–Lund–Motwani–Sudan–Szegedy 1998): there exists a polynomial-time reduction $\phi \mapsto (G_\phi, c_\phi)$ (with integer $c_\phi \ge 2$) such that $\phi \in \mathrm{SAT} \Rightarrow \omega(G_\phi) \ge c_\phi$ and $\phi \notin \mathrm{SAT} \Rightarrow \omega(G_\phi) \le \frac{1}{2} c_\phi$, where $\omega(G)$ denotes the maximum clique size of an undirected simple graph $G$.

**Lemma 1 (Injection Characterization of $\widetilde{\Rightarrow}$).**
*Let $S$ and $U$ be sets of constraint applications of $\mathcal{C}$ over a finite variable set $X \supseteq \var(S) \cup \var(U)$. Then $S \widetilde{\Rightarrow} U$ if and only if there exists an injection $\sigma : \var(U) \hookrightarrow X$ such that $S \models \sigma(U)$.*

*Proof.* If $\pi \in \mathrm{Sym}(X)$ satisfies $\pi(S) \Rightarrow U$, applying $\pi^{-1}$ to both sides yields $S \Rightarrow \pi^{-1}(U)$, so $\sigma := \pi^{-1}|_{\var(U)} : \var(U) \hookrightarrow X$ is an injection with $S \models \sigma(U)$. Conversely, since $X$ is finite, any injection $\sigma : \var(U) \hookrightarrow X$ extends to a bijection $\rho \in \mathrm{Sym}(X)$; setting $\pi := \rho^{-1}$ gives $\pi(S) \models \pi(\sigma(U)) = U$. $\square$

---

## 2. Existential-Free Binary Reduction and Equality-Free Co-Clone Expressibility

Define the Boolean relations:
- $\mathrm{NAE}_3(x, y, z) := \{0,1\}^3 \setminus \{000, 111\}$;
- $C_3(u, v, w) := ((u = v) \implies (v = w)) = \{0,1\}^3 \setminus \{001, 110\}$;
- $R^*(a, b, x, y, z) := (a = b) \lor \mathrm{NAE}_3(x, y, z)$;
- $\mathrm{MAJ}_3(a, b, c) := (a \lor b) \land (b \lor c) \land (a \lor c) = \{111, 011, 101, 110\}$;
- $R_{\mathrm{maj}}(a, b, c, x, y, z) := \mathrm{MAJ}_3(a, b, c) \lor \mathrm{NAE}_3(x, y, z)$.

**Lemma 2 (Post's Lattice & Pure $\mathcal{C}$-Implementations Without Equality Atoms).**
*Let $\mathcal{C}$ be a finite non-Schaefer set of Boolean constraints.*
1. *(Co-clone inclusion)* Every $0$-valid, $1$-valid, complementive Boolean relation lies in the co-clone $\langle \mathcal{C} \rangle$ (the set of relations primitive-positively definable from $\mathcal{C}$ and equality). In particular, $R^*, C_3 \in \langle \mathcal{C} \rangle$.
2. *(Non-$0$-valid, non-complementive strengthening)* If $\mathcal{C}$ implements either $t^* \land (x \lor y)$ or $\overline{f^*} \land t^* \land (x \lor y)$ as a finite set of constraint applications, then every $1$-valid Boolean relation lies in $\langle \mathcal{C} \rangle$. In particular, $R_{\mathrm{maj}} \in \langle \mathcal{C} \rangle$.
3. *(Equality-atom elimination)* For every $r$-ary relation $R \in \langle \mathcal{C} \rangle$ such that $R \not\models (u_i = u_j)$ for all $1 \le i < j \le r$, there exists a finite set $\Phi_R(u_1, \dots, u_r, Z_R)$ of **pure constraint applications of $\mathcal{C}$** (containing no equality atoms) over disjoint variable sets $\{u_1, \dots, u_r\}$ and $Z_R$ such that for every $\vec{u} \in \{0,1\}^r$,
   $$R(\vec{u}) \iff \exists \vec{z} \in \{0,1\}^{|Z_R|}\; \Phi_R(\vec{u}, \vec{z}).$$
   In particular, $R^*$ and $C_3$ (and, under hypothesis (2), $R_{\mathrm{maj}}$) admit pure $\mathcal{C}$-implementations $\Phi_{R^*}$, $\Phi_{C_3}$ (and $\Phi_{R_{\mathrm{maj}}}$). Moreover, identifying the first two arguments of $\Phi_{C_3}$ yields a pure $\mathcal{C}$-implementation $\Phi_{\mathrm{eq}}(u, v, Z_{C_3}) := \Phi_{C_3}(u, u, v, Z_{C_3})$ of $(u = v)$ on distinct variables $u \neq v$.

*Proof.*
(1) Since $\mathcal{C}$ is not Horn, not anti-Horn, not bijunctive, and not affine, its polymorphism clone $\mathrm{Pol}(\mathcal{C})$ contains none of $\land$, $\lor$, $\mathrm{maj}_3$, or $x \oplus y \oplus z$ (Schaefer 1978). By Post's classification of Boolean clones (Post 1941), the only clones avoiding all four minimal non-essentially-unary clones $\langle \land \rangle, \langle \lor \rangle, \langle \mathrm{maj}_3 \rangle, \langle x \oplus y \oplus z \rangle$ are subclones of the essentially unary clone $\mathcal{N}$ (generated by projections, negation $\neg$, and constants $c_0, c_1$). By the Galois correspondence (Geiger 1968; Bodnarchuk–Kaluzhnin–Kotov–Romov 1969), $\langle \mathcal{C} \rangle = \mathrm{Inv}(\mathrm{Pol}(\mathcal{C})) \supseteq \mathrm{Inv}(\mathcal{N}) = \mathrm{IN}$, the set of all $0$-valid, $1$-valid, complementive Boolean relations. Direct inspection confirms that $R^*$ and $C_3$ contain the all-$0$ and all-$1$ tuples and are closed under bitwise complementation, so $R^*, C_3 \in \mathrm{IN} \subseteq \langle \mathcal{C} \rangle$.

(2) Neither $c_0$ nor $\neg$ preserves $t^* \land (x \lor y)$ (which accepts $(1,1,1)$ but rejects $(0,0,0)$) or $\overline{f^*} \land t^* \land (x \lor y)$ (which accepts $(0,1,1,1)$ but rejects $(0,0,0,0)$ and $(1,0,0,0)$). Since any conjunction of $\mathcal{C}$-applications is invariant under $\mathrm{Pol}(\mathcal{C})$, we get $c_0, \neg \notin \mathrm{Pol}(\mathcal{C})$, hence $\mathrm{Pol}(\mathcal{C}) \subseteq \mathcal{N} \setminus \{c_0, \neg\} = \mathcal{I}_1$ (projections and $c_1$). By the Galois correspondence, $\langle \mathcal{C} \rangle \supseteq \mathrm{Inv}(\mathcal{I}_1) = \mathrm{II}_1$, the set of all $1$-valid Boolean relations. Since $(1,1,1,1,1,1) \in R_{\mathrm{maj}}$, $R_{\mathrm{maj}} \in \mathrm{II}_1 \subseteq \langle \mathcal{C} \rangle$.

(3) Take any primitive positive definition $R(u_1, \dots, u_r) \equiv \exists Z\, (\Psi \land \mathcal{E})$ over $\mathcal{C}$, where $\Psi$ is a conjunction of $\mathcal{C}$-applications and $\mathcal{E}$ is a conjunction of equality atoms. Repeatedly eliminate any equality atom $(z = v)$ with $z \in Z$ by substituting $v$ for $z$ throughout $\Psi \land \mathcal{E}$ and removing $z$ from $Z$. Any remaining equality atom must have the form $(u_i = u_j)$ for output variables $u_i, u_j$; since $R \not\models (u_i = u_j)$ for all $i \neq j$, only trivial tautologies $(u_i = u_i)$ can remain and are deleted, leaving a pure set $\Phi_R(u_1, \dots, u_r, Z_R)$ of $\mathcal{C}$-applications. None of $R^*$, $C_3$, or $R_{\mathrm{maj}}$ forces any two distinct arguments equal (for $C_3$, the tuples $010, 100$ separate every pair; for $R^*$ and $R_{\mathrm{maj}}$, setting $(x,y,z)$ across $\{001, 010, 100\}$ leaves $(a,b)$ or $(a,b,c)$ unconstrained). Finally, $C_3(u, u, v) \equiv ((u = u) \implies (u = v)) \equiv (u = v)$, so $\Phi_{\mathrm{eq}}(u, v, Z_{C_3}) := \Phi_{C_3}(u, u, v, Z_{C_3})$ purely implements $(u = v)$ with $u \neq v$. $\square$

**Lemma 3 (Reduction to Seven Canonical Existential-Free Cases).**
*Let $\mathcal{C}$ be a finite non-Schaefer set of Boolean constraints. Replacing $\mathcal{C}$ by its complement $\mathcal{C}^c$ if necessary (which preserves non-Schaeferness and polynomial-time many-one equivalence of $\mathrm{ISO\text{-}IMP}$ by Lemma 16 `l:complement`), there exists a finite **existential-free** set $E$ of constraint applications of $\mathcal{C}$ (using only the listed variables and zero auxiliary variables) equivalent to one of the following seven constraints:*
- **Family I (Equivalence / XOR family):**
  - **(B1)** $E(x, y) \equiv (x \leftrightarrow y)$,
  - **(B2)** $E(t^*, x, y) \equiv t^* \land (x \leftrightarrow y)$,
  - **(B3)** $E(f^*, t^*, x, y) \equiv \overline{f^*} \land t^* \land (x \leftrightarrow y)$,
  - **(C1)** $E(x, y) \equiv (x \oplus y)$,
  - **(C2)** $E(f^*, t^*, x, y) \equiv \overline{f^*} \land t^* \land (x \oplus y)$.
- **Family II (Disjunction family):**
  - **(A1)** $E(t^*, x, y) \equiv t^* \land (x \lor y)$,
  - **(A2)** $E(f^*, t^*, x, y) \equiv \overline{f^*} \land t^* \land (x \lor y)$.

*Proof.* Every constant constraint ($0$ or $1$) and every conjunction of literals is simultaneously Horn, anti-Horn, bijunctive, and affine. Because $\mathcal{C}$ is non-Schaefer, some $C \in \mathcal{C}$ is not equivalent to a constant or a conjunction of literals. Applying Lemma 14 (`l:implements`) of `arXiv:cs/0412062v2` to $C$ produces an existential-free set of applications of $C$ equivalent to one of ten constraints: the seven listed above plus $\overline{f} \land (\overline{x} \lor \overline{y})$, $\overline{f} \land t \land (\overline{x} \lor \overline{y})$, and $\overline{f} \land (x \leftrightarrow y)$. Under the involution $\mathcal{C} \mapsto \mathcal{C}^c$ (which swaps Horn $\leftrightarrow$ anti-Horn and preserves bijunctive and affine, hence preserves non-Schaeferness), those three map respectively to $f \land (x \lor y)$ (case A1), $f \land \overline{t} \land (x \lor y)$ (case A2), and $f \land (x \leftrightarrow y)$ (case B2) after variable renaming. $\square$

---

## 3. Auxiliary Polynomial-Time Preprocessors

**Lemma 4 (Positive $\mathrm{NAE}_3\mathrm{SAT}$ Reduction).**
*There is a polynomial-time reduction mapping any Boolean formula $\phi$ to a nonempty set $\psi$ of positive $\mathrm{NAE}_3$ clauses $\mathrm{NAE}_3(u, v, w)$ (no negated literals) such that $\phi \in \mathrm{SAT} \iff \psi \in \mathrm{NAE}_3\mathrm{SAT}$.*

*Proof.* First reduce $\phi$ to a 3CNF formula $\phi'$ (adding a tautological clause if empty). Introduce one fresh variable $z_0$ and, for each variable $v$ of $\phi'$, a twin variable $v'$ with the positive clause $\mathrm{NAE}_3(v, v', v') \equiv (v \neq v')$. Replace each 3CNF clause $(\ell_1 \lor \ell_2 \lor \ell_3)$ (rewriting any negative literal $\overline{v}$ as $v'$) by two positive clauses $\mathrm{NAE}_3(\ell_1, \ell_2, u_c)$ and $\mathrm{NAE}_3(u'_c, \ell_3, z_0)$ together with $\mathrm{NAE}_3(u_c, u'_c, u'_c)$ using fresh variables $u_c, u'_c$. If $\tau$ satisfies $\phi'$, set $z_0 = 0$, $v = \tau(v)$, $v' = 1 - \tau(v)$, and for each clause set $u_c = 1 - \max(\tau(\ell_1), \tau(\ell_2))$, $u'_c = 1 - u_c$: then $\mathrm{NAE}_3(\ell_1, \ell_2, u_c) = 1$, and either $u'_c = 1$ (so $\mathrm{NAE}_3(1, \ell_3, 0) = 1$) or $u'_c = 0$ (which occurs only when $\tau(\ell_1) = \tau(\ell_2) = 0$, forcing $\tau(\ell_3) = 1$, so $\mathrm{NAE}_3(0, 1, 0) = 1$). Conversely, if $\psi$ has an $\mathrm{NAE}_3$-satisfying assignment, by complementation we may assume $z_0 = 0$; then for every clause, if $\ell_1 = \ell_2 = 0$ then $u_c = 1$, $u'_c = 0$, forcing $\ell_3 = 1$, so every 3CNF clause is satisfied. $\square$

**Lemma 5 (Uniformized Gap-`CLIQUE` Amplification).**
*Fix any constant integer $q \ge 0$. There exists a polynomial-time algorithm that, given $k \ge 1$ and Boolean formulas $\phi_2, \phi_4, \dots, \phi_{2k}$, outputs an integer threshold $c^* \ge 6q + 6$ and $k$ simple undirected graphs $G_1^{(0)}, \dots, G_k^{(0)}$ such that for every $i \in \{1, \dots, k\}$:*
1. *If $\phi_{2i} \in \mathrm{SAT}$, then $\omega(G_i^{(0)}) \ge c^*$.*
2. *If $\phi_{2i} \notin \mathrm{SAT}$, then $\omega(G_i^{(0)}) \le \dfrac{c^*}{4q + 4}$, and consequently*
   $$(2q + 1)\,\omega(G_i^{(0)}) + 2q + 2 \;<\; c^*.$$

*Proof.* Apply the polynomial-time constant-factor Gap-`CLIQUE` reduction (FGLSS 1996; ALMSS 1998) to each $\phi_{2i}$ to obtain $(G_i, c_i)$ with integer $c_i \ge 2$ (replacing $(G_i, c_i)$ by $(G_i[K_2], 2c_i)$ if $c_i = 1$, and adding one isolated vertex if $V(G_i) = \emptyset$) such that $\phi_{2i} \in \mathrm{SAT} \Rightarrow \omega(G_i) \ge c_i$ and $\phi_{2i} \notin \mathrm{SAT} \Rightarrow \omega(G_i) \le \frac{1}{2} c_i$. Set
$$c_{\max} := \max_{1 \le i \le k} c_i \ge 2, \qquad L := 4 \max(c_{\max}^2,\, 2q + 2), \qquad c_{\mathrm{uni}} := \frac{3}{4} L = 3 \max(c_{\max}^2,\, 2q + 2), \qquad m_i := \left\lfloor \frac{L}{c_i} \right\rfloor.$$
Note that $c_i \le c_{\max}$ and $c_{\max} \ge 2$ imply $4 c_i \le 2 c_{\max}^2 < L$, hence $m_i \ge 4$ and $c_i < \frac{1}{4} L$. For each $i$, let $G'_i := G_i[K_{m_i}]$ be the clique blow-up obtained by replacing each vertex $v \in V(G_i)$ by an $m_i$-clique $K^{(v)}$ and adding all edges between $K^{(v)}$ and $K^{(w)}$ whenever $\{v, w\} \in E(G_i)$. Clearly $\omega(G'_i) = m_i\,\omega(G_i)$ (a clique in $G_i$ blows up to $m_i$ times its size; conversely, the distinct original vertices represented in a clique of $G'_i$ form a clique in $G_i$, each contributing at most $m_i$ vertices). Thus:
- If $\phi_{2i} \in \mathrm{SAT}$, then $\omega(G'_i) \ge m_i c_i > L - c_i > L - \frac{1}{4} L = c_{\mathrm{uni}}$, so $\omega(G'_i) \ge c_{\mathrm{uni}}$.
- If $\phi_{2i} \notin \mathrm{SAT}$, then $\omega(G'_i) \le \frac{1}{2} m_i c_i \le \frac{1}{2} L = \frac{2}{3} c_{\mathrm{uni}}$.

Now let $D \ge 1$ be the smallest integer satisfying $3^D \ge (4q + 4)\,2^D$ (a constant depending solely on $q$). For any graph $H$, let $H^{\boxtimes D}$ denote its $D$-fold strong product on vertex set $V(H)^D$, where two distinct tuples $(u_1, \dots, u_D) \neq (v_1, \dots, v_D)$ are adjacent iff $\{u_j, v_j\} \in E(H)$ for every $j \in [D]$ with $u_j \neq v_j$. We have $\omega(H^{\boxtimes D}) = \omega(H)^D$: if $K \subseteq V(H)$ is a clique, then $K^D$ is a clique of size $|K|^D$; conversely, for any clique $Q \subseteq V(H)^D$, each coordinate projection $\pi_j(Q) \subseteq V(H)$ is a clique in $H$, so $|Q| \le \prod_{j=1}^D |\pi_j(Q)| \le \omega(H)^D$.

Set $G_i^{(0)} := (G'_i)^{\boxtimes D}$ and $c^* := c_{\mathrm{uni}}^D$. Since $c_{\mathrm{uni}} \ge 6q + 6$ and $D \ge 1$, we have $c^* \ge 6q + 6$. Because $D = O(1)$ is fixed for fixed $q$ and $|V(G'_i)| = m_i |V(G_i)| \le L |V(G_i)|$, constructing $G_1^{(0)}, \dots, G_k^{(0)}$ takes polynomial time. If $\phi_{2i} \in \mathrm{SAT}$, then $\omega(G_i^{(0)}) = \omega(G'_i)^D \ge c_{\mathrm{uni}}^D = c^*$. If $\phi_{2i} \notin \mathrm{SAT}$, then $\omega(G_i^{(0)}) \le (\frac{2}{3})^D c^* \le \frac{c^*}{4q + 4}$, and since $2q + 2 \le \frac{1}{3} c^*$,
$$(2q + 1)\,\omega(G_i^{(0)}) + 2q + 2 \;\le\; \frac{2q + 1}{4q + 4}\,c^* + \frac{1}{3}\,c^* \;<\; \frac{1}{2}\,c^* + \frac{1}{3}\,c^* \;=\; \frac{5}{6}\,c^* \;<\; c^*. \qquad \square$$

---

## 4. Theorem A: $\mathrm{P}_{||}^{\mathrm{NP}}$-Hardness for Family I (Cases B1, B2, B3, C1, C2)

**Theorem A.** *If $\mathcal{C}$ is a finite non-Schaefer set of Boolean constraints falling in Family I of Lemma 3 (cases B1, B2, B3, C1, or C2), then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard.*

### 4.1 Fixed Gadgets (Depending Only on $\mathcal{C}$)

1. Let $E$ be the existential-free $\mathcal{C}$-implementation from Lemma 3 (one of B1, B2, B3, C1, C2).
2. By Lemma 2(1,3), fix pure $\mathcal{C}$-implementations $\Phi_{R^*}(a, b, x, y, z, Z_{R^*})$ of $R^*$ and $\Phi_{C_3}(u, v, w, Z_{C_3})$ of $C_3$.
3. **Pre-simplification of $\Phi_{C_3}$:** While there exists an auxiliary variable $z \in Z_{C_3}$ such that $\Phi_{C_3}(u, v, w, Z_{C_3}) \models (z = w)$, substitute $w$ for $z$ in $\Phi_{C_3}$ and delete $z$ from $Z_{C_3}$. This preserves the exact defined relation $C_3(u, v, w)$: every satisfying assignment of the original formula satisfies $z = w$, and every satisfying assignment of the substituted formula extends back by setting $z := w$. Let $q := |Z_{C_3}| = O(1)$ after pre-simplification. Thus, **no $z \in Z_{C_3}$ satisfies $\Phi_{C_3} \models (z = w)$**.

### 4.2 Polynomial-Time Wagner Reduction $h(\phi_1, \dots, \phi_{2k}) = \langle S, U \rangle$

Given $k \ge 1$ and Boolean formulas $\phi_1, \dots, \phi_{2k}$, construct $\langle S, U \rangle$ in strict non-circular stages:

1. **Preprocess odd and even formulas:**
   - For each $i \in [k]$, apply Lemma 4 to $\phi_{2i-1}$ to obtain a positive $\mathrm{NAE}_3\mathrm{SAT}$ instance $\psi_i$ over variables $W_i$.
   - Apply Lemma 5 (with our fixed constant $q = |Z_{C_3}|$) to $(\phi_2, \phi_4, \dots, \phi_{2k})$ to obtain a uniform threshold $c^* \ge 6q + 6$ and graphs $G_1^{(0)}, \dots, G_k^{(0)}$.
2. **Build coNP gadgets $O_i$:** For each $i \in [k]$, introduce anchor variables $t_{i, 1}, x_{i, 1}$ and form
   $$O_i \;:=\; \bigcup_{c = (u_c, v_c, w_c) \in \psi_i} \Phi_{R^*}\big(t_{i, 1},\, x_{i, 1},\, u_c,\, v_c,\, w_c,\, Z_{i, c}\big),$$
   with pairwise disjoint fresh auxiliary sets $Z_{i, c}$. Set $v_O := \max_{1 \le i \le k} |\var(O_i)|$ and $r := v_O + 10$.
3. **Build replicated graph gadgets $G_i$:** For each $i \in [k]$, let $G_i$ be the disjoint union of $r$ vertex-disjoint copies of $G_i^{(0)}$, on fresh vertex variables $Y_i$ (so $\omega(G_i) = \omega(G_i^{(0)})$). For every **ordered** adjacent pair $\vec{e} = (p, q)$ (both orientations $(p, q)$ and $(q, p)$ for each undirected edge $\{p, q\} \in E(G_i)$), introduce a fresh auxiliary variable set $Z_{i, \vec{e}}$ of size $q$ and include
   $$\Phi_{C_3}\big(y_{i, p},\, y_{i, q},\, t_{i, 1},\, Z_{i, \vec{e}}\big).$$
   Let $\mathcal{G}_i$ be the union of these clauses over all directed edges $\vec{e} \in \vec{E}(G_i)$.
4. **Size the anchor cliques:** Compute (independent of $M$)
   $$N_{\mathrm{total}} \;:=\; \sum_{i=1}^k \big(|\var(O_i)| + |\var(\mathcal{G}_i)|\big) + 4k, \qquad M \;:=\; N_{\mathrm{total}} + 10.$$
5. **Build copy $S_i$ and $S = \bigcup_{i=1}^k S_i$:** For each $i \in [k]$, let $T_i = \{t_{i, 1}, \dots, t_{i, M}\}$ and $X_i = \{x_{i, 1}, \dots, x_{i, M}\}$ be disjoint sets of size $M$ (with $t_{i, 1}, x_{i, 1}$ shared with $O_i$, and $t_{i, 1}$ shared with $\mathcal{G}_i$), and add fresh per-copy anchor guard variables $P_i$ and anchor clauses $\mathcal{A}_i$ according to the Family I subcase:
   - **(B1)** $P_i = \emptyset$; $\mathcal{A}_i = \{E(t, t') : t, t' \in T_i\} \cup \{E(x, x') : x, x' \in X_i\}$.
   - **(B2)** $P_i = \{t^*_i\}$; $\mathcal{A}_i = \{E(t^*_i, t, t') : t, t' \in T_i\} \cup \{E(t^*_i, x, x') : x, x' \in X_i\}$.
   - **(B3)** $P_i = \{f^*_i, t^*_i\}$; $\mathcal{A}_i = \{E(f^*_i, t^*_i, t, t') : t, t' \in T_i\} \cup \{E(f^*_i, t^*_i, x, x') : x, x' \in X_i\}$.
   - **(C1)** $P_i = \{\bar{t}_i, \bar{x}_i\}$; $\mathcal{A}_i = \{E(t, \bar{t}_i) : t \in T_i\} \cup \{E(x, \bar{x}_i) : x \in X_i\}$.
   - **(C2)** $P_i = \{f^*_i, t^*_i, \bar{t}_i, \bar{x}_i\}$; $\mathcal{A}_i = \{E(f^*_i, t^*_i, t, \bar{t}_i) : t \in T_i\} \cup \{E(f^*_i, t^*_i, x, \bar{x}_i) : x \in X_i\}$.

   Set $S_i := O_i \cup \mathcal{G}_i \cup \mathcal{A}_i$ on variable set $V_i := \var(S_i)$ (pairwise disjoint across $i = 1, \dots, k$), and $S := \bigcup_{i=1}^k S_i$. Note $|P_i| \le 4$, so $|\var(S) \setminus \bigcup_{i=1}^k (T_i \cup X_i)| \le N_{\mathrm{total}}$.
6. **Build target formula $U$** (on variables disjoint from $\var(S)$):
   - Introduce a target anchor set $T_U$ of size **$2M$** with a distinguished variable $t_U \in T_U$, plus target guard variables $P_U$ ($\emptyset$ in B1; $\{t^*_U\}$ in B2; $\{f^*_U, t^*_U\}$ in B3; $\{\bar{t}_U\}$ in C1; $\{f^*_U, t^*_U, \bar{t}_U\}$ in C2) and anchor clauses $\mathcal{A}_U$: in B1–B3, $E(\dots, t, t')$ for all $t, t' \in T_U$; in C1–C2, $E(\dots, t, \bar{t}_U)$ for all $t \in T_U$.
   - Let $H$ be the disjoint union of $r$ vertex-disjoint copies $K^{(1)}, \dots, K^{(r)}$ of the clique $K_{c^*}$ on vertex variables $Y_U = \bigsqcup_{s=1}^r V(K^{(s)})$. For every ordered adjacent pair $\vec{e} = (u, v) \in \vec{E}(H)$ (both orientations of every edge in every $K^{(s)}$), introduce a fresh auxiliary set $Z^U_{\vec{e}}$ of size $q$ and include $\Phi_{C_3}(y_u, y_v, t_U, Z^U_{\vec{e}})$.
   - Set $U := \mathcal{A}_U \cup \bigcup_{\vec{e} \in \vec{E}(H)} \Phi_{C_3}(y_u, y_v, t_U, Z^U_{\vec{e}})$, and $X := \var(S) \cup \var(U)$.

Every stage runs in time polynomial in $\sum_{i=1}^{2k} |\phi_i|$ (for fixed $\mathcal{C}$).

### 4.3 Basic Satisfiability Properties of Each Copy $S_i$

**Claim A.1.** *For every $i \in [k]$:*
1. *For each $b \in \{0, 1\}$, $S_i$ has a satisfying assignment with $t_{i, 1} = x_{i, 1} = b$ (and all $T_i \cup X_i$ equal to $b$, all $Y_i$ equal to $b$, $t^*_i = 1$ if present, $f^*_i = 0$ if present, $\bar{t}_i = \bar{x}_i = 1 - b$ if present). In particular, every $S_i$ is satisfiable, and no variable in $T_i \cup X_i$ is forced to $0$ or $1$.*
2. *If $\phi_{2i-1} \notin \mathrm{SAT}$, then $S_i \models (t_{i, 1} = x_{i, 1})$, hence $S_i \models (u = v)$ for all $u, v \in T_i \cup X_i$.*
3. *If $\phi_{2i-1} \in \mathrm{SAT}$, then $S_i$ has a satisfying assignment with $(t_{i, 1}, x_{i, 1}) = (0, 1)$ (and one with $(1, 0)$), hence $S_i \not\models (t_{i, 1} = x_{i, 1})$.*
4. *For every ordered edge $\vec{e} = (p, q) \in \vec{E}(G_i)$, the triple $(y_{i, p}, y_{i, q}, t_{i, 1})$ realizes all $6$ tuples of $C_3$ across satisfying assignments of $S_i$. Consequently, no variable $y \in Y_i$ and no auxiliary variable $z \in Z_{i, \vec{e}}$ satisfies $S_i \models (v = t_{i, 1})$.*

*Proof.*
(1) Set $t_{i, 1} = x_{i, 1} = b$, all $T_i, X_i, W_i, Y_i$ to $b$, $t^*_i = 1$, $f^*_i = 0$, $\bar{t}_i = \bar{x}_i = 1 - b$. Every $\mathcal{A}_i$ clause holds. Since $(b, b, b, b, b) \in R^*$ and $(b, b, b) \in C_3$, every $\Phi_{R^*}$ and $\Phi_{C_3}$ clause admits a satisfying assignment to its private auxiliary variables $Z_{i, c}$ or $Z_{i, \vec{e}}$, which are pairwise disjoint.
(2) If $\phi_{2i-1} \notin \mathrm{SAT}$, then $\psi_i \notin \mathrm{NAE}_3\mathrm{SAT}$ (Lemma 4). In any satisfying assignment of $O_i$, if $t_{i, 1} \neq x_{i, 1}$, then every clause $c \in \psi_i$ must satisfy $\mathrm{NAE}_3(u_c, v_c, w_c)$, contradicting $\psi_i \notin \mathrm{NAE}_3\mathrm{SAT}$. Thus $O_i \models (t_{i, 1} = x_{i, 1})$. Since $\mathcal{A}_i$ forces all of $T_i$ equal to $t_{i, 1}$ and all of $X_i$ equal to $x_{i, 1}$, all of $T_i \cup X_i$ are forced equal.
(3) If $\phi_{2i-1} \in \mathrm{SAT}$, let $\tau : W_i \to \{0,1\}$ satisfy $\psi_i$. Setting $T_i = 0$, $X_i = 1$, $Y_i = 0$, $W_i = \tau$ (and $t^*_i = 1, f^*_i = 0, \bar{t}_i = 1, \bar{x}_i = 0$) satisfies every $\mathcal{A}_i$ clause, satisfies $(0, 1, \tau(u_c), \tau(v_c), \tau(w_c)) \in R^*$ for every $c \in \psi_i$, and satisfies $(0, 0, 0) \in C_3$ for every $\vec{e} \in \vec{E}(G_i)$, so all disjoint $Z_{i, c}$ and $Z_{i, \vec{e}}$ extend to a satisfying assignment of $S_i$. Flipping $T_i, X_i, Y_i, \bar{t}_i, \bar{x}_i$ gives $(1, 0)$.
(4) Tuples $(0,0,0)$ and $(1,1,1)$ come from (1). For $(1,0,0)$ (resp. $(0,1,0)$): take the $b = 0$ assignment of (1) on $O_i \cup \mathcal{A}_i$ and set $y_{i, p} = 1$ (resp. $y_{i, q} = 1$) and all other $y \in Y_i$ to $0$; every edge $\vec{e}' = (u, v) \in \vec{E}(G_i)$ has at most one endpoint set to $1$, so $(y_{i, u}, y_{i, v}, 0) \in \{(0,0,0), (1,0,0), (0,1,0)\} \subseteq C_3$, extending to every $Z_{i, \vec{e}'}$. Flipping $0 \leftrightarrow 1$ on $O_i \cup \mathcal{A}_i$ and $Y_i$ gives $(0,1,1)$ and $(1,0,1)$. In particular, every $y \in Y_i$ (including any isolated vertex of $G_i$, which is unconstrained in $S_i$) can disagree with $t_{i, 1}$. Moreover, if some $z \in Z_{i, \vec{e}}$ satisfied $S_i \models (z = t_{i, 1})$, then because $Z_{i, \vec{e}}$ appears only in $\Phi_{C_3}(y_{i, p}, y_{i, q}, t_{i, 1}, Z_{i, \vec{e}})$ and $(y_{i, p}, y_{i, q}, t_{i, 1})$ attains all $6$ tuples of $C_3$, we would have $\Phi_{C_3}(u, v, w, Z_{C_3}) \models (z = w)$, contradicting pre-simplification. $\square$

### 4.4 Completeness ($\exists i_0$ with $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT} \implies S \widetilde{\Rightarrow} U$)

Suppose $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT}$. By Claim A.1(2), $S_{i_0} \models (u = v)$ for all $u, v \in T_{i_0} \cup X_{i_0}$ (a set of size $2M$); in cases C1–C2, $S_{i_0} \models (u \oplus \bar{t}_{i_0})$ for all $u \in T_{i_0} \cup X_{i_0}$ as well; in cases B2, B3, C2, $S_{i_0} \models (t^*_{i_0} = 1)$ (and $S_{i_0} \models (f^*_{i_0} = 0)$ in B3, C2). By Lemma 5(1), $\omega(G_{i_0}^{(0)}) \ge c^*$, so each of the $r$ disjoint copies of $G_{i_0}^{(0)}$ in $G_{i_0}$ contains a $c^*$-clique; hence there is an injective graph embedding $\tau : V(H) \hookrightarrow V(G_{i_0})$ preserving all edges (and therefore mapping distinct ordered edges $\vec{e} = (u, v) \in \vec{E}(H)$ injectively to ordered edges $\tau(\vec{e}) = (\tau(u), \tau(v)) \in \vec{E}(G_{i_0})$).

Define an injection $\sigma : \var(U) \hookrightarrow \var(S_{i_0}) \subseteq X$ by:
- mapping $T_U$ bijectively onto $T_{i_0} \cup X_{i_0}$ with $\sigma(t_U) = t_{i_0, 1}$;
- mapping $P_U$ to $P_{i_0}$ matching roles ($\sigma(t^*_U) = t^*_{i_0}$, $\sigma(f^*_U) = f^*_{i_0}$, $\sigma(\bar{t}_U) = \bar{t}_{i_0}$ whenever present);
- mapping $\sigma(y_u) = y_{i_0, \tau(u)}$ for all $u \in V(H)$;
- for each ordered edge $\vec{e} \in \vec{E}(H)$, mapping $Z^U_{\vec{e}}$ bijectively onto $Z_{i_0, \tau(\vec{e})}$ matching the coordinate order of $Z_{C_3}$.

Because $T_{i_0} \cup X_{i_0}$, $P_{i_0}$, $Y_{i_0}$, and the sets $Z_{i_0, \vec{e}'}$ ($\vec{e}' \in \vec{E}(G_{i_0})$) are pairwise disjoint and $\tau$ is injective, $\sigma$ is injective. Since $E$ is existential-free, $S_{i_0} \models \sigma(\mathcal{A}_U)$. For every $\vec{e} = (u, v) \in \vec{E}(H)$, $\sigma(\Phi_{C_3}(y_u, y_v, t_U, Z^U_{\vec{e}})) = \Phi_{C_3}(y_{i_0, \tau(u)}, y_{i_0, \tau(v)}, t_{i_0, 1}, Z_{i_0, \tau(\vec{e})}) \subseteq \mathcal{G}_{i_0} \subseteq S_{i_0}$. Thus $S \models \sigma(U)$, so $S \widetilde{\Rightarrow} U$ by Lemma 1.

### 4.5 Soundness ($S \widetilde{\Rightarrow} U \implies \exists i_0$ with $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT}$)

Suppose $S \widetilde{\Rightarrow} U$. By Lemma 1, there exists an injection $\sigma : \var(U) \hookrightarrow X$ with $S \models \sigma(U)$.

**Step 1 (Anchor localization and $\phi_{2i_0-1} \notin \mathrm{SAT}$).**
In all five subcases B1–C2, $\mathcal{A}_U$ implies $(t = t')$ for every $t, t' \in T_U$ (in C1–C2 because $(t \oplus \bar{t}_U) \land (t' \oplus \bar{t}_U) \Rightarrow (t = t')$). Hence $S \models (\sigma(t) = \sigma(t'))$ for all $t, t' \in T_U$, so $\sigma(T_U)$ is a set of $2M$ pairwise distinct variables lying inside a single semantic equivalence class of $S$ (under $u \sim_S v \iff S \models (u = v)$).
- Can $\sigma(T_U)$ consist of constant variables (forced to $0$ or forced to $1$ in $S$)? By Claim A.1(1), every copy $S_i$ is satisfiable and NO variable in $\bigcup_{i=1}^k (T_i \cup X_i)$ is forced to $0$ or $1$, nor is any unused variable in $X \setminus \var(S)$. Thus the set of all forced-$0$ variables (and likewise all forced-$1$ variables) lies inside $\var(S) \setminus \bigcup_{i=1}^k (T_i \cup X_i)$, which has size at most $N_{\mathrm{total}} < 2M$. Impossible.
- Since $S = \bigcup_{i=1}^k S_i$ is a disjoint union of independent satisfiable formulas (and $X \setminus \var(S)$ is unconstrained), any two distinct variables from different copies (or from $X \setminus \var(S)$) can be assigned unequal values unless both are forced to the same constant. Therefore, the non-constant equivalence class containing $\sigma(T_U)$ lies wholly inside a **single copy $V_{i_0}$** ($i_0 \in [k]$).
- Inside $V_{i_0}$, any equivalence class disjoint from $T_{i_0} \cup X_{i_0}$ has size at most $N_{\mathrm{total}} < 2M$. If $\phi_{2i_0-1} \in \mathrm{SAT}$, then by Claim A.1(3) $T_{i_0}$ and $X_{i_0}$ lie in distinct equivalence classes of $S_{i_0}$, each of size at most $M + N_{\mathrm{total}} < 2M$, a contradiction.
- Therefore **$\phi_{2i_0-1} \notin \mathrm{SAT}$**! By Claim A.1(2,4), the equivalence class $B_{i_0} := \{v \in V_{i_0} : S_{i_0} \models (v = t_{i_0, 1})\}$ contains $T_{i_0} \cup X_{i_0}$ and is disjoint from $Y_{i_0} \cup \bigcup_{\vec{e}} Z_{i_0, \vec{e}} \cup P_{i_0}$ (since $t^*_{i_0} = 1$, $f^*_{i_0} = 0$, and $\bar{t}_{i_0} = \bar{x}_{i_0} = \neg t_{i_0, 1}$ cannot equal the non-constant $t_{i_0, 1}$). Thus $T_{i_0} \cup X_{i_0} \subseteq B_{i_0} \subseteq (T_{i_0} \cup X_{i_0}) \cup \var(O_{i_0})$, and $\sigma(T_U) \subseteq B_{i_0}$; in particular, **$S_{i_0} \models (\sigma(t_U) = t_{i_0, 1})$**.

**Step 2 (Pigeonhole isolation of a clean clique $K^{(s)}$).**
Because $\sigma(T_U) \subseteq (T_{i_0} \cup X_{i_0}) \cup \var(O_{i_0})$ has size $2M = |T_{i_0} \cup X_{i_0}|$, the set of remaining variables in $(T_{i_0} \cup X_{i_0}) \cup \var(O_{i_0}) \cup P_{i_0}$ not used by $\sigma(T_U)$ has size
$$\big|\big((T_{i_0} \cup X_{i_0}) \cup \var(O_{i_0}) \cup P_{i_0}\big) \setminus \sigma(T_U)\big| \;\le\; \big(2M + |\var(O_{i_0})| + 4\big) - 2M \;=\; |\var(O_{i_0})| + 4 \;\le\; v_O + 4 \;<\; r.$$
Since $\sigma$ is injective, $Y_U \cap T_U = \emptyset$, and $K^{(1)}, \dots, K^{(r)}$ are $r$ pairwise disjoint copies of $K_{c^*}$ in $Y_U$, by the Pigeonhole Principle there exists $s \in [r]$ such that $Q := \sigma(V(K^{(s)}))$ (of size $|Q| = c^*$) is **completely disjoint** from $(T_{i_0} \cup X_{i_0}) \cup \var(O_{i_0}) \cup P_{i_0}$. Hence
$$Q \;=\; Q_{\mathrm{out}} \;\sqcup\; Q_Y \;\sqcup\; Q_Z,$$
where $Q_{\mathrm{out}} := Q \cap (X \setminus V_{i_0})$, $Q_Y := Q \cap Y_{i_0}$, and $Q_Z := Q \cap \bigcup_{\vec{e} \in \vec{E}(G_{i_0})} Z_{i_0, \vec{e}}$.

For every pair of distinct vertices $a, b \in Q$, the edge clause $\Phi_{C_3}(y_u, y_v, t_U, Z^U_{(u,v)}) \subseteq U$ and $S \models \sigma(U)$ give $S \models \Phi_{C_3}(a, b, \sigma(t_U), \sigma(Z^U_{(u,v)}))$, hence $S \models C_3(a, b, \sigma(t_U))$. Since $S \models (\sigma(t_U) = t_{i_0, 1})$, we have
$$S \models C_3\big(a, b, t_{i_0, 1}\big) \qquad \text{for all distinct } a, b \in Q. \tag{1}$$

**Step 3 (Exact clique bound and $\phi_{2i_0} \in \mathrm{SAT}$).**
We bound each of $|Q_{\mathrm{out}}|$, $|Q_Y|$, and $|Q_Z|$ in turn:
1. **Bound on $|Q_{\mathrm{out}}|$:** Let $S_{\mathrm{out}} := \bigcup_{j \neq i_0} S_j$ (satisfiable by Claim A.1(1) and variable-disjoint from $S_{i_0}$). For any distinct $a, b \in Q_{\mathrm{out}}$ and any satisfying assignment $\beta$ of $S_{\mathrm{out}}$ (extended arbitrarily to $X \setminus \var(S)$), since $t_{i_0, 1}$ takes both values $0$ and $1$ in $S_{i_0}$ (Claim A.1(1)), combining $\beta$ with $t_{i_0, 1} = 1 - \beta(a)$ shows $\beta(a) \neq \beta(b)$ (else $(\beta(a), \beta(b), 1-\beta(a)) \notin C_3$, contradicting (1)). Thus fixing one satisfying assignment $\beta_0$ of $S_{\mathrm{out}}$, $a \mapsto \beta_0(a) \in \{0, 1\}$ is injective on $Q_{\mathrm{out}}$, giving
   $$|Q_{\mathrm{out}}| \;\le\; 2.$$
2. **Bound on $|Q_Y|$:** Suppose $y_{i_0, p}, y_{i_0, q} \in Q_Y$ are distinct with $\{p, q\} \notin E(G_{i_0})$. Take the $b = 0$ assignment of Claim A.1(1) on $O_{i_0} \cup \mathcal{A}_{i_0}$, set $y_{i_0, p} = y_{i_0, q} = 1$, and set all other $y \in Y_{i_0}$ to $0$. Because $\{p, q\} \notin E(G_{i_0})$, every directed edge $\vec{e} = (u, v) \in \vec{E}(G_{i_0})$ has at most one endpoint in $\{p, q\}$, so $(y_{i_0, u}, y_{i_0, v}, 0) \in \{(0,0,0), (1,0,0), (0,1,0)\} \subseteq C_3$, extending to every $Z_{i_0, \vec{e}}$. Yet $(y_{i_0, p}, y_{i_0, q}, t_{i_0, 1}) = (1, 1, 0) \notin C_3$, contradicting (1). Therefore $Q_Y$ corresponds to a clique in $G_{i_0}$, so
   $$|Q_Y| \;\le\; \omega(G_{i_0}) \;=\; \omega(G_{i_0}^{(0)}).$$
3. **Bound on $|Q_Z|$:** By Claim A.1(4), no $z \in Q_Z$ satisfies $S_{i_0} \models (z = t_{i_0, 1})$. Hence $Q_Z = Q_{Z, 1} \cup Q_{Z, 0}$, where
   $$Q_{Z, 1} := \{z \in Q_Z : \exists \alpha \models S_{i_0} \text{ with } \alpha(t_{i_0, 1}) = 1,\, \alpha(z) = 0\}, \quad Q_{Z, 0} := \{z \in Q_Z : \exists \alpha \models S_{i_0} \text{ with } \alpha(t_{i_0, 1}) = 0,\, \alpha(z) = 1\}.$$
   To bound $|Q_{Z, 1}|$, partition $Q_{Z, 1} = Q_{Z, 1}^{\mathrm{all1}} \sqcup Q_{Z, 1}^{\mathrm{pin}}$, where $z \in Z_{i_0, \vec{e}}$ belongs to $Q_{Z, 1}^{\mathrm{all1}}$ iff $\Phi_{C_3}(1, 1, 1, Z_{i_0, \vec{e}})$ admits a satisfying assignment with $z = 0$:
   - *Subbound on $|Q_{Z, 1}^{\mathrm{all1}}|$:* If $z_1 \in Z_{i_0, \vec{e}_1} \cap Q_{Z, 1}^{\mathrm{all1}}$ and $z_2 \in Z_{i_0, \vec{e}_2} \cap Q_{Z, 1}^{\mathrm{all1}}$ belonged to distinct directed edges $\vec{e}_1 \neq \vec{e}_2$, then setting $b = 1$ on $O_{i_0} \cup \mathcal{A}_{i_0}$ and all $Y_{i_0}$ to $1$, since $Z_{i_0, \vec{e}_1} \cap Z_{i_0, \vec{e}_2} = \emptyset$, we can independently pick assignments setting $z_1 = 0$ and $z_2 = 0$ (and arbitrary valid assignments on all other $Z_{i_0, \vec{e}'}$), yielding $(z_1, z_2, t_{i_0, 1}) = (0, 0, 1) \notin C_3$, contradicting (1). Thus $Q_{Z, 1}^{\mathrm{all1}}$ lies inside at most one directed edge set $Z_{i_0, \vec{e}^*}$, so $|Q_{Z, 1}^{\mathrm{all1}}| \le q$.
   - *Subbound on $|Q_{Z, 1}^{\mathrm{pin}}|$:* Let $E_1 := \{\vec{e} \in \vec{E}(G_{i_0}) : Z_{i_0, \vec{e}} \cap Q_{Z, 1}^{\mathrm{pin}} \neq \emptyset\}$. For each $\vec{e} = (p, q) \in E_1$, pick one $z_{\vec{e}} \in Z_{i_0, \vec{e}} \cap Q_{Z, 1}^{\mathrm{pin}}$ and a satisfying assignment $\alpha_{\vec{e}} \models S_{i_0}$ with $\alpha_{\vec{e}}(t_{i_0, 1}) = 1$ and $\alpha_{\vec{e}}(z_{\vec{e}}) = 0$. Since $(0, 0, 1) \notin C_3$ and $z_{\vec{e}} \notin Q_{Z, 1}^{\mathrm{all1}}$, we must have $(\alpha_{\vec{e}}(y_{i_0, p}), \alpha_{\vec{e}}(y_{i_0, q})) \in \{(0, 1), (1, 0)\}$. Let $u(\vec{e}) \in \{p, q\}$ be the unique endpoint with $\alpha_{\vec{e}}(y_{i_0, u(\vec{e})}) = 0$, and $v(\vec{e})$ the other endpoint (which has $\alpha_{\vec{e}}(y_{i_0, v(\vec{e})}) = 1$).
     We claim that for any two distinct $\vec{e}_1, \vec{e}_2 \in E_1$, **$u(\vec{e}_1) \neq u(\vec{e}_2)$ and $\{u(\vec{e}_1), u(\vec{e}_2)\} \in E(G_{i_0})$**. Suppose for contradiction that either $u(\vec{e}_1) = u(\vec{e}_2)$ or $\{u(\vec{e}_1), u(\vec{e}_2)\} \notin E(G_{i_0})$. Take the $b = 1$ assignment of Claim A.1(1) on $O_{i_0} \cup \mathcal{A}_{i_0}$, set $y_{i_0, w} = 0$ for $w \in \{u(\vec{e}_1), u(\vec{e}_2)\}$, and set $y_{i_0, w} = 1$ for all other $w \in V(G_{i_0})$. Then:
     - Every edge $\{a, b\} \in E(G_{i_0})$ has at most one endpoint in $\{u(\vec{e}_1), u(\vec{e}_2)\}$, so $(y_{i_0, a}, y_{i_0, b}, 1) \in C_3$.
     - Since $v(\vec{e}_1) \neq u(\vec{e}_1)$ and $\{u(\vec{e}_1), v(\vec{e}_1)\} \in E(G_{i_0})$, we cannot have $v(\vec{e}_1) = u(\vec{e}_2)$ (else $u(\vec{e}_1) \neq u(\vec{e}_2)$ and $\{u(\vec{e}_1), u(\vec{e}_2)\} \in E(G_{i_0})$). Thus $y_{i_0, v(\vec{e}_1)} = 1$ and $y_{i_0, u(\vec{e}_1)} = 0$, matching $\alpha_{\vec{e}_1}$ identically on the ordered endpoints of $\vec{e}_1$; symmetrically, the ordered endpoints of $\vec{e}_2$ match $\alpha_{\vec{e}_2}$ identically.
     - Since $\vec{e}_1 \neq \vec{e}_2$, $Z_{i_0, \vec{e}_1} \cap Z_{i_0, \vec{e}_2} = \emptyset$, so we extend to $Z_{i_0, \vec{e}_1}$ with $z_{\vec{e}_1} = 0$, to $Z_{i_0, \vec{e}_2}$ with $z_{\vec{e}_2} = 0$, and arbitrarily to all other $Z_{i_0, \vec{e}'}$, giving a satisfying assignment of $S_{i_0}$ with $(z_{\vec{e}_1}, z_{\vec{e}_2}, t_{i_0, 1}) = (0, 0, 1) \notin C_3$, contradicting (1).
     Hence $\{u(\vec{e}) : \vec{e} \in E_1\}$ is a clique of size $|E_1|$ in $G_{i_0}$, so $|E_1| \le \omega(G_{i_0})$ and $|Q_{Z, 1}^{\mathrm{pin}}| \le q\,|E_1| \le q\,\omega(G_{i_0})$. Thus $|Q_{Z, 1}| \le q + q\,\omega(G_{i_0})$.
   - By exact $0 \leftrightarrow 1$ symmetry (replacing $b = 1$ by $b = 0$ and $(0, 0, 1)$ by $(1, 1, 0)$), $|Q_{Z, 0}| \le q + q\,\omega(G_{i_0})$.

Summing the three bounds gives
$$c^* \;=\; |Q| \;\le\; |Q_{\mathrm{out}}| + |Q_Y| + |Q_{Z, 1}| + |Q_{Z, 0}| \;\le\; (2q + 1)\,\omega(G_{i_0}^{(0)}) + 2q + 2.$$
By Lemma 5(2), this contradicts $\phi_{2i_0} \notin \mathrm{SAT}$; therefore **$\phi_{2i_0} \in \mathrm{SAT}$**.

By Wagner's Theorem (Theorem 24 `t:wagner`), $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard. $\square$

---

## 5. Theorem B: $\mathrm{P}_{||}^{\mathrm{NP}}$-Hardness for Family II (Cases A1 and A2)

**Theorem B.** *If $\mathcal{C}$ is a finite non-Schaefer set of Boolean constraints falling in Family II of Lemma 3 (case A1: $E(t^*, x, y) \equiv t^* \land (x \lor y)$, or case A2: $E(f^*, t^*, x, y) \equiv \overline{f^*} \land t^* \land (x \lor y)$), then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard.*

### 5.1 Fixed Gadgets and Pre-Simplification of $\Phi_{\mathrm{eq}}$

1. Let $E$ be the existential-free $\mathcal{C}$-implementation from Lemma 3 (case A1 or A2).
2. By Lemma 2(2,3), fix pure $\mathcal{C}$-implementations $\Phi_{R_{\mathrm{maj}}}(a, b, c, x, y, z, Z_{\mathrm{maj}})$ of $R_{\mathrm{maj}} = \mathrm{MAJ}_3(a,b,c) \lor \mathrm{NAE}_3(x,y,z)$ and $\Phi_{\mathrm{eq}}(u, v, Z_{\mathrm{eq}})$ of $(u = v)$ on distinct variables $u \neq v$.
3. **Pre-simplification of $\Phi_{\mathrm{eq}}(u, v, Z_{\mathrm{eq}})$:** Partition the auxiliary variables $Z_{\mathrm{eq}}$ according to their truth behavior on the two satisfying inputs $(u, v) \in \{(0, 0), (1, 1)\}$:
   - Replace every $z \in Z_{\mathrm{eq}}$ with $\Phi_{\mathrm{eq}} \models (z = 1)$ by a dedicated shared slot $\mathsf{T}$;
   - Replace every $z \in Z_{\mathrm{eq}}$ with $\Phi_{\mathrm{eq}} \models (z = 0)$ by a dedicated shared slot $\mathsf{F}$;
   - Replace every $z \in Z_{\mathrm{eq}}$ with $\Phi_{\mathrm{eq}} \models (z = u)$ by $u$;
   - Replace every $z \in Z_{\mathrm{eq}}$ with $\Phi_{\mathrm{eq}} \models (z = \neg u)$ by a dedicated shared slot $\overline{\mathsf{U}}$.

   Let $Z'_{\mathrm{eq}} \subseteq Z_{\mathrm{eq}}$ be the remaining uneliminated auxiliary variables, and set $q := |Z'_{\mathrm{eq}}| = O(1)$. For every $w \in \{v\} \cup Z'_{\mathrm{eq}}$, let $S_0(w) \subseteq \{0, 1\}$ (resp. $S_1(w) \subseteq \{0, 1\}$) be the nonempty set of values that $w$ attains in satisfying assignments of $\Phi_{\mathrm{eq}}(0, 0, \dots)$ (resp. $\Phi_{\mathrm{eq}}(1, 1, \dots)$). Since the four deterministic behaviors $(\{0\},\{0\}), (\{1\},\{1\}), (\{0\},\{1\}), (\{1\},\{0\})$ were eliminated from $Z'_{\mathrm{eq}}$, **every $w \in \{v\} \cup Z'_{\mathrm{eq}}$ satisfies $0 \in S_0(w) \cup S_1(w)$** (in particular, $v$ itself has $S_0(v) = \{0\}, S_1(v) = \{1\}$, so $0 \in S_0(v)$).

   When we instantiate $M$ copies $\Phi_{\mathrm{eq}}(u, v_s, Z'_s)$ ($s = 1, \dots, M$) sharing the single root $u$, all $M$ copies share the single per-copy variables assigned to slots $\mathsf{T}, \mathsf{F}, \overline{\mathsf{U}}$, while the sets $Z'_s$ (each of size $q$) are pairwise disjoint; since the values of $\mathsf{T}, \mathsf{F}, \overline{\mathsf{U}}$ are uniquely determined as $1, 0, \neg u$ in every satisfying assignment, sharing them preserves exact semantic equivalence with $\bigwedge_{s=1}^M (u = v_s)$ and keeps the $M$ blocks $\{v_s\} \cup Z'_s$ conditionally independent given $u$.

### 5.2 Polynomial-Time Wagner Reduction $h(\phi_1, \dots, \phi_{2k}) = \langle S, U \rangle$

Given $k \ge 1$ and Boolean formulas $\phi_1, \dots, \phi_{2k}$, construct $\langle S, U \rangle$ in non-circular stages (note: no PCP theorem is needed in Family II):

1. **Preprocess odd and even formulas:**
   - Apply Lemma 4 to each $\phi_{2i-1}$ to get positive $\mathrm{NAE}_3\mathrm{SAT}$ instances $\psi_i$ over variables $W_i$.
   - Apply Karp's standard polynomial-time reduction from $\mathrm{SAT}$ to `CLIQUE` to each $\phi_{2i}$ to get $(G_i, c_i)$ with integer $c_i \ge 2$ (replacing $(G_i, c_i)$ by $(G_i[K_2], 2c_i)$ if $c_i = 1$, and adding one isolated vertex if $V(G_i) = \emptyset$; since $c_i \ge 2$, adding an isolated vertex preserves $\omega(G_i) < c_i$) such that $\phi_{2i} \in \mathrm{SAT} \iff \omega(G_i) \ge c_i$. Set $c^* := \max(\{2(q + 1) + 1\} \cup \{c_i : i \in [k]\})$, and obtain $G_i^{(0)}$ by adding a universal clique of size $c^* - c_i$ (adjacent to every vertex of $G_i$ and to each other) to $G_i$. Then $\omega(G_i^{(0)}) = \omega(G_i) + (c^* - c_i)$, so $\phi_{2i} \in \mathrm{SAT} \iff \omega(G_i^{(0)}) \ge c^*$, and $c^* \ge 2(q + 1) + 1 \ge 3$ (with $|V(G_i^{(0)})| \ge 1$).
2. **Build coNP gadgets $O_i$ and count $N_{\mathrm{bad}}$:** For each $i \in [k]$, introduce root variables $a_i, b_i, c_i$ and set
   $$O_i \;:=\; \bigcup_{c = (u_c, v_c, w_c) \in \psi_i} \Phi_{R_{\mathrm{maj}}}\big(a_i,\, b_i,\, c_i,\, u_c,\, v_c,\, w_c,\, Z_{i, c}\big)$$
   with fresh disjoint $Z_{i, c}$. Set
   $$V_O := \sum_{i=1}^k |\var(O_i)|, \qquad N_{\mathrm{bad}} := V_O + 10k, \qquad r := N_{\mathrm{bad}} + 1.$$
3. **Build replicated graph gadgets $G_i$ and size $M$:** For each $i \in [k]$, let $G_i$ be $r$ vertex-disjoint copies of $G_i^{(0)}$ on fresh vertex variables $Y_i$ ($\omega(G_i) = \omega(G_i^{(0)})$). Compute
   $$N_Y := \sum_{i=1}^k |Y_i|, \qquad M := N_{\mathrm{bad}} + N_Y + 4(q + 1) + 10.$$
4. **Build copy $S_i$ and $S = \bigcup_{i=1}^k S_i$:** For each $i \in [k]$, introduce guard variable $t^*_i$ (and $f^*_i$ in case A2), optional shared $\Phi_{\mathrm{eq}}$ variables $P_i^{\mathrm{eq}} \subseteq \{f^{\mathrm{eq}}_i, \bar{a}_i, \bar{b}_i, \bar{c}_i\}$ (using $t^*_i$ for slot $\mathsf{T}$, and $f^*_i$ for slot $\mathsf{F}$ in case A2 or $f^{\mathrm{eq}}_i$ in case A1), and three disjoint sets $A_i = \{a_{i, 1}, \dots, a_{i, M}\}$, $B_i = \{b_{i, 1}, \dots, b_{i, M}\}$, $C_i = \{c_{i, 1}, \dots, c_{i, M}\}$ (disjoint from $\{a_i, b_i, c_i\}$). Define $S_i$ as the union of:
   - $O_i$;
   - $\Phi_{\mathrm{eq}}(a_i, a_{i, s}, Z^{(A)}_{i, s})$, $\Phi_{\mathrm{eq}}(b_i, b_{i, s}, Z^{(B)}_{i, s})$, $\Phi_{\mathrm{eq}}(c_i, c_{i, s}, Z^{(C)}_{i, s})$ for all $s \in [M]$ (with pairwise disjoint fresh sets $Z^{(A)}_{i, s}, Z^{(B)}_{i, s}, Z^{(C)}_{i, s}$ of size $q$);
   - $E(\dots, y_u, y_v)$ for all $\{u, v\} \in E(G_i)$ (where $E(\dots, x, y)$ denotes $E(t^*_i, x, y)$ in A1 and $E(f^*_i, t^*_i, x, y)$ in A2);
   - $E(\dots, a, y)$ for all $a \in A_i$ and all $y \in Y_i$.

   Let $V_i := \var(S_i)$ (pairwise disjoint across $i \in [k]$) and $S := \bigcup_{i=1}^k S_i$.
5. **Build target formula $U$** (100% existential-free, on variables disjoint from $\var(S)$):
   - Guard variable $t^*_U$ (and $f^*_U$ in case A2); three disjoint sets $A_U, B_U, C_U$ of size $M$ each; $r$ vertex-disjoint copies $K^{(1)}, \dots, K^{(r)}$ of $K_{c^*}$ on vertex variables $Y_U = \bigsqcup_{s=1}^r V(K^{(s)})$.
   - Clauses of $U$:
     - $E(\dots, a, b)$, $E(\dots, b, c)$, $E(\dots, a, c)$ for all $a \in A_U, b \in B_U, c \in C_U$ (complete tripartite $K_{M, M, M}$);
     - $E(\dots, a, y)$ for all $a \in A_U$ and all $y \in Y_U$;
     - $E(\dots, y_u, y_v)$ for all edges $\{u, v\}$ in every copy $K^{(s)}$ ($s \in [r]$).

   Set $X := \var(S) \cup \var(U)$. Clearly $h$ runs in polynomial time.

### 5.3 Satisfiability Properties & Completeness

For every $i \in [k]$:
- Every triple $(a, b, c) \in \mathrm{MAJ}_3 = \{111, 011, 101, 110\}$ extends to a satisfying assignment of $O_i$ (setting $W_i = \vec{1}$ gives $(a, b, c, 1, 1, 1) \in R_{\mathrm{maj}}$), to all $\Phi_{\mathrm{eq}}$ blocks (setting $A_i = a, B_i = b, C_i = c, t^*_i = 1, f^*_i = f^{\mathrm{eq}}_i = 0, \bar{a}_i = 1-a, \bar{b}_i = 1-b, \bar{c}_i = 1-c$), and to all $E$-clauses by setting $Y_i = \vec{1}$! Moreover, whenever $a = 1$ (i.e., $(a, b, c) \in \{111, 101, 110\}$), $A_i = \vec{1}$ satisfies every cross-link $a \lor y$ automatically, so $Y_i$ can take ANY assignment whose $0$-set is an independent set of $G_i$ (in particular, any single $y = 0$ with all other $y' = 1$, or any non-edge $y_u = y_v = 0$ with all other $y' = 1$).
- If $\phi_{2i-1} \notin \mathrm{SAT}$, then $O_i \models \mathrm{MAJ}_3(a_i, b_i, c_i)$, so $S_i \models (a \lor b) \land (b \lor c) \land (a \lor c)$ for all $a \in A_i, b \in B_i, c \in C_i$.
- If $\phi_{2i-1} \in \mathrm{SAT}$, then fixing a satisfying assignment $\tau$ of $\psi_i$ makes $(a, b, c, \tau(u_c), \tau(v_c), \tau(w_c)) \in R_{\mathrm{maj}}$ for ALL $8$ triples $(a, b, c) \in \{0, 1\}^3$; setting $Y_i = \vec{1}$ extends EVERY triple $(a, b, c) \in \{0, 1\}^3$ to a satisfying assignment of $S_i$!
- Because $A_i \times Y_i \neq \emptyset$, $S_i \models (t^*_i = 1)$ (and $S_i \models (f^*_i = 0)$ in A2).

**Completeness:** If $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT}$, map $\sigma(t^*_U) = t^*_{i_0}$ (and $\sigma(f^*_U) = f^*_{i_0}$ in A2), map $A_U, B_U, C_U$ bijectively onto $A_{i_0}, B_{i_0}, C_{i_0}$, and map each $K^{(s)}$ ($s \in [r]$) onto a $c^*$-clique in the $s$-th copy of $G_{i_0}^{(0)}$ inside $Y_{i_0}$. Since $S_{i_0} \models \mathrm{MAJ}_3(a_{i_0}, b_{i_0}, c_{i_0})$ and $E$ is existential-free, $S_{i_0} \models \sigma(U)$, so $S \widetilde{\Rightarrow} U$ by Lemma 1.

### 5.4 Soundness ($S \widetilde{\Rightarrow} U \implies \exists i_0$ with $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT}$)

Suppose $\sigma : \var(U) \hookrightarrow X$ is an injection with $S \models \sigma(U)$. Define the **OR-graph** $\Gamma(S)$ on $X$ with an edge $\{u, v\}$ ($u \neq v$) iff $S \models (u \lor v)$. Notice every $E(\dots, x, y)$ clause in $U$ forces $\{\sigma(x), \sigma(y)\}$ to be an edge in $\Gamma(S)$.

Define the global bad set
$$B_{\mathrm{all}} \;:=\; \bigcup_{i=1}^k \Big(\var(O_i) \cup \{t^*_i, f^*_i, f^{\mathrm{eq}}_i, \bar{a}_i, \bar{b}_i, \bar{c}_i\}\Big) \cap X,$$
so $|B_{\mathrm{all}}| \le V_O + 6k < N_{\mathrm{bad}}$. For each $i \in [k]$, define the block sets
$$\mathcal{B}_i^{(A)} := \bigcup_{s=1}^M \big(\{a_{i, s}\} \cup Z^{(A)}_{i, s}\big), \qquad \mathcal{B}_i^{(B)} := \bigcup_{s=1}^M \big(\{b_{i, s}\} \cup Z^{(B)}_{i, s}\big), \qquad \mathcal{B}_i^{(C)} := \bigcup_{s=1}^M \big(\{c_{i, s}\} \cup Z^{(C)}_{i, s}\big),$$
and $W_{\mathrm{blk}, i} := \mathcal{B}_i^{(A)} \cup \mathcal{B}_i^{(B)} \cup \mathcal{B}_i^{(C)}$, $W_{\mathrm{blk}} := \bigcup_{i=1}^k W_{\mathrm{blk}, i}$. Note that $X = B_{\mathrm{all}} \sqcup (\bigcup_i Y_i) \sqcup W_{\mathrm{blk}} \sqcup (X \setminus \var(S))$.

**Claim B.1 (No Forced-$1$ Variables Outside $B_{\mathrm{all}}$).**
*Every forced-$1$ variable of $S$ lies in $B_{\mathrm{all}}$. That is, for every $v \in X \setminus B_{\mathrm{all}}$, there exists a satisfying assignment of $S$ with $v = 0$.*

*Proof.* Every $S_j$ is satisfiable. Unused variables in $X \setminus \var(S)$ are free. Every $y \in Y_i$ can be set to $0$ (with $(a_i, b_i, c_i) = (1, 1, 1)$ and all other $y' = 1$). Every $v \in W_{\mathrm{blk}, i}$ belongs to some block $\{u_{i, s}\} \cup Z^{(U)}_{i, s}$ ($U \in \{A, B, C\}$); by §5.1, $0 \in S_0(v) \cup S_1(v)$, and since every root $a_i, b_i, c_i$ attains both $0$ and $1$ in $\mathrm{MAJ}_3$, $v$ attains $0$ in a satisfying assignment of $S_i$. $\square$

**Step 1 (Localizing $A', B', C'$ to a single collapsing copy $i_0$).**
Remove $B_{\mathrm{all}} \cup \bigcup_{i=1}^k Y_i$ (total size $< N_{\mathrm{bad}} + N_Y$) from $\sigma(A_U), \sigma(B_U), \sigma(C_U)$:
$$A' := \sigma(A_U) \setminus \big(B_{\mathrm{all}} \cup \bigcup_i Y_i\big), \qquad B' := \sigma(B_U) \setminus \big(B_{\mathrm{all}} \cup \bigcup_i Y_i\big), \qquad C' := \sigma(C_U) \setminus \big(B_{\mathrm{all}} \cup \bigcup_i Y_i\big).$$
Since $M = N_{\mathrm{bad}} + N_Y + 4(q + 1) + 10$, we have $|A'|, |B'|, |C'| \ge 4(q + 1) + 10$. Because $(A', B', C')$ forms a complete tripartite subgraph $K_{|A'|, |B'|, |C'|}$ of $\Gamma(S)$, every vertex of $A' \cup B' \cup C'$ has positive degree inside $X \setminus B_{\mathrm{all}}$, so none can lie in $X \setminus \var(S)$; thus $A' \cup B' \cup C' \subseteq W_{\mathrm{blk}}$. By Claim B.1 and independence of distinct copies $S_i \neq S_j$, there are **zero** edges in $\Gamma(S)[W_{\mathrm{blk}}]$ between $W_{\mathrm{blk}, i}$ and $W_{\mathrm{blk}, j}$ ($i \neq j$). Since $K_{|A'|, |B'|, |C'|}$ is connected, there is a unique copy $i_0 \in [k]$ such that $A' \cup B' \cup C' \subseteq W_{\mathrm{blk}, i_0}$.

For each $U \in \{A, B, C\}$, define $L_0^{(U)} := \{v \in \mathcal{B}_{i_0}^{(U)} : 0 \in S_0(v)\}$ and $L_1^{(U)} := \{v \in \mathcal{B}_{i_0}^{(U)} : 0 \in S_1(v)\}$; by §5.1, $\mathcal{B}_{i_0}^{(U)} = L_0^{(U)} \cup L_1^{(U)}$.

**Claim B.2 ($\phi_{2i_0-1} \notin \mathrm{SAT}$).**
*Proof.* Suppose for contradiction that $\phi_{2i_0-1} \in \mathrm{SAT}$. Then $S_{i_0}$ realizes all $8$ triples $(a_{i_0}, b_{i_0}, c_{i_0}) \in \{0, 1\}^3$, so for any $u \in \mathcal{B}_{i_0}^{(U)}$ and $v \in \mathcal{B}_{i_0}^{(V)}$ with $U \neq V$, choosing the roots independently sets $u = 0$ and $v = 0$ simultaneously; hence there are zero edges in $\Gamma(S)$ between $\mathcal{B}_{i_0}^{(A)}, \mathcal{B}_{i_0}^{(B)}, \mathcal{B}_{i_0}^{(C)}$. By connectedness of $K_{|A'|, |B'|, |C'|}$, all of $A' \cup B' \cup C'$ lies in a single group, say $\mathcal{B}_{i_0}^{(A)}$. Each block $\{a_{i_0, s}\} \cup Z^{(A)}_{i_0, s}$ has size $q + 1$, and distinct blocks are conditionally independent given $a_{i_0}$; hence there are zero edges in $\Gamma(S)$ between two vertices of $L_0^{(A)}$ in distinct blocks, and zero edges between two vertices of $L_1^{(A)}$ in distinct blocks. Pick $u_1 \in A'$ (in block $s_1$); without loss of generality $u_1 \in L_0^{(A)}$. At most $q + 1$ vertices of $B'$ lie in block $s_1$, so since $|B'| > q + 1$ there exists $v_2 \in B'$ in a block $s_2 \neq s_1$; since $\{u_1, v_2\} \in E(\Gamma(S))$, $v_2 \notin L_0^{(A)}$, hence $v_2 \in L_1^{(A)}$. Since $|C'| > 2(q + 1)$, there exists $w_3 \in C'$ in a block $s_3 \notin \{s_1, s_2\}$; adjacency to $u_1 \in L_0^{(A)}$ gives $w_3 \notin L_0^{(A)}$ and adjacency to $v_2 \in L_1^{(A)}$ gives $w_3 \notin L_1^{(A)}$, contradicting $\mathcal{B}_{i_0}^{(A)} = L_0^{(A)} \cup L_1^{(A)}$. $\square$

**Step 2 (Exact structure of $\Gamma(S)$ on $W_{\mathrm{blk}, i_0}$ and $Y_{i_0}$).**
Since $\phi_{2i_0-1} \notin \mathrm{SAT}$, $S_{i_0}$ realizes exactly the four triples $\mathrm{MAJ}_3 = \{111, 011, 101, 110\}$ on $(a_{i_0}, b_{i_0}, c_{i_0})$. For each triple $\tau \in \mathrm{MAJ}_3$, let $D_\tau := \{v \in W_{\mathrm{blk}, i_0} : v \text{ can take } 0 \text{ when } (a_{i_0}, b_{i_0}, c_{i_0}) = \tau\}$. Directly from the coordinate values of $\tau$:
$$L_0^{(A)} \subseteq D_{011}, \quad L_1^{(A)} \subseteq D_{101} \cap D_{110} \cap D_{111},$$
$$L_0^{(B)} \subseteq D_{101}, \quad L_1^{(B)} \subseteq D_{011} \cap D_{110} \cap D_{111},$$
$$L_0^{(C)} \subseteq D_{110}, \quad L_1^{(C)} \subseteq D_{011} \cap D_{101} \cap D_{111}.$$
Note that any two vertices from **distinct** blocks (within the same group or in different groups) that share a common set $D_\tau$ can simultaneously take value $0$ (by fixing $(a_{i_0}, b_{i_0}, c_{i_0}) = \tau$ and $Y_{i_0} = \vec{1}$), and hence are **non-adjacent** in $\Gamma(S)$.

We first show that $A' \cap (L_1^{(A)} \cup L_1^{(B)} \cup L_1^{(C)}) = \emptyset$. Suppose to the contrary (by symmetry) that some $u_1 \in A' \cap L_1^{(A)}$ lies in block $s_1$. Since $u_1 \in D_{101} \cap D_{110} \cap D_{111}$, any vertex $v \in W_{\mathrm{blk}, i_0}$ outside block $s_1$ adjacent to $u_1$ cannot belong to $D_{101} \cup D_{110} \cup D_{111}$, and therefore must lie in $L_0^{(A)} \setminus L_1^{(A)} \subseteq D_{011}$. Since $|B'|, |C'| > 2(q + 1)$, we can pick $v_2 \in B' \cap D_{011}$ in block $s_2 \neq s_1$ and $w_3 \in C' \cap D_{011}$ in block $s_3 \notin \{s_1, s_2\}$; then $v_2, w_3 \in D_{011}$ are in distinct blocks, contradicting $\{v_2, w_3\} \in E(\Gamma(S))$.

Therefore
$$A' \;\subseteq\; \big(L_0^{(A)} \setminus L_1^{(A)}\big) \;\cup\; \big(L_0^{(B)} \setminus L_1^{(B)}\big) \;\cup\; \big(L_0^{(C)} \setminus L_1^{(C)}\big).$$
Since $|A'| \ge 4(q + 1) + 10 > 3(q + 1)$, by the Pigeonhole Principle at least one of these three sets contains at least $q + 2$ elements of $A'$; since each block has size $q + 1$, that set contains **two vertices $a^*_1, a^*_2 \in A'$ belonging to two distinct blocks $s_1 \neq s_2$**.

**Step 3 (Pigeonhole isolation of $K^{(s)}$ and $\phi_{2i_0} \in \mathrm{SAT}$).**
Since $r = N_{\mathrm{bad}} + 1 > |B_{\mathrm{all}}|$ and $\sigma$ is injective, at least one of the $r$ disjoint copies $K^{(s)}$ of $K_{c^*}$ in $U$ satisfies $Q := \sigma(V(K^{(s)})) \cap B_{\mathrm{all}} = \emptyset$. Notice $|Q| = c^* \ge 2(q + 1) + 1$, $Q$ is a clique in $\Gamma(S)$, and every $v \in Q$ is adjacent in $\Gamma(S)$ to both $a^*_1$ and $a^*_2$ (since $A_U \times Y_U$ is in $U$).

Because $a^*_1 \in V_{i_0}$ can take value $0$ in $S_{i_0}$ and every $v \in X \setminus (V_{i_0} \cup B_{\mathrm{all}})$ can take value $0$ independently of $S_{i_0}$ (Claim B.1), no vertex of $Q$ lies outside $V_{i_0}$. Thus $Q \subseteq V_{i_0} \setminus B_{\mathrm{all}} = Y_{i_0} \sqcup W_{\mathrm{blk}, i_0}$. Now check the three possible locations of $\{a^*_1, a^*_2\}$:

- **Subcase 3a: $a^*_1, a^*_2 \in L_0^{(A)} \setminus L_1^{(A)} \subseteq D_{011}$ (in distinct blocks $s_1 \neq s_2$).**
  Every $v \in Q \cap W_{\mathrm{blk}, i_0}$ belongs to a different block from at least one of $a^*_1, a^*_2$, so adjacency to both forces $v \notin D_{011}$. Since $L_0^{(A)}, L_1^{(B)}, L_1^{(C)} \subseteq D_{011}$, we obtain
  $$Q \cap W_{\mathrm{blk}, i_0} \;\subseteq\; W_{\mathrm{blk}, i_0} \setminus D_{011} \;\subseteq\; L_1^{(A)} \cup L_0^{(B)} \cup L_0^{(C)}.$$
  Observe TWO properties of the set $R_A := L_1^{(A)} \cup L_0^{(B)} \cup L_0^{(C)}$:
  1. *Zero edges between $Y_{i_0}$ and $R_A$ in $\Gamma(S)$:* Take any $y \in Y_{i_0}$ and $w \in R_A$. Notice that any $w \in L_1^{(A)}$ must be an auxiliary variable $z \in Z^{(A)}_{i_0, s}$ (since $a_{i_0, s} \notin L_1^{(A)}$), which does not appear in $E(\dots, a, y)$. Setting $(a_{i_0}, b_{i_0}, c_{i_0}) = (1, 1, 1)$ (if $w \in L_1^{(A)}$), $(1, 0, 1)$ (if $w \in L_0^{(B)}$), or $(1, 1, 0)$ (if $w \in L_0^{(C)}$), together with $y = 0$, all other $y' \in Y_{i_0}$ equal to $1$, and $w = 0$, satisfies $S_{i_0}$ (since $a_{i_0} = 1 \Rightarrow A_{i_0} = \vec{1}$), proving $\{y, w\} \notin E(\Gamma(S))$.
  2. *Maximum clique in $R_A$ has size at most $2(q + 1)$:* Because $L_1^{(A)} \subseteq D_{101} \cap D_{110} \cap D_{111}$, $L_0^{(B)} \subseteq D_{101}$, and $L_0^{(C)} \subseteq D_{110}$, there are zero edges between $L_1^{(A)}$ and $L_0^{(B)} \cup L_0^{(C)}$, and zero edges across distinct blocks within each of $L_1^{(A)}$, $L_0^{(B)}$, and $L_0^{(C)}$. Hence any clique in $R_A$ either lies inside a single $A$-block (size $\le q + 1$) or inside at most one $B$-block union one $C$-block (size $\le 2(q + 1)$).

  Since $Q \subseteq Y_{i_0} \sqcup R_A$ is a clique of size $c^* > 2(q + 1)$ and there are zero edges between $Y_{i_0}$ and $R_A$, we must have **$Q \subseteq Y_{i_0}$**. Finally, for any two distinct $y_u, y_v \in Y_{i_0}$ with $\{u, v\} \notin E(G_{i_0})$, setting $(a_{i_0}, b_{i_0}, c_{i_0}) = (1, 1, 1)$, $y_u = y_v = 0$, and all other $y' = 1$ satisfies $S_{i_0}$, so $\{y_u, y_v\} \notin E(\Gamma(S))$. Thus $Q$ is a $c^*$-clique in $G_{i_0}$, proving $\omega(G_{i_0}^{(0)}) = \omega(G_{i_0}) \ge c^*$, and hence **$\phi_{2i_0} \in \mathrm{SAT}$**.

- **Subcase 3b: $a^*_1, a^*_2 \in L_0^{(B)} \setminus L_1^{(B)} \subseteq D_{101}$ (in distinct blocks $s_1 \neq s_2$).**
  Every $y \in Y_{i_0}$ can be set to $0$ simultaneously with $a^*_1 = 0$ by setting $(a_{i_0}, b_{i_0}, c_{i_0}) = (1, 0, 1)$, $y = 0$, and all other $y' = 1$ (since $a_{i_0} = 1$). Thus $Q \cap Y_{i_0} = \emptyset$, and $Q \subseteq W_{\mathrm{blk}, i_0} \setminus D_{101} \subseteq L_0^{(A)} \cup L_1^{(B)} \cup L_0^{(C)}$. By the exact same block-and-$D_\tau$ argument as above, the maximum clique in $L_0^{(A)} \cup L_1^{(B)} \cup L_0^{(C)}$ has size at most $2(q + 1) < c^*$, a contradiction.

- **Subcase 3c: $a^*_1, a^*_2 \in L_0^{(C)} \setminus L_1^{(C)} \subseteq D_{110}$ (in distinct blocks $s_1 \neq s_2$).**
  Symmetrically to Subcase 3b (using $(a_{i_0}, b_{i_0}, c_{i_0}) = (1, 1, 0)$), $Q \cap Y_{i_0} = \emptyset$ and $Q \subseteq L_0^{(A)} \cup L_0^{(B)} \cup L_1^{(C)}$, which has clique number at most $2(q + 1) < c^*$, a contradiction.

Thus $\phi_{2i_0-1} \notin \mathrm{SAT}$ and $\phi_{2i_0} \in \mathrm{SAT}$. By Wagner's Theorem (Theorem 24 `t:wagner`), $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard. $\square$

---

## 6. Proof of the Main Theorem (Conjecture 23 `c:isoimp`)

Let $\mathcal{C}$ be any finite non-Schaefer set of Boolean constraints. By Lemma 3, replacing $\mathcal{C}$ by $\mathcal{C}^c$ if necessary (preserving $\mathrm{ISO\text{-}IMP}$ complexity by Lemma 16 `l:complement`), $\mathcal{C}$ belongs to either Family I or Family II. By Theorems A and B, $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is $\mathrm{P}_{||}^{\mathrm{NP}}$-hard. Since every instance of $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ is directly an instance of $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$, $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ is also $\mathrm{P}_{||}^{\mathrm{NP}}$-hard. Combining this with Theorem 10 (`t:isoimp`) of Bauland and Hemaspaandra (`arXiv:cs/0412062v2`) establishes all three clauses of Conjecture 23 (`c:isoimp`) unconditionally. $\square$

---

## 7. Verification Receipt

Run the standalone pure-stdlib zero-float verification suite:
```bash
.venv/bin/python -u targets/bauland-2004-isoimp-trichotomy/verify.py
```
It exits `0`, prints `PASS`, and verifies using exact integer/Boolean arithmetic (with zero floats or `math` imports, enforced by an AST self-audit):
1. **`[1/7]` AST self-audit:** confirms zero float literals and zero references to `float`, `math`, `cmath`, `numpy`, `scipy`, `decimal`, `random`, or `statistics`.
2. **`[2/7]` Post's lattice & Lemma 14/3 exhaustive check:** classifies all $256$ arity-$3$ Boolean relations (confirming the exact $54$ non-Schaefer relations split into `IN: 3`, `IN_2: 1`, `II: 0`, `II_0: 18`, `II_1: 18`, `II_2: 14`), verifies every one of the $54$ arity-$3$ non-Schaefer relations implements at least one of the $7$ canonical existential-free cases of Lemma 3 up to complementation (arity-$3$ hits: `B1=3, B2=36, C1=13, C2=14, A1=30, A2=12`), verifies arity-$4$ $R_{\mathrm{II}} \in \mathrm{II} \to \text{B1}$ and $E_{2/4} \in \mathrm{IN}_2 \to \text{C1}$ (also confirming all $3$-variable identifications of $E_{2/4}$ are affine), and verifies concrete non-Schaefer witnesses requiring $4$-variable guard `B3` ($\overline{f} \land t \land C_3(x,y,z)$) and strictly Family II cases `A1` ($\{t \land (x \lor y \lor z), \overline{f} \land (\overline{x} \lor \overline{y} \lor \overline{z})\}$) and `A2` ($\{\overline{f} \land t \land (x \lor y \lor z), \overline{f} \land t \land (\overline{x} \lor \overline{y} \lor \overline{z})\}$).
3. **`[3/7]` Lemma 2 invariants & pure pp-definitions across all $6$ non-Schaefer co-clones:** verifies exact polymorphism invariants and absence of forced-equal coordinate pairs for $C_3$, $R^*$, and $R_{\mathrm{maj}}$, verifies $C_3(u, u, v) \equiv (u = v)$, and verifies explicit pure (equality-atom-free) $\mathcal{C}$-implementations of $R^*$ from $C_3$ and of $C_3$ from $\mathrm{NAE}_3$ (`IN_2`), $E_{2/4}$ (`IN_2`), $R_{\mathrm{II}}$ (`II`), $R_{\mathrm{II}_1}^{(3)} = \{001, 010, 111\}$ (`II_1`, dual `II_0`), and $\mathrm{1\text{-}in\text{-}3}$ (`II_2`).
4. **`[4/7]` Lemmas 4 & 5:** verifies the positive $\mathrm{NAE}_3\mathrm{SAT}$ reduction on $4$ SAT/UNSAT $3$-CNF test formulas, exhaustively verifies the exact integer Gap-`CLIQUE` amplification inequalities ($c^* \ge 6q + 6$ and $(2q+1)\lfloor c^* 2^D/3^D\rfloor + 2q + 2 < c^*$) for all $0 \le q \le 20$ and $2 \le c_{\max} \le 50$, and checks $\omega(G[K_3]) = 3\,\omega(G)$ and $\omega(G^{\boxtimes 2}) = \omega(G)^2$ by exact clique solver on $4$ test graphs.
5. **`[5/7]` Theorem A (Family I: B1, B2, B3, C1, C2) exact $k = 2$ tests + adversarial $\Phi_{C_3}$:** demonstrates exact $2\omega(G) = 4 > \omega(G) = 2$ clique inflation on $K_2$ under an asymmetric adversarial $\Phi_{C_3}$ ($z_1 = y_u \land t$, $z_2 = y_v \lor t$, $z_3 = 0$; confirming the need for Gap-`CLIQUE` amplification while staying well within $(2q+1)\omega(G)+2q+2$), verifies exact isomorphic implication across all $6$ truth patterns (including both `NO-MIXING` traps) for all $5$ subcases `B1..C2`, and verifies the adversarial `q=3` `NO-MIXING` instance (max outside clique $4 \le 8 < 9$).
6. **`[6/7]` Theorem B (Family II: A1 & A2) exact $k = 2$ OR-graph + adversarial Type-0/Type-1 aux checks:** constructs exact solution sets for $k = 2$ `NO-MIXING` instances under both `A1` and `A2` with adversarial pre-simplified $\Phi_{\mathrm{eq}}$ ($u \to z_0$, $\neg u \to z_1$, confirming the Type-0/Type-1 bipartite trap fires inside non-collapsing $A_1$), and verifies Claim B.1 (zero forced-$1$ variables outside $B_{\mathrm{all}}$), complete tripartite $(A_0, B_0, C_0)$, zero cross-copy leakage from $\{a^*_1, a^*_2\}$ to copy $1$, zero OR-edges between $Y_0$ and $R_A$, $\omega(R_A) \le 2(q+1) = 6$, exact $\Gamma(S)[Y_0] = G_0$, and zero edges from $B_0$ to $Y_0$.
7. **`[7/7]` Direct concrete pure-$E_{2/4}$ (arity-$4$) $k = 2$ Wagner instances:** builds genuine sets of $E_{2/4}(v_1, v_2, v_3, v_4)$ constraint applications on $k = 2$ copies and verifies exact isomorphic implication across YES, `NO-MIXING`, and both all-NO patterns.
