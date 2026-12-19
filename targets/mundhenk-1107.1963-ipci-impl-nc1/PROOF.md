# Proof: $\mathrm{FE}(\mathrm{IPC}_i^C)$ and $\mathrm{FE}(\mathrm{KC}_i^C)$ Are $\mathsf{NC}^1$-complete for Every Fixed $i$ and Every Disjunction-Free Connective Set $C \subseteq \{\bot, \wedge, \Rightarrow\}$ Containing $\Rightarrow$

## Main Theorem

> **Theorem.** Fix any integer $i \ge 0$ and any connective set $C$ with $\{\Rightarrow\} \subseteq C \subseteq \{\bot, \wedge, \Rightarrow\}$, assuming $i \ge 1$ whenever $\bot \notin C$. Then the model checking problems $\mathrm{FE}(\mathrm{IPC}_i^C)$ and $\mathrm{FE}(\mathrm{KC}_i^C)$ lie in `DLOGTIME`-uniform $\mathsf{NC}^1$ (hence also in $\mathsf{L}$-uniform $\mathsf{NC}^1$ and $\mathsf{L}$) and are **$\mathsf{NC}^1$-complete** under logspace many-one reductions ($\le_m^{\log}$).
>
> In particular, for every fixed $i \ge 1$, the model checking problems $\mathrm{FE}(\mathrm{IPC}_i^{\Rightarrow})$ and $\mathrm{FE}(\mathrm{KC}_i^{\Rightarrow})$ (both with and without $\bot$) are $\mathsf{NC}^1$-complete. The same holds over any class of finite preorders recognizable in `DLOGTIME`-uniform $\mathsf{NC}^1$ containing the 1-state reflexive frame (including finite reflexive-transitive trees, which are recognizable in `DLOGTIME`-uniform $\mathsf{AC}^0$ / $\mathsf{L}$).

*(Scope note: $i$ is a fixed constant for each problem $\mathrm{FE}(\mathrm{IPC}_i^C)$, matching the definition of $L_i$ in `arXiv:1107.1963v3`, Section 2 and Section 5. Note also that $\mathrm{FE}(\mathrm{IPC}_i^C)$ with $\bot$ allowed and $i = 0$ is included. By contrast, when $C$ includes $\vee$, $\mathrm{FE}(\mathrm{IPC}_1)$ is $\mathsf{AC}^1$-complete by Mundhenk–Weiss 2011 and $\mathrm{FE}(\mathrm{IPC}_2), \mathrm{FE}(\mathrm{KC}_2)$ are $\mathsf{P}$-complete by Theorem `thm:KC2-P-hard` of `arXiv:1107.1963v3`.)*

---

## Part 1: Self-Contained Proof of Local Finiteness (Diego's Theorem)

Fix $i \ge 0$ and let $P := \{p_1, \dots, p_i\}$ ($P = \emptyset$ if $i = 0$). Let $\mathcal{F}_{i}$ denote the set of all intuitionistic formulas over variables in $P$ using connectives in $\{\bot, \wedge, \Rightarrow\}$. For any finite preorder $\mathfrak{M} = (U, R, \xi)$ over $P$, write $\mathrm{atom}_{\mathfrak{M}}(u) := \{p \in P : u \in \xi(p)\}$ and $\llbracket \varphi \rrbracket_{\mathfrak{M}} := \{u \in U : \mathfrak{M}, u \models \varphi\}$. Note that $\mathfrak{M} \models \varphi$ means $\llbracket \varphi \rrbracket_{\mathfrak{M}} = U$.

> **Lemma 1 (Poset quotient).** Given a finite preorder $\mathfrak{M} = (U, R, \xi)$ over $P$, define $u \sim v \iff (u R v \wedge v R u)$. Then $\sim$ is an equivalence relation, the quotient $\mathfrak{M}/{\sim} = (U/{\sim}, \le, \bar{\xi})$ defined by $[u] \le [v] \iff u R v$ and $[u] \in \bar{\xi}(p) \iff u \in \xi(p)$ is a well-defined finite poset with monotone valuation, and for every formula $\varphi$ over $P$ and every $u \in U$,
> $$\mathfrak{M}, u \models \varphi \iff \mathfrak{M}/{\sim}, [u] \models \varphi.$$

