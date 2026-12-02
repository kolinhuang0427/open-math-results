# Proof: Collapse of the $\mathrm{CFL}$-Lowness Hierarchy to $\mathrm{REG}$

**Target:** Tomoyuki Yamakami, *"Oracle Pushdown Automata, Nondeterministic Reducibilities, and the CFL Hierarchy over the Family of Context-Free Languages"*, `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 3.3 `Lemma \ref{lowness-result}` at `L1139–1167` and Section 7 Open Problem 6 at `L1970–1971`; extended abstract in *Proc. SOFSEM 2014*, LNCS vol. 8327, pp. 514–525, `doi:10.1007/978-3-319-04298-5_45`).

---

## Main Result

We **disprove** Yamakami's expectation (`WEB-posting-CFL-hierarchy-II-2015.tex L1166`) and completely settle the first part of Open Problem 6 (`L1970–1971`): **none** of the unresolved inclusions in `Lemma \ref{lowness-result}(1)` is proper.

**Theorem 1 (Collapse of $\mathrm{CFL}$ Lowness to $\mathrm{REG}$).**
For every language $A \subseteq \Theta^*$,
$$A \in \mathrm{low}_m(\mathrm{CFL}) \iff A \in \mathrm{REG}.$$
Consequently,
$$\mathrm{REG} = \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) = \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_m(\mathrm{CFL}) \subsetneq \mathrm{CFL},$$
and in `Lemma \ref{lowness-result}(2)`, both strict inclusions $\mathrm{low}_{btt}(\mathrm{CFL}) \subsetneq \mathrm{CFL} \cap \mathrm{coCFL}$ and $\mathrm{low}_T(\mathrm{CFL}) \subsetneq \mathrm{CFL} \cap \mathrm{coCFL}$ reduce unconditionally to $\mathrm{REG} \subsetneq \mathrm{CFL} \cap \mathrm{coCFL}$.

*(Note: Even if the input alphabet of the $m$-reduction NPDA is required to equal the oracle's own alphabet $\Theta$, the same conclusion holds for every $A \in \mathrm{CFL}$: see Corollary 4 below.)*

---

## Proof of Theorem 1

The forward inclusion $\mathrm{REG} \subseteq \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_m(\mathrm{CFL})$ is already proved in `Lemma \ref{oracle-REG}` and `Lemma \ref{lowness-result}(1)` (`L1125–1164`). It remains to show $\mathrm{low}_m(\mathrm{CFL}) \subseteq \mathrm{REG}$.

Take an arbitrary language $A \subseteq \Theta^*$ over a finite nonempty alphabet $\Theta$. If $A = \Theta^*$ or $A = \emptyset$, then $A \in \mathrm{REG}$ immediately. Assume henceforth that $\emptyset \neq A \subsetneq \Theta^*$, and fix a witness string
$$z_0 = b_1 b_2 \cdots b_r \in \Theta^* \setminus A \qquad (r = |z_0| \ge 0).$$
Choose a fresh separator symbol $\# \notin \Theta$, set $\Sigma := \Theta \cup \{\#\}$, and define the mirrored-oracle language
$$L_A := \{ u \# u^R \mid u \in A \} \subseteq \Sigma^*.$$

---

### Lemma 2 (Mirrored-Oracle Reduction).
For every language $A \subsetneq \Theta^*$, $L_A \in \mathrm{CFL}_m^A$.

*Proof.* We construct an explicit one-way $m$-reduction NPDA
$$M_A = (Q, \Sigma, \{\cent, \dollar\}, \Theta, \Gamma, \delta, q_0, Z_0, Q_{acc}, Q_{rej})$$
conforming strictly to Section 2.2 and Section 3.1 (`L522–600`) of `WEB-posting-CFL-hierarchy-II-2015.tex`:
- **States:** $Q := \{q_0, q_L, q_R, d_0, d_1, \dots, d_r, q_{acc}, q_{rej}\}$, with $Q_{acc} := \{q_{acc}\}$, $Q_{rej} := \{q_{rej}\}$, and $Q_{halt} := \{q_{acc}, q_{rej}\}$.
- **Stack alphabet:** $\Gamma := \Theta \cup \{Z_0\}$.
- **Transitions $\delta : (Q \setminus Q_{halt}) \times (\Sigma \cup \{\cent, \dollar, \lambda\}) \times \Gamma \to \mathcal{P}(Q \times \Gamma^* \times (\Theta \cup \{\lambda\}))$:**
  1. **Initial fork at $\cent$:**
     $$\delta(q_0, \cent, Z_0) := \{(d_0, Z_0, \lambda), (q_L, Z_0, \lambda)\}.$$
     (No query symbol is written on $\cent$; $\delta(q_0, \sigma, a) := \emptyset$ for all other $(\sigma, a)$.)
  2. **Branch 1 (dummy always-accepting branch outputting $z_0 \notin A$):**
     - For $0 \le i < r$: $\delta(d_i, \lambda, Z_0) := \{(d_{i+1}, Z_0, b_{i+1})\}$ (all other $(\sigma, a)$ transitions from $d_i$ are $\emptyset$, so $M_A$ executes $r$ deterministic $\lambda$-moves to reach $d_r$).
     - From $d_r$: for every $\sigma \in \Sigma$, $\delta(d_r, \sigma, Z_0) := \{(d_r, Z_0, \lambda)\}$; at $\dollar$, $\delta(d_r, \dollar, Z_0) := \{(q_{acc}, Z_0, \lambda)\}$.
  3. **Branch 2 (mirror check & copy):**
     - From $q_L$, for every $a \in \Gamma$:
       - For $\sigma \in \Theta$: $\delta(q_L, \sigma, a) := \{(q_L, \sigma a, \sigma)\}$ (push $\sigma$ onto stack and write $\sigma$ to the query tape).
       - At separator $\#$: $\delta(q_L, \#, a) := \{(q_R, a, \lambda)\}$.
       - At $\dollar$: $\delta(q_L, \dollar, a) := \{(q_{rej}, a, \lambda)\}$.
     - From $q_R$:
       - For $\sigma \in \Theta$: $\delta(q_R, \sigma, \sigma) := \{(q_R, \lambda, \lambda)\}$ (pop matching symbol), and for $a \in \Gamma \setminus \{\sigma\}$, $\delta(q_R, \sigma, a) := \{(q_{rej}, a, \lambda)\}$.
       - At separator $\#$ and any $a \in \Gamma$: $\delta(q_R, \#, a) := \{(q_{rej}, a, \lambda)\}$.
       - At $\dollar$: $\delta(q_R, \dollar, Z_0) := \{(q_{acc}, Z_0, \lambda)\}$, and for $a \in \Theta$, $\delta(q_R, \dollar, a) := \{(q_{rej}, a, \lambda)\}$.
     - All remaining transitions from $q_L, q_R$ on $\lambda$ or $\cent$ are empty ($\emptyset$).

Let us verify every requirement of `L548` and `L583–600`:
- **Well-behavedness (`L548`):** On $\cent$, $M_A$ outputs $\lambda$. On $\dollar$, every transition enters $q_{acc}$ or $q_{rej}$ without modifying the stack and writes $\lambda$.
- **Linear time bound (`L583`, `L593`):** On any input $x \in \Sigma^*$ of length $n$, Branch 1 terminates in exactly $r + n + 2$ steps, and Branch 2 uses zero $\lambda$-moves and terminates in at most $n + 2$ steps. Thus all computation paths halt within $(n + r + 2)$ steps.
- **Total multi-valued output & membership (`L596–600`):**
  - Branch 1 always accepts and outputs $z_0 \in \Theta^*$, so $ACC_{M_A}(x) \neq \emptyset$ for every $x \in \Sigma^*$.
  - Branch 2 reaches $q_{acc}$ if and only if $x = u \# v$ with $u, v \in \Theta^*$ and $v = u^R$, in which case its stack pushes $u = u_1 \cdots u_m$ (with $u_m$ on top), its query tape receives $u$, and popping $u_m, \dots, u_1$ against $v$ empties the stack down to $Z_0$ iff $v = u^R$.
  - Therefore the multi-valued output set is
    $$f_{M_A}(x) = \begin{cases} \{z_0, u\} & \text{if } x = u \# u^R \text{ for some } u \in \Theta^*, \\ \{z_0\} & \text{otherwise.} \end{cases}$$
  Since $z_0 \notin A$, we have $f_{M_A}(x) \cap A \neq \emptyset \iff x \in L_A$. Hence $L_A \in \mathrm{CFL}_m^A$. $\square$

---

### Lemma 3 (Mirror-Context-Freeness Forces Regularity).
For every nonempty language $A \subseteq \Theta^*$, if $L_A = \{ u \# u^R \mid u \in A \} \in \mathrm{CFL}$, then $A \in \mathrm{REG}$.

*Proof.* Assume $A \neq \emptyset$ and $L_A \in \mathrm{CFL}$. Since every string in $L_A$ contains $\#$, we have $\lambda \notin L_A$. Thus $L_A$ is generated by a context-free grammar $G = (V, \Sigma, R, S)$ in **Chomsky Normal Form (CNF)** with all nonterminals **useful** (both reachable from $S$ and generating at least one terminal string in $\Sigma^+$): every rule in $R$ has the form $X \to YZ$ ($Y, Z \in V$) or $X \to t$ ($t \in \Theta \cup \{\#\}$). Write $L_G(X) := \{ w \in \Sigma^+ \mid X \Rightarrow_G^* w \}$ for each $X \in V$.

**Step 1 (Unique $\#$-count partition of $V$).**
Fix any $X \in V$. Because $X$ is useful, there exist $\alpha, \beta \in \Sigma^*$ and $w_0 \in \Sigma^+$ such that $S \Rightarrow_G^* \alpha X \beta$ and $w_0 \in L_G(X)$. For every $w \in L_G(X)$, the string $\alpha w \beta \in L(G) = L_A$ contains exactly one $\#$. Hence the count $\#_{\#}(w)$ of occurrences of $\#$ in $w$ satisfies $\#_{\#}(w) = 1 - \#_{\#}(\alpha) - \#_{\#}(\beta) = \#_{\#}(w_0) \in \{0, 1\}$, independent of $w$. Thus $V$ partitions cleanly as $V = V_0 \sqcup V_1$, where:
- $V_0 := \{ X \in V \mid \forall w \in L_G(X),\; \#_{\#}(w) = 0 \}$ (derives strings in $\Theta^+$),
- $V_1 := \{ X \in V \mid \forall w \in L_G(X),\; \#_{\#}(w) = 1 \}$, with $S \in V_1$.

In any CNF production $X \to YZ$: if $X \in V_0$, then necessarily $Y, Z \in V_0$; if $X \in V_1$, then since $\#_{\#}(w_Y w_Z) = 1$, **exactly one** of $Y, Z$ belongs to $V_1$ and the other belongs to $V_0$. Every terminal rule $X \to t$ has $t \in \Theta$ if $X \in V_0$ and $t = \#$ if $X \in V_1$.

**Step 2 (Every $X \in V_0$ generates a singleton string).**
Let $X \in V_0$. Since $X$ is useful, fix $\alpha, \beta \in \Sigma^*$ with $S \Rightarrow_G^* \alpha X \beta$. Since every $w \in L_G(X) \subseteq \Theta^+$ has zero $\#$-symbols while $\alpha w \beta \in L_A$ has exactly one $\#$, the unique $\#$ lies either in $\alpha$ or in $\beta$:
- If $\alpha = \alpha_1 \# \alpha_2$ ($\alpha_1, \alpha_2, \beta \in \Theta^*$), then for every $w \in L_G(X)$ we have $\alpha_1 \# \alpha_2 w \beta \in L_A$, so $\alpha_2 w \beta = \alpha_1^R$. Because $\alpha_1, \alpha_2, \beta$ are fixed, $w$ is uniquely determined (specifically, $|w| = |\alpha_1| - |\alpha_2| - |\beta|$ and $w$ is the unique factor of $\alpha_1^R$ between prefix $\alpha_2$ and suffix $\beta$).
- Symmetrically, if $\beta = \beta_1 \# \beta_2$ ($\alpha, \beta_1, \beta_2 \in \Theta^*$), then $\alpha w \beta_1 = \beta_2^R$ uniquely determines $w$.

Since $X$ is generating ($|L_G(X)| \ge 1$), it follows that $|L_G(X)| = 1$ for every $X \in V_0$. Denote this unique terminal string by $s_X \in \Theta^+$, so $L_G(X) = \{s_X\}$, and set $M := \max_{X \in V_0} |s_X| < \infty$ (with $M := 0$ if $V_0 = \emptyset$).

**Step 3 (Collapse to a linear grammar with zero-drift cycles).**
Define the linear grammar $G_{\mathrm{lin}} = (V_1, \Sigma, R_{\mathrm{lin}}, S)$ by restricting to $V_1$ and replacing each $V_1$-production of $G$ as follows:
- $(X \to Y Z)$ with $Y \in V_0, Z \in V_1$ becomes $(X \to s_Y Z)$;
- $(X \to Y Z)$ with $Y \in V_1, Z \in V_0$ becomes $(X \to Y s_Z)$;
- $(X \to \#)$ stays $(X \to \#)$.

By Steps 1 and 2, $L(G_{\mathrm{lin}}) = L(G) = L_A$, every nonterminal $X \in V_1$ remains useful in $G_{\mathrm{lin}}$, and every rule $X \to \ell Y r$ ($X, Y \in V_1$) has $(\ell, r) \in (\Theta^{\le M} \times \{\lambda\}) \cup (\{\lambda\} \times \Theta^{\le M})$.

For any derivation path $\pi : X_0 \Rightarrow \ell_1 X_1 r_1 \Rightarrow \cdots \Rightarrow \ell_1 \cdots \ell_m X_m r_m \cdots r_1$ in $G_{\mathrm{lin}}$ ($X_i \in V_1$), define its **length imbalance**
$$\Delta(\pi) := |\ell_1 \cdots \ell_m| - |r_m \cdots r_1| = \sum_{i=1}^m (|\ell_i| - |r_i|).$$
Consider any cycle $\sigma : X \Rightarrow_{G_{\mathrm{lin}}}^* x X y$ on $X \in V_1$. Because $X$ is useful in $G_{\mathrm{lin}}$, there exist $\alpha, \beta, \gamma, \delta \in \Theta^*$ such that $S \Rightarrow_{G_{\mathrm{lin}}}^* \alpha X \beta$ and $X \Rightarrow_{G_{\mathrm{lin}}}^* \gamma \# \delta$. Then for every integer $t \ge 0$,
$$\alpha x^t \gamma \# \delta y^t \beta \in L(G_{\mathrm{lin}}) = L_A.$$
Since every string $u \# v \in L_A$ satisfies $|u| = |v|$, we have
$$|\alpha| + t|x| + |\gamma| = |\delta| + t|y| + |\beta| \qquad \forall t \ge 0.$$
Subtracting $t=0$ from $t=1$ forces $|x| = |y|$, i.e., $\Delta(\sigma) = 0$ for **every** directed cycle $\sigma$ in $G_{\mathrm{lin}}$.

Now let $D := (|V_1| - 1) M$. We claim that every derivation prefix $\pi : S \Rightarrow_{G_{\mathrm{lin}}}^* u' X v'$ satisfies $|\Delta(\pi)| \le D$. Indeed, by strong induction on the number of steps $m = |\pi|$: if $m \le |V_1| - 1$, then $|\Delta(\pi)| \le m M \le D$; if $m \ge |V_1|$, then the vertex sequence $X_0, X_1, \dots, X_m$ of length $m + 1 > |V_1|$ contains a repeated nonterminal $X_a = X_b$ ($0 \le a < b \le m$). Excising the cycle $\sigma = (X_a \Rightarrow^* \dots X_b)$ produces a strictly shorter path $\pi'$ from $S$ to $X$ with $\Delta(\pi) = \Delta(\pi') + \Delta(\sigma) = \Delta(\pi')$, so $|\Delta(\pi)| = |\Delta(\pi')| \le D$ by induction.

**Step 4 (Bounded-lag NFA recognizing $A$).**
Whenever $S = X_0 \Rightarrow \ell_1 X_1 r_1 \Rightarrow \cdots \Rightarrow u_k X_k v_k \Rightarrow^* u \# u^R$ is a valid derivation of $u \# u^R \in L_A$ in $G_{\mathrm{lin}}$ (`u_k = \ell_1 \cdots \ell_k`, `v_k = r_k \cdots r_1`), $u_k$ is a prefix of $u$, and $v_k$ is a suffix of $u^R$ so $v_k^R$ is also a prefix of $u$. Moreover, by Step 3, $|\,|u_k| - |v_k^R|\,| = |\Delta(\pi_k)| \le D$. Hence one of $u_k, v_k^R$ is a prefix of the other, and the remaining overhang string $w_k$ has length at most $D$.

We construct an NFA (with multi-symbol edges of length $\le M$ and $\lambda$-moves, which subdivide into a standard NFA over $\Theta$) $N = (Q_N, \Theta, \delta_N, q_{N,0}, \{q_{N,acc}\})$ recognizing $A$:
- **States:**
  $$Q_N := \{q_{N,acc}\} \cup \bigl( V_1 \times \{ (L, \lambda) \} \bigr) \cup \bigl( V_1 \times \{L, R\} \times \Theta^{[1, D]} \bigr), \qquad q_{N,0} := (S, L, \lambda).$$
  The intended invariant after reading prefix $p$ of input $u \in \Theta^*$ is that $N$ is in $(X, \mathrm{side}, w)$ along a derivation $S \Rightarrow_{G_{\mathrm{lin}}}^* u' X v'$ where:
  - if $\mathrm{side} = L$, then $u' = p$ and $u' = (v')^R w$;
  - if $\mathrm{side} = R$, then $(v')^R = p$ and $(v')^R = u' w$ (with $|w| \ge 1$).
  (In particular, $|p| = \max(|u'|, |v'|)$ and $w \in \Theta^{\le D}$ is the exact unread/unmatched overhang between the two cursors on $p$.)
  Every rule $X \to \ell Y r$ with $Y \in V_1$ has $|\ell| + |r| \ge 1$, hence $Y \neq X$ by Step 3 (no self-loop has zero drift); thus if $R_{\mathrm{lin}}$ has any nonterminal rule, $|V_1| \ge 2$ and $D \ge M$.
- **Transitions:** For each $X \in V_1$:
  - **Rule $X \to \#$:** $(X, L, \lambda) \xrightarrow{\lambda} q_{N,acc}$ (valid iff $w = \lambda$, meaning $u' = (v')^R = p$).
  - **Rule $X \to \ell Y r$ with $Y \in V_1$:**
    - If $\mathrm{side} = L$ (so $w \in \Theta^{\le D}$, including $w = \lambda$):
      - When $r = \lambda$ (`1 <= |\ell| <= M`): if $|w \ell| \le D$, add $(X, L, w) \xrightarrow{\ell} (Y, L, w \ell)$.
      - When $\ell = \lambda$ (`1 <= |r| <= M`): set $t := r^R$.
        - If $|t| \le |w|$ and $t$ is a prefix of $w$, say $w = t w'$: set $\mathrm{side}' := L$ and add $(X, L, w) \xrightarrow{\lambda} (Y, L, w')$.
        - If $|t| > |w|$ and $w$ is a prefix of $t$, say $t = w \cdot \mathrm{rest}$ (`1 <= |\mathrm{rest}| <= M - |w|`): if $|\mathrm{rest}| \le D$, add $(X, L, w) \xrightarrow{\mathrm{rest}} (Y, R, \mathrm{rest})$.
    - If $\mathrm{side} = R$ (so $w \in \Theta^{[1, D]}$):
      - When $\ell = \lambda$ (`1 <= |r| <= M`): set $t := r^R$; if $|w t| \le D$, add $(X, R, w) \xrightarrow{t} (Y, R, w t)$.
      - When $r = \lambda$ (`1 <= |\ell| <= M`):
        - If $|\ell| \le |w|$ and $\ell$ is a prefix of $w$, say $w = \ell w'$: set $\mathrm{side}' := L$ if $w' = \lambda$ else $R$, and add $(X, R, w) \xrightarrow{\lambda} (Y, \mathrm{side}', w')$.
        - If $|\ell| > |w|$ and $w$ is a prefix of $\ell$, say $\ell = w \cdot \mathrm{rest}$: if $|\mathrm{rest}| \le D$, add $(X, R, w) \xrightarrow{\mathrm{rest}} (Y, L, \mathrm{rest})$.

*Correctness of $N$:*
- **Soundness ($L(N) \subseteq A$):** By induction along any accepting path $(S, L, \lambda) \xrightarrow{t_1} \cdots \xrightarrow{t_m} (X_m, L, \lambda) \xrightarrow{\lambda} q_{N,acc}$ reading $u = t_1 \cdots t_m$, the transitions induce a derivation $S \Rightarrow_{G_{\mathrm{lin}}}^* u_k X_k v_k$ preserving the invariant $u_k = p_k, u_k = v_k^R w_k$ ($\mathrm{side}=L$) or $v_k^R = p_k, v_k^R = u_k w_k$ ($\mathrm{side}=R$), where $p_k = t_1 \cdots t_k$ is the consumed prefix of $u$. Indeed:
  - In $(\mathrm{side}=L, r=\lambda)$: $u_{k+1} = u_k \ell = p_k \ell = p_{k+1}$ and $u_{k+1} = v_k^R w_k \ell = v_{k+1}^R (w_k \ell)$.
  - In $(\mathrm{side}=L, \ell=\lambda)$, $t = r^R$, $v_{k+1}^R = v_k^R t$: if $w_k = t w'$, then $u_{k+1} = u_k = p_k = p_{k+1}$ and $u_{k+1} = v_k^R t w' = v_{k+1}^R w'$; if $t = w_k \cdot \mathrm{rest}$, then $v_{k+1}^R = v_k^R w_k \cdot \mathrm{rest} = u_k \cdot \mathrm{rest} = p_k \cdot \mathrm{rest} = p_{k+1}$ and $v_{k+1}^R = u_{k+1} \cdot \mathrm{rest}$.
  - The $\mathrm{side} = R$ cases are completely symmetric swapping $(u_k, \ell)$ and $(v_k^R, r^R)$.
  At the final transition $(X_m, L, \lambda) \xrightarrow{\lambda} q_{N,acc}$, we have $p_m = u$ and $w_m = \lambda$, hence $u_m = v_m^R = u$, so $u \# u^R = u_m \# v_m \in L(G_{\mathrm{lin}}) = L_A$, proving $u \in A$.
- **Completeness ($A \subseteq L(N)$):** Conversely, if $u \in A$, then $u \# u^R \in L(G_{\mathrm{lin}})$ admits a derivation $S = X_0 \Rightarrow \ell_1 X_1 r_1 \Rightarrow \cdots \Rightarrow u_m \# v_m = u \# u^R$. At every step $k \in \{0, \dots, m\}$, both $u_k$ and $v_k^R$ are prefixes of $u$, and Step 3 guarantees $|\,|u_k| - |v_k^R|\,| = |\Delta(\pi_k)| \le D$. Hence the shorter of $u_k, v_k^R$ is a prefix of the longer with difference $w_k \in \Theta^{\le D}$, matching every condition in $\delta_N$ until $(X_m, L, \lambda) \xrightarrow{\lambda} q_{N,acc}$ accepts after consuming $\max(|u_m|, |v_m^R|) = |u|$ symbols.

Since $Q_N$ is finite (size $\le 1 + |V_1|(1 + 2 \sum_{j=1}^D |\Theta|^j)$) and subdividing edges of length $\le M$ adds finitely many states, $A = L(N) \in \mathrm{REG}$. $\square$

---

### Completion of Theorem 1 & Same-Alphabet Strengthening

Suppose $A \in \mathrm{low}_m(\mathrm{CFL})$, so $\mathrm{CFL}_m^A \subseteq \mathrm{CFL}$. If $A = \emptyset$ or $A = \Theta^*$, then $A \in \mathrm{REG}$. Otherwise $\emptyset \neq A \subsetneq \Theta^*$; by Lemma 2, $L_A \in \mathrm{CFL}_m^A \subseteq \mathrm{CFL}$, and therefore by Lemma 3, $A \in \mathrm{REG}$. Hence $\mathrm{low}_m(\mathrm{CFL}) \subseteq \mathrm{REG}$. Combining this with Yamakami's `Lemma \ref{lowness-result}(1)` (`L1145`):
$$\mathrm{REG} \subseteq \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_m(\mathrm{CFL}) \subseteq \mathrm{REG}$$
forces equality across every inclusion between $\mathrm{REG}$ and $\mathrm{low}_m(\mathrm{CFL})$, while $\mathrm{REG} \subsetneq \mathrm{CFL}$ remains strict. $\square$

**Corollary 4 (Same-alphabet $m$-reduction witness).**
Even if one requires the input alphabet $\Sigma$ of the $m$-reduction NPDA to coincide with the oracle alphabet $\Theta$, every $A \in \mathrm{CFL}$ with $\mathrm{CFL}_m^A \cap \mathcal{P}(\Theta^*) \subseteq \mathrm{CFL}$ is regular.

*Proof.* If $|\Theta| = 1$, then every context-free language $A \subseteq \Theta^*$ is already regular by Parikh's theorem. If $|\Theta| \ge 2$, choose two distinct symbols $0, 1 \in \Theta$ and define the injective fixed-length homomorphism $\phi : (\Theta \cup \{\#\})^* \to \Theta^*$ by $\phi(c) := 0c$ for $c \in \Theta$ and $\phi(\#) := 11$. If $A \neq \Theta^*$, a one-way NPDA $M_{A,\mathrm{same}}$ over input alphabet $\Theta$ reads pairs of input symbols $(x_{2i-1}, x_{2i})$ on Branch 2: on $0c$ ($c \in \Theta$) in $q_L$ it pushes $c$ and outputs $c$; on $11$ it switches to $q_R$; on $0c$ in $q_R$ it pops $c$; on any malformed pair, extra $11$, odd length, or nonempty stack at $\dollar$ it enters $q_{rej}$; and Branch 1 outputs a fixed $z_0 \in \Theta^* \setminus A$. Thus $\phi(L_A) \in \mathrm{CFL}_m^A$ is a subset of $\Theta^*$. If $\phi(L_A) \in \mathrm{CFL}$, then since $\mathrm{CFL}$ is closed under inverse homomorphism, $L_A = \phi^{-1}(\phi(L_A)) \in \mathrm{CFL}$, whence $A \in \mathrm{REG}$ by Lemma 3. $\square$

---

## Remark on the Second Sentence of Open Problem 6 ($\Sigma_k^{\mathrm{CFL}}$ for $k \ge 2$)

Section 7 Open Problem 6 (`L1971`) concludes with *"Discuss the lowness property of $\sigmacfl{k}$ for any $k\geq2$."* We record two structural observations clarifying how `Theorem 1` contrasts with higher levels $\Sigma_k^{\mathrm{CFL}}$:
1. Notice first that `1303.1717` defines $\mathrm{low}_m \mathcal{C}$, $\mathrm{low}_{btt}\mathcal{C}$, and $\mathrm{low}_T \mathcal{C}$ in Section 3.3 (`L1137–1138`) only for families $\mathcal{C}$ whose relativizations $\mathcal{C}_m^A, \mathcal{C}_{btt}^A, \mathcal{C}_T^A$ are defined, and does not specify a relativization $(\Sigma_k^{\mathrm{CFL}})_m^A$ or $(\Sigma_k^{\mathrm{CFL}})_T^A$ for $k \ge 2$ (`\Sigma_k^{CFL}` itself is defined iteratively as $\mathrm{CFL}_T(\Sigma_{k-1}^{\mathrm{CFL}})$ in Section 4.1 `L1179`).
2. Unlike $\mathrm{CFL} = \Sigma_1^{\mathrm{CFL}}$, our single-witness obstruction $L_A = \{u \# u^R \mid u \in A\}$ **does not** force $A \in \mathrm{REG}$ once we move to $\Sigma_2^{\mathrm{CFL}}$: for any $A \in \mathrm{CFL}$ (e.g., $A = \{0^n 1^n \mid n \ge 1\} \in \mathrm{CFL} \setminus \mathrm{REG}$), $L_A = \{u \# u^R \mid u \in \Theta^*\} \cap (A \cdot \{\#\} \cdot \Theta^*) \in \mathrm{CFL}(2) \subseteq \mathrm{CFL}_m^{\mathrm{CFL}} \subseteq \Sigma_2^{\mathrm{CFL}}$ already belongs to $\Sigma_2^{\mathrm{CFL}}$. Under the bottom-level relativization $\Sigma_k^{\mathrm{CFL}, A} := \mathrm{CFL}_T(\dots \mathrm{CFL}_T(\mathrm{CFL}_T^A) \dots)$, every $A \in \mathrm{REG}$ remains low by `Lemma \ref{oracle-REG}`, whereas if $\Sigma_2^{\mathrm{CFL}} \subsetneq \Sigma_3^{\mathrm{CFL}}$ (a collapse of the $\mathrm{CFL}$ hierarchy at level 2 is open by Problem 3 `L1959–1960` and Corollary `PH-CFLH-collapse`), any $\mathrm{CFL}_T$-complete oracle (or any $A$ with $\mathrm{CFL}_T^A = \Sigma_2^{\mathrm{CFL}}$) fails to be low for $\Sigma_2^{\mathrm{CFL}, A}$. Under the single-step outer oracle $(\Sigma_k^{\mathrm{CFL}})_m^A := \bigcup_{B \in \Sigma_k^{\mathrm{CFL}}} \mathrm{CFL}_m^{A, B}$, `Lemma \ref{closure-operators}` (closure under inverse homomorphism) and the same $\mathrm{CFL}_m^A$ mirror witness yield $L_A \in (\Sigma_k^{\mathrm{CFL}})_m^A$, though non-regular $A \in \mathrm{CFL}$ no longer fail membership in $\Sigma_2^{\mathrm{CFL}}$ at $L_A$ alone.
