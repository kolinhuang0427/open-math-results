# Proof: Infinite Pushdown-Alphabet Hierarchy for $m$-State Deterministic Pushdown Automata over a Binary Alphabet

- **Target:** `targets/masopust-1208.5002-dpda-alphabet-hierarchy` (`arXiv:1208.5002v1`, §5 ll. 214–216 & Abstract ll. 35–37).
- **Verdict:** **SETTLED (YES)** — For **every** integer $m \ge 1$ and $n \ge 1$,
  $$(m, n)\text{-DPDA} \;\subsetneq\; (m, n+1)\text{-DPDA},$$
  and for every $m \ge 1$ and $n \ge 0$,
  $$(m, n)\text{-niDPDA} \;\subsetneq\; (m, n+1)\text{-niDPDA},$$
  with explicit **binary** witness languages over $\Sigma = \{a, b\}$.

---

## 1. Conventions (Matching `arXiv:1208.5002v1` §2)

Following `masopust.tex` (ll. 45–51, 181–188), a deterministic pushdown automaton (DPDA) is $M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ where:
- $Q$ is finite, $\Sigma = \{a, b\}$, $\Gamma$ is finite, $q_0 \in Q$, $Z_0 \in \Gamma$, $F \subseteq Q$;
- $\delta : Q \times \Gamma \times (\Sigma \cup \{\varepsilon\}) \to \mathcal{P}(Q \times \Gamma^*)$ satisfies $|\delta(q, A, x)| \le 1$ for all $(q, A, x)$, and whenever $\delta(q, A, \varepsilon) \neq \emptyset$, we have $\delta(q, A, x) = \emptyset$ for all $x \in \Sigma$;
- configurations are $(q, \gamma, \sigma) \in Q \times \Gamma^* \times \Sigma^*$ with top of stack on the **rightmost** symbol of $\gamma$: $(q, \gamma A, x\sigma) \vdash (p, \gamma w, \sigma)$ whenever $(p, w) \in \delta(q, A, x)$;
- $L(M) = \{w \in \Sigma^* \mid (q_0, Z_0, w) \vdash^* (f, \varepsilon, \varepsilon) \text{ for some } f \in F\}$.

Notice arbitrary $\varepsilon$-transitions and arbitrary finite push strings $w \in \Gamma^*$ are permitted, and once the stack is empty ($\varepsilon$) no further transition is applicable. Denote by $(m, n)\text{-DPDA}$ (resp. $(m, n)\text{-niDPDA}$) the class of languages accepted by DPDAs with $|Q| \le m$ and $|\Gamma| \le n$ (resp. $|\Gamma| - |\Sigma| \le n$).

---

## 2. Upper Bound: Explicit Binary Witness Languages in $(m, n+1)\text{-DPDA}$

For $m = 1$, Masopust (`arXiv:1208.5002v1` Theorem 1 & Theorem 2) proved $n\text{-SDPDA} = n\text{-SRPDA} \subsetneq (n+1)\text{-SDPDA}$ via binary witnesses $L_1 = \{a\}$ and $L_k = \{b^i a \mid 1 \le i \le k - 1\}$ ($k \ge 2$). Under the single-initial-symbol $Z_0 \in \Gamma$ convention of Definition 3:
- Since $(1, n)\text{-DPDA} \subseteq n\text{-SDPDA}$ (viewing $Z_0$ as the initial stack string $\alpha = Z_0$, and noting that for any nonempty language accepted by a $1$-state DPDA we must have $F = \{q_0\}$), Masopust's Lemma 2 (ll. 103–116) gives $L_{n+1} \notin (1, n)\text{-DPDA}$ for every $n \ge 1$.
- Conversely, Masopust's Lemma 1 automaton $M_{n+1}$ (ll. 94–99; identical to $M_{1, n+1}$ in Lemma 3, ll. 154–161) uses a single initial symbol $Z_0 = X_0 \in \Gamma$, $1$ state, and $n + 1$ pushdown symbols to accept $L_{n+1}$ for every $n \ge 1$. (Directly for $n = 1$, $L_2 = \{ba\} \notin (1, 1)\text{-DPDA}$ because from $(q_0, Z_0)$, an $\varepsilon$-move either pops $Z_0$ and accepts $\varepsilon \notin L_2$ or stays/grows infinitely without reading input, popping $Z_0$ on $b$ accepts $b \notin L_2$, keeping $Z_0$ on $b$ treats $ba$ and $bba$ identically, and pushing $Z_0^r$ ($r \ge 2$) on $b$ either leaves $Z_0^{r-1} \neq \varepsilon$ after $ba$ or, if $a$ pops $Z_0$, leaves $ba \notin L(M)$.)

