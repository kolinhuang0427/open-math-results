# Proof: $\mathrm{diftup}(M)$ is Undecidable ($\Sigma^0_1$-Complete)

We resolve the open question in Engelfriet, Maneth, and Seidl (`arXiv:1311.2400`, Section *Discussion* following `Example ex:Mthree`):
> *We do not even know whether $\mathrm{diftup}(M)$ is a decidable subset of $T_\Delta(Q \times P)^n$.*

We prove the strongest possible negative answer (**NO**): there exists a **single fixed** canonical, earliest, la-uniform, total, linear, non-deleting, unary-input proper `dtla` (`dtpla`) $M_{\mathrm{can}}$ with $|P| = 2$ look-ahead states whose set $\mathrm{diftup}(M_{\mathrm{can}}) \subseteq T_\Delta(Q_{\mathrm{can}} \times P)^2$ is **$\Sigma^0_1$-complete** (hence not decidable). We also note a 6-state strictly non-erasing reduction from PCP for the uniform membership problem.

---

## 1. Recall of Definitions (`arXiv:1311.2400`)

For a total `dtpla` $M = (Q, P, \Sigma, \Delta, A, R, \delta)$ with ordered look-ahead states $P = \{\hat{p}_1, \dots, \hat{p}_n\}$ ($n \ge 2$):
- **la-uniform:** There is $\rho : Q \to P$ such that (1) every $q(x_0)$ in $A(p)$ satisfies $\rho(q) = p$; (2a) every rule $q(a(x_1 : p_1, \dots, x_k : p_k)) \to \zeta$ satisfies $\rho(q) = \delta(a, p_1, \dots, p_k)$; (2b) every $\bar{q}(x_i)$ in $\zeta$ satisfies $\rho(\bar{q}) = p_i$; and (3) whenever $\delta(a, p_1, \dots, p_k) = \rho(q)$, a rule for $(q, a, p_1, \dots, p_k)$ is in $R$.
- **earliest:** $M$ is la-uniform and for every $q \in Q$, $\mathrm{rlabs}_M(q) := \{\mathrm{lab}(q_M(s), \varepsilon) \mid s \in \mathrm{dom}(\llbracket q \rrbracket_M)\}$ has size $\ge 2$.
- **canonical:** $M$ is earliest and $\llbracket q \rrbracket_M \neq \llbracket q' \rrbracket_M$ for all distinct $q, q' \in Q$.
- **Difference tuples:** For a $\Sigma$-context $C \in \mathcal{C}_\Sigma$ (a tree in $T_\Sigma(\{x_0\})$ with a single occurrence of $x_0$), let $\mathrm{pref}(M, C) := \bigsqcap_{i=1}^n M(C[\hat{p}_i])$ and
  $$\mathrm{diftup}(M) := \bigl\{\, (M(C[\hat{p}_1])/v, \dots, M(C[\hat{p}_n])/v) \;\big|\; C \in \mathcal{C}_\Sigma,\; v \in V_\bot(\mathrm{pref}(M, C)) \,\bigr\} \subseteq T_\Delta(Q \times P)^n.$$
  Here $v \in V_\bot(\bigsqcap \Pi)$ iff $v \in V(t)$ for all $t \in \Pi$, all proper ancestors of $v$ have the same label across $\Pi$, and at least two trees in $\Pi$ have distinct labels at $v$ (`Lemma lm:pat`).

