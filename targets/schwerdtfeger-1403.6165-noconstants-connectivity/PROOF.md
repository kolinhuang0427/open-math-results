# Proof: Complexity of $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ and Complete Classification of All 3-Ary No-Constants Boolean Connectivity Problems

Let $\mathcal{S}$ be a finite non-empty set of Boolean relations. For a $\mathrm{CNF}(\mathcal{S})$-formula $\psi$ over $M$ variables (no constants), $G(\psi)$ denotes its solution graph: vertices are assignments $\mathbf{a} \in \{0,1\}^M$ satisfying $\psi$, with edges connecting assignments at Hamming distance $1$. The decision problem $\mathrm{Conn}(\mathcal{S})$ asks whether $G(\psi)$ is connected (an unsatisfiable formula is considered connected), and $\mathrm{Conn}_{\mathrm{ni}}(\mathcal{S})$ restricts to formulas in which no constraint applies a relation with repeated variables.

We establish three main theorems resolving Schwerdtfeger's flagship open example (`arXiv:1510.06700`, `diss.tex` L3403–3407; `arXiv:1403.6165`) and completely settling **every** 3-ary Boolean relation in both open cells of Table `tab:cl` (`L2483-2517`, Theorem `thm:trich-1` L2541–2556):

1. **Theorem 1 ($\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ is $\mathsf{PSPACE}$-complete):** For $R_{\mathrm{NAE}} = \{0,1\}^3 \setminus \{000, 111\}$, $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ and $\mathrm{Conn}(\{R_{\mathrm{NAE}}\})$ are $\mathsf{PSPACE}$-complete.
2. **Theorem 2 ($\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ is $\mathsf{PSPACE}$-complete):** For $R_2 = \{0,1\}^3 \setminus \{100, 011\}$ (i.e., $x_1 \in \{x_2, x_3\}$), $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ and $\mathrm{Conn}(\{R_2\})$ are $\mathsf{PSPACE}$-complete. Together with Theorem 1, this settles **all** 3-ary relations in Row 1 (`not safely tight, not q.disc., {*}`) of Table `tab:cl`.
3. **Theorem 3 (All 3-ary Row 2 relations are $\mathsf{coNP}$-complete):** Every canonical 3-ary relation in Row 2 (`safely tight, {*}, not Schaefer, not q.disc., not nc-CPSS`) — namely $R_{2a} = \{000,100,010,110,101,011\}$ ($x_3 \implies x_1 \neq x_2$), $R_{2b} = \{000,010,110,001,101\}$ ($x_1 = 1 \implies x_2 \neq x_3$ and $x_1 = 0 \implies \neg(x_2 \land x_3)$), and their $0 \leftrightarrow 1$ complements $\overline{R_{2a}}, \overline{R_{2b}}$ — has $\mathsf{coNP}$-complete $\mathrm{Conn}_{\mathrm{ni}}(\{R\})$ and $\mathrm{Conn}(\{R\})$.

---

## 1. Exhaustive Census of All 3-Ary Boolean Relations in Table `tab:cl`

By direct enumeration over all $2^8 - 1 = 255$ non-empty subsets of $\{0,1\}^3$ (partitioned into $79$ equivalence classes under coordinate permutations), Schwerdtfeger's two open rows contain **exactly six** canonical relations:

| Table `tab:cl` Row | Canonical Relations (tuple convention: bit $0 = x_1$, bit $1 = x_2$, bit $2 = x_3$) | Properties | Complexity (this work) |
| :--- | :--- | :--- | :--- |
| Row 1 (`not safely tight, not q.disc., {*}`) | $R_{\mathrm{NAE}} = \{100, 010, 110, 001, 101, 011\}$ | complementive (`comp`) | **$\mathsf{PSPACE}$-complete** |
| Row 1 (`not safely tight, not q.disc., {*}`) | $R_2 = \{000, 010, 110, 001, 101, 111\}$ | `0`-valid, `1`-valid, `comp` | **$\mathsf{PSPACE}$-complete** |
| Row 2 (`safely tight, {*}, not Schaefer, not q.disc., not nc-CPSS`) | $R_{2a} = \{000, 100, 010, 110, 101, 011\}$ and $\overline{R_{2a}}$ | `0`-valid / `1`-valid, safely OR/NAND-free | **$\mathsf{coNP}$-complete** |
| Row 2 (`safely tight, {*}, not Schaefer, not q.disc., not nc-CPSS`) | $R_{2b} = \{000, 010, 110, 001, 101\}$ and $\overline{R_{2b}}$ | `0`-valid / `1`-valid, safely OR/NAND-free | **$\mathsf{coNP}$-complete** |

(Verified exhaustively in `verify.py` Suite 1.)

---

## 2. Stage 1: Polarity-Aligned Implicative 3-CNF Reduction

**Lemma 1.** *There is a polynomial-time reduction mapping any 3-CNF formula $\phi$ over variables $x_1,\dots,x_n$ together with two distinct satisfying assignments $\mathbf{s}, \mathbf{t} \in \{0,1\}^n$ such that every solution of $\phi$ is connected in $G(\phi)$ to $\mathbf{s}$ or $\mathbf{t}$ (as produced by Gopalan et al. Lemma 3.6 / Schwerdtfeger `lem:l36`, `diss.tex` L1052–1074) to a CNF formula $\phi^*$ over $N$ variables whose clauses are exclusively of the three no-repeated-variable forms*
$$(a \lor \overline{b}), \qquad (a \lor c \lor \overline{b}), \qquad (\overline{a} \lor \overline{b} \lor c),$$
*such that $0^N$ and $1^N$ are solutions of $\phi^*$, every solution of $G(\phi^*)$ lies in $[0^N]$ or $[1^N]$, and $0^N \sim 1^N$ in $G(\phi^*)$ if and only if $\mathbf{s} \sim \mathbf{t}$ in $G(\phi)$.*

