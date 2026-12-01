# Proof Settling Brzozowski–Szykuła (2015) Binary Suffix-Free Product Open Problem

- **Target:** [`TARGET.md`](TARGET.md) (`arXiv:1504.05159v4`, `main.tex` Section 8 `Conclusions`, line 1765; *JCSS* **89**:214–232, 2017, `DOI:10.1016/j.jcss.2017.05.011`)
- **Outcome:** **AFFIRMATIVE SETTLEMENT** — for **every** $m \ge 6$ and $n \ge 4$ (with no coprimality condition on $m-2$ and $n-2$), there exist minimal binary suffix-free DFAs $\mathcal{K}_m$ and $\mathcal{L}_n$ over $\Sigma = \{a, b\}$ of state complexities $m$ and $n$ whose concatenation $L(\mathcal{K}_m) \cdot L(\mathcal{L}_n)$ attains the exact suffix-free product upper bound $(m-1)2^{n-2}+1$. In particular, the open condition in `main.tex` line 1765 (*"unless the bound for product can be met by binary DFAs for every $n,m > c$, for some $c$"*) holds with $c = 5$.

---

## 1. Explicit Binary Suffix-Free Witnesses ($\Sigma = \{a, b\}$)

Fix integers $m \ge 6$ and $n \ge 4$, and set $M := m - 2 \ge 4$ and $N := n - 2 \ge 2$.

### Definition 1 ($\mathcal{K}_m$)
Define the $m$-state binary DFA $\mathcal{K}_m = (Q'_m, \{a, b\}, \delta', 0', F')$ with $Q'_m = \{0', 1', \dots, (m-1)'\}$ and $F' = \{2', 3'\}$ by:
- $\delta'(0', a) = (m-1)'$, $\delta'(0', b) = 1'$;
- $\delta'(i', a) = (i+1)'$ for $1 \le i \le m-3$, and $\delta'((m-2)', a) = 1'$;
- $\delta'(1', b) = 3'$, $\delta'(2', b) = 3'$, and $\delta'(i', b) = (m-1)'$ for $3 \le i \le m-2$;
- $\delta'((m-1)', a) = \delta'((m-1)', b) = (m-1)'$.

### Definition 2 ($\mathcal{L}_n$)
Define the $n$-state binary DFA $\mathcal{L}_n = (Q_n, \{a, b\}, \delta, 0, F)$ with $Q_n = \{0, 1, \dots, n-1\}$ and $F = \{2\}$ by:
- $\delta(0, a) = n-1$, $\delta(0, b) = 1$;
- $\delta(i, a) = i+1$ for $1 \le i \le n-3$, and $\delta(n-2, a) = 1$;
- $\delta(1, b) = n-1$, and $\delta(i, b) = i$ for $2 \le i \le n-2$;
- $\delta(n-1, a) = \delta(n-1, b) = n-1$.

