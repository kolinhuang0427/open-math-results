# Proof: Complete Enumeration of Fibonacci Minimal Words of Order $n$

**Target:** Ming-wei Wang and Jeffrey Shallit, *On Minimal Words With Given Subword Complexity*, *Electron. J. Combin.* **5** (1998), `#R35`, Section 0, p. 2.

Throughout, $F_1 = F_2 = 1$ and $F_k = F_{k-1} + F_{k-2}$ for $k > 2$, so $\sum_{i=1}^k F_i = F_{k+2} - 1$ for $k \ge 1$. For any finite binary word $w \in \{0, 1\}^*$, let $P_w(m)$ be the number of distinct contiguous subwords of length $m$ in $w$. A word $w$ satisfies $\mathcal{P}_{f(n)}$ if $P_w(m) = F_{m+2}$ for all $1 \le m \le n$, and is a *minimal word of order $n$* if it has minimum possible length among all such words. Let $M(n)$ be the number of minimal words of order $n$ over $\{0, 1\}$.

*(Self-containedness note: Section 3 of Wang & Shallit sketches Cases 1–4 of the lower bound; below we give a complete, gap-free proof of every step from Definition 1.1 onward, relying only on Lemma 1.1, Theorem 1.2, and Lemma 2.1 of the paper, each of which we also recall and verify.)*

---

## Theorem

1. $M(1) = 2$ and $M(2) = 8$.
2. For every integer $n \ge 3$, let $S_k$ be the set of `11`-free binary words of length $k$ ($|S_k| = F_{k+2}$), let $G_n = (S_n, E_n)$ be the word graph of Definition 1.1 (edges $(aw, wb)$ with $a, b \in \{0, 1\}$ and $aw \ne wb$), and set $s = 10^{n-1}$, $t = 10^{n-2}1$. Define $x : S_n \to \{1, 2\}$ by
   $$x(v) = \begin{cases} 2 & \text{if } v[1] = v[n] = 0 \text{ and } \#_1(v) \ge 2, \\ 1 & \text{otherwise.} \end{cases}$$
   Let $B_n = \{w \in S_{n-1} : w[1] = w[n-1] = 0,\ w \ne 0^{n-1}\}$, so $|B_n| = F_{n-1} - 1$. Define the loopless simple weighted directed graph $H_n$ on $V(H_n) = (S_n \setminus \{0w : w \in B_n\})$ (cardinality $2F_n + 1$), with projection $\rho : S_n \to V(H_n)$ given by $\rho(0w) = 1w$ for $w \in B_n$ and $\rho(v) = v$ otherwise, and weighted directed edges:
   - $s \xrightarrow{1} 0^n$, $0^n \xrightarrow{1} 0^{n-1}1$, $0^{n-1}1 \xrightarrow{1} \rho(0^{n-2}10)$, $010^{n-2} \xrightarrow{1} t$, and $t \xrightarrow{1} s$;
   - for each $w \in S_{n-1}$ with $w[1] = 1$ and $w \ne 10^{n-2}$: $0w \xrightarrow{1} \rho(wb)$ for each $b \in \{0, 1\}$ with $wb \in S_n$ (note $x(wb) = 1$);
   - for each $w \in S_{n-1}$ with $w[1] = 0$, $w[n-1] = 1$, and $w \ne 0^{n-2}1$: $aw \xrightarrow{1} \rho(w0)$ for each $a \in \{0, 1\}$ with $aw \in S_n$ (note $x(aw) = 1$);
   - for each $w \in B_n$: $1w \xrightarrow{x(0w)} \rho(w0)$ and $1w \xrightarrow{1} \rho(w1)$.

   Let $\widetilde{L}_n$ be the $2F_n \times 2F_n$ integer matrix obtained by deleting the row and column of $s$ from the weighted out-degree Laplacian $L(H_n)_{u,u} = \sum_{u \to v} \mathrm{wt}(u \to v)$, $L(H_n)_{u,v} = -\mathrm{wt}(u \to v)$ ($u \ne v$). Then
   $$M(n) = 4 \det(\widetilde{L}_n) = 4 \, t(H_n, s),$$
   where $t(H_n, s)$ is the weighted number of spanning in-arborescences of $H_n$ rooted at $s$.

*(Remark: further eliminating all out-degree-$1$ vertices of $H_n$, every one of which has its unique outgoing edge of weight $1$, gives a $(F_n - 2) \times (F_n - 2)$ integer matrix $\widehat{K}_n$ with $\det(\widehat{K}_n) = \det(\widetilde{L}_n)$.)*

---

## Step 1: Small Orders $n = 1$ and $n = 2$

- **$n = 1$:** $f(1) = F_3 = 2$, so a word must contain both `0` and `1`. The shortest such words have length $2$: `01` and `10`. Thus $M(1) = 2$.
- **$n = 2$:** $f(1) = 2$, $f(2) = F_4 = 3$. A word with $3$ distinct $2$-subwords must have length at least $3 + 2 - 1 = 4$. Among the $2^4 = 16$ binary words of length $4$, exactly $8$ contain $3$ distinct $2$-subwords (and all $8$ automatically contain both `0` and `1`):
  `0010`, `0011`, `0100`, `0110`, `1001`, `1011`, `1100`, `1101`.
  (Note that `0011` and `1100` contain both `00` and `11`, which is why Theorem 1.2 requires $n > 2$.) Thus $M(2) = 8$.

---

## Step 2: Reduction to Case 1 Complete Walks in $G_n$ ($n \ge 3$)

Fix $n \ge 3$. First observe $|S_k| = F_{k+2}$ for all $k \ge 1$ (Lemma 1.1: $S_k$ splits into `0`-starting words in bijection with $S_{k-1}$ and `10`-starting words in bijection with $S_{k-2}$, with $|S_1| = 2 = F_3$ and $|S_2| = 3 = F_4$).

