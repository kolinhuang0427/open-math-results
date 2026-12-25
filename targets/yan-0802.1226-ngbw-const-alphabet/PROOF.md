# Constant- and Binary-Alphabet $2^{\Omega(n \log(nk))}$ Lower Bounds for NGBW Complementation

**Resolves:** Conjecture in Qiqi Yan, *"Lower Bounds for Complementation of $\omega$-Automata Via the Full Automata Technique"*, *Logical Methods in Computer Science* **4**(1:5):1–20 (2008; published Mar. 19, 2008; `doi:10.2168/LMCS-4(1:5)2008`, [`lmcs.episciences.org/992/pdf`](https://lmcs.episciences.org/992/pdf), byte-identical to `arXiv:0802.1226v3`, `CC-BY-ND 2.0` p. 20), §5.4, Remark 5.12 (VoR p. 17):

> For the above lower bound, by Remark 5.7, the alphabet involved in the proof is of a size polynomial in $n$. It seems difficult to fix a constant alphabet, but we conjecture this to be possible if we aim at a weaker bound like $2^{\Omega(n\log nk)}$.

We prove the conjecture affirmatively — first over an explicit **$7$-letter alphabet** $\Gamma_7$ with $N = 3m+1$ states, and then over the **binary alphabet** $\Gamma_2 = \{0,1\}$ with $N_{\mathrm{bin}} = 21m+7$ states — for NGBW complementation ($C_{\mathrm{NGBW}}$), NSW complementation ($C_{\mathrm{NSW}}$), and NGBW-to-DRW determinization ($D_{\mathrm{NGBW}\to\mathrm{DRW}}$).

---

## 1. The $7$-Letter Automaton $\mathcal{B}^{(7)}_{m,k}$

Fix any integers $m \ge 2$ and $2 \le k \le \binom{m}{\lfloor m/2 \rfloor}$.

- **State set ($N = 3m+1$ states):**
  $$S = A \cup B \cup C \cup \{d, e\},$$
  where $A = \{a_0, \dots, a_{m-1}\}$, $B = \{b_0, \dots, b_{m-1}\}$, $C = \{c_1, \dots, c_{m-1}\}$, and $d, e$ are two distinct auxiliary states.
  *(Intuitively, $B$ holds the active simulation states, $C$ parks inactive states safely out of the way of rotations, $A$ hosts all acceptance sets so that moving inside $B, C, \{d,e\}$ never visits any acceptance set, and $d, e$ act as single-state staging buffers.)*
- **Initial states:** $I = B$.
- **Acceptance condition $\mathcal{F} = \{F_1, \dots, F_k\}$:**
  Choose a family of $k$ distinct subsets $F_1, \dots, F_k \subseteq A$ such that:
  1. $|F_i| = \lfloor m/2 \rfloor$ for every $i \in \{1, \dots, k\}$ (hence $\mathcal{F}$ is minimal: no $F_i \subseteq F_j$ for $i \neq j$, and every $F_i \neq \emptyset$ since $m \ge 2$);
  2. For every $a_j \in A$, the number of indices $i \in \{1, \dots, k\}$ with $a_j \notin F_i$ is at least $\lfloor k/2 \rfloor$.

  *Existence* (same balancing proof as VoR §5.1, Definition 5.1, p. 13): start with any $k$ distinct $\lfloor m/2 \rfloor$-subsets of $A$, and let $\chi(a_j) = |\{i : a_j \in F_i\}|$. If $\chi(a_u) - \chi(a_v) > 1$ for some $u, v$, then since $|\{i : a_u \in F_i, a_v \notin F_i\}| > |\{i : a_v \in F_i, a_u \notin F_i\}|$, there is some $F_i$ with $a_u \in F_i$, $a_v \notin F_i$, and $(F_i \setminus \{a_u\}) \cup \{a_v\} \notin \mathcal{F}$ (otherwise swapping $a_u \leftrightarrow a_v$ would injectively map $\{i : a_u \in F_i, a_v \notin F_i\}$ into $\{i : a_v \in F_i, a_u \notin F_i\}$, contradiction). Replacing $F_i$ by $(F_i \setminus \{a_u\}) \cup \{a_v\}$ preserves (1) and strictly decreases $\sum_j \chi(a_j)^2$. Repeating terminates with $|\chi(a_u) - \chi(a_v)| \le 1$ for all $u, v$. Since $\sum_j \chi(a_j) = k \lfloor m/2 \rfloor \le km/2$, every $\chi(a_j) \le \lceil k/2 \rceil$, so $k - \chi(a_j) \ge \lfloor k/2 \rfloor$.

- **Alphabet ($|\Gamma_7| = 7$):**
  $$\Gamma_7 = \{\mathtt{rot\_b},\ \mathtt{park\_0},\ \mathtt{unpark\_de},\ \mathtt{unpark\_all},\ \mathtt{tap\_a},\ \mathtt{tap\_b},\ \mathtt{fork\_b0}\}.$$

- **Transitions $\Delta$ (all indices taken modulo $m$):**
  1. $\mathtt{rot\_b}$: $b_i \mapsto b_{i+1}$ for all $i \in \{0, \dots, m-1\}$; identity on $A \cup C \cup \{d, e\}$.
  2. $\mathtt{park\_0}$: $b_0 \mapsto d$; $b_i \mapsto c_i$ for all $i \in \{1, \dots, m-1\}$; **no outgoing transitions** from $A \cup C \cup \{d, e\}$.
  3. $\mathtt{unpark\_de}$: $d \mapsto b_0$; $e \mapsto b_0$; identity on $A \cup B \cup C$.
  4. $\mathtt{unpark\_all}$: $c_i \mapsto b_i$ for all $i \in \{1, \dots, m-1\}$; identity on $A \cup B \cup \{d, e\}$.
  5. $\mathtt{tap\_a}$: $b_i \mapsto a_i$ for all $i \in \{0, \dots, m-1\}$; identity on $A \cup C \cup \{d, e\}$.
  6. $\mathtt{tap\_b}$: $a_i \mapsto b_i$ for all $i \in \{0, \dots, m-1\}$; identity on $B \cup C \cup \{d, e\}$.
  7. $\mathtt{fork\_b0}$: $b_0 \mapsto \{b_0, e\}$; identity on $A \cup (B \setminus \{b_0\}) \cup C \cup \{d, e\}$.

  *(Notice $\mathtt{fork\_b0}$ is the sole nondeterministic letter; every other letter is a partial function.)*

---

## 2. Constant-Alphabet Gadgets

For a finite word $w \in \Gamma_7^*$, write $q \xrightarrow{w}_{\mathcal{G}, !H} q'$ (resp. without subscript/negation) for the existence of a finite run from $q$ to $q'$ over $w$ that visits every set in $\mathcal{G}$ and avoids $H$.

### Lemma 1 (Point Visit Gadget)
For every $p, s \in \{0, \dots, m-1\}$, define
$$\mathrm{visit}(p, s) = \mathtt{rot\_b}^{(m-p) \bmod m}\ \mathtt{park\_0}\ \mathtt{unpark\_de}\ \mathtt{rot\_b}^{s}\ \mathtt{tap\_a}\ \mathtt{tap\_b}\ \mathtt{rot\_b}^{(m-s) \bmod m}\ \mathtt{unpark\_all}\ \mathtt{rot\_b}^{p}.$$
Then:
- From any state outside $B$, there is **no** finite run over $\mathrm{visit}(p, s)$.
- From $b_p$, there is a **unique** finite run over $\mathrm{visit}(p, s)$; it ends at $b_p$, and the set of states in $A$ that it visits is **exactly $\{a_s\}$**.
- From $b_x$ ($x \neq p$), there is a **unique** finite run over $\mathrm{visit}(p, s)$; it ends at $b_x$, and it visits **no** state in $A$.

*Proof.* Every letter is deterministic on the reachable states. First, $\mathtt{rot\_b}^{(m-p)\bmod m}$ preserves $S \setminus B$ setwise and sends $b_x \mapsto b_{x-p}$. Next, $\mathtt{park\_0}$ kills every state in $S \setminus B$, sends $b_0$ (coming from $b_p$) to $d$, and sends $b_{x-p}$ ($x \neq p$, so $x-p \not\equiv 0 \pmod m$) to $c_{x-p}$. Then $\mathtt{unpark\_de}$ moves $d \mapsto b_0$ while fixing every $c_{x-p}$. The next factor $\mathtt{rot\_b}^{s}\ \mathtt{tap\_a}\ \mathtt{tap\_b}\ \mathtt{rot\_b}^{(m-s)\bmod m}$ fixes every $c_{x-p}$ (visiting no state of $A$), while taking $b_0 \to b_s \to a_s \to b_s \to b_0$ (visiting exactly $\{a_s\}$ in $A$). Finally, $\mathtt{unpark\_all}$ fixes $b_0$ and moves $c_{x-p} \mapsto b_{x-p}$, and $\mathtt{rot\_b}^{p}$ maps $b_y \mapsto b_{y+p}$, returning $p$ to $b_p$ and every $x \neq p$ to $b_x$. $\square$

### Lemma 2 (Optional Decrement Gadget)
For every $p, q, s \in \{0, \dots, m-1\}$ with $q \neq p$, define
$$\mathrm{step}(p, q, s) = \mathtt{rot\_b}^{(m-p)\bmod m}\ \mathtt{park\_0}\ \mathtt{unpark\_de}\ \mathtt{fork\_b0}\ \mathtt{rot\_b}^{s}\ \mathtt{tap\_a}\ \mathtt{tap\_b}\ \mathtt{rot\_b}^{(q-p-s)\bmod m}\ \mathtt{unpark\_de}\ \mathtt{unpark\_all}\ \mathtt{rot\_b}^{p}.$$
Then:
- From any state outside $B$, there is **no** finite run over $\mathrm{step}(p, q, s)$.
- From $b_p$, there are **exactly two** finite runs over $\mathrm{step}(p, q, s)$:
  1. one ending at $b_p$, visiting **no** state in $A$;
  2. one ending at $b_q$, visiting **exactly $\{a_s\}$** in $A$.
- From $b_x$ ($x \neq p$), there is a **unique** finite run over $\mathrm{step}(p, q, s)$; it ends at $b_x$, and it visits **no** state in $A$.

*Proof.* Just before $\mathtt{fork\_b0}$, every state outside $B$ has died at $\mathtt{park\_0}$, $b_p$ is at $b_0$, and every $b_x$ ($x \neq p$) is at $c_{x-p}$ (no state in $A$ has been visited). From $c_{x-p}$, every subsequent letter before $\mathtt{unpark\_all}$ is the identity (never visiting $A$), then $\mathtt{unpark\_all}$ maps $c_{x-p} \mapsto b_{x-p}$ and $\mathtt{rot\_b}^{p}$ maps $b_{x-p} \mapsto b_x$. From $b_0$, $\mathtt{fork\_b0}$ branches into two deterministic paths:
- *Branch 1 ($b_0 \mapsto e$):* $\mathtt{rot\_b}^{s}$, $\mathtt{tap\_a}$, $\mathtt{tap\_b}$, and $\mathtt{rot\_b}^{(q-p-s)\bmod m}$ all fix $e$ (never visiting $A$); $\mathtt{unpark\_de}$ sends $e \mapsto b_0$; $\mathtt{unpark\_all}$ fixes $b_0$; $\mathtt{rot\_b}^{p}$ sends $b_0 \mapsto b_p$.
- *Branch 2 ($b_0 \mapsto b_0$):* $\mathtt{rot\_b}^{s}$ sends $b_0 \mapsto b_s$; $\mathtt{tap\_a}\ \mathtt{tap\_b}$ sends $b_s \to a_s \to b_s$ (visiting exactly $\{a_s\}$ in $A$); $\mathtt{rot\_b}^{(q-p-s)\bmod m}$ sends $b_s \mapsto b_{q-p}$; $\mathtt{unpark\_de}$ and $\mathtt{unpark\_all}$ fix $b_{q-p}$; $\mathtt{rot\_b}^{p}$ sends $b_{q-p} \mapsto b_q$. $\square$

---

## 3. Conflict Set of Size $\ge m! \lfloor k/2 \rfloor^m$

Following Yan (VoR §5.3, Definition 5.5, p. 14), define a **PGCL-ranking** for $\mathcal{B}^{(7)}_{m,k}$ to be a pair $\langle f, g \rangle$ where:
- $f : \{0, \dots, m-1\} \to \{0, \dots, m-1\}$ is a bijection,
- $g : \{0, \dots, m-1\} \to \{1, \dots, k\}$ satisfies $a_p \notin F_{g(p)}$ for all $p \in \{0, \dots, m-1\}$.

By property (2) of $\mathcal{F}$, for each $p$ there are at least $\lfloor k/2 \rfloor$ choices for $g(p)$, so the number of PGCL-rankings is at least
$$|W| \ge m! \cdot \lfloor k/2 \rfloor^m.$$

For each $i \in \{1, \dots, k\}$ and $p \in \{0, \dots, m-1\}$ with $i \neq g(p)$, since $\mathcal{F}$ is minimal ($F_i \not\subseteq F_{g(p)}$), choose an index $c(i, p) \in \{0, \dots, m-1\}$ such that $a_{c(i,p)} \in F_i \setminus F_{g(p)}$. Also, since $|F_{g(p)}| = \lfloor m/2 \rfloor \ge 1$, choose an index $t(p) \in \{0, \dots, m-1\}$ such that $a_{t(p)} \in F_{g(p)}$.

For each PGCL-ranking $\langle f, g \rangle$:
- For $r = 0, \dots, m-1$ with $p = f^{-1}(r)$, define
  $$u_r = \prod_{\substack{1 \le i \le k \\ i \neq g(p)}} \mathrm{visit}\big(p,\ c(i, p)\big)$$
  (note this product is nonempty since $k \ge 2$). By Lemma 1, over $u_r$, every state outside $B$ dies; from $b_p$ there is a unique run ending at $b_p$ visiting $\mathcal{F} \setminus \{F_{g(p)}\}$ and avoiding $F_{g(p)}$; and from $b_x$ ($x \neq p$) there is a unique run ending at $b_x$ visiting no state in $A$ (hence no set in $\mathcal{F}$).
- For $r = 1, \dots, m-1$ with $p = f^{-1}(r)$ and $q = f^{-1}(r-1)$ (so $q \neq p$), define
  $$v_r = \mathrm{step}\big(p,\ q,\ t(p)\big).$$
  By Lemma 2, over $v_r$, every state outside $B$ dies; from $b_p$ there are exactly two runs — one to $b_p$ visiting no $F_j$, and one to $b_q$ visiting $F_{g(p)}$ (since $a_{t(p)} \in F_{g(p)}$); and from $b_x$ ($x \neq p$) there is a unique run to $b_x$ visiting no $F_j$.
- Define
  $$\mathrm{seg}_{f, g} = u_{m-1}\, v_{m-1}\, u_{m-2}\, v_{m-2}\, \cdots\, v_1\, u_0 \in \Gamma_7^+.$$

### Lemma 3 (Properties of $\mathrm{seg}_{f, g}$)
For every $x, y \in \{0, \dots, m-1\}$:
1. If $x = y$, there is a unique finite run $b_x \xrightarrow{\mathrm{seg}_{f,g}} b_x$, and it satisfies $b_x \xrightarrow{\mathrm{seg}_{f,g}}_{\mathcal{F} \setminus \{F_{g(x)}\},\, !F_{g(x)}} b_x$.
2. If $f(x) > f(y)$, there is a unique finite run $b_x \xrightarrow{\mathrm{seg}_{f,g}} b_y$, and it satisfies $b_x \xrightarrow{\mathrm{seg}_{f,g}}_{\mathcal{F}} b_y$.
3. If $f(x) < f(y)$, there is no finite run from $b_x$ to $b_y$ over $\mathrm{seg}_{f,g}$.
4. No finite run over $\mathrm{seg}_{f,g}$ starts outside $B$ or ends outside $B$.

*Proof.* Every factor $u_r$ and $v_r$ maps only $B \to B$, proving (4). Every transition inside $u_r$ preserves the state, and every transition inside $v_r$ either preserves the state or decreases $f$-rank by exactly $1$ (from $r$ to $r-1$ at the unique step $v_r$). Thus $f$-rank is nonincreasing, giving (3). Moreover, to pass from $b_x$ ($f(x)=r_1$) to $b_y$ ($f(y)=r_2 \le r_1$), the run must stay at $b_x$ through $u_{m-1} \cdots v_{r_1+1}$, pass through $u_{r_1}$ (visiting $\mathcal{F} \setminus \{F_{g(x)}\}$ and avoiding $F_{g(x)}$), and then:
- if $r_1 = r_2$ ($x = y$), stay at $b_x$ through $v_{r_1} \cdots u_0$ (visiting no $F_j$), proving (1);
- if $r_1 > r_2$, take the decrement branch at $v_{r_1}$ (visiting $F_{g(x)}$!) and at each $v_{r_1-1}, \dots, v_{r_2+1}$, then stay at $b_y$ through $u_{r_2} \cdots u_0$; together $u_{r_1}$ and $v_{r_1}$ visit all of $\mathcal{F}$, proving (2). $\square$

### Lemma 4 ($W$ Is a Conflict Set)
Set $W = \{\mathrm{seg}_{f,g} : \langle f, g \rangle \text{ is a PGCL-ranking}\}$.
1. **GC-segments:** For every $w = \mathrm{seg}_{f,g} \in W$ (length $\ell$), $w^\omega \notin \mathcal{L}(\mathcal{B}^{(7)}_{m,k})$. Indeed, by Lemma 3(4), any run $\rho$ on $w^\omega$ satisfies $\rho(t\ell) = b_{x_t} \in B$ for all $t \ge 0$. By Lemma 3(3), $f(x_0) \ge f(x_1) \ge \cdots$, so $x_t = x$ is eventually constant for all $t \ge t_0$. By Lemma 3(1), no state in $F_{g(x)}$ is visited after step $t_0 \ell$, so $\mathrm{Inf}(\rho) \cap F_{g(x)} = \emptyset$.
2. **Pairwise conflict:** Let $w_1 = \mathrm{seg}_{f_1, g_1}$ and $w_2 = \mathrm{seg}_{f_2, g_2}$ be distinct ($\langle f_1, g_1 \rangle \neq \langle f_2, g_2 \rangle$, because property (1)–(3) uniquely recovers both $f$ and $g$ from the transition/visit relation of $\mathrm{seg}_{f,g}$ — so the map $\langle f, g \rangle \mapsto \mathrm{seg}_{f,g}$ is injective!). For any $k_0, k_1, k_2 > 0$, consider $\alpha = w_1^{k_0}(w_1^{k_1} w_2^{k_2})^\omega$:
   - *Case I ($f_1 \neq f_2$):* Pick $x, y \in \{0, \dots, m-1\}$ with $f_1(x) > f_1(y)$ and $f_2(y) > f_2(x)$. (Such a pair exists because $f_1, f_2$ are distinct bijections: let $x$ minimize $f_2(z)$ among those with $f_1(z) \neq f_2(z)$, or note two distinct total orders on a finite set must disagree on some pair.) By Lemma 3(1)–(2), $b_x \xrightarrow{w_1^{k_0}} b_x$, $b_x \xrightarrow{w_1^{k_1}}_{\mathcal{F}} b_y$, and $b_y \xrightarrow{w_2^{k_2}}_{\mathcal{F}} b_x$, giving an accepting run on $\alpha$.
   - *Case II ($f_1 = f_2$, $g_1 \neq g_2$):* Pick $x$ with $g_1(x) \neq g_2(x)$. By Lemma 3(1), $b_x \xrightarrow{w_1^{k_0}} b_x$, $b_x \xrightarrow{w_1^{k_1}}_{\mathcal{F} \setminus \{F_{g_1(x)}\}} b_x$, and $b_x \xrightarrow{w_2^{k_2}}_{\mathcal{F} \setminus \{F_{g_2(x)}\}} b_x$. Since $F_{g_1(x)} \in \mathcal{F} \setminus \{F_{g_2(x)}\}$, each block $w_1^{k_1} w_2^{k_2}$ visits all of $\mathcal{F}$, giving an accepting run on $\alpha$. $\square$

*(Remark: injectivity of $\langle f, g \rangle \mapsto \mathrm{seg}_{f,g}$ follows directly from Lemma 3(1)–(3): $f(x) > f(y) \iff b_x \xrightarrow{\mathrm{seg}_{f,g}} b_y$, and $g(x)$ is the unique index $i$ such that the unique run $b_x \xrightarrow{\mathrm{seg}_{f,g}} b_x$ avoids $F_i$. Thus $|W|$ equals the exact number of PGCL-rankings, $\ge m! \lfloor k/2 \rfloor^m$.)*

---

## 4. Main Theorems (Constant Alphabet $|\Gamma_7| = 7$ and Binary Alphabet $|\Gamma_2| = 2$)

Notice that Lemma 5.3 and Corollary 5.4 (VoR §5.2, p. 14) hold verbatim for **any** finite alphabet $\Sigma$: any NGBW or NSW complementing $\mathcal{B}$ has at least $|W|$ states. Also, for any NGBW $\mathcal{B} = (\Sigma, S, I, \Delta, \{F_1, \dots, F_k\})$, replacing the acceptance condition with the $k$ Streett pairs $\{\langle F_1, S \rangle, \dots, \langle F_k, S \rangle\}$ yields an equivalent NSW with the exact same state set $S$, alphabet $\Sigma$, and index $k$ (since $\mathrm{Inf}(\rho) \cap S \neq \emptyset$ holds for every infinite run $\rho$, requiring $\mathrm{Inf}(\rho) \cap F_i \neq \emptyset$ for all $i$); and by Fact 2.1(2) (VoR §2, p. 4), any complete DRW accepting $\mathcal{L}(\mathcal{B})$ with $r$ states yields a DSW (hence NSW) complementing $\mathcal{B}$ with $r$ states by dualizing each Rabin pair $\langle G_i, B_i \rangle$ to the Streett pair $\langle B_i, G_i \rangle$ (so $r \ge |W|$; and even an incomplete DRW requires at most one extra rejecting sink state to complete before dualizing, giving $r \ge |W| - 1$, which leaves the asymptotic bound unchanged). Therefore, for any NGBW $\mathcal{B}$ with conflict set $W$,
$$C_{\mathrm{NGBW}}(\mathcal{B}),\ C_{\mathrm{NSW}}(\mathcal{B}),\ D_{\mathrm{NGBW} \to \mathrm{DRW}}(\mathcal{B}) \;\ge\; |W|.$$

### Theorem 1 ($7$-Letter Alphabet)
For all $m \ge 2$ and $2 \le k \le \binom{m}{\lfloor m/2 \rfloor}$, the $7$-letter NGBW $\mathcal{B}^{(7)}_{m,k}$ has $N = 3m+1$ states, minimal acceptance index $k$, and satisfies
$$C_{\mathrm{NGBW}}(\mathcal{B}^{(7)}_{m,k}),\ C_{\mathrm{NSW}}(\mathcal{B}^{(7)}_{m,k}),\ D_{\mathrm{NGBW} \to \mathrm{DRW}}(\mathcal{B}^{(7)}_{m,k}) \;\ge\; m!\, \lfloor k/2 \rfloor^m.$$
In particular, since $m! \ge (m/e)^m$ and $\lfloor k/2 \rfloor \ge k/3$ for all $k \ge 2$, we have
$$m!\, \lfloor k/2 \rfloor^m \;\ge\; \left(\frac{mk}{3e}\right)^m.$$
For all $N \ge 17$ (setting $m = \lfloor (N-1)/3 \rfloor \ge 5$, so $m \ge N/4$ and $\frac{mk}{3e} \ge \frac{10}{3e} > 1.226$), we obtain the explicit bound
$$m!\, \lfloor k/2 \rfloor^m \;=\; 2^{\Omega(N \log(Nk))}.$$

### Theorem 2 (Binary Alphabet $\Gamma_2 = \{0,1\}$)
Define an injective prefix-free $3$-bit encoding $\phi : \Gamma_7 \to \{0,1\}^3$ by mapping the $7$ letters to `{000, 001, 010, 011, 100, 101, 110}` (leaving `111` unused), and extend $\phi$ to a homomorphism $\Gamma_7^* \to \{0,1\}^*$ and $\Gamma_7^\omega \to \{0,1\}^\omega$.

Construct the binary NGBW $\mathcal{B}^{(2)}_{m,k} = (\{0,1\}, S_{\mathrm{bin}}, B, \Delta_{\mathrm{bin}}, \mathcal{F})$ from $\mathcal{B}^{(7)}_{m,k}$ by replacing each state $q \in S$ with a rooted depth-$3$ binary trie of $7$ states:
$$q,\quad q_0,\ q_1,\quad q_{00},\ q_{01},\ q_{10},\ q_{11}$$
(so $N_{\mathrm{bin}} = |S_{\mathrm{bin}}| = 7|S| = 21m+7$). Add deterministic transitions $q \xrightarrow{0} q_0$, $q \xrightarrow{1} q_1$, $q_0 \xrightarrow{0} q_{00}$, $q_0 \xrightarrow{1} q_{01}$, $q_1 \xrightarrow{0} q_{10}$, $q_1 \xrightarrow{1} q_{11}$; and for each $\gamma \in \Gamma_7$ with $\phi(\gamma) = b_1 b_2 b_3$, add transitions $q_{b_1 b_2} \xrightarrow{b_3} q'$ for every $(q, \gamma, q') \in \Delta$ (with no transition on `111`). Keep initial set $I = B \subseteq S \subseteq S_{\mathrm{bin}}$ and acceptance sets $\mathcal{F} = \{F_1, \dots, F_k\}$ unchanged (no internal trie node belongs to any $F_i$).

Then for every $w \in \Gamma_7^*$, every $q, q' \in S_{\mathrm{bin}}$, and every $3$-bit boundary:
- any finite run of $\mathcal{B}^{(2)}_{m,k}$ over $\phi(w)$ starting in $S$ stays in $S$ at every $3$-bit boundary, and the runs $q \xrightarrow{\phi(w)} q'$ ($q, q' \in S$) correspond bijectively to the runs $q \xrightarrow{w} q'$ in $\mathcal{B}^{(7)}_{m,k}$ while visiting the exact same subset of $A$ (hence the exact same $F_i$'s);
- any infinite run starting in $I = B \subseteq S$ over $\phi(w)^\omega$ or $\phi(w_1)^{k_0}(\phi(w_1)^{k_1}\phi(w_2)^{k_2})^\omega$ is in exact run-to-run bijection with the corresponding run of $\mathcal{B}^{(7)}_{m,k}$.

