# Proof: Plan Existence for Chain Causal Graphs with Domain Size 4 ($\mathcal{C}_n^4$) Is $\mathsf{NP}$-Hard

> **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4. It is a self-contained complexity-theoretic proof submitted for internal audit.

## Statement (Table 1 p. 676 and §6 p. 697)

Following Giménez and Jonsson (*JAIR* **34**, 2009, pp. 675–706, §3, Definition 3.1), a $\mathrm{SAS}^+$ planning instance is $P = (V, \mathrm{init}, \mathrm{goal}, A)$, where each variable $v \in V$ has a finite domain $D(v)$, $\mathrm{init}$ is a total assignment, $\mathrm{goal}$ is a partial assignment, and each operator $a = \langle \mathrm{pre}(a); \mathrm{post}(a) \rangle \in A$ sets the variables in $V_{\mathrm{post}(a)}$ when $\mathrm{pre}(a)$ holds. The instance $P$ belongs to $\mathcal{C}_n^k$ iff:
1. $|D(v)| \le k$ for every $v \in V$; and
2. its causal graph $(V, E)$ — containing $(u, v) \in E$ iff $u \ne v$ and some $a \in A$ has $u \in V_{\mathrm{pre}(a)} \cup V_{\mathrm{post}(a)}$ and $v \in V_{\mathrm{post}(a)}$ — is a directed path $w_1 \to w_2 \to \dots \to w_N$.

Thus every operator in $\mathcal{C}_n^k$ is unary (modifies one variable $w_r$) with precondition on at most $\{w_{r-1}, w_r\}$ (and $w_1$ mentions only $\{w_1\}$).

**Theorem 1 ($\mathcal{C}_n^4$ is $\mathsf{NP}$-hard).** *Determining whether a planning instance in $\mathcal{C}_n^4$ admits a valid plan is $\mathsf{NP}$-hard. Moreover, the polynomial-time reduction $P_4(F)$ from $\mathrm{CNF\text{-}SAT}$ ($n \ge 1, m \ge 1$) produces $N \le 11mn + 8n + 2 = O(mn)$ variables, at most $9N = O(mn)$ unary operators, and admits an explicit plan of length $4n(N - 4n + 1) = O(mn^2)$ whenever $F$ is satisfiable (so bounded/polynomial-length plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-complete).*

*(Remark: The $k = 3$ case $\mathcal{C}_n^3$ remains **open**; §4 proves a sharp Rank-1 Rectangle Obstruction explaining why exact no-length-2-path lockstep transducers stop at $k = 4$. The reduction below uses a partial goal on the left ladder variables, though assigning their unique round-$T$ values $\mathrm{goal}(s_i) = i \bmod 2$ and $\mathrm{goal}(v_s) = 0$ works identically if total goals are preferred.)*

### Key Idea

Rather than $2$ transitions per Boolean variable (which forces $5$ values to transmit both a clause flag and a bit), we encode each variable $x_j \in \{0, 1\}$ as a **length-$4$ non-stuttering trajectory block** over $\{0, 1, 2\}$ ($T = 4n$ lockstep transitions enforced by binary ladders of length $4n - 1$):
$$N[0] = (0, 1, 0, 1), \qquad N[1] = (0, 1, 2, 1).$$
The fourth domain value $3$ carries a **1-hot unsatisfied-clause token** that shifts **backward by one full block** across a $9$-variable exact-lockstep transducer cycle (`Var1`–`Var9`), paired with $1$-variable deterministic literal killers (`Kill0`, `Kill1`) immediately after `Var1`, a goal-driven token injector (`Inject`) at the start of each clause, and a token blocker (`Block`) at the end of each clause.

---

## 1. Exact Lockstep Framework

