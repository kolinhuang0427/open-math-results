# Proof: $\MDLMC_0[M] \in \mathbf{P}$ for $\{\EX, \vee, \dep{}\} \subseteq M \subseteq \{\EX, \vee, \aneg, \true, \false, \dep{}\}$

## 1. Main Theorem

**Theorem 1.** *Let $M$ be any set of operators satisfying*
$$\{\EX, \vee, \dep{}\} \subseteq M \subseteq \{\EX, \vee, \aneg, \true, \false, \dep{}\}.$$
*Then $\MDLMC_0[M]$ is decidable in deterministic polynomial time $O(|\varphi| \cdot |S| \cdot (|S| + |R| + |\varphi|))$ on input $(W = (S, R, \pi), T, \varphi)$.*

**Corollary (Complete $k=0$ Classification).** *Together with Ebbing–Lohmann (`arXiv:1104.1034v2`, `mdl-mc.tex` Theorems 3.3, 3.5, 3.6, 4.4, 4.6, Lemma 5.1, Theorems 5.2, 5.3) and Clarke–Emerson–Sistla (1986), Theorem 1 settles the sole remaining case of Table 2 (`mdl-mc.tex` L433–445) at arity bound $k=0$: for every $M \subseteq \{\AX, \EX, \wedge, \vee, \nor, \aneg, \true, \false, \dep{}\}$, $\MDLMC_0[M]$ is $\mathrm{NP}$-complete if $M$ contains $\{\wedge, \vee, \dep{}\}$, $\{\AX, \vee, \dep{}\}$, $\{\EX, \wedge, \dep{}\}$, $\{\EX, \wedge, \nor\}$, or $\{\vee, \nor\}$, and is in $\mathbf{P}$ otherwise.*

---

## 2. Exact Distributivity & Linear-Size Flat Expansion

Let $W = (S, R, \pi)$ be a Kripke structure, $T \subseteq S$ a team, and $\varphi \in \MDL_0[M]$. By `Definition 2.3` (`mdl-mc.tex` L475, L492–508), every dependence atom in $\varphi$ has arity $0$, so each positive dependence atom is a constancy atom $\dep{q}$ with semantics
$$W, U \models \dep{q} \iff \forall s_1, s_2 \in U,\; (\pi(s_1) \cap \{q\} = \pi(s_2) \cap \{q\}),$$
and each negated dependence atom is $\neg\dep{q}$ with $W, U \models \neg\dep{q} \iff U = \emptyset$ (`mdl-mc.tex` L501).

**Lemma 1 ($\EX$ distributes over $\vee$).** *For all Kripke structures $W = (S, R, \pi)$, teams $T \subseteq S$, and arbitrary $\MDL$ formulas $\psi_1, \psi_2$,*
$$W, T \models \EX(\psi_1 \vee \psi_2) \iff W, T \models (\EX\psi_1) \vee (\EX\psi_2).$$

*Proof.*
- $(\Rightarrow)$ Suppose $W, T \models \EX(\psi_1 \vee \psi_2)$. By `mdl-mc.tex` L507, there exists $T' \subseteq S$ such that $\forall s \in T\, \exists s' \in T'\, ((s, s') \in R)$ and $W, T' \models \psi_1 \vee \psi_2$. By L504, there exist $T'_1, T'_2 \subseteq T'$ with $T' = T'_1 \cup T'_2$, $W, T'_1 \models \psi_1$, and $W, T'_2 \models \psi_2$. Define
  $$T_1 := \{s \in T \mid \exists s' \in T'_1,\, (s, s') \in R\}, \qquad T_2 := \{s \in T \mid \exists s' \in T'_2,\, (s, s') \in R\}.$$
  Since every $s \in T$ has a successor in $T' = T'_1 \cup T'_2$, we have $T = T_1 \cup T_2$. Moreover, by definition of $T_1$ and $T_2$, $T'_1$ witnesses $W, T_1 \models \EX\psi_1$ and $T'_2$ witnesses $W, T_2 \models \EX\psi_2$. Hence $W, T \models (\EX\psi_1) \vee (\EX\psi_2)$.