**Proof.** Reflexivity, symmetry, and transitivity of $\sim$ follow directly from reflexivity and transitivity of $R$. Well-definedness of $\le$ follows from transitivity of $R$; antisymmetry of $\le$ holds by definition of $\sim$. Monotonicity of $\xi$ ensures $u \sim v \implies (u \in \xi(p) \iff v \in \xi(p))$, so $\bar{\xi}$ is well-defined and monotone. The equivalence $\mathfrak{M}, u \models \varphi \iff \mathfrak{M}/{\sim}, [u] \models \varphi$ follows by immediate structural induction on $\varphi$. $\square$

For a finite poset $\mathfrak{M} = (U, \le, \xi)$ over $P$ and $w \in U$, write $w^\wedge := \{v \in U : w < v\}$ for the set of strict successors of $w$ (where $w < v$ means $w \le v \wedge w \neq v$). By monotonicity, $\mathrm{atom}_{\mathfrak{M}}(w) \subseteq \bigcap_{v \in w^\wedge} \mathrm{atom}_{\mathfrak{M}}(v)$ whenever $w^\wedge \neq \emptyset$. Call $w \in U$ **inductive** if $w^\wedge \neq \emptyset$ and $\mathrm{atom}_{\mathfrak{M}}(w) = \bigcap_{v \in w^\wedge} \mathrm{atom}_{\mathfrak{M}}(v)$.

> **Lemma 2 (Inductive-node invariance for disjunction-free formulas).** Let $\mathfrak{M} = (U, \le, \xi)$ be a finite poset over $P$, let $w \in U$ be an inductive node, and let $\mathfrak{M}^- := (U \setminus \{w\}, \le|_{U \setminus \{w\}}, \xi|_{U \setminus \{w\}})$. Then for every formula $\varphi \in \mathcal{F}_i$:
> 1. If $\mathfrak{M}, v \models \varphi$ for all $v \in w^\wedge$, then $\mathfrak{M}, w \models \varphi$.
> 2. For every $u \in U \setminus \{w\}$, $\mathfrak{M}, u \models \varphi \iff \mathfrak{M}^-, u \models \varphi$.
> 3. Consequently, if $\mathfrak{M}^- \models \varphi$, then $\mathfrak{M} \models \varphi$.

**Proof.** Note that $\mathfrak{M}^-$ is a valid finite poset with monotone valuation (and is nonempty since $w^\wedge \neq \emptyset$).

*(1)* Structural induction on $\varphi \in \mathcal{F}_i$:
- $\varphi = \bot$: impossible, since $w^\wedge \neq \emptyset$ and no $v \in w^\wedge$ satisfies $\bot$.
- $\varphi = p \in P$: $p \in \mathrm{atom}_{\mathfrak{M}}(v)$ for all $v \in w^\wedge$ implies $p \in \bigcap_{v \in w^\wedge} \mathrm{atom}_{\mathfrak{M}}(v) = \mathrm{atom}_{\mathfrak{M}}(w)$, so $\mathfrak{M}, w \models p$.
- $\varphi = \alpha \wedge \beta$: by the hypothesis and IH applied to $\alpha$ and $\beta$, both $\mathfrak{M}, w \models \alpha$ and $\mathfrak{M}, w \models \beta$ hold.
- $\varphi = \alpha \Rightarrow \beta$: assume $\mathfrak{M}, v \models \alpha \Rightarrow \beta$ for all $v \in w^\wedge$. Take any $u \in U$ with $w \le u$ and $\mathfrak{M}, u \models \alpha$. If $u > w$, then $u \in w^\wedge$, so $\mathfrak{M}, u \models \alpha \Rightarrow \beta$ (and $u \le u$) directly gives $\mathfrak{M}, u \models \beta$. If $u = w$, then for every $v \in w^\wedge$, monotonicity gives $\mathfrak{M}, v \models \alpha$, hence $\mathfrak{M}, v \models \alpha \Rightarrow \beta$ gives $\mathfrak{M}, v \models \beta$; by IH applied to $\beta$, we conclude $\mathfrak{M}, w \models \beta$. Thus $\mathfrak{M}, w \models \alpha \Rightarrow \beta$.

