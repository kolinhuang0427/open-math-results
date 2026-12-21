# Proof: Cubic Lower Bound $\Omega(n^3)$ for the One-Counter Pumping Constants $N_2$ and $N_3$

**Target:** `arXiv:1510.05460v5` (*Shortest paths in one-counter systems*, Dmitry Chistikov, Wojciech Czerwiński, Piotr Hofman, Michał Pilipczuk, Michael Wehar; *LMCS* 15(1), 2019), Open Problem 5 (`lmcs-master.tex` L2536–2539) and Section `\ref{s:pumping-constant}` (L2376–2405, L2453–2454).

**Answer:** **NO** — there is **no** quadratic (nor even $o(n^3)$) upper bound for the simultaneous pumping constant $N_2$ or for the usual one-counter pumping constant $N_3$ (note that $N_3 \ge N_2$ follows directly from the definitions, independently of Claim `\ref{c:disc1}`). Together with the known $O(n^3)$ upper bound (`lmcs-master.tex` L2429–2431), both satisfy $N_2(n) = \Theta(n^3)$ and $N_3(n) = \Theta(n^3)$.

*(Explicit non-claims: This disproof does **not** settle the unpumping constant $N_1$ alone, nor the weaker subsequence-unpumping bound asked at `lmcs-master.tex` L2461–2464; both remain open.)*

---

## Theorem

For every integer $p \ge 3$, there exists a deterministic, $\varepsilon$-free one-counter automaton $\mathcal{O}_p$ over the fixed $6$-letter alphabet $\Sigma = \{a, b, c, d, e, g\}$ with $n = 5p - 4$ states (whose accepting runs all end at counter value $0$, so acceptance in $F \times \mathbb{N}$ and in $F \times \{0\}$ yield the exact same language $L(\mathcal{O}_p)$) and a word $w_p \in L(\mathcal{O}_p)$ of length
$$|w_p| = 2p^3 - 5p^2 + 5p$$
such that **no** decomposition $w_p = x u y v z$ with $|u| + |v| > 0$ satisfies $x u^2 y v^2 z \in L(\mathcal{O}_p)$.

In particular, for every $p \ge 3$ (with $N_3 \ge N_2$ directly from the definitions),
$$N_3(\mathcal{O}_p) \ge N_2(\mathcal{O}_p) \ge |w_p| + 1 = 2p^3 - 5p^2 + 5p + 1 > \frac{n^3}{63} = \Omega(n^3).$$

*(Verification of the constant: $63|w_p| - n^3 = (126p^3 - 315p^2 + 315p) - (125p^3 - 300p^2 + 240p - 64) = p^3 - 15p^2 + 75p + 64 = (p - 5)^3 + 189 \ge 181 > 0$ for all $p \ge 3$.)*

---

## 1. Construction of $\mathcal{O}_p$ and $w_p$

Fix an integer $p \ge 3$ and set $q := p - 1 \ge 2$ (so $\gcd(p, q) = 1$). Following `lmcs-master.tex` L300–310 and L359–371, define $\mathcal{O}_p = (Q, T_{>0}, T_{=0}, \Sigma, \lambda, I, F)$ over $\Sigma = \{a, b, c, d, e, g\}$ with:

- **States ($|Q| = 5p - 4$):**
  $$Q = \{z_1, \dots, z_p\} \;\cup\; \{c_1, \dots, c_{p-1}\} \;\cup\; \{p_0, \dots, p_{p-1}\} \;\cup\; \{q_0, \dots, q_{q-1}\} \;\cup\; \{d_1, \dots, d_{p-3}\} \;\cup\; \{f\},$$
  where $\{d_1, \dots, d_{p-3}\} = \emptyset$ when $p = 3$. Total count: $p + (p-1) + p + (p-1) + (p-3) + 1 = 5p - 4$.
- **Initial / final sets:** $I = \{z_1\}$, $F = \{f\}$.
- **Zero-test transitions $T_{=0} \subseteq Q \times \{0, +1\} \times Q$:**
  - $(z_i, +1, c_i)$ labeled $e$, for $1 \le i \le p - 1$;
  - $(z_p, 0, f)$ labeled $e$;
  - $(q_0, 0, z_2)$ labeled $g$.