- $(\Leftarrow)$ Suppose $W, T \models (\EX\psi_1) \vee (\EX\psi_2)$. Then $T = T_1 \cup T_2$ with $W, T_1 \models \EX\psi_1$ and $W, T_2 \models \EX\psi_2$, witnessed by $T'_1, T'_2 \subseteq S$ satisfying $W, T'_1 \models \psi_1$, $W, T'_2 \models \psi_2$, and $\forall s \in T_j\, \exists s' \in T'_j\, ((s, s') \in R)$ for $j \in \{1, 2\}$. Setting $T' := T'_1 \cup T'_2$, we get $W, T' \models \psi_1 \vee \psi_2$ and every $s \in T = T_1 \cup T_2$ has a successor in $T'$. Thus $W, T \models \EX(\psi_1 \vee \psi_2)$. $\blacksquare$

Since $\vee$ is associative and commutative on teams, structural induction using Lemma 1 immediately yields:

**Corollary 1 (Branch-Leaf Expansion).** *Let $\ell_1, \dots, \ell_L$ be the leaves of the syntax tree of $\varphi$ ($L \le |\varphi|$), where leaf $\ell_i$ holds atomic formula $\alpha_i \in \{\true, \false, q, \neg q, \dep{q}, \neg\dep{q}\}$ and has $d_i \le |\varphi|$ occurrences of $\EX$ on the root-to-$\ell_i$ path. Then for all $W, T$,*
$$W, T \models \varphi \iff W, T \models \bigvee_{i=1}^L \EX^{d_i} \alpha_i.$$

---

## 3. Downward Closure, Unitary Elimination, and Constancy Characterization

**Lemma 2 (Downward Closure & Empty-Team Property).** *Every formula $\psi \in \MDL_0[M]$ satisfies $W, \emptyset \models \psi$ and downward closure: if $W, T \models \psi$ and $U \subseteq T$, then $W, U \models \psi$.*

*Proof.* Immediate by structural induction from `mdl-mc.tex` L494–507: all atomic formulas hold on $\emptyset$ and are downward closed; $\vee$ splits inherit $U = (T_1 \cap U) \cup (T_2 \cap U)$; and any successor team $T'$ covering $T$ also covers $U \subseteq T$ (with $T' = \emptyset$ witnessing $\EX\psi$ on $U = \emptyset$). $\blacksquare$

Call a disjunct $\EX^d \alpha$ **unitary** if $\alpha \in \{\true, \false, q, \neg q, \neg\dep{q}\}$ and **constancy** if $\alpha = \dep{q}$. For $w \in S$ and $d \ge 0$, let $\mathrm{Reach}_d(w) \subseteq S$ be the set of worlds reachable from $w$ by a directed walk of length exactly $d$ in $(S, R)$ ($\mathrm{Reach}_0(w) = \{w\}$).

**Lemma 3 (Flatness of Unitary Disjuncts & Constancy Disjuncts).** *For any team $U \subseteq S$ and $d \ge 0$:*
1. *If $\alpha \in \{\false, \neg\dep{q}\}$, then $W, U \models \EX^d \alpha \iff U = \emptyset$.*
2. *If $\alpha \in \{\true, q, \neg q\}$, then $W, U \models \EX^d \alpha \iff \forall w \in U,\, \exists u \in \mathrm{Reach}_d(w)$ such that $W, \{u\} \models \alpha$ (equivalently, $\forall w \in U,\, W, \{w\} \models \EX^d \alpha$).*
3. *For a constancy atom $\dep{q}$,*
   $$W, U \models \EX^d \dep{q} \iff \exists b \in \{0, 1\}\;\forall w \in U\;\exists u \in \mathrm{Reach}_d(w):\; \mathbf{1}[q \in \pi(u)] = b.$$

*Proof.*
- (1) By Lemma 2, $\emptyset \models \EX^d \alpha$. If $U \neq \emptyset$, any sequence of covering teams $U = U^{(0)}, U^{(1)}, \dots, U^{(d)}$ has $U^{(t)} \neq \emptyset$ for every $t$ by induction, so $W, U^{(d)} \not\models \alpha$.
- (2) $(\Rightarrow)$ Downward closure gives $W, \{w\} \models \EX^d \alpha$ for each $w \in U$, and following one successor per step from $w$ produces $u \in \mathrm{Reach}_d(w)$ with $W, \{u\} \models \alpha$. $(\Leftarrow)$ Choose for each $w \in U$ a walk $w = u_{w,0} \to \dots \to u_{w,d}$ with $W, \{u_{w,d}\} \models \alpha$, and set $U^{(t)} := \{u_{w,t} \mid w \in U\}$. Since $\alpha \in \{\true, q, \neg q\}$ is flat ($W, U^{(d)} \models \alpha \iff \forall u \in U^{(d)},\, W, \{u\} \models \alpha$), $U^{(0)}, \dots, U^{(d)}$ witnesses $W, U \models \EX^d \alpha$.
- (3) $(\Rightarrow)$ If $U = U^{(0)}, \dots, U^{(d)}$ witnesses $W, U \models \EX^d \dep{q}$, then $\mathbf{1}[q \in \pi(u)]$ takes a single constant value $b \in \{0, 1\}$ on $U^{(d)}$ (take $b=0$ if $U^{(d)} = \emptyset$), and each $w \in U$ reaches some $u \in U^{(d)} \cap \mathrm{Reach}_d(w)$. $(\Leftarrow)$ Given $b \in \{0, 1\}$, pick one walk $w = u_{w,0} \to \dots \to u_{w,d}$ per $w \in U$ ending at $u_{w,d} \in \mathrm{Reach}_d(w)$ with $\mathbf{1}[q \in \pi(u_{w,d})] = b$; then $U^{(t)} := \{u_{w,t} \mid w \in U\}$ witnesses $W, U \models \EX^d \dep{q}$. $\blacksquare$

Define the set of worlds already covered by unitary disjuncts:
$$F := \{w \in T \mid \text{there is a unitary disjunct } \EX^{d_i}\alpha_i \text{ with } W, \{w\} \models \EX^{d_i}\alpha_i\}.$$

**Lemma 4 (Elimination of Unitary Disjuncts).** *Let $\mathcal{C} = (\EX^{d'_1}\dep{q_1}, \dots, \EX^{d'_r}\dep{q_r})$ be the constancy disjuncts in Corollary 1, sorted so that $0 \le d'_1 \le d'_2 \le \dots \le d'_r$. Setting $T' := T \setminus F$,*
$$W, T \models \varphi \iff W, T' \models \bigvee_{j=1}^r \EX^{d'_j}\dep{q_j}.$$
*(Here the empty disjunction over $r=0$ disjuncts evaluates as $\false$, satisfied iff $T' = \emptyset$.)*

*Proof.*
$(\Leftarrow)$ If $W, T' \models \bigvee_{j=1}^r \EX^{d'_j}\dep{q_j}$, partition the unitary disjuncts with each $w \in F$ placed into a unitary disjunct satisfying $\{w\} \models \EX^{d_i}\alpha_i$; by Lemma 3(1)–(2) each unitary subteam satisfies its disjunct, and combining with the cover of $T'$ satisfies $\bigvee_{i=1}^L \EX^{d_i}\alpha_i$ on $F \cup T' = T$.
$(\Rightarrow)$ If $T = \bigcup_{i=1}^L T_i$ witnesses Corollary 1, every $w \in T_i$ for a unitary disjunct $i$ satisfies $W, \{w\} \models \EX^{d_i}\alpha_i$ by Lemma 2, so $T_i \subseteq F$. Hence the constancy subteams $\{T_j \cap T'\}_{j=1}^r$ cover $T' = T \setminus F$, and by Lemma 2 each $T_j \cap T' \subseteq T_j$ still satisfies $\EX^{d'_j}\dep{q_j}$. $\blacksquare$