Fix any **$m \ge 2$** and **$n \ge 1$**. Set
$$N := m(n + 1) - 1 = mn + (m - 1) > mn.$$
We construct a binary DPDA $M_{m, n+1} = (Q, \{a, b\}, \Gamma, \delta, q_0, X_0, F)$ with $|Q| = m$ states and $|\Gamma| = n + 1$ stack symbols:
- $Q := \{q_0, q_1, \dots, q_{m-1}\}$, $F := \{q_{m-1}\}$, initial state $q_0$;
- $\Gamma := \{X_0, X_1, \dots, X_n\}$, initial stack symbol $Z_0 := X_0$.
- Enumerate the $N = m(n + 1) - 1$ pairs in $(Q \times \Gamma) \setminus \{(q_{m-1}, X_0)\}$ in the order $P_0, P_1, \dots, P_{N-1}$:
  $$P_j := (q_j, X_0) \quad (0 \le j \le m - 2), \qquad P_{(m-1) + (\ell - 1)m + j} := (q_j, X_\ell) \quad (1 \le \ell \le n,\; 0 \le j \le m - 1).$$
  Observe $P_0 = (q_0, X_0)$, $P_{N-1} = (q_{m-1}, X_n)$, and $(q_{m-1}, X_0)$ is omitted from the list.
- Define $\delta$ (no $\varepsilon$-transitions; omitted triples are $\emptyset$):
  1. **Slope-$(k+1)$ push on $a$:** For each $k \in \{0, 1, \dots, N - 1\}$ with $P_k = (q, X)$,
     $$\delta(q, X, a) := \{(q, X_0^{k+1} X)\}.$$
     (Because top-of-stack is rightmost, $X$ remains on top while $k + 1$ copies of $X_0$ are pushed beneath $X$.)
  2. **Prefix/transition chain on $b$:**
     - For $0 \le k \le m - 3$, with $P_k = (q_k, X_0)$ and $P_{k+1} = (q_{k+1}, X_0)$: $\delta(q_k, X_0, b) := \{(q_{k+1}, X_0)\}$.
     - At $k = m - 2$, with $P_{m-2} = (q_{m-2}, X_0)$ and $P_{m-1} = (q_0, X_1)$: $\delta(q_{m-2}, X_0, b) := \{(q_0, X_0 X_1)\}$ (pushing $X_1$ on top of $X_0$).
     - For $m - 1 \le k \le N - 2$, with $P_k = (q, X)$ and $P_{k+1} = (q', X')$: $\delta(q, X, b) := \{(q', X')\}$.
     - At $k = N - 1$, with $P_{N-1} = (q_{m-1}, X_n)$: $\delta(q_{m-1}, X_n, b) := \{(q_{m-1}, \varepsilon)\}$ (popping $X_n$).
  3. **Counter pop on $b$:**
     $$\delta(q_{m-1}, X_0, b) := \{(q_{m-1}, \varepsilon)\}.$$

Set $L^*_{m, n+1} := L(M_{m, n+1}) \subseteq \{a, b\}^*$. By construction, $L^*_{m, n+1} \in (m, n+1)\text{-DPDA}$ (and in fact is realtime).

### Lemma 1 (Exact $b^k a^r b^s$ Slice of $L^*_{m, n+1}$)
For every $k \in \{0, 1, \dots, N - 1\}$, every $r \ge 1$, and every $s \ge 0$,
$$b^k a^r b^s \in L^*_{m, n+1} \quad \Longleftrightarrow \quad s = (N + 1 - k) + (k + 1)r.$$

