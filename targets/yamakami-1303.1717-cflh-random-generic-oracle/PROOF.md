# Proof: The Relativized CFL Hierarchy Is Infinite Relative to Random Oracles and Generic Oracles

## Target Statement

From Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 7 Open Problem 2, lines 1956–1957):

> Prove that the $\mathrm{CFL}$ hierarchy is an infinite hierarchy relative to random oracles and generic oracles.

We adopt the paper's exact definition of the relativized CFL hierarchy (`WEB-posting-CFL-hierarchy-II-2015.tex`, lines 1645–1646) for any binary oracle $A \subseteq \{0, 1\}^*$:
$$\Delta_1^{\mathrm{CFL}, A} = \mathrm{DCFL}_T^A, \quad \Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^A, \quad \Pi_k^{\mathrm{CFL}, A} = \mathrm{co}\text{-}\Sigma_k^{\mathrm{CFL}, A},$$
$$\Delta_{k+1}^{\mathrm{CFL}, A} = \mathrm{DCFL}_T(\Sigma_k^{\mathrm{CFL}, A}), \quad \Sigma_{k+1}^{\mathrm{CFL}, A} = \mathrm{CFL}_T(\Pi_k^{\mathrm{CFL}, A}) \qquad (k \ge 1).$$
Recall from lines 884–897 and Lemma `basic-Turing` (line 902) that a $T$-reduction oracle NPDA $M$ has a one-way read-only input tape (with endmarkers $\cent, \dollar$), a stack, a one-way write-only query tape, and oracle states $\{q_{\mathrm{query}}, q_{\mathrm{yes}}, q_{\mathrm{no}}\}$; entering $q_{\mathrm{query}}$ queries the oracle on the query tape contents, clears the query tape and resets its head to the start cell, and places the machine in $q_{\mathrm{yes}}$ or $q_{\mathrm{no}}$ accordingly; **regardless of the oracle**, all computation paths halt in $O(n)$ steps (where $n$ is the input length). Every $m$-reduction oracle NPDA yields $\mathrm{CFL}_m^B \subseteq \mathrm{CFL}_T^B = \mathrm{CFL}_T^{\overline{B}}$ and $\mathrm{CFL}_T^B \subseteq \mathrm{NP}^B$ for every oracle $B$.

(Notice that `arXiv:1303.1717v2` proves an *unrelativized* collapse transfer `PH infinite => CFLH infinite` in `Corollary \ref{PH-CFLH-collapse}`, lines 1865–1867. We prove the full *relativized* collapse transfer below — valid for every oracle $A \subseteq \{0, 1\}^*$ — and combine it with Rossman–Servedio–Tan 2015, which resolved the random-oracle polynomial-hierarchy conjecture after the original 2013 version of `1303.1717`, plus a short forcing deduction for generic oracles.)

---

## Theorem 1 (Relativized PH-to-CFLH Collapse Transfer)

For every oracle $A \subseteq \{0, 1\}^*$ and every integer $k \ge 1$:
1. $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_{k+1}^{\mathrm{CFL}, A}$.
2. If $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A}$, then $\Sigma_k^{\mathrm{P}, A} = \Sigma_{k+1}^{\mathrm{P}, A}$ (and hence $\mathrm{PH}^A = \Sigma_k^{\mathrm{P}, A}$).

Contrapositively, for every oracle $A \subseteq \{0, 1\}^*$, if $\mathrm{PH}^A$ is infinite (i.e., $\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}$ for all $d \ge 1$), then $\Sigma_k^{\mathrm{CFL}, A} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, A}$ for all $k \ge 1$ (so the relativized CFL hierarchy is strictly infinite).

### Lemma 1 (Inclusion and Upward Collapse)

For every oracle $A \subseteq \{0, 1\}^*$ and every $k \ge 1$:
1. $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_{k+1}^{\mathrm{CFL}, A}$.
2. If $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A}$, then $\Sigma_m^{\mathrm{CFL}, A} = \Sigma_k^{\mathrm{CFL}, A}$ for all $m \ge k$.

**Proof.**
(1) Base case $k = 1$: We have $A \in \mathrm{CFL}_T^A = \Sigma_1^{\mathrm{CFL}, A}$ (a $T$-reduction NPDA copies its input onto its query tape, enters $q_{\mathrm{query}}$ before reading $\dollar$, and accepts iff the reply is $q_{\mathrm{yes}}$). Hence $\overline{A} \in \Pi_1^{\mathrm{CFL}, A}$. By Lemma `basic-Turing`, $\Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^A = \mathrm{CFL}_T^{\overline{A}} \subseteq \mathrm{CFL}_T(\Pi_1^{\mathrm{CFL}, A}) = \Sigma_2^{\mathrm{CFL}, A}$.
Inductive step: If $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_{k+1}^{\mathrm{CFL}, A}$, then taking complements yields $\Pi_k^{\mathrm{CFL}, A} \subseteq \Pi_{k+1}^{\mathrm{CFL}, A}$, so $\Sigma_{k+1}^{\mathrm{CFL}, A} = \mathrm{CFL}_T(\Pi_k^{\mathrm{CFL}, A}) \subseteq \mathrm{CFL}_T(\Pi_{k+1}^{\mathrm{CFL}, A}) = \Sigma_{k+2}^{\mathrm{CFL}, A}$.

(2) Assume $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A}$. We show $\Sigma_m^{\mathrm{CFL}, A} = \Sigma_k^{\mathrm{CFL}, A}$ for all $m \ge k$ by induction on $m$. The cases $m = k$ and $m = k+1$ hold by assumption. For $m \ge k+1$, assuming $\Sigma_m^{\mathrm{CFL}, A} = \Sigma_k^{\mathrm{CFL}, A}$, taking complements gives $\Pi_m^{\mathrm{CFL}, A} = \Pi_k^{\mathrm{CFL}, A}$, and hence
$$\Sigma_{m+1}^{\mathrm{CFL}, A} = \mathrm{CFL}_T(\Pi_m^{\mathrm{CFL}, A}) = \mathrm{CFL}_T(\Pi_k^{\mathrm{CFL}, A}) = \Sigma_{k+1}^{\mathrm{CFL}, A} = \Sigma_k^{\mathrm{CFL}, A}. \quad \square$$

