# Exact Complexity of $\mathrm{PW2}(d^*, C')$ for Maximin with Partial Orders

**Target:** Open question in V. Conitzer, T. Walsh, and L. Xia, *"Dominating Manipulations in Voting with Partial Information"*, `arXiv:1106.5448v1` (27 Jun 2011; *Proc. AAAI 2011*, pp. 636–641, `doi:10.1609/aaai.v25i1.7879`), p. 5:
> *"It is an open question if $\mathrm{PW2}(d^*, C')$ with partial orders is NP-hard for maximin."*

**Answer:** **No (assuming $\mathrm{P} \neq \mathrm{NP}$): $\mathrm{PW2}(d^*, C')$ with partial orders for maximin is in $\mathrm{P}$.**
Specifically, there is a deterministic polynomial-time algorithm running in $O(n m^3)$ time (where $n$ is the number of partial votes and $m = |C|$ is the number of alternatives) that decides $\mathrm{PW2}(d^*, C')$ for every fixed $d^* \in C \setminus \{c\}$, every nonempty $C' \subseteq C \setminus \{c, d^*\}$, every fixed linear tie-breaking order on $C$, and every bound (including unbounded) on the number of undetermined pairs per vote. In fact, the algorithm solves the strictly broader promise problem $\mathrm{TwoWinnerPW}$ in which only condition (3) of Definition 3 ($R_{c'} = \emptyset$ for all $c' \in C \setminus \{c, d^*\}$) is assumed.

---

## 1. Definitions and Setup

Following `arXiv:1106.5448v1` (pp. 2–5):

- Let $C = \{c_1, \dots, c_m\}$ be a finite set of alternatives with a fixed linear tie-breaking order $\succ_T$ on $C$ (in the paper, $c_1 \succ_T c_2 \succ_T \dots \succ_T c_m$). Write $\delta = 1$ if $d^* \succ_T c$ and $\delta = 0$ if $c \succ_T d^*$.
- A *strict partial order* $O$ on $C$ is an irreflexive, asymmetric, transitive binary relation on $C$. We write $x \succ_O y$ for $(x, y) \in O$. A *linear order* $L$ on $C$ is a total strict partial order on $C$; $L$ *extends* $O$ if $O \subseteq L$.
- A *profile of partial orders* is a tuple $P_{\mathrm{po}} = (O_1, \dots, O_n)$ of strict partial orders on $C$ ($n \ge 0$). An *extension* of $P_{\mathrm{po}}$ is a profile $P = (L_1, \dots, L_n)$ of linear orders on $C$ such that $O_i \subseteq L_i$ for every $i \in \{1, \dots, n\}$.
- For a single linear order $L$ and distinct $x, y \in C$, define $D_L(x, y) = 1$ if $x \succ_L y$ and $D_L(x, y) = -1$ if $y \succ_L x$. For a profile $P = (L_1, \dots, L_n)$, define
  $$D_P(x, y) = \sum_{i=1}^n D_{L_i}(x, y).$$
  The *maximin score* of $x \in C$ in $P$ is $s_P(x) = \min_{y \in C \setminus \{x\}} D_P(x, y)$ (for $m \ge 2$). The resolute *maximin winner* $r(P) \in C$ is the unique alternative maximizing $s_P(x)$, with ties broken according to $\succ_T$.
- The *weighted majority graph* $\mathrm{WMG}(P)$ has vertex set $C$ and a directed edge $(x, y)$ of weight $D_P(x, y)$ whenever $D_P(x, y) > 0$. Since $D_P$ is uniquely recoverable from $\mathrm{WMG}(P)$ ($D_P(x, y) = w(x, y)$ if $(x, y)$ is an edge, $-w(y, x)$ if $(y, x)$ is an edge, and $0$ otherwise), maximin is WMG-based.
- For an instance $(r, P_{\mathrm{po}}, c)$, the WMG partition is $\{R_x : x \in C\}$ where $R_x = \{\mathrm{WMG}(P) : P \text{ extends } P_{\mathrm{po}} \text{ and } r(P) = x\}$.
- For a fixed $d^* \in C \setminus \{c\}$ and a nonempty subset $C' \subseteq C \setminus \{c, d^*\}$ (note that this forces $m \ge 3$), let $G_{C'}$ be the directed weighted graph with edges $(c', c)$ of weight $2$ for each $c' \in C'$ and no other edges. In $G + G_{C'}$, the skew-symmetric pairwise margins satisfy $D'(c', c) = D(c', c) + 2$ and $D'(c, c') = D(c, c') - 2$ for each $c' \in C'$, and $D'(x, y) = D(x, y)$ for all other pairs (matching $\mathrm{WMG}(P \cup \{\mathrm{Rev}(d^* \succ c \succ C' \succ \mathrm{Others}),\; [d^* \succ C' \succ c \succ \mathrm{Others}]\})$ in the proof of Theorem 5 of `arXiv:1106.5448v1`).
- **Definition 2 & 3 (`arXiv:1106.5448v1`, pp. 4–5):** $\mathrm{PW2}(d^*, C')$ for maximin is the promise decision problem whose instances are triples $(\mathrm{maximin}, P_{\mathrm{po}}, c)$ satisfying:
  1. For every $G \in R_c$, $r(G + G_{C'}) = d^*$.
  2. For every $x \in C \setminus \{c\}$ and every $G \in R_x$, $r(G + G_{C'}) = r(G)$.
  3. For every $x \in C \setminus \{c, d^*\}$, $R_x = \emptyset$.

  The question is whether $c$ is a possible winner of $P_{\mathrm{po}}$ under maximin, i.e., whether $R_c \neq \emptyset$.

*(Remark on relation to necessary winners.)* Condition (3) implies that in every extension $P$ of $P_{\mathrm{po}}$, either $r(P) = c$ or $r(P) = d^*$ (and not both, as $r$ is resolute). Thus $R_c \neq \emptyset$ holds if and only if $d^*$ is *not* a necessary winner of $P_{\mathrm{po}}$ under maximin. Algorithm 2 of Xia and Conitzer (*JAIR* 41:25–67, 2011; `arXiv:1401.3876v1`, Section 5, p. 33) already solves the necessary-winner problem for maximin in polynomial time. We give a completely self-contained proof below (making explicit both the $b = c$ case, the exact canonical extension construction, and the full acyclicity/transitivity verification), as Conitzer, Walsh, and Xia (`arXiv:1106.5448v1`, p. 5) posed $\mathrm{PW2}(d^*, C')$ for maximin as open without noting this collapse.

*(Remark on the promise vs. non-promise reading.)* Definitions 2–3 and Theorem 6 of `arXiv:1106.5448v1` explicitly treat $\mathrm{PW1}(d^*, C')$ and $\mathrm{PW2}(d^*, C')$ as promise problems (Theorem 6 assumes the input is a $\mathrm{PW2}(d^*, C')$ instance and reduces it to dominating manipulation). Our theorem settles this exact problem in $\mathrm{P}$. It does not address the distinct non-promise problem of simultaneously certifying conditions (1)–(3) and deciding $R_c \neq \emptyset$.

*(Remark on input representation.)* Each strict partial order $O_i$ may be given either directly as a transitively closed relation on $C$ or as an acyclic directed graph whose transitive closure equals $O_i$. Computing the transitive closure of each $O_i$ (e.g., by reachability from each vertex in $C$) takes $O(m^3)$ time per vote, hence $O(n m^3)$ total preprocessing time. We henceforth assume each $O_i$ is given as its full strict partial order (transitively closed, irreflexive, asymmetric).

---

## 2. Canonical Vote-by-Vote Dominance Lemma

Fix a strict partial order $O$ on $C$ ($m \ge 3$), distinct alternatives $c, d^* \in C$, and an arbitrary alternative $b \in C \setminus \{d^*\}$. Define the strict upper cone of $c$ in any strict partial order $Q$ on $C$ by
$$U_Q(c) = \{a \in C \setminus \{c\} : a \succ_Q c\}.$$

**Lemma 1 (Upward Push).** Let $Q$ be any strict partial order on $C$ and let $U = U_Q(c)$. Partition $C \setminus \{c\}$ into $U$ and $W = C \setminus (U \cup \{c\})$. Let $L_U$ be any linear extension of the restriction $Q|_U$, and let $L_W$ be any linear extension of $Q|_W$. Define the linear order
$$L = [L_U \succ c \succ L_W]$$
on $C$. Then $L$ is a linear extension of $Q$, and for every $a \in C \setminus \{c\}$, $a \succ_L c$ if and only if $a \in U$.

*Proof.* Clearly $L$ is a linear order on $C$ with $\{a \in C \setminus \{c\} : a \succ_L c\} = U$. To show $Q \subseteq L$, take any $(x, y) \in Q$. Because $Q$ is irreflexive, $x \neq y$.
- If $x, y \in U$ or $x, y \in W$, then $(x, y) \in L_U \subseteq L$ or $(x, y) \in L_W \subseteq L$, respectively.
- If $x \in U$ and $y \in W \cup \{c\}$, or if $x = c$ and $y \in W$, then $(x, y) \in L$ directly by construction.
- If $y = c$, then $(x, c) \in Q$ implies $x \in U$, already covered.
- If $x = c$ and $y \in U$, then $(c, y) \in Q$ and $(y, c) \in Q$, contradicting asymmetry of $Q$.
- If $x \in W$ and $y \in U$, then $(x, y) \in Q$ and $(y, c) \in Q$ imply $(x, c) \in Q$ by transitivity of $Q$, so $x \in U$, contradicting $x \in W$.

All cases are exhausted, so $Q \subseteq L$. $\square$

---

**Lemma 2 (Explicit Transitive Closure with One Added Edge).** Let $O$ be a strict partial order on $C$, and let $b, d^* \in C$ be distinct with $(d^*, b) \notin O$. Define
$$O^0 = O \cup \bigl\{(x, y) \in C \times C : (x = b \lor x \succ_O b) \land (y = d^* \lor d^* \succ_O y)\bigr\}.$$
Then:
1. $O^0$ is a strict partial order on $C$ that equals the transitive closure of $O \cup \{(b, d^*)\}$. In particular, $(b, d^*) \in O^0$, and a linear order $L$ extends $O^0$ if and only if $L$ extends $O$ and satisfies $b \succ_L d^*$.
2. For any $c \in C \setminus \{b, d^*\}$,
   $$U_{O^0}(c) = \begin{cases} U_O(c) \cup \{b\} \cup \{a \in C : a \succ_O b\} & \text{if } d^* \succ_O c, \\ U_O(c) & \text{if } d^* \not\succ_O c. \end{cases}$$

*Proof.* Set $A = \{x \in C : x = b \lor x \succ_O b\}$ and $B = \{y \in C : y = d^* \lor d^* \succ_O y\}$, so $O^0 = O \cup (A \times B)$.

*(1)* First note that $A \cap B = \emptyset$: if $z \in A \cap B$, then checking all four combinations gives either $b = d^*$ (impossible as $b \neq d^*$), $d^* \succ_O b$ (contradicting $(d^*, b) \notin O$), or $d^* \succ_O z \succ_O b$ (implying $d^* \succ_O b$ by transitivity of $O$, a contradiction).

- **Irreflexivity:** If $(x, x) \in O^0$, then either $(x, x) \in O$ (contradicting irreflexivity of $O$) or $x \in A \cap B$ (impossible since $A \cap B = \emptyset$).
- **Transitivity:** Suppose $(u, v) \in O^0$ and $(v, w) \in O^0$.
  - If both are in $O$, then $(u, w) \in O \subseteq O^0$ by transitivity of $O$.
  - If $(u, v) \in O$ and $(v, w) \in A \times B$, then $w \in B$, and either $v = b$ (so $u \succ_O b$) or $v \succ_O b$ (so $u \succ_O v \succ_O b$, hence $u \succ_O b$); in either case $u \in A$, so $(u, w) \in A \times B \subseteq O^0$.
  - If $(u, v) \in A \times B$ and $(v, w) \in O$, then $u \in A$, and either $v = d^*$ (so $d^* \succ_O w$) or $d^* \succ_O v$ (so $d^* \succ_O v \succ_O w$, hence $d^* \succ_O w$); in either case $w \in B$, so $(u, w) \in A \times B \subseteq O^0$.
  - If both are in $A \times B$, then $v \in A \cap B$, impossible.
- **Asymmetry:** Follows immediately from irreflexivity and transitivity (if $(x, y), (y, x) \in O^0$ then $(x, x) \in O^0$).
- **Equals $\mathrm{tc}(O \cup \{(b, d^*)\})$:** Clearly $O \subseteq O^0$ and $(b, d^*) \in A \times B \subseteq O^0$. Since $O^0$ is transitive, $\mathrm{tc}(O \cup \{(b, d^*)\}) \subseteq O^0$. Conversely, every $(x, y) \in A \times B$ is witnessed by a directed path $x \to^* b \to d^* \to^* y$ of length $1, 2,$ or $3$ in $O \cup \{(b, d^*)\}$, so $O^0 \subseteq \mathrm{tc}(O \cup \{(b, d^*)\})$.
- **Linear extensions:** If $L$ extends $O^0$, then $O \subseteq O^0 \subseteq L$ and $(b, d^*) \in O^0 \subseteq L$. Conversely, if $L$ is a linear order extending $O$ with $(b, d^*) \in L$, then $O \cup \{(b, d^*)\} \subseteq L$; since $L$ is transitive, $O^0 = \mathrm{tc}(O \cup \{(b, d^*)\}) \subseteq L$.

*(2)* Since $c \neq d^*$, we have $c \in B \iff d^* \succ_O c$. Note also that if $d^* \succ_O c$, then $c \notin A$ (since $A \cap B = \emptyset$). Thus
$$U_{O^0}(c) = \{a \in C \setminus \{c\} : (a, c) \in O \cup (A \times B)\} = \begin{cases} U_O(c) \cup A & \text{if } d^* \succ_O c, \\ U_O(c) & \text{if } d^* \not\succ_O c. \end{cases} \quad \square$$

---

**Lemma 3 (Per-Vote Dominance).** Let $O$ be a strict partial order on $C$ ($m \ge 3$), let $c, d^* \in C$ be distinct, and let $b \in C \setminus \{d^*\}$. Define a linear extension $L^* = L^*(O, c, d^*, b)$ of $O$ as follows:
- If $b = c$, let $L^*$ be the upward-push extension of $O$ from Lemma 1 with $Q = O$.
- If $b \neq c$ and $d^* \not\succ_O b$, let $O^0 = \mathrm{tc}(O \cup \{(b, d^*)\})$ (Lemma 2), and let $L^*$ be the upward-push extension of $O^0$ from Lemma 1 with $Q = O^0$. (By Lemma 2(1), $L^*$ extends $O$ and satisfies $b \succ_{L^*} d^*$.)
- If $b \neq c$ and $d^* \succ_O b$, let $L^*$ be the upward-push extension of $O$ from Lemma 1 with $Q = O$.

Then for **every** linear extension $L$ of $O$ and **every** alternative $a \in C \setminus \{c\}$,
$$D_{L^*}(c, a) - D_{L^*}(d^*, b) \;\ge\; D_L(c, a) - D_L(d^*, b). \tag{1}$$

*Proof.* For any linear order $L$ on $C$ and any $x \in C \setminus \{c\}$, define the indicator $z_x(L) = 1$ if $c \succ_L x$ and $z_x(L) = 0$ if $x \succ_L c$, so that $D_L(c, x) = 2 z_x(L) - 1$.

**Case 1: $b = c$.** Then $D_L(d^*, c) = -D_L(c, d^*) = 1 - 2 z_{d^*}(L)$, so
$$D_L(c, a) - D_L(d^*, c) = 2\bigl(z_a(L) + z_{d^*}(L) - 1\bigr).$$
Let $U = U_O(c)$. For every $x \in C \setminus \{c\}$, Lemma 1 gives $z_x(L^*) = 0$ if $x \in U$ and $z_x(L^*) = 1$ if $x \notin U$. For any extension $L$ of $O$, if $x \in U$ then $(x, c) \in O \subseteq L$, so $z_x(L) = 0 = z_x(L^*)$; if $x \notin U$ then $z_x(L^*) = 1 \ge z_x(L)$. Hence $z_x(L^*) \ge z_x(L)$ for all $x \in C \setminus \{c\}$. Applying this to $x = a$ and $x = d^*$ (since $d^* \neq c$) gives $z_a(L^*) + z_{d^*}(L^*) - 1 \ge z_a(L) + z_{d^*}(L) - 1$, establishing (1).

**Case 2: $b \neq c$.** Define $y(L) = 1$ if $d^* \succ_L b$ and $y(L) = 0$ if $b \succ_L d^*$, so that $D_L(d^*, b) = 2 y(L) - 1$. Then
$$D_L(c, a) - D_L(d^*, b) = 2\bigl(z_a(L) - y(L)\bigr).$$
It suffices to prove $z_a(L^*) - y(L^*) \ge z_a(L) - y(L)$ for every extension $L$ of $O$ and every $a \in C \setminus \{c\}$. There are three subcases:

- *Subcase 2a: $d^* \succ_O b$.* Since $O \subseteq L$ and $O \subseteq L^*$, we have $y(L) = y(L^*) = 1$. By Lemma 1 applied to $Q = O$, $z_a(L^*) = 0$ if $a \in U_O(c)$ (in which case $(a, c) \in O \subseteq L$, so $z_a(L) = 0$) and $z_a(L^*) = 1 \ge z_a(L)$ otherwise. Thus $z_a(L^*) - y(L^*) = z_a(L^*) - 1 \ge z_a(L) - 1 = z_a(L) - y(L)$.

- *Subcase 2b: $d^* \not\succ_O b$ and $b \succ_L d^*$.* Then $y(L) = 0$, and $y(L^*) = 0$ because $L^*$ extends $O^0$ which contains $(b, d^*)$. By Lemma 2(1), $L$ also extends $O^0$. By Lemma 1 applied to $Q = O^0$, $z_a(L^*) = 0$ if $a \in U_{O^0}(c)$ (in which case $(a, c) \in O^0 \subseteq L$, so $z_a(L) = 0$) and $z_a(L^*) = 1 \ge z_a(L)$ otherwise. Thus $z_a(L^*) - y(L^*) = z_a(L^*) \ge z_a(L) = z_a(L) - y(L)$.

- *Subcase 2c: $d^* \not\succ_O b$ and $d^* \succ_L b$.* Then $y(L) = 1$ and $y(L^*) = 0$. Since $z_a(L^*), z_a(L) \in \{0, 1\}$, we have
  $$z_a(L^*) - y(L^*) = z_a(L^*) \ge 0 \ge z_a(L) - 1 = z_a(L) - y(L).$$

In every case, (1) holds. $\square$

---

## 3. Main Theorem and Polynomial-Time Algorithm

**Algorithm $\mathcal{A}(C, \succ_T, P_{\mathrm{po}}, c, d^*)$:**
1. Set $\delta = 1$ if $d^* \succ_T c$, and $\delta = 0$ if $c \succ_T d^*$.
2. For each $i \in \{1, \dots, n\}$, ensure $O_i$ is transitively closed (computing its transitive closure if given as an acyclic graph).
3. For each $b \in C \setminus \{d^*\}$:
   - For each $i \in \{1, \dots, n\}$, construct the canonical linear extension $L_i^* = L^*(O_i, c, d^*, b)$ of $O_i$ from Lemma 3 (using Lemma 2 to form $U_{O_i^0}(c)$ when $b \neq c$ and $d^* \not\succ_{O_i} b$, and topological sorting to realize $L_U$ and $L_W$ in Lemma 1).
   - Set $P^* = (L_1^*, \dots, L_n^*)$. Compute $D_{P^*}(d^*, b)$ and $D_{P^*}(c, a)$ for all $a \in C \setminus \{c\}$.
   - If $D_{P^*}(c, a) - D_{P^*}(d^*, b) \ge \delta$ for every $a \in C \setminus \{c\}$, return **YES**.
4. Return **NO**.

*(Shortcut for margin evaluation.)* One does not even need to construct $L_U$ and $L_W$ to decide YES/NO: for each $(b, i)$, if $b = c$ then $z_x(L_i^*) = \mathbf{1}[x \notin U_{O_i}(c)]$ and $D_{L_i^*}(d^*, c) = 1 - 2 z_{d^*}(L_i^*)$; if $b \neq c$ and $d^* \not\succ_{O_i} b$ then $z_a(L_i^*) = \mathbf{1}[a \notin U_{O_i^0}(c)]$ (computed directly by Lemma 2(2)) and $D_{L_i^*}(d^*, b) = -1$; if $b \neq c$ and $d^* \succ_{O_i} b$ then $z_a(L_i^*) = \mathbf{1}[a \notin U_{O_i}(c)]$ and $D_{L_i^*}(d^*, b) = +1$. When returning **YES**, running Lemma 1 explicitly outputs a certifying extension $P^*$ with $r(P^*) = c$.

**Theorem 1.** Let $C$ be a finite set of $m \ge 3$ alternatives with fixed linear tie-breaking order $\succ_T$, let $c \in C$, $d^* \in C \setminus \{c\}$, and let $C' \subseteq C \setminus \{c, d^*\}$ be nonempty. For every profile $P_{\mathrm{po}} = (O_1, \dots, O_n)$ of strict partial orders on $C$ satisfying $R_x = \emptyset$ for all $x \in C \setminus \{c, d^*\}$ (and in particular for every instance of $\mathrm{PW2}(d^*, C')$ for maximin):
1. Algorithm $\mathcal{A}$ returns **YES** if and only if $R_c \neq \emptyset$ (i.e., $c$ is a possible winner of $P_{\mathrm{po}}$ under maximin).
2. Algorithm $\mathcal{A}$ runs in $O(n m^3)$ time (and $O(n m^2)$ time after transitive closure if only the YES/NO answer is required).

Consequently, $\mathrm{PW2}(d^*, C')$ with partial orders for maximin is in $\mathrm{P}$, and is not $\mathrm{NP}$-hard (under polynomial-time many-one reductions) unless $\mathrm{P} = \mathrm{NP}$.

*Proof.* *(1) Correctness.* First observe that because $R_x = \emptyset$ for all $x \in C \setminus \{c, d^*\}$, every extension $P$ of $P_{\mathrm{po}}$ satisfies $r(P) \in \{c, d^*\}$. Since $r$ is resolute with tie-breaking order $\succ_T$, we have for every extension $P$ of $P_{\mathrm{po}}$:
$$r(P) = c \iff s_P(c) \ge s_P(d^*) + \delta.$$
Indeed, if $r(P) = c$ then $c$ beats $d^*$ (strictly if $d^* \succ_T c$, i.e., $\delta = 1$; weakly if $c \succ_T d^*$, i.e., $\delta = 0$), so $s_P(c) \ge s_P(d^*) + \delta$. Conversely, if $s_P(c) \ge s_P(d^*) + \delta$, then $d^*$ cannot win (if $\delta = 1$ then $s_P(d^*) < s_P(c)$; if $\delta = 0$ then $s_P(d^*) \le s_P(c)$ and $c \succ_T d^*$); since $r(P) \in \{c, d^*\}$, we must have $r(P) = c$.

- **($\Rightarrow$) Soundness:** Suppose Algorithm $\mathcal{A}$ returns **YES** on some $b \in C \setminus \{d^*\}$, with witness profile $P^* = (L_1^*, \dots, L_n^*)$. By Lemma 1 and Lemma 2(1), each $L_i^*$ is a valid linear extension of $O_i$, so $P^*$ extends $P_{\mathrm{po}}$. The acceptance condition gives, for every $a \in C \setminus \{c\}$,
  $$D_{P^*}(c, a) \ge D_{P^*}(d^*, b) + \delta \ge \min_{b' \in C \setminus \{d^*\}} D_{P^*}(d^*, b') + \delta = s_{P^*}(d^*) + \delta.$$
  Taking the minimum over $a \in C \setminus \{c\}$ yields $s_{P^*}(c) \ge s_{P^*}(d^*) + \delta$. Hence $r(P^*) = c$, so $\mathrm{WMG}(P^*) \in R_c \neq \emptyset$.

- **($\Leftarrow$) Completeness:** Suppose $R_c \neq \emptyset$, so there exists an extension $P = (L_1, \dots, L_n)$ of $P_{\mathrm{po}}$ with $r(P) = c$. Then $s_P(c) \ge s_P(d^*) + \delta$. Since $C \setminus \{d^*\}$ is finite and nonempty, choose $b^* \in C \setminus \{d^*\}$ achieving $D_P(d^*, b^*) = s_P(d^*)$. For every $a \in C \setminus \{c\}$,
  $$D_P(c, a) - D_P(d^*, b^*) \ge s_P(c) - s_P(d^*) \ge \delta.$$
  Consider the iteration of Step 3 with $b = b^*$, which constructs $P^* = (L_1^*, \dots, L_n^*)$. By Lemma 3, for every $i \in \{1, \dots, n\}$ and every $a \in C \setminus \{c\}$,
  $$D_{L_i^*}(c, a) - D_{L_i^*}(d^*, b^*) \ge D_{L_i}(c, a) - D_{L_i}(d^*, b^*).$$
  Summing over $i = 1, \dots, n$ yields
  $$D_{P^*}(c, a) - D_{P^*}(d^*, b^*) \ge D_P(c, a) - D_P(d^*, b^*) \ge \delta$$
  for every $a \in C \setminus \{c\}$. Therefore Algorithm $\mathcal{A}$ accepts at iteration $b = b^*$ (if it has not already accepted at an earlier iteration).

*(2) Running time.* Step 2 computes the transitive closure of each of the $n$ strict partial orders on $m$ vertices (e.g., via BFS/DFS from each vertex), taking $O(n m^3)$ time. In Step 3, there are $m - 1$ choices of $b$. For each $(b, i)$, computing $U_{O_i}(c)$ (and $U_{O_i^0}(c)$ via Lemma 2(2)) takes $O(m)$ time, and updating the $m - 1$ margin differences $D_{L_i^*}(c, a) - D_{L_i^*}(d^*, b)$ takes $O(m)$ time, giving $O(n m^2)$ total decision time after preprocessing (and $O(n m^3)$ if the witness linear orders $L_i^*$ are explicitly constructed by topological sorting in $O(m^2)$ time per vote for the winning $b$ — in fact, even constructing the witness only once after finding the accepting $b$ keeps the total post-preprocessing time at $O(n m^2)$). Every integer margin lies in $[-n, n]$, so all arithmetic uses $O(\log(n + 2))$-bit integers. Thus the total time is polynomial in the input size (even in the bit-complexity model). $\square$

---

## 4. Non-Vacuity of $\mathrm{PW2}(d^*, C')$ and Variants

To confirm that $\mathrm{PW2}(d^*, C')$ for maximin is genuinely non-trivial (admitting both YES-instances with $R_c \neq \emptyset$ and $R_{d^*} \neq \emptyset$, and NO-instances with $R_c = \emptyset$ and $R_{d^*} \neq \emptyset$), let $C = \{d^*, c, u, z\}$ ($m = 4$) and $C' = \{u\}$. Recall the standard McGarvey pair gadget: for distinct $x, y \in C$ and remaining alternatives $r_1, r_2$, appending the two linear orders $[x \succ y \succ r_1 \succ r_2]$ and $[r_2 \succ r_1 \succ x \succ y]$ increases $D(x, y)$ by $2$ (decreases $D(y, x)$ by $2$) and leaves all other pairwise margins unchanged.

- **Example A ($d^* \succ_T c \succ_T u \succ_T z$, YES-instance with $R_c \neq \emptyset, R_{d^*} \neq \emptyset$):** Let $O_1 = \{(d^*, u), (d^*, z), (c, u), (c, z), (u, z)\}$ (only the pair $(c, d^*)$ is undetermined), and let $P_2$ consist of $26$ linear votes formed from McGarvey pair gadgets: $4$ copies for $(c, z)$, $4$ for $(d^*, z)$, $4$ for $(z, u)$, and $1$ for $(u, d^*)$. Thus $n = 27$.
  In any extension $P$ of $(O_1, P_2)$, we have $D_P(c, u) = 1$, $D_P(d^*, u) = -1$, $D_P(c, z) = D_P(d^*, z) = 9$, $D_P(u, z) = -7$, and $D_P(c, d^*) \in \{+1, -1\}$.
  - If $O_1$ extends to $c \succ d^*$: $s_P(c) = 1$, $s_P(d^*) = -1$, $s_P(u) = -7$, $s_P(z) = -9$, so $r(P) = c$. Adding $G_{\{u\}}$ lowers $D(c, u)$ from $1$ to $-1$ (and raises $D(u, c)$ from $-1$ to $1$, while $D(u, z) = -7$ still dominates $s'(u) = -7$), giving $s'(c) = -1 = s'(d^*)$, so $r(G + G_{\{u\}}) = d^*$ by $d^* \succ_T c$.
  - If $O_1$ extends to $d^* \succ c$: $s_P(c) = -1$, $s_P(d^*) = -1$, $s_P(u) = -7$, $s_P(z) = -9$, so $r(P) = d^*$ by $d^* \succ_T c$. Adding $G_{\{u\}}$ leaves $s'(c) = -1 = s'(d^*)$, $s'(u) = -7$, $s'(z) = -9$, so $r(G + G_{\{u\}}) = d^*$.
  Hence all three conditions of $\mathrm{PW2}(d^*, \{u\})$ hold, with $R_c \neq \emptyset$ and $R_{d^*} \neq \emptyset$. Replacing $O_1$ by the linear order $[d^* \succ c \succ u \succ z]$ yields a NO-instance in $\mathrm{PW2}(d^*, \{u\})$ ($R_c = \emptyset$, $R_{d^*} \neq \emptyset$).

- **Example B ($c \succ_T d^* \succ_T u \succ_T z$, YES-instance with $R_c \neq \emptyset, R_{d^*} \neq \emptyset$):** Same $O_1$, plus one fixed linear vote $[d^* \succ c \succ u \succ z]$ and McGarvey pairs: $3$ for $(c, z)$, $3$ for $(d^*, z)$, $5$ for $(z, u)$, $1$ for $(u, c)$, $1$ for $(u, d^*)$ ($n = 28$). Then $D_P(c, u) = D_P(d^*, u) = 0$, $D_P(c, z) = D_P(d^*, z) = 8$, $D_P(u, z) = -8$, and $D_P(c, d^*) \in \{0, -2\}$.
  - If $c \succ d^*$ in $O_1$: $s_P(c) = s_P(d^*) = 0$, so $r(P) = c$ (by $c \succ_T d^*$); adding $G_{\{u\}}$ gives $D'(c, u) = -2$, so $s'(c) = -2 < 0 = s'(d^*)$ and $r(G + G_{\{u\}}) = d^*$.
  - If $d^* \succ c$ in $O_1$: $s_P(c) = -2 < 0 = s_P(d^*)$, so $r(P) = d^*$ and $r(G + G_{\{u\}}) = d^*$.
  Again all three conditions of $\mathrm{PW2}(d^*, \{u\})$ hold, with $R_c \neq \emptyset$ and $R_{d^*} \neq \emptyset$.

- **Irresolute variants:** For the unique-winner variant ($c$ is the unique candidate attaining $\max_x s_P(x)$) assuming no $x \notin \{c, d^*\}$ can ever be a winner or co-winner, $c$ uniquely wins iff $s_P(c) > s_P(d^*)$, which is Theorem 1 with $\delta = 1$. For the co-winner variant ($c$ attains $\max_x s_P(x)$) assuming no $x \notin \{c, d^*\}$ can ever be a co-winner, $c$ is a co-winner iff $s_P(c) \ge s_P(d^*)$, which is Theorem 1 with $\delta = 0$. Similarly, defining maximin score by raw pairwise wins $N_P(x, y) = |\{i : x \succ_{L_i} y\}|$ instead of $D_P(x, y) = 2 N_P(x, y) - n$ gives the identical comparison since $D_P(c, a) - D_P(d^*, b) = 2(N_P(c, a) - N_P(d^*, b))$.
- **Arbitrary tie-breaking / arbitrary $C'$:** Neither the algorithm nor the proof depends on $C'$ (only that $C'$ is nonempty so $m \ge 3$) or on where $c$ and $d^*$ sit in $\succ_T$ (only the relative bit $\delta \in \{0, 1\}$).

---

## 5. Computational Verification Summary

`verify.py` (strict pure-integer Python; `imports == {'ast', 'sys'}`, zero floats, zero division, zero modulo, zero bitwise operators, only `Add`/`Sub`/`Mult` in `ast.BinOp`/`ast.AugAssign`, verified by an internal AST audit) checks:
1. **Exhaustive Lemma 2 & Lemma 3 verification on $m = 3$** (all $19$ labeled strict partial orders on $3$ elements, all ordered pairs $(c, d^*)$ with $c \neq d^*$, all $b \in C \setminus \{d^*\}$, and all linear extensions $L$ of $O$).
2. **Exhaustive Lemma 2 & Lemma 3 verification on $m = 4$** (all $219$ labeled strict partial orders on $4$ elements, all $12$ ordered pairs $(c, d^*)$, all $3$ choices of $b \in C \setminus \{d^*\}$ — checking both $b = c$ and $b \neq c$, checking $O^0 = \mathrm{tc}(O \cup \{(b, d^*)\})$, checking $U_{O^0}(c)$, checking $L^*$ is a valid linear extension of $O$ and of $O^0$ when applicable, and checking inequality (1) for every linear extension $L$ of $O$ and every $a \in C \setminus \{c\}$).
3. **Theorem 1 vs. brute-force profile enumeration** on $2$-vote and $3$-vote partial-order profiles on $m = 4$ (covering both $\delta = 0$ and $\delta = 1$, including coupled multi-vote instances where $d^* \succ_O c$ and $a \succ_O b$ force transitive cascades and both YES and NO outcomes).
4. **Full $\mathrm{PW2}(d^*, C')$ condition (1)–(3) verification** on Examples A, A', B, B', and a multi-partial-vote $n_{\mathrm{partial}} = 3$ instance (checking every extension $P$ of $P_{\mathrm{po}}$, both $r(P)$ and $r(\mathrm{WMG}(P) + G_{C'})$, and agreement with Algorithm $\mathcal{A}$).
