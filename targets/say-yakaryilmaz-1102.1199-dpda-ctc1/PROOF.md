# Exact Characterization, Zero-Error Collapse, Closure under Complement, and `DCFL ∩ DCFL` Containment for One-Way $\mathrm{DPDA}_{\mathrm{CTC}_1}$ (`arXiv:1102.1199`)

**Primary source:** A. C. Cem Say and Abuzer Yakaryılmaz, *"Computation with narrow CTCs"*, `arXiv:1102.1199v2` (2011), §4 (`theorem:detub`, `theorem:nondet`, L280–356) and §6 (`section:Conclusion`, L477):

> "Can we pin down the power of $\mathrm{DPDA}_{\mathrm{CTC}_1}$s further than we have done in Theorems \ref{theorem:detub} and \ref{theorem:nondet}?"

*(Summary: Say & Yakaryılmaz established $\mathrm{DCFL} \cup \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1} \subseteq \mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$, where $\mathcal{L}_{\mathrm{CTC}_1}$ is the class of languages recognized by one-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$s. We completely characterize $\mathcal{L}_{\mathrm{CTC}_1}$ via an exact **if-and-only-if** 4-way compatible DPDA partition criterion, prove **zero-error collapse** and **closure under complement**, prove **$\mathrm{DCFL} \cap \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1}$** (in particular $\{a^n b^n c^n\} \in \mathcal{L}_{\mathrm{CTC}_1}$ with zero error and zero $\varepsilon$-moves), strictly separate $\mathcal{L}_{\mathrm{CTC}_1}$ from **both** $\mathrm{DCFL} \cup \mathrm{DCFL}$ and $\mathrm{DCFL} \cap \mathrm{DCFL}$ (even from their union $(\mathrm{DCFL} \cup \mathrm{DCFL}) \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$!), and tighten the upper bound to $\bigl(\mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})\bigr) \cap \bigl(\mathrm{DCFL} \cap (\mathrm{DCFL} \cup \mathrm{DCFL})\bigr)$. Note: whether $\mathcal{L}_{\mathrm{CTC}_1}$ strictly lies inside this Boolean-combination upper bound remains an interesting follow-up.)*

---

## 1. Model and Exact Outcome Table

Following `arXiv:1102.1199` §3 (`section:ourmodel`, L104) and §5 (`section:feasibility`, L431–442), a one-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$ $\mathcal{A}$ reads $\cent w \$$ left-to-right (no backward head moves; standard deterministic pushdown stack; $\varepsilon$-moves permitted unless stated real-time) with a single classical CTC bit $b \in \{0, 1\}$ supplied at the start of execution. Its state set is partitioned as $S = S_n \sqcup S_{p_0} \sqcup S_{p_1}$, where states in $S_{p_j}$ ($j \in \{0, 1\}$) are entered only at termination and send bit $j$ back to the past. A language $L \subseteq \Sigma^*$ is recognized by $\mathcal{A}$ (with threshold $\tau = 2/3$, or indeed any $\tau > 1/2$) if for every $w \in L$ (resp. $w \notin L$) and **every** stationary distribution of the CTC bit evolution matrix $M_w$ induced by $w$, $\mathcal{A}$ accepts (resp. rejects) with probability at least $\tau$.

Consider the two deterministic one-way DPDAs $\mathcal{A}_0, \mathcal{A}_1$ obtained from $\mathcal{A}$ by hardwiring the initial CTC bit to $0$ and $1$, respectively.

**Halting Lemma.** On every input $w \in \Sigma^*$, both $\mathcal{A}_0$ and $\mathcal{A}_1$ halt in $S_{p_0} \cup S_{p_1}$.

*Proof.* By §5 (`section:feasibility`, L431–442), if $\mathcal{A}_0$ enters an infinite loop (never writing to the CTC bit), then $(1, 0)^\top$ is a stationary distribution of $M_w$ (whether $\mathcal{A}_1$ halts or also loops) under which $\mathcal{A}$ neither accepts nor rejects, violating recognition. Symmetrically, if $\mathcal{A}_1$ loops forever, $(0, 1)^\top$ is a stationary distribution under which $\mathcal{A}$ neither accepts nor rejects. $\square$