### Lemma 2 (Relativized Upper Bound)

For every oracle $A \subseteq \{0, 1\}^*$ and every $k \ge 1$, $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_k^{\mathrm{P}, A}$.

**Proof.** By induction on $k \ge 1$. For any oracle $B$, $\mathrm{CFL}_T^B \subseteq \mathrm{NP}^B$ (lines 897: a linear-time oracle NPDA can be simulated by a polynomial-time nondeterministic Turing machine with the same oracle $B$, storing the stack on a work tape and issuing the identical queries).
- Base case $k = 1$: $\Sigma_1^{\mathrm{CFL}, A} = \mathrm{CFL}_T^A \subseteq \mathrm{NP}^A = \Sigma_1^{\mathrm{P}, A}$.
- Inductive step: Assuming $\Sigma_k^{\mathrm{CFL}, A} \subseteq \Sigma_k^{\mathrm{P}, A}$, we get $\Pi_k^{\mathrm{CFL}, A} \subseteq \Pi_k^{\mathrm{P}, A}$, so $\Sigma_{k+1}^{\mathrm{CFL}, A} = \mathrm{CFL}_T(\Pi_k^{\mathrm{CFL}, A}) \subseteq \mathrm{NP}(\Pi_k^{\mathrm{CFL}, A}) \subseteq \mathrm{NP}(\Pi_k^{\mathrm{P}, A}) = \Sigma_{k+1}^{\mathrm{P}, A}$. $\square$

### Lemma 3 (Relativized Lower Bound via Cook–Levin Oracle Tableaux)

For every oracle $A \subseteq \{0, 1\}^*$ and every $m \ge 1$,
$$\Sigma_m^{\mathrm{P}, A} \subseteq \mathrm{L}_m(\Sigma_{m+1}^{\mathrm{CFL}, A}),$$
where $\mathrm{L}_m(\mathcal{C})$ denotes the class of languages deterministic log-space many-one reducible (without oracle access) to some language in $\mathcal{C}$.

**Proof.** Let $L \in \Sigma_m^{\mathrm{P}, A}$ over $\Sigma = \{0, 1\}$. By the quantifier characterization of the relativized polynomial hierarchy, there exist a polynomial $p(n) \ge 1$ and a deterministic polynomial-time oracle Turing machine $M$ (with oracle alphabet $\Theta = \{0, 1\}$) such that for all $x \in \{0, 1\}^*$,
$$x \in L \iff \exists y_1 \in \{0,1\}^{p(|x|)}\; \forall y_2 \in \{0,1\}^{p(|x|)}\; \cdots\; Q_m y_m \in \{0,1\}^{p(|x|)}:\; M^A(x, y_1, \dots, y_m) = 1,$$
where $Q_m = \exists$ if $m$ is odd and $Q_m = \forall$ if $m$ is even.