**Sublemma 2.1 (Symmetry and bijection with complete walks).** Every word $w$ of length $F_n + F_{n+2}$ possessing $\mathcal{P}_{f(n)}$ omits either `00` or `11`, and never both. The `11`-free such words are in bijection with complete walks $P = (v_1, \dots, v_m)$ in $G_n$ (visiting every vertex of $S_n$ at least once) of length $m - 1 = F_n + F_{n+2} - n$ (so $m = F_n + F_{n+2} - n + 1$ total vertex visits).

*Proof.* Since $P_w(2) = F_4 = 3$, $w$ omits at least one word in $\{00, 01, 10, 11\}$ and cannot omit two (else $P_w(2) \le 2$). If $w$ omits `01`, then $w \in 1^* 0^*$, so its $3$-subwords lie in $\{111, 110, 100, 000\}$ and $P_w(3) \le 4 < 5 = F_5$, contradiction; symmetrically, $w$ cannot omit `10`. Hence $w$ omits either `00` or `11`, never both (Theorem 1.2).

For a `11`-free word $w = a_1 a_2 \cdots a_L$ of length $L = F_n + F_{n+2}$, consider its sequence of length-$n$ subwords $v_r = a_r \cdots a_{r+n-1} \in S_n$ for $1 \le r \le m := L - n + 1$. Clearly $P_w(n) = F_{n+2} = |S_n|$ iff every vertex of $S_n$ appears at least once among $v_1, \dots, v_m$. Conversely, if every $v \in S_n$ appears in $w$, then for every $1 \le k \le n$ and every $u \in S_k$, the word $u 0^{n-k}$ belongs to $S_n$ and hence occurs in $w$, so $P_w(k) \ge |S_k| = F_{k+2}$; since $w$ is `11`-free, $P_w(k) \le |S_k| = F_{k+2}$, giving $P_w(k) = F_{k+2}$ automatically.

Finally, no consecutive pair $(v_r, v_{r+1})$ can satisfy $v_r = v_{r+1}$: if $aw = wb$ with $aw = wb$, then all characters of $aw$ are equal, so (being `11`-free) $v_r = v_{r+1} = 0^n$; deleting one `0` from that run of length $n + 1$ removes only a duplicate copy of $0^n$ while preserving every other subword of length $\le n$, giving a strictly shorter word possessing $\mathcal{P}_{f(n)}$, contradicting minimality (since the length lower bound $L \ge F_n + F_{n+2}$ is proved in Sublemma 2.2 below — note that deleting any self-loop strictly decreases $m$, so Sublemma 2.2 applied to the shortened walk yields the contradiction without circularity). Thus every $(v_r, v_{r+1})$ is an edge of $G_n$, and the map $w \mapsto (v_1, \dots, v_m)$ is a bijection between `11`-free words of length $F_n + F_{n+2}$ possessing $\mathcal{P}_{f(n)}$ and complete walks in $G_n$ of length $F_n + F_{n+2} - n$. $\square$