Therefore $\phi(W) = \{\phi(\mathrm{seg}_{f,g}) : \langle f, g \rangle \text{ PGCL-ranking}\}$ is a conflict set of size $|\phi(W)| = |W| \ge m!\, \lfloor k/2 \rfloor^m$ for the binary NGBW $\mathcal{B}^{(2)}_{m,k}$ (and its corresponding binary NSW). Since $m = (N_{\mathrm{bin}} - 7)/21 \ge N_{\mathrm{bin}}/28$ for $N_{\mathrm{bin}} \ge 119$ ($m \ge 5$), we get
$$C_{\mathrm{NGBW}}(\mathcal{B}^{(2)}_{m,k}),\ C_{\mathrm{NSW}}(\mathcal{B}^{(2)}_{m,k}),\ D_{\mathrm{NGBW} \to \mathrm{DRW}}(\mathcal{B}^{(2)}_{m,k}) \;\ge\; m!\, \lfloor k/2 \rfloor^m \;=\; 2^{\Omega(N_{\mathrm{bin}} \log(N_{\mathrm{bin}} k))}.$$

*Concrete asymptotic verification:* Let $N \in \{N_7, N_{\mathrm{bin}}\}$ with $m \ge \alpha N$ ($\alpha = 1/4$ for $|\Gamma_7|$ when $N \ge 17$, $\alpha = 1/28$ for $|\Gamma_2|$ when $N \ge 119$). For all $m \ge 9$ and $k \ge 2$ (i.e., $N_7 \ge 28$ and $N_{\mathrm{bin}} \ge 196$), we have $m! \ge (m/3)^m$ (for all $m \ge 6$), $\lfloor k/2 \rfloor \ge k/3$ (for all $k \ge 2$), and $9^5 = 59049 < 104976 = 18^4 \le (mk)^4$, which implies $(mk/9)^5 \ge mk$ and hence
$$|W|^5 \;\ge\; (mk/9)^{5m} \;\ge\; (mk)^m, \qquad\text{so}\qquad \log_2 |W| \;\ge\; \frac{m}{5} \log_2(mk) \;=\; \Omega(N \log(Nk)).$$
(Since $m \ge \alpha N$ implies $mk \ge \alpha Nk$, for all $Nk \ge 1/\alpha^2$ we have $\alpha Nk \ge \sqrt{Nk}$ and thus $\log_2(mk) \ge \frac{1}{2}\log_2(Nk)$.) The exact integer inequalities $3^m m! \ge m^m$ ($6 \le m \le 200$), $3\lfloor k/2 \rfloor \ge k$ ($2 \le k \le 500$), $9^5 < 18^4$, and $|W|^5 \ge (mk)^m$ are verified directly in `verify.py`.

