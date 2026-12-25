# `EXPSPACE`-Hardness of Bounded Model Checking for CFMs and $\mathrm{CRPDL} + \cap$ (Mennicke 2013, §8 Open Question 1)

**Source:** Roy Mennicke, *"Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems"*, *LMCS* **9**(2:12):1–35 (2013), `arXiv:1306.3059`, `doi:10.2168/LMCS-9(2:12)2013`, §2 (Defs. 2.2–2.5, 2.8), §7 (Def. 7.1, Thm. 7.2), and §8 (p. 34).

## 1. Statement and Semantics

In $\mathrm{CRPDL} + \cap$, path expressions $\pi$ are extended by program intersection $\pi_1 \cap \pi_2$ (as in [11] Harel–Kozen–Tiuryn 2000 and [1] Bollig–Kuske–Meinecke 2010), with semantics
$$
\mathrm{reach}_{\mathcal{M}}(v, \pi_1 \cap \pi_2) := \mathrm{reach}_{\mathcal{M}}(v, \pi_1) \cap \mathrm{reach}_{\mathcal{M}}(v, \pi_2),
$$
and hence $\mathcal{M}, v \models \langle \pi_1 \cap \pi_2 \rangle \alpha \iff \exists v' \in \mathrm{reach}_{\mathcal{M}}(v, \pi_1) \cap \mathrm{reach}_{\mathcal{M}}(v, \pi_2) : \mathcal{M}, v' \models \alpha$.

We use the standard abbreviations:
- $\alpha_1 \wedge \alpha_2 := \langle \{\alpha_1\} \rangle \alpha_2$, $\quad \alpha_1 \vee \alpha_2 := \neg(\neg \alpha_1 \wedge \neg \alpha_2)$, $\quad \alpha_1 \to \alpha_2 := \neg \alpha_1 \vee \alpha_2$,
- $[\pi]\alpha := \neg \langle \pi \rangle \neg \alpha$ (so $\mathcal{M}, v \models [\pi]\alpha \iff \forall v' \in \mathrm{reach}_{\mathcal{M}}(v, \pi) : \mathcal{M}, v' \models \alpha$),
- $\pi^+ := \pi; \pi^*$, $\quad \pi^r := \underbrace{\pi; \cdots; \pi}_{r \text{ times}}$ ($r \ge 1$), and finite iterated union $\bigcup$ / intersection $\bigcap$ (parenthesized into binary $+$, $\cap$).

The bounded model checking problem `BMC(CFM, CRPDL + ∩)` asks: given $B \in \mathbb{N}$ in unary, a CFM $\mathcal{C}$, and a global $(\mathrm{CRPDL} + \cap)$ formula $\varphi$, does there exist an existentially $B$-bounded MSC $\mathcal{M} \in L(\mathcal{C})$ with $\mathcal{M} \models \varphi$?

**Theorem.** *`BMC(CFM, CRPDL + ∩)` is `EXPSPACE`-hard under deterministic logspace many-one reductions — even for fixed $B = 1$, fixed $|P| = 4$ processes, a fixed constant-size CFM $\mathcal{C}$, and global formulas of the form $\mathsf{E}\alpha$ whose local formula $\alpha$ uses only $\mathrm{proc}$, tests $\{\beta\}$, $+$, $;$, $^*$, $\cap$, $\neg$, and alphabet symbols (no converse, no repeat, no $\mathrm{msg}$). Consequently, by the deterministic Space Hierarchy Theorem ($\mathsf{PSPACE} \subsetneq \mathsf{EXPSPACE}$), `BMC(CFM, CRPDL + ∩) ∉ PSPACE` unconditionally.*

## 2. Elementary Period Bound

**Lemma 1.** *For every integer $n \ge 1$, let $M_n := \mathrm{lcm}(1, 2, \dots, 2n + 2)$. Then $M_n \ge 2^n + 1$.*