- **Non-zero transitions $T_{>0} \subseteq Q \times \{-1, 0, +1\} \times Q$:**
  - $(c_i, +1, c_{i-1})$ labeled $c$, for $2 \le i \le p - 1$;
  - $(c_1, 0, p_0)$ labeled $c$;
  - $(p_s, +1, p_{(s+1)\bmod p})$ labeled $a$, for $0 \le s \le p - 1$;
  - $(p_0, 0, q_0)$ labeled $c$;
  - $(q_t, -1, q_{(t+1)\bmod q})$ labeled $b$, for $0 \le t \le q - 1$;
  - $(q_0, -1, z_3)$ labeled $c$;
  - if $p \ge 4$: $(q_0, -1, d_1)$ labeled $d$; $(d_r, -1, d_{r+1})$ labeled $d$ for $1 \le r \le p - 4$; and $(d_r, -1, z_{r+3})$ labeled $c$ for $1 \le r \le p - 3$.

**Basic properties.**
1. **$\varepsilon$-free and deterministic:** No transition carries label $\varepsilon$, and for every $(s, \sigma) \in Q \times \Sigma$ there is at most one transition in $T_{>0} \cup T_{=0}$ leaving $s$ with label $\sigma$ (specifically: $z_i$ has only $e$; $c_i$ has only $c$; $p_0$ has $a, c$; $p_s$ ($s>0$) has only $a$; $q_0$ has $b, g, c, d$ [or $b, g, c$ when $p=3$]; $q_t$ ($t>0$) has only $b$; $d_r$ has $c$ and, if $r \le p-4$, $d$; $f$ has none). Hence every word in $\Sigma^*$ has at most one run from $(z_1, 0)$.
2. **Acceptance equivalence:** The unique transition entering $f$ is the zero test $(z_p, 0, f) \in T_{=0}$, and $f$ has out-degree $0$. Thus every accepting run terminates at $(f, 0)$, so $F \times \mathbb{N}$ and $F \times \{0\}$ accept the exact same language $L(\mathcal{O}_p)$.

**The witness word $w_p$.**
For $1 \le i \le p - 1$, define $\mathrm{exit}(2) := g$, $\mathrm{exit}(3) := c$, and $\mathrm{exit}(k) := d^{k-3} c$ for $4 \le k \le p$. Set
$$B_i := e \, c^i \, a^{p(q-1)} \, c \, b^{q(p-1)} \, \mathrm{exit}(i + 1) \qquad (1 \le i \le p - 1),$$
and define
$$w_p := B_1 B_2 \cdots B_{p-1} \, e.$$

**Length.** For $i = 1$, $|B_1| = 1 + 1 + p(p-2) + 1 + (p-1)^2 + 1 = 2p^2 - 4p + 5$. For $2 \le i \le p - 1$, $|\mathrm{exit}(i+1)| = i - 1$, so $|B_i| = 1 + i + p(p-2) + 1 + (p-1)^2 + (i - 1) = 2p^2 - 4p + 2 + 2i$. Summing with the trailing $e$:
$$|w_p| = 2 + \sum_{i=1}^{p-1} (2p^2 - 4p + 2 + 2i) = 2 + (p-1)(2p^2 - 4p + 2) + (p-1)p = 2 + (p-1)(2p^2 - 3p + 2) = 2p^3 - 5p^2 + 5p.$$