---

## 5. Corollary 3 (Full Index Range $2 \le k \le \binom{N}{\lfloor N/2 \rfloor}$)

Note that for any fixed $N$ and any $k > k_{\max}(m) := \binom{m}{\lfloor m/2 \rfloor}$:
- Using the exact central binomial bound $\binom{m}{\lfloor m/2 \rfloor} \ge \frac{2^m}{m+1}$ (since $\binom{m}{\lfloor m/2 \rfloor}$ is the largest of the $m+1$ terms summing to $2^m$), we have $\log_2 k_{\max}(m) \ge m - \log_2(m+1) = \Omega(N)$.
- Meanwhile, any $k \le \binom{N}{\lfloor N/2 \rfloor} < 2^N$ satisfies $\log_2(Nk) < N + \log_2 N = O(N) = O(\log_2(N k_{\max}(m)))$.

Therefore, taking $\mathcal{B}_{m, k_{\max}(m)}$ yields $|W| = 2^{\Omega(N \log(N k_{\max}(m)))} = 2^{\Omega(N \log(Nk))}$ already!

1. **(a) Standard index-$k$ NGBWs (redundant supersets permitted, matching VoR §2, p. 4):** Take $k' = k_{\max}(m) = \binom{m}{\lfloor m/2 \rfloor}$. A subset $U \subseteq S$ contains some $F_i \in \mathcal{F}$ iff $|U \cap A| \ge \lfloor m/2 \rfloor$. For every $m \ge 2$ (even or odd), $\sum_{j=\lfloor m/2 \rfloor}^m \binom{m}{j} > 2^{m-1}$, so the number of distinct supersets of members of $\mathcal{F}$ in $2^S$ is
   $$\left(\sum_{j=\lfloor m/2 \rfloor}^m \binom{m}{j}\right) 2^{N - m} \;>\; 2^{N-1} \;\ge\; \binom{N}{\lfloor N/2 \rfloor}$$
   (for both $N = 3m+1+d$ and $N_{\mathrm{bin}} = 21m+7+d$). Adding any $k - k'$ of these distinct strict supersets keeps all $k$ acceptance sets pairwise distinct while preserving $\mathcal{L}(\mathcal{B})$ and $W$, for **all** $2 \le k \le \binom{N}{\lfloor N/2 \rfloor}$. Adding the corresponding Streett pairs $\langle U, S \rangle$ likewise covers $C_{\mathrm{NSW}}(N, k)$ and $D_{\mathrm{NGBW}\to\mathrm{DRW}}(N, k)$.
   *(And for intermediate $N$ not equal to $3m+1$ or $21m+7$, simply add $N - (3m+1) \in \{1, 2\}$ or $N - (21m+7) \in \{1, \dots, 20\}$ unreachable isolated dummy states — zero effect on runs or language!)*

