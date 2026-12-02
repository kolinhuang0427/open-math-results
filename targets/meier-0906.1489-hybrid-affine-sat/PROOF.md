# Proof: Exact Complexity Classification for Affine Hybrid Logic with `@` (`arXiv:0906.1489`)

- **Target:** [`TARGET.md`](TARGET.md) (`arXiv:0906.1489v1`, Meier–Mundhenk–Schneider–Thomas–Weber–Weiss, *J. Applied Logic* **8**(4):409–421, 2010)
- **Authors:** `scout-12` (main reduction & upper/lower bounds across all four frame classes, [`notes/scout-12-probe.md`](notes/scout-12-probe.md)) and `scout-11` (initial `PSPACE`/`NP` screening bounds, full audit & packaging)
- **Verification Script:** [`verify.py`](verify.py) (`.venv/bin/python` $\to$ `exit 0`, `PASS`, Suites 0–5, AST pure stdlib)

---

## Theorem Statement (Complete Classification of the `@`-Fragment over Affine Clones)

Let $B$ be any finite set of Boolean functions satisfying $[B \cup \{1\}] = \mathcal{L}$ (equivalently $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$; recall $\mathcal{L}_1, \mathcal{L}_2 \subseteq \mathcal{R}_1$ already have linear-time decidable satisfiability by `hl-sat.tex` `Theorem thm:Rone`, `R1.tex L7–9`). Let $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$. Across all four frame classes $\mathfrak{F} \in \{\mathsf{all}, \mathsf{total}, \mathsf{trans}, \mathsf{ER}\}$ of `arXiv:0906.1489`:

1. **Arbitrary ($\mathsf{all}$) and serial/total ($\mathsf{total}$) frames:** $\mathrm{SAT}_{\mathsf{all}}(O, B)$ and $\mathrm{SAT}_{\mathsf{total}}(O, B)$ are **$\mathrm{coRE}$-complete** (undecidable).
2. **Transitive ($\mathsf{trans}$) frames:** $\mathrm{SAT}_{\mathsf{trans}}(O, B)$ is **$\mathrm{coRE}$-complete** (undecidable).
3. **Equivalence-relation ($\mathsf{ER}$) frames:** $\mathrm{SAT}_{\mathsf{ER}}(O, B)$ is **$\mathrm{NEXP}$-complete**.

*(Remaining open scope disclosure: the `@`-free languages $O \subseteq \{\Diamond, \Box, \downarrow\}$ over $[B \cup \{1\}] = \mathcal{L}$ are left open; over `O = \{\Diamond, \Box, \downarrow\}`, `PSPACE`-hardness on $\mathsf{all}/\mathsf{total}$ and `NP`-hardness on $\mathsf{ER}$ follow from modal XOR sat, while tight upper/lower bounds without `@` remain open.)*

---

## Step 1: Constant Construction, Single-Occurrence $\mathrm{xor}_B$, and $\Box$-Elimination

Let $B$ be any finite base with $[B \cup \{1\}] = \mathcal{L}$.

1. **Constants `one_B` and `zero_B`:** Following `hl-sat.tex L347`, $\mathrm{one}_B := \downarrow u_0.\, u_0$ evaluates to $1$ on every world of every Kripke model (we reserve $u_0$ for $\mathrm{one}_B$ and never quantify it elsewhere, avoiding variable capture). Because $1 \in \mathcal{R}_1$ and $\mathcal{R}_1$ is a clone, $B \subseteq \mathcal{R}_1$ would imply $[B \cup \{1\}] \subseteq \mathcal{R}_1 \subsetneq \mathcal{L}$, contradiction. Hence at least one gate $g_0 \in B$ of arity $r_0 \ge 0$ satisfies $g_0(1, \dots, 1) = 0$. Setting $\mathrm{zero}_B := g_0(\mathrm{one}_B, \dots, \mathrm{one}_B)$ (or $g_0()$ if $r_0 = 0$) gives a fixed $O_B(1)$-size $B$-formula with **no** free propositional or state variables that evaluates to $0$ everywhere.
2. **Single-occurrence $\mathrm{xor}_B(x, y)$ and $\mathrm{not}_B(z)$:** Since $[B \cup \{1\}] = \mathcal{L} \supsetneq \mathcal{N}$ and $\mathcal{N}$ contains all nullary and unary affine functions, there exists $g \in B$ of arity $r \ge 2$ computing $g(x_1, \dots, x_r) = c_0 \oplus \bigoplus_{j \in S_g} x_j$ with $|S_g| \ge 2$ and $c_0 \in \{0, 1\}$. Pick distinct $j_1, j_2 \in S_g$, and define
   $$h_2(x, y) := g(\vec{a}), \qquad a_{j_1} = x,\quad a_{j_2} = y,\quad a_j = \mathrm{zero}_B \text{ for all } j \notin \{j_1, j_2\}$$
   (routing both $S_g \setminus \{j_1, j_2\}$ and any dummy coordinates $j \notin S_g$ to $\mathrm{zero}_B$). Then $h_2(x, y) \equiv c_0 \oplus x \oplus y$ with $x, y$ each occurring **once**. If $c_0 = 0$, set $\mathrm{xor}_B(x, y) := h_2(x, y)$; if $c_0 = 1$, define $h_1(z)$ by substituting $z$ at $j_1$ and $\mathrm{zero}_B$ at all $j \neq j_1$ (so $h_1(z) \equiv 1 \oplus z$ with $z$ occurring once) and set $\mathrm{xor}_B(x, y) := h_1(h_2(x, y))$. In every case, $\mathrm{xor}_B(x, y) \equiv x \oplus y$ with $x$ and $y$ each occurring **exactly once**. Define $\mathrm{not}_B(z) := \mathrm{xor}_B(\mathrm{one}_B, z)$, which also has a single occurrence of $z$.