**Membership $w_p \in L(\mathcal{O}_p)$.** For each $i \in \{1, \dots, p-1\}$, starting at $(z_i, 0)$:
- $e$ moves to $(c_i, 1)$;
- $c^i$ moves $(c_i, 1) \to \cdots \to (c_1, i) \to (p_0, i)$ (all counters $\ge 1$);
- $a^{p(q-1)}$ executes $q - 1 = p - 2 \ge 1$ full laps of the $p$-cycle, reaching $(p_0, i + p(q-1))$;
- $c$ moves to $(q_0, i + p(q-1))$;
- $b^{q(p-1)}$ executes $p - 1$ full laps of the $q$-cycle, subtracting $q(p-1) = (p-1)^2 = p(p-2) + 1 = p(q-1) + 1$, so right before the final $b$ the counter is $i \ge 1$ and after it we reach $(q_0, i - 1)$;
- $\mathrm{exit}(i+1)$ moves $(q_0, 0) \xrightarrow{g} (z_2, 0)$ if $i=1$, $(q_0, 1) \xrightarrow{c} (z_3, 0)$ if $i=2$, or $(q_0, i-1) \xrightarrow{d} (d_1, i-2) \xrightarrow{d} \cdots \xrightarrow{d} (d_{i-2}, 1) \xrightarrow{c} (z_{i+1}, 0)$ if $i \ge 3$ (all non-zero transitions have counter $\ge 1$).

Finally, $e$ moves $(z_p, 0) \to (f, 0)$. Hence $w_p \in L(\mathcal{O}_p)$.

*(Sanity check against Corollary `\ref{cor:automata}`: $\mathcal{O}_p$ is consistent with the $14n^2$ shortest-word bound, because skipping states via $j \mapsto j + 2$ yields short accepting words with $k_t = \ell_t = 0$ of length $O(p^2) \le 14n^2$ — e.g., for odd $p$, $z_1 \to z_3 \to z_5 \to \cdots \to z_p \to f$; for even $p$, one step $z_1 \to z_2$ using $k = q - 1, \ell = p - 1$ followed by $+2$ jumps with $k_t = \ell_t = 0$.)*

---

## 2. Exact Characterization of $L(\mathcal{O}_p)$

**Lemma 1 (Block form of $L(\mathcal{O}_p)$).** A word $w' \in \Sigma^*$ belongs to $L(\mathcal{O}_p)$ if and only if there exist an integer $m \ge 1$, indices $j_1, j_2, \dots, j_{m+1} \in \{1, \dots, p\}$ with $j_1 = 1$, $j_{m+1} = p$, and $j_{t+1} \in \{2, \dots, p\}$ for all $1 \le t \le m$, and integers $k_t, \ell_t \ge 0$ such that
$$w' = F_1 F_2 \cdots F_m \, e, \qquad F_t = e \, c^{j_t} \, a^{k_t p} \, c \, b^{\ell_t q} \, \mathrm{exit}(j_{t+1}),$$
and for every $t \in \{1, \dots, m\}$,
$$j_t + k_t p - \ell_t q = j_{t+1} - 2. \tag{$\star$}$$

*Proof.* Set $Z := \{z_1, \dots, z_p, f\}$. Any run starts at $(z_1, 0)$ and ends at $(f, 0)$, and every transition out of $Z$ is a zero test labeled $e$ entering $c_j$ (for $z_j$, $j \le p-1$) or $f$ (for $z_p$, which has no outgoing transitions). Every transition entering $Z$ lands at some $z_j$ ($j \ge 2$) at counter $0$ (by the zero test $g$ from $q_0$ to $z_2$, or by the next $e$ zero test at $z_j$ for $j \ge 3$) or at $f$ (via $e$ from $z_p$). Splitting a run at every visit to $Z$ gives $w' = F_1 \cdots F_m e$ with $j_1 = 1$, $j_{m+1} = p$, and $j_{t+1} \in \{2, \dots, p\}$ (since no transition enters $z_1$).