*(2)* Structural induction on $\varphi \in \mathcal{F}_i$, simultaneously for all $u \in U \setminus \{w\}$:
- $\varphi = \bot$, $\varphi = p \in P$, and $\varphi = \alpha \wedge \beta$ are immediate (the atomic cases because $\xi$ is restricted directly, and $\wedge$ by IH).
- $\varphi = \alpha \Rightarrow \beta$:
  - ($\Rightarrow$) Suppose $\mathfrak{M}, u \models \alpha \Rightarrow \beta$. For any $v \in U \setminus \{w\}$ with $u \le v$ and $\mathfrak{M}^-, v \models \alpha$, IH yields $\mathfrak{M}, v \models \alpha$, hence $\mathfrak{M}, v \models \beta$, hence IH yields $\mathfrak{M}^-, v \models \beta$.
  - ($\Leftarrow$) Suppose $\mathfrak{M}^-, u \models \alpha \Rightarrow \beta$. Take any $v \in U$ with $u \le v$ and $\mathfrak{M}, v \models \alpha$. If $v \neq w$, IH gives $\mathfrak{M}^-, v \models \alpha \implies \mathfrak{M}^-, v \models \beta \implies \mathfrak{M}, v \models \beta$. If $v = w$, then every $v' \in w^\wedge$ satisfies $u \le w < v'$ (hence $u \le v'$ and $v' \in U \setminus \{w\}$) and $\mathfrak{M}, v' \models \alpha$ (by monotonicity from $\mathfrak{M}, w \models \alpha$). By IH, $\mathfrak{M}^-, v' \models \alpha$, hence $\mathfrak{M}^-, v' \models \beta$, hence by IH again $\mathfrak{M}, v' \models \beta$. Since this holds for all $v' \in w^\wedge$, part (1) applied to $\beta$ gives $\mathfrak{M}, w \models \beta$. Thus $\mathfrak{M}, u \models \alpha \Rightarrow \beta$.

*(3)* If $\mathfrak{M}^- \models \varphi$, then (2) gives $\mathfrak{M}, u \models \varphi$ for all $u \in U \setminus \{w\}$; in particular this holds for all $v \in w^\wedge$, so (1) gives $\mathfrak{M}, w \models \varphi$. $\square$

> **Lemma 3 (Finite universal model $E_i$ and finiteness of equivalence classes).** For every fixed $i \ge 0$, there exists a finite poset $E_i$ over $P$ (with height $\le i$) such that for all $\varphi, \psi \in \mathcal{F}_i$:
> $$\llbracket \varphi \rrbracket_{E_i} = \llbracket \psi \rrbracket_{E_i} \iff \bigl(\forall \text{ finite preorder } \mathfrak{M} \text{ over } P,\ \forall s \in \mathfrak{M},\ \mathfrak{M}, s \models \varphi \iff \mathfrak{M}, s \models \psi\bigr).$$
> Consequently, $\mathcal{F}_i$ has at most $2^{|E_i|} < \infty$ pairwise inequivalent formulas over finite preorders.

**Proof.** Define the **height** of a node $u$ in a finite poset by $h(u) := 0$ if $u^\wedge = \emptyset$, and $h(u) := 1 + \max_{v \in u^\wedge} h(v)$ otherwise. In any finite **non-inductive** poset $\mathfrak{M}$ over $P$, every non-maximal node $u$ satisfies $\mathrm{atom}_{\mathfrak{M}}(u) \subsetneq \bigcap_{v \in u^\wedge} \mathrm{atom}_{\mathfrak{M}}(v) \subseteq \mathrm{atom}_{\mathfrak{M}}(v)$, so $|\mathrm{atom}_{\mathfrak{M}}(u)| < |\mathrm{atom}_{\mathfrak{M}}(v)|$ for every $v \in u^\wedge$. By induction on $h(u)$, every node satisfies $h(u) \le i - |\mathrm{atom}_{\mathfrak{M}}(u)| \le i$.