*(Remark: As in §5, by standard acceptance-state buffering we may assume $\mathcal{A}_0, \mathcal{A}_1$ read all the way to the right end-marker $\$$ before entering $S_{p_0} \cup S_{p_1}$.)*

For every $w \in \Sigma^*$, let $(a_i(w), o_i(w)) \in \{0, 1\}^2$ denote the decision ($a_i = 1$ for accept, $0$ for reject) and emitted CTC bit ($o_i = j$ for halting in $S_{p_j}$) of $\mathcal{A}_i$ on $w$, for $i \in \{0, 1\}$. The column-stochastic evolution matrix of the CTC bit on $w$ is
$$M_w = \begin{pmatrix} 1 - o_0(w) & 1 - o_1(w) \\ o_0(w) & o_1(w) \end{pmatrix}.$$

Examining all four values of $(o_0, o_1)$:
1. $(o_0, o_1) = (0, 0)$: $M_w = \bigl(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\bigr)$; unique stationary distribution $(1, 0)^\top$; acceptance probability is $a_0 \in \{0, 1\}$.
2. $(o_0, o_1) = (1, 1)$: $M_w = \bigl(\begin{smallmatrix}0&0\\1&1\end{smallmatrix}\bigr)$; unique stationary distribution $(0, 1)^\top$; acceptance probability is $a_1 \in \{0, 1\}$.
3. $(o_0, o_1) = (0, 1)$: $M_w = \bigl(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr)$; **every** distribution $(p, 1 - p)^\top$ is stationary. Requiring acceptance probability $\ge \tau > 1/2$ (or $\le 1 - \tau < 1/2$) for all $p \in [0, 1]$ forces $a_0 = a_1$, giving acceptance probability $a_0 = a_1 \in \{0, 1\}$.
4. $(o_0, o_1) = (1, 0)$: $M_w = \bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$; unique stationary distribution $(1/2, 1/2)^\top$; acceptance probability is $(a_0 + a_1)/2$. Requiring this to be $\ge \tau > 1/2$ or $\le 1 - \tau < 1/2$ forces $a_0 = a_1$, giving acceptance probability $a_0 = a_1 \in \{0, 1\}$.

Thus, among all $2^4 = 16$ tuples $(a_0, o_0, a_1, o_1)$, **exactly four** are forbidden:
$$(1, 0, 0, 1), \qquad (0, 0, 1, 1), \qquad (1, 1, 0, 0), \qquad (0, 1, 1, 0).$$
On the remaining $12$ legal tuples, the acceptance probability is strictly in $\{0, 1\}$, and equals $1$ iff $(a_0, o_0, a_1, o_1)$ belongs to
$$\{(1,0,0,0),\; (1,0,1,0),\; (1,0,1,1),\; (0,1,1,1),\; (1,1,1,1),\; (1,1,1,0)\}.$$

---

## 2. Theorem 1: Exact Characterization, Zero-Error Collapse, and Complementation

### Theorem 1
Let $\mathcal{L}_{\mathrm{CTC}_1}$ be the class of languages recognized by one-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$s (with any fixed error threshold $\tau > 1/2$, in particular $\tau = 2/3$). Then:
1. **(Zero-error collapse)** Every $L \in \mathcal{L}_{\mathrm{CTC}_1}$ is recognized with **zero error** (for every $w \in \Sigma^*$ and every stationary distribution of $M_w$, the machine accepts with probability $1$ if $w \in L$ and rejects with probability $1$ if $w \notin L$).
2. **(Closure under complement)** $\mathcal{L}_{\mathrm{CTC}_1} = \mathrm{co}\text{-}\mathcal{L}_{\mathrm{CTC}_1}$.
3. **(Exact `IFF` characterization)** A language $L \subseteq \Sigma^*$ lies in $\mathcal{L}_{\mathrm{CTC}_1}$ **if and only if** there exist two halting deterministic one-way pushdown automata $\mathcal{D}_0, \mathcal{D}_1$ whose terminal state sets are each partitioned into four disjoint subsets, inducing partitions
   $$\Sigma^* = P_{00} \sqcup P_{01} \sqcup P_{10} \sqcup P_{11} = Q_{00} \sqcup Q_{01} \sqcup Q_{10} \sqcup Q_{11}$$
   (where $P_{a,o}$ is the set of words driving $\mathcal{D}_0$ to terminal class $(a, o)$, and $Q_{a,o}$ analogously for $\mathcal{D}_1$), such that the four disjointness conditions hold:
   $$P_{10} \cap Q_{01} = P_{00} \cap Q_{11} = P_{11} \cap Q_{00} = P_{01} \cap Q_{10} = \emptyset, \tag{$\star$}$$
   and
   $$L = P_{10} \cup Q_{11} \cup (P_{11} \cap Q_{10}). \tag{$\star\star$}$$
   (Equivalently, $\overline{L} = P_{00} \cup Q_{01} \cup (P_{01} \cap Q_{00})$.)