From $(z_{j_t}, 0)$ (with $1 \le j_t \le p-1$):
- $e$ goes to $(c_{j_t}, 1)$; the only path from $c_{j_t}$ to outside $\{c_1, \dots, c_{p-1}\}$ is $c^{j_t}$, reaching $(p_0, j_t)$;
- from $p_0$, the only transitions are $a$ around the $p$-cycle (each $+1$) and $c$ from $p_0$ to $q_0$ (effect $0$), so the factor before leaving $\{p_0, \dots, p_{p-1}\}$ must be $a^{k_t p} c$ for some $k_t \ge 0$, reaching $(q_0, j_t + k_t p)$;
- from $q_0$, the only transitions are $b$ around the $q$-cycle (each $-1$), $g$ (zero test to $z_2$), $c$ ($-1$ to $z_3$), and (if $p \ge 4$) $d$ ($-1$ to $d_1$), followed along the acyclic chain $d_1 \xrightarrow{d} \cdots \xrightarrow{d} d_{r} \xrightarrow{c} z_{r+3}$ (each $-1$). Thus the factor before entering $Z$ must be $b^{\ell_t q} \mathrm{exit}(j_{t+1})$ for some $\ell_t \ge 0$ and $j_{t+1} \in \{2, \dots, p\}$.
- Note that $\mathrm{exit}(j_{t+1})$ changes the counter by $-(j_{t+1} - 2)$ (namely $0$ for $g$, $-1$ for $c$, and $-(k-2)$ for $d^{k-3}c$). Since $z_{j_{t+1}}$ must be entered at counter $0$, the counter upon arriving at $z_{j_{t+1}}$ is $j_t + k_t p - \ell_t q - (j_{t+1} - 2) = 0$, giving ($\star$). (Conversely, because the $a$-steps only increase the counter, the $b$-steps only decrease it to $j_{t+1} - 2 \ge 0$, and the $d/c$-steps decrease it by $1$ per step to $0$, all intermediate counters stay $\ge 1$ for non-zero transitions whenever ($\star$) holds.) $\square$

Note the key identity for every original block $B_i$ ($1 \le i \le p-1$):
$$p(q - 1) - q(p - 1) = p(p - 2) - (p - 1)^2 = -1. \tag{$\dagger$}$$

---

## 3. Proof That No $N_2$-Decomposition Exists for $w_p$

Suppose for contradiction that $w_p = x u y v z$ with $|u| + |v| > 0$ and $w' := x u^2 y v^2 z \in L(\mathcal{O}_p)$. Write $w' = F_1 \cdots F_m e$ as in Lemma 1, with boundary indices $j_1, \dots, j_{m+1}$. Note that $e$ occurs exactly $p$ times in $w_p$ (label these $e_1, \dots, e_p$, with $B_i$ starting at $e_i$ and ending right before $e_{i+1}$), and $w_p$ begins with $e_1$ and ends with $e_p$.

### Case 1: Neither $u$ nor $v$ contains $e$.

Then $m = p - 1$, and the $p$ occurrences of $e$ in $w'$ align one-to-one with $e_1, \dots, e_p$ in $w_p$. Hence each factor $F_t$ ($1 \le t \le p-1$) is obtained from $B_t$ by duplicating at most two disjoint (possibly empty) factors inside $B_t \setminus \{e\}$.

Every $F_t$ must match the regular pattern $e \, c^+ \, a^* \, c \, b^* \, (g \mid d^* c)$, while $B_t = e \, c^t \, a^{p(q-1)} \, c \, b^{q(p-1)} \, \mathrm{exit}(t+1)$ has $p(q-1) \ge 3$ copies of $a$ and $q(p-1) \ge 4$ copies of $b$. Duplicating any factor containing two distinct letters among $\{a, b, c, d, g\}$ breaks the pattern (e.g., duplicating a factor containing $a$ and $c$ produces $a \cdots c \cdots a$; containing $c$ and $b$ produces $c \cdots b \cdots c \cdots b$; containing $b$ and $d/c$ produces $b \cdots d \cdots b$ or $b \cdots c \cdots b$; containing $d$ and $c$ produces $dc \cdots d$; containing $g$ twice produces $gg$). Likewise, duplicating the single bridge $c$ (between $a^*$ and $b^*$) yields $a^* c c b^*$, and duplicating the single exit $c$ (at the end of $B_t$, $t \ge 2$) yields $c c$ after $b^*$ or $d^*$; duplicating $g$ yields $gg$.

Therefore, any nonempty duplicated factor ($u$ or $v$) lies wholly inside one of four pure-letter runs of a single block $B_t$:
- (i) the entry run $c^t$ (strictly increasing $j_t$);
- (ii) the $a$-run $a^{p(q-1)}$ (keeping $j_t$ and $\mathrm{exit}$ unchanged, strictly increasing $k_t$);
- (iii) the $b$-run $b^{q(p-1)}$ (keeping $j_t$ and $\mathrm{exit}$ unchanged, strictly increasing $\ell_t$);
- (iv) the exit $d$-run $d^{t-2}$ for $t \ge 3$ (strictly increasing $j_{t+1}$).