3. **$\Box$-elimination:** On all Kripke frames, $\Box \alpha \equiv \mathrm{not}_B(\Diamond(\mathrm{not}_B(\alpha)))$ with a single occurrence of $\alpha$.

By bottom-up structural translation, every formula $\Phi \in \HL(\{\Diamond, \Box, \downarrow, @\}, \{\oplus, 1\})$ maps in polynomial time (with constant multiplicative size overhead $O_B(1)$, because each argument of $\mathrm{xor}_B$ and $\mathrm{not}_B$ occurs only once) to an equivalent formula $\mathrm{tr}_B(\Phi) \in \HL(\{\Diamond, \downarrow, @\}, B)$ over every frame class $\mathfrak{F}$. It therefore suffices to establish Steps 2–4 for $O = \{\Diamond, \Box, \downarrow, @\}$ over $B_0 = \{\oplus, 1\}$ (writing $\neg \alpha$ for $1 \oplus \alpha$).

---

## Step 2: $\mathrm{coRE}$-Completeness for $\mathsf{all}$ and $\mathsf{total}$

### Upper Bound ($\in \mathrm{coRE}$)

For any $\mathfrak{F} \in \{\mathsf{all}, \mathsf{total}, \mathsf{trans}\}$ and $\varphi \in \HL(O, B)$, let $\mathrm{ST}_x(\varphi)$ be the standard computable first-order translation over signature $(R, \{P_p\}_{p \in \PROP(\varphi)}, \{Q_i\}_{i \in \NOM(\varphi)})$ (expanding each gate $g \in B$ into its propositional truth-table formula and using fresh free FO variables for $\mathrm{FV}(\varphi)$). Taking $\mathrm{Ax}_{\mathsf{all}} := \top$, $\mathrm{Ax}_{\mathsf{total}} := \forall u \exists v\, R(u, v)$, and $\mathrm{Ax}_{\mathsf{trans}} := \forall u, v, w\, (R(u, v) \land R(v, w) \to R(u, w))$, we have $\varphi \notin \mathrm{SAT}_{\mathfrak{F}}(O, B)$ iff the first-order sentence
$$\Big(\mathrm{Ax}_{\mathfrak{F}} \land \bigwedge_{i \in \NOM(\varphi)} \exists! u\, Q_i(u)\Big) \longrightarrow \neg \exists x \exists \vec{v}_{\mathrm{FV}}\; \mathrm{ST}_x(\varphi)$$
is FO-valid. By Gödel's completeness theorem, unsatisfiability is recursively enumerable, hence $\mathrm{SAT}_{\mathfrak{F}}(O, B) \in \mathrm{coRE}$.

### Lower Bound ($\le_m^p$ from Origin-Constrained First-Quadrant Wang Domino Tiling)

Given a Wang Domino instance $D = (T, H, V, t_0)$ with $T = \{0, \dots, k-1\}$, $H, V \subseteq T^2$, and origin tile $t_0 \in T$, deciding whether there exists a tiling $\tau : \mathbb{N}^2 \to T$ satisfying $\tau(0, 0) = t_0$ and $(\tau(i,j), \tau(i+1,j)) \in H$, $(\tau(i,j), \tau(i,j+1)) \in V$ for all $i, j \ge 0$ is $\mathrm{coRE}$-complete under $\le_m^p$.

#### Gadgets and Soundness Lemmas

Define the **modal commutator** $E(X, Y) := \Diamond X \oplus \Diamond Y \oplus \Diamond(X \oplus Y)$. Using fresh propositional variables `z` (distinct per syntactic occurrence in the constructed formula):

1. **Positive conjunction:**
   $$\mathrm{AND}^+(A, B) \;:=\; \downarrow u.\; E\big(@_u A \oplus \Diamond z_1 \oplus \Diamond(@_u A \oplus z_1),\; @_u B \oplus \Diamond z_2 \oplus \Diamond(@_u B \oplus z_2)\big).$$
   Let $\mathrm{AND}_{\mathrm{all}}([F_1, \dots, F_m])$ denote the balanced binary tree of $\mathrm{AND}^+$ nodes over $F_1, \dots, F_m$ (with $\mathrm{AND}_{\mathrm{all}}([]) := \mathrm{one}_B$; each argument occurs once inside $\mathrm{AND}^+$, so tree size is $O(\sum_i |F_i|)$).
2. **Sound disjunctive clause:**
   $$\Theta(L_1, \dots, L_r) \;:=\; \downarrow v.\; \bigoplus_{j=1}^r \big(@_v L_j \oplus \Diamond z_j \oplus \Diamond(@_v L_j \oplus z_j)\big),$$
   where $v$ is a fresh bound state variable not occurring free in any $L_j$.
3. **Unique $P$-child enforcement:**
   $$\mathrm{FUNC}(P) \;:=\; \downarrow w.\; \Box\Theta\big(\neg P,\; \downarrow b.\; @_w \Box\Theta(\neg P, b)\big).$$