*Proof.* First we show that $\binom{2n+2}{n+1}$ divides $M_n$. Let $p \le 2n + 2$ be any prime, and set $k := \lfloor \log_p(2n + 2) \rfloor$, so $p^k \le 2n + 2 < p^{k+1}$. By Legendre's formula,
$$
v_p\!\left(\binom{2n+2}{n+1}\right) = \sum_{j=1}^{\infty} \left(\left\lfloor \frac{2n+2}{p^j} \right\rfloor - 2\left\lfloor \frac{n+1}{p^j} \right\rfloor\right).
$$
For every $j \ge 1$, writing $r := \lfloor (n+1)/p^j \rfloor$ gives $2r \le (2n+2)/p^j < 2r + 2$, so each summand lies in $\{0, 1\}$. Moreover, for all $j > k$ we have $p^j > 2n + 2$, so every summand with $j > k$ is $0$. Therefore $v_p(\binom{2n+2}{n+1}) \le k$, which implies $p^{v_p(\binom{2n+2}{n+1})} \mid p^k \mid M_n$ (as $1 \le p^k \le 2n + 2$). Since the prime powers for distinct primes $p \le 2n + 2$ are pairwise coprime and $\binom{2n+2}{n+1}$ has no prime factor exceeding $2n + 2$, it follows that $\binom{2n+2}{n+1} \mid M_n$, hence $M_n \ge \binom{2n+2}{n+1}$.

For $n = 1$, $M_1 = \mathrm{lcm}(1, 2, 3, 4) = 12 \ge 3 = 2^1 + 1$. For $n \ge 2$, the central binomial coefficient is the largest among the $2n + 3$ terms summing to $2^{2n+2} = 4^{n+1}$, so
$$
M_n \ge \binom{2n+2}{n+1} \ge \frac{4^{n+1}}{2n + 3} = 2^{n+1} \cdot \frac{2^{n+1}}{2n + 3} \ge 2^{n+1} \ge 2^n + 1,
$$
because $2^{n+1} \ge 2n + 3$ holds for all $n \ge 2$ (at $n = 2$: $8 \ge 7$; step: $2^{n+2} = 2 \cdot 2^{n+1} \ge 4n + 6 > 2(n+1) + 3$). $\square$

## 3. Fixed $\mathrm{EXPSPACE}$-Complete Machine and Constant-Size 4-Process CFM

Let $L_0 \subseteq \{0, 1\}^+$ be a fixed $\mathrm{EXPSPACE}$-complete language in $\mathrm{DSPACE}(2^n)$ (obtained from any $\mathrm{EXPSPACE}$-complete language $L \in \mathrm{DSPACE}(2^{n^c})$ by deterministic logspace padding $x \mapsto \langle x, 1^{|x|^c}\rangle$, or directly via the standard padded universal $\mathrm{DSPACE}(2^n)$ language; note that even $\mathrm{DSPACE}(2^n)$-hardness alone already implies $\notin \mathrm{PSPACE}$ via $\mathrm{PSPACE} \subsetneq \mathrm{DSPACE}(2^n)$), decided by a total deterministic single-tape Turing machine $T = (Q, \Gamma_0, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ running in space at most $2^n$ on every input $x \in \{0, 1\}^n$ ($n \ge 1$). Specifically:
- $Q$ is finite with distinct states $q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}} \in Q$;
- $\Gamma_0 \supseteq \{0, 1, \sqcup\}$ is finite (with blank symbol $\sqcup$);
- on input $x = x_1 \cdots x_n \in \{0, 1\}^n$, $T$ uses tape cells indexed $1, 2, \dots, 2^n$ (never moving left of cell $1$ or right of cell $2^n$, and cells $> 2^n$ stay $\sqcup$ forever);
- once $T$ enters $q_{\mathrm{acc}}$ (or $q_{\mathrm{rej}}$), it loops in place forever without changing the tape or head position;
- $x \in L_0$ iff the infinite computation $C_0, C_1, C_2, \dots$ of $T$ on $x$ reaches state $q_{\mathrm{acc}}$ at some step $t \ge 0$.