4. **(Tightened Boolean-combination upper bound)**
   $$\mathcal{L}_{\mathrm{CTC}_1} \;\subseteq\; \bigl(\mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})\bigr) \;\cap\; \bigl(\mathrm{DCFL} \cap (\mathrm{DCFL} \cup \mathrm{DCFL})\bigr).$$

**Proof.**
(1) Directly from the case analysis in §1: every legal tuple yields acceptance probability $0$ or $1$ for every stationary distribution.

(2) Given a $\mathrm{DPDA}_{\mathrm{CTC}_1}$ $\mathcal{A}$ recognizing $L$, swap its accepting and rejecting states without changing $S_{p_0}$ or $S_{p_1}$. Then $M_w$ is unchanged on every $w$, while every stationary acceptance probability $p$ becomes $1 - p$; by (1), $p \in \{0, 1\}$, so the modified machine recognizes $\overline{L}$ with zero error.

(3) *($\Rightarrow$)* Given $\mathcal{A}$ recognizing $L$, set $\mathcal{D}_i := \mathcal{A}_i$ ($i \in \{0, 1\}$), which halt on all inputs by the Halting Lemma, and put $P_{a,o} := \{w : (a_0(w), o_0(w)) = (a, o)\}$, $Q_{a,o} := \{w : (a_1(w), o_1(w)) = (a, o)\}$. The four excluded tuples in §1 yield ($\star$). Inspecting the $6$ accepting tuples shows that a legal tuple $(a_0, o_0, a_1, o_1)$ accepts iff $(a_0, o_0) = (1, 0)$, or $(a_1, o_1) = (1, 1)$, or both $(a_0, o_0) = (1, 1)$ and $(a_1, o_1) = (1, 0)$, which is precisely ($\star\star$); the $6$ rejecting tuples are precisely $P_{00} \cup Q_{01} \cup (P_{01} \cap Q_{00})$.

*($\Leftarrow$)* Conversely, given halting one-way DPDAs $\mathcal{D}_0, \mathcal{D}_1$ satisfying ($\star$) and ($\star\star$), form a one-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$ $\mathcal{A}$ that executes $\mathcal{D}_0$ if the initial CTC bit is $0$ and $\mathcal{D}_1$ if it is $1$, placing terminal class $(1, o)$ into $S_{\mathrm{acc}} \cap S_{p_o}$ and $(0, o)$ into $S_{\mathrm{rej}} \cap S_{p_o}$. Condition ($\star$) rules out all four forbidden tuples, so every $w \in \Sigma^*$ lands in one of the $12$ legal tuples; by ($\star\star$) and the §1 table, $\mathcal{A}$ accepts $w$ with probability $1$ (for every stationary distribution) if $w \in L$, and rejects with probability $1$ if $w \notin L$.

(4) From `theorem:detub` (L303–312), $\mathcal{L}_{\mathrm{CTC}_1} \subseteq \mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})$. By (2), for every $L \in \mathcal{L}_{\mathrm{CTC}_1}$ we also have $\overline{L} = L_1 \cup (L_2 \cap L_3)$ for DCFLs $L_1, L_2, L_3$; taking complements and using $\mathrm{co}\text{-}\mathrm{DCFL} = \mathrm{DCFL}$ gives $L = \overline{L_1} \cap (\overline{L_2} \cup \overline{L_3}) \in \mathrm{DCFL} \cap (\mathrm{DCFL} \cup \mathrm{DCFL})$. $\square$