When every symbol in $\Gamma := \Sigma \setminus \Sigma^{(0)}$ has rank $1$ and every symbol in $\Delta \setminus \Delta^{(0)}$ has rank $1$, every context $C \in \mathcal{C}_\Sigma$ is uniquely identified with a word $w \in \Gamma^*$ (writing $w(x_0)$), and each $M(w[\hat{p}_i])$ is a unary tree $f_i(w) \langle q_i(w), \hat{p}_i \rangle$ with $f_i(w) \in (\Delta^{(1)})^*$. For $P = \{p_a, p_b\}$ ($n = 2$), since $\langle q_a(w), p_a \rangle \neq \langle q_b(w), p_b \rangle$ always (as $p_a \neq p_b$), the set $V_\bot(\mathrm{pref}(M, w))$ is a singleton $\{v\}$ positioned immediately after $\mathrm{lcp}(f_a(w), f_b(w))$, so the unique difference tuple contributed by $w$ is:
$$\bigl(\, \mathrm{lcp}(f_a(w), f_b(w))^{-1} f_a(w) \langle q_a(w), p_a \rangle,\;\; \mathrm{lcp}(f_a(w), f_b(w))^{-1} f_b(w) \langle q_b(w), p_b \rangle \,\bigr). \tag{1}$$

*(Notation: for a string $u = d_1 \cdots d_\ell \in (\Delta^{(1)})^*$ and unary tree $t$, we write $u t$ for $d_1(\cdots d_\ell(t) \cdots)$.)*

---

## 2. Main Theorem (Fixed Canonical `dtpla` with $\Sigma^0_1$-Complete $\mathrm{diftup}(M_{\mathrm{can}})$)

**Theorem 1.** *There exists a fixed canonical, total, linear, non-deleting, unary-input `dtpla` $M_{\mathrm{can}}$ with $|P| = 2$ (and minimal look-ahead automaton) such that $\mathrm{diftup}(M_{\mathrm{can}})$ is $\Sigma^0_1$-complete, hence not decidable.*

### Proof