2. **(b) Strictly minimal `Acc` beyond $\binom{m}{\lfloor m/2 \rfloor}$:** Appending $\mathtt{rot\_b}^m$ to the end of every $\mathrm{seg}_{f,g}$ acts as the identity on $B$ (and kills states outside $B$, since it follows $u_0$), never visits $A$, and forces **every** state $b_x \in B$ to visit every state of $B$. Hence for any family $\mathcal{G} = \{G_1, \dots, G_r\}$ of subsets $G_j = T_A \cup T_B \subseteq A \cup B$ with $|T_A| \le \lfloor m/2 \rfloor - 1$ and $|T_B| = m - |T_A| \ge 1$:
   - $\mathcal{F} \cup \mathcal{G}$ is **strictly minimal** (all sets in $\mathcal{F}$ have size $\lfloor m/2 \rfloor$; all sets in $\mathcal{G}$ have size $m > \lfloor m/2 \rfloor$ and contain strictly fewer than $\lfloor m/2 \rfloor$ elements of $A$, so no inclusion holds between $\mathcal{F}$ and $\mathcal{G}$ or within either);
   - every run $b_x \xrightarrow{\mathrm{seg}_{f,g}\cdot\mathtt{rot\_b}^m} b_y$ visits every $G_j$ (since $G_j \cap B \neq \emptyset$);
   - every $\mathrm{seg}_{f,g}\cdot\mathtt{rot\_b}^m$ remains a GC-segment (still avoiding $F_{g(x)} \in \mathcal{F}$) and every distinct pair still conflicts (still visiting all of $\mathcal{F}$, and automatically all of $\mathcal{G}$).
   *(This applies identically over $|\Gamma_2| = 2$ via $\phi(\mathrm{seg}_{f,g} \cdot \mathtt{rot\_b}^m)$.)*
   Thus strictly minimal `Acc` is achieved for all
   $$2 \;\le\; k \;\le\; \binom{m}{\lfloor m/2 \rfloor} + \sum_{r=0}^{\lfloor m/2 \rfloor - 1} \binom{m}{r}\binom{m}{m-r},$$
   which already reaches $2^{\Theta(N)}$ (covering the full $2^{\Omega(N \log(Nk))}$ range up to $k = 2^{\Theta(N)}$).