Construct the finite poset $E_i = \bigcup_{d=0}^i E_i^{(d)}$ inductively by level $d = 0, \dots, i$:
- $E_i^{(0)} := \{(Q, \emptyset) : Q \subseteq P\}$ (pairwise incomparable), with $\mathrm{atom}_{E_i}(Q, \emptyset) := Q$.
- For $d = 1, \dots, i$: let $E_i^{(<d)} := \bigcup_{r=0}^{d-1} E_i^{(r)}$. Let $E_i^{(d)}$ be the set of all pairs $(Q, S)$ such that $S \subseteq E_i^{(<d)}$ is a nonempty antichain (under the order already defined on $E_i^{(<d)}$) containing at least one element of $E_i^{(d-1)}$, and $Q \subsetneq \bigcap_{y \in S} \mathrm{atom}_{E_i}(y)$. Define $\mathrm{atom}_{E_i}(Q, S) := Q$, and define $x >_{E_i} (Q, S) \iff \exists y \in S,\ x \ge_{E_i} y$ (with $x \ge_{E_i} x$ reflexively).

By construction, $E_i$ is a finite poset (strictly decreasing in level along $<_{E_i}$, hence acyclic; transitive since $y \in S$ and $z \ge_{E_i} x \ge_{E_i} y$ gives $z \ge_{E_i} y$), its valuation is monotone (since $Q \subsetneq \bigcap_{y \in S} \mathrm{atom}_{E_i}(y)$), and every node $(Q, S) \in E_i^{(d)}$ has exact height $d$ (and satisfies $d \le i - |Q|$ by induction on $d$).

Define $f : \mathfrak{M} \to E_i$ for any finite non-inductive poset $\mathfrak{M}$ by induction on $h_{\mathfrak{M}}(u)$:
- If $h_{\mathfrak{M}}(u) = 0$: $f(u) := (\mathrm{atom}_{\mathfrak{M}}(u), \emptyset) \in E_i^{(0)}$.
- If $h_{\mathfrak{M}}(u) \ge 1$: let $S := \min_{E_i}(\{f(v) : v \in u^\wedge\})$ be the set of $\le_{E_i}$-minimal elements of $\{f(v) : v \in u^\wedge\}$. Since $u^\wedge$ is finite and nonempty, $S$ is a nonempty antichain in $E_i$. For every $y \in S$, choose $v \in u^\wedge$ with $f(v) = y$; by IH, $\mathrm{atom}_{E_i}(y) = \mathrm{atom}_{\mathfrak{M}}(v)$ and $h_{E_i}(y) \le i - |\mathrm{atom}_{\mathfrak{M}}(v)|$. Since $u$ is non-inductive, $\mathrm{atom}_{\mathfrak{M}}(u) \subsetneq \bigcap_{v \in u^\wedge} \mathrm{atom}_{\mathfrak{M}}(v) \subseteq \bigcap_{y \in S} \mathrm{atom}_{E_i}(y)$. Also $d' := 1 + \max_{y \in S} h_{E_i}(y) \le 1 + \max_{y \in S} (i - |\mathrm{atom}_{E_i}(y)|) \le i - |\mathrm{atom}_{\mathfrak{M}}(u)| \le i$. Hence $f(u) := (\mathrm{atom}_{\mathfrak{M}}(u), S) \in E_i^{(d')} \subseteq E_i$ is well-defined!

By induction on $h_{\mathfrak{M}}(u)$, $f$ is a **p-morphism** from $\mathfrak{M}$ to $E_i$:
1. $\mathrm{atom}_{E_i}(f(u)) = \mathrm{atom}_{\mathfrak{M}}(u)$.
2. *(Forth)* If $u < v$, then $f(v) \in \{f(v') : v' \in u^\wedge\}$, so some $y \in S$ satisfies $y \le_{E_i} f(v)$, hence $f(u) <_{E_i} f(v)$.
3. *(Back)* If $f(u) <_{E_i} z$, then some $y \in S$ satisfies $y \le_{E_i} z$. Pick $v \in u^\wedge$ with $f(v) = y$. If $y = z$, then $u < v$ and $f(v) = z$; if $y <_{E_i} z$, then by IH (back property at $v$), there exists $v' > v > u$ with $f(v') = z$.

By standard structural induction on $\varphi$ (valid for all `IL`-formulas), $\mathfrak{M}, u \models \varphi \iff E_i, f(u) \models \varphi$ for all $u \in \mathfrak{M}$.