*(Remark: The same proof shows Theorem 1 holds for **real-time** one-way $\mathrm{DPDA}_{\mathrm{CTC}_1}$s (with end-marker $\$$) as well, replacing $\mathrm{DCFL}$ by real-time $\mathrm{DCFL}$.)*

---

## 3. Theorem 2: $\mathrm{DCFL} \cap \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1}$ and Strict Separation from Both $\mathrm{DCFL} \cup \mathrm{DCFL}$ and $\mathrm{DCFL} \cap \mathrm{DCFL}$

### Theorem 2
1. **($\mathrm{DCFL} \cap \mathrm{DCFL}$ containment)** Every intersection $L_2 \cap L_3$ of two deterministic context-free languages belongs to $\mathcal{L}_{\mathrm{CTC}_1}$ (recognized with zero error; and in real time if $L_2, L_3$ are real-time DCFLs).
2. **(Strict separations)** Both inclusions
   $$\mathrm{DCFL} \cup \mathrm{DCFL} \;\subsetneq\; \mathcal{L}_{\mathrm{CTC}_1} \qquad\text{and}\qquad \mathrm{DCFL} \cap \mathrm{DCFL} \;\subsetneq\; \mathcal{L}_{\mathrm{CTC}_1}$$
   are strict; in fact, even $(\mathrm{DCFL} \cup \mathrm{DCFL}) \cup (\mathrm{DCFL} \cap \mathrm{DCFL}) \subsetneq \mathcal{L}_{\mathrm{CTC}_1}$, witnessed by the real-time zero-error language
   $$L_{\mathrm{wit}} := 0 \cdot \{a^n b^n c^n : n \ge 0\} \;\cup\; 1 \cdot \{a^i b^j c^k : i, j, k \ge 0,\; i = j \text{ or } i = k\} \;\subseteq\; \{0, 1, a, b, c\}^*.$$
3. **(Hybrid closure)** Whenever $L_1, L_2, L_3 \in \mathrm{DCFL}$ satisfy $L_1 \cap L_2 = \emptyset$ and $L_1 \subseteq L_3$, and a single halting one-way DPDA partitions $\Sigma^*$ into $L_1$, $L_2$, and $\overline{L_1 \cup L_2}$, we have $L_1 \cup (L_2 \cap L_3) \in \mathcal{L}_{\mathrm{CTC}_1}$ (via $P_{10} = L_1, P_{11} = L_2, P_{00} = \overline{L_1 \cup L_2}, P_{01} = \emptyset$, $Q_{10} = L_3, Q_{01} = \overline{L_3}, Q_{11} = Q_{00} = \emptyset$).

**Proof.**
(1) Let $\mathcal{D}_2, \mathcal{D}_3$ be halting one-way DPDAs recognizing $L_2, L_3 \in \mathrm{DCFL}$ (reading through $\$$ before halting). Apply Theorem 1(3) with:
$$P_{11} := L_2,\quad P_{00} := \overline{L_2},\quad P_{10} = P_{01} = \emptyset,$$
$$Q_{10} := L_3,\quad Q_{01} := \overline{L_3},\quad Q_{11} = Q_{00} = \emptyset.$$
(That is, $\mathcal{D}_0$ runs $\mathcal{D}_2$ and sends $1$ iff it accepts; $\mathcal{D}_1$ runs $\mathcal{D}_3$ and sends $0$ iff it accepts — the **negation** of its decision!) All four disjointness conditions ($\star$) hold trivially because $P_{10} = P_{01} = Q_{11} = Q_{00} = \emptyset$. By ($\star\star$), the recognized language is $\emptyset \cup \emptyset \cup (L_2 \cap L_3) = L_2 \cap L_3$ (with zero error). Explicitly:
- $w \in L_2 \cap L_3$: $(1, 1, 1, 0) \implies M_w = \bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$, dist $(1/2, 1/2)$, accept prob $= 1$.
- $w \in L_2 \setminus L_3$: $(1, 1, 0, 1) \implies M_w = \bigl(\begin{smallmatrix}0&0\\1&1\end{smallmatrix}\bigr)$, dist $(0, 1)$, reject prob $= 1$.
- $w \in L_3 \setminus L_2$: $(0, 0, 1, 0) \implies M_w = \bigl(\begin{smallmatrix}1&1\\0&0\end{smallmatrix}\bigr)$, dist $(1, 0)$, reject prob $= 1$.
- $w \notin L_2 \cup L_3$: $(0, 0, 0, 1) \implies M_w = \bigl(\begin{smallmatrix}1&0\\0&1\end{smallmatrix}\bigr)$, both reject, reject prob $= 1$ for all stationary distributions.