*(Note: For $\mathcal{K}_m$ we may regard $\{1', \dots, M'\}$ cyclically modulo $M$ via $i' \equiv (i-1) \pmod M$, and for $\mathcal{L}_n$ we identify $i \in \{1, \dots, N\}$ with $(i-1) \in \mathbb{Z}_N$ so state $1$ corresponds to $0 \in \mathbb{Z}_N$ and $a$ acts as $+1 \pmod N$.)*

---

## 2. Proof of Minimality and Suffix-Freeness

### Lemma 1 ($\mathcal{K}_m$ is minimal and suffix-free for all $m \ge 6$)
1. **Reachability:** From $0'$, $0'a = (m-1)'$, $0'b = 1'$, and $0' b a^{i-1} = i'$ for $1 \le i \le M$.
2. **Pairwise Distinguishability:**
   - $(m-1)'$ accepts no word, whereas $0'$ accepts $ba$ ($0'ba = 2' \in F'$) and each $i' \in \{1', \dots, M'\}$ accepts $a^{(2-i) \bmod M}$.
   - $0'$ rejects all words starting with $a$, whereas each $i' \in \{1', \dots, M'\}$ accepts $a^r$ for some $r \ge 1$ ($r = (2-i) \bmod M$ if $i \neq 2$, and $r = 1$ gives $2'a = 3' \in F'$ if $i = 2$).
   - Let $i', j' \in \{1', \dots, M'\}$ be distinct, and set $r := (2 - i) \bmod M$. Then $i' a^r = 2' \in F'$ and $i' a^{r+1} = 3' \in F'$. Since $j' \neq i'$, we have $j' a^r \neq 2'$. If $j' a^r \notin F'$, $a^r$ distinguishes $i'$ and $j'$; otherwise $j' a^r = 3'$, so $j' a^{r+1} = 4' \notin \{2', 3'\}$ because $M = m - 2 \ge 4$, and $a^{r+1}$ distinguishes $i'$ and $j'$.
3. **Suffix-Freeness:** Suppose $v \in L(\mathcal{K}_m)$ and $uv \in L(\mathcal{K}_m)$ with $u \neq \varepsilon$. Since $0'$ has no incoming transitions and $uv \in L(\mathcal{K}_m)$, we have $q' := \delta'(0', u) \in \{1', \dots, M'\}$. Because $0' \notin F'$ and $\delta'(0', a) = (m-1)'$ is a dead state, $v = b w$ for some $w \in \{a, b\}^*$. Thus $\delta'(1', w) \in F'$ and $\delta'(\delta'(q', b), w) \in F'$. For $\delta'(q', b)$ not to be $(m-1)'$, we must have $q' \in \{1', 2'\}$, so $\delta'(q', b) = 3'$ and $w$ maps both $1'$ and $3'$ into $F' = \{2', 3'\}$.
   - Observe that every transition $a$ preserves cyclic distance $2 \pmod M$ on $\{1', \dots, M'\}$. Since $M \ge 4$, for every $t \ge 0$ the two states $1'a^t$ and $3'a^t$ are distinct and cannot both belong to $\{1', 2'\}$ (nor both belong to $\{2', 3'\}$), because both $\{1', 2'\}$ and $\{2', 3'\}$ consist of two states at cyclic distance $1 \pmod M$ while $2 \not\equiv \pm 1 \pmod M$ for $M \ge 4$.
   - Hence if $w$ contains any $b$, writing $w = a^t b w'$ puts one of $\{1'a^t, 3'a^t\}$ outside $\{1', 2'\}$ and into the dead state $(m-1)'$ upon reading $b$, contradiction. Thus $w = a^t$ for some $t \ge 0$, which likewise cannot map both $1'$ and $3'$ into $\{2', 3'\}$. Therefore $L(\mathcal{K}_m)$ is suffix-free. $\square$

### Lemma 2 ($\mathcal{L}_n$ is minimal and suffix-free for all $n \ge 4$)
1. **Reachability:** $0a = n-1$, $0b = 1$, and $0ba^{i-1} = i$ for $1 \le i \le N$.
2. **Pairwise Distinguishability:** $n-1$ accepts no word; $0$ rejects all words in $a^*$ while each $i \in \{1, \dots, N\}$ accepts $a^{(2-i) \bmod N}$; and for distinct $i, j \in \{1, \dots, N\}$, $a^{(2-i) \bmod N}$ accepts from $i$ and rejects from $j$.
3. **Suffix-Freeness:** Suppose $v \in L(\mathcal{L}_n)$ and $uv \in L(\mathcal{L}_n)$ with $u \neq \varepsilon$. Since $0$ has no incoming transitions, $q := \delta(0, u) \in \{1, \dots, N\}$. Since $0 \notin F$ and $\delta(0, a) = n-1$, $v = b w$ for some $w \in \{a, b\}^*$. Thus $\delta(1, w) = 2$ and $\delta(\delta(q, b), w) = 2$. Note that $\delta(q, b) \in \{2, \dots, N, n-1\}$, so $p := \delta(q, b) \neq 1$ (and $p \neq n-1$ since $n-1$ cannot reach $2$). On $\{1, \dots, N\}$, $a$ is a bijection and $b$ sends $1 \mapsto n-1$ while acting as the identity on $\{2, \dots, N\}$, so both letters act injectively on the preimage of $\{1, \dots, N\}$. Thus $w$ acts as a partial injection on $\{1, \dots, N\}$ and cannot map two distinct states $1$ and $p$ to the single final state $2$, contradiction. $\square$

---

## 3. Product DFA Upper Bound, Distinguishability, and Reachability

Construct the standard $\varepsilon$-NFA $\mathcal{N}$ for $L(\mathcal{K}_m) \cdot L(\mathcal{L}_n)$ by removing finality from $F' = \{2', 3'\}$, adding $\varepsilon$-transitions from $2'$ and $3'$ to $0$, and determinizing via the subset construction to obtain the DFA $\mathcal{P}$. Every reachable subset $S \subseteq Q'_m \cup Q_n$ contains a unique state $p' \in Q'_m$, contains $0$ if and only if $p' \in \{2', 3'\}$, and may or may not contain the dead state $n-1$ (which has no effect on acceptance). Identifying each reachable subset with its representative modulo $n-1$ yields at most $(m-1)2^{n-2} + 1$ candidate classes (matching the general suffix-free upper bound of Han–Salomaa 2009 / Brzozowski–Szykuła 2015):
- $\{0'\}$ (1 state), and
- $\{p'\} \cup X$ (shorthand for $\{p'\} \cup X \cup (\{0\} \text{ if } p' \in \{2', 3'\})$) for each $p' \in \{1', \dots, (m-1)'\}$ and $X \subseteq \{1, \dots, N\}$.

### Lemma 3 (Pairwise Distinguishability)
All $(m-1)2^{n-2}+1$ representative states are pairwise distinguishable in $\mathcal{P}$:
1. **$\{0'\}$ vs. $\{p'\} \cup X$ ($p' \neq 0'$):**
   - $\{0'\}$ rejects every word beginning with $a$ (since $0'a = (m-1)'$) and accepts $baba$ ($0' \xrightarrow{b} 1' \xrightarrow{a} 2' \xrightarrow{\varepsilon} 0 \xrightarrow{b} 1 \xrightarrow{a} 2$).
   - If $X \neq \emptyset$, pick $q \in X$: then $a^{(2-q) \bmod N}$ is accepted by $\{p'\} \cup X$ (for $q=2$, $\varepsilon$ already distinguishes $\{p'\} \cup X$ from $\{0'\}$; for $q \neq 2$, $(2-q) \bmod N \ge 1$ so the distinguishing word begins with $a$).
   - If $X = \emptyset$ and $p' \in \{1', \dots, M'\}$, let $t := (2 - p) \bmod M$. If $p' = 2'$, $\{2', 0\}$ accepts $ba$ while $\{0'\}$ rejects $ba$ ($\{0'\}ba = \{2', 0\}$ lacks $2$). If $p' \neq 2'$, $t \ge 1$ so $a^t ba$ starts with $a$ (rejected by $\{0'\}$) while $\{p'\} a^t ba = \{2', 0\} ba$ accepts.
   - If $X = \emptyset$ and $p' = (m-1)'$, $\{(m-1)'\}$ accepts nothing while $\{0'\}$ accepts $baba$.
2. **$\{p'\} \cup X$ vs. $\{q'\} \cup Y$ with $X \neq Y$:**
   Pick $r \in X \oplus Y$ and set $t := (2 - r) \bmod N$. Applying $a^t$ maps $0$ either to itself (if $t = 0$, not final) or to $n-1$ (if $t \ge 1$), so any intermediate $\varepsilon$-entry into $0$ from $\mathcal{K}_m$ cannot reach $2$ under the remaining suffix of $a^t$. Hence $a^t$ is accepted from $\{p'\} \cup X$ iff $r \in X$, distinguishing the two states.
3. **$\{p'\} \cup X$ vs. $\{q'\} \cup X$ with $p' \neq q'$:**
   Observe first that for any state $\{r'\} \cup S$ of $\mathcal{P}$, reading $ba$ yields an accepting state (containing $2$) if and only if $0$ was present right before the final $b$, i.e., if and only if $r' \in \{2', 3'\}$ after the prefix before $ba$: indeed, $b$ kills $1 \mapsto n-1$ and fixes $\{2, \dots, N\}$, so the unique $a$-preimage $1$ of $2$ can enter on $b$ only via $0 \xrightarrow{b} 1$ (which occurs iff $r' \in \{2', 3'\}$), while $2$ itself moves to $3 \neq 2$ under the final $a$ (and $0 \xrightarrow{a} n-1$ cannot reach $2$ on the final $a$).
   - If one state is $(m-1)'$ (say $q' = (m-1)'$ and $p' \in \{1', \dots, M'\}$): apply $a^{(1-p) \bmod M} b^2 a$. Then $p' \xrightarrow{a^{(1-p) \bmod M}} 1' \xrightarrow{b} 3' \in F'$, whereas $(m-1)'$ stays at $(m-1)' \notin F'$. The trailing $ba$ accepts iff $0$ entered at $3'$, distinguishing the states regardless of $X$.
   - If $p', q' \in \{1', \dots, M'\}$ are distinct: let $t := (2 - p) \bmod M$. If $q'a^t \notin \{1', 2'\}$, then $p'a^t = 2' \in \{1', 2'\}$ and $q'a^t \in \{3', \dots, M'\}$, so $a^t b$ sends $p'$ to $3' \in F'$ and $q'$ to $(m-1)' \notin F'$. Otherwise $q'a^t = 1'$; then replacing $t$ with $t' := t + 1$ gives $p'a^{t'} = 3' \in \{3', \dots, M'\}$ and $q'a^{t'} = 2' \in \{1', 2'\}$, so $a^{t'} b$ sends $q'$ to $3' \in F'$ and $p'$ to $(m-1)' \notin F'$. Appending $ba$ distinguishes the two states regardless of $X$. $\square$

### Lemma 4 (Reachability of all $(m-1)2^{n-2}+1$ Representatives)
First, $\{0'\}$ is initial; reading $baa$ reaches $\{3', 0\} \cup \emptyset$ via $\{0'\} \xrightarrow{b} \{1'\} \xrightarrow{a} \{2', 0\} \xrightarrow{a} \{3', 0\}$.

Using the identification $\{1, \dots, N\} \leftrightarrow \mathbb{Z}_N$ ($i \mapsto i-1$, so $1 \leftrightarrow 0$), consider the action of the following three words starting from $\{3', 0\} \cup S$ ($S \subseteq \mathbb{Z}_N$):
1. **$R := a^M$:** since $M \ge 4 \ge 1$, the first $a$ maps $0 \mapsto n-1$, and $\delta'(3', a^M) = 3' \in F'$ re-inserts $0$. Thus
   $$(\{3', 0\} \cup S) \cdot R = \{3', 0\} \cup (S + M \pmod N).$$
2. **$T_1 := a^{M-1} b$:** since $M - 1 \ge 3 \ge 1$, $a^{M-1}$ kills $0$ and maps $3' \xrightarrow{a^{M-2}} 1' \xrightarrow{a} 2' \in F'$ (inserting $0$ immediately before $b$, without passing through $2'$ or $3'$ earlier). Then $b$ maps $2' \mapsto 3' \in F'$ and $0 \mapsto 1$ (inserting $0 \in \mathbb{Z}_N$), kills $1$ if present (which is immediately restored by $0 \mapsto 1$), and fixes $\{2, \dots, N\}$. Thus
   $$(\{3', 0\} \cup S) \cdot T_1 = \{3', 0\} \cup \bigl((S + (M - 1) \pmod N) \cup \{0\}\bigr).$$
3. **$T_2 := a^{M-2} b$:** since $M - 2 \ge 2 \ge 1$, $a^{M-2}$ kills $0$ and maps $3' \mapsto 1' \notin F'$ (so $0$ is absent before $b$). Then $b$ maps $1' \mapsto 3' \in F'$, kills $1$ ($0 \in \mathbb{Z}_N$), and fixes $\{2, \dots, N\}$. Thus
   $$(\{3', 0\} \cup S) \cdot T_2 = \{3', 0\} \cup \bigl((S + (M - 2) \pmod N) \setminus \{0\}\bigr).$$

**Claim:** Starting from $\{3', 0\} \cup \emptyset$, every state $\{3', 0\} \cup S$ ($S \subseteq \mathbb{Z}_N$) is reachable using $R, T_1, T_2$.

*Proof of Claim:* By induction on $k = |S|$ ($0 \le k \le N$). Base $k = 0$ holds via $baa$. For $1 \le k \le N$, assume every $\{3', 0\} \cup U$ with $|U| = k-1$ is reachable, and let $\mathcal{R}_k$ denote the set of subsets $S \subseteq \mathbb{Z}_N$ of size $k$ such that $\{3', 0\} \cup S$ is reachable.
- If $0 \in S$, let $U := (S \setminus \{0\}) - (M - 1) \pmod N$. Then $|U| = k - 1$, so $\{3', 0\} \cup U$ is reachable by the inductive hypothesis and $T_1$ reaches $S$. Hence every size-$k$ subset containing $0$ lies in $\mathcal{R}_k$.
- Let $\mathcal{B} := \{S \subseteq \mathbb{Z}_N : |S| = k,\, S \notin \mathcal{R}_k\}$. Every $S \in \mathcal{B}$ satisfies $0 \notin S$. For any $S \in \mathcal{B}$, $R(S - M) = S$ implies $S - M \in \mathcal{B}$, and since $0 \notin S$, $T_2(S - (M - 2)) = S$ implies $S - (M - 2) \in \mathcal{B}$. Since $\mathbb{Z}_N$ is finite, $\mathcal{B}$ is closed under $+M$, $+(M-2)$, and therefore $+d \pmod N$ where $d := \gcd(M, M - 2) \in \{1, 2\}$.
- If $d = 1$ or $N$ is odd, $\gcd(d, N) = 1$, so if $\mathcal{B} \neq \emptyset$, picking any $S \in \mathcal{B}$ and $s \in S$ gives $S - s \in \mathcal{B}$ with $0 \in S - s$, contradiction.
- If $d = 2$ and $N$ is even (so $M$ and $N$ are both even), suppose for contradiction $\mathcal{B} \neq \emptyset$ and take $S \in \mathcal{B}$. Since $0 \notin S + 2j$ for all $j$, every element of $S$ must be **odd**. Set $E := S - (M - 1) \pmod N$. Because $M - 1$ is odd, every element of $E$ is **even** and $|E| = k$. Picking any $e \in E$ (even), $E - e$ contains $0$, so $E - e \notin \mathcal{B}$; since $\mathcal{B}$ is closed under $+2$, it follows that $E \notin \mathcal{B}$, i.e., $E \in \mathcal{R}_k$. Applying $T_1$ gives $T_1(E) = (E + M - 1) \cup \{0\} = S \cup \{0\}$, so $\{3', 0\} \cup (S \cup \{0\})$ is reachable. Finally, let $r \ge 1$ be the least positive integer such that $r(M - 2) \equiv 0 \pmod N$. For each $1 \le j < r$, $0 + j(M-2) \not\equiv 0 \pmod N$ by minimality of $r$, while $(S + j(M-2))$ contains only odd residues (as $M-2$ is even) and never $0$. At step $r$, $0 + r(M-2) \equiv 0 \pmod N$ is deleted by $T_2$, while $S + r(M-2) = S$. Hence $T_2^r(S \cup \{0\}) = S$, so $S \in \mathcal{R}_k$, contradicting $S \in \mathcal{B}$. Thus $\mathcal{B} = \emptyset$.

**Completing Reachability for all $p' \in \{1', \dots, (m-1)'\}$:**
- For any $p' \in \{1', \dots, M'\}$ and any $Y \subseteq \{1, \dots, N\}$, let $t := (p - 3) \bmod M$. By the Claim, $\{3', 0\} \cup (Y a^{-t})$ is reachable; applying $a^t$ yields $\{p'\} \cup Y$.
- For $p' = (m-1)'$ and any $Y \subseteq \{1, \dots, N\}$:
  - if $1 \notin Y$, then $Y \subseteq \{2, \dots, N\}$ is fixed by $b$ and $(\{4'\} \cup Y) \cdot b = \{(m-1)'\} \cup Y$;
  - if $1 \in Y$, then $Y \setminus \{1\} \subseteq \{2, \dots, N\}$ is fixed by $b$ while $3' \in F'$ supplies $0 \xrightarrow{b} 1$, so $(\{3', 0\} \cup (Y \setminus \{1\})) \cdot b = \{(m-1)'\} \cup Y$. $\square$

---

## 4. Conclusion

By Lemmas 1–4, for every $m \ge 6$ and $n \ge 4$, $L(\mathcal{K}_m)$ and $L(\mathcal{L}_n)$ are binary suffix-free regular languages of quotient complexities $m$ and $n$ whose concatenation $L(\mathcal{K}_m) \cdot L(\mathcal{L}_n)$ has quotient complexity exactly $(m-1)2^{n-2}+1$. This resolves the open problem in Brzozowski–Szykuła (`arXiv:1504.05159v4`, line 1765 / *JCSS* 2017) in the affirmative with $c = 5$.

*(Remark: Small-case exhaustive enumeration in `notes/scout-9-screen.md` shows that for $m \in \{3,4\}$ and $n \in \{4,5\}$, $(m-1)2^{n-2}+1$ is not attainable over $\{a,b\}$ — specifically $(3,4)\mapsto 8 < 9$, $(3,5)\mapsto 13 < 17$, $(4,4)\mapsto 12 < 13$, $(4,5)\mapsto 24 < 25$ — whereas $(5,5)$ already attains $33 = 4 \cdot 2^3 + 1$ over $\{a,b\}$.)*