Finally, prove the equivalence in the lemma:
- ($\Leftarrow$) Immediate, since $E_i$ is a finite preorder over $P$.
- ($\Rightarrow$) Suppose $\llbracket \varphi \rrbracket_{E_i} = \llbracket \psi \rrbracket_{E_i}$. Then $E_i \models (\varphi \Rightarrow \psi)$ and $E_i \models (\psi \Rightarrow \varphi)$. Let $\mathfrak{M}$ be any finite preorder over $P$ and $s \in \mathfrak{M}$. Form the poset quotient $\mathfrak{M}/{\sim}$ (Lemma 1), and repeatedly delete inductive nodes one by one until a finite non-inductive poset $\mathfrak{M}^{\mathrm{red}}$ remains. By the p-morphism $f : \mathfrak{M}^{\mathrm{red}} \to E_i$, we have $\mathfrak{M}^{\mathrm{red}} \models (\varphi \Rightarrow \psi)$ and $\mathfrak{M}^{\mathrm{red}} \models (\psi \Rightarrow \varphi)$. Reinserting the deleted inductive nodes in reverse order and applying Lemma 2(3) to $(\varphi \Rightarrow \psi)$ and $(\psi \Rightarrow \varphi) \in \mathcal{F}_i$ yields $\mathfrak{M}/{\sim} \models (\varphi \Rightarrow \psi)$ and $\mathfrak{M}/{\sim} \models (\psi \Rightarrow \varphi)$. By Lemma 1, $\mathfrak{M} \models (\varphi \Rightarrow \psi)$ and $\mathfrak{M} \models (\psi \Rightarrow \varphi)$. Since $\mathfrak{M}$ is reflexive ($s R s$), $\mathfrak{M}, s \models \varphi \iff \mathfrak{M}, s \models \psi$. $\square$

*(Remark: Our proof of Lemma 3 gives $|E_0| = 1$, $|E_1| = 3$, and a finite upper bound $|E_i| < \infty$ for every fixed $i \ge 0$, without citing any external result! Note that $E_i$ is also strictly finite in the classical literature of Diego 1966, McKay 1968, and Urquhart 1974.)*

---

## Part 2: `DLOGTIME`-Uniform $\mathsf{NC}^1$ Upper Bound

Fix $i \ge 0$ and $\{\Rightarrow\} \subseteq C \subseteq \{\bot, \wedge, \Rightarrow\}$ (with $i \ge 1$ if $\bot \notin C$). Let $A_{i,C} \subseteq 2^{E_i}$ be the finite set of truth sets $\llbracket \varphi \rrbracket_{E_i}$ realized by formulas $\varphi$ over $P = \{p_1, \dots, p_i\}$ using connectives in $C$. By Lemma 3, $K := |A_{i,C}| \le 2^{|E_i|}$ is a fixed finite constant depending only on $i$ and $C$. Equip $A_{i,C}$ with its exact operations induced by $\mathrm{Up}(E_i)$:
- $\bot_{A} := \emptyset$ (if $\bot \in C$),
- $X \wedge_{A} Y := X \cap Y$ (if $\wedge \in C$),
- $X \Rightarrow_{A} Y := \{u \in E_i : \forall v \ge_{E_i} u,\ (v \in X \implies v \in Y)\}$.

For each $c \in A_{i,C}$, fix **one** concrete representative formula $\varphi_c$ over $P$ using connectives in $C$ such that $\llbracket \varphi_c \rrbracket_{E_i} = c$. Because $A_{i,C}$ is finite and fixed, the maximum size $S_{i,C} := \max_{c \in A_{i,C}} |\varphi_c|$ and maximum nesting depth $D_{i,C} := \max_{c \in A_{i,C}} \mathrm{depth}(\varphi_c)$ are **fixed constants** independent of the input $\langle \varphi, \mathfrak{M}, s \rangle$.

Given an input instance $\langle \varphi, \mathfrak{M}, s \rangle$ (with $\mathfrak{M} = (U, R, \xi)$, encoded as in `arXiv:1107.1963v3` Section 2):