**Subcase 1a: At least one of $u, v$ is of type (i) or (iv).**
Since $j_1 = 1$ (so type (i) cannot occur in $B_1$), $j_p = p$, and duplicating factors can only increase indices ($j_t \ge t$ for all $t$), some block index must change strictly: if (i) occurs in $B_t$, then $t \ge 2$ and $j_t > t$; if (iv) occurs in $B_s$, then $s \le p - 2$ and $j_{s+1} > s + 1$ (since $j_p = p$). Let $t \in \{2, \dots, p-1\}$ be the **smallest** index such that $j_t > t$ (or if $j_t = t$ for all $t \le p - 1$, then (iv) occurs in $B_{p-1}$, contradicting $j_p = p$). By minimality of $t$, we have $j_{t-1} = t - 1$. Moreover, $j_t > t$ forces $F_{t-1}$'s exit to have index $j_t > t$, so (iv) must occur in $B_{t-1}$ (hence $t - 1 \ge 3$, so $t \ge 4$).

Now look at the two duplicated factors $u, v$: one of them is spent on (iv) inside $B_{t-1}$, so **at most one** of $\{u, v\}$ can be of type (ii) or (iii) inside $B_{t-1}$. Put $\alpha := k_{t-1} - (q - 1) \ge 0$ and $\beta := \ell_{t-1} - (p - 1) \ge 0$; then at least one of $\alpha, \beta$ equals $0$. Subtracting ($\dagger$) shifted by $j_{t-1} = t - 1$ from ($\star$) for $F_{t-1}$ gives
$$\alpha p - \beta q = j_t - t.$$
Since $4 \le t < j_t \le p$, we have $1 \le j_t - t \le p - 4$.
- If $\alpha = 0$, then $\alpha p - \beta q = -\beta q \le 0 < 1 \le j_t - t$, impossible.
- If $\beta = 0$ and $\alpha \ge 1$, then $\alpha p - \beta q = \alpha p \ge p > p - 4 \ge j_t - t$, impossible.

**Subcase 1b: Both $u$ and $v$ are of type (ii) or (iii).**
Then $j_t = t$ for all $t \in \{1, \dots, p\}$. Since $|u| + |v| > 0$, some block $B_t$ contains at least one nonempty factor from $\{u, v\}$ in its $a$-run or $b$-run. Put $\alpha := k_t - (q - 1)$ and $\beta := \ell_t - (p - 1)$. Because $B_t$ has only $p(q-1)$ copies of $a$ and $q(p-1)$ copies of $b$, duplicating disjoint subwords of those runs yields
$$0 \le \alpha \le q - 1, \qquad 0 \le \beta \le p - 1, \qquad (\alpha, \beta) \ne (0, 0).$$
By ($\star$) and ($\dagger$), $\alpha p - \beta q = 0$. Since $\gcd(p, q) = \gcd(p, p-1) = 1$, this forces $q \mid \alpha$ and $p \mid \beta$, contradicting $0 \le \alpha \le q - 1$, $0 \le \beta \le p - 1$, and $(\alpha, \beta) \ne (0, 0)$.

---

### Case 2: At least one of $u, v$ contains $e$.

**Subcase 2a: $u$ contains $e$.**
Let $e_{r_1}$ be the first occurrence of $e$ in $u$ and $e_{r_2}$ be the last occurrence of $e$ in $u$, with $1 \le r_1 \le r_2 \le p$. Write $u = u_1 e_{r_1} u_{\mathrm{mid}} e_{r_2} u_2$ (or $u = u_1 e_{r_1} u_2$ if $r_1 = r_2$, setting $r_2 = r_1$).