---

## 4. Reduction to Prefix-Ordered Clauses & Polynomial-Time Solver

If $T' = \emptyset$, accept (`W, \emptyset \models \varphi`). If $T' \neq \emptyset$ and $r = 0$, reject. Otherwise $r \ge 1$ and $T' \neq \emptyset$.

For each $w \in T'$ and $j \in \{1, \dots, r\}$, define two Boolean flags computable in polynomial time from $\mathrm{Reach}_{d'_j}(w)$:
$$\mathrm{can}_b(w, j) := \bigl(\exists u \in \mathrm{Reach}_{d'_j}(w) \text{ such that } \mathbf{1}[q_j \in \pi(u)] = b\bigr), \qquad b \in \{0, 1\}.$$

By Lemma 3(3) and Lemma 4, $W, T' \models \bigvee_{j=1}^r \EX^{d'_j}\dep{q_j}$ holds if and only if there exists a choice vector $\vec{b} = (b_1, \dots, b_r) \in \{0, 1\}^r$ such that
$$\forall w \in T',\quad \exists j \in \{1, \dots, r\}:\; \mathrm{can}_{b_j}(w, j) = \mathrm{true}.$$

Observe the **World Classification**:
1. If some $w \in T'$ has $\mathrm{can}_0(w, j) = \mathrm{can}_1(w, j) = \mathrm{true}$ for at least one $j$, then $w$ is satisfied for **every** $\vec{b} \in \{0,1\}^r$. Remove all such tautological worlds from $T'$ to obtain $T'' \subseteq T'$.
2. Every $w \in T''$ satisfies $(\mathrm{can}_0(w, j), \mathrm{can}_1(w, j)) \in \{(\mathrm{false},\mathrm{false}), (\mathrm{true},\mathrm{false}), (\mathrm{false},\mathrm{true})\}$ for every $j \in \{1, \dots, r\}$. Moreover,
   $$\mathrm{can}_0(w, j) = \mathrm{can}_1(w, j) = \mathrm{false} \iff \mathrm{Reach}_{d'_j}(w) = \emptyset.$$
3. **Prefix Property:** In any directed graph $(S, R)$, if $w$ has a directed walk of length $d$, then every prefix of that walk gives a directed walk of length $d' \le d$. Therefore $\mathrm{Reach}_{d'}(w) = \emptyset \implies \mathrm{Reach}_d(w) = \emptyset$ for all $d \ge d'$. Since the depths are sorted $0 \le d'_1 \le d'_2 \le \dots \le d'_r$, for each $w \in T''$ there exists an exact index $k_w \in \{0, 1, \dots, r\}$ such that:
   - $\mathrm{Reach}_{d'_j}(w) \neq \emptyset$ for all $1 \le j \le k_w$, and
   - $\mathrm{Reach}_{d'_j}(w) = \emptyset$ for all $k_w < j \le r$.
   If any $w \in T''$ has $k_w = 0$, then no $j$ can cover $w$, so reject immediately.
   Otherwise, each $w \in T''$ has $k_w \in \{1, \dots, r\}$ and uniquely defines a **forbidden length-$k_w$ prefix** $\vec{f}_w \in \{0, 1\}^{k_w}$ (where $(\vec{f}_w)_j = 1 - b_j^*$ for the unique $b_j^*$ with $\mathrm{can}_{b_j^*}(w, j) = \mathrm{true}$) such that $\vec{b} \in \{0, 1\}^r$ satisfies $w$ if and only if
   $$(b_1, \dots, b_{k_w}) \neq \vec{f}_w.$$

**Algorithm `CheckPrefixClauses`($T''$, $r$):**
For $k = 1, \dots, r$, let $F_k := \{\vec{f}_w \mid w \in T'',\, k_w = k\} \subseteq \{0, 1\}^k$ and let $m_{>k} := |\{\vec{f}_w \mid w \in T'',\, k_w > k\}|$.
1. Initialize $S_0 := \{()\} \subseteq \{0, 1\}^0$.
2. For $k = 1, 2, \dots, r$:
   - Compute $S_k := \{\vec{a} \mathbin{\Vert} b \mid \vec{a} \in S_{k-1},\, b \in \{0, 1\}\} \setminus F_k$.
   - If $S_k = \emptyset$, **reject** (`False`).
   - If $|S_k| > m_{>k}$, **accept** (`True`).
3. If the loop completes $k = r$, **accept** (`True`) since $S_r \neq \emptyset$.

**Lemma 5 (Correctness & Pigeonhole Early-Exit).** *`CheckPrefixClauses` accepts iff $\exists \vec{b} \in \{0, 1\}^r$ satisfying $\vec{b}[1..k_w] \neq \vec{f}_w$ for all $w \in T''$.*

*Proof.* By induction on $k$, $S_k$ is the **exact** set of prefixes $\vec{a} \in \{0, 1\}^k$ avoiding all $\vec{f}_w$ with $k_w \le k$.
- If $S_k = \emptyset$, no $\vec{b} \in \{0,1\}^r$ can avoid all constraints of length $\le k$, so rejecting is sound.
- Suppose at step $k$ we have $|S_k| > m_{>k}$. Every constraint $\vec{f}_w$ with $k_w > k$ has a unique length-$k$ prefix $\vec{f}_w[1..k] \in \{0, 1\}^k$, so the set $P_{>k} := \{\vec{f}_w[1..k] \mid w \in T'',\, k_w > k\}$ satisfies $|P_{>k}| \le m_{>k} < |S_k|$. Hence there exists $\vec{a}^* \in S_k \setminus P_{>k}$. Extending $\vec{a}^*$ arbitrarily (e.g., $\vec{b} := \vec{a}^* \mathbin{\Vert} 0^{r-k}$) satisfies every constraint of length $\le k$ (since $\vec{a}^* \in S_k$) and every constraint of length $> k$ (since $\vec{b}[1..k] = \vec{a}^* \neq \vec{f}_w[1..k]$), so accepting is sound.
- At $k = r$, $S_r$ is the exact set of satisfying full vectors $\vec{b} \in \{0, 1\}^r$. $\blacksquare$

---

## 5. Complexity Analysis

Let $n = |S|$, $e = |R|$, and $s = |\varphi|$.
1. Parsing $\varphi$ and extracting the $L \le s$ leaves $(d_i, \alpha_i)$ takes $O(s)$ time, with $d_{\max} := \max_i d_i \le s$.
2. Computing $\mathrm{Reach}_d(w)$ for all $w \in S$ and $0 \le d \le d_{\max}$ via $d_{\max}$ breadth-first frontier steps takes $O(d_{\max} \cdot n \cdot (n + e)) \le O(s \cdot n \cdot (n + e))$ time.
3. Computing $F$, $T'$, $\mathrm{can}_b(w, j)$, and the forbidden prefixes $\{\vec{f}_w\}_{w \in T''}$ inspects at most $n$ worlds and $r \le s$ disjuncts, taking $O(s \cdot n^2)$ time.
4. In `CheckPrefixClauses`: prior to any step $k$ that runs, the early-exit test at step $k-1$ did not fire (note $|S_0| = 1 \le m_{>0}$ unless $m_{>0} = 0$ where $T'' = \emptyset$), so $|S_{k-1}| \le m_{>k-1} \le |T''| \le n$. Thus step $k$ generates at most $2|S_{k-1}| \le 2n$ candidate tuples of length $k \le r \le s$ and checks membership in $F_k$ (size $\le n$). Across $r \le s$ steps, this takes $O(s^2 \cdot n)$ deterministic time.

Summing all phases, the total deterministic running time is
$$O\bigl(|\varphi| \cdot |S| \cdot (|S| + |R| + |\varphi|)\bigr),$$
proving $\MDLMC_0[M] \in \mathbf{P}$. $\blacksquare$