*Proof.*
1. **Normalize $\phi$ and align $\mathbf{s} \mapsto 0^n$:** Simplify tautological clauses $(x_r \lor \overline{x_r} \lor \cdots)$ by dropping them, and collapse duplicate literals within each clause. Define $\phi'$ over $x'_1,\dots,x'_n$ by substituting $x_i \leftarrow x'_i \oplus s_i$. Then $G(\phi') \cong G(\phi)$ via $\mathbf{x} \mapsto \mathbf{x} \oplus \mathbf{s}$, taking $\mathbf{s} \mapsto 0^n$ and $\mathbf{t} \mapsto \mathbf{t}' := \mathbf{t} \oplus \mathbf{s} \neq 0^n$. Partition $\{1,\dots,n\}$ into
   $$I := \{i \in [n] : t'_i = 0\}, \qquad J := \{j \in [n] : t'_j = 1\}.$$
   Since $\mathbf{t}' \neq 0^n$, $|J| \ge 1$. Because $0^n \models \phi'$, every remaining clause $c$ of $\phi'$ contains at least one negative literal.
2. **Control and clause gadgets:** Introduce two control variables $p, q$, plus for each clause $c$ of $\phi'$:
   - if $|c| = 1$, say $c = (\overline{u_0})$, add no extra $v$-variables and emit the 2-clause $(p \lor \overline{u_0})$;
   - if $|c| = 2$, say $c = (\ell_0 \lor \ell_1)$ ordered with $\ell_0 = \overline{u_0}$ negative and $\ell_1$ over $u_1 \neq u_0$, introduce one fresh variable $v_{c,1}$ and emit $(p \lor \overline{u_0} \lor v_{c,1}) \land (\overline{v_{c,1}} \lor \ell_1 \lor p)$;
   - if $|c| = 3$, say $c = (\ell_0 \lor \ell_1 \lor \ell_2)$ ordered with $\ell_0 = \overline{u_0}$ negative and distinct $u_0, u_1, u_2$, introduce two fresh variables $v_{c,1}, v_{c,2}$ and emit
     $$(p \lor \overline{u_0} \lor v_{c,1}) \land (\overline{v_{c,1}} \lor \ell_1 \lor v_{c,2}) \land (\overline{v_{c,2}} \lor \ell_2 \lor p).$$
   Notice every emitted clause has distinct variables and one of the three target shapes $(a \lor \overline{b})$, $(a \lor c \lor \overline{b})$, $(\overline{a} \lor \overline{b} \lor c)$. Add the control clauses:
   $$(p \lor \overline{q}), \qquad (x'_j \lor \overline{p}) \ \ (\forall j \in J), \qquad (\overline{p} \lor \overline{x'_i} \lor q) \ \ (\forall i \in I).$$
   Let $N$ be the total number of variables $(\mathbf{x}', p, q, \mathbf{v})$.
3. **Fiber analysis of $G(\phi^*)$:**
   - *Slice $p = 0$:* By $(p \lor \overline{q})$, any solution with $p = 0$ must have $q = 0$, and the remaining control clauses $(x'_j \lor 1)$ and $(1 \lor \overline{x'_i} \lor 0)$ are trivially satisfied. For each clause $c$ of $\phi'$, setting $p = 0$ turns the gadget into the chain encoding $(c_0 \lor \cdots \lor c_{|c|-1})$:
     - when $|c|=1$: $(\overline{u_0})$ enforces $c$ with trivial fiber;
     - when $|c|=2$: $(\overline{u_0} \lor v_{c,1}) \land (\overline{v_{c,1}} \lor \ell_1)$ forces $c$ to hold, has connected witness set $F_c(\mathbf{x}') \subseteq \{0,1\}$ (either $\{0\}$, $\{1\}$, or $\{0,1\}$), shares a witness across every Hamming-1 step of satisfying $\mathbf{x}'$ (if $\mathbf{x}', \mathbf{y}'$ differ on $u_0$, $v_{c,1}=1$ works whenever $\ell_1(\mathbf{x}')=1$, and if $\ell_1(\mathbf{x}')=0$ then both $\overline{u_0}$ must be $1$ so $u_0$ cannot flip; symmetrically if they differ on $u_1$), and contains $v_{c,1} = 0$ when $\mathbf{x}' = 0^n$ (since $\overline{u_0} = 1$);
     - when $|c|=3$: $(\overline{u_0} \lor v_{c,1}) \land (\overline{v_{c,1}} \lor \ell_1 \lor v_{c,2}) \land (\overline{v_{c,2}} \lor \ell_2)$ enforces $(\ell_0 \lor \ell_1 \lor \ell_2)$ ($v_{c,1}=0 \implies \ell_0=1$; $v_{c,1}=1, v_{c,2}=0 \implies \ell_1=1$; $v_{c,2}=1 \implies \ell_2=1$). Explicitly, $(v_{c,1}, v_{c,2}) \in \{0,1\}^2$ loses $(0,0),(0,1)$ when $\ell_0=0$, loses $(1,0)$ when $\ell_1=0$, and loses $(0,1),(1,1)$ when $\ell_2=0$. Every nonempty fiber among the $7$ satisfying assignments of $(\ell_0, \ell_1, \ell_2)$ is connected in $\{0,1\}^2$: $\{00,01,10,11\}$ at $(1,1,1)$; $\{00\}$ at $(1,0,0)$; $\{00,01,11\}$ at $(1,0,1)$; $\{00,10\}$ at $(1,1,0)$; $\{10,11\}$ at $(0,1,1)$; $\{10\}$ at $(0,1,0)$; and $\{11\}$ at $(0,0,1)$. Moreover, every adjacent pair of satisfying assignments shares at least one $(v_{c,1}, v_{c,2})$ witness, and at $\mathbf{x}' = 0^n$ (where $\ell_0 = 1$), $(v_{c,1}, v_{c,2}) = (0, 0) \in F_c(0^n)$.
     Therefore, $0^N \models \phi^*$, every solution with $p = 0$ is connected within the $p = 0$ slice to $(0^n, 0, 0, 0^{|\mathbf{v}|}) = 0^N$ or to $(\mathbf{t}', 0, 0, \mathbf{v}^{\mathbf{t}'})$, and two $p=0$ solutions over $\mathbf{x}', \mathbf{y}'$ connect inside $p=0$ iff $\mathbf{x}' \sim \mathbf{y}'$ in $G(\phi')$.
   - *Slice $p = 1$:* Notice $p$ appears only positively in every clause gadget $(p \lor \overline{u_0} \lor v_{c,1})$, $(\overline{v_{c,2}} \lor \ell_2 \lor p)$, $(p \lor \overline{u_0})$, and $(p \lor \overline{q})$. Hence at $p = 1$, $(x'_j \lor \overline{p})$ forces $x'_j = 1$ for all $j \in J$, while:
     - if $q = 1$, all $x'_i$ ($i \in I$) are unconstrained ($\overline{1} \lor \overline{x'_i} \lor 1 \equiv \top$). Each $|c|=2$ gadget reduces to $(v_{c,1} \lor \overline{v_{c,1}} \lor \ell_1 \lor 1) \equiv \top$ so $v_{c,1}$ flips freely to $1$. Each $|c|=3$ gadget reduces to $(\overline{v_{c,1}} \lor \ell_1 \lor v_{c,2})$ (allowing all of $\{00, 01, 11\}$ when $\ell_1=0$, and all of $\{00, 01, 10, 11\}$ when $\ell_1=1$), which is connected and contains $(1, 1)$ independently of $\mathbf{x}'$. Thus any $(p=1, q=1)$ solution connects inside $(p=1, q=1)$ in two phases: first flip each clause's witnesses $\mathbf{v}$ within its connected fiber to $1^{|\mathbf{v}|}$, then flip all $x'_i = 0$ ($i \in I$) one-by-one to $1$, reaching $1^N$.
     - if $q = 0$, $(\overline{p} \lor \overline{x'_i} \lor q)$ forces $x'_i = 0$ for all $i \in I$, hence $\mathbf{x}' = \mathbf{t}'$ uniquely! Then any valid $\mathbf{v}$ at $(p=1, q=0, \mathbf{x}'=\mathbf{t}')$ has every component $v_{c,*}$ adjacent in $q$ to $(p=1, q=1, \mathbf{x}'=\mathbf{t}', \mathbf{v})$ (since flipping $q: 0 \to 1$ only relaxes constraints), and since $\mathbf{t}' \models \phi'$, picking any $\mathbf{v}^{\mathbf{t}'}$ satisfying the $p=0$ slice at $\mathbf{x}'=\mathbf{t}'$ also satisfies $p=1$ (as $p$ occurs only positively in clause gadgets!).
   - *Transitions between $p=0$ and $p=1$:* Any edge flipping $p: 0 \leftrightarrow 1$ keeps $q = 0$ (since $p=0 \implies q=0$) and therefore must occur at $\mathbf{x}' = \mathbf{t}'$ (since $p=1, q=0 \implies \mathbf{x}' = \mathbf{t}'$). Hence the $(p=1)$-slice forms a single connected component $[1^N]$ whose unique bridge to the $(p=0)$-slice lies inside $\mathbf{x}' = \mathbf{t}'$, which belongs to $[\mathbf{t}']^{(p=0)}$. Thus $G(\phi^*)$ has $\le 2$ components $[0^N]$ and $[1^N]$, and $0^N \sim 1^N$ iff $0^n \sim \mathbf{t}'$ in $G(\phi')$ iff $\mathbf{s} \sim \mathbf{t}$ in $G(\phi)$. $\square$

---

## 3. Proof of Theorem 1: $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ is $\mathsf{PSPACE}$-complete

**Upper bound:** $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\}) \in \mathsf{PSPACE}$ by Schwerdtfeger `thm:trich-1` item 5 (`diss.tex` L2554) / Savitch reachability over all pairs $(\mathbf{a}, \mathbf{b}) \in \{0,1\}^M$.

**Lower bound ($\mathsf{PSPACE}$-hardness):** Starting from Lemma 1's formula $\phi^*(y_1,\dots,y_N)$ with clause sets $C_2 = \{(a \lor \overline{b})\}$, $C_3^+ = \{(a \lor c \lor \overline{b})\}$, $C_3^- = \{(\overline{a} \lor \overline{b} \lor c)\}$, introduce one fresh witness variable $w_c$ per $c \in C_2$, one fresh witness variable $u_c$ per $c \in C_3^+ \cup C_3^-$, and two global selector variables $z_0, z_1$ (total $M = N + |C_2| + |C_3^+| + |C_3^-| + 2$ variables). Define the $\mathrm{CNF}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ formula $\psi$ as the conjunction of:
1. For each $c = (a \lor \overline{b}) \in C_2$: $R_{\mathrm{NAE}}(a, w_c, z_0) \land R_{\mathrm{NAE}}(w_c, b, z_1)$.
2. For each $c = (a \lor c' \lor \overline{b}) \in C_3^+$: $R_{\mathrm{NAE}}(a, c', u_c) \land R_{\mathrm{NAE}}(u_c, b, z_1)$.
3. For each $c = (\overline{a} \lor \overline{b} \lor c') \in C_3^-$: $R_{\mathrm{NAE}}(a, b, u_c) \land R_{\mathrm{NAE}}(u_c, c', z_0)$.
4. For every $i \in \{1,\dots,N\}$: $R_{\mathrm{NAE}}(y_i, z_0, z_1)$.

Since $a, b, c'$ are distinct variables of $\{y_1,\dots,y_N\}$ and $w_c, u_c, z_0, z_1$ are distinct new variables, every triple in $\psi$ has 3 distinct variables. We analyze all four $(z_0, z_1)$-slices of $G(\psi)$:

- **Slice $(z_0, z_1) = (0, 1)$:** Constraint (4) becomes $R_{\mathrm{NAE}}(y_i, 0, 1) \equiv \top$, leaving every $y_i$ unconstrained. For each clause gadget:
  - $c = (a \lor \overline{b}) \in C_2$: $R_{\mathrm{NAE}}(a, w_c, 0) \land R_{\mathrm{NAE}}(w_c, b, 1)$ means $(a \lor w_c) \land (\overline{w_c} \lor \overline{b})$, which forces $a \lor \overline{b}$. Its witness fibers are $F(0,0)=\{1\}$, $F(1,1)=\{0\}$, $F(1,0)=\{0,1\}$ (all connected, and adjacent pairs $(0,0)$–$(1,0)$ and $(1,1)$–$(1,0)$ share a witness).
  - $c = (a \lor c' \lor \overline{b}) \in C_3^+$: $R_{\mathrm{NAE}}(a, c', u_c) \land (\overline{u_c} \lor \overline{b})$ enforces $(a \lor c' \lor \overline{b})$ (if $b=1$ then $u_c=0$, so $R_{\mathrm{NAE}}(a, c', 0)$ forbids $a=c'=0$). Its nonempty fibers are $\{1\}$ at $(0,0,0)$, $\{0\}$ at $(1,1,1), (1,1,0), (1,0,1), (0,1,1)$ (all four triples with $b=1$ or $a=c'=1$), and $\{0,1\}$ at $(1,0,0), (0,1,0)$; every nonempty fiber is connected and adjacent satisfying triples share a witness (specifically $(0,0,0)$ shares $1$ with $(1,0,0)$ and $(0,1,0)$, while every pair among the remaining 6 triples shares $0$).
  - $c = (\overline{a} \lor \overline{b} \lor c') \in C_3^-$: $R_{\mathrm{NAE}}(a, b, u_c) \land (u_c \lor c')$ enforces $(\overline{a} \lor \overline{b} \lor c')$ (if $c'=0$ then $u_c=1$, forbidding $a=b=1$). Again all 7 nonempty fibers are connected ($F(0,0,0)=\{1\}$, $F(1,1,1)=\{0\}$, adjacent satisfying triples share a witness).
  By Gopalan et al.'s Structural Expressibility Lemma (`lem:l32`, `diss.tex` L1175–1204), the $(0,1)$-slice of $G(\psi)$ has at most two components: $A_0 := [(0^N, \mathbf{1}_w, \mathbf{1}_u, 0, 1)]^{(0,1)}$ and $A_1 := [(1^N, \mathbf{0}_w, \mathbf{0}_u, 0, 1)]^{(0,1)}$, and $A_0 = A_1$ inside $(0,1)$ iff $0^N \sim 1^N$ in $G(\phi^*)$.
- **Slice $(z_0, z_1) = (1, 0)$:** Since $R_{\mathrm{NAE}}$ is complementive, $\mathbf{a} \mapsto \overline{\mathbf{a}}$ is a graph isomorphism from the $(0,1)$-slice onto the $(1,0)$-slice. Hence $(1,0)$ consists of the components $B_0 := \overline{A_0} = [(1^N, \mathbf{0}_w, \mathbf{0}_u, 1, 0)]^{(1,0)}$ and $B_1 := \overline{A_1} = [(0^N, \mathbf{1}_w, \mathbf{1}_u, 1, 0)]^{(1,0)}$, with $B_0 = B_1$ iff $A_0 = A_1$.
- **Slice $(z_0, z_1) = (0, 0)$:** Constraint (4) is $R_{\mathrm{NAE}}(y_i, 0, 0)$, forcing $y_i = 1$ for every $i \in \{1,\dots,N\}$. Substituting $\mathbf{y} = 1^N$ and $z_0 = z_1 = 0$:
  - Every $c \in C_2$ gives $R_{\mathrm{NAE}}(1, w_c, 0) \land R_{\mathrm{NAE}}(w_c, 1, 0) \equiv \top$, leaving $w_c \in \{0,1\}$ completely free!
  - Every $c \in C_3^+ \cup C_3^-$ gives $R_{\mathrm{NAE}}(1, 1, u_c) \land R_{\mathrm{NAE}}(u_c, 1, 0)$, forcing $u_c = 0$!
  Hence the entire $(0,0)$-slice is the connected hypercube $S_{00} := \{1^N\} \times \{0,1\}^{|C_2|} \times \{0^{|C_3|}\} \times \{(0,0)\}$. In particular, $\mathbf{p}_{00} := (1^N, \mathbf{0}_w, \mathbf{0}_u, 0, 0) \in S_{00}$ differs by a single flip of $z_1$ from $(1^N, \mathbf{0}_w, \mathbf{0}_u, 0, 1) \in A_1$ and by a single flip of $z_0$ from $(1^N, \mathbf{0}_w, \mathbf{0}_u, 1, 0) \in B_0$. Moreover, **no** vertex of $S_{00}$ bridges directly to $A_0$ or $B_1$ (when $A_0 \neq A_1$): every vertex of $S_{00}$ has $\mathbf{y} = 1^N$, so any single-bit flip of $z_1$ or $z_0$ lands in $(0,1)$ or $(1,0)$ with $\mathbf{y} = 1^N$, which forces $\mathbf{w} = \mathbf{0}_w, \mathbf{u} = \mathbf{0}_u$ and therefore lies strictly in $A_1$ or $B_0$. Thus $S_{00}$ merges only $A_1$ and $B_0$.
- **Slice $(z_0, z_1) = (1, 1)$:** By complementivity, the $(1,1)$-slice is the connected hypercube $S_{11} := \{0^N\} \times \{0,1\}^{|C_2|} \times \{1^{|C_3|}\} \times \{(1,1)\}$, whose vertex $(0^N, \mathbf{1}_w, \mathbf{1}_u, 1, 1)$ bridges $A_0$ and $B_1$ and (having $\mathbf{y} = 0^N$) bridges only to $A_0$ and $B_1$.

Furthermore, no edge can exist directly between $(0,0)$ and $(1,1)$, nor between $(0,1)$ and $(1,0)$ (Hamming distance 2 on $(z_0, z_1)$). Therefore, the connected components of $G(\psi)$ are exactly $A_1 \cup B_0 \cup S_{00}$ and $A_0 \cup B_1 \cup S_{11}$, which merge into a single component if and only if $A_0 = A_1$ inside $(0,1)$, i.e., iff $0^N \sim 1^N$ in $G(\phi^*)$ iff $\mathbf{s} \sim \mathbf{t}$ in $G(\phi)$. Hence $\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ is $\mathsf{PSPACE}$-complete. $\square$

---

## 4. Proof of Theorem 2: $\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$ is $\mathsf{PSPACE}$-complete

Recall $R_2 = \{0,1\}^3 \setminus \{100, 011\}$ (using coordinate convention bit $0 = x_1$, bit $1 = x_2$, bit $2 = x_3$, so $R_2(x_1, x_2, x_3)$ holds iff $x_1 \in \{x_2, x_3\}$). Observe:
$$R_2(x, y, 0) \equiv (\overline{x} \lor y), \qquad R_2(x, y, 1) \equiv (x \lor \overline{y}).$$
And $R_2(u, 0, 0)$ forces $u = 0$, $R_2(u, 1, 1)$ forces $u = 1$, while $R_2(u, 0, 1) = R_2(u, 1, 0) \equiv \top$.

**Upper bound:** Again in $\mathsf{PSPACE}$ by `thm:trich-1` item 5.

**Lower bound:** Given $\phi^*(y_1,\dots,y_N)$ from Lemma 1, introduce one fresh witness variable $u_c$ per 3-clause $c \in C_3^+ \cup C_3^-$ and two selector variables $z_0, z_1$ (no extra witnesses needed for $C_2$!). Define $\psi$ in $\mathrm{CNF}_{\mathrm{ni}}(\{R_2\})$ by:
1. For each $(a \lor \overline{b}) \in C_2$: $R_2(a, b, z_1)$.
2. For each $(a \lor c' \lor \overline{b}) \in C_3^+$: $R_2(u_c, a, c') \land R_2(u_c, b, z_1)$.
3. For each $(\overline{a} \lor \overline{b} \lor c') \in C_3^-$: $R_2(u_c, a, b) \land R_2(u_c, c', z_0)$.
4. For every $i \in \{1,\dots,N\}$: $R_2(y_i, z_0, z_1)$.

Analysis of the four $(z_0, z_1)$-slices:
- **Slice $(0, 1)$:** Constraint (4) is $R_2(y_i, 0, 1) \equiv \top$. Constraint (1) is $R_2(a, b, 1) \equiv (a \lor \overline{b})$. For (2), $R_2(u_c, a, c') \land R_2(u_c, b, 1)$ requires $b \implies u_c$ and $u_c \in \{a, c'\}$, which expresses $(a \lor c' \lor \overline{b})$ structurally: when $b=1$, $u_c=1 \implies (a \lor c')$; the exact nonempty fibers are $\{0\}$ at $(0,0,0)$, $\{1\}$ at $(1,1,0), (1,0,1), (0,1,1), (1,1,1)$, and $\{0,1\}$ at $(1,0,0), (0,1,0)$, so every fiber is connected and adjacent satisfying pairs share a witness, with $F(0,0,0)=\{0\}$ and $F(1,1,1)=\{1\}$. For (3), $R_2(u_c, a, b) \land R_2(u_c, c', 0)$ requires $u_c \implies c'$ and $u_c \in \{a, b\}$, which expresses $(\overline{a} \lor \overline{b} \lor c')$ structurally with connected fibers, adjacent witness overlap, $F(0,0,0)=\{0\}$, $F(1,1,1)=\{1\}$ (verified exhaustively in `verify.py` Suite 3). Hence $(0,1)$ has components $A_0 = [(0^N, \mathbf{0}_u, 0, 1)]$ and $A_1 = [(1^N, \mathbf{1}_u, 0, 1)]$, equal iff $0^N \sim 1^N$ in $G(\phi^*)$.
- **Slice $(1, 0)$:** By complementivity of $R_2$, $(1,0)$ has components $B_0 = \overline{A_0} = [(1^N, \mathbf{1}_u, 1, 0)]$ and $B_1 = \overline{A_1} = [(0^N, \mathbf{0}_u, 1, 0)]$, equal iff $A_0 = A_1$.
- **Slice $(0, 0)$:** Constraint (4) forces $y_i = 0$ for all $i$. Every (2) and (3) constraint then becomes $R_2(u_c, 0, 0) \land R_2(u_c, 0, 0)$, forcing $u_c = 0$ for all $c$, and every (1) constraint $R_2(0, 0, 0)$ holds. Thus the $(0,0)$-slice is the **unique singleton** $(0^N, \mathbf{0}_u, 0, 0)$, which is adjacent via single bit flips of $z_1$ and $z_0$ to $(0^N, \mathbf{0}_u, 0, 1) \in A_0$ and $(0^N, \mathbf{0}_u, 1, 0) \in B_1$!
- **Slice $(1, 1)$:** By complementivity, the **unique singleton** $(1^N, \mathbf{1}_u, 1, 1)$ bridges $A_1$ and $B_0$.

Hence $G(\psi)$ is connected iff $A_0 = A_1$ iff $\mathbf{s} \sim \mathbf{t}$ in $G(\phi)$. $\square$

---

## 5. Proof of Theorem 3: All 3-Ary Row 2 Relations are $\mathsf{coNP}$-complete

**Upper bound:** All four canonical 3-ary Row 2 relations are `safely tight` ($R_{2a}, R_{2b}$ are safely OR-free; $\overline{R_{2a}}, \overline{R_{2b}}$ are safely NAND-free), so by Schwerdtfeger `thm:trich-1` item 3 (`cor:c47`, `diss.tex` L1697–1706 & L2550), $\mathrm{Conn}(\{R\}) \in \mathsf{coNP}$.

**Lower bound (from `1-in-3 SAT` without repeated variables):** Recall that `1-in-3 SAT` (given $m \ge 1$ 3-element subsets $(a_j, b_j, c_j) \subseteq \{1,\dots,n\}$ with $a_j, b_j, c_j$ pairwise distinct — $m=0$ is trivially satisfiable — does there exist $\mathbf{x} \in \{0,1\}^n$ with $x_{a_j} + x_{b_j} + x_{c_j} = 1$ for every $j$?) is $\mathsf{NP}$-complete (Schaefer's dichotomy theorem). We reduce $\Phi$ ($m \ge 1$) in polynomial time to $\mathrm{CNF}_{\mathrm{ni}}(\{R\})$ instances $\psi$ such that $G(\psi)$ is **disconnected if and only if $\Phi$ is satisfiable**.

### 5.1. Proof for $R_{2a} = \{000, 100, 010, 110, 101, 011\}$ ($x_3 \implies x_1 \neq x_2$)

Construct $\psi_{2a}(\Phi)$ over variables $\{t_1, t_2, t_3, z_0, \mathrm{one}\} \cup \{x_i, w_i, s_i : i \in [n]\}$ with distinct-variable constraints:
1. Anchor: $R_{2a}(t_1, t_2, t_3) \land R_{2a}(t_2, t_3, t_1) \land R_{2a}(t_3, t_1, t_2)$, whose exact solutions on $(t_1, t_2, t_3)$ are $\{000, 110, 101, 011\}$.
2. Global zero & switch:
   $$R_{2a}(t_1, t_2, z_0) \land R_{2a}(t_2, t_3, z_0) \land R_{2a}(t_3, t_1, z_0), \qquad R_{2a}(t_3, \mathrm{one}, t_1) \land R_{2a}(t_1, \mathrm{one}, t_2) \land R_{2a}(t_2, \mathrm{one}, t_3).$$
   - On all 4 anchor states, two of $t_1, t_2, t_3$ are equal, so $z_0 = 0$ unconditionally.
   - If $(t_1, t_2, t_3) \in \{110, 101, 011\}$, one constraint $R_{2a}(t_r, \mathrm{one}, t_s)$ has $(t_r, t_s) = (0, 1)$ (forcing $\mathrm{one} = 1$) while another has $(t_{r'}, t_{s'}) = (1, 1)$ (forcing $\mathrm{one} = 0$), a contradiction; at $(0,0,0)$, $\mathrm{one} \in \{0,1\}$. Hence the **exact** solution set of constraints (1)–(2) on $(t_1, t_2, t_3, z_0, \mathrm{one})$ is $\{(0,0,0,0,0),\, (0,0,0,0,1)\}$.
3. Variable couplings for each $i \in [n]$:
   $$R_{2a}(z_0, \mathrm{one}, w_i) \land R_{2a}(w_i, x_i, \mathrm{one}) \land R_{2a}(s_i, w_i, \mathrm{one}).$$
   - When $\mathrm{one} = 1$: $w_i = \overline{x_i}$ and $s_i = \overline{w_i} = x_i$ (while $R_{2a}(0, 1, w_i)$ allows $w_i \in \{0,1\}$).
   - When $\mathrm{one} = 0$ (and $z_0 = 0$): $R_{2a}(0, 0, w_i)$ forces $w_i = 0$, while the other two become $R_{2a}(\cdot, \cdot, 0) \equiv \top$.
4. For each `1-in-3` clause $(a, b, c)$ of $\Phi$ ($a, b, c$ distinct):
   $$R_{2a}(w_a, w_b, w_c) \land R_{2a}(w_b, w_c, w_a) \land R_{2a}(w_c, w_a, w_b) \land R_{2a}(\mathrm{one}, x_a, s_b).$$
   - When $\mathrm{one} = 1$: the 3-cycle restricts $(w_a, w_b, w_c) = (\overline{x_a}, \overline{x_b}, \overline{x_c})$ to $\{000, 110, 101, 011\}$, i.e. $(x_a, x_b, x_c) \in \{111, 001, 010, 100\}$, and $R_{2a}(1, x_a, s_b) \equiv \neg(x_a \land x_b)$ eliminates $(1,1,1)$, enforcing exact `1-in-3(x_a, x_b, x_c)`.
   - When $\mathrm{one} = 0$: every $w_i = 0$ so the 3-cycle holds trivially, and $R_{2a}(0, x_a, s_b) \equiv (s_b \implies x_a)$.

*Correctness:*
- If $\Phi$ ($m \ge 1$) has a satisfying assignment $\mathbf{x}^*$, then some clause $(a,b,c)$ has $x_a^* + x_b^* + x_c^* = 1$, so there exists an index $i_0 \in [n]$ with $x_{i_0}^* = 0$ (hence $w_{i_0} = 1 - x_{i_0}^* = 1$). Define $\mathbf{p}^* := (0,0,0,0,1,\mathbf{x}^*,\overline{\mathbf{x}^*},\mathbf{x}^*)$, i.e., $(t_1, t_2, t_3, z_0, \mathrm{one}) = (0,0,0,0,1)$, $x_i = s_i = x_i^*$, and $w_i = 1 - x_i^*$. By (1)–(4), $\mathbf{p}^* \models \psi_{2a}$. Moreover, $\mathbf{p}^*$ is an **isolated (degree-$0$)** vertex of $G(\psi_{2a})$:
  - flipping any $t_j : 0 \to 1$ or $z_0 : 0 \to 1$ leaves $\{(0,0,0,0,0),(0,0,0,0,1)\}$, violating (1)–(2);
  - flipping any $x_i$, $w_i$, or $s_i$ violates $R_{2a}(w_i, x_i, 1)$ or $R_{2a}(s_i, w_i, 1)$;
  - flipping $\mathrm{one} : 1 \to 0$ violates $R_{2a}(z_0, \mathrm{one}, w_{i_0}) = R_{2a}(0, 0, 1) \notin R_{2a}$ (since $w_{i_0} = 1$).
  Since $0^M \models \psi_{2a}$ and $\mathbf{p}^* \neq 0^M$ is isolated, $G(\psi_{2a})$ is disconnected.
- If $\Phi$ is unsatisfiable, no solution of $\psi_{2a}$ can have $\mathrm{one} = 1$ (since $\mathrm{one} = 1$ forces $\mathbf{x} \models \Phi$). Together with constraints (1)–(2), **every** solution of $\psi_{2a}$ has $(t_1, t_2, t_3, z_0, \mathrm{one}) = (0,0,0,0,0)$ and $w_i = 0$ for all $i$. In any such solution, every variable $s_j$ occurs *only* in slot 3 of constraints $R_{2a}(0, x_a, s_b) \equiv (s_b \implies x_a)$ ($R_{2a}(s_i, 0, 0) \equiv \top$), so all $s_j = 1$ can be flipped to $0$ sequentially without leaving the solution space; once $\mathbf{s} = 0^n$, all constraints become trivial and all $x_i = 1$ flip sequentially to $0^n$, reaching $0^M$. Thus $G(\psi_{2a})$ is connected.

### 5.2. Proof for $R_{2b} = \{000, 010, 110, 001, 101\}$

Construct $\psi_{2b}(\Phi)$ over $\{t_1, t_2, t_3, t_4, \mathrm{zero}\} \cup \{x_i, \overline{w}_i : i \in [n]\}$ (writing $\mathrm{one} := t_1$):
1. Anchor:
   $$R_{2b}(t_1, t_2, t_3) \land R_{2b}(t_2, t_3, t_1) \land R_{2b}(t_3, t_1, t_4) \land R_{2b}(t_4, t_1, t_3) \land R_{2b}(\mathrm{zero}, t_3, t_4).$$
   By direct evaluation on $\{0,1\}^5$, its **exact** solutions are $\{(0,0,0,0,0), (1,1,0,0,0)\}$: first 4 constraints force $(t_1, t_2, t_3, t_4) \in \{0000, 1100, 0011\}$, and $R_{2b}(\mathrm{zero}, 0, 0)$ forces $\mathrm{zero}=0$ on $0000, 1100$ while $R_{2b}(\mathrm{zero}, 1, 1)$ has no valid $\mathrm{zero} \in \{0,1\}$, ruling out $0011$.
2. Variable couplings for each $i \in [n]$: $R_{2b}(\overline{w}_i, \mathrm{one}, \mathrm{zero}) \land R_{2b}(\mathrm{one}, x_i, \overline{w}_i)$.
   - When $\mathrm{one} = 1, \mathrm{zero} = 0$: $\overline{w}_i = 1 - x_i$ (and $R_{2b}(\overline{w}_i, 1, 0) \equiv \top$).
   - When $\mathrm{one} = 0, \mathrm{zero} = 0$: $R_{2b}(\overline{w}_i, 0, 0)$ forces $\overline{w}_i = 0$, and $R_{2b}(0, x_i, \overline{w}_i) \equiv \mathrm{NAND}(x_i, \overline{w}_i)$.
3. For each `1-in-3` clause $(a, b, c)$ of $\Phi$ ($a, b, c$ distinct):
   $$R_{2b}(\overline{w}_a, x_b, x_c) \land R_{2b}(\mathrm{zero}, x_a, x_b) \land R_{2b}(\mathrm{zero}, x_a, x_c) \land R_{2b}(\mathrm{zero}, x_b, x_c).$$
   - When $\mathrm{one} = 1, \mathrm{zero} = 0$: the last three enforce pairwise $\mathrm{NAND}$ on $(x_a, x_b, x_c)$ (allowing only $000, 100, 010, 001$). If $x_a = 1$, then $x_b = x_c = 0$ and $\overline{w}_a = 0$, satisfying $R_{2b}(0, 0, 0)$; if $x_a = 0$, then $\overline{w}_a = 1$ and $R_{2b}(1, x_b, x_c)$ forces $x_b \neq x_c$, killing $000$ and allowing $(0,1,0), (0,0,1)$. Thus exact `1-in-3(x_a, x_b, x_c)` holds!
   - When $\mathrm{one} = 0, \mathrm{zero} = 0$: $\overline{w}_a = 0$, so every constraint in (2)–(3) has first coordinate $0$ and equals $\mathrm{NAND}$, which is downward-closed (`1 -> 0` flips always preserve satisfaction).

*Correctness:* If $\Phi$ is satisfiable, $(1,1,0,0,0)$ extends to a solution at Hamming distance $2$ on $(t_1, t_2)$ from $(0,0,0,0,0)$, so $G(\psi_{2b})$ is disconnected. If $\Phi$ is unsatisfiable, $(1,1,0,0,0)$ has no valid extension, so every solution lies in the $(0,0,0,0,0)$-slice, where every constraint is pure $\mathrm{NAND}$ and every solution flips $1 \to 0$ bit-by-bit to $0^M$; hence $G(\psi_{2b})$ is connected.

### 5.3. Dual Relations $\overline{R_{2a}}$ and $\overline{R_{2b}}$
By bitwise complementation $\mathbf{x} \mapsto \overline{\mathbf{x}}$, $G(\psi)$ over $\mathrm{CNF}_{\mathrm{ni}}(\{\overline{R}\})$ is isomorphic to $G(\psi)$ over $\mathrm{CNF}_{\mathrm{ni}}(\{R\})$, so $\mathrm{Conn}_{\mathrm{ni}}(\{\overline{R_{2a}}\})$ and $\mathrm{Conn}_{\mathrm{ni}}(\{\overline{R_{2b}}\})$ are also $\mathsf{coNP}$-complete. $\square$

---

## 6. Reproducibility Map (`verify.py`)

`verify.py` verifies every component deterministically with exact integer arithmetic:
- **Suite 1:** Exhaustive census of all $255$ non-empty 3-ary Boolean relations ($79$ canonical permutation classes), checking Schwerdtfeger's exact `safely tight`, `nc-CPSS`, `quasi disconnecting`, `implicative`, `Schaefer`, `0`-valid, `1`-valid, and `complementive` predicates and confirming Row 1 has exactly $\{R_{\mathrm{NAE}}, R_2\}$ and Row 2 has exactly $\{R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}\}$.
- **Suite 2:** Exact verification of Lemma 1 (Stage 1) and Theorem 1 ($\mathrm{Conn}_{\mathrm{ni}}(\{R_{\mathrm{NAE}}\})$ Stage 2): structural-expressibility fiber/adjacency checks, $(0,0)/(1,1)$ bridge checks, and 7 end-to-end connected & disconnected instances (including flipped $(\mathbf{s}, \mathbf{t}) \neq (0^n, 1^n)$).
- **Suite 3:** Exact verification of Theorem 2 ($\mathrm{Conn}_{\mathrm{ni}}(\{R_2\})$): structural-expressibility fiber/adjacency checks, singleton $(0,0)/(1,1)$ bridge checks, and 4 full Stage 1 + Stage 2 instances.
- **Suite 4:** Exact verification of Theorem 3 ($\mathrm{Conn}_{\mathrm{ni}}$ for $R_{2a}, \overline{R_{2a}}, R_{2b}, \overline{R_{2b}}$): anchor component isolation, exact `1-in-3` slice verification, and end-to-end `SAT` (disconnected) and `UNSAT` (connected) reductions across all four relations.