Define the finite configuration alphabet $\Gamma := \Gamma_0 \cup (Q \times \Gamma_0)$, take two fresh separator symbols $\#_0, \# \notin \Gamma$, and set $\Lambda^+ := \Gamma \cup \{\#\}$ and $\Lambda := \Lambda^+ \cup \{\#_0\}$. Since $T$ is deterministic and never leaves cells $\{1, \dots, M_n - 1\}$ (recall $M_n - 1 \ge 2^n$ by Lemma 1), there is a fixed local transition function
$$
\delta_T : \Lambda \times \Gamma \times \Lambda^+ \to \Gamma
$$
such that for every valid configuration $C_t = (w_{t,1}, \dots, w_{t,M_n-1}) \in \Gamma^{M_n-1}$ of $T$ (with cells $2^n + 1, \dots, M_n - 1$ all $\sqcup$, bordered on the left by $w_{t,0} \in \{\#_0, \#\}$ and on the right by $w_{t,M_n} = \#$), the unique next configuration $C_{t+1} = (w_{t+1,1}, \dots, w_{t+1,M_n-1})$ satisfies
$$
w_{t+1, j} = \delta_T(w_{t, j-1}, w_{t, j}, w_{t, j+1}) \qquad \text{for every } j \in \{1, \dots, M_n - 1\}.
$$
(Concretely, $\delta_T$ treats $\#_0$ identically to $\#$, outputs the new symbol at cell $j$ determined by the standard 3-cell window of $T$'s transition function $\delta$ — keeping $(q_{\mathrm{acc}}, a)$ and $(q_{\mathrm{rej}}, a)$ fixed forever — and outputs the middle symbol $b$ on any triple that cannot occur in a valid configuration.)

*(Note on `n = 0` or general alphabet: any $L_0 \subseteq \{0, 1\}^*$ reduces to $L_0 \cap \{0, 1\}^+$ in constant space, handling $\varepsilon$ directly.)*

### Binary-encoded 4-process CFM $\mathcal{C}$

Fix $P := \{1, 2, 3, 4\}$ (so $\mathrm{Ch} = \{(p, q) \in P^2 \mid p \ne q\}$ and $\Sigma_p = \{p!q, p?q \mid q \in P \setminus \{p\}\}$ as in `03.tex:272–275`), and singleton message-content set $H := \{\star\}$; our CFM $\mathcal{C}$ only emits/receives letters in $\{1!2, 1!3, 1!4\}$ and $\{2?1, 3?1, 4?1\}$ (omitting transitions on all unused channels and letters).

Pick the fixed constant $c := \lceil \log_2(|\Gamma| + 2) \rceil \ge 2$ and fix an injection
$$
\mathrm{code} : \Lambda^+ \to \{1!2, 1!3\}^c \setminus \{(1!2)^c\}, \qquad \mathrm{code}(\#_0) := (1!2)^c.
$$
Set $c' := c + 3$, and define the fixed-length block encoding $\mathrm{enc} : \Lambda \to \Sigma_1^{c'}$ by
$$
\mathrm{enc}(\sigma) := (1!4)\,(1!2)\,(1!3)\,\mathrm{code}(\sigma).
$$
Construct the fixed constant-size CFM $\mathcal{C} = (H, (T_p)_{p \in P}, F)$ as follows:
- For each $p \in \{2, 3, 4\}$, $T_p := (\{s_p\}, \{(s_p, p?1, \star, s_p)\}, s_p)$.
- $T_1$ has initial state $\iota_1$, loop state $s_{\mathrm{loop}}$, a chain of $c' - 1$ intermediate states from $\iota_1$ to $s_{\mathrm{loop}}$ emitting $\mathrm{enc}(\#_0)$, and for each $\sigma \in \Lambda^+$ a disjoint chain of $c' - 1$ intermediate states from $s_{\mathrm{loop}}$ back to $s_{\mathrm{loop}}$ emitting $\mathrm{enc}(\sigma)$ (all with message content $\star$).
- $F := \{(s_{\mathrm{loop}}, s_2, s_3, s_4)\}$.

**Lemma 2 (Characterization of $L(\mathcal{C})$ and $1$-boundedness).**
1. *An MSC $\mathcal{M}$ belongs to $L(\mathcal{C})$ iff the label sequence on process $1$ is $\mathrm{enc}(w_0)\,\mathrm{enc}(w_1)\,\mathrm{enc}(w_2)\cdots$ for some infinite word $w = w_0 w_1 w_2 \cdots \in \Lambda^\omega$ with $w_0 = \#_0$ and $w_k \in \Lambda^+$ for all $k \ge 1$ (and processes $2, 3, 4$ each execute infinitely many receive events matching the sends on process $1$ in FIFO order).*
2. *Every $\mathcal{M} \in L(\mathcal{C})$ is existentially $1$-bounded.*
3. *In every $\mathcal{M} \in L(\mathcal{C})$, letting $v_k$ ($k \ge 0$) denote the $(k c')$-th event on process $1$ (indexed from $0$), the events $\{v_k : k \ge 0\}$ are precisely the events labelled $1!4$, and $v_0$ is the unique event satisfying the block-start formula $\mathrm{at}(\#_0)$ defined below.*

*Proof.* Every block $\mathrm{enc}(\sigma)$ contains at least one $1!4$, one $1!2$, and one $1!3$, so along any infinite run of $T_1$ all four processes execute infinitely many events ($V_p^{\mathcal{M}} \cong (\mathbb{N}, \le)$ for all $p \in P$), visit $s_{\mathrm{loop}}$ (for $p = 1$) and $s_p$ (for $p = 2, 3, 4$) infinitely often, and satisfy the acceptance condition $F$ under Mennicke's strict $\prec_p^{\mathcal{M}}$ order (`03.tex:3211`). Conversely, under Mennicke's exact strict $\prec_p^{\mathcal{M}}$ acceptance condition (`03.tex:3211`), any finite $V_p^{\mathcal{M}}$ has a maximal element and hence $\mathsf{cofin}_\zeta(p) = \emptyset$; therefore every accepting run of $\mathcal{C}$ forces $V_p^{\mathcal{M}} \cong (\mathbb{N}, \le)$ for all $p \in P$ and infinitely many visits to $s_{\mathrm{loop}}$, enforcing the exact word form $w_0 = \#_0$, $w_k \in \Lambda^+$ ($k \ge 1$). *(Remark: under a hypothetical weak-$\preceq_p^{\mathcal{M}}$ variant admitting finite MSCs ending in $s_{\mathrm{loop}}$, conjoining $[\mathrm{step}^*]\langle\mathrm{step}\rangle\top$ to $\varphi_x$ enforces infiniteness directly in $\mathrm{PDL} + \cap$.)* For (2), ordering each receive event $p?1$ immediately after its matching send event $1!p$ yields a valid linearization in which every channel holds at most $1$ message at every step (in fact buffer occupancy alternates $0, 1, 0, 1, \dots$). Part (3) holds because $1!4$ occurs exclusively at the start of each block $\mathrm{enc}(\sigma)$, and $\mathrm{code}(\#_0) = (1!2)^c$ is distinct from $\mathrm{code}(\sigma)$ for every $\sigma \in \Lambda^+$. $\square$

## 4. The Logspace Reduction $x \mapsto \langle 1, \mathcal{C}, \varphi_x \rangle$

Given an input $x = x_1 \cdots x_n \in \{0, 1\}^n$ ($n \ge 1$), set $m_{\max} := 2n + 2$, $M := M_n = \mathrm{lcm}(1, \dots, m_{\max})$, and define the following fixed-size and polynomial-size $(\mathrm{PDL} + \cap)$ expressions (using only $\mathrm{proc}$, tests, $+$, $;$, $^*$, $\cap$, $\neg$, and $\Sigma_1$):

1. **Block step and symbol tests (size $O(1)$):**
   $$
   \mathrm{step} := \mathrm{proc}^{c'}, \qquad \mathrm{step}^+ := \mathrm{step};\,\mathrm{step}^*,
   $$
   and for each $\sigma \in \Lambda$ with $\mathrm{enc}(\sigma) = a_0 a_1 \cdots a_{c'-1}$ ($a_j \in \Sigma_1$),
   $$
   \mathrm{at}(\sigma) := a_0 \wedge \langle \mathrm{proc} \rangle\bigl(a_1 \wedge \langle \mathrm{proc} \rangle(a_2 \wedge \cdots \wedge \langle \mathrm{proc} \rangle a_{c'-1})\cdots\bigr).
   $$
   Write $\mathrm{hash} := \mathrm{at}(\#_0) \vee \mathrm{at}(\#)$ and $\mathrm{nhash} := \neg \mathrm{hash}$. On any $\mathcal{M} \in L(\mathcal{C})$ with word $w \in \Lambda^\omega$, for every $k \ge 0$ we have $\mathcal{M}, v_k \models \mathrm{at}(\sigma) \iff w_k = \sigma$, and $\mathrm{reach}_{\mathcal{M}}(v_k, \mathrm{step}) = \{v_{k+1}\}$.

2. **Exact period-$M$ and non-multiple-of-$M$ programs (sizes $O(n^2)$ and $O(n^3)$):**
   $$
   \pi_M := \mathrm{step}^+ \;\cap\; \bigcap_{m=2}^{2n+2} (\mathrm{step}^m)^*, \qquad
   \rho_{\not\equiv 0} := \bigcup_{m=2}^{2n+2} \bigcup_{r=1}^{m-1} \mathrm{step}^r;\,(\mathrm{step}^m)^*.
   $$
   **Claim 1.** *For all $k \ge 0$ and $v \in V^{\mathcal{M}}$:*
   - *$v \in \mathrm{reach}_{\mathcal{M}}(v_k, \pi_M) \iff v = v_\ell$ for some $\ell > k$ with $M \mid (\ell - k)$.*
   - *$v \in \mathrm{reach}_{\mathcal{M}}(v_k, \rho_{\not\equiv 0}) \iff v = v_\ell$ for some $\ell > k$ with $M \nmid (\ell - k)$.*

   *Proof.* Every path in $\mathrm{step}^+$ from $v_k$ lands at $v_\ell$ for some $\ell > k$, and $v_\ell \in \mathrm{reach}_{\mathcal{M}}(v_k, (\mathrm{step}^m)^*)$ iff $m \mid (\ell - k)$. Thus $v \in \mathrm{reach}_{\mathcal{M}}(v_k, \pi_M)$ iff $v = v_\ell$ with $\ell > k$ and $m \mid (\ell - k)$ for all $m \in \{2, \dots, 2n + 2\}$, i.e., $M = \mathrm{lcm}(1, \dots, 2n+2) \mid (\ell - k)$. Similarly, for $\ell > k$, we have $M \nmid (\ell - k)$ iff $\exists m \in \{2, \dots, 2n + 2\}$ with $m \nmid (\ell - k)$, iff $\exists m \in \{2, \dots, 2n+2\}$ and $r \in \{1, \dots, m - 1\}$ such that $\ell - k = r + q m$ for some integer $q \ge 0$, iff $v_\ell \in \mathrm{reach}_{\mathcal{M}}(v_k, \rho_{\not\equiv 0})$. $\square$

3. **Exact jump by $M$ (size $O(n^2)$):**
   $$
   \pi_{\mathrm{step}} := \pi_M \;\cap\; \bigl(\{\mathrm{nhash}\};\,(\mathrm{step};\{\mathrm{nhash}\})^*;\,\mathrm{step};\{\mathrm{hash}\};\,(\mathrm{step};\{\mathrm{nhash}\})^*;\,\mathrm{step};\{\mathrm{nhash}\}\bigr).
   $$
   **Claim 2.** *If $w_k \in \{\#_0, \#\} \iff M \mid k$ for all $k \ge 0$, then for every $t \ge 0$ and every $j \in \{1, \dots, M - 1\}$,*
   $$
   \mathrm{reach}_{\mathcal{M}}(v_{tM + j}, \pi_{\mathrm{step}}) = \{v_{(t+1)M + j}\}.
   $$

   *Proof.* Set $k := tM + j$. By the right-hand operand of $\cap$, an event $v_\ell$ is reached from $v_k$ iff $k < \ell$, $w_k \notin \{\#_0, \#\}$, $w_\ell \notin \{\#_0, \#\}$, and there is **strictly one** index $s$ with $k < s < \ell$ and $w_s \in \{\#_0, \#\}$. Since the indices with $w_s \in \{\#_0, \#\}$ are precisely $\{qM : q \ge 0\}$, this holds iff $(t + 1)M < \ell < (t + 2)M$. Any such $\ell$ satisfies
   $$
   2 \le \ell - k \le ((t + 2)M - 1) - (tM + 1) = 2M - 2 < 2M.
   $$
   Intersecting with $\pi_M$ (Claim 1) adds the exact condition that $\ell - k$ is a positive multiple of $M$. The unique multiple of $M$ in $[2, 2M - 2]$ is $M$, so $\ell = k + M = (t + 1)M + j$ is the unique element of $\mathrm{reach}_{\mathcal{M}}(v_k, \pi_{\mathrm{step}})$. (And indeed $(t+1)M < (t+1)M + j < (t+2)M$.) $\square$

4. **Local formulas and global instance:**
   $$
   \varphi_{\mathrm{hash}} := [\pi_M]\,\mathrm{at}(\#) \;\wedge\; [\rho_{\not\equiv 0}]\,\neg\mathrm{at}(\#),
   $$
   $$
   \varphi_{\mathrm{init}} := \langle \mathrm{step}^1 \rangle \mathrm{at}((q_0, x_1)) \;\wedge\; \bigwedge_{j=2}^{n} \langle \mathrm{step}^j \rangle \mathrm{at}(x_j) \;\wedge\; \bigl[\mathrm{step}^n;\,(\mathrm{step};\{\mathrm{nhash}\})^*;\,\mathrm{step}\bigr]\bigl(\mathrm{at}(\sqcup) \vee \mathrm{hash}\bigr),
   $$
   $$
   \varphi_{\mathrm{trans}} := [\mathrm{step}^*]\,\bigwedge_{a \in \Lambda} \bigwedge_{b \in \Gamma} \bigwedge_{c \in \Lambda^+} \Bigl(\bigl(\mathrm{at}(a) \wedge \langle \mathrm{step} \rangle(\mathrm{at}(b) \wedge \langle \mathrm{step} \rangle \mathrm{at}(c))\bigr) \to [\mathrm{step};\,\pi_{\mathrm{step}}]\,\mathrm{at}(\delta_T(a, b, c))\Bigr),
   $$
   $$
   \varphi_{\mathrm{acc}} := \langle \mathrm{step}^* \rangle \bigvee_{a \in \Gamma_0} \mathrm{at}((q_{\mathrm{acc}}, a)),
   $$
   $$
   \varphi_x := \mathsf{E}\bigl(\mathrm{at}(\#_0) \wedge \varphi_{\mathrm{hash}} \wedge \varphi_{\mathrm{init}} \wedge \varphi_{\mathrm{trans}} \wedge \varphi_{\mathrm{acc}}\bigr).
   $$
   Output the instance $\langle 1, \mathcal{C}, \varphi_x \rangle$ (with $B = 1$ in unary).

   *(Logspace and size: $B = 1$ and $\mathcal{C}$ have constant size $O(1)$. The formula $\varphi_x$ has size $O(n^3)$ — dominated by $\rho_{\not\equiv 0}$, since $|\Lambda|, |\Gamma|, c'$ are constants and $n \cdot n$ for $\varphi_{\mathrm{init}}$ and $n^2$ for $\pi_M, \pi_{\mathrm{step}}$ are smaller — and is emitted by a deterministic logspace transducer using only $O(\log n)$-bit loop counters for $m \le 2n+2$, $r < m$, and $j \le n$.)*

## 5. Correctness: $x \in L_0 \iff \exists$ $1$-bounded $\mathcal{M} \in L(\mathcal{C})$ with $\mathcal{M} \models \varphi_x$

**($\Rightarrow$)** Suppose $x \in L_0$. Let $C_0, C_1, C_2, \dots \in \Gamma^{M-1}$ be the infinite computation of $T$ on $x$ padded with $\sqcup$ on cells $2^n + 1, \dots, M - 1$ (valid because $M - 1 \ge 2^n$ by Lemma 1 and $T$ stays within cells $1, \dots, 2^n$). Set $w := \#_0\, C_0\, \#\, C_1\, \#\, C_2\, \# \cdots \in \Lambda^\omega$, and let $\mathcal{M}$ be the corresponding MSC with process-$1$ label sequence $\mathrm{enc}(w)$. By Lemma 2, $\mathcal{M} \in L(\mathcal{C})$ is $1$-bounded. At $v_0$:
- $\mathrm{at}(\#_0)$ holds by definition of $w_0 = \#_0$.
- $\varphi_{\mathrm{hash}}$ holds by Claim 1 since $w_k = \# \iff (k \ge 1 \text{ and } M \mid k)$.
- $\varphi_{\mathrm{init}}$ holds since $w_1 = (q_0, x_1)$, $w_j = x_j$ for $2 \le j \le n$, and from $v_n$ the path $(\mathrm{step}; \{\mathrm{nhash}\})^*; \mathrm{step}$ reaches precisely $\{v_{n+1}, \dots, v_M\}$ (as $n < 2^n + 1 \le M$), where $w_{n+1} = \cdots = w_{M-1} = \sqcup$ and $w_M = \#$.
- $\varphi_{\mathrm{trans}}$ holds at every $v_k$ ($k \ge 0$): if $w_{k+1} = \#$, the antecedent fails because $\# \notin \Gamma$; otherwise $k = tM + j - 1$ for some $t \ge 0$ and $j \in \{1, \dots, M - 1\}$, so $\mathrm{reach}_{\mathcal{M}}(v_k, \mathrm{step}; \pi_{\mathrm{step}}) = \mathrm{reach}_{\mathcal{M}}(v_{tM+j}, \pi_{\mathrm{step}}) = \{v_{(t+1)M+j}\}$ by Claim 2, and $w_{(t+1)M+j} = \delta_T(w_{tM+j-1}, w_{tM+j}, w_{tM+j+1})$.
- $\varphi_{\mathrm{acc}}$ holds because $x \in L_0$ implies some $C_t$ contains $(q_{\mathrm{acc}}, a)$ for some $a \in \Gamma_0$.

Hence $\mathcal{M} \models \varphi_x$.

**($\Leftarrow$)** Suppose $\mathcal{M} \in L(\mathcal{C})$ (necessarily $1$-bounded by Lemma 2) satisfies $\mathcal{M} \models \varphi_x$, witnessed by some event $v \in V^{\mathcal{M}}$. By Lemma 2(1) and 2(3), process $1$'s label sequence is $\mathrm{enc}(w)$ with $w_0 = \#_0$ and $w_k \in \Gamma \cup \{\#\}$ for all $k \ge 1$, and $v = v_0$.
1. By $\varphi_{\mathrm{hash}}$ and Claim 1, for every $k \ge 1$: if $M \mid k$ then $w_k = \#$, and if $M \nmid k$ then $w_k \neq \#$. Together with $w_0 = \#_0 \notin \Gamma$, we have $w_k \in \{\#_0, \#\} \iff M \mid k$ for all $k \ge 0$.
2. By $\varphi_{\mathrm{init}}$, $w_1 = (q_0, x_1)$ and $w_j = x_j$ for $2 \le j \le n$. By induction on $r = 1, \dots, M - 1 - n$, $v_{n+r}$ is reached from $v_n$ via $(\mathrm{step}; \{\mathrm{nhash}\})^{r-1}; \mathrm{step}$ (since $w_{n+1}, \dots, w_{n+r-1} \notin \{\#_0, \#\}$), so $w_{n+r} = \sqcup$ (as $w_{n+r} \notin \{\#_0, \#\}$). Thus $(w_1, \dots, w_{M-1}) = C_0$, the initial configuration of $T$ on $x$ padded with $\sqcup$.
3. By induction on $t \ge 0$, assume $(w_{tM+1}, \dots, w_{(t+1)M-1}) = C_t$. For every $j \in \{1, \dots, M - 1\}$, put $k := tM + j - 1 \ge 0$. Then $w_k \in \Lambda$, $w_{k+1} = w_{tM+j} \in \Gamma$, and $w_{k+2} = w_{tM+j+1} \in \Lambda^+$. Applying $\varphi_{\mathrm{trans}}$ at $v_k$ and Claim 2 ($\mathrm{reach}_{\mathcal{M}}(v_k, \mathrm{step}; \pi_{\mathrm{step}}) = \{v_{(t+1)M+j}\}$) forces $w_{(t+1)M+j} = \delta_T(w_{tM+j-1}, w_{tM+j}, w_{tM+j+1})$, which equals cell $j$ of $C_{t+1}$. Hence $(w_{(t+1)M+1}, \dots, w_{(t+2)M-1}) = C_{t+1}$.
4. By $\varphi_{\mathrm{acc}}$, there exists $k \ge 0$ and $a \in \Gamma_0$ such that $w_k = (q_{\mathrm{acc}}, a)$. Since $(q_{\mathrm{acc}}, a) \notin \{\#_0, \#\}$, we have $k = tM + j$ for some $t \ge 0$ and $j \in \{1, \dots, M - 1\}$, so $C_t$ is in accepting state $q_{\mathrm{acc}}$. Thus $x \in L_0$.

This proves `EXPSPACE`-hardness of `BMC(CFM, CRPDL + ∩)`. Since $\mathsf{PSPACE} \subsetneq \mathsf{EXPSPACE}$ unconditionally by the deterministic Space Hierarchy Theorem, `BMC(CFM, CRPDL + ∩) ∉ PSPACE`. $\blacksquare$

## 6. Scope and Non-Claims

- We prove `EXPSPACE`-hardness (hence $\notin \mathsf{PSPACE}$ unconditionally) even for the fragment $\mathrm{PDL} + \cap$ with fixed $B = 1$, fixed $|P| = 4$, fixed CFM $\mathcal{C}$, and no converse, no repeat, no $\mathrm{msg}$, and no global $\mathsf{A}$.
- We do **not** establish a matching upper bound for `BMC(CFM, CRPDL + ∩)` (whether it is `EXPSPACE`-complete, `2EXPTIME`-complete, or higher remains open), nor do we address Mennicke's separate expressiveness questions (`PDL` vs `CRPDL`, `CRPDL` vs global `MSCA`, or comparison with `EMSO`).