*(Check on self-loop elimination: given any `11`-free word $w$ satisfying $\mathcal{P}_{f(n)}$, repeatedly contracting any factor $0^{n+1} \to 0^n$ produces a walk $P'$ in $G_n$ visiting every vertex of $S_n$ with $|P'| \le |w| - n + 1$; Sublemma 2.2 shows $|P'| \ge F_n + F_{n+2} - n + 1$, so $|w| \ge F_n + F_{n+2}$ with equality only if no contraction occurred, i.e., $w$ contains no $0^{n+1}$.)*

Recall the partition of $V(G_n) = S_n$ (Lemma 2.1):
- For $0 \le i \le n - 1$, $V_i$ consists of words in $S_n$ beginning with exactly $n - i$ zeros; $|V_0| = 1$ ($V_0 = \{0^n\}$), $|V_1| = 1 = F_1$ ($V_1 = \{0^{n-1}1\}$), $|V_2| = 1 = F_2$ ($V_2 = \{0^{n-2}10\}$), and for $3 \le i \le n - 1$, words in $V_i$ have the form $0^{n-i} 10 u$ with $u \in S_{i-2}$, so $|V_i| = |S_{i-2}| = F_i$.
- $V_n = \{v \in S_n : v[1] = 1\} = \bigsqcup_{i=0}^{n-2} V_n^i$, where $V_n^i$ consists of words starting with $10^{n-i-1}$ ($1$ followed by $n-i-1$ zeros, and then a `1` if $i \ge 1$): specifically $V_n^0 = \{10^{n-1}\} = \{s\}$ ($|V_n^0| = 1$), $V_n^1 = \{10^{n-2}1\} = \{t\}$ ($|V_n^1| = 1 = F_1$), and for $2 \le i \le n - 2$, $V_n^i = \{1 v[2..n] : v \in V_i\}$ ($|V_n^i| = |V_i| = F_i$). By Lemma 1.1, $|V_n| = 1 + \sum_{i=1}^{n-2} F_i = F_n$.
- Edges of $G_n$: for $0 \le i \le n - 1$, every vertex in $V_i$ points only into $V_{i+1}$; for $1 \le i \le n - 2$, every vertex in $V_n^i$ points only into $V_{i+1}$; and $s \in V_n^0$ points to $0^n \in V_0$ and $0^{n-1}1 \in V_1$. Conversely, every incoming edge to $V_i$ ($2 \le i \le n - 1$) originates in $V_{i-1} \cup V_n^{i-1}$, every incoming edge to $V_n$ originates in $V_{n-1}$, every incoming edge to $V_0$ originates at $s$, and every incoming edge to $V_1$ originates in $V_0 \cup \{s\}$.

**Sublemma 2.2 (Complete lower bound and exact endpoint characterization — Corollary 3.2.1).** Let $n \ge 3$ and let $P = (v_1, \dots, v_m)$ be any complete walk in $G_n$. Then $m \ge F_n + F_{n+2} - n + 1$ (so length $m - 1 \ge F_n + F_{n+2} - n$). Equality holds if and only if:
- every vertex of $V_n \cup V_0 \cup V_1$ is visited exactly once, AND
- either **(Case 1)** $v_1 = s = 10^{n-1}$ and $v_m = t = 10^{n-2}1$, or **(Case 2)** $v_1 = t = 10^{n-2}1$ and $v_m = 0^{n-1}1$.

*Proof.* For each $v \in S_n$, let $z(v) \ge 1$ be the number of indices $r \in \{1, \dots, m\}$ with $v_r = v$. Set $y_i = \sum_{v \in V_i} z(v)$ ($0 \le i \le n$), $x_i = \sum_{v \in V_n^i} z(v)$ ($0 \le i \le n - 2$), and $x_{n-1} = 0$, $V_n^{n-1} = \emptyset$. Define $a \in \{0, \dots, n\}$ by $v_1 \in V_a$, and define $b \in \{0, \dots, n - 1\}$ by $v_m \in V_b$ if $v_m \notin V_n$, or $v_m \in V_n^b$ if $v_m \in V_n$ (so $b \le n - 2$ whenever $v_m \in V_n$).

For each $i \in \{2, \dots, n\}$, counting transitions $(v_r, v_{r+1})$ leaving $V_{i-1} \cup V_n^{i-1}$ (which all enter $V_i$) against transitions entering $V_i$ (which all leave $V_{i-1} \cup V_n^{i-1}$) gives
$$y_i - \mathbf{1}_{v_1 \in V_i} = (y_{i-1} + x_{i-1}) - \mathbf{1}_{v_m \in V_{i-1} \cup V_n^{i-1}}.$$
Observe that $v_1 \in V_i \iff a = i$, and $v_m \in V_{i-1} \cup V_n^{i-1} \iff b = i - 1$ (including $i = n$, since $v_m \in V_n$ forces $b \le n - 2 < n - 1$). Thus
$$y_{i-1} = y_i - x_{i-1} + \mathbf{1}_{b = i-1} - \mathbf{1}_{a = i} \qquad (2 \le i \le n).$$
Summing from $i = j + 1$ to $n$ and using $y_n = \sum_{r=0}^{n-2} x_r$ (and $x_{n-1} = 0$) gives
$$y_j = \sum_{r=0}^{j-1} x_r + \mathbf{1}_{b \ge j} - \mathbf{1}_{a \ge j+1} \qquad (1 \le j \le n - 1). \tag{1}$$
For $j = 1$, this also holds directly: transitions leaving $V_0 \cup V_n^0$ enter $V_0 \cup V_1$, and all transitions entering $V_0 \cup V_1$ leave $V_0 \cup V_n^0$, so $y_0 + y_1 - \mathbf{1}_{a \le 1} = y_0 + x_0 - \mathbf{1}_{b = 0}$, hence $y_1 = x_0 + \mathbf{1}_{a \le 1} - \mathbf{1}_{b = 0} = x_0 + \mathbf{1}_{b \ge 1} - \mathbf{1}_{a \ge 2}$ (matching (1) at $j = 1$).

Since $P$ is complete, $y_0 \ge 1$, $y_1 \ge 1$, $x_0 \ge 1$, and $x_r \ge F_r$ ($1 \le r \le n - 2$). Hence $\sum_{r=0}^{j-1} x_r \ge 1 + \sum_{r=1}^{j-1} F_r = F_{j+1}$ for every $1 \le j \le n - 1$, and $y_n \ge F_n$. For $j = 1$, since $F_2 = 1$, we have the sharpened bound $y_1 \ge \max(1, 1 + \mathbf{1}_{b \ge 1} - \mathbf{1}_{a \ge 2}) = 1 + \mathbf{1}_{b \ge 1} - \mathbf{1}_{a \ge 2} + \mathbf{1}_{b = 0 \land a \ge 2}$. Summing over $j = 0, \dots, n$ and using $\sum_{j=1}^{n-1} F_{j+1} = F_{n+2} - 2$:
$$m = \sum_{j=0}^n y_j \ge 1 + (F_{n+2} - 2) + F_n + b - \max(a - 1, 0) + \mathbf{1}_{b = 0 \land a \ge 2} = F_n + F_{n+2} - 1 + \Delta(a, b),$$
where $\Delta(a, b) := b - \max(a - 1, 0) + \mathbf{1}_{b = 0 \land a \ge 2}$. We check $\Delta(a, b) \ge 2 - n$ for all $a \in \{0, \dots, n\}$, $b \in \{0, \dots, n - 1\}$ (with $n \ge 3$):
- If $a = n$ and $b = 1$: $\Delta(n, 1) = 1 - (n - 1) + 0 = 2 - n$.
- If $a = n$ and $b = 0$: $\Delta(n, 0) = 0 - (n - 1) + 1 = 2 - n$.
- If $a = n$ and $b \ge 2$: $\Delta(n, b) = b - (n - 1) \ge 3 - n > 2 - n$.
- If $a \le n - 1$ and $b \ge 1$: $\Delta(a, b) \ge 1 - (n - 2) = 3 - n > 2 - n$.
- If $2 \le a \le n - 1$ and $b = 0$: $\Delta(a, 0) = 1 - (a - 1) = 2 - a \ge 3 - n > 2 - n$.
- If $a \le 1$ and $b = 0$: $\Delta(a, 0) = 0 > 2 - n$ (since $n \ge 3$).

Thus $m \ge F_n + F_{n+2} - n + 1$ always. Moreover, equality forces $a = n$, $b \in \{0, 1\}$, and $z(v) = 1$ for every $v \in V_0 \cup V_1 \cup V_n$ (so $x_0 = 1$, $x_r = F_r$ for $1 \le r \le n - 2$, $y_0 = y_1 = 1$).
- Could $b = 0$? Then (1) at $j = 1$ gives $y_1 = x_0 + 0 - 1 = 0$, contradicting $y_1 = 1$. Hence $b = 1$, so $v_m \in V_1 \cup V_n^1 = \{0^{n-1}1, t\}$.
- Next we show $v_1 \in \{s, t\}$. For $n = 3$, $V_3 = \{s, t\}$, so this holds vacuously. For $n \ge 4$, assume for contradiction that $v_1 \in V_n \setminus \{s, t\}$, and define $w_j = 0^j 1 0^{n-j-1} \in V_{n-j}$ for $1 \le j \le n - 2$. We prove $z(w_j) \ge 2$ by induction on $j$:
  - $w_1 = 010^{n-2} \in V_{n-1}$: children are $\{10^{n-1}, 10^{n-2}1\} = \{s, t\}$, sole parent of $\{s, t\}$. Since $v_1 \notin \{s, t\}$, all $2$ visits to $\{s, t\}$ are preceded by $w_1$, so $z(w_1) \ge 2$.
  - $w_j = 0^j 1 0^{n-j-1} \in V_{n-j}$ ($2 \le j \le n - 2$): note $w_j$ ends in `0` (since $n - j - 1 \ge 1$), so its children are $w_{j-1} = 0^{j-1}10^{n-j}$ and $u_j = 0^{j-1}10^{n-j-1}1$, both in $V_{n-j+1}$ (so $v_1 \notin \{w_{j-1}, u_j\}$). Their only other parent is $p_j = 10^{j-1}10^{n-j-1} \in V_n$ (since $j - 1 \ge 1$, $p_j$ is `11`-free!), which has $z(p_j) = 1$. Every visit to $\{w_{j-1}, u_j\}$ is preceded by a visit to $\{w_j, p_j\}$, so $z(w_j) + z(p_j) \ge z(w_{j-1}) + z(u_j) \ge 2 + 1 = 3$, hence $z(w_j) \ge 2$!
  - Note for $j = n - 2$: $w_{n-2} = 0^{n-2}10 \in V_2$. Its only parents are $0^{n-1}1 \in V_1$ and $t = 10^{n-2}1 \in V_n^1$, and $v_1 \ne w_{n-2}$. Thus $z(0^{n-1}1) + z(t) - \mathbf{1}_{v_m \in \{0^{n-1}1, t\}} \ge z(w_{n-2}) \ge 2$. Since $v_m \in \{0^{n-1}1, t\}$ and $z(0^{n-1}1) = z(t) = 1$, the LHS is $1$, contradicting $1 \ge 2$.
- Finally, pair $v_1$ and $v_m$:
  - If $v_1 = s = 10^{n-1}$, then $0^n$ has sole parent $s$ and $v_1 \ne 0^n$, so the unique outgoing edge from $s$ (since $z(s) = 1$) must be $s \to 0^n$. Then $0^n$ has sole outgoing edge $0^n \to 0^{n-1}1$. If $v_m = 0^{n-1}1$, the walk terminates at $s \to 0^n \to 0^{n-1}1$, visiting only $3 < 5 \le |S_n|$ vertices, impossible. Hence $v_m = t$.
  - If $v_1 = t = 10^{n-2}1$, then $s$ must be entered from its sole parent $w_1 = 010^{n-2}$, so $s$'s unique outgoing edge goes to $0^n$, which goes to $0^{n-1}1$. If $v_m = t$, then $t$ has both in-degree $0$ (since $v_1 = t$ and $z(t) = 1$) and out-degree $0$ (since $v_m = t$ and $z(t) = 1$), so $P = (t)$, length $0$, impossible. Hence $v_m = 0^{n-1}1$.

The converse (that any complete walk satisfying Case 1 or Case 2 with $z(v) = 1$ on $V_n \cup V_0 \cup V_1$ achieves $m = F_n + F_{n+2} - n + 1$) follows immediately from equality in every inequality above: $y_0 = y_1 = x_0 = 1$, $x_r = F_r$ ($1 \le r \le n - 2$), $y_j = F_{j+1} - 1$ ($2 \le j \le n - 1$), $y_n = F_n$, sum $= F_n + F_{n+2} - n + 1$. $\square$

**Four-fold symmetry.** For $n \ge 3$:
- Binary complement $0 \leftrightarrow 1$ maps `11`-free minimal words bijectively onto `00`-free minimal words; these sets are disjoint by Sublemma 2.1.
- Word reversal maps a `11`-free word $w$ to a `11`-free word $w^{\mathrm{rev}}$ of the same length with $P_{w^{\mathrm{rev}}}(m) = P_w(m)$ for all $m$. If $w$ belongs to Case 1, its prefix of length $n$ is $s = 10^{n-1}$ and its suffix of length $n$ is $t = 10^{n-2}1$; hence $w^{\mathrm{rev}}$ has prefix $t^{\mathrm{rev}} = 10^{n-2}1 = t$ and suffix $s^{\mathrm{rev}} = 0^{n-1}1$, placing $w^{\mathrm{rev}}$ in Case 2 (and vice versa). Since $s \ne t$, Cases 1 and 2 are disjoint.

Hence, letting $C(n)$ be the number of Case 1 complete walks in $G_n$ of length $F_n + F_{n+2} - n$, we have
$$M(n) = 4 \, C(n) \qquad (n \ge 3).$$

---

## Step 3: Unique Forced Vertex Multiplicities $x(v) \in \{1, 2\}$

Fix $n \ge 3$ and let $P = (v_1, \dots, v_m)$ be any Case 1 complete walk of length $F_n + F_{n+2} - n$ in $G_n$ ($v_1 = s = 10^{n-1}$, $v_m = t = 10^{n-2}1$), with vertex visit counts $z(v) \ge 1$.

**Sublemma 3.1.** $z(v) = x(v)$ for every $v \in S_n$, where $x(v) = 2$ if $v[1] = v[n] = 0$ and $\#_1(v) \ge 2$, and $x(v) = 1$ otherwise.

*Proof.* By Sublemma 2.2, $z(v) = 1 = x(v)$ for every $v \in V_0 \cup V_1 \cup V_n$. (Indeed, vertices in $V_n$ begin with `1`, $0^n$ has $\#_1 = 0$, and $0^{n-1}1$ ends with `1`.)

We prove $z(v) = x(v)$ for $v \in V_j$ by downward induction on $j = n - 1, n - 2, \dots, 2$. Fix $v \in V_j$ ($2 \le j \le n - 1$), so $v[1] = 0$ and $v$ starts with exactly $n - j$ zeros (hence $v[n - j + 1] = 1$, with $2 \le n - j + 1 \le n - 1$). Let $C(v) = \{v[2..n]0, v[2..n]1\} \cap S_n \subseteq V_{j+1}$ be the set of children of $v$, and let $v' = 1v[2..n]$. Notice $v' \in S_n$ iff $v[2] = 0$ (i.e., $j \le n - 2$), and when $v' \in S_n$, $v'$ lies in $V_n^j$, so $v' \notin \{s, t\}$ (since $j \ge 2$) and $z(v') = 1$. Moreover, $C(v)$ is the exact set of children of $\{v, v'\} \cap S_n$, and $\{v, v'\} \cap S_n$ is the exact set of parents of $C(v)$ (note $v \ne s, t$ and $v' \ne s, t$). Flow conservation (transitions leaving $\{v, v'\} \cap S_n$ equal transitions entering $C(v)$) therefore gives
$$z(v) + \mathbf{1}_{v' \in S_n} = \sum_{c \in C(v)} \bigl(z(c) - \mathbf{1}_{c = s}\bigr). \tag{2}$$
By the induction hypothesis (or base case $V_n$ when $j = n - 1$), $z(c) = x(c)$ for all $c \in C(v)$. We check all cases:

1. **$v[n] = 1$:** Then $v[2..n]1$ ends in `11`, so $C(v) = \{c_0\}$ where $c_0 = v[2..n]0$. Since $c_0[n - 1] = 1$ and $n - 1 \ge 2$, $c_0 \ne s$. Moreover $v[n - j + 1] = 1$ with $n - j + 1 \le n - 1 < n$, so $\#_1(v) \ge 2$ and hence $\#_1(c_0) = \#_1(v) \ge 2$.
   - If $j = n - 1$: $v[2] = 1$, so $v' \notin S_n$ and $c_0[1] = 1$, giving $x(c_0) = 1$ and $z(v) = 1 - 0 = 1 = x(v)$.
   - If $2 \le j \le n - 2$: $v[2] = 0$, so $v' \in S_n$ and $c_0[1] = c_0[n] = 0$ with $\#_1(c_0) \ge 2$, giving $x(c_0) = 2$ and $z(v) = 2 - 1 = 1 = x(v)$.
2. **$v[n] = 0$:** Then $C(v) = \{c_0, c_1\}$ where $c_0 = v[2..n]0$ and $c_1 = v[2..n]1$. Always $c_1 \ne s$ and $x(c_1) = 1$ (since $c_1[n] = 1$), and $c_0 = s \iff v = 010^{n-2}$.
   - If $v = 010^{n-2}$ ($j = n - 1$, $\#_1(v) = 1$): $v' \notin S_n$, $c_0 = s$, $c_1 = t$, so $z(v) = (1 - 1) + 1 = 1 = x(v)$.
   - If $j = n - 1$ and $v \ne 010^{n-2}$ ($\#_1(v) \ge 2$): $v' \notin S_n$, $c_0 \in V_n \setminus \{s\}$ so $x(c_0) = 1$, giving $z(v) = 1 + 1 - 0 = 2 = x(v)$.
   - If $2 \le j \le n - 2$ and $\#_1(v) = 1$: $v' \in S_n$, $c_0 \ne s$, $\#_1(c_0) = 1$ so $x(c_0) = 1$, giving $z(v) = 1 + 1 - 1 = 1 = x(v)$.
   - If $2 \le j \le n - 2$ and $\#_1(v) \ge 2$: $v' \in S_n$, $c_0 \ne s$, $c_0[1] = c_0[n] = 0$ with $\#_1(c_0) = \#_1(v) \ge 2$ so $x(c_0) = 2$, giving $z(v) = 2 + 1 - 1 = 2 = x(v)$.

This completes the induction. $\square$

---

## Step 4: Exact $2 \times 2$ Block Decomposition and BEST's Theorem

By adding the single dummy directed edge $e^* = (t \to s)$ of multiplicity $1$ to a Case 1 complete walk $P$ (which starts at $s$ and ends at $t$), we obtain a bijection between Case 1 complete walks of length $F_n + F_{n+2} - n$ and **unlabeled directed Eulerian trails** (viewed as vertex sequences starting at $s$ and ending with the unique edge $e^*$) of multigraphs $M$ on vertex set $S_n$ satisfying:
1. $M$ uses only directed edges from $E_n \cup \{e^*\}$, with $m(e^*) = 1$ and $m(010^{n-2} \to s) = 0$ (since $s$ has total in-degree $x(s) = 1$, already saturated by $e^*$);
2. $\sum_{c} m(u \to c) = \sum_{p} m(p \to u) = x(u)$ for every $u \in S_n$;
3. $M$ is strongly connected (equivalently, admits a spanning in-arborescence rooted at $s$, since $M$ is Eulerian/balanced with $x(u) \ge 1$ everywhere).

(Since $G_n$ is a simple digraph and $e^* = (t \to s) \notin E_n$ — indeed, $t = 10^{n-2}1$ has sole child $0^{n-2}10 \ne 10^{n-1} = s$ for $n \ge 3$ — the edge set $E_n \cup \{e^*\}$ has no parallel underlying edges; thus every walk is uniquely determined by its sequence of vertices.)

Let $\mathcal{M}_n$ be the set of all nonnegative integer edge-multiplicity functions $m : E_n \cup \{e^*\} \to \mathbb{Z}_{\ge 0}$ satisfying (1) and (2). Every edge $(aw, wb) \in E_n$ has a unique middle word $w \in S_{n-1}$. Moreover, for distinct $w, w' \in S_{n-1}$, the parent sets $P(w) = \{0w, 1w\} \cap S_n$ and $P(w')$ are pairwise disjoint, and the child sets $C(w) = \{w0, w1\} \cap S_n$ and $C(w')$ are pairwise disjoint. Therefore (2) decomposes into completely independent systems, one for each $w \in S_{n-1}$:

1. **$w = 0^{n-1}$:** Excluding the self-loop $0^n \to 0^n$ and accounting for $e^*$ entering $s$, the only edges are $s \to 0^n$ and $0^n \to 0^{n-1}1$, forced to multiplicity $1$ (since $x(s) = x(0^n) = x(0^{n-1}1) = 1$).
2. **$w = 0^{n-2}1$:** $P(w) = \{0^{n-1}1, t\}$ and $C(w) = \{0^{n-2}10\}$. Since $e^*$ saturates the out-degree $x(t) = 1$ of $t$, $m(t \to 0^{n-2}10) = 0$, forcing $m(0^{n-1}1 \to 0^{n-2}10) = 1$.
3. **$w[1] = 1$:** $P(w) = \{0w\}$ (size $1$). If $w = 10^{n-2}$, the edge $010^{n-2} \to s$ has $m = 0$, forcing $m(010^{n-2} \to t) = 1$. Otherwise $s \notin C(w)$ and every $c \in C(w)$ starts with `1` (so $x(c) = 1$), forcing $m(0w \to c) = 1$ for every $c \in C(w)$. (Note that the sum over $c \in C(w)$ is $|C(w)| = x(0w)$.)
4. **$w[1] = 0$, $w[n-1] = 1$, $w \ne 0^{n-2}1$:** $C(w) = \{w0\}$ (size $1$), $P(w) = \{0w, 1w\}$, and both parents end in `1` (so $x(0w) = x(1w) = 1$), forcing $m(p \to w0) = 1$ for every $p \in P(w)$.
5. **$w \in B_n$ (i.e., $w[1] = w[n-1] = 0$, $w \ne 0^{n-1}$):** Then $P(w) = \{p_0 := 0w, p_1 := 1w\}$ and $C(w) = \{c_0 := w0, c_1 := w1\}$ all lie in $S_n \setminus \{s, t\}$ (since $w \ne 0^{n-1}$ ensures $c_1 \ne s$ and $p_1 \ne s$, and $w[n-1] = 0$ ensures $p_1 \ne t$ and $c_1 \ne t$). Also $x(p_1) = x(c_1) = 1$ (since $p_1[1] = 1$ and $c_1[n] = 1$), while $x(p_0) = x(c_0) =: x_w \in \{1, 2\}$ (both begin and end in `0`, and $\#_1(0w) = \#_1(w) = \#_1(w0)$). The $2 \times 2$ nonnegative integer matrix with row sums $(x_w, 1)$ and column sums $(x_w, 1)$ is parameterized bijectively by $k_w := m(p_1 \to c_1) \in \{0, 1\}$:
   $$m(p_0 \to c_0) = x_w - 1 + k_w, \quad m(p_0 \to c_1) = 1 - k_w, \quad m(p_1 \to c_0) = 1 - k_w, \quad m(p_1 \to c_1) = k_w.$$

Notice two crucial consequences:
- $\mathcal{M}_n$ is in exact bijection with $\{0, 1\}^{B_n}$; write $m_k$ for the multiplicity function corresponding to $k \in \{0, 1\}^{B_n}$, and $G(k)$ for the resulting multigraph.
- Every edge in Cases 1–4 has multiplicity $1$, and in Case 5 every entry lies in $\{0, 1\}$ except $m_k(p_0 \to c_0) = 2$ precisely when $x_w = 2$ and $k_w = 1$. Hence
  $$\prod_{e \in E_n \cup \{e^*\}} m_k(e)! = 2^{\#\{w \in B_n : x_w = 2,\ k_w = 1\}}.$$

**Application of BEST's theorem.** For a fixed $k \in \{0, 1\}^{B_n}$, consider $G(k)$ with parallel edges temporarily labeled distinctly. Every vertex $u \in S_n$ has $d^+(u) = d^-(u) = x(u) \in \{1, 2\}$, so $(d^+(u) - 1)! = 1$ for every $u \in S_n$. Fixing the unique edge $e^* = (t \to s)$ as the last edge chooses a unique representative of each cyclic Eulerian circuit (starting at $s$). By the BEST theorem (van Aardenne-Ehrenfest–de Bruijn–Smith–Tutte) together with Tutte's directed Matrix-Tree theorem, the number of labeled Eulerian circuits ending with $e^*$ is $t(G(k), s) = \det L(k)_{s,s}$, where $L(k)_{u,u} = x(u)$, $L(k)_{u,v} = -m_k(u \to v)$ ($u \ne v$), and $L(k)_{s,s}$ denotes the principal minor obtained by deleting row $s$ and column $s$. (If $G(k)$ is not strongly connected, then no spanning in-arborescence rooted at $s$ exists, so $\det L(k)_{s,s} = 0$.)

Because parallel copies of an edge $(u \to v)$ with $m_k(u \to v) = 2$ are indistinguishable as vertex sequences (and swapping the two labels on any labeled circuit yields a distinct labeled circuit, since all $2$ copies appear at distinct positions in the sequence), each unlabeled trail corresponds to exactly $\prod_e m_k(e)!$ labeled circuits. Summing over all $k \in \{0, 1\}^{B_n}$ gives:
$$C(n) = \sum_{k \in \{0, 1\}^{B_n}} \frac{\det L(k)_{s,s}}{2^{\#\{w \in B_n : x_w = 2,\ k_w = 1\}}}. \tag{3}$$

*(Note: $B_3 = \emptyset$, so for $n = 3$ the sum has a single term.)*

---

## Step 5: Exact Exterior-Algebra Collapse to a Single Determinant

Identify $\mathbb{Z}^{S_n \setminus \{s\}}$ with the free abelian group having standard basis $\{e_u : u \in S_n \setminus \{s\}\}$, and set $e_s := 0$ for notational uniformity. For each $k \in \{0, 1\}^{B_n}$ and each $u \in S_n \setminus \{s\}$, let $r_u(k) \in \mathbb{Z}^{S_n \setminus \{s\}}$ be row $u$ of $L(k)_{s,s}$.

- For every $u \notin \bigcup_{w \in B_n} \{0w, 1w\}$, row $r_u(k) = r_u$ is independent of $k$ (given by Cases 1–4 and $r_t = e_t$).
- For each $w \in B_n$, letting $p_0 = 0w$, $p_1 = 1w$, $c_0 = w0$, $c_1 = w1$ (all in $S_n \setminus \{s\}$), rows $r_{p_0}(k)$ and $r_{p_1}(k)$ depend only on $k_w$ and no other row depends on $k_w$.

In the exterior algebra $\bigwedge^2 \mathbb{Q}^{S_n \setminus \{s\}}$, define for each $w \in B_n$:
$$R_w := \sum_{k_w \in \{0, 1\}} 2^{-k_w \mathbf{1}_{x_w = 2}} \, r_{p_0}(k_w) \wedge r_{p_1}(k_w).$$

We evaluate $R_w$ in both cases using $e_{c_1} \wedge e_{c_0} + e_{c_0} \wedge e_{c_1} = 0$ and alternating bilinearity:

- **Case $x_w = 1$:**
  - $k_w = 0$: $(e_{p_0} - e_{c_1}) \wedge (e_{p_1} - e_{c_0}) = e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge e_{c_0} - e_{c_1} \wedge e_{p_1} + e_{c_1} \wedge e_{c_0}$.
  - $k_w = 1$: $(e_{p_0} - e_{c_0}) \wedge (e_{p_1} - e_{c_1}) = e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge e_{c_1} - e_{c_0} \wedge e_{p_1} + e_{c_0} \wedge e_{c_1}$.
  - Sum:
    $$R_w = 2 e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge (e_{c_0} + e_{c_1}) - (e_{c_0} + e_{c_1}) \wedge e_{p_1}.$$
    On the other hand, expanding $(e_{p_0} - e_{p_1}) \wedge (2 e_{p_1} - e_{c_0} - e_{c_1})$ yields (using $e_{p_1} \wedge e_{p_1} = 0$):
    $$2 e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge (e_{c_0} + e_{c_1}) - (e_{c_0} + e_{c_1}) \wedge e_{p_1} = R_w.$$

- **Case $x_w = 2$:**
  - $k_w = 0$: $(2 e_{p_0} - e_{c_0} - e_{c_1}) \wedge (e_{p_1} - e_{c_0}) = 2 e_{p_0} \wedge e_{p_1} - 2 e_{p_0} \wedge e_{c_0} - e_{c_0} \wedge e_{p_1} - e_{c_1} \wedge e_{p_1} + e_{c_1} \wedge e_{c_0}$.
  - $k_w = 1$ (multiplied by $\frac{1}{2}$): $\frac{1}{2}(2 e_{p_0} - 2 e_{c_0}) \wedge (e_{p_1} - e_{c_1}) = (e_{p_0} - e_{c_0}) \wedge (e_{p_1} - e_{c_1}) = e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge e_{c_1} - e_{c_0} \wedge e_{p_1} + e_{c_0} \wedge e_{c_1}$.
  - Sum:
    $$R_w = 3 e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge (2 e_{c_0} + e_{c_1}) - (2 e_{c_0} + e_{c_1}) \wedge e_{p_1}.$$
    Expanding $(e_{p_0} - e_{p_1}) \wedge (3 e_{p_1} - 2 e_{c_0} - e_{c_1})$ (using $e_{p_1} \wedge e_{p_1} = 0$) yields identically:
    $$3 e_{p_0} \wedge e_{p_1} - e_{p_0} \wedge (2 e_{c_0} + e_{c_1}) - (2 e_{c_0} + e_{c_1}) \wedge e_{p_1} = R_w.$$

Thus, uniformly for every $w \in B_n$,
$$R_w = (e_{p_0} - e_{p_1}) \wedge \bigl((x_w + 1) e_{p_1} - x_w e_{c_0} - e_{c_1}\bigr). \tag{4}$$

Fix any ordering of $S_n \setminus \{s\}$, and let $\varepsilon \in \{\pm 1\}$ be the sign of the permutation that orders the non-block rows first followed by the ordered pairs $(0w, 1w)$ for $w \in B_n$ (note $\varepsilon$ is independent of $k$). Since the pairs $\{0w, 1w\}$ are pairwise disjoint, multilinearity of the exterior product and (4) give
$$C(n) \cdot \bigwedge_{u \in S_n \setminus \{s\}} e_u = \sum_{k \in \{0, 1\}^{B_n}} \left(\prod_{w \in B_n} 2^{-k_w \mathbf{1}_{x_w = 2}}\right) \varepsilon \left(\bigwedge_{u \notin \bigcup B_n} r_u\right) \wedge \left(\bigwedge_{w \in B_n} r_{0w}(k_w) \wedge r_{1w}(k_w)\right)$$
$$= \varepsilon \left(\bigwedge_{u \notin \bigcup B_n} r_u\right) \wedge \left(\bigwedge_{w \in B_n} R_w\right) = \det(\widetilde{M}_n) \cdot \bigwedge_{u \in S_n \setminus \{s\}} e_u,$$
where $\widetilde{M}_n$ is the $(F_{n+2} - 1) \times (F_{n+2} - 1)$ integer matrix indexed by $S_n \setminus \{s\}$ whose rows are:
- $r_u$ for every $u \notin \bigcup_{w \in B_n} \{0w, 1w\}$;
- $e_{0w} - e_{1w}$ in row $0w$ and $(x_w + 1) e_{1w} - x_w e_{w0} - e_{w1}$ in row $1w$, for every $w \in B_n$.

Therefore $C(n) = \det(\widetilde{M}_n)$ with zero division!

Finally, eliminate all rows $0w$ ($w \in B_n$): for each $w \in B_n$, perform the elementary column operation $\mathrm{col}(1w) \leftarrow \mathrm{col}(1w) + \mathrm{col}(0w)$ (which preserves the determinant; since the pairs $\{0w, 1w\}$ are pairwise disjoint, these operations commute and do not interact). Row $0w$ becomes $+e_{0w}^T$ (entry $+1$ on the diagonal $(0w, 0w)$ and $0$ in every other column). Cofactor expansion along all $|B_n|$ rows $0w$ multiplies by $\prod (+1) = +1$ and deletes rows and columns $\{0w : w \in B_n\}$. The surviving rows and columns are indexed by $V(H_n) \setminus \{s\} = (S_n \setminus \{0w : w \in B_n\}) \setminus \{s\}$, of cardinality
$$|V(H_n) \setminus \{s\}| = F_{n+2} - 1 - (F_{n-1} - 1) = (F_{n+1} + F_n) - F_{n-1} = 2 F_n.$$
In every surviving row $r$, adding column $0w$ to column $1w$ replaces each basis vector $e_c$ by $e_{\rho(c)}$ (leaving $e_r$ unchanged since $r \in V(H_n)$). We verify that the resulting digraph $H_n$ is loopless and simple:
- No self-loop: for $r \notin \{1w : w \in B_n\}$, $\rho(c) = r$ would require either $c = r$ (no self-loops in $E_n$ except the deleted $0^n \to 0^n$) or $c = 0w', r = 1w'$ with $w' \in B_n$ (contradiction). For $r = 1w$ ($w \in B_n$), $\rho(wb) = 1w$ requires either $wb = 1w$ (forcing $w[1] = 1$, contradicting $w \in B_n$) or $wb = 0w$ (forcing $w = 0^{n-1}$, contradicting $w \in B_n$).
- No parallel edges: a vertex $r$ has at most two children $c_0, c_1$ ending in `0` and `1` respectively, so $\rho(c_0) \ne \rho(c_1)$ since $\rho$ preserves the last character. (And $t$'s sole edge is $t \to s$.)

Hence the surviving $2F_n \times 2F_n$ matrix is exactly $\widetilde{L}_n$, the principal minor of the weighted out-degree Laplacian of $H_n$ deleting row and column $s$. By Tutte's directed Matrix-Tree theorem, $\det(\widetilde{L}_n) = t(H_n, s)$, and therefore
$$M(n) = 4 \, C(n) = 4 \det(\widetilde{L}_n) = 4 \, t(H_n, s)$$
for every integer $n \ge 3$.

*(Note on the $(F_n - 2) \times (F_n - 2)$ reduction: every vertex $u \in V(H_n) \setminus \{s\}$ with out-degree $1$ has its unique outgoing edge $u \to v$ of weight $1$ — all weight-$2$ edges leave $1w$ with $w \in B_n, x_w = 2$, which have out-degree $2$ — so row $u$ is $e_u - e_v$. Performing $\mathrm{col}(v) \leftarrow \mathrm{col}(v) + \mathrm{col}(u)$ and cofactor-expanding along row $u$ removes $u$ with sign $+1$, and repeating until only vertices of out-degree $2$ remain leaves the $(F_n - 2) \times (F_n - 2)$ integer matrix $\widehat{K}_n$ with $\det(\widehat{K}_n) = \det(\widetilde{L}_n)$, where the remaining vertices are $1w$ ($w \in B_n$, $|B_n| = F_{n-1} - 1$) and $0w$ ($w \in S_{n-1}$ starting in `1`, ending in `0`, $w \ne 10^{n-2}$, count $F_{n-2} - 1$), totaling $F_{n-1} + F_{n-2} - 2 = F_n - 2$.)* $\blacksquare$

---

## Verification Summary

Verified with zero-float pure-integer arithmetic in [verify.py](verify.py) (Samuelson–Berkowitz division-free determinant; no `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`pow`/`round`, no `divmod`/`%`/shifts/bitwise ops, imports strictly `['ast', 'sys']`):
- Brute-force word enumeration matches $M(1) = 2$, $M(2) = 8$, $M(3) = 4$, $M(4) = 4$, $M(5) = 8$ (plus all $2^7 = 128$ words checked for $n = 3$).
- Complete-walk DFS in $G_6$ (imposing only Sublemma 2.2's $z(v) = 1$ on $V_0 \cup V_1 \cup V_6$) matches $C(6) = 16$, $M(6) = 64$.
- Explicit reversal bijection and disjointness of Cases 1 and 2 checked for $n = 3..6$.
- Sublemma 2.2 inequality $\Delta(a, b) \ge 2 - n$ checked for all $(a, b)$, $n = 3..15$.
- Sublemma 3.1 exact formula $x(v)$ and sum $\sum x(v) = F_n + F_{n+2} - n + 1$ checked for $n = 3..11$.
- Full BEST-theorem sum (3) over all $2^{F_{n-1}-1}$ multiplicity assignments matches $\det(\widetilde{M}_n) = \det(\widetilde{L}_n) = \det(\widehat{K}_n)$ for $n = 3..8$.
- Exact matrix checks agree with $C(3..10) = 1, 1, 2, 16, 480, 496896, 30457672704, 5882877324631277568$: $H_n$ structure (size $2F_n + 1$, loopless, simple, weights in $\{1, 2\}$) and $\det(\widehat{K}_n)$ for $n = 3..10$, $\det(\widetilde{L}_n)$ for $n = 3..9$, and uncontracted $\det(\widetilde{M}_n)$ plus BEST sum for $n = 3..8$.
- Exact prime factorizations verified: $C(7) = 2^5 \cdot 3 \cdot 5$, $C(8) = 2^8 \cdot 3 \cdot 647$, $C(9) = 2^{10} \cdot 3^3 \cdot 29 \cdot 37987$ ($647, 29, 37987$ prime).