1. **Instance validation (uniform $\mathsf{AC}^0$):**
   Check that $U$ is nonempty, $s \in U$, $R$ is reflexive ($\forall u \in U,\ R(u, u)$) and transitive ($\forall u, v, w \in U,\ (R(u, v) \wedge R(v, w)) \to R(u, w)$), and for every variable $x$ in the domain of $\xi$, $\xi(x)$ is monotone ($\forall u, v \in U,\ (R(u, v) \wedge \xi(x)(u)) \to \xi(x)(v)$). (For $\mathrm{KC}$, additionally check directedness: $\forall u, v \in U,\ \exists w \in U,\ R(u, w) \wedge R(v, w)$. For finite reflexive-transitive trees, additionally check antisymmetry $\forall u, v \in U,\ (R(u, v) \wedge R(v, u)) \to u = v$, existence of a root $\exists r \in U,\ \forall u \in U,\ R(r, u)$, and chain-ordered ancestors $\forall u, v, w \in U,\ (R(v, u) \wedge R(w, u)) \to (R(v, w) \vee R(w, v))$, all in uniform $\mathsf{AC}^0$.) Syntactic well-formedness of $\varphi$ (balanced parentheses and valid connectives in $C$) is checked in `DLOGTIME`-uniform $\mathsf{TC}^0 \subseteq \mathsf{NC}^1$.

2. **Variable counting and renaming (uniform $\mathsf{AC}^0$):**
   Because $i$ is a fixed constant, identify the distinct variable names appearing in $\varphi$ in order of first appearance! Specifically, for each variable occurrence position $t$ in $\varphi$, define $\mathrm{first}(t) \iff \forall t' < t,\ \mathrm{var}(t') \neq \mathrm{var}(t)$ (comparing variable tokens in $\mathsf{AC}^0$). Reject if there exist $i + 1$ distinct positions $t_1 < \dots < t_{i+1}$ with $\bigwedge_{r=1}^{i+1} \mathrm{first}(t_r)$ (an `AC^0` formula of size $O(|\varphi|^{i+1})$ and depth $O(1)$!). Otherwise, let $r \in \{0, \dots, i\}$ be the count of distinct variables appearing in $\varphi$. For each $j \in \{1, \dots, r\}$, locate the unique position $\mathrm{pos}_j$ that is the $j$-th position satisfying $\mathrm{first}$ (again an `AC^0` formula of size $O(|\varphi|^{i+1})$ and depth $O(1)$!). Rename each variable occurrence $t$ to $p_j$ where $\mathrm{var}(t) = \mathrm{var}(\mathrm{pos}_j)$, obtaining a formula $\tilde{\varphi}$ over $P = \{p_1, \dots, p_i\}$; correspondingly define the renamed valuation $\tilde{\xi}(p_j)(u) := \xi(\mathrm{var}(\mathrm{pos}_j))(u)$ for $1 \le j \le r$ (and $\emptyset$ for $r < j \le i$), computed in uniform $\mathsf{AC}^0$. Clearly $\mathfrak{M}, s \models \varphi \iff \tilde{\mathfrak{M}}, s \models \tilde{\varphi}$ (where $\tilde{\mathfrak{M}} = (U, R, \tilde{\xi})$).

