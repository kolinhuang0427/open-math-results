# Proof of $\mathrm{1P} \not\subseteq \mathrm{1NPD}$ (Resolving `arXiv:2611.20999v1` §7, Open Problem 2)

## Theorem

Let $\Sigma = \{a, b, c\}$ and let $L_{\mathrm{eq}} := \{a^i b^i c^i \mid i \in \mathbb{N}\} \subseteq \Sigma^*$, with constant language family
$$
\mathcal{L}_{\mathrm{eq}} := \bigl\{ \bigl(L_{\mathrm{eq}},\, \Sigma^* \setminus L_{\mathrm{eq}}\bigr) \bigr\}_{n \in \mathbb{N}}.
$$
Then $\mathcal{L}_{\mathrm{eq}} \in \mathrm{1P}$ and $\mathcal{L}_{\mathrm{eq}} \notin \mathrm{1NPD}$ (in fact, $\mathcal{L}_{\mathrm{eq}}$ is not solvable by any family $\{N_n\}_{n \in \mathbb{N}}$ of `1npda`'s regardless of stack-state complexity bound $s(n)$). Hence $\mathrm{1P} \not\subseteq \mathrm{1NPD}$, answering Open Problem 2 of `arXiv:2611.20999v1` §7 (`L1870`) in the affirmative.

---

## 1. Proof that $\mathcal{L}_{\mathrm{eq}} \notin \mathrm{1NPD}$

Assume for contradiction that $\mathcal{L}_{\mathrm{eq}} \in \mathrm{1NPD}$, witnessed by a family $\{N_n\}_{n \in \mathbb{N}}$ of `1npda`s of polynomial stack-state complexity. In particular, the single `1npda` $N_0$ has finite state set $Q_0$, finite stack alphabet $\Gamma_0$, stack-state complexity $s_0 = |Q_0| |\Gamma_0^{\le e_0}|$, and recognizes $L(N_0) = L_{\mathrm{eq}}$. By standard equivalence between `1npda`s (`L607–609`) and context-free grammars (pushing at most $e_0$ symbols per step, with endmarkers $\rhd, \lhd$ handled by fixing initial/final rules), $L_{\mathrm{eq}}$ would be a context-free language.

By Bar-Hillel's pumping lemma for context-free languages (or directly by **Lemma 6.3** `pumping-1npda` of `arXiv:2611.20999v1` `L1747–1749`, choosing $k \ge s_0^2 \cdot 2^{s_0 \log s_0 + 1}$ so $|a^k b^k c^k| = 3k \ge s_0^2 \cdot 2^{s_0 \log s_0 + 1}$), the string $w = a^k b^k c^k \in L_{\mathrm{eq}}$ admits a factorization $w = x y z u v$ with $|yu| \ge 1$ such that $x y^t z u^t v \in L_{\mathrm{eq}}$ for every $t \in \mathbb{N}$. Taking $t = 2$:
- If either $y$ or $u$ contains two distinct letters from $\{a, b, c\}$, then $x y^2 z u^2 v$ contains an out-of-order pair ($ba$, $ca$, or $cb$) and hence $x y^2 z u^2 v \notin a^* b^* c^* \supseteq L_{\mathrm{eq}}$.
- Otherwise each of $y$ and $u$ is monochromatic (a power of a single letter in $\{a,b,c\}$). Since $|yu| \ge 1$, $y$ and $u$ together contain occurrences of at most two distinct letters of $\{a,b,c\}$, so at least one letter retains count $k$ in $xy^2 z u^2 v$ while at least one other letter has count $> k$. Thus $x y^2 z u^2 v \notin L_{\mathrm{eq}}$.

In either case $x y^2 z u^2 v \notin L_{\mathrm{eq}}$, a contradiction. Therefore $\mathcal{L}_{\mathrm{eq}} \notin \mathrm{1NPD}$.

---

## 2. Explicit Constant-Size `1pfa` Witnessing $\mathcal{L}_{\mathrm{eq}} \in \mathrm{1P}$

For any $w \in \Sigma^*$:
- If $w = a^i b^j c^k \in a^* b^* c^*$, observe that
  $$
  \Delta(i,j,k) \;:=\; 1 - 2\bigl[(i - j)^2 + (j - k)^2\bigr] \;=\; \underbrace{(1 + 4ij + 4jk)}_{\text{positive terms}} \;-\; \underbrace{2\bigl(i^2 + 2j^2 + k^2\bigr)}_{\text{negative terms}}
  $$
  satisfies $\Delta(i,j,k) = 1 > 0$ if $i = j = k$, and $\Delta(i,j,k) \le -1 < 0$ otherwise (since $i,j,k \in \mathbb{Z}$ implies $(i-j)^2 + (j-k)^2 \ge 1$ whenever $(i,j,k)$ are not all equal).
- Using $m^2 = 2\binom{m}{2} + m$, we rewrite the negative sum as
  $$
  2(i^2 + 2j^2 + k^2) \;=\; 2i + 4\binom{i}{2} + 4j + 8\binom{j}{2} + 2k + 4\binom{k}{2},
  $$
  whose coefficients sum to $2 + 4 + 4 + 8 + 2 + 4 = 24$. The positive sum $1 + 4ij + 4jk$ has coefficients summing to $1 + 4 + 4 = 9$, padded by $15$ dummy rejecting weight to $24$.

We construct a **single constant-size `1pfa`** $M = (Q, \Sigma, \nu_{\mathrm{ini}}, \{M_\sigma\}_{\sigma \in \Sigma \cup \{\rhd,\lhd\}}, Q_{\mathrm{acc}}, Q_{\mathrm{rej}})$ (`|Q| = 65`, no $\lambda$-moves, halting at $\lhd$) with:
- Initial distribution $\nu_{\mathrm{ini}} = e_{q_{\mathrm{init}}}$, accepting set $Q_{\mathrm{acc}} = \{q_{\mathrm{acc}}\}$, rejecting set $Q_{\mathrm{rej}} = \{q_{\mathrm{rej}}\}$.
- Halting/sink states: $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ self-loop with probability $1$ on all symbols $\{\rhd, a, b, c, \lhd\}$; $q_{\mathrm{dead\_rej}}$ self-loops with probability $1$ on $\{\rhd, a, b, c\}$ and moves to $q_{\mathrm{rej}}$ with probability $1$ on $\lhd$.
- Initial split on $\rhd$: $q_{\mathrm{init}}$ transitions to the component entry states with weights `1/48` to `P1_a`, `1/12 = 4/48` to `Pab_a0`, `1/12 = 4/48` to `Pbc_a0`, `5/16 = 15/48` directly to `q_dead_rej` (`Pdummy`), `1/24 = 2/48` to `Na1_a0`, `1/12 = 4/48` to `Na2_a0`, `1/12 = 4/48` to `Nb1_a0`, `1/6 = 8/48` to `Nb2_a0`, `1/24 = 2/48` to `Nc1_a0`, `1/12 = 4/48` to `Nc2_a0` (sum $= 48/48 = 1$; all other states self-loop with probability $1$ on $\rhd$).
- Shared negative-failure tracker `neg_fail_{a,b,c}`: advances monotonically on `a -> b -> c` with probability $1$ (`neg_fail_a` loops on `a`, moves to `neg_fail_b` on `b`, `neg_fail_c` on `c`; `neg_fail_b` sends `a -> q_dead_rej`, loops on `b`, moves to `neg_fail_c` on `c`; `neg_fail_c` sends `a, b -> q_dead_rej`, loops on `c`), and on $\lhd$ moves with probability $1$ to $q_{\mathrm{acc}}$.

### Exact Component Transitions (across $\{a, b, c, \lhd\}$)
Every component tracks the $a \le b \le c$ phase monotonically, sending any out-of-order transition (`b -> a`, `c -> a`, `c -> b`) with probability $1$ to `q_dead_rej`, and splitting surviving probability by $1/2$ on every in-order letter:
1. **`P1` (`3` states `P1_{a,b,c}`):** On $\mathrm{ph} \in \{a,b,c\}$ and $\sigma \in \{a,b,c\}$ with $\sigma \ge \mathrm{ph}$, `P1_{ph}` transitions $\tfrac{1}{2}\mathrm{P1}_{\sigma} + \tfrac{1}{2} q_{\mathrm{dead\_rej}}$; on $\lhd$, every `P1_{ph}` transitions with probability $1$ to $q_{\mathrm{acc}}$.
2. **`Pab` (`5` states `Pab_{a0, a1, b1, b2, c2}`):**
   - `a0`: on `a` $\to \tfrac{1}{2}\mathrm{a0} + \tfrac{1}{2}\mathrm{a1}$; on `b, c` $\to q_{\mathrm{dead\_rej}}$; on $\lhd \to q_{\mathrm{rej}}$.
   - `a1`: on `a` $\to \tfrac{1}{2}\mathrm{a1} + \tfrac{1}{2}q_{\mathrm{dead\_rej}}$; on `b` $\to \tfrac{1}{2}\mathrm{b1} + \tfrac{1}{2}\mathrm{b2}$; on `c` $\to q_{\mathrm{dead\_rej}}$; on $\lhd \to q_{\mathrm{rej}}$.
   - `b1`: on `b` $\to \tfrac{1}{2}\mathrm{b1} + \tfrac{1}{2}\mathrm{b2}$; on `c` $\to q_{\mathrm{dead\_rej}}$; on $\lhd \to q_{\mathrm{rej}}$.
   - `b2`: on `b` $\to \tfrac{1}{2}\mathrm{b2} + \tfrac{1}{2}q_{\mathrm{dead\_rej}}$; on `c` $\to \tfrac{1}{2}\mathrm{c2} + \tfrac{1}{2}q_{\mathrm{dead\_rej}}$; on $\lhd \to q_{\mathrm{acc}}$.
   - `c2`: on `c` $\to \tfrac{1}{2}\mathrm{c2} + \tfrac{1}{2}q_{\mathrm{dead\_rej}}$; on $\lhd \to q_{\mathrm{acc}}$.
3. **`Pbc` (`5` states `Pbc_{a0, b0, b1, c1, c2}`):** Symmetrically skips `a` (`a0` on `a` $\to \tfrac{1}{2}\mathrm{a0} + \tfrac{1}{2}q_{\mathrm{dead\_rej}}$, on `b` $\to \tfrac{1}{2}\mathrm{b0} + \tfrac{1}{2}\mathrm{b1}$, on `c` $\to q_{\mathrm{dead\_rej}}$, on $\lhd \to q_{\mathrm{rej}}$), picks one `b` (`b0 -> b1`) and one `c` (`b1/c1 -> c2`), and accepts from `c2` on $\lhd \to q_{\mathrm{acc}}$ (other states on $\lhd \to q_{\mathrm{rej}}$).
4. **Negative $t$-pick counters `N_{\alpha, t}` (`\alpha \in \{a,b,c\}`, `t \in \{1,2\}`, `3(t+1)` states `N_{\alpha,t,ph,m}` for `\mathrm{ph} \in \{a,b,c\}`, `m \in \{0,\dots,t\}`):**
   - For any in-order letter $\sigma \ge \mathrm{ph}$: if $\sigma = \alpha$ and $m < t$, it moves $\tfrac{1}{2} N_{\alpha,t,\sigma,m} + \tfrac{1}{2} N_{\alpha,t,\sigma,m+1}$; otherwise it moves $\tfrac{1}{2} N_{\alpha,t,\sigma,m} + \tfrac{1}{2} \mathrm{neg\_fail}_\sigma$.
   - On $\lhd$: if $m = t$, it moves with probability $1$ to $q_{\mathrm{rej}}$ (inverted match); if $m < t$, it moves with probability $1$ to $q_{\mathrm{acc}}$.

All matrix entries lie in $\{0, 1/48, 1/24, 1/12, 1/6, 5/16, 1/2, 1\}$ (constant denominator bound $48$) and every row sums to $1$. State count: $4 + 3 + 3 + 5 + 5 + 3\cdot 6 + 3\cdot 9 = 65$.

### Self-Contained Proof of Exact Acceptance Probability for ALL $w \in \Sigma^*$
- **If $w \notin a^* b^* c^*$:** Every path in every component (including `neg_fail_{a,b,c}`) encounters an out-of-order letter and transitions into absorbing `q_dead_rej` $\to q_{\mathrm{rej}}$ on $\lhd$. Hence $p_{\mathrm{acc}}(w) = 0 < 1/2$ and $p_{\mathrm{rej}}(w) = 1 > 1/2$.
- **If $w = a^i b^j c^k \in a^* b^* c^*$:**
  By induction on $|w| = i + j + k$:
  - `P1` stays in $\{\mathrm{P1}_a, \mathrm{P1}_b, \mathrm{P1}_c\}$ after each letter with factor $1/2$, reaching `P1_*` with probability $2^{-|w|}$, so it contributes $\frac{1}{48} 2^{-|w|}$ to $q_{\mathrm{acc}}$.
  - For `Pab`, after $r$ copies of $a$, induction on $r$ gives $\Pr[\mathrm{Pab}_{a0}] = 2^{-r}$ and $\Pr[\mathrm{Pab}_{a1}] = r \cdot 2^{-r}$ (since at step $r$, $\frac{1}{2} \cdot 2^{-(r-1)} + \frac{1}{2} \cdot (r-1)2^{-(r-1)} = r 2^{-r}$). Upon entering $b^j$, each of the $j$ $b$-symbols contributes $\binom{j}{1}$ paths from `b1` to `b2` while halving mass, giving $\Pr[\mathrm{Pab}_{b2}] = i j \cdot 2^{-(i+j)}$ and $\Pr[\mathrm{Pab}_{c2}] = i j \cdot 2^{-(i+j+k)}$. Symmetrically `Pbc` reaches `Pbc_{c2}` with probability $j k \cdot 2^{-|w|}$. Thus positive components contribute $\frac{1}{48}(1 + 4ij + 4jk) 2^{-|w|}$.
  - For each negative $t$-pick counter `N_{\alpha, t}` ($t \in \{1,2\}$), induction on the $c_\alpha$ occurrences of $\alpha$ shows that after reading $c_\alpha$ symbols of $\alpha$, the mass in state $m \in \{0,\dots,t\}$ is $\binom{c_\alpha}{m} 2^{-c_\alpha}$ (base $c_\alpha = 0$: $1$ at $m=0$; inductive step $m \in \{0,\dots,t\}$: $\frac{1}{2}\binom{c_\alpha-1}{m} + \frac{1}{2}\binom{c_\alpha-1}{m-1} = \binom{c_\alpha}{m}$ via Pascal's identity), while every non-$\alpha$ in-order symbol simply scales the distribution at each $m$ by $1/2$, routing the remaining $1 - \sum_{m=0}^t \binom{c_\alpha}{m} 2^{-|w|}$ probability into `neg_fail` (which accepts on $\lhd$). Because `N_{\alpha,t}` states with $m < t$ also accept on $\lhd$ and only $m = t$ rejects on $\lhd$, its total contribution to $q_{\mathrm{acc}}$ is **exactly $1 - \binom{c_\alpha}{t} 2^{-|w|}$** for all $(i,j,k) \in \mathbb{N}^3$!
  - Summing the weighted contributions gives, for **every** $(i,j,k) \in \mathbb{N}^3$:
    $$p_{\mathrm{acc}}(a^i b^j c^k) \;=\; \frac{1}{48}(1 + 4ij + 4jk)2^{-|w|} + \frac{24}{48} - \frac{1}{48}\Bigl(2i + 4\binom{i}{2} + 4j + 8\binom{j}{2} + 2k + 4\binom{k}{2}\Bigr)2^{-|w|} \;=\; \frac{1}{2} + \frac{1 - 2\bigl((i - j)^2 + (j - k)^2\bigr)}{48 \cdot 2^{|w|}}.$$
  - When $i = j = k$: $p_{\mathrm{acc}}(a^i b^i c^i) = \frac{1}{2} + \frac{1}{48 \cdot 2^{3i}} > \frac{1}{2}$.
  - When $(i,j,k)$ are not all equal: $(i - j)^2 + (j - k)^2 \ge 1$, so $p_{\mathrm{acc}}(a^i b^j c^k) \le \frac{1}{2} - \frac{1}{48 \cdot 2^{|w|}} < \frac{1}{2}$ and $p_{\mathrm{rej}}(a^i b^j c^k) > \frac{1}{2}$ strictly.

Therefore $\mathcal{L}_{\mathrm{eq}} \in \mathrm{1P}$ (`M_n = M` for all $n \in \mathbb{N}$, constant size `65`, polynomially manageable rational stochastic matrices) and $\mathcal{L}_{\mathrm{eq}} \notin \mathrm{1NPD}$, proving $\mathrm{1P} \not\subseteq \mathrm{1NPD}$. $\square$