**Explicit non-claim:** We do not claim strictly minimal `Acc` for $k$ between $\binom{m}{\lfloor m/2 \rfloor} + \sum_{r=0}^{\lfloor m/2 \rfloor - 1}\binom{m}{r}\binom{m}{m-r}$ and $\binom{N-1}{\lfloor (N-1)/2 \rfloor}$, nor do we claim the sharper constant-base bound $(\Omega(nk))^n$ over a constant alphabet.

---

## 6. Verification Summary

[verify.py](verify.py) (zero floats, zero `Div`/`FloorDiv`, pure exact integers, `.venv/bin/python -B -W error -u verify.py`) checks:
1. Exact balanced `Acc_{m,k}` construction (properties (1)–(2) and minimality) for all $m \in \{2, 3, 4, 5\}$ and representative/all $k \le \binom{m}{\lfloor m/2 \rfloor}$.
2. Exhaustive run-graph and visited-$A$-set verification of `visit(p, s)` and `step(p, q, s)` on **every** state $q \in S$ for $m \in \{2, 3, 4, 5\}$.
3. Full PGCL-ranking conflict-set verification of $\mathcal{B}^{(7)}_{m,k}$ (properties (1)–(4) of Lemma 3, injectivity of $\langle f, g \rangle \mapsto \mathrm{seg}_{f,g}$, GC-segment property, and pairwise Case I / Case II conflict checks) for $(m, k) \in \{(2, 2), (3, 2), (3, 3), (4, 2), (4, 6)\}$ — exhaustive on all $\binom{48}{2} = 1128$ unordered pairs for $(3, 3)$ and on a deterministic stride sample of $48$ of $1944$ rankings for $(4, 6)$.
4. Full binary-alphabet $\mathcal{B}^{(2)}_{m,k}$ verification ($N_{\mathrm{bin}} = 21m+7$, prefix-free 3-bit trie, no internal node in any $F_i$, exact bijection of runs and visited-$A$ sets on `seg_{f,g}`, checking no run enters `111` or ends at an internal node) for $(m, k) \in \{(2, 2), (3, 2), (3, 3)\}$.
5. Corollary 3(a) distinct-superset count inequality for $m \in \{2, \dots, 30\}$, and Corollary 3(b) strictly minimal `Acc` check with `rot_b^m` for $(m, k) = (3, 3 + 1 = 4)$ (both $|\Gamma_7| = 7$ and $|\Gamma_2| = 2$) and $(4, 6 + \binom{4}{0}\binom{4}{4} + \binom{4}{1}\binom{4}{3} = 23)$ (checking pairwise incomparability of all sets and automatic visit of every $G_j$ on every `seg_{f,g} · rot_b^m`).
6. Exact integer asymptotic certificate: $3^m m! \ge m^m$ for $6 \le m \le 200$, $\lfloor k/2 \rfloor \cdot 3 \ge k$ for $2 \le k \le 500$, $9^5 < 18^4$ (proving $|W|^5 \ge (mk)^m$ for all $m \ge 9, k \ge 2$), and $(m+1)\binom{m}{\lfloor m/2 \rfloor} \ge 2^m$ for $2 \le m \le 100$.
7. Self-contained AST purity check forbidding `float`/`complex` constants, `ast.Div`/`ast.FloorDiv`, and `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__` across names, attributes, and imports.