**Proof.**
Starting from $(q_0, X_0) = P_0$:
- Reading $b^k$ ($0 \le k \le N - 1$) walks deterministically $P_0 \to P_1 \to \dots \to P_k$:
  - if $0 \le k \le m - 2$, the configuration is $(q_k, X_0)$ (stack height $1$);
  - if $m - 1 \le k \le N - 1$, $P_k = (q, X_\ell)$ ($\ell \ge 1$) and the stack is $X_0 X_\ell$ (height $2$).
- Reading $a^r$ ($r \ge 1$) at $P_k = (q, X)$ applies rule (1) $r$ times, keeping $P_k = (q, X)$ and inserting $(k+1)r$ copies of $X_0$ beneath $X$, so the stack becomes $X_0^{1 + (k+1)r}$ if $k \le m - 2$, and $X_0^{1 + (k+1)r} X_\ell$ if $k \ge m - 1$.
- Now read $b^s$:
  - The first $N - k$ copies of $b$ walk deterministically $P_k \to P_{k+1} \to \dots \to P_{N-1} \to (q_{m-1}, X_0^{1 + (k+1)r})$. (In detail: if $k \le m - 2$, step $P_{m-2} \to P_{m-1}$ pushes $X_1$ above $X_0^{1 + (k+1)r}$, steps $P_{m-1} \to \dots \to P_{N-1}$ update the top symbol without altering the $X_0^{1 + (k+1)r}$ prefix beneath it, and step $P_{N-1} \to (q_{m-1}, \varepsilon)$ pops $X_n$.) Throughout these $N - k$ steps, the stack has length $\ge 1 + (k+1)r \ge 2$, and after $N - k$ steps the stack is $X_0^{1 + (k+1)r} \neq \varepsilon$.
  - From $(q_{m-1}, X_0^{1 + (k+1)r})$, rule (3) pops one $X_0$ per $b$ while staying in $q_{m-1} \in F$. Thus the stack becomes empty ($\varepsilon$) if and only if the remaining suffix has length $s - (N - k) = 1 + (k+1)r$, i.e., $s = (N + 1 - k) + (k + 1)r$. $\blacksquare$

---

## 3. Lower Bound: No $(m, n)$-DPDA Can Accept $L^*_{m, n+1}$

### Lemma 2 (Valley-Pumping Slope Bound for Arbitrary $(m, n)$-DPDAs)
Let $M = (Q, \{a, b\}, \Gamma, \delta, q_0, Z_0, F)$ be **any** DPDA (with arbitrary $\varepsilon$-transitions and push lengths) accepting $L^*_{m, n+1}$. Then $|Q| \cdot |\Gamma| \ge N$.