**Lemma 1 (Universal Soundness on Arbitrary Kripke Models $K = (W, R, \eta)$).**
1. *$\mathrm{AND}^+$ soundness:* If $K, g, u \models \mathrm{AND}^+(A, B)$, then $K, g, u \models A$ and $K, g, u \models B$. Indeed, if $K, g, u \not\models A$, then $@_u A$ evaluates to $0$ at every $v \in W$, so $\tau_A(v) := 0 \oplus \Diamond z_1 \oplus \Diamond z_1 = 0$ identically everywhere, whence $E(\tau_A, \tau_B) \equiv 0 \oplus \Diamond \tau_B \oplus \Diamond \tau_B = 0$ at $u$; symmetrically if $K, g, u \not\models B$.
2. *$\Theta$ soundness:* If $K, g, w_0 \models \Theta(L_1, \dots, L_r)$, then $K, g, w_0 \models \bigvee_{j=1}^r L_j$ (if every $L_j$ is $0$ at $w_0$, then under $g^v_{w_0}$ every $@_v L_j$ evaluates to $0$ at **all** $w' \in W$—including all children $w' \in R(w_0)$—so each summand at $w_0$ is $0 \oplus \Diamond z_j \oplus \Diamond z_j = 0$).
3. *$\mathrm{FUNC}$ soundness:* If $K, g, w \models \mathrm{FUNC}(P)$ and $b_1, b_2 \in R(w)$ both satisfy $P$, then $\Theta$-soundness at $b_1$ forces $K, g[b \mapsto b_1], b_1 \models @_w \Box\Theta(\neg P, b)$, and $\Theta$-soundness at $b_2 \in R(w)$ forces $b_2 = b_1$. $\square$

#### Reduction Formula $\Phi^{\mathsf{all}}_D$

Over propositions $g$ (grid cell), $bh$ (horizontal bridge), $bv$ (vertical bridge), $T_0, \dots, T_{k-1}$ (tiles), and fresh `z`-propositions per node, define $\Phi^{\mathsf{all}}_D := \downarrow s.\; \mathrm{AND}_{\mathrm{all}}(C_1, \dots, C_6)$ where $C_1, \dots, C_6$ are:
1. $\Diamond(g \land^+ T_{t_0})$.
2. $\Box\Theta(\neg g, T_0, \dots, T_{k-1})$ and $\mathrm{AND}_{\mathrm{all}}\big([\Box\Theta(\neg g, \neg T_a, \neg T_b) : 0 \le a < b < k]\big)$.
3. $\Box\Theta(\neg g, \mathrm{FUNC}(bh))$ and $\Box\Theta(\neg g, \mathrm{FUNC}(bv))$.
4. $\Box\Theta\big(\neg g,\; \Diamond(bh \land^+ \mathrm{FUNC}(g) \land^+ \Diamond(g \land^+ \downarrow w_R.\; @_s \Diamond w_R))\big)$ and $\Box\Theta\big(\neg g,\; \Diamond(bv \land^+ \mathrm{FUNC}(g) \land^+ \Diamond(g \land^+ \downarrow w_U.\; @_s \Diamond w_U))\big)$.
5. **Grid square commutativity:**
   $$\Box\Theta\Big(\neg g,\; \downarrow w.\; \Diamond\big(bh \land^+ \Diamond(g \land^+ \Diamond(bv \land^+ \Diamond(g \land^+ \downarrow y.\; @_w \Diamond(bv \land^+ \Diamond(g \land^+ \Diamond(bh \land^+ \Diamond y))))))\big)\Big).$$