3. **Formula equivalence class in $A_{i,C}$ (uniform $\mathsf{NC}^1$):**
   Evaluating a formula $\tilde{\varphi}$ over the **fixed finite algebra** $(A_{i,C}, \{\bot_A, \wedge_A, \Rightarrow_A\} \cap C)$ of constant size $K = O_i(1)$ (assigning generator $p_j \mapsto \llbracket p_j \rrbracket_{E_i} \in A_{i,C}$) yields $c^* := \llbracket \tilde{\varphi} \rrbracket_{E_i} \in A_{i,C}$. By Buss's (1987) formula evaluation algorithm extended to any fixed finite algebra (also Barrington–Immerman–Straubing 1990, and Spira's theorem for fixed finite algebras — see e.g. `arXiv:1503.00275v2`, Section 6), this evaluation runs in `DLOGTIME`-uniform $\mathsf{NC}^1$!
   *(Brief self-contained sketch: recursively balance $\tilde{\varphi}$ via a standard $\frac{1}{3}$–$\frac{2}{3}$ tree separator, or directly apply Buss's pebble-game `ALOGTIME` algorithm storing unary transition functions $A_{i,C} \to A_{i,C}$—of which there are only $K^K = O_i(1)$!—for every single-hole context encountered on the `O(log |\tilde{\varphi}|)`-depth recursion stack; an alternating Turing machine checks `[c^* = c]` in $O(\log |\tilde{\varphi}|)$ time, hence `DLOGTIME`-uniform $\mathsf{NC}^1$!)*

4. **Model checking of the fixed representatives $\varphi_c$ (uniform $\mathsf{AC}^0$):**
   For every $c \in A_{i,C}$ in parallel, evaluate $\tilde{\mathfrak{M}}, s \models \varphi_c$ by parallel bottom-up tabulation over the constant-size syntax tree of $\varphi_c$: for each subformula $\psi$ of $\varphi_c$ (ordered by increasing depth $0, 1, \dots, D_{i,C}$) and every state $u \in U$, compute the bit $T_{\psi}(u) := [\tilde{\mathfrak{M}}, u \models \psi]$:
   - $T_{\bot}(u) := 0$;
   - $T_{p_j}(u) := \tilde{\xi}(p_j)(u)$;
   - $T_{\alpha \wedge \beta}(u) := T_{\alpha}(u) \wedge T_{\beta}(u)$;
   - $T_{\alpha \Rightarrow \beta}(u) := \bigwedge_{v \in U} \bigl(\neg R(u, v) \vee \neg T_{\alpha}(v) \vee T_{\beta}(v)\bigr)$.
   Since $|\varphi_c| \le S_{i,C} = O_i(1)$ and $D_{i,C} = O_i(1)$, each representative requires depth $O(D_{i,C}) = O_i(1)$ and size $O(S_{i,C} \cdot |U|^2) = O_i(|U|^2)$, computable in `DLOGTIME`-uniform $\mathsf{AC}^0$!

5. **Final lookup (uniform $\mathsf{NC}^1$):**
   Accept iff the instance is valid AND
   $$\bigvee_{c \in A_{i,C}} \Bigl(\bigl[\llbracket \tilde{\varphi} \rrbracket_{E_i} = c\bigr] \wedge T_{\varphi_c}(s)\Bigr).$$
   By Lemma 3, since $\llbracket \tilde{\varphi} \rrbracket_{E_i} = \llbracket \varphi_{c^*} \rrbracket_{E_i}$ and $\tilde{\mathfrak{M}}$ is a finite preorder over $P$, we have $\tilde{\mathfrak{M}}, s \models \tilde{\varphi} \iff \tilde{\mathfrak{M}}, s \models \varphi_{c^*} \iff T_{\varphi_{c^*}}(s) = 1$. Since $|A_{i,C}| = K = O_i(1)$, the whole decision procedure runs in `DLOGTIME`-uniform $\mathsf{NC}^1$ (hence also in $\mathsf{L}$-uniform $\mathsf{NC}^1$). $\square$

*(Remark on exact $\mathsf{NC}^1$ circuit size when $R$ is an adjacency matrix: notice step 4 has depth $O_i(1)$ with unbounded fan-in gates of fan-in $\le |U|$. Converting each unbounded-fan-in gate of fan-in $|U|$ into a binary tree of fan-in-2 gates gives depth $O_i(\log |U|)$ and size $O_i(|U|^2)$, which is genuine bounded-fan-in `DLOGTIME`-uniform $\mathsf{NC}^1$! Also notice that if the input uses $0$-variable formulas with $\bot$ allowed, step 2 handles $r = 0$ seamlessly.)*

*(Remark on `DLOGTIME`-uniformity of step 3: to be 100% rigorous about `DLOGTIME`-uniform $\mathsf{NC}^1 = \mathsf{ALOGTIME}$, Buss's (1987) `ALOGTIME` algorithm evaluates any Boolean formula; by the exact same `ALOGTIME` evaluation (or Spira rebalancing / Barrington–Immerman–Straubing 1990 for word/formula evaluation over any fixed finite algebra $A$ of size $K$—encoding each element of $A$ in $\lceil \log_2 K \rceil = O(1)$ bits and each unary map $A \to A$ in $K \lceil \log_2 K \rceil = O(1)$ bits), evaluating $\tilde{\varphi}$ over $A_{i,C}$ lies in `DLOGTIME`-uniform $\mathsf{NC}^1$!)*

---

## Part 3: $\mathsf{NC}^1$-Hardness

We prove $\mathsf{BFVP} \le_m^{\log} \mathrm{FE}(\mathrm{KC}_i^C) \le_m^{\log} \mathrm{FE}(\mathrm{IPC}_i^C)$ (where $\mathsf{BFVP}$ is the Boolean Formula Value Problem for variable-free Boolean formulas over $\{0, 1, \neg, \wedge, \vee\}$, which is $\mathsf{NC}^1$-complete under logspace many-one reductions by Buss 1987).

Let $\mathfrak{M}_0 := (\{u_0\}, \{(u_0, u_0)\}, \xi_0)$ be the 1-state reflexive frame (which is a finite directed preorder, hence a valid $\mathrm{KC}$ model, valid $\mathrm{IPC}$ model, and valid reflexive-transitive tree!). Define the constant-false formula $F$ in $\mathrm{IPC}_i^C$ by:
- $F := \bot$ if $\bot \in C$;
- $F := p_1$ (with $\xi_0(p_1) := \emptyset$, which is trivially monotone on a 1-state frame!) if $\bot \notin C$ (in which case $i \ge 1$ by assumption).

Note that $\mathfrak{M}_0, u_0 \not\models F$, and on the 1-state reflexive frame $\mathfrak{M}_0$, $\mathfrak{M}_0, u_0 \models (\alpha \Rightarrow \beta) \iff (\mathfrak{M}_0, u_0 \not\models \alpha \text{ or } \mathfrak{M}_0, u_0 \models \beta)$, so $\Rightarrow$ behaves identically to classical implication! Translate any Boolean formula $\psi$ over $\{0, 1, \neg, \wedge, \vee\}$ recursively into a formula $\tau(\psi)$ using only $F$ and $\Rightarrow$ (hence in $C$!):
- $\tau(0) := F$, $\quad \tau(1) := (F \Rightarrow F)$,
- $\tau(\neg \alpha) := (\tau(\alpha) \Rightarrow F)$,
- $\tau(\alpha \vee \beta) := ((\tau(\alpha) \Rightarrow F) \Rightarrow \tau(\beta))$,
- $\tau(\alpha \wedge \beta) := ((\tau(\alpha) \Rightarrow (\tau(\beta) \Rightarrow F)) \Rightarrow F)$.

Check all 4 truth-value cases on $\mathfrak{M}_0$:
- $\tau(\alpha \vee \beta)$: $(\neg \alpha) \to \beta \equiv \alpha \vee \beta$.
- $\tau(\alpha \wedge \beta)$: $\neg(\alpha \to \neg \beta) \equiv \alpha \wedge \beta$.
Every recursive rule uses each subformula $\tau(\alpha), \tau(\beta)$ **exactly once**, so $|\tau(\psi)| = O(|\psi|)$ (linear size!). Clearly $\tau(\psi)$ is computable in $O(\log |\psi|)$ space (standard recursive-descent/counter stack-free rewriting of parentheses). Therefore $\psi$ evaluates to $1$ iff $\mathfrak{M}_0, u_0 \models \tau(\psi)$, establishing $\mathsf{NC}^1$-hardness (and hence $\mathsf{NC}^1$-completeness) under $\le_m^{\log}$ for both $\mathrm{FE}(\mathrm{KC}_i^C)$ and $\mathrm{FE}(\mathrm{IPC}_i^C)$ (and for finite reflexive-transitive trees). $\square$

*(Remark: Even for $i = 0$ with $\bot \in C$, the theorem recovers the $\mathsf{NC}^1$-completeness of $\mathrm{FE}(\mathrm{IPC}_0^{\Rightarrow})$ and $\mathrm{FE}(\mathrm{KC}_0^{\Rightarrow})$; for $i = 1$ without $\bot$, it matches Mundhenk–Weiss 2011; and for every $i \ge 2$, it settles the open question of `arXiv:1107.1963v3` Section 5 affirmatively with the tightest possible class $\mathsf{NC}^1$!)*