Fix any deterministic one-way-infinite (to the right) two-track Turing machine $U = (S, \Lambda, s_0, s_{\mathrm{acc}}, \tau)$ accepting a nonempty $\Sigma^0_1$-complete (undecidable c.e.) language $K \subseteq \{0, 1\}^+$, with:
- Read-only input-track alphabet $I := \{\triangleright, 0, 1, \square\}$ (cell $0$ holds $\triangleright$, cells $1, \dots, |x|$ hold $x \in \{0, 1\}^+$, and all cells $> |x|$ hold $\square$).
- Work-tape alphabet $\Lambda$ containing blank $\square$, finite state set $S$ with start state $s_0 \neq s_{\mathrm{acc}}$ and unique halting accepting state $s_{\mathrm{acc}}$ (no outgoing transitions from $s_{\mathrm{acc}}$).
- Total transition function $\tau : I \times (S \setminus \{s_{\mathrm{acc}}\}) \times \Lambda \to S \times \Lambda \times \{L, S, R\}$. (Without loss of generality, $\tau(\triangleright, s, a)$ never outputs $L$ — or if it does, our transducer treats it as an error.)
- By construction, $U$ accepts $x \in \{0, 1\}^+$ iff there exist integers $T \ge 1$ and $L \ge |x| + 1 \ge 2$ and a sequence of configurations $C_0, C_1, \dots, C_T \in \mathcal{C}^L$ over the cell alphabet
  $$\mathcal{C} := I \times \bigl(\Lambda \cup (S \times \Lambda)\bigr)$$
  such that:
  1. $C_0 = (\triangleright, \square)\, (x_1, (s_0, \square))\, (x_2, \square) \cdots (x_{|x|}, \square)\, (\square, \square)^{L - |x| - 1}$;
  2. for every $0 \le t < T$, $C_t$ contains no occurrence of $s_{\mathrm{acc}}$, contains exactly one state symbol in $S \setminus \{s_{\mathrm{acc}}\}$, has cell $0$ with input symbol $\triangleright$ and cells $1, \dots, L-1$ with input symbols in $I \setminus \{\triangleright\}$, does not step left from cell $0$ or right from cell $L - 1$, and $C_{t+1} = \mathrm{next}(C_t)$ (the deterministic one-step successor, preserving each cell's read-only input symbol);
  3. $C_T$ contains an occurrence of $s_{\mathrm{acc}}$.

  *(Note: Since $\mathrm{next}$ preserves each cell's input symbol, $C_T$ automatically has input-track projection $\triangleright x \square^{L - |x| - 1}$. Also, since $s_{\mathrm{acc}}$ has no outgoing transitions, $T$ is uniquely the halting step.)*

#### Construction of the unminimized `dtpla` $M_U$

- **Input alphabet:** $\Sigma = \Gamma^{(1)} \cup \{a^{(0)}, b^{(0)}\}$, where $\Gamma := \mathcal{C} \cup \{\#, \$, \#_{\mathrm{end}}\}$ (all symbols disjoint).
- **Output alphabet:** $\Delta = (\Delta^{(1)}) \cup \{\#_a^{(0)}, \#_b^{(0)}\}$, where
  $$\Delta^{(1)} := \mathcal{C} \cup \{\#, \mathrm{bit}_0, \mathrm{bit}_1, E, F_a, F_b\}$$
  with $\mathcal{C}, \{\#\}, \{\mathrm{bit}_0, \mathrm{bit}_1\}, \{E\}, \{F_a\}, \{F_b\}$ pairwise disjoint.
- **Look-ahead automaton:** $P = \{p_a, p_b\}$ (ordered $\hat{p}_1 = p_a, \hat{p}_2 = p_b$), with $\delta(a) = p_a$, $\delta(b) = p_b$, and $\delta(\gamma, p_x) = p_x$ for all $\gamma \in \Gamma$ and $x \in \{a, b\}$. Thus $\mathrm{dom}(p_a) = \Gamma^* a$ and $\mathrm{dom}(p_b) = \Gamma^* b$.
- **States:** $Q = Q_a \sqcup Q_b$ with la-map $\rho(q) = p_a$ for $q \in Q_a$ and $\rho(q) = p_b$ for $q \in Q_b$.
  Every $q \in Q_a$ has the leaf rule $q(a) \to \#_a$, and every $q \in Q_b$ has the leaf rule $q(b) \to \#_b$.
- **Axioms:** $A(p_a) = q_a^{\mathrm{init}}(x_0)$ and $A(p_b) = q_b^{\mathrm{init}}(x_0)$.
- **Error and end states (for $x \in \{a, b\}$):**
  - $q_x^{\mathrm{err}}(\gamma(x_1 : p_x)) \to E(q_x^{\mathrm{err}}(x_1))$ for all $\gamma \in \Gamma$.
  - $q_x^{\mathrm{end}}(\gamma(x_1 : p_x)) \to F_x(q_x^{\mathrm{err}}(x_1))$ for all $\gamma \in \Gamma$.
  *(Critically, NO other rule in $M_U$ ever emits $F_a$ or $F_b$.)*

#### Branch $Q_a$ (computes $\mathrm{next}(C_0)\#\cdots\#\mathrm{next}(C_{T-1})\#\mathrm{bit}(x)$)

1. **Configuration-stepping states** $q_a^{\mathrm{cfg}}(\mathit{prev}, \mathit{curr}, h)$ for $\mathit{prev}, \mathit{curr} \in \mathcal{C} \cup \{\bot\}$ and $h \in \{0, 1\}$, with $q_a^{\mathrm{init}} := q_a^{\mathrm{cfg}}(\bot, \bot, 0)$:
   - On cell $c = (r, w) \in \mathcal{C}$:
     - If $c$ carries $s_{\mathrm{acc}}$, go to $q_a^{\mathrm{err}}$ emitting $E$.
     - Let $h' := h + \mathbf{1}[w \in S \times \Lambda]$. If $h' > 1$, go to $q_a^{\mathrm{err}}$ emitting $E$.
     - If $(\mathit{prev}, \mathit{curr}) = (\bot, \bot)$: if $r = \triangleright$, emit $\varepsilon$ and go to $q_a^{\mathrm{cfg}}(\bot, c, h')$; else go to $q_a^{\mathrm{err}}$ emitting $E$.
     - If $r = \triangleright$ (not at cell $0$): go to $q_a^{\mathrm{err}}$ emitting $E$.
     - If $\mathit{prev} = \bot$ and $\mathit{curr} = c_0 \neq \bot$: if $c_0$ carries a state whose $\tau$-move is $L$, go to $q_a^{\mathrm{err}}$ emitting $E$; otherwise emit $\mathrm{next}_{\mathrm{left}}(c_0, c)$ and go to $q_a^{\mathrm{cfg}}(c_0, c, h')$.
     - If $\mathit{prev} \neq \bot$ and $\mathit{curr} \neq \bot$: emit $\mathrm{next}_{\mathrm{mid}}(\mathit{prev}, \mathit{curr}, c)$ and go to $q_a^{\mathrm{cfg}}(\mathit{curr}, c, h')$.
   - On delimiter $\gamma \in \{\#, \$\}$:
     - If $\mathit{prev} \neq \bot$ (so $|C_t| \ge 2$), $h = 1$, and $\mathit{curr}$ does not carry a state whose $\tau$-move is $R$: emit $\mathrm{next}_{\mathrm{right}}(\mathit{prev}, \mathit{curr})\,\#$, and go to $q_a^{\mathrm{cfg}}(\bot, \bot, 0)$ if $\gamma = \#$, or to $q_a^{\mathrm{fin}}(0, 0)$ if $\gamma = \$$.
     - Otherwise go to $q_a^{\mathrm{err}}$ emitting $E$.
   - On $\#_{\mathrm{end}}$: go to $q_a^{\mathrm{err}}$ emitting $E$.

   Here $\mathrm{next}_{\mathrm{left}}(c_0, c_1)$, $\mathrm{next}_{\mathrm{mid}}(c_{j-1}, c_j, c_{j+1})$, and $\mathrm{next}_{\mathrm{right}}(c_{L-2}, c_{L-1})$ compute the exact updated cell at position $0$, $j$, and $L - 1$ respectively, preserving the cell's read-only input symbol (uniquely well-defined because $h = 1$ ensures at most one of $c_0, \dots, c_{L-1}$ carries a state). Thus on any valid non-final configuration $C_t \in \mathcal{C}^L$ ($L \ge 2$) followed by $\gamma \in \{\#, \$\}$, the emitted string is exactly $\mathrm{next}(C_t)\,\#$ of length $L + 1$.

2. **Final-configuration states** $q_a^{\mathrm{fin}}(\phi, \alpha)$ for $\phi \in \{0, 1, 2, 3\}$ and $\alpha \in \{0, 1\}$:
   - On cell $c = (r, w) \in \mathcal{C}$, let $\alpha' := 1$ if $\alpha = 1$ or $w$ carries $s_{\mathrm{acc}}$, else $0$:
     - $\phi = 0$: if $r = \triangleright$, emit $\varepsilon$ and go to $q_a^{\mathrm{fin}}(1, \alpha')$; else $E, q_a^{\mathrm{err}}$.
     - $\phi = 1$: if $r \in \{0, 1\}$, emit $\mathrm{bit}_r$ and go to $q_a^{\mathrm{fin}}(2, \alpha')$; else $E, q_a^{\mathrm{err}}$.
     - $\phi = 2$: if $r \in \{0, 1\}$, emit $\mathrm{bit}_r$ and go to $q_a^{\mathrm{fin}}(2, \alpha')$; if $r = \square$, emit $\varepsilon$ and go to $q_a^{\mathrm{fin}}(3, \alpha')$; else $E, q_a^{\mathrm{err}}$.
     - $\phi = 3$: if $r = \square$, emit $\varepsilon$ and go to $q_a^{\mathrm{fin}}(3, \alpha')$; else $E, q_a^{\mathrm{err}}$.
   - On $\#_{\mathrm{end}}$: if $\phi \in \{2, 3\}$ and $\alpha = 1$, emit $\varepsilon$ and go to $q_a^{\mathrm{end}}$; else emit $E$ and go to $q_a^{\mathrm{err}}$.
   - On $\#, \$$: emit $E$ and go to $q_a^{\mathrm{err}}$.

#### Branch $Q_b$ (skips valid $C_0$, copies $C_1\#\cdots\#C_{T-1}\#C_T\#$)

1. **Initial-configuration checker** $q_b^{\mathrm{c0}}(\phi)$ for $\phi \in \{0, 1, 2, 3\}$, with $q_b^{\mathrm{init}} := q_b^{\mathrm{c0}}(0)$:
   - $\phi = 0$: on $(\triangleright, \square)$, emit $\varepsilon$, go to $q_b^{\mathrm{c0}}(1)$.
   - $\phi = 1$: on $(r, (s_0, \square))$ with $r \in \{0, 1\}$, emit $\varepsilon$, go to $q_b^{\mathrm{c0}}(2)$.
   - $\phi = 2$: on $(r, \square)$ with $r \in \{0, 1\}$, emit $\varepsilon$, stay $2$; on $(\square, \square)$, emit $\varepsilon$, go to $3$; on $\#$, emit $\varepsilon$, go to $q_b^{\mathrm{copy}}$; on $\$$, emit $\varepsilon$, go to $q_b^{\mathrm{last}}$.
   - $\phi = 3$: on $(\square, \square)$, emit $\varepsilon$, stay $3$; on $\#$, emit $\varepsilon$, go to $q_b^{\mathrm{copy}}$; on $\$$, emit $\varepsilon$, go to $q_b^{\mathrm{last}}$.
   - All other transitions: emit $E$ and go to $q_b^{\mathrm{err}}$.
2. **Copy state** $q_b^{\mathrm{copy}}$: on $c \in \mathcal{C}$, emit $c$ (stay); on $\#$, emit $\#$ (stay); on $\$$, emit $\#$ and go to $q_b^{\mathrm{last}}$; on $\#_{\mathrm{end}}$, emit $E$ and go to $q_b^{\mathrm{err}}$.
3. **Last-configuration copy state** $q_b^{\mathrm{last}}$: on $c \in \mathcal{C}$, emit $c$ (stay); on $\#_{\mathrm{end}}$, emit $\#$ and go to $q_b^{\mathrm{end}}$; on $\#, \$$, emit $E$ and go to $q_b^{\mathrm{err}}$.

#### Properties of $M_U$ and Canonical Quotient $M_{\mathrm{can}}$

1. **la-uniform, total, linear, non-deleting, proper:** Immediate from the transition table (`|P| = 2`, every unary rule uses $x_1$ exactly once, every rule matching $\rho(q)$ is defined).
2. **Earliest:** For every $q \in Q_x$ ($x \in \{a, b\}$), $q(x) = \#_x \in \mathrm{rlabs}(q)$. Moreover, every state $q \in Q_x$ has at least one unary rule whose RHS has root $E$ or $F_x$ (for $q_x^{\mathrm{end}}$), both distinct from $\#_x$. Hence $|\mathrm{rlabs}_{M_U}(q)| \ge 2$ for every $q \in Q$.
3. **Canonicalization preserves $q_a^{\mathrm{end}}, q_b^{\mathrm{end}}$ as singletons:** Let $M_{\mathrm{can}}$ be obtained from $M_U$ by restricting to reachable states and merging semantically equivalent states ($\llbracket q \rrbracket_{M_U} = \llbracket q' \rrbracket_{M_U}$).
   - Since $K \neq \emptyset$, take any $x_0 \in K$ with valid accepting history $w_0$; running $M_U$ on $w_0 a$ and $w_0 b$ reaches $q_a^{\mathrm{end}}$ and $q_b^{\mathrm{end}}$ respectively.
   - Because $q_a^{\mathrm{end}}$ is the **unique** state in $Q_a$ emitting root $F_a$ on $\Gamma$ (and $Q_a, Q_b$ have disjoint domains $\Gamma^* a \cap \Gamma^* b = \emptyset$), $[q_a^{\mathrm{end}}] = \{q_a^{\mathrm{end}}\}$ is a singleton equivalence class. Symmetrically, $[q_b^{\mathrm{end}}] = \{q_b^{\mathrm{end}}\}$ is a singleton.
   - Merging equivalent states preserves `la-uniform`, `total`, `earliest`, `linear`, `non-deleting`, and $\llbracket M_{\mathrm{can}} \rrbracket = \llbracket M_U \rrbracket$, and leaves $M_{\mathrm{can}}(w[p_x])$ identical to $M_U(w[p_x])$ up to replacing leaf label $\langle q, p_x \rangle$ by $\langle [q], p_x \rangle$.
   - The look-ahead automaton $P = \{p_a, p_b\}$ is minimal because $M_{\mathrm{can}}(a) = \#_a \neq \#_b = M_{\mathrm{can}}(b)$ (in fact, every tree in $\mathrm{ran}(M_{\mathrm{can}}|_{\Gamma^* a})$ ends in leaf $\#_a$, whereas every tree in $\mathrm{ran}(M_{\mathrm{can}}|_{\Gamma^* b})$ ends in leaf $\#_b$).

#### Exact Reduction: $x \in K \iff \bar{t}_x \in \mathrm{diftup}(M_{\mathrm{can}})$

For any $x \in \{0, 1\}^+$, let $\mathrm{bit}(x) \in \{\mathrm{bit}_0, \mathrm{bit}_1\}^+$ be obtained by replacing $0 \mapsto \mathrm{bit}_0, 1 \mapsto \mathrm{bit}_1$, and define the computable map:
$$\bar{t}_x := \bigl(\, \mathrm{bit}(x)\,\langle [q_a^{\mathrm{end}}], p_a \rangle,\;\; \langle [q_b^{\mathrm{end}}], p_b \rangle \,\bigr) \in T_\Delta(Q_{\mathrm{can}} \times P)^2.$$

- **($\Rightarrow$)** Suppose $x \in K$. Let $C_0, \dots, C_T$ ($T \ge 1$, $|C_t| = L \ge |x| + 1 \ge 2$) be a valid accepting computation history of $U$ on $x$, and set
  $$w := C_0 \# C_1 \# \cdots \# C_{T-1} \$ C_T \#_{\mathrm{end}} \in \Gamma^+.$$
  (When $T = 1$, $w = C_0 \$ C_1 \#_{\mathrm{end}}$.) By construction:
  - $f_a(w) = \mathrm{next}(C_0)\,\#\,\mathrm{next}(C_1)\,\#\cdots\#\,\mathrm{next}(C_{T-1})\,\#\,\mathrm{bit}(x)$ and $q_a(w) = q_a^{\mathrm{end}}$.
  - $f_b(w) = C_1\,\#\,C_2\,\#\cdots\#\,C_T\,\#$ and $q_b(w) = q_b^{\mathrm{end}}$.
  Since $\mathrm{next}(C_t) = C_{t+1}$ for all $0 \le t < T$, we have $f_a(w) = f_b(w)\,\mathrm{bit}(x)$, so $\mathrm{lcp}(f_a(w), f_b(w)) = f_b(w)$. By (1) and singletonness of $[q_a^{\mathrm{end}}], [q_b^{\mathrm{end}}]$, the difference tuple at $w$ is exactly $\bar{t}_x \in \mathrm{diftup}(M_{\mathrm{can}})$.

- **($\Leftarrow$)** Suppose $\bar{t}_x \in \mathrm{diftup}(M_{\mathrm{can}})$. By (1) and the fact that $[q_a^{\mathrm{end}}]$ and $[q_b^{\mathrm{end}}]$ are singletons, there exists a word $w \in \Gamma^*$ such that:
  1. $q_a(w) = q_a^{\mathrm{end}}$ and $q_b(w) = q_b^{\mathrm{end}}$, and
  2. $f_a(w) = z\,\mathrm{bit}(x)$ and $f_b(w) = z$ for some $z \in (\Delta^{(1)})^*$, i.e., $f_a(w) = f_b(w)\,\mathrm{bit}(x)$.

  Because $q_a^{\mathrm{end}}$ is only entered from $q_a^{\mathrm{fin}}(\phi, 1)$ ($\phi \in \{2, 3\}$) on $\#_{\mathrm{end}}$ and can never be re-entered, and $q_a^{\mathrm{fin}}$ is only entered from $q_a^{\mathrm{cfg}}$ on $\$$ (and never exits to $q_a^{\mathrm{cfg}}$), $w$ must have the unique form
  $$w = C_0 \# C_1 \# \cdots \# C_{T-1} \$ C_T \#_{\mathrm{end}}$$
  with $T \ge 1$, every $C_t \in \mathcal{C}^+$ of length $\ge 2$, each $C_0, \dots, C_{T-1}$ satisfying condition (2) above (verified by $q_a^{\mathrm{cfg}}$), and $C_T$ containing $s_{\mathrm{acc}}$ with input-track projection $\triangleright x' \square^*$ for some $x' \in \{0, 1\}^+$ (verified by $q_a^{\mathrm{fin}}$). Moreover, because $q_b(w) = q_b^{\mathrm{end}}$ and $q_b^{\mathrm{c0}}$ accepts only valid initial configurations, $C_0$ satisfies condition (1) above for some $x_0 \in \{0, 1\}^+$.

  Then $f_a(w) = f_b(w)\,\mathrm{bit}(x)$ reads:
  $$\mathrm{next}(C_0)\,\#\cdots\#\,\mathrm{next}(C_{T-1})\,\#\,\mathrm{bit}(x') = C_1\,\#\cdots\#\,C_T\,\#\,\mathrm{bit}(x).$$
  Because $\mathcal{C}$, $\{\#\}$, and $\{\mathrm{bit}_0, \mathrm{bit}_1\}$ are pairwise disjoint, equating the two strings yields $\mathrm{bit}(x') = \mathrm{bit}(x)$ (so $x' = x$) and $\mathrm{next}(C_t) = C_{t+1}$ for every $0 \le t < T$. Since $\mathrm{next}$ preserves each cell's read-only input symbol, the input-track projection of $C_0$ equals that of $C_T$, so $x_0 = x$. Hence $C_0, \dots, C_T$ is a valid accepting computation history of $U$ on $x$, proving $x \in K$.

Finally, $\mathrm{diftup}(M_{\mathrm{can}})$ is clearly in $\Sigma^0_1$ (given $\bar{t}$, dovetail over all contexts $C \in \mathcal{C}_\Sigma$ and check whether $\bar{t} \in \mathrm{diftup}(M_{\mathrm{can}}(C[\hat{p}_1]), \dots, M_{\mathrm{can}}(C[\hat{p}_n]))$). Since $K$ is $\Sigma^0_1$-complete and many-one reduces to $\mathrm{diftup}(M_{\mathrm{can}})$ via the computable map $x \mapsto \bar{t}_x$, $\mathrm{diftup}(M_{\mathrm{can}})$ is **$\Sigma^0_1$-complete** and hence undecidable. $\square$

---

## 3. Corollary: Uniform Membership Remains $\Sigma^0_1$-Complete for Strictly Non-Erasing `dtpla`s

**Proposition 2.** *Given a canonical, total, strictly linear, **non-erasing**, unary-input `dtpla` $M$ with $|P| = 2$ and a pair $\bar{t} \in T_\Delta(Q \times P)^2$, deciding whether $\bar{t} \in \mathrm{diftup}(M)$ is $\Sigma^0_1$-complete.*

### Proof
Given a PCP instance $(u_1, v_1), \dots, (u_m, v_m)$ with $u_i, v_i \in \{0, 1\}^+$, let $\Sigma = \{1^{(1)}, \dots, m^{(1)}, \$^{(1)}, a^{(0)}, b^{(0)}\}$, $\Delta = \{0^{(1)}, 1^{(1)}, E_a^{(1)}, E_b^{(1)}, F_a^{(1)}, F_b^{(1)}, \#_a^{(0)}, \#_b^{(0)}\}$, $P = \{p_a, p_b\}$ with $\delta(a)=p_a, \delta(b)=p_b, \delta(\gamma, p_x) = p_x$, and $Q = \{q_a^0, q_a, q_a^{\mathrm{err}}, q_b^0, q_b, q_b^{\mathrm{err}}\}$ with $A(p_x) = q_x^0(x_0)$ and $q_x(x) \to \#_x$ for all $q_x \in Q_x$:
- $q_a^0(i(x_1 : p_a)) \to u_i(q_a(x_1))$, $q_a(i(x_1 : p_a)) \to u_i(q_a(x_1))$ for all $i \in \{1, \dots, m\}$;
- $q_a^0(\$(x_1 : p_a)) \to F_a(q_a^{\mathrm{err}}(x_1))$, $q_a(\$(x_1 : p_a)) \to E_a(q_a^{\mathrm{err}}(x_1))$, $q_a^{\mathrm{err}}(\gamma(x_1 : p_a)) \to E_a(q_a^{\mathrm{err}}(x_1))$ for all $\gamma \in \Sigma^{(1)}$;
- symmetrically for $Q_b$ with $v_i$, $E_b$, and $F_b$.

Every rule produces at least one symbol in $\Delta^{(1)}$ (strictly non-erasing) and uses $x_1$ once (strictly linear). Every state is earliest ($\mathrm{rlabs}(q_x^0) \supseteq \{\#_x, F_x\}$ and $\mathrm{rlabs}(q_x), \mathrm{rlabs}(q_x^{\mathrm{err}}) \supseteq \{\#_x, E_x\}$), reachable (on $x_0$, $1(x_0)$, and $\$(x_0)$), and pairwise inequivalent: $q_x^0$ and $q_x$ are distinguished on $\$(x)$ (emitting $F_x \neq E_x$), while $q_x$ and $q_x^{\mathrm{err}}$ are distinguished on $i(x)$ (since $u_i, v_i \in \{0, 1\}^+$ and $E_x \notin \{0, 1\}$), and $q_x^0$ and $q_x^{\mathrm{err}}$ are distinguished on $\$(x)$ (since $F_x \neq E_x$). Hence $M$ is canonical (and $P = \{p_a, p_b\}$ is minimal because $M(a) = \#_a \neq \#_b = M(b)$).
Then:
- $C = x_0$ gives $(\langle q_a^0, p_a\rangle, \langle q_b^0, p_b\rangle) \neq (\langle q_a, p_a\rangle, \langle q_b, p_b\rangle)$.
- $C = w \in \{1, \dots, m\}^+$ gives $(\mathrm{lcp}^{-1} u(w) \langle q_a, p_a\rangle, \mathrm{lcp}^{-1} v(w) \langle q_b, p_b\rangle)$, which equals $(\langle q_a, p_a\rangle, \langle q_b, p_b\rangle)$ iff $u(w) = v(w)$.
- Any $C$ containing $\$$ puts both states in $q_a^{\mathrm{err}}, q_b^{\mathrm{err}}$, never $(q_a, q_b)$.

Hence $(\langle q_a, p_a\rangle, \langle q_b, p_b\rangle) \in \mathrm{diftup}(M)$ iff the PCP instance has a nonempty solution. $\square$