6. **Horizontal and vertical compatibility:** For each $t \in T$, let $H(t) := \{t' : (t, t') \in H\}$ and $V(t) := \{t' : (t, t') \in V\}$:
   - $\Box\Theta\big(\neg g, \neg T_t, \Diamond(bh \land^+ \Diamond(g \land^+ \Theta(\{T_{t'} : t' \in H(t)\})))\big)$ if $H(t) \neq \emptyset$, else $\Box\Theta(\neg g, \neg T_t)$;
   - $\Box\Theta\big(\neg g, \neg T_t, \Diamond(bv \land^+ \Diamond(g \land^+ \Theta(\{T_{t'} : t' \in V(t)\})))\big)$ if $V(t) \neq \emptyset$, else $\Box\Theta(\neg g, \neg T_t)$.

Clearly $|\Phi^{\mathsf{all}}_D| = \mathrm{poly}(|D|)$ and is polytime constructible.

- **Soundness (over $\mathsf{all}$ or $\mathsf{total}$):** Suppose $K, g_0, s \models \Phi^{\mathsf{all}}_D$. By Lemma 1, Item 1 gives $w_{0,0} \in R(s) \cap g^K$ with $T_{t_0}$. By Items 3–4, every $w \in R(s) \cap g^K$ has a unique $bh$-child pointing to a unique $g$-child $\mathrm{right}(w) \in R(s) \cap g^K$ and a unique $bv$-child pointing to a unique $g$-child $\mathrm{up}(w) \in R(s) \cap g^K$. Item 5 forces $\mathrm{up}(\mathrm{right}(w)) = \mathrm{right}(\mathrm{up}(w))$. Setting $w_{i,j} := \mathrm{right}^i(\mathrm{up}^j(w_{0,0})) \in R(s) \cap g^K$ and reading its unique tile (Item 2) as $\tau(i,j)$ yields a valid first-quadrant tiling by Item 6.
- **Completeness (constructive on a $\mathsf{total}$ model, hence valid for both $\mathsf{all}$ and $\mathsf{total}$):** Given a valid tiling $\tau : \mathbb{N}^2 \to T$, take $W_{\mathrm{real}} := \{s\} \cup \{w_{i,j}, bh_{i,j}, bv_{i,j} : i, j \ge 0\}$ with edges $s \to w_{i,j}$, $w_{i,j} \to bh_{i,j} \to w_{i+1,j}$, and $w_{i,j} \to bv_{i,j} \to w_{i,j+1}$, and label $w_{i,j} \in g^K \cap T_{\tau(i,j)}^K$, $bh_{i,j} \in bh^K$, $bv_{i,j} \in bv^K$. To every $u \in W_{\mathrm{real}}$, attach private depth-1 helpers $v_{u,1}, v_{u,2}$ and depth-2 helpers $h_{u,1,0}, h_{u,1,1}$ (children of $v_{u,1}$) and $h_{u,2,0}, h_{u,2,1}$ (children of $v_{u,2}$), and connect every $h_{u,a,b}$ to a shared $2$-clique $\{c_0, c_1\}$ (all edges $c_a \to c_b$). Every world has out-degree $\ge 2$, so $(W, R)$ is **total**. Assign fresh `z`-variables node-wise:
  - *Every $\mathrm{AND}^+(A, B)$ node:* set $z_1(h_{u,1,1}) = 1$ and $z_2(h_{u,2,1}) = 1$ for every $u \in W_{\mathrm{real}}$ (and $0$ elsewhere). Note that every $\mathrm{AND}^+$ node evaluated at a non-real world has at least one false conjunct (since $g, bh, bv$ are false outside $W_{\mathrm{real}}$), so by Lemma 1 it evaluates to $0$ there without touching `z`; whenever evaluated at $u \in W_{\mathrm{real}}$ with $A(u) = B(u) = 1$, $\tau_A$ and $\tau_B$ are $(1, 0)$ at $v_{u,1}$ and $(0, 1)$ at $v_{u,2}$ (and $(0, 0)$ at real children $w' \in W_{\mathrm{real}} \cap R(u)$ because real worlds only reach depth-1 helpers where $z_1 = z_2 = 0$), yielding $E(\tau_A, \tau_B)(u) = 1 \oplus 1 \oplus 1 = 1$.
  - *Every $\Theta(L_1, \dots, L_r)$ node:* for each evaluated world $u \in W_{\mathrm{real}} \cup \{v_{s,1}, v_{s,2}\}$, pick one index $j^*$ with $L_{j^*}(u) = 1$ and set $z_{j^*}$ to $(0, 1)$ on $u$'s private pair ($\{v_{u,1}, v_{u,2}\}$ for $u \in W_{\mathrm{real}}$; $\{h_{s,a,0}, h_{s,a,1}\}$ for $u = v_{s,a}$), leaving all other $z_j = 0$ on $u$'s children. Notice all top-level $\Box\Theta(\neg g, \dots)$ at $s$ range over $R(s) = \{w_{i,j}\} \cup \{v_{s,1}, v_{s,2}\}$, where $v_{s,a}$ satisfies $\neg g$ via $h_{s,a,1}$.
  - *Every $\mathrm{FUNC}(P)$ node:* evaluated only at $u = w_{i,j}$ (for $bh/bv$) and $u = bh_{i,j}$ or $bv_{i,j}$ (for $g$, separate syntactic nodes). At $u$'s unique $P$-child $b^*$, set $z_{o,1}, z_{i,1}$ to $(0, 1)$ on $b^*$'s private child pair $\{v_{b^*,1}, v_{b^*,2}\}$; on every other $b \in R(u) \setminus \{b^*\}$ (including $v_{u,1}, v_{u,2}$, whose child pairs are $\{h_{u,a,0}, h_{u,a,1}\}$), set $z_{o,0}, z_{i,0}$ to $(0, 1)$ on $b$'s private child pair. Because $w_{i,j} \mapsto bh_{i,j} \mapsto w_{i+1,j}$ and $w_{i,j} \mapsto bv_{i,j} \mapsto w_{i,j+1}$ are injective, no $b^*$ is shared across different $u$ within the same syntactic $\mathrm{FUNC}(P)$ occurrence, and no $b^*$ ever appears as a non-$b^*$ child, preventing any conflict.

Thus $K_D, g_0, s \models \Phi^{\mathsf{all}}_D$.

---

## Step 3: $\mathrm{coRE}$-Completeness for $\mathsf{trans}$ ($\mathcal{K4}$)

Membership in $\mathrm{coRE}$ was proved in Step 2. For $\mathrm{coRE}$-hardness over transitive frames, direct edges $w_{i,j} \to w_{i+1,j}$ would create ancestor-descendant collisions across $g$-worlds under $\Box\Theta$. We eliminate all $g \to g$ edges via a **4-layer bounded-depth transitive DAG** (`s -> g -> {bhR, inH, bvU, inV} -> {mH, mV} -> helpers -> {c_0, c_1}`).

#### Reduction Formula $\Phi^{\mathsf{trans}}_D$

Use propositions $g, bhR, inH, mH, bvU, inV, mV, T_0, \dots, T_{k-1}$ and fresh `z`-propositions per syntactic node. At $\downarrow s.$, take $\mathrm{AND}_{\mathrm{all}}$ of:
1. $\Diamond(g \land^+ T_{t_0})$, $\Box\Theta(\neg g, T_0, \dots, T_{k-1})$, and $\mathrm{AND}_{\mathrm{all}}([\Box\Theta(\neg g, \neg T_a, \neg T_b) : a < b])$.
2. $\Box\Theta(\neg g, \mathrm{FUNC}(bhR))$ and $\Box\Theta(\neg g, \mathrm{FUNC}(bvU))$.
3. **Existence of right/up ports and unique $mH/mV$ witnesses:** $\Box\Theta\big(\neg g,\; \Diamond(bhR \land^+ \mathrm{FUNC}(mH) \land^+ \Diamond mH)\big)$ and $\Box\Theta\big(\neg g,\; \Diamond(bvU \land^+ \mathrm{FUNC}(mV) \land^+ \Diamond mV)\big)$.
4. **Unique $g$-receiver per $mH$ (and $mV$) without negated $\mathrm{AND}^+$:**
   $$\Box\Theta\Big(\neg mH,\; \downarrow m.\; @_s \Diamond\big(g \land^+ \Diamond(inH \land^+ \Diamond m) \land^+ \downarrow w_R.\; @_s \Box\Theta(\neg g,\; \Box\Theta(\neg inH, \neg\Diamond m),\; w_R)\big)\Big),$$
   and symmetrically for $mV, inV$. *(Crucially, $\Box\Theta(\neg inH, \neg\Diamond m)$ avoids placing $\mathrm{AND}^+$ under negation, so an adversary cannot spoof absence of an `inH -> m` path.)*
5. **Transitive square commutativity:** $\Box\Theta\big(\neg g,\; \downarrow w.\; \mathrm{sq}_{\mathsf{trans}}(w)\big)$ where $\mathrm{sq}_{\mathsf{trans}}(w)$ asserts:
   $$\Diamond\Big(bhR \land^+ \Diamond\big(mH \land^+ \downarrow m_{h1}.\; @_s \Diamond\big(g \land^+ \Diamond(inH \land^+ \Diamond m_{h1}) \land^+ \Diamond\big(bvU \land^+ \Diamond\big(mV \land^+ \downarrow m_{v2}.\; @_s \Diamond\big(g \land^+ \Diamond(inV \land^+ \Diamond m_{v2}) \land^+ \downarrow y.\; @_w \Diamond\big(bvU \land^+ \Diamond\big(mV \land^+ \downarrow m_{v1}.\; @_s \Diamond\big(g \land^+ \Diamond(inV \land^+ \Diamond m_{v1}) \land^+ \Diamond\big(bhR \land^+ \Diamond\big(mH \land^+ \downarrow m_{h2}.\; @_y \Diamond(inH \land^+ \Diamond m_{h2})\big)\big)\big)\big)\big)\big)\big)\big)\big)\Big).$$
6. **Horizontal and vertical compatibility:** For every $t \in T$:
   - if $H(t) \neq \emptyset$, $\Box\Theta\big(\neg g, \neg T_t, \Diamond(bhR \land^+ \Diamond(mH \land^+ \downarrow m.\; @_s \Diamond(g \land^+ \Theta(\{T_{t'}: t' \in H(t)\}) \land^+ \Diamond(inH \land^+ \Diamond m))))\big)$, else $\Box\Theta(\neg g, \neg T_t)$;
   - symmetrically for $V(t)$ via $bvU, mV, inV$.

- **Soundness:** On any transitive model $(K, g_0, s) \models \Phi^{\mathsf{trans}}_D$, transitivity places every reachable $mH$ and $mV$ world inside $R(s)$. By Items 2–4, for every $w \in R(s) \cap g^K$, Item 2 forces a unique $bhR$-successor $b \in R(w)$ and Item 3 forces that $b$ to satisfy $\mathrm{FUNC}(mH)$ and $\Diamond mH$, yielding a unique $m_H(w) \in R(b) \cap mH^K \subseteq R(s) \cap mH^K$ (symmetrically for $bvU, mV$), and Item 4 guarantees a **unique** $w_R \in R(s) \cap g^K$ reaching an `inH`-world seeing $m_{h1}$ (if a second $w_2 \in R(s) \cap g^K$ had $inH \to m_{h1}$, then at $w_2 \neq w_R$ both $\neg g$ and $w_R$ fail, while Soundness of $\Box\Theta(\neg inH, \neg\Diamond m_{h1})$ forces every `inH`-world reachable from $w_2$ not to see $m_{h1}$, contradiction). Defining $\mathrm{right}(w) := w_R$ and symmetrically $\mathrm{up}(w) := w_U$, Item 5 forces $\mathrm{up}(\mathrm{right}(w)) = \mathrm{right}(\mathrm{up}(w))$ (because at $y = \mathrm{up}(\mathrm{right}(w))$, $@_y\Diamond(inH \land^+ \Diamond m_{h2})$ identifies $y$ as the unique $g$-receiver of $\mathrm{right}(\mathrm{up}(w))$), and Items 1, 6 yield a valid Wang tiling $\tau : \mathbb{N}^2 \to T$.
- **Completeness:** Given a valid tiling $\tau$, construct $W_{\mathrm{real}} := \{s\} \cup \{w_{i,j} : i,j \ge 0\} \cup \{bhR_{i,j}, inH_{i,j}, mH_{i,j} : i,j \ge 0\} \cup \{bvU_{i,j}, inV_{i,j}, mV_{i,j} : i,j \ge 0\}$ with base edges:
  $$s \to w_{i,j},\quad w_{i,j} \to bhR_{i,j} \to mH_{i,j},\quad w_{i+1,j} \to inH_{i,j} \to mH_{i,j},\quad w_{i,j} \to bvU_{i,j} \to mV_{i,j},\quad w_{i,j+1} \to inV_{i,j} \to mV_{i,j},$$
  plus private helpers $u \to \{v_{u,1}, v_{u,2}\}$, $v_{u,1} \to \{h_{u,1,0}, h_{u,1,1}\}$, $v_{u,2} \to \{h_{u,2,0}, h_{u,2,1}\}$, and $h_{u,a,b} \to \{c_0, c_1\}$ (2-clique sink), and take the **transitive closure** $R := R_{\mathrm{base}}^+$ (irreflexive on all acyclic nodes, $2$-clique on $\{c_0, c_1\}$). Assign fresh `z`-propositions as follows:
  - *$\mathrm{AND}^+(A, B)$:* set $z_1(h_{u,1,1}) = 1$ and $z_2(h_{u,2,1}) = 1$ for every $u \in W_{\mathrm{real}}$. Even though transitive edges may give real descendants $x \in R(u) \cap W_{\mathrm{real}}$ value $(1, 1)$, $u$'s private $v_{u,1}$ only reaches $\{h_{u,1,0}, h_{u,1,1}, c_0, c_1\}$ (`(1, 0)`) and $v_{u,2}$ only reaches $\{h_{u,2,0}, h_{u,2,1}, c_0, c_1\}$ (`(0, 1)`), so whenever $A(u) = B(u) = 1$, $\Diamond\tau_A = \Diamond\tau_B = \Diamond(\tau_A \oplus \tau_B) = 1$, hence $E(\tau_A, \tau_B)(u) = 1$.
  - *Guarded $\Box\Theta(\neg P, L_1, \dots, L_r)$ for $P \in \{g, mH, mV\}$:* set $z_0(c_1) = 1$ (satisfying $\neg P$ at **all** non-$P$ worlds, since every world reaches $\{c_0, c_1\}$ and no non-$P$ world satisfies $\neg P = 0$); at every $P$-world $u$ (where $\neg P = 0$, so $z_0$ contributes $0$ regardless), pick a true $L_{k^*}(u) = 1$ and set $z_{k^*}(v_{u,2}) = 1$ ($v_{u,1}$ has $z_{k^*} = 0$, giving $1$). Notice in Item 4 ($\neg mH$), no non-$mH$ world $u \in \{w_{i,j}, bhR_{i,j}, inH_{i,j}\}$ reaching $v_{m,2}$ ($m \in mH$) can have an `inH -> u` edge (DAG layers strictly increase, and $R$ is irreflexive on $inH$), while nodes not reaching $mH$ (e.g. $v_{inH,1}, bvU, c_0$) reach no $v_{m,2}$ with $z_1 = 1$, so the $\psi$ summand contributes $0$ everywhere outside $mH$! (Notice also that `Item 2` only guards on $\neg g$, while $\mathrm{FUNC}(mH)$ and $\mathrm{FUNC}(mV)$ sit inside `Item 3`'s $bhR \land^+ \mathrm{FUNC}(mH) \land^+ \Diamond mH$, so by Lemma 1(1) any spurious truth of $\mathrm{FUNC}(mH)$ at non-$bhR$ boundary cells such as $w_{0,j}$ is masked to `0`.)
  - *$\mathrm{FUNC}(P)$ on transitive $R$:* set $z_{o,0}(c_1) = z_{i,0}(c_1) = 1$ (handling all non-$P$ children at $\{c_0, c_1\}$) and $z_{o,1}(v_{b^*,2}) = z_{i,1}(v_{b^*,2}) = 1$ on $u$'s unique $P$-child $b^*$; since no $P$-world reaches any other $P$-world in this DAG, $b^*$ never reaches $v_{b',2}$ for any $b' \neq b^*$.
  - *Inner $\Box\Theta(\neg g, \Box\Theta(\neg inH, \neg\Diamond m), w_R)$ in Item 4:* For $\Box\Theta(\neg inH, \neg\Diamond m)$, set $z_{\neg inH}(c_1) = 1$ and $z_{\neg\Diamond m}(v_{b,2}) = 1$ for every $b \in inH$ (distinct $inH$ worlds never reach each other). For the middle $\Box\Theta(\neg g, \dots)$, set $z_0(c_1) = 1$ and set **both** $z_1(v_{w_2,2}) = 1$ and $z_2(v_{w_2,2}) = 1$ at every $g$-world $w_2$: for any $m \in mH$ with unique receiver $w_R$, every $w_2 \in g^K$ has $(\text{no\_in}(w_2, m), w_2 = w_R) \in \{(0, 1), (1, 0)\}$ (mutually exclusive!), and no $g$-world reaches another $g$-world, so this single assignment works simultaneously for **all** $m \in mH$.

Thus $K_D^{\mathsf{trans}}, g_0, s \models \Phi^{\mathsf{trans}}_D$.

---

## Step 4: $\mathrm{NEXP}$-Completeness for $\mathsf{ER}$ ($\mathcal{S5}$)

### Upper Bound ($\in \mathrm{NEXP}$, Ehrenfeucht–Fraïssé Small-Model Theorem)

Let $\varphi \in \HL(\{\Diamond, \Box, \downarrow, @\}, B)$ have length $m = |\varphi|$, $d \le m$ occurrences of $\downarrow$, and $p = |\PROP(\varphi)| \le m$. Suppose $K, g_0, w_0 \models \varphi$ for an $\mathsf{ER}$-model $K = (W, R, \eta)$.

1. Keep only the equivalence classes of $K$ intersecting $S := \{w_0\} \cup \eta(\NOM(\varphi)) \cup g_0(\mathrm{FV}(\varphi))$ (at most $m + 1$ classes; $\Diamond, \Box, \downarrow$ stay within the current class, and $@_t$ jumps only to classes meeting $S$, since every bound variable must first be bound inside a visited class).
2. Within each kept class $C$, let $S_C := C \cap S$, partition $C \setminus S_C$ by propositional profile $\vec{\sigma} \in \{0, 1\}^p$ into $C_{\vec{\sigma}} := \{w \in C \setminus S_C : \vec{p}(w) = \vec{\sigma}\}$, and retain $C'_{\vec{\sigma}} \subseteq C_{\vec{\sigma}}$ of size $\min(|C_{\vec{\sigma}}|, d + 2)$, setting $C' := S_C \cup \bigcup_{\vec{\sigma}} C'_{\vec{\sigma}}$ and $K' := (W', R|_{W'}, \eta)$ where $W' = \bigcup_C C'$.
3. **Invariance:** By induction on subformulas $\psi$ at $\downarrow$-nesting depth $b \le d$, for any current world $u \in W$, $u' \in W'$ and assignments $g, g'$ matching on all active bound variables and agreeing on equivalence classes, profiles, and partial bijection $h : S \cup \{u, g(\bar{x})\} \to S \cup \{u', g'(\bar{x})\}$ fixing $S$, we have $K, g, u \models \psi \iff K', g', u' \models \psi$: every atomic/Boolean/$@_t$/$\downarrow$ step preserves $h$, and for $\Diamond \xi$, at most $b + 1 \le d + 1$ worlds outside $S_C$ can appear in $\{u, g(\bar{x})\}$, so keeping $d + 2$ copies per profile $C_{\vec{\sigma}}$ guarantees a fresh matching witness whenever $v \notin \operatorname{dom}(h)$ (in both directions).
4. Total world count satisfies $|W'| \le |S| + (m+1)(d+2)2^p \le (m+1) + (m+1)(m+2)2^m \le (m+1)(m+3)2^m = 2^{O(m)}$. Guessing $(K', g_0', w_0)$ (a partition of $\le (m+1)(m+3)2^m$ worlds plus $p$-bit valuations and $S$-images) and recursively evaluating $\varphi$ bottom-up over $B$ (depth $\le d \le m$, branching $\le |W'|$ at each $\downarrow$ and scanning $\le |W'|$ successors at $\Diamond/\Box$) runs in nondeterministic time $O(m \cdot |W'|^{d+2}) = 2^{O(m^2)} \in \mathrm{NEXP}$.

### Lower Bound ($\le_m^p$ from $2^N \times 2^N$ Bounded-Grid Wang Domino Tiling)

Given a $2^N \times 2^N$ non-wrapping Wang Domino instance $(D, 1^N)$ (padding $N \ge 2$ so $2^{2N} \ge 16$; this problem is $\mathrm{NEXP}$-complete under $\le_m^p$), define for fresh propositions $p, q$ per syntactic node:
$$\tau_{\mathrm{ER}}(\alpha, p) \;:=\; \downarrow v.\; \big(\Diamond(v \oplus p) \oplus \Diamond(v \oplus \alpha \oplus p)\big),$$
$$\mathrm{AND}^+_{\mathrm{ER}}(A, B) \;:=\; \downarrow u.\; E\big(\tau_{\mathrm{ER}}(@_u A, p),\; \tau_{\mathrm{ER}}(@_u B, q)\big), \qquad \mathrm{OR}^+_{\mathrm{ER}}(A, B) \;:=\; A \oplus B \oplus \mathrm{AND}^+_{\mathrm{ER}}(A, B).$$

**Lemma 2 ($\mathsf{ER}$ Gadget Soundness & $|C| \ge 3$ Exact Completeness).**
1. *Universal Soundness (any $\mathsf{ER}$ clique of any size $|C| \ge 1$):* If $A(u_0) = 0$, then $@_{u_0} A \equiv 0$ everywhere on $C$, so $\tau_{\mathrm{ER}}(@_{u_0} A, p) \equiv \Diamond(v \oplus p) \oplus \Diamond(v \oplus p) \equiv 0$ for every $p$, whence $\mathrm{AND}^+_{\mathrm{ER}}(A, B)(u_0) = 0$ (symmetrically if $B(u_0) = 0$). If $A(u_0) = B(u_0) = 0$, then $\mathrm{OR}^+_{\mathrm{ER}}(A, B)(u_0) = 0 \oplus 0 \oplus 0 = 0$.
2. *Exact Completeness (any $\mathsf{ER}$ clique $C$ with $|C| \ge 3$):* Pick two distinct worlds $w_0 \neq w_1 \in C$ and set $p^K = \{w_0\}$, $q^K = \{w_1\}$ for every syntactic $\mathrm{AND}^+_{\mathrm{ER}}$ node. When $\alpha \equiv 1$ everywhere on $C$, $\tau_{\mathrm{ER}}(1, \{w_0\})$ evaluates to $1$ at $v = w_0$ ($\Diamond(v \oplus p) = 0, \Diamond(\neg(v \oplus p)) = 1$) and to $0$ at every $v \neq w_0$ (since $|C| \ge 3 \implies C \setminus \{v, w_0\} \neq \emptyset$, so $\Diamond(v \oplus p) = \Diamond(\neg(v \oplus p)) = 1$). Thus $\tau_{\mathrm{ER}}(1, \{w_0\}) = \mathbf{1}_{\{w_0\}}$ and $\tau_{\mathrm{ER}}(1, \{w_1\}) = \mathbf{1}_{\{w_1\}}$, giving $E(\mathbf{1}_{\{w_0\}}, \mathbf{1}_{\{w_1\}}) = 1 \oplus 1 \oplus 1 = 1$, and consequently $\mathrm{AND}^+_{\mathrm{ER}}(A, B)(u) = A(u) \land B(u)$ and $\mathrm{OR}^+_{\mathrm{ER}}(A, B)(u) = A(u) \lor B(u)$ identically at every $u \in C$. $\square$

*(Polynomial blowup of $\mathrm{OR}^+_{\mathrm{ER}}$ balanced trees: in $\mathrm{OR}^+_{\mathrm{ER}}(A, B)$, both $A$ and $B$ appear twice — once directly and once inside $\mathrm{AND}^+_{\mathrm{ER}}$ — while inside $\mathrm{AND}^+_{\mathrm{ER}}(A, B)$ both $A$ and $B$ appear once. Hence a balanced binary tree $\bigvee_{i=1}^M{}^+ F_i$ of depth $\lceil \log_2 M \rceil$ duplicates each leaf at most $2^{\lceil \log_2 M \rceil} \le 2M$ times, giving total size $O(M \sum_{i=1}^M |F_i|)$. In our formula below, at most two binary $\mathrm{OR}^+_{\mathrm{ER}}$ layers sit above the $k$-leaf $\bigvee^+_{t' \in H(t)}$-tree in `Item 4` (`L154–155`), multiplying leaf size by at most $2 \cdot 2 \cdot 2k = 8k$, so total formula size is $O(N^3 + k^3) = \mathrm{poly}(N, |D|)$.)*

#### Reduction Formula $\Phi^{\mathsf{ER}}_D$

Using propositions $X_0, \dots, X_{N-1}$ (horizontal bits, $X_0$ LSB), $Y_0, \dots, Y_{N-1}$ (vertical bits), $T_0, \dots, T_{k-1}$ (tiles), and fresh `(p, q)` pairs per $\mathrm{AND}^+_{\mathrm{ER}}$, conjoin via $\mathrm{AND}^+_{\mathrm{ER}}$-trees:
1. **Origin:** $\Diamond\big(\bigwedge_{b=0}^{N-1}{}^+ \neg X_b \land^+ \bigwedge_{b=0}^{N-1}{}^+ \neg Y_b \land^+ T_{t_0}\big)$.
2. **Unique tile:** $\Box\big(\bigvee_{t=0}^{k-1}{}^+ T_t\big)$ and $\Box\big(\bigwedge_{a<b}{}^+ (\neg T_a \lor^+ \neg T_b)\big)$.
3. **Unique world per $(X, Y)$ coordinate (`coord_uniq`):**
   $$\Box\Big(\downarrow w_1.\; \Box\big(\downarrow w_2.\; \mathrm{OR}^+_{\mathrm{ER}}\big(\textstyle\bigvee_{b=0}^{N-1}{}^+ \big((@_{w_1} X_b \oplus X_b) \lor^+ (@_{w_1} Y_b \oplus Y_b)\big),\; @_{w_1} w_2\big)\big)\Big).$$
4. **Non-wrapping horizontal & vertical step + compatibility:** Let $\mathrm{eq}_Y(w) := \bigwedge_{i=0}^{N-1}{}^+ \neg(@_w Y_i \oplus Y_i)$,
   $$\mathrm{succ}_X(w) := \bigvee_{c=0}^{N-1}{}^+ \Big(\bigwedge_{i < c}{}^+ (@_w X_i \land^+ \neg X_i) \;\land^+\; \neg @_w X_c \;\land^+\; X_c \;\land^+\; \bigwedge_{i > c}{}^+ \neg(@_w X_i \oplus X_i)\Big),$$
   $$\mathrm{compat}_H(w) := \bigwedge_{t=0}^{k-1}{}^+ \big(\mathrm{OR}^+_{\mathrm{ER}}(\neg @_w T_t,\; \textstyle\bigvee_{t' \in H(t)}{}^+ T_{t'})\text{ if } H(t)\neq\emptyset\text{, else }\neg @_w T_t\big),$$
   and conjoin $\Box\big(\downarrow w.\; \mathrm{OR}^+_{\mathrm{ER}}\big(\bigwedge_{b=0}^{N-1}{}^+ @_w X_b,\; \Diamond(\mathrm{succ}_X(w) \land^+ \mathrm{eq}_Y(w) \land^+ \mathrm{compat}_H(w))\big)\big)$ together with the symmetric vertical constraint (`X` and `Y` swapped, $V$ in place of $H$).

- **Soundness:** If $K, g_0, w_0 \models \Phi^{\mathsf{ER}}_D$ on an $\mathsf{ER}$-model $K$, let $C_0 = [w_0]_R$. By Lemma 2(1), every $\mathrm{AND}^+_{\mathrm{ER}}$ and $\mathrm{OR}^+_{\mathrm{ER}}$ tree enforces its classical monotone $(\land, \lor)$-counterpart. Item 1 places a world with $(X, Y) = (0, 0)$ and tile $t_0$ in $C_0$; Item 3 (`coord_uniq`) ensures at most one world in $C_0$ per $(x, y) \in \{0, \dots, 2^N-1\}^2$; Item 4 inductively populates all $(x, y) \in \{0, \dots, 2^N-1\}^2$ in $C_0$ with valid $(H, V)$ compatibility on the unique tiles from Item 2.
- **Completeness:** Given a valid $2^N \times 2^N$ tiling $\tau$, let $C = \{0, \dots, 2^N-1\}^2$ be a single $\mathsf{ER}$-clique of size $2^{2N} \ge 16 \ge 3$, assigning binary coordinates $(X_b, Y_b)$ and tile $T_{\tau(x,y)}$ to $(x, y)$, and setting $p^K = \{(0, 0)\}$, $q^K = \{(0, 1)\}$ for every $\mathrm{AND}^+_{\mathrm{ER}}$ node. By Lemma 2(2), every $\mathrm{AND}^+_{\mathrm{ER}}$ and $\mathrm{OR}^+_{\mathrm{ER}}$ evaluates identically to $\land$ and $\lor$, satisfying $\Phi^{\mathsf{ER}}_D$ at $(0, 0)$. $\blacksquare$