In our construction every operator has the form $\langle w' = z, w = a; w = b \rangle$ (or $\langle w = a; w = b \rangle$ for $s_1$) with $a \ne b$, where $w'$ is the immediate predecessor of $w$ along the causal path. For any partial plan $\Pi$ and variable $w$, let $\Pi(w)$ denote the number of operators in $\Pi$ modifying $w$. For each $z \in D(w')$, define:
$$G_w(z) := \{(a, b) : \langle w' = z, w = a; w = b \rangle \in A\},$$
$$S_w(z) := \{a : \exists b,\; (a, b) \in G_w(z)\}, \qquad T_w(z) := \{b : \exists a,\; (a, b) \in G_w(z)\}.$$

### Lemma 1 (No-Length-2-Path Lockstep Lemma)
*Suppose $w$ has predecessor $w'$, every operator modifying $w$ has the form $\langle w' = z, w = a; w = b \rangle$ with $a \ne b$, and:*
1. *(Initial blockage) $\mathrm{init}(w) \notin S_w(\mathrm{init}(w'))$;*
2. *(No length-2 path) $S_w(z) \cap T_w(z) = \emptyset$ for every $z \in D(w')$.*

*Then for every partial plan $\Pi$ starting from $\mathrm{init}$:*
- *(a) $\Pi(w) \le \Pi(w')$.*
- *(b) If $\Pi(w) = \Pi(w') = M$, then the step indices $t_1(v) < \dots < t_M(v)$ of modifications to $w'$ and $w$ strictly alternate: $t_1(w') < t_1(w) < t_2(w') < t_2(w) < \dots < t_M(w') < t_M(w)$. Consequently, the visited value sequences $x = (x_0, \dots, x_M)$ of $w'$ and $y = (y_0, \dots, y_M)$ of $w$ satisfy $(y_{r-1}, y_r) \in G_w(x_r)$ for every $r \in \{1, \dots, M\}$.*

**Proof.** Let $m = \Pi(w)$; if $m = 0$ both parts are vacuous. Assume $m \ge 1$ and let $t_1 < \dots < t_m$ be the indices in $\Pi$ of operators modifying $w$. By initial blockage, $w'$ must change at least once in $[1, t_1 - 1]$. For each $q \in \{1, \dots, m - 1\}$, if $w$ executes $a \to b$ at $t_q$ (under $w' = z$) and $b \to c$ at $t_{q+1}$ (under $w' = z'$), then $b \in T_w(z) \cap S_w(z')$, so $z' \ne z$ by the no-length-2-path property and $w'$ must change at least once in $(t_q, t_{q+1})$. These $m$ pairwise-disjoint intervals give $\Pi(w') \ge m = \Pi(w)$. When $\Pi(w') = \Pi(w) = M$, pigeonhole forces exactly one change of $w'$ in each interval and none after $t_M$, so when $w$ transitions $y_{r-1} \to y_r$ at $t_r(w)$, variable $w'$ holds $x_r$, giving $(y_{r-1}, y_r) \in G_w(x_r)$. $\square$

---

## 2. Construction of $P_4(F) \in \mathcal{C}_N^4$

Let $F = C_1 \wedge \dots \wedge C_m$ be a CNF formula over variables $x_1, \dots, x_n$ with $n \ge 1$ and $m \ge 1$. Write $\mathrm{pos}(C_i) := \{j \in \{1, \dots, n\} : x_j \in C_i\}$ and $\mathrm{neg}(C_i) := \{j \in \{1, \dots, n\} : \neg x_j \in C_i\}$, and set $T := 4n$. The chain of variables consists of four contiguous sections in directed-path order:

1. **Left binary ladder ($s_1, \dots, s_{T-1}, v_s$):** All binary $\{0, 1\}$, $\mathrm{init} = 0$, goal unspecified.
   - $s_1$: $\langle s_1 = 0; s_1 = 1 \rangle$.
   - Each $w \in \{s_2, \dots, s_{T-1}, v_s\}$ (predecessor $w'$): $\langle w' = 0, w = 0; w = 1 \rangle$ and $\langle w' = 1, w = 1; w = 0 \rangle$.

2. **Period-4 clock and assignment generator ($u_0, v_{\mathrm{gen}}$):**
   - $u_0$ (predecessor $v_s$): $D(u_0) = \{0, 1, 2, 3\}$, $\mathrm{init} = 0$, $\mathrm{goal} = 0$; $G_{u_0}(0) = \{(1, 2), (3, 0)\}$, $G_{u_0}(1) = \{(0, 1), (2, 3)\}$.
   - $v_{\mathrm{gen}}$ (predecessor $u_0$): $D(v_{\mathrm{gen}}) = \{0, 1, 2\}$, $\mathrm{init} = 0$, $\mathrm{goal} = 0$; $G_{v_{\mathrm{gen}}}(0) = \{(1, 0)\}$, $G_{v_{\mathrm{gen}}}(1) = \{(0, 1)\}$, $G_{v_{\mathrm{gen}}}(2) = \{(1, 0), (1, 2)\}$, $G_{v_{\mathrm{gen}}}(3) = \{(0, 1), (2, 1)\}$.

3. **Clause gadgets ($C_1, \dots, C_m$):** We use $13$ fixed templates, each with $\mathrm{init} = 0$, domain $\{0, 1, 2, 3\}$ (except `Block`, which has domain $\{0, 1, 2\}$), and $\mathrm{goal} = 0$ (except `Inject`, which has $\mathrm{goal} = 3$):

| Template | $G(0)$ | $G(1)$ | $G(2)$ | $G(3)$ | `goal` |
|---|---|---|---|---|---|
| `Inject` | $(1,0), (1,3)$ | $(0,1), (2,1)$ | $(1,2)$ | $\emptyset$ | $3$ |
| `Var1` | $(1,0)$ | $(0,1), (0,3), (2,1), (2,3)$ | $(1,2)$ | $(3,0)$ | $0$ |
| `Kill0` | $(1,0), (3,0)$ | $(0,1), (2,1)$ | $(1,2)$ | $(0,1), (2,3)$ | $0$ |
| `Kill1` | $(1,0), (3,0)$ | $(0,1), (2,1)$ | $(1,2)$ | $(0,3), (2,1)$ | $0$ |
| `Var2` | $(1,0), (2,0)$ | $(0,1), (2,1)$ | $(1,2), (1,3)$ | $(0,2), (3,1)$ | $0$ |
| `Var3` | $(1,0), (2,0)$ | $(0,1), (0,3), (2,1)$ | $(0,2), (1,2)$ | $(3,0)$ | $0$ |
| `Var4` | $(1,0), (1,3), (2,0)$ | $(0,1), (2,1)$ | $(1,2), (3,2)$ | $(0,2)$ | $0$ |
| `Var5` | $(1,0), (2,0)$ | $(0,1), (0,3), (2,1)$ | $(0,2), (1,2)$ | $(3,1)$ | $0$ |
| `Var6` | $(1,0), (3,0)$ | $(0,1), (2,1)$ | $(0,3), (1,2), (1,3)$ | $(0,2)$ | $0$ |
| `Var7` | $(1,0), (2,0)$ | $(0,1), (2,1), (2,3)$ | $(0,2), (1,2)$ | $(0,2), (3,1)$ | $0$ |
| `Var8` | $(1,0), (3,2)$ | $(0,1), (2,1)$ | $(0,3), (1,2)$ | $(3,0)$ | $0$ |
| `Var9` | $(1,0), (1,3)$ | $(0,1), (2,1)$ | $(1,2)$ | $(3,1)$ | $0$ |
| `Block` | $(1,0)$ | $(0,1), (2,1)$ | $(1,2)$ | $\emptyset$ | $0$ |

   For each clause $C_i$ ($i = 1, \dots, m$), append:
   - one `Inject` variable (predecessor $v_{\mathrm{gen}}$ if $i = 1$, or $C_{i-1}$'s `Block` if $i \ge 2$);
   - for $j = n, n - 1, \dots, 1$ in descending order: one `Var1`; one `Kill1` if $j \in \mathrm{pos}(C_i)$; one `Kill0` if $j \in \mathrm{neg}(C_i)$; and if $j > 1$, the eight variables `Var2`, `Var3`, `Var4`, `Var5`, `Var6`, `Var7`, `Var8`, `Var9` in order;
   - one `Block` variable.

4. **Right interface and right binary ladder ($v_e, e_1, \dots, e_{T-1}$):** All binary $\{0, 1\}$, $\mathrm{init} = 0$.
   - $v_e$ (predecessor $C_m$'s `Block`): $\mathrm{goal}(v_e) = 0$; $G_{v_e}(0) = \{(1, 0)\}$, $G_{v_e}(1) = \{(0, 1)\}$, $G_{v_e}(2) = \{(1, 0)\}$.
   - For $i = 1, \dots, T - 1$, $e_i$ (predecessor $e_{i-1}$, $e_0 := v_e$): $\mathrm{goal}(e_i) = (T - i) \bmod 2$ (so $\mathrm{goal}(e_1) = 1, \mathrm{goal}(e_2) = 0, \dots, \mathrm{goal}(e_{T-1}) = 1$); $G_{e_i}(0) = \{(1, 0)\}$, $G_{e_i}(1) = \{(0, 1)\}$.

**Size and $\mathcal{C}_N^4$ membership:** Every domain has size $\le 4$. Every operator is unary with $\mathrm{pre}(w_r) \ne \mathrm{post}(w_r)$ and mentions at most $\{w_{r-1}, w_r\}$, and every $w_r$ ($r \ge 2$) has at least one operator mentioning $w_{r-1}$, so the causal graph is strictly the directed path $s_1 \to \dots \to e_{T-1}$. The exact variable count is
$$N = 8n + 2 + m(9n - 6) + \sum_{i=1}^m \bigl(|\mathrm{pos}(C_i)| + |\mathrm{neg}(C_i)|\bigr) \le 11mn + 8n + 2 = O(mn),$$
and every variable has at most $9$ operators (`Var7` achieves the maximum $9$), so $|A| \le 9N = O(mn)$. Clearly $P_4(F)$ is polynomial-time constructible.

---

## 3. Proof of Theorem 1

### Lemma 2 (Exact Lockstep Forcing)
*Every valid plan $\Pi$ solving $P_4(F)$ satisfies $\Pi(w) = T = 4n$ for every variable $w$ from $v_s$ through $v_e$, and every adjacent pair $(w', w)$ from $(v_s, u_0)$ through $(C_m\text{'s }\mathtt{Block}, v_e)$ strictly alternates transitions, satisfying $(y_{r-1}, y_r) \in G_w(x_r)$ for all $r \in \{1, \dots, 4n\}$.*

**Proof.**
1. *Left upper bound:* $s_1$ only transitions $0 \to 1$, so $\Pi(s_1) \le 1$. Each $w \in \{s_2, \dots, s_{T-1}, v_s\}$ alternates $0 \to 1$ (requiring $w' = 0$) and $1 \to 0$ (requiring $w' = 1$) from $\mathrm{init}(w) = \mathrm{init}(w') = 0$, so between any two consecutive changes of $w$ variable $w'$ must change at least once, giving $\Pi(w) \le \Pi(w') + 1$. By induction, $\Pi(v_s) \le T$.
2. *Monotonicity:* Every variable $w$ from $u_0$ through $e_{T-1}$ starts at $0$ with predecessor starting at $0$. Direct inspection of all $17$ DTG types (`u_0`, `v_gen`, the $13$ clause templates, `v_e`, and `e_i`) confirms $0 \notin S_w(0)$ and $S_w(z) \cap T_w(z) = \emptyset$ for all $z$. Lemma 1(a) gives $\Pi(v_s) \ge \Pi(u_0) \ge \dots \ge \Pi(v_e) \ge \Pi(e_1) \ge \dots \ge \Pi(e_{T-1})$.
3. *Right lower bound:* Each binary $e_i$ ($0 \le i \le T - 1$, $e_0 := v_e$) starts at $0$ and alternates $0 \leftrightarrow 1$, so its final value is $\Pi(e_i) \bmod 2 = \mathrm{goal}(e_i) = (T - i) \bmod 2$. Since $\Pi(e_{T-1})$ is odd, $\Pi(e_{T-1}) \ge 1$; descending induction using $\Pi(e_i) \ge \Pi(e_{i+1})$ and opposite parities yields $\Pi(e_i) \ge \Pi(e_{i+1}) + 1$, hence $\Pi(v_e) \ge T$.

Thus $T \ge \Pi(v_s) \ge \dots \ge \Pi(v_e) \ge T$, forcing $\Pi(w) = T$ for all $w$ from $v_s$ through $v_e$, and Lemma 1(b) gives strict step-by-step alternation. $\square$

### Lemma 3 (Assignment Encoding)
*In any valid plan $\Pi$, $v_s$ visits $(0, 1, 0, 1, \dots, 0)$, $u_0$ visits $(0, 1, 2, 3, 0, 1, 2, 3, \dots, 0)$, and $v_{\mathrm{gen}}$ visits*
$$X(\sigma) := N[b_1] \cdot N[b_2] \cdots N[b_n] \cdot 0, \qquad N[0] = (0, 1, 0, 1),\; N[1] = (0, 1, 2, 1),$$
*for a unique $\sigma = (b_1, \dots, b_n) \in \{0, 1\}^n$. Conversely, every $\sigma \in \{0, 1\}^n$ is realized by a valid trajectory of $v_{\mathrm{gen}}$ ending at $0$.*

**Proof.** Immediate step-by-step induction on $r = 1, \dots, 4n$: $u_0$ cycles deterministically $0 \to 1 \to 2 \to 3 \to 0$ on $v_s = 1, 0, 1, 0$; within each $4$-step block $k$, $v_{\mathrm{gen}}$ is forced $0 \to 1$ on $u_0 = 1$, chooses $1 \to 0$ ($b_k = 0$) or $1 \to 2$ ($b_k = 1$) on $u_0 = 2$, is forced $\{0, 2\} \to 1$ on $u_0 = 3$, and is forced $1 \to 0$ on $u_0 = 0$. $\square$

### Lemma 4 (Chunk-Transition Uniqueness for All $n \ge 1$)
*Partition any trajectory $x = (x_0, \dots, x_{4n}) \in \{0, 1, 2, 3\}^{4n+1}$ into $n$ chunks $\mathrm{ch}_k(x) := (x_{4k-3}, x_{4k-2}, x_{4k-1}, x_{4k})$ ($1 \le k \le n$). For any $\sigma = (b_1, \dots, b_n) \in \{0, 1\}^n$, define (all starting at $x_0 = 0$):*
- *$X(\sigma)$: $\mathrm{ch}_k = (1, 2b_k, 1, 0)$ for all $k$;*
- *$X_{\mathrm{end}}(\sigma)$: $\mathrm{ch}_k = (1, 2b_k, 1, 0)$ for $k < n$, and $\mathrm{ch}_n = (1, 2b_n, 1, 3)$;*
- *$X^{(0)}_j(\sigma)$ ($2 \le j \le n$): $\mathrm{ch}_{j-1} = (1, 2b_{j-1}, 1, 3)$ and $\mathrm{ch}_k = (1, 2b_k, 1, 0)$ for $k \ne j - 1$;*
- *$X^{(s)}_j(\sigma)$ ($1 \le s \le 8$, $1 \le j \le n$): $\mathrm{ch}_k = (1, 2b_k, 1, 0)$ for $k \ne j$, and $\mathrm{ch}_j = \tau^{(s)}(b_j)$, where:*

| Stage $s$ | $\tau^{(s)}(0)$ | $\tau^{(s)}(1)$ |
|---|---|---|
| $1$ (after `Var1`) | $(1, 0, 3, 0)$ | $(1, 2, 3, 0)$ |
| $2$ (after `Var2`) | $(1, 0, 2, 0)$ | $(1, 3, 1, 0)$ |
| $3$ (after `Var3`) | $(1, 0, 2, 0)$ | $(3, 0, 1, 0)$ |
| $4$ (after `Var4`) | $(1, 3, 2, 0)$ | $(2, 0, 1, 0)$ |
| $5$ (after `Var5`) | $(3, 1, 2, 0)$ | $(2, 0, 1, 0)$ |
| $6$ (after `Var6`) | $(2, 1, 3, 0)$ | $(3, 0, 1, 0)$ |
| $7$ (after `Var7`) | $(2, 3, 1, 0)$ | $(2, 0, 1, 0)$ |
| $8$ (after `Var8`) | $(3, 0, 1, 0)$ | $(3, 2, 1, 0)$ |

*Then for every $n \ge 1$ and $\sigma \in \{0, 1\}^n$, the set of valid lockstep output trajectories $y$ (with $y_0 = 0$ and $y_{4n} = \mathrm{goal}(w)$) for each template is:*
1. *`Inject`: $X(\sigma) \mapsto \{X_{\mathrm{end}}(\sigma)\}$.*
2. *`Var1`: $X(\sigma) \mapsto \{X(\sigma)\}$; $X_{\mathrm{end}}(\sigma) \mapsto \{X^{(1)}_n(\sigma)\}$; $X^{(0)}_j(\sigma) \mapsto \{X^{(1)}_{j-1}(\sigma)\}$ ($2 \le j \le n$).*
3. *`Kill1`: $X(\sigma) \mapsto \{X(\sigma)\}$; $X^{(1)}_j(\sigma) \mapsto \{X(\sigma)\}$ if $b_j = 1$, and $\{X^{(1)}_j(\sigma)\}$ if $b_j = 0$.*
4. *`Kill0`: $X(\sigma) \mapsto \{X(\sigma)\}$; $X^{(1)}_j(\sigma) \mapsto \{X(\sigma)\}$ if $b_j = 0$, and $\{X^{(1)}_j(\sigma)\}$ if $b_j = 1$.*
5. *`Var_r` ($2 \le r \le 8$): $X(\sigma) \mapsto \{X(\sigma)\}$; $X^{(r-1)}_j(\sigma) \mapsto \{X^{(r)}_j(\sigma)\}$.*
6. *`Var9`: $X(\sigma) \mapsto \{X(\sigma)\}$; $X^{(8)}_j(\sigma) \mapsto \{X^{(0)}_j(\sigma)\}$ ($2 \le j \le n$).*
7. *`Block`: $X(\sigma) \mapsto \{X(\sigma)\}$; $X^{(1)}_j(\sigma) \mapsto \emptyset$.*

**Proof.** Checked from the exact $4$-step boundary-to-boundary chunk transfer tables $q_{\mathrm{in}} \mapsto \{(q_{\mathrm{out}}, \mathrm{out\_chunk})\}$ of each template (exhaustively certified by `verify.py`):
- **`Var1`, `Kill0`, `Kill1`, `Block`, `Var2`, `Var3`, `Var5`, `Var6`, `Var7`, `Var8`:** From $q_{\mathrm{in}} = 0$, every listed input chunk has at most one valid $4$-step path, always exiting at $q_{\mathrm{out}} = 0$ with the exact output chunk specified above (and `Block` has zero paths on $(1, 0, 3, 0)$ and $(1, 2, 3, 0)$ since $G_{\mathtt{Block}}(3) = \emptyset$). Induction on $k = 1, \dots, n$ forces $y_{4k} = 0$ and the exact output trajectory.
- **`Inject`:** On clean chunks $(1, 2b, 1, 0)$, $q_{\mathrm{in}} = 0$ gives exactly $(0, (1, 2b, 1, 0))$ and $(3, (1, 2b, 1, 3))$, while $q_{\mathrm{in}} = 3$ has no valid paths ($3 \notin S_{\mathtt{Inject}}(1)$). Thus $y_{4k} = 0$ for all $k < n$, and $\mathrm{goal}(\mathtt{Inject}) = 3$ forces $y_{4n} = 3$, giving $X_{\mathrm{end}}(\sigma)$.
- **`Var4`:** On all four listed input chunks $(1, 0, 1, 0), (1, 2, 1, 0), (1, 0, 2, 0), (3, 0, 1, 0)$, $q_{\mathrm{in}} = 0$ has a unique exit to $q_{\mathrm{out}} = 0$ (producing the exact Stage-$4$ target chunk) with any other exit going to $q_{\mathrm{out}} = 3$, while $q_{\mathrm{in}} = 3$ has zero valid paths ($3 \notin S_{\mathtt{Var4}}(1) \cup S_{\mathtt{Var4}}(3)$). Thus $y_{4k} = 0$ for all $k < n$ (else chunk $k + 1$ stalls) and $y_{4n} = \mathrm{goal}(\mathtt{Var4}) = 0$, forcing the unique target trajectory.
- **`Var9`:** On clean chunks $(1, 2b, 1, 0)$, $q_{\mathrm{in}} = 0$ gives $(0, (1, 2b, 1, 0))$ and $(3, (1, 2b, 1, 3))$, while $q_{\mathrm{in}} = 3$ has zero paths. On Stage-$8$ chunks $(3, 2b, 1, 0)$, $q_{\mathrm{in}} = 0$ has zero paths ($0 \notin S_{\mathtt{Var9}}(3) = \{3\}$), while $q_{\mathrm{in}} = 3$ gives $(0, (1, 2b, 1, 0))$ and $(3, (1, 2b, 1, 3))$. Hence on $X(\sigma)$, $y_{4k} = 0$ for all $k$ (unique output $X(\sigma)$); on $X^{(8)}_j(\sigma)$ ($2 \le j \le n$), chunk $j$ forces $y_{4(j-1)} = 3$, every other chunk forces $y_{4k} = 0$, and $\mathrm{goal}(\mathtt{Var9}) = 0$ forces $y_{4n} = 0$, yielding the unique output $X^{(0)}_j(\sigma)$. $\square$

### Corollary 5 (Clause Evaluation)
*For every clause $C_i$ and $\sigma \in \{0, 1\}^n$, the gadget for $C_i$ maps $X(\sigma)$ to $\{X(\sigma)\}$ if $\sigma \models C_i$, and to $\emptyset$ if $\sigma \not\models C_i$.*

**Proof.** By Lemma 4 and descending induction on $j = n, \dots, 1$: `Inject` yields $X_{\mathrm{end}}(\sigma)$; before block $j$'s `Var1`, the trajectory is $X(\sigma)$ iff some literal with index $> j$ is satisfied by $\sigma$, and otherwise $X_{\mathrm{end}}(\sigma)$ ($j = n$) or $X^{(0)}_{j+1}(\sigma)$ ($j < n$). Block $j$'s `Var1` shifts a surviving token to $X^{(1)}_j(\sigma)$; the optional `Kill1`/`Kill0` kill it to $X(\sigma)$ iff $b_j$ satisfies a literal of $C_i$ on $x_j$; for $j > 1$, `Var2`–`Var9` map a surviving $X^{(1)}_j(\sigma)$ uniquely to $X^{(0)}_j(\sigma)$ (and preserve $X(\sigma)$). Finally, `Block` accepts $X(\sigma)$ iff $\sigma \models C_i$ and rejects $X^{(1)}_1(\sigma)$. $\square$

### Proof of Theorem 1
- **Soundness:** If $\Pi$ solves $P_4(F)$, Lemmas 2–3 yield a unique $\sigma \in \{0, 1\}^n$ such that $v_{\mathrm{gen}}$ executes $X(\sigma)$. Inducting over $C_1, \dots, C_m$ via Corollary 5 forces $\sigma \models C_i$ for every $i$, so $F$ is satisfiable.
- **Completeness:** If $\sigma \models F$, Lemma 3 and Corollary 5 give a unique valid lockstep trajectory $(y^{(w)}_0, \dots, y^{(w)}_T)$ from $0$ to $\mathrm{goal}(w)$ for every $w$ from $v_s$ through $C_m$'s `Block` (which outputs $X(\sigma)$), and $v_e$ executes $(0, 1, 0, 1, \dots, 0)$ ending at $0$. Execute $T = 4n$ rounds ($t = 1, \dots, T$, $p_t := t \bmod 2$):
  1. *Left ladder + $v_s$ (reverse order $v_s, s_{T-1}, \dots, s_t$):* each moves $1 - p_t \to p_t$ while its predecessor still holds $1 - p_t$.
  2. *Middle chain ($u_0, v_{\mathrm{gen}}, \dots, v_e$ in forward order):* each $w$ moves $y^{(w)}_{t-1} \to y^{(w)}_t$ immediately after its predecessor $w'$ reaches $y^{(w')}_t$.
  3. *Right ladder ($e_1, \dots, e_{T-t}$ in forward order):* each $e_i$ moves $1 - p_t \to p_t$ immediately after $e_{i-1}$ reaches $p_t$; after round $T - i$, $e_i$ stays at $(T - i) \bmod 2 = \mathrm{goal}(e_i)$.

  Since the left ladder ($+v_s$) has $T$ variables, the right ladder has $T - 1$ variables, and the middle chain ($u_0, \dots, v_e$) has $N - 2T + 1$ variables, the exact plan length is
  $$\sum_{t=1}^T (T - t + 1) + T(N - 2T + 1) + \sum_{t=1}^T (T - t) = T^2 + T(N - 2T + 1) = 4n(N - 4n + 1) = O(mn^2).$$
Since $\mathrm{CNF\text{-}SAT}$ ($n \ge 1, m \ge 1$) is $\mathsf{NP}$-hard, plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-hard. $\square$

---

## 4. Exact-Lockstep Structural Obstruction for $\mathcal{C}_n^3$

### Theorem 2 (Rank-1 Rectangle Obstruction)
*If $|D(w)| \le 3$ and $S_w(z) \cap T_w(z) = \emptyset$ for every $z \in D(w')$, then:*
1. *For every $z$ with $G_w(z) \ne \emptyset$, $\min(|S_w(z)|, |T_w(z)|) = 1$, so $G_w(z) = S_w(z) \times T_w(z)$ (Boolean rank $1$).*
2. *For any predecessor trajectory $x = (x_0, \dots, x_T)$, valid lockstep outputs factor as a Cartesian product $Y_w(x) = (\{y_0\} \cap S_w(x_1)) \times \prod_{t=1}^{T-1} (T_w(x_t) \cap S_w(x_{t+1})) \times (T_w(x_T) \cap \{y_T\})$, so $y_t$ depends only on $(x_t, x_{t+1})$ (no cross-step memory).*
3. *For $|D(w')| = |D(w)| = 3$, all $12$ nonempty no-length-2-path graphs on $\{0, 1, 2\}$ are rank-$1$ rectangles, and among all $12^3 = 1728$ triples, the only total deterministic rules on all non-stuttering pairs $(a, b)$ ($a \ne b$) are the $12$ trivial permutations of $y_t = x_t$ or $y_t = x_{t+1}$.*

**Proof.** Disjointness and $|S_w(z)| + |T_w(z)| \le 3$ force $\min(|S_w(z)|, |T_w(z)|) = 1$, whence $G_w(z) = S_w(z) \times T_w(z)$ and (2) follows by collecting constraints on each $y_t$. Part (3) is verified exhaustively by `verify.py`. $\square$

*(In contrast, eight of the thirteen templates in $P_4(F)$ — `Var1`, `Var2`, `Var4`, `Var6`, `Var7`, `Var8`, `Kill0`, `Kill1` — exploit rank-$2$ bijections $|S_w(z)| = |T_w(z)| = 2$ to preserve a variable bit across an incoming token $z = 3$.)*

---

## Scope and Non-Claims

- **Resolved:** Plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-hard (settling the $k = 4$ case of Giménez & Jonsson, *JAIR* **34**, 2009, Table 1 p. 676 & §6 p. 697), and polynomial-length/bounded plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-complete.
- **Not resolved / not claimed:**
  - Does **not** place unrestricted $\mathcal{C}_n^4$ plan existence in $\mathsf{NP}$ or prove it $\mathsf{PSPACE}$-complete (the general upper bound remains $\mathsf{EXP}$ / $\mathsf{PSPACE}$ as in Giménez & Jonsson 2009; macro-plan generation for $k = 4$ is likewise not addressed).
  - Does **not** settle $\mathcal{C}_n^3$ ($k = 3$ remains **open** — either $\mathsf{P}$ or $\mathsf{NP}$-hard via a non-lockstep / partial-subshift mechanism bypassing Theorem 2).
- `verify.py` verifies all finite DTG invariants, exact $4 \times 4$ chunk tables (certifying Lemma 4 for all $n \ge 1$), end-to-end lockstep evaluation and explicit plan execution for $n = 1, \dots, 4$, unconstrained full-state-space BFS on $n = 1$ instances and all $13$ mini-BFS transducers, and the exhaustive $k = 3$ obstruction; the all-$n$ theorem rests on the analytic proof above.
- **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