(2) First, construct a real-time $\mathrm{DPDA}_{\mathrm{CTC}_1}$ for $L_{\mathrm{wit}}$ (explicitly implemented and verified in `verify.py`):
- Let $L_{ij} := \{a^i b^j c^k : i = j\}$, $L_{jk} := \{a^i b^j c^k : j = k\}$, and $L_{ik} := \{a^i b^j c^k : i = k\}$, each a real-time DCFL (respectively: push $a$, pop $b$, ignore $c$; ignore $a$, push $b$, pop $c$; push $a$, ignore $b$, pop $c$; checking symbol order $a^* b^* c^*$ and empty stack at $\$$).
- On the first input symbol:
  - If $\varepsilon$ (immediately reads $\$$): both $\mathcal{D}_0, \mathcal{D}_1$ emit $(0, 0)$ (reject).
  - If first symbol is $0$: $\mathcal{D}_0$ runs the real-time DPDA for $L_{ij}$, emitting $(1, 1)$ on accept and $(0, 0)$ on reject; $\mathcal{D}_1$ runs the real-time DPDA for $L_{jk}$, emitting $(1, 0)$ on accept and $(0, 1)$ on reject. By (1), this accepts $0 w$ with probability $1$ iff $w \in L_{ij} \cap L_{jk} = \{a^n b^n c^n : n \ge 0\}$, and rejects with probability $1$ otherwise.
  - If first symbol is $1$: $\mathcal{D}_0$ runs the real-time DPDA for $L_{ij}$, emitting $(1, 0)$ on accept and $(0, 1)$ on reject; $\mathcal{D}_1$ runs the real-time DPDA for $L_{ik}$, emitting $(1, 1)$ on accept and $(0, 0)$ on reject. By Theorem 1(3) (with $P_{10} = 1 L_{ij}, P_{01} = 1 \overline{L_{ij}}, Q_{11} = 1 L_{ik}, Q_{00} = 1 \overline{L_{ik}}$ on $1\Sigma^*$), this accepts $1 w$ with probability $1$ iff $w \in L_{ij} \cup L_{ik} = \{a^i b^j c^k : i = j \lor i = k\}$, and rejects with probability $1$ otherwise.
  - If first symbol is in $\{a, b, c\}$: both $\mathcal{D}_0, \mathcal{D}_1$ consume to $\$$ and emit $(0, 0)$ (reject).

Thus $L_{\mathrm{wit}} \in \mathcal{L}_{\mathrm{CTC}_1}$. (And note the same argument shows $\{a^n b^n c^n\} \in \mathcal{L}_{\mathrm{CTC}_1}$ and $L_{\mathrm{sep}} = L_{ij} \cup L_{ik} \in \mathcal{L}_{\mathrm{CTC}_1}$.)