**Single-tape oracle machine normalization.** We replace $M$ by an equivalent deterministic single-tape oracle Turing machine $\widetilde{M}$ with:
- fixed tape layout of length $W(n) = q(n) + 2 + W_w(n)$ on inputs of length $n$:
  - cell $1$: fixed left query delimiter $\langle$;
  - cells $2, \dots, q(n)+1$: **query region** over $\Theta_q = \{0_q, 1_q, \square_q\}$ (strictly disjoint from the work alphabet $\Gamma_w$; initially all $\square_q$);
  - cell $q(n)+2$: fixed right query delimiter $\rangle$;
  - cells $q(n)+3, \dots, W(n)$: **work region** over $\Gamma_w$ (containing $\{0, 1, \$, \square_w\}$, disjoint from $\Theta_q$; initially holding $x \$ y_1 \$ \cdots \$ y_m$ followed by $\square_w$'s);
- polynomial time bound $q(n) \ge n + m(p(n) + 1) + 1$, with $W_w(n) = q(n) + 2$ (so $W(n) = 2q(n) + 4$) and exact even tableau step count $t(n) = 2 q(n)$: $\widetilde{M}$ halts (enters self-looping $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$) within $q(n)$ ordinary TM steps, where each oracle query consumes **2** stationary tableau steps (entering $q_{\mathrm{query}, b}$, then resetting the query region and entering $q_{\mathrm{yes}}$ or $q_{\mathrm{no}}$), so every run reaches $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ strictly before step $t(n)$ and loops in that state until step $t(n)$. Starting at cell $q(n)+3$, at most $q(n)$ right moves stay within $[1, 2q(n)+3] = [1, W(n)-1]$, and the query protocol stops at cell $1$ ($\langle$) on the left, so the head never reaches cell $W(n)$.
- **Oracle query protocol:** To query a string $s \in \{0, 1\}^*$ of length $\le q(n)$, let $\hat{s} \in \{0_q, 1_q\}^*$ be obtained from $s$ by replacing $0 \mapsto 0_q$ and $1 \mapsto 1_q$. The machine $\widetilde{M}$ writes $\hat{s}$ contiguously from left to right in cells $2, \dots, 1 + |s|$ (leaving cells $2 + |s|, \dots, q(n)+1$ as $\square_q$), moves its head to cell $q(n)+3$ (the left end of the work region), and enters a designated query-entry state $q_{\mathrm{enter}}$. On the next tableau step, the head stays at cell $q(n)+3$ and transitions to $q_{\mathrm{query}, b}$ (with `clear = 1` across the configuration); on the step after that, all cells in $[2, q(n)+1]$ (which hold symbols of $\Theta_q$) are reset to $\square_q$, all symbols of $\Gamma_w \cup \{\langle, \rangle\}$ remain unchanged, the head stays at cell $q(n)+3$, `clear` returns to $0$, and the state becomes $q_{\mathrm{yes}}$ (if $b=1$) or $q_{\mathrm{no}}$ (if $b=0$).

(Any multi-tape polynomial-time oracle TM $M$ running in time $p_0(n)$ is simulated by such an $\widetilde{M}$ in polynomial time $q(n) = O(p_0(n)^2 + m p(n))$: each step of $M$ is simulated by sweeping the work region to update simulated tracks and, when $M$ appends a bit $b \in \{0, 1\}$ to its query tape, walking to the first $\square_q$ in the query region and overwriting it with $b_q \in \{0_q, 1_q\}$; upon $M$ querying, $\widetilde{M}$ walks to cell $q(n)+3$ and enters $q_{\mathrm{enter}}$, preserving the exact query string and answer.)

**Tableau encoding.** Let $Q$ be the state set of $\widetilde{M}$ with $q_{\mathrm{query}}$ split into two guessed-answer states $q_{\mathrm{query}, 0}$ and $q_{\mathrm{query}, 1}$. Define the cell alphabet $\Delta = \Sigma_{\mathrm{cell}} \times \{0, 1\}$ (a symbol paired with a `clear` bit), where
$$\Sigma_{\mathrm{cell}} = \{\langle, \rangle\} \cup \Theta_q \cup \Gamma_w \cup \bigl((Q \setminus \{q_{\mathrm{query}, 0}, q_{\mathrm{query}, 1}\}) \times (\Theta_q \cup \Gamma_w \cup \{\langle, \rangle\})\bigr) \cup \bigl(\{q_{\mathrm{query}, 0}, q_{\mathrm{query}, 1}\} \times \Gamma_w\bigr).$$
For any $x \in \{0, 1\}^n$ and $y_1, \dots, y_m \in \{0, 1\}^{p(n)}$, set $L_0(n) = n + m(p(n)+1)$ and define
$$u(x, y_1, \dots, y_m) = \langle\, \square_q^{q(n)}\, \rangle\, x\, \$\, y_1\, \$\, \cdots\, \$\, y_m\, \square_w^{W_w(n) - L_0(n)} \quad (\text{length } W(n)).$$
A tableau $T$ is a string of $t(n) + 1$ blocks of length $W(n)$ in alternating orientations (recall $t(n)$ is even):
$$T = C_0^R \diamond C_1 \diamond C_2^R \diamond C_3 \diamond \cdots \diamond C_{t(n)}^R,$$
where each $C_i \in \Delta^{W(n)}$ encodes a configuration at step $i$ (with the head stored at the unique cell carrying a state pair, and `clear = 1` on every cell iff that state is $q_{\mathrm{query}, 0}$ or $q_{\mathrm{query}, 1}$). Write
$$w = u(x, y_1, \dots, y_m) \natural T.$$
(If the intermediate oracles are required to have binary alphabet $\{0, 1\}$, encode every symbol of the finite alphabet $\Sigma_{\mathrm{cell}} \cup \Delta \cup \{0, 1, \$, \langle, \rangle, 0_q, 1_q, \square_q, \square_w, \natural, \diamond\}$ by a fixed-length $c$-bit binary block; here $C_i^R$ reverses whole $c$-bit symbol blocks (not bits within a block), so finite control parses block boundaries seamlessly and all one-way NPDA stack operations and linear-time bounds remain preserved verbatim.)

**Step 3a: Verification of $\mathrm{valid}_{\mathrm{acc}}, \mathrm{valid}_{\mathrm{rej}} \in \Pi_1^{\mathrm{CFL}, A}$.**
Define $V_{\mathrm{acc}}^A$ (resp., $V_{\mathrm{rej}}^A$) as the set of well-formed strings $w = u \natural C_0^R \diamond C_1 \diamond \cdots \diamond C_{t}^R$ (with $t$ even, $|u| = |C_i| = W$ for all $i$) such that all six conditions hold:
- **(C1) Initial configuration:** For every $r \in [1, W]$, $C_0[r] = ((q_0, u[r]), 0)$ if $r = q(n) + 3$ (the start of the work region, i.e., the unique cell immediately after $\rangle$) and $C_0[r] = (u[r], 0)$ otherwise.
  *Note:* In $u$ itself, the cell immediately after $\rangle$ is uniquely identifiable by a finite automaton without counting $q(n)+3$.
- **(C2) Even-to-odd steps** ($i$ even, $0 \le i < t$): For every $r \in [1, W]$, the symbol component of $C_{i+1}[r]$ belongs to the finite local transition **relation** $\Delta_{\widetilde{M}}(C_i[r-1], C_i[r], C_i[r+1])$, using sentinel boundaries $\bot_L$ at $r = 0$ and $\bot_R$ at $r = W+1$:
  - if $C_i[r].\mathrm{clear} = 1$: $\Delta_{\widetilde{M}}$ is singleton — every symbol in $\Theta_q = \{0_q, 1_q, \square_q\}$ resets to $\square_q$, $(q_{\mathrm{query}, 1}, a)$ becomes $(q_{\mathrm{yes}}, a)$, $(q_{\mathrm{query}, 0}, a)$ becomes $(q_{\mathrm{no}}, a)$, and every symbol in $\Gamma_w \cup \{\langle, \rangle\}$ (including unmarked work-region `0` and `1`) stays unchanged. (Because $\Theta_q \cap \Gamma_w = \emptyset$, this 1-cell reset rule is completely unambiguous.)
  - if $C_i[r].\mathrm{clear} = 0$: if $C_i[r].\mathrm{sym} = (q_{\mathrm{enter}}, a)$ (with $a \in \Gamma_w$), then $\Delta_{\widetilde{M}}(l, (q_{\mathrm{enter}}, a), u') = \{(q_{\mathrm{query}, 0}, a), (q_{\mathrm{query}, 1}, a)\}$ (a stationary 2-element set; adjacent cells see a stationary head and retain their own symbols). On all other 3-cell windows, $\Delta_{\widetilde{M}}$ is the singleton standard deterministic TM update rule on the symbol components. (The `clear` bit of $C_{i+1}[r]$ is left unconstrained here, as it is enforced globally by (C6).)
- **(C3) Odd-to-even steps** ($i$ odd, $1 \le i < t$): Same rule for $C_i \to C_{i+1}$.
- **(C4) Acceptance (resp., rejection):** The unique head cell of $C_t^R$ has state $q_{\mathrm{acc}}$ (resp., $q_{\mathrm{rej}}$).
- **(C5) Oracle soundness:** For every $i \in \{0, \dots, t-1\}$ whose unique head cell has state $q_{\mathrm{query}, b_i}$ ($b_i \in \{0, 1\}$), letting $\hat{s}_i \in \{0_q, 1_q\}^*$ be the string of non-$\square_q$ symbols in the query region of $C_i$ and $s_i \in \{0, 1\}^*$ be its image under $0_q \mapsto 0, 1_q \mapsto 1$, we have $\chi^A(s_i) = b_i$.
- **(C6) Block syntax & global `clear` consistency:** Every block $C_i$ (or $C_i^R$) has the exact form $\langle\, \Theta_q^*\, \rangle\, \Gamma_w^*$ (reversed for even $i$) with **exactly one** head cell; every cell in the block has `clear = 1` iff that unique head cell has state in $\{q_{\mathrm{query}, 0}, q_{\mathrm{query}, 1}\}$; whenever `clear = 1`, the head cell is immediately adjacent to $\rangle$ on the work side (cell $q(n)+3$) and the query region contains no $\square_q$ before a symbol of $\{0_q, 1_q\}$ (i.e., $\hat{s}_i \square_q^*$ in forward order, $\square_q^* \hat{s}_i^R$ in reversed order).

We show $\overline{V_{\mathrm{acc}}^A} \in \mathrm{CFL}_T^A = \Sigma_1^{\mathrm{CFL}, A}$ (and identically $\overline{V_{\mathrm{rej}}^A} \in \Sigma_1^{\mathrm{CFL}, A}$). At $\cent$, a $T$-reduction oracle NPDA nondeterministically picks one of the following seven checks (since $\mathrm{CFL}_T^A$ is closed under finite union):
0. *Malformed outer syntax or unequal block lengths:* Checking that $w$ does not match $u \natural B_0 \diamond B_1 \diamond \cdots \diamond B_t$ with $u \in \langle\, \square_q^+\, \rangle\, \Gamma_w^+$ (so $u$ has a unique $\rangle$) and $t \ge 2$ even is pure $\mathrm{REG}$. Checking that $|u| \neq |B_0|$ or that $|B_i| \neq |B_{i+1}|$ for some $i \in \{0, \dots, t-1\}$ is pure $\mathrm{CFL}$ (nondeterministically select the adjacent pair, push one token per symbol of the first block, and pop one token per symbol of the second block, accepting iff the stack empties too early or remains nonempty at the delimiter/$\dollar$).
1. *$\neg$(C1):* While scanning $u = u[1]\cdots u[W]$, nondeterministically pick an index $r \in [1, W]$, remember $\sigma = u[r]$ and the Boolean flag `is_start` indicating whether $u[r]$ is the symbol immediately following $\rangle$ (equivalently $r = q(n) + 3$), and push one token per remaining symbol $u[r+1], \dots, u[W]$ ($W - r$ tokens). After $\natural$, pop one token per symbol of $C_0^R = C_0[W]\cdots C_0[1]$; when the stack empties, the next symbol read is $C_0[r]$. Accept iff it does not equal $((q_0, \sigma), 0)$ (when `is_start` is true) or $(\sigma, 0)$ (when `is_start` is false). This is a pure $\mathrm{CFL}$ check (no oracle queries).
2. *$\neg$(C2):* Skip to an even block $C_i^R = c_W \cdots c_1$ followed by $\diamond C_{i+1} = \diamond d_1 \cdots d_W$. Nondeterministically pick a cell $c_r$, remember its 3-cell forward neighborhood $(l, c_r, u')$ where $l$ is the symbol immediately *after* $c_r$ in $C_i^R$ (or $\bot_L$ if followed by $\diamond$, i.e., $r = 1$) and $u'$ is the symbol immediately *before* $c_r$ in $C_i^R$ (or $\bot_R$ if preceded by $\natural/\diamond$, i.e., $r = W$). Push one token for $l$ (if $l \neq \bot_L$) and one token for each subsequent symbol up to $\diamond$ (total $r - 1$ tokens). After $\diamond$, pop one token for each of $d_1, \dots, d_{r-1}$; when the stack empties, the next symbol read is $d_r = C_{i+1}[r]$. Accept iff $d_r.\mathrm{sym} \notin \Delta_{\widetilde{M}}(l, c_r, u')$. Pure $\mathrm{CFL}$.
3. *$\neg$(C3):* Skip to an odd block $C_i = c_1 \cdots c_W$ followed by $\diamond C_{i+1}^R = \diamond d_W \cdots d_1$. Pick a cell $c_r$, remember $(l, c_r, u')$ where $l$ precedes $c_r$ ($\bot_L$ if preceded by $\diamond$) and $u'$ follows $c_r$ ($\bot_R$ if followed by $\diamond$). Push one token for $u'$ (if $u' \neq \bot_R$) and one token for each remaining symbol up to $\diamond$ (total $W - r$ tokens). After $\diamond$, pop one token for each of $d_W, \dots, d_{r+1}$; when the stack empties, the next symbol read is $d_r = C_{i+1}[r]$. Accept iff $d_r.\mathrm{sym} \notin \Delta_{\widetilde{M}}(l, c_r, u')$. Pure $\mathrm{CFL}$.
4. *$\neg$(C4):* Check that the last block $C_t^R$ does not contain state $q_{\mathrm{acc}}$ (resp., $q_{\mathrm{rej}}$). Pure $\mathrm{REG}$.
5. *$\neg$(C5):* Tracking block parity $i \bmod 2$ in finite control, nondeterministically pick a block index $i \in \{0, \dots, t-1\}$:
   - *If $i$ is even ($C_i^R$ reversed):* Scan the work region of $C_i^R$ first; if a head cell with state $q_{\mathrm{query}, b_i}$ is seen, record $b_i \in \{0, 1\}$ (otherwise reject). At $\rangle$, immediately push a bottom marker $\$$ onto the stack, then skip $\square_q^*$, and push every symbol of $\{0_q, 1_q\}$ onto the stack (reject if $\square_q$ appears after a symbol of $\{0_q, 1_q\}$). At $\langle$, verify that the immediately following symbol is $\diamond$ (enforcing $i \le t - 1$, excluding the final block $C_t^R$), pop symbols off the stack and write their $\{0, 1\}$-images ($0_q \mapsto 0, 1_q \mapsto 1$) onto the query tape until popping $\$$ (producing $s_i$ in forward order, including $s_i = \lambda$ when no query bits were pushed!). Enter $q_{\mathrm{query}}$; upon receiving $q_{\mathrm{yes}}$ ($a_i = 1$) or $q_{\mathrm{no}}$ ($a_i = 0$), scan to $\dollar$ and accept iff $a_i \neq b_i$.
   - *If $i$ is odd ($C_i$ forward):* At $\langle$, read every symbol of $\{0_q, 1_q\}$ and write its $\{0, 1\}$-image ($0_q \mapsto 0, 1_q \mapsto 1$) onto the query tape until reaching $\square_q^*$ and $\rangle$ (reject if a symbol of $\{0_q, 1_q\}$ appears after $\square_q$). At $\rangle$, enter $q_{\mathrm{query}}$ and record $a_i \in \{0, 1\}$ from $q_{\mathrm{yes}}/q_{\mathrm{no}}$. Scan the work region of $C_i$ to find the head cell; if it has state $q_{\mathrm{query}, b_i}$ and $a_i \neq b_i$, scan to $\dollar$ and accept (otherwise reject).
   Note: every path makes at most one oracle query to $A$, pushes and pops at most $|s_i| \le |w|$ symbols, and halts in time $O(|w|)$ regardless of oracle $A$! (If $C_i$ fails (C6), check 6 already accepts.)
6. *$\neg$(C6):* Pure $\mathrm{REG}$ check detecting any block violating the syntax, unique-head count, global `clear` consistency (checked by comparing `clear` of adjacent cells and comparing with the head cell's state), head-at-start-of-work when `clear = 1`, or $\square_q$-before-$\{0_q, 1_q\}$ when `clear = 1`.

(To check `¬(C1)–¬(C4)` when `C_i` has invalid length or malformed `¬(C6)`, any failure triggers acceptance by check 0 or 6.) Also, when all six conditions hold, we obtain a **unique** valid tableau $T^*$ for every $(x, y_1, \dots, y_m)$: $C_0$ is uniquely fixed by (C1); by induction on $i < t$, $\Delta_{\widetilde{M}}$ uniquely determines the symbol component of every cell of $C_{i+1}$ *except* at query entry ($q_{\mathrm{enter}}$ with `clear = 0`), where the only two locally allowed head symbols are $(q_{\mathrm{query}, 0}, a)$ and $(q_{\mathrm{query}, 1}, a)$. In that case, $i + 1$ cannot equal $t$ (since (C4) requires $C_t$ to hold $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ — and in the true run of $\widetilde{M}^A$, halting occurs strictly before step $t$), so (C5) uniquely forces $b_{i+1} = \chi^A(s_{i+1})$; finally, (C6) uniquely fixes the `clear` bit of every cell of $C_{i+1}$. Thus every valid tableau encodes the exact execution of $\widetilde{M}^A$ on $(x, y_1, \dots, y_m)$ through step $t(n) = 2q(n)$, giving:
$$M^A(x, y_1, \dots, y_m) = 1 \iff \exists T:\; u(x, y_1, \dots, y_m) \natural T \in V_{\mathrm{acc}}^A \iff \forall T:\; u(x, y_1, \dots, y_m) \natural T \notin V_{\mathrm{rej}}^A.$$

**Step 3b: Log-space reduction and quantifier machine chain.**
Define the deterministic log-space computable function
$$f(x) = \langle\, \square_q^{q(|x|)}\, \rangle\, x\, \$\, \underbrace{1^{p(|x|)}\, \$\, \cdots\, \$\, 1^{p(|x|)}}_{m \text{ blocks}}\, \square_w^{W_w(|x|) - L_0(|x|)}\, \natural\, \underbrace{1^{W(|x|)} \diamond 1^{W(|x|)} \diamond \cdots \diamond 1^{W(|x|)}}_{t(|x|) + 1 \text{ blocks}}.$$
(Since $p, q, W_w, L_0, W, t$ are fixed polynomials, $f$ is trivially computable in deterministic logarithmic space using constant-many binary counters, with no oracle access.)

For each $j \in \{1, \dots, m\}$, let $\mathcal{F}_j$ be the regular language of all strings obtained from the template of $f(x)$ by replacing blocks $1, \dots, j-1$ with arbitrary strings in $\{0, 1\}^*$ (keeping blocks $j, \dots, m$ as $1^+$ and all $t+1$ tableau blocks as $1^+$, with $t \ge 2$ even). Each machine $M_j$ below is a linear-time $T$-reduction oracle NPDA that checks membership in $\mathcal{F}_j$ as it scans its input from left to right:
- On an input $z \in \mathcal{F}_j$, $M_j$ copies $z$ symbol-by-symbol onto its query tape, except that:
  - for $j < m$, it nondeterministically replaces each symbol of the $j$-th block ($1^+$) with a guessed bit in $\{0, 1\}$;
  - for $j = m$, it nondeterministically replaces each symbol of the $m$-th block ($1^+$) with a guessed bit in $\{0, 1\}$ and each symbol of every tableau block ($1^+$) with a guessed symbol in $\Delta$.
  Upon reaching $\dollar$ (via a $\lambda$-move before consuming $\dollar$, matching `1303.1717v2` line 908), $M_j$ enters $q_{\mathrm{query}}$, receives $q_{\mathrm{yes}}$ or $q_{\mathrm{no}}$, consumes $\dollar$, and accepts iff the reply is $q_{\mathrm{yes}}$. Thus on $z \in \mathcal{F}_j$, $M_j^B$ accepts iff $\exists v \in S_j(z)$ with $v \in B$, where $S_j(z)$ is the set of guessed strings emitted by $M_j$ on $z$.
- On any input $z \notin \mathcal{F}_j$, $M_j$ makes no query and immediately rejects (when defining $L_j$ directly) or accepts (when defining $\overline{L_j}$).

Define languages $L_m, L_{m-1}, \dots, L_1$ backward inductively (writing $\mathcal{Q}_j(z) = S_j(z)$):
- **If $m$ is odd:**
  - $L_m = \{ z \in \mathcal{F}_m : \exists v \in S_m(z),\; v \in V_{\mathrm{acc}}^A \}$. Since $V_{\mathrm{acc}}^A \in \Pi_1^{\mathrm{CFL}, A}$, we have $L_m \in \mathrm{CFL}_T(V_{\mathrm{acc}}^A) \subseteq \mathrm{CFL}_T(\Pi_1^{\mathrm{CFL}, A}) = \Sigma_2^{\mathrm{CFL}, A}$.
  - For $j = m-1, m-2, \dots, 1$:
    - if $j$ is even: $\overline{L_j} = \overline{\mathcal{F}_j} \cup \{ z \in \mathcal{F}_j : \exists v \in S_j(z),\; v \in \overline{L_{j+1}} \}$. Since $L_{j+1} \in \Sigma_{m+1-j}^{\mathrm{CFL}, A}$, we have $\overline{L_{j+1}} \in \Pi_{m+1-j}^{\mathrm{CFL}, A}$, so $\overline{L_j} \in \mathrm{CFL}_T(\overline{L_{j+1}}) \subseteq \Sigma_{m+2-j}^{\mathrm{CFL}, A}$ and hence $L_j \in \Pi_{m+2-j}^{\mathrm{CFL}, A}$.
    - if $j$ is odd: $L_j = \{ z \in \mathcal{F}_j : \exists v \in S_j(z),\; v \in L_{j+1} \}$. Since $L_{j+1} \in \Pi_{m+1-j}^{\mathrm{CFL}, A}$, we have $L_j \in \mathrm{CFL}_T(L_{j+1}) \subseteq \Sigma_{m+2-j}^{\mathrm{CFL}, A}$.
  - At $j = 1$ (odd): $L_1 \in \Sigma_{m+1}^{\mathrm{CFL}, A}$.
  (Check: $m = 1 \implies L_1 \in \Sigma_2^{\mathrm{CFL}, A}$; $m = 3 \implies L_3 \in \Sigma_2^{\mathrm{CFL}, A}, L_2 \in \Pi_3^{\mathrm{CFL}, A}, L_1 \in \Sigma_4^{\mathrm{CFL}, A}$.)
- **If $m$ is even:**
  - $\overline{L_m} = \overline{\mathcal{F}_m} \cup \{ z \in \mathcal{F}_m : \exists v \in S_m(z),\; v \in V_{\mathrm{rej}}^A \}$. Since $V_{\mathrm{rej}}^A \in \Pi_1^{\mathrm{CFL}, A}$, we have $\overline{L_m} \in \mathrm{CFL}_T(V_{\mathrm{rej}}^A) \subseteq \Sigma_2^{\mathrm{CFL}, A}$, hence $L_m \in \Pi_2^{\mathrm{CFL}, A}$.
  - For $j = m-1, \dots, 1$: identically, if $j$ is odd then $L_j = \{ z \in \mathcal{F}_j : \exists v \in S_j(z),\; v \in L_{j+1} \} \in \mathrm{CFL}_T(L_{j+1}) \subseteq \Sigma_{m+2-j}^{\mathrm{CFL}, A}$, and if $j$ is even then $\overline{L_j} = \overline{\mathcal{F}_j} \cup \{ z \in \mathcal{F}_j : \exists v \in S_j(z),\; v \in \overline{L_{j+1}} \} \in \mathrm{CFL}_T(\overline{L_{j+1}}) \subseteq \Sigma_{m+2-j}^{\mathrm{CFL}, A}$, hence $L_j \in \Pi_{m+2-j}^{\mathrm{CFL}, A}$.
  - At $j = 1$ (odd): $L_1 \in \Sigma_{m+1}^{\mathrm{CFL}, A}$.
  (Check: $m = 2 \implies L_2 \in \Pi_2^{\mathrm{CFL}, A}, L_1 \in \Sigma_3^{\mathrm{CFL}, A}$; $m = 4 \implies L_4 \in \Pi_2^{\mathrm{CFL}, A}, L_3 \in \Sigma_3^{\mathrm{CFL}, A}, L_2 \in \Pi_4^{\mathrm{CFL}, A}, L_1 \in \Sigma_5^{\mathrm{CFL}, A}$.)

Every $M_j$ is length-preserving on $\mathcal{F}_j$, makes at most one oracle query per computation path, and halts in linear time $O(|z|)$ regardless of its oracle. In both parities, for every $x \in \{0, 1\}^*$:
$$f(x) \in L_1 \iff \exists y_1 \in \{0,1\}^{p(|x|)}\; \forall y_2 \in \{0,1\}^{p(|x|)}\; \cdots\; Q_m y_m \in \{0,1\}^{p(|x|)}:\; M^A(x, y_1, \dots, y_m) = 1 \iff x \in L.$$
Hence $L \in \mathrm{L}_m(L_1) \subseteq \mathrm{L}_m(\Sigma_{m+1}^{\mathrm{CFL}, A})$. $\square$

### Proof of Theorem 1

(1) is Lemma 1(1). For (2), assume $\Sigma_k^{\mathrm{CFL}, A} = \Sigma_{k+1}^{\mathrm{CFL}, A}$ for some $k \ge 1$. Applying Lemma 3 (with $m = k + 1$), Lemma 1(2) (with $k+2 \ge k$), and Lemma 2 in sequence:
$$\Sigma_{k+1}^{\mathrm{P}, A} \subseteq \mathrm{L}_m(\Sigma_{k+2}^{\mathrm{CFL}, A}) = \mathrm{L}_m(\Sigma_k^{\mathrm{CFL}, A}) \subseteq \mathrm{L}_m(\Sigma_k^{\mathrm{P}, A}) = \Sigma_k^{\mathrm{P}, A},$$
where the final equality holds because deterministic log-space many-one reductions (with no oracle access) run in deterministic polynomial time and hence preserve $\Sigma_k^{\mathrm{P}, A}$. Since $\Sigma_k^{\mathrm{P}, A} \subseteq \Sigma_{k+1}^{\mathrm{P}, A}$, we obtain $\Sigma_k^{\mathrm{P}, A} = \Sigma_{k+1}^{\mathrm{P}, A}$, and thus $\mathrm{PH}^A = \Sigma_k^{\mathrm{P}, A}$. $\square$

---

## Theorem 2 (Random Oracles)

With probability $1$ (under the uniform product measure on $\{0, 1\}^{\{0,1\}^*}$), a random oracle $R \subseteq \{0, 1\}^*$ satisfies $\Sigma_k^{\mathrm{CFL}, R} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, R}$ for all $k \ge 1$; in particular, the relativized CFL hierarchy is infinite relative to almost every oracle.

**Proof.** By Rossman, Servedio, and Tan (*"An average-case depth hierarchy theorem for Boolean circuits"*, FOCS 2015; `arXiv:1504.03398v1`, Theorem `thm:random-oracle`):
> With probability $1$, a random oracle $A$ satisfies $\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}$ for all $d \in \mathbb{N}$.

For every oracle $R$ in this probability-$1$ event, $\mathrm{PH}^R$ is infinite, so by Theorem 1, $\Sigma_k^{\mathrm{CFL}, R} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, R}$ for all $k \ge 1$. $\square$

---

## Theorem 3 (Generic Oracles)

Let $G \subseteq \{0, 1\}^*$ be any **weakly $1$-generic** oracle (identifying $G$ with its characteristic sequence $\chi^G \in \{0, 1\}^\omega$ in length-lexicographical order: $G$ meets every dense $\Sigma_1^0$ set of finite binary strings $\sigma \in \{0, 1\}^*$, where density means $\forall \tau \in \{0, 1\}^*\, \exists \sigma \succeq \tau,\, \sigma \in D$). In particular, this includes every $1$-generic, $n$-generic, Cohen-generic, and arithmetically generic (Blum–Impagliazzo 1987) oracle. Then $\Sigma_k^{\mathrm{CFL}, G} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, G}$ for all $k \ge 1$; in particular, the relativized CFL hierarchy is infinite relative to $G$.

**Proof.** By Theorem 1, it suffices to show that $\Sigma_d^{\mathrm{P}, G} \subsetneq \Sigma_{d+1}^{\mathrm{P}, G}$ for every $d \ge 1$.

Fix $d \ge 1$. Using a standard self-delimiting pairing encoding $\langle i, y, 1^t \rangle$ satisfying $|\langle i, y, 1^t \rangle| > t$, define the universal $\Sigma_{d+1}^{\mathrm{P}, A}$ language
$$U_{d+1}^A = \bigl\{ \langle i, y, 1^t \rangle : \exists u_1 \in \{0,1\}^{\le t}\, \forall u_2 \in \{0,1\}^{\le t}\, \cdots\, Q_{d+1} u_{d+1} \in \{0,1\}^{\le t},\; M_i^A(y, u_1, \dots, u_{d+1}) = 1 \text{ within } t \text{ steps} \bigr\},$$
where $(M_i)_{i \ge 1}$ is a standard effective enumeration of all deterministic oracle Turing machines (with oracle alphabet $\{0, 1\}$). Clearly:
- $U_{d+1}^A \in \Sigma_{d+1}^{\mathrm{P}, A}$ for every oracle $A$, and $U_{d+1}^A$ is $\le_m^{\mathrm{P}}$-complete for $\Sigma_{d+1}^{\mathrm{P}, A}$ for every oracle $A$ (for any $L \in \Sigma_{d+1}^{\mathrm{P}, A}$ decided by some $M_i$ with witness/time bound polynomial $q(n)$, the reduction $y \mapsto \langle i, y, 1^{q(|y|)} \rangle$ runs in polynomial time).
- On any input $w = \langle i, y, 1^t \rangle$, every oracle query made during the evaluation of $U_{d+1}^A(w)$ has length at most $t < |w|$.

Similarly, enumerate all pairs $(i, r) \in \mathbb{N}^+ \times \mathbb{N}^+$ representing the clocked $\Sigma_d^{\mathrm{P}}$ predicate
$$L_{d, i, r}^A = \bigl\{ w \in \{0, 1\}^* : \exists u_1 \in \{0,1\}^{\le p_r(|w|)}\, \cdots\, Q_d u_d \in \{0,1\}^{\le p_r(|w|)}:\; M_i^A(w, u_1, \dots, u_d) = 1 \text{ within } p_r(|w|) \text{ steps} \bigr\},$$
where $p_r(n) = n^r + r$. Every language in $\Sigma_d^{\mathrm{P}, A}$ equals $L_{d, i, r}^A$ for some $(i, r) \in \mathbb{N}^+ \times \mathbb{N}^+$, and every oracle query made during evaluation of $L_{d, i, r}^A(w)$ has length at most $p_r(|w|)$.

For any finite binary string $\sigma \in \{0, 1\}^*$ (viewed as a partial oracle on the first $|\sigma|$ strings of $\{0, 1\}^*$ in length-lexicographical order), let $\ell(\sigma) \ge -1$ be the largest integer $\ell$ such that $\{0, 1\}^{\le \ell} \subseteq \mathrm{dom}(\sigma)$ (with $\{0, 1\}^{\le -1} = \emptyset$). For each $d, i, r \ge 1$, define
$$D_{d, i, r} = \bigl\{ \sigma \in \{0, 1\}^* : \exists w \in \{0, 1\}^{\le \ell(\sigma)} \text{ with } p_r(|w|) \le \ell(\sigma) \text{ and } U_{d+1}^\sigma(w) \neq L_{d, i, r}^\sigma(w) \bigr\}.$$

1. **$D_{d, i, r}$ is decidable ($\Delta_1^0$, hence $\Sigma_1^0$):** Given $\sigma$, compute $\ell(\sigma)$, iterate over the finitely many $w \in \{0, 1\}^{\le \ell(\sigma)}$ satisfying $p_r(|w|) \le \ell(\sigma)$, and evaluate the two finite bounded-quantifier trees defining $U_{d+1}^\sigma(w)$ and $L_{d, i, r}^\sigma(w)$. Every oracle query made by either computation has length at most $\max(|w|, p_r(|w|)) \le \ell(\sigma)$, hence lies in $\mathrm{dom}(\sigma)$. Thus membership in $D_{d, i, r}$ is decidable.
2. **$D_{d, i, r}$ is dense in $\{0, 1\}^*$:** Let $\tau \in \{0, 1\}^*$ be arbitrary. Under the uniform random oracle measure, $\Pr_A[A \supseteq \tau] = 2^{-|\tau|} > 0$. By Rossman–Servedio–Tan (`arXiv:1504.03398v1`, Theorem `thm:random-oracle`), $\Pr_A[\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}] = 1$. Since $U_{d+1}^A$ is complete for $\Sigma_{d+1}^{\mathrm{P}, A}$ and $L_{d, i, r}^A \in \Sigma_d^{\mathrm{P}, A}$, the event $\{U_{d+1}^A = L_{d, i, r}^A\}$ is disjoint from $\{\Sigma_d^{\mathrm{P}, A} \subsetneq \Sigma_{d+1}^{\mathrm{P}, A}\}$ and therefore has probability $0$. Hence there exist an oracle $A \supseteq \tau$ and a string $w \in \{0, 1\}^*$ with $U_{d+1}^A(w) \neq L_{d, i, r}^A(w)$. Put $m = \max(\ell(\tau) + 1, |w|, p_r(|w|))$ and let $\sigma$ be the prefix of $\chi^A$ of length $2^{m+1} - 1$ (whose domain is precisely $\{0, 1\}^{\le m}$). Every string in $\mathrm{dom}(\tau)$ has length at most $\ell(\tau) + 1 \le m$, so $|\tau| \le 2^{m+1} - 1 = |\sigma|$; since both $\tau$ and $\sigma$ are prefixes of $\chi^A$, we have $\sigma \succeq \tau$. Moreover, $\ell(\sigma) = m \ge \max(|w|, p_r(|w|))$, so $U_{d+1}^\sigma(w) = U_{d+1}^A(w) \neq L_{d, i, r}^A(w) = L_{d, i, r}^\sigma(w)$, giving $\sigma \in D_{d, i, r}$.

Because $G$ is weakly $1$-generic, for every $d, i, r \ge 1$ there exists a prefix $\sigma \prec \chi^G$ with $\sigma \in D_{d, i, r}$. Its witness $w$ satisfies $U_{d+1}^G(w) = U_{d+1}^\sigma(w) \neq L_{d, i, r}^\sigma(w) = L_{d, i, r}^G(w)$, so $U_{d+1}^G \neq L_{d, i, r}^G$. As $(i, r)$ ranges over $\mathbb{N}^+ \times \mathbb{N}^+$, this yields $U_{d+1}^G \notin \Sigma_d^{\mathrm{P}, G}$, hence $\Sigma_d^{\mathrm{P}, G} \subsetneq \Sigma_{d+1}^{\mathrm{P}, G}$ for all $d \ge 1$. Applying Theorem 1 gives $\Sigma_k^{\mathrm{CFL}, G} \subsetneq \Sigma_{k+1}^{\mathrm{CFL}, G}$ for all $k \ge 1$. $\square$

---

## Scope & Caveats

- This proof relies on one published external theorem — Rossman, Servedio, and Tan, *"An average-case depth hierarchy theorem for Boolean circuits"*, FOCS 2015 (`arXiv:1504.03398v1`, Theorem `thm:random-oracle`) — which was announced in April 2015 (two years after `arXiv:1303.1717v1`) and is explicitly cited here with its exact theorem statement.
- All oracle-relative classes use binary oracle alphabet $\Theta = \{0, 1\}$, matching `arXiv:1303.1717v2` line 1675.
- Theorem 3 covers all weakly $1$-generic oracles (hence all $1$-generic, $n$-generic, Cohen-generic, and arithmetically generic / Blum–Impagliazzo generic oracles). Infinitude of $\mathrm{PH}^G$ for Cohen-generic / weakly $1$-generic oracles is classically known (e.g., via Sipser/Yao/Håstad circuit bounds); Theorem 3 gives a short self-contained forcing deduction from `RST15` for completeness. It does not claim `sp`-generic oracles (Fenner–Fortnow–Kurtz 1996), whose forcing conditions fix infinite sparse sets.
- Does not claim $\Sigma_k^{\mathrm{CFL}, A} \neq \Pi_k^{\mathrm{CFL}, A}$ or resolve the open-ended program *"develop a full theory of relativization"*.