**Proof.**
For each $k \in \{0, 1, \dots, N - 1\}$, set $C_k := N + 1 - k$. Consider the unique deterministic computation of $M$ on the infinite input $b^k a^\omega$.
1. Because $b^k a^r b^{C_k + (k+1)r} \in L(M)$ for every $r \ge 1$, $M$ cannot block, empty its stack, or enter an **infinite $\varepsilon$-computation** (an infinite consecutive sequence of $\varepsilon$-transitions, whether bounded or stack-growing) at any point while consuming $b^k a^\omega$: otherwise only finitely many $a$'s could ever be read, contradicting $b^k a^r b^{C_k + (k+1)r} \in L(M)$ for larger $r$.
2. Let $(p_0, \sigma_0), (p_1, \sigma_1), (p_2, \sigma_2), \dots$ be the sequence of atomic configurations (each step $t \to t+1$ executing one transition in $\delta$ on $\varepsilon$ or $a$) starting immediately after the $k$-th $b$ is consumed ($t = 0$, before any trailing $\varepsilon$-moves or $a$-reads; if $k = 0$, $(p_0, \sigma_0) = (q_0, Z_0)$). By Step 1, $|\sigma_t| \ge 1$ for all $t \ge 0$, and if $r(t) \ge 0$ denotes the number of $a$-inputs consumed strictly before step $t$, then $r(t) \to \infty$ as $t \to \infty$ (with each value $r \ge 0$ assumed at only finitely many steps $t$).
3. We claim $\lim_{t \to \infty} |\sigma_t| = \infty$. Suppose for contradiction that there exists $H \ge 1$ such that $|\sigma_t| \le H$ for infinitely many $t$. Since only finitely many steps $t$ have $r(t) = 0$ (Step 1), infinitely many steps $t$ satisfy both $|\sigma_t| \le H$ and $r(t) \ge 1$. Because $Q \times \Gamma^{\le H}$ is finite, by pigeonhole there exist two indices $t_1 < t_2$ with $r(t_1) \ge 1$ and $(p_{t_1}, \sigma_{t_1}) = (p_{t_2}, \sigma_{t_2})$. Moreover $r(t_1) < r(t_2)$: if $r(t_1) = r(t_2)$, then steps $t_1, t_1+1, \dots, t_2 - 1$ would all be $\varepsilon$-transitions, so determinism would repeat this $\varepsilon$-cycle infinitely without ever reading another $a$, contradicting Step 1. Writing $r_1 := r(t_1) \ge 1$ and $r_2 := r(t_2) > r_1$, because $M$ has consumed $b^k a^{r_1}$ up to step $t_1$ and $b^k a^{r_2}$ up to step $t_2$ and reached the identical atomic configuration $(p_{t_1}, \sigma_{t_1}) = (p_{t_2}, \sigma_{t_2})$, deterministic execution of all subsequent $\varepsilon$-moves and the suffix $b^{C_k + (k+1)r_1}$ yields identical outcomes from $t_1$ and $t_2$. Since $b^k a^{r_1} b^{C_k + (k+1)r_1} \in L(M)$, this forces $b^k a^{r_2} b^{C_k + (k+1)r_1} \in L(M)$, contradicting Lemma 1 ($k + 1 \ge 1$ and $r_2 > r_1$). Hence $\lim_{t \to \infty} |\sigma_t| = \infty$.
4. Define $t \ge 0$ to be a **valley** if $|\sigma_{t'}| > |\sigma_t|$ for all $t' > t$. Because $\lim_{t \to \infty} |\sigma_t| = \infty$, for every $H \ge |\sigma_0|$ the index $\tau(H) := \max\{t \ge 0 \mid |\sigma_t| \le H\}$ is a finite valley, so there are infinitely many valleys with strictly increasing stack heights.
5. By pigeonhole on $Q \times \Gamma$, there exists a pair $(q_k^*, X_k^*) \in Q \times \Gamma$ occurring at infinitely many valleys on $b^k a^\omega$. Let $v_1 < v_2$ be the first two valleys on $b^k a^\omega$ where $(p_v, \mathrm{top}(\sigma_v)) = (q_k^*, X_k^*)$.
6. Write $\sigma_{v_1} = \gamma_0 X_k^*$ (where $\gamma_0 \in \Gamma^*$ has length $|\sigma_{v_1}| - 1 \ge 0$). Because $v_1$ is a valley ($|\sigma_t| > |\sigma_{v_1}|$ for all $t > v_1$), every step $t \ge v_1$ has stack $\gamma_0 \tau_t$ with $|\tau_t| \ge 1$ (and $|\tau_t| \ge 2$ for all $t > v_1$); thus $\gamma_0$ is never read or popped for $t \ge v_1$. Consequently, the entire future relative computation $(\,(p_{v_1 + d}, \tau_{v_1 + d}),\, r(v_1+d) - r(v_1)\,)_{d \ge 0}$ on $a^\omega$ depends **exclusively** on $(q_k^*, X_k^*)$. In particular, an index $v_1 + d$ ($d > 0$) is a valley of the full run if and only if $|\tau_{v_1 + d'}| > |\tau_{v_1 + d}|$ for all $d' > d$, so the offset $d_k := v_2 - v_1 \ge 1$, the stack growth $\Delta_k := |\sigma_{v_2}| - |\sigma_{v_1}| \ge 1$, the inserted string $\alpha_k \in \Gamma^{\Delta_k}$ satisfying $\sigma_{v_2} = \gamma_0 \alpha_k X_k^*$, and the number $p_k := r(v_2) - r(v_1)$ of $a$-inputs consumed between $v_1$ and $v_2$ are all **uniquely determined by $(q_k^*, X_k^*)$ alone**, independent of $k$ and $\gamma_0$. Furthermore $p_k \ge 1$: if $p_k = 0$, the $d_k$-step segment from $v_1$ to $v_2$ consists solely of $\varepsilon$-transitions starting from $(q_k^*, X_k^*)$ without touching below $X_k^*$; determinism and the valley isolation $|\tau_{v_1+d}| \ge 2$ ($d > 0$) would then force $M$ to repeat the same relative $\varepsilon$-segment infinitely from $(q_k^*, \gamma_0 \alpha_k^u X_k^*)$ for all $u \ge 1$ without ever reading another $a$, contradicting Step 1.
7. Let $r_0(k) := r(v_1) \ge 0$. By induction on $u \ge 0$, we verify two claims for the run on $b^k a^\omega$: (a) at step $v_1 + u d_k$, $r(v_1 + u d_k) = r_0(k) + u p_k$ and the atomic configuration is $(q_k^*, \gamma_0 \alpha_k^u X_k^*)$; and (b) $v_1 + u d_k$ is itself a valley. For $u = 0$ this holds by definition of $v_1$. Assuming (a)–(b) at $u$, since $|\sigma_t| > |\sigma_{v_1 + u d_k}|$ for all $t > v_1 + u d_k$, the bottom prefix $\gamma_0 \alpha_k^u$ is never accessed from step $v_1 + u d_k$ onward; hence the next $d_k$ atomic steps replay the exact relative segment from $(q_k^*, X_k^*)$ to $(q_k^*, \alpha_k X_k^*)$, consuming $p_k$ copies of $a$ and reaching $(q_k^*, \gamma_0 \alpha_k^{u+1} X_k^*)$ at step $v_1 + (u+1)d_k$. Moreover, for every $t > v_1 + (u+1)d_k$, the relative computation from $(q_k^*, X_k^*)$ at $v_1 + u d_k$ has $|\sigma_t| - |\gamma_0 \alpha_k^u| = |\sigma_{t - u d_k}| - |\gamma_0| > |\sigma_{v_2}| - |\gamma_0| = 1 + \Delta_k$ (since $v_2$ is a valley), so $|\sigma_t| > |\gamma_0 \alpha_k^{u+1} X_k^*| = |\sigma_{v_1 + (u+1)d_k}|$, proving $v_1 + (u+1)d_k$ is a valley.
   Now fix any $u \ge 1$ (so $r_0(k) + u p_k \ge 1$) and consider feeding the finite prefix $b^k a^{r_0(k) + u p_k}$ followed by $b^s$ ($s \ge 0$). In the run on $b^k a^\omega$, the atomic steps strictly between reading the $(r_0(k) + u p_k)$-th $a$ and reaching $v_1 + u d_k$ are all $\varepsilon$-transitions; by DPDA $\varepsilon$-exclusivity, $M$ executes these exact same $\varepsilon$-transitions on $b^k a^{r_0(k) + u p_k} b^s$ before inspecting the first $b$, reaching $(q_k^*, \gamma_0 \alpha_k^u X_k^*)$ at step $v_1 + u d_k$. Next:
   - if $\delta(q_k^*, X_k^*, \varepsilon) = \emptyset$, $M$ is already ready to read the first $b$ in $(q_{\mathrm{wait}}, \gamma_0 \alpha_k^u \beta_k)$ with $q_{\mathrm{wait}} := q_k^*$ and $\beta_k := X_k^*$;
   - if $\delta(q_k^*, X_k^*, \varepsilon) \neq \emptyset$, then on $b^k a^\omega$ all $\varepsilon$-moves immediately following step $v_1 + u d_k$ until the next $a$-reading configuration satisfy $|\sigma_t| > |\gamma_0 \alpha_k^u X_k^*|$ strictly (because $v_1 + u d_k$ is a valley!) and terminate in finitely many steps (Step 1). By DPDA $\varepsilon$-exclusivity, $M$ executes the exact same $\varepsilon$-chain regardless of whether the next input symbol is $a$ or $b$, never touching $\gamma_0 \alpha_k^u$ and reaching a fixed non-$\varepsilon$ configuration $(q_{\mathrm{wait}}, \gamma_0 \alpha_k^u \beta_k)$ with $|\beta_k| \ge 2$.
   In both cases, $(q_{\mathrm{wait}}, \beta_k)$ depends **only on $(q_k^*, X_k^*)$**, and for all $u \ge 1$,
   $$(q_0, Z_0) \xRightarrow{b^k a^{r_0(k) + u p_k}} (q_{\mathrm{wait}}, \gamma_0 \alpha_k^u \beta_k).$$
8. For every $u \ge 1$, set $s(u) := C_k + (k + 1)(r_0(k) + u p_k)$. Because $r_0(k) + u p_k \ge 1$, Lemma 1 implies $b^k a^{r_0(k) + u p_k} b^{s(u)} \in L(M)$, whereas $b^k a^{r_0(k) + u p_k} b^{s'} \notin L(M)$ for all $s' \neq s(u)$. Since a DPDA has no end-of-input marker and halts immediately upon reaching an empty stack, the unique deterministic run on $b^\omega$ starting from $(q_{\mathrm{wait}}, \gamma_0 \alpha_k^u \beta_k)$ must empty the stack after consuming **precisely $s(u)$** copies of $b$ (entering $F$ at empty stack, and never emptying the stack after fewer than $s(u)$ copies of $b$ nor blocking/entering an infinite $\varepsilon$-computation before $s(u)$). In particular, $M$ must first completely pop $\beta_k$ (without touching $\gamma_0 \alpha_k^u$) after consuming some finite number $c_0 \ge 0$ of $b$'s, arriving at the top of $\gamma_0 \alpha_k^u$ at the exact atomic step where $\beta_k$ becomes empty in a state $q_{\mathrm{enter}} \in Q$ (both $c_0$ and $q_{\mathrm{enter}}$ depend only on $(q_k^*, X_k^*)$, since no transition inspects the symbol below $\beta_k$ before $\beta_k$ is popped).
9. On $b^\omega$, define the partial block-popping map on $Q$ relative to $\alpha_k$: starting from $(q, \alpha_k)$ (without touching anything below $\alpha_k$), execute all deterministic $\varepsilon$- and $b$-transitions and halt at the **first** atomic step at which $\alpha_k$ becomes completely empty; let $f_k(q) \in Q$ be the state at that instant (if ever reached) and $d_k(q) \ge 0$ be the number of $b$'s consumed. Because $\alpha_k$ is fixed and identical across all $u$ copies, every $\varepsilon$- and $b$-step prior to completely popping an $\alpha_k$-block depends only on $(q, \alpha_k)$ and never inspects the stack beneath that block. Along the orbit $q^{(0)} := q_{\mathrm{enter}}$, $q^{(j+1)} := f_k(q^{(j)})$, every $q^{(j)}$ must be defined (since $M$ empties $\gamma_0 \alpha_k^u \beta_k$ for arbitrarily large $u$). Because $|Q| < \infty$, $(q^{(j)})_{j \ge 0}$ is eventually periodic with preperiod $u_0 \ge 0$ and period $t_k \ge 1$ ($u_0 + t_k \le |Q|$), and one period consumes $D_k := \sum_{j=u_0}^{u_0 + t_k - 1} d_k(q^{(j)})$ copies of $b$. Notice $(f_k, d_k, u_0, t_k, D_k)$ depend **exclusively on $(q_k^*, X_k^*)$**.
10. For every $u \ge u_0 + t_k$, replacing $u$ by $u + t_k$ preserves the initial $\beta_k$-pop ($c_0$ $b$'s, arriving at $(q^{(0)}, \gamma_0 \alpha_k^{u+t_k})$) and then pops $u + t_k$ copies of $\alpha_k$, which inserts one full period of $t_k$ blocks $(q^{(u_0)}, \dots, q^{(u_0 + t_k - 1)})$ (consuming $D_k$ copies of $b$) and reaches $\gamma_0$ in the exact same state $q^{(u)}$ (whether $\gamma_0 \neq \varepsilon$ or $\gamma_0 = \varepsilon$; in the latter case, popping the final $\alpha_k$ immediately empties the stack in state $q^{(u)} \in F$, after which no further transitions apply). Thus the unique stack-emptying count $s(u)$ satisfies
    $$s(u + t_k) - s(u) = D_k.$$
    Equating this with $s(u + t_k) - s(u) = (k + 1) \cdot t_k \cdot p_k$ from Step 8 gives
    $$(k + 1) \cdot t_k \cdot p_k = D_k \quad \implies \quad k + 1 = \frac{D_k}{t_k \cdot p_k}.$$
    Because the right-hand side depends **only on the pair $(q_k^*, X_k^*) \in Q \times \Gamma$**, the map $k \mapsto (q_k^*, X_k^*)$ from $\{0, 1, \dots, N - 1\}$ into $Q \times \Gamma$ must be injective. Therefore $|Q| \cdot |\Gamma| \ge N$. $\blacksquare$

---

## 4. Main Theorem

### Theorem 1 (Infinite Binary Pushdown-Alphabet Hierarchy for $(m, n)$-DPDA and $(m, n)$-niDPDA)
1. For every $m \ge 1$ and $n \ge 1$,
   $$(m, n)\text{-DPDA} \;\subsetneq\; (m, n+1)\text{-DPDA}$$
   with binary witness languages over $\Sigma = \{a, b\}$.
2. For every $m \ge 1$ and $n \ge 0$,
   $$(m, n)\text{-niDPDA} \;\subsetneq\; (m, n+1)\text{-niDPDA}$$
   with binary witness languages over $\Sigma = \{a, b\}$.

**Proof.**
1. For $m = 1$, this follows from Masopust (`arXiv:1208.5002v1` Theorems 1–2 and Lemmas 1–2, using $L_{n+1} = \{b^k a \mid 1 \le k \le n\}$ with single initial symbol $Z_0 = X_0$ in $M_{n+1}$). For $m \ge 2$ and $n \ge 1$, Lemma 1 gives $L^*_{m, n+1} \in (m, n+1)\text{-DPDA}$ over $\Sigma = \{a, b\}$. If $L^*_{m, n+1} \in (m, n)\text{-DPDA}$, Lemma 2 would require $mn \ge |Q| \cdot |\Gamma| \ge N = m(n+1) - 1 = mn + m - 1 \ge mn + 1$, contradiction. Thus $L^*_{m, n+1} \in (m, n+1)\text{-DPDA} \setminus (m, n)\text{-DPDA}$.
2. Under Masopust's Definition 4 (`masopust.tex` l. 186, matching Theorems 3 & 5), an $n$-non-input-pushdown-alphabet-limited DPDA satisfies $|\Gamma| - |\Sigma| \le n$, which for fixed binary $\Sigma = \{a, b\}$ ($|\Sigma| = 2$) is equivalent to $|\Gamma| \le n + 2$. Taking binary witnesses $K_{m, n} := L^*_{m, n+3}$ ($m \ge 2$) and $K_{1, n} := L_{n+3} = \{b^k a \mid 1 \le k \le n+2\}$ ($m = 1$) gives $K_{m, n} \in (m, n+1)\text{-niDPDA} \setminus (m, n)\text{-niDPDA}$ for all $m \ge 1, n \ge 0$. (Moreover, since $|\Gamma| = n + 3 \ge 3 > 2$, renaming $X_0 := a, X_1 := b$ in $M_{m, n+3}$ and $M_{n+3}$ ensures $\Sigma \subseteq \Gamma$ as well, so the separation also holds under the stricter $|\Gamma \setminus \Sigma| \le n$ convention.) $\blacksquare$