Second, we prove $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cup \mathrm{DCFL}$ and $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$:
- **$L_{\mathrm{wit}} \notin \mathrm{DCFL} \cup \mathrm{DCFL}$ (and $\{a^n b^n c^n\} \notin \mathrm{DCFL} \cup \mathrm{DCFL}$):** Every union of two DCFLs is a context-free language ($\mathrm{CFL}$). Since $\mathrm{CFL}$ is closed under intersection with regular languages and left-quotient by a single symbol, $L_{\mathrm{wit}} \in \mathrm{CFL}$ would imply $0^{-1}(L_{\mathrm{wit}} \cap 0 a^* b^* c^*) = \{a^n b^n c^n : n \ge 0\} \in \mathrm{CFL}$, contradicting the standard pumping lemma.
- **$L_{\mathrm{wit}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$ (and $L_{\mathrm{sep}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$):** Suppose $L_{\mathrm{wit}} = M_1 \cap M_2$ with $M_1, M_2 \in \mathrm{DCFL}$. Since $\mathrm{co}\text{-}\mathrm{DCFL} = \mathrm{DCFL}$, $\overline{L_{\mathrm{wit}}} = \overline{M_1} \cup \overline{M_2} \in \mathrm{DCFL} \cup \mathrm{DCFL} \subseteq \mathrm{CFL}$. Intersecting with the regular language $1 a^* b^* c^*$ and taking left-quotient by $1$ yields
  $$K := \{a^i b^j c^k : i, j, k \ge 0,\; i \ne j \text{ and } i \ne k\} \in \mathrm{CFL}.$$
  Let $p \ge 1$ be Ogden's lemma constant for $K$, and consider $z := a^p b^{p + p!} c^{p + p!} \in K$ with all $p$ occurrences of $a$ marked. Write $z = u v x y w$ where $v y$ contains $s \ge 1$ occurrences of $a$ (so $1 \le s \le p$) and $z_r := u v^r x y^r w \in K$ for all $r \ge 0$. Since $z_2 \in K \subseteq a^* b^* c^*$, each of $v$ and $y$ is monochromatic (if non-empty) and $v$ precedes $y$. Putting $t := |vy|_b$ and $q := |vy|_c$, we cannot have both $t > 0$ and $q > 0$ (as $|vy|_a = s \ge 1$ would force three distinct letters across $v$ and $y$). Since $1 \le s \le p$, we have $s \mid p!$, so $r := 1 + p!/s \ge 2$ is an integer satisfying $|z_r|_a = p + p!$:
  - if $q = 0$, then $|z_r|_c = p + p! = |z_r|_a$, so $z_r \notin K$;
  - if $t = 0$, then $|z_r|_b = p + p! = |z_r|_a$, so $z_r \notin K$.
  In both cases we obtain a contradiction. Hence $K \notin \mathrm{CFL}$ and $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$ (and identically $L_{\mathrm{sep}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$).

(3) Immediate by checking ($\star$) and ($\star\star$): $P_{10} \cap Q_{01} = L_1 \cap \overline{L_3} = \emptyset$ (since $L_1 \subseteq L_3$), and $P_{01} = Q_{11} = Q_{00} = \emptyset$, so $L = L_1 \cup \emptyset \cup (L_2 \cap L_3) = L_1 \cup (L_2 \cap L_3)$. $\square$

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py` (pure Python stdlib, exact `fractions.Fraction`, zero floats). It verifies:
1. All $2^4 = 16$ deterministic `(a_0, o_0, a_1, o_1)` tuples with exact `Fraction` stationary-distribution solving (confirming the exact 4 forbidden tuples, exact 12 legal tuples, zero-error collapse, exact `IFF` formula ($\star$)+($\star\star$), complement symmetry, and exact `L_1 ∪ L_2`, `L_2 ∩ L_3`, and hybrid constructions).
2. Explicit real-time (zero $\varepsilon$-move) `DPDA_{CTC_1}` state+stack implementation for $L_{\mathrm{wit}}$ (combining $\{a^n b^n c^n\}$ on prefix `0` and $L_{\mathrm{sep}}$ on prefix `1`), checking every stationary distribution on **all** strings of length $\le 5$ over $\{0,1,a,b,c\}$ ($3{,}906$ strings), **all** strings in $0\{a,b,c\}^{\le 6} \cup 1\{a,b,c\}^{\le 6}$ ($2{,}186$ strings), and structured words $0/1 \cdot a^i b^j c^k$ for all $i, j, k \in [0, 10]$ ($2{,}662$ strings; $8{,}754$ checks total).
3. Exact verification of the Ogden's lemma arithmetic for $K = \{a^i b^j c^k : i \ne j \land i \ne k\}$ across $p = 1..8$ and all monochromatic $(s, t, q)$ decompositions.