- If $r_2 = p$, then since $e_p$ is the final symbol of $w_p$, we have $u_2 = \varepsilon$ and $u$ ends with $e_p$. Since $x u$ is a prefix of $w_p$ ending at $e_p$, it ends with $\mathrm{exit}(p) e_p$ (where $\mathrm{exit}(p) = d^{p-3} c$ for $p \ge 4$, or $c$ for $p = 3$). In any valid run of $w' = x u^2 y v^2 z$, the block immediately preceding $e_p$ ends with $\mathrm{exit}(p)$ — forcing $j_{t+1} = p$, so reading $e_p$ enters the dead state $f$ (out-degree $0$). Yet the second copy of $u$ is nonempty and immediately follows $x u$ in $w'$, a contradiction! *(Note that even if $u = e_p$, $x u$ ends with $\mathrm{exit}(p) e_p$, so $e_p$ moves to $f$ and the second $e_p$ cannot be read.)*

- Now suppose $r_2 \le p - 1$. Consider the block $F_t$ of $w'$ beginning at the occurrence of $e_{r_2}$ in the first copy of $u$ and ending right before the occurrence of $e_{r_1}$ in the second copy of $u$. Its text (dropping the leading $e_{r_2}$) is $u_2 u_1$, where:
  - $u_2$ is a (possibly empty) prefix of $B_{r_2} \setminus \{e\}$, and
  - $u_1$ is a (possibly empty) suffix of $B_{r_1 - 1} \setminus \{e\}$ (with $u_1 = \varepsilon$ if $r_1 = 1$).
  *(Check: $u_2$ cannot include $e_{r_2+1}$, since $e_{r_2}$ is the last $e$ in $u$; $u_1$ cannot include $e_{r_1-1}$, since $e_{r_1}$ is the first $e$ in $u$.)*

  By Lemma 1, $u_2 u_1$ must have the form $c^j \, a^{k p} \, c \, b^{\ell q} \, \mathrm{exit}(j')$ with $j + kp - \ell q = j' - 2$, $j \in \{1, \dots, p-1\}$, and $j' \in \{2, \dots, p\}$. Furthermore, in $w'$, the block $F_{t-1}$ immediately preceding $e_{r_2}$ ends with the **exit** of $B_{r_2 - 1}$ (unless $r_2 = 1$, where $e_{r_2} = e_1$ is the very first symbol of $w'$ and $j = 1$!). In either case, **the boundary index at $e_{r_2}$ equals $j = r_2$**!
  *(Verify: since $x u$ is a prefix of $w_p$ ending at $e_{r_2} u_2$, the symbols immediately preceding $e_{r_2}$ in $w'$ are the exact untouched $\mathrm{exit}(r_2)$ of $B_{r_2 - 1}$ [for $r_2 \ge 2$], or $e_{r_2} = e_1$ is the initial symbol of $w'$ [for $r_2 = 1$]. Hence $j = r_2$ holds unconditionally.)*

  Now check all possible positions of the concatenation boundary between $u_2$ and $u_1$ inside $c^j \, a^{kp} \, c \, b^{\ell q} \, \mathrm{exit}(j')$:

  1. **$u_1 = \varepsilon$** (so $u_2 = c^j a^{kp} c b^{\ell q} \mathrm{exit}(j')$): then $u_2 = B_{r_2} \setminus \{e\}$, so $j' = r_2 + 1$. Since $u_1 = \varepsilon$, $u$ starts with $e_{r_1}$, so the block $F_{t+1}$ immediately following $e_{r_1}$ starts with $e_{r_1} c^{r_1}$ (or if $r_1 = r_2$, with $e_{r_1} u_2$, whose leading $c$-run has length $r_2 = r_1$), giving $j' = r_1$. This contradicts $r_1 \le r_2 < r_2 + 1 = j'$.
  2. **$u_1 \ne \varepsilon$ (so $r_1 \ge 2$) and $u_2$ is a proper prefix of $c^{r_2}$:** since $u_2 u_1 = c^{r_2} a^{kp} c b^{\ell q} \mathrm{exit}(j')$ requires $r_2 + 1$ copies of $c$ before $b^{\ell q}$ while $|u_2| < r_2$, the suffix $u_1$ must supply both $c^{r_2 - |u_2|}$ and the bridge $c$, forcing $u_1$ to start inside $c^{r_1 - 1}$ and contain **all** of $a^{p(q-1)} c \, b^{q(p-1)} \, \mathrm{exit}(r_1)$. Hence $j' = r_1$, $k = q - 1$, and $\ell = p - 1$. By ($\dagger$) and ($\star$), $r_2 - 1 = j + p(q-1) - q(p-1) = r_1 - 2$, so $r_2 = r_1 - 1 < r_1$, contradicting $r_1 \le r_2$!
  3. **$u_1 \ne \varepsilon$ ($r_1 \ge 2$) and $u_2$ contains all of $c^{r_2}$ while the boundary falls before $b^{q(p-1)}$** (covering $u_2 = c^{r_2}$ with $u_1$ starting inside $a^{p(q-1)}$ or at the bridge $c$ [so $k \ge 0$, incl. $k = 0$ and $1 \le k \le q - 2$], as well as $u_2$ ending inside $a^{p(q-1)}$ or right after the bridge $c$, so $u_1$ contains all of $b^{q(p-1)} \mathrm{exit}(r_1)$):
     - Then $j = r_2$, $j' = r_1$, and $\ell = p - 1$ (with any integer $k \ge 0$).
     - By ($\star$) and ($\dagger$), $r_2 + (k - (q - 1))p - 1 = r_1 - 2$, i.e.,
       $$(r_2 - r_1) + 1 = ((q - 1) - k)p.$$
     - Since $2 \le r_1 \le r_2 \le p - 1$, we have $1 \le (r_2 - r_1) + 1 \le p - 2 < p$, which is never divisible by $p$, contradiction!
  4. **$u_1 \ne \varepsilon$ ($r_1 \ge 2$) and the boundary falls inside $b^{\ell q}$ (so $u_2$ contains all of $c^{r_2} a^{p(q-1)} c$ and $u_1$ ends with $\mathrm{exit}(r_1)$):**
     - Then $j = r_2$, $j' = r_1$, and $k = q - 1$.
     - By ($\star$) and ($\dagger$), $r_2 - 1 - (\ell - (p - 1))q = r_1 - 2$, i.e.,
       $$(r_2 - r_1) + 1 = (\ell - (p - 1))q.$$
     - Since $2 \le r_1 \le r_2 \le p - 1 = q$, we have $1 \le (r_2 - r_1) + 1 \le q - 1 < q$, which is never divisible by $q$, contradiction!
  5. **$u_1 \ne \varepsilon$ ($r_1 \ge 2$) and the boundary falls strictly inside $\mathrm{exit}(j')$ (so $u_2$ contains all of $B_{r_2}\setminus\{e\}$ up to some prefix of $\mathrm{exit}(r_2+1)$ and $u_1$ is a nonempty suffix of $\mathrm{exit}(r_1)$):**
     - Then $j = r_2$, $k = q - 1$, and $\ell = p - 1$.
     - By ($\star$) and ($\dagger$), $r_2 - 1 = j' - 2$, so $j' = r_2 + 1$.
     - Yet immediately after $u_2 u_1$ comes $e_{r_1}$, followed in the second copy of $u$ by the exact leading $c$-run $c^{r_1}$ of $B_{r_1}$ (or if $r_1 = r_2$, by $c^{r_2}$ inside $u_2$). Thus the next block begins with $e c^{r_1}$, forcing $j' = r_1 \le r_2 < r_2 + 1 = j'$, contradiction!

*(Check: can $u_2$ contain $g$ in (5)? No, $g$ cannot be followed by a nonempty $u_1$ in $\mathrm{exit}(j')$, since $\mathrm{exit}(2) = g$ has length $1$ and $\mathrm{exit}(j') = d^{j'-3}c$ contains no $g$. Can $u_1$ contain $g$ in (5)? Only if $r_1 = 2$ and $u_1 = g$; then $u_2$ must end at $b^{q(p-1)}$, which is already covered by (4)!)*

**Subcase 2b: $u$ does NOT contain $e$, and $v$ contains $e$.**
First note that if $u = \varepsilon$, then $w' = x y v^2 z$, which is identical to Subcase 2a with $u$ replaced by $v$ — contradiction!

Now assume $u \ne \varepsilon$. Since $u$ contains no $e$, it lies wholly inside a single block $B_s \setminus \{e\}$ ($1 \le s \le p - 1$). Let $e_{r_1}$ be the first occurrence of $e$ in $v$ and $e_{r_2}$ be the last occurrence of $e$ in $v$ ($s + 1 \le r_1 \le r_2 \le p$, because $u$ precedes $v$).

- **If $s < r_1 - 1$:** Then $u$ lies strictly before $B_{r_1 - 1}$, so $F_1, \dots, F_{r_1 - 2}$ are obtained from $B_1, \dots, B_{r_1 - 2}$ solely by duplicating $u$ inside $B_s$. Moreover, $j_{r_1 - 1} = r_1 - 1$: if $s < r_1 - 2$, then $B_{r_1 - 2}$ is untouched so its exit is $\mathrm{exit}(r_1 - 1)$; if $s = r_1 - 2$ and $u$ is not of type (iv), then $B_{r_1 - 2}$'s exit is still $\mathrm{exit}(r_1 - 1)$; and if $s = r_1 - 2$ and $u$ is of type (iv), then $F_{r_1 - 2}$ has $j_{r_1 - 2} = r_1 - 2$, $k_{r_1 - 2} = q - 1$, $\ell_{r_1 - 2} = p - 1$, and $j_{r_1 - 1} > r_1 - 1$, contradicting ($\star$) and ($\dagger$). Thus $F_1, \dots, F_{r_1 - 2}$ satisfy the exact hypotheses of Case 1 (with $j_1 = 1$, $j_{r_1 - 1} = r_1 - 1$, and a single nonempty duplicated factor $u$ inside $B_s$), yielding a contradiction!
- **If $s = r_1 - 1$:** Then $u$ lies inside $B_s \setminus \{e\}$ strictly before $v$, and $v_1$ (the prefix of $v$ before $e_{r_1}$) is a suffix of $B_s \setminus \{e\}$ after $u$. Therefore, in $w' = x u^2 y v^2 z$, the block $F_s$ ending right before the **first** occurrence of $e_{r_1}$ is obtained from $B_s$ **solely** by duplicating the single nonempty factor $u$ inside $B_s$ (since the inserted copy $v_2 v_1$ sits after the first $e_{r_1}$)! Moreover, $F_1 = B_1, \dots, F_{s-1} = B_{s-1}$ are completely untouched, so $j_s = s$. As in Case 1, $u$ must be of type (i), (ii), (iii), or (iv) inside $B_s$:
  - type (i): $j_s > s$, contradicting $j_s = s$;
  - type (ii): $k_s > q - 1$, $\ell_s = p - 1$, $j_{s+1} = s + 1$, contradicting ($\star$) and ($\dagger$);
  - type (iii): $k_s = q - 1$, $\ell_s > p - 1$, $j_{s+1} = s + 1$, contradicting ($\star$) and ($\dagger$);
  - type (iv): $k_s = q - 1$, $\ell_s = p - 1$, $j_{s+1} > s + 1$, contradicting ($\star$) and ($\dagger$).

In every case we reach a contradiction. Therefore, no decomposition $w_p = x u y v z$ with $|u| + |v| > 0$ satisfies $x u^2 y v^2 z \in L(\mathcal{O}_p)$, so $N_3(\mathcal{O}_p) \ge N_2(\mathcal{O}_p) \ge |w_p| + 1 = 2p^3 - 5p^2 + 5p + 1 > n^3 / 63$. $\blacksquare$

---

## References

- D. Chistikov, W. Czerwiński, P. Hofman, M. Pilipczuk, M. Wehar, *Shortest paths in one-counter systems*, `arXiv:1510.05460v5` (2015–2019); *Logical Methods in Computer Science* **15**(1:19) (March 5, 2019), `lmcs:4037`, `doi:10.23638/LMCS-15(1:19)2019`. Conference version: *FoSSaCS 2016*, *LNCS* **9634**, pp. 462–478, `doi:10.1007/978-3-662-49630-5_27`.
