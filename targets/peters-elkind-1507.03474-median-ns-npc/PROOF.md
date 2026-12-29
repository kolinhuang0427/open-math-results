# Proof: $\mathsf{NP}$-Completeness of Nash Stability Existence (`NS-existence`) in Cardinal Median Hedonic Games on $S$

**Source:** Dominik Peters and Edith Elkind, *"Simple Causes of Complexity in Hedonic Games"*, `arXiv:1507.03474v1` (*IJCAI 2015*), Table 1 (`ResultsTable.tex` L48, `Median`, column `NS` = `\open`), §6 (`tex/6-Applications.tex` L153–158).

In a cardinal **Median hedonic game** $G = (N, v)$, each agent $i \in N$ has integer valuations $v_i : N \to \mathbb{Z}$ and evaluates any coalition $S \subseteq N$ containing $i$ by the median $u_i(S) := \mathrm{med}(\{v_i(j) : j \in S\})$ of the multiset $\{v_i(j) : j \in S\}$ (the middle element when $|S|$ is odd, and the arithmetic mean of the two middle elements when $|S|$ is even). A partition $\pi$ of $N$ is **Nash-stable (`NS`)** if for every $i \in N$ and every $S \in \pi \cup \{\emptyset\}$ with $i \notin S$, we have $u_i(\pi(i)) \ge u_i(S \cup \{i\})$.

---

## Theorem 1

**Theorem 1.** *Deciding whether a cardinal Median hedonic game admits a Nash-stable partition (`NS-existence`) is $\mathsf{NP}$-complete, even when $v_i(i) = 0$ and $v_i(j) \in \{-1, 0, 1, 2, 4, 6, 8\}$ for all $i, j \in N$ (and equivalently, shifting all valuations by $+1$, when $v_i(j) \in \{0, 1, 2, 3, 5, 7, 9\}$ and $v_i(i) = 1$).*

### Proof

**Membership in $\mathsf{NP}$:** Given a candidate partition $\pi$ of $N$, computing $u_i(\pi(i))$ and $u_i(S \cup \{i\})$ for all $i \in N$ and $S \in \pi \cup \{\emptyset\}$ takes polynomial time.

**$\mathsf{NP}$-hardness:** We reduce from $\mathsf{(3, B2)\text{-}SAT}$ (Berman–Karpinski–Scott 2003, cited in `1507.03474v1`): given a 3-CNF formula $\varphi$ with variable set $X$ and clause set $C$ in which every clause consists of $3$ literals over $3$ distinct variables and every variable $x \in X$ occurs exactly twice positively (occurrences $x_1, x_2$) and twice negatively (occurrences $\overline{x}_1, \overline{x}_2$), decide whether $\varphi$ is satisfiable. Write $c(\ell) \in C$ for the unique clause containing literal occurrence $\ell$.

#### Construction
Define the agent set $N$ with $21|X| + 2|C|$ agents:
- For each variable $x \in X$:
  - $4$ literal agents $x_1, x_2, \overline{x}_1, \overline{x}_2$ and $4$ literal baits $x_{1b}, x_{2b}, \overline{x}_{1b}, \overline{x}_{2b}$;
  - $1$ main agent $x_m$ and its bait $x_{mb}$;
  - $1$ positive selector $x_p$, its bait $x_{pb}$, and two helper agents $x_p', x_p''$;
  - $1$ negative selector $x_n$, its bait $x_{nb}$, and two helper agents $x_n', x_n''$;
  - $1$ garbage selector $x_g$, its bait $x_{gb}$, and one helper agent $x_g'$.
- For each clause $c \in C$: $1$ clause agent $c$ and its bait $c_b$.

Set $v_i(i) := 0$ for all $i \in N$, and default $v_i(j) := -1$ for all unspecified pairs $i \neq j$ (call $j$ a *friend* of $i$ if $v_i(j) > 0$, and an *enemy* of $i$ if $v_i(j) = -1$). Specify all positive valuations as follows (all others are $-1$):
- **Baits:** for every owner–bait pair $(o, b) \in \{(x_1, x_{1b}), (x_2, x_{2b}), (\overline{x}_1, \overline{x}_{1b}), (\overline{x}_2, \overline{x}_{2b}), (x_m, x_{mb}), (x_p, x_{pb}), (x_n, x_{nb}), (x_g, x_{gb}), (c, c_b)\}$, set $v_o(b) := 1$ (and $v_b(o) = -1$).
- **Clauses:** for each clause $c \in C$ and each literal occurrence $\ell$ in $c$, set $v_c(\ell) := 2$ and $v_\ell(c) := 8$.
- **Main:** $v_{x_m}(x_1) := 4$, $v_{x_m}(\overline{x}_1) := 2$, $v_{x_1}(x_m) := 2$, $v_{\overline{x}_1}(x_m) := 2$.
- **Positive selector & helpers:**
  $$v_{x_p}(x_1) := 6,\quad v_{x_p}(x_2) := 4,\quad v_{x_p}(x_p') := 2,$$
  $$v_{x_p'}(x_p) := 2,\quad v_{x_p'}(x_p'') := 1,\quad v_{x_p''}(x_p') := 1,$$
  $$v_{x_1}(x_p) := 6,\quad v_{x_1}(x_p') := 4,\quad v_{x_2}(x_p) := 6,\quad v_{x_2}(x_p') := 4.$$
- **Negative selector & helpers (symmetric):**
  $$v_{x_n}(\overline{x}_1) := 6,\quad v_{x_n}(\overline{x}_2) := 4,\quad v_{x_n}(x_n') := 2,$$
  $$v_{x_n'}(x_n) := 2,\quad v_{x_n'}(x_n'') := 1,\quad v_{x_n''}(x_n') := 1,$$
  $$v_{\overline{x}_1}(x_n) := 6,\quad v_{\overline{x}_1}(x_n') := 4,\quad v_{\overline{x}_2}(x_n) := 6,\quad v_{\overline{x}_2}(x_n') := 4.$$
- **Garbage selector & helper:**
  $$v_{x_g}(x_2) := 6,\quad v_{x_g}(\overline{x}_2) := 4,\quad v_{x_g}(x_g') := 2,\quad v_{x_g'}(x_g) := 2,\quad v_{x_2}(x_g) := 2,\quad v_{\overline{x}_2}(x_g) := 2.$$

Note that the reduction runs in polynomial time, uses only constants in $\{-1, 0, 1, 2, 4, 6, 8\}$, and shifting all entries by $+1$ preserves every comparison while making all entries lie in $\{0, 1, 2, 3, 5, 7, 9\}$ with $v_i(i) = 1$.

---

#### Basic Median Fact
For any agent $i \in N$ and coalition $S \ni i$, write $f_i(S) := |\{j \in S \setminus \{i\} : v_i(j) > 0\}|$ and $e_i(S) := |\{j \in S \setminus \{i\} : v_i(j) = -1\}|$, so $|S| = f_i(S) + e_i(S) + 1$.
- If $f_i(S) \le e_i(S)$, then the multiset $\{v_i(j) : j \in S\}$ contains $e_i(S) + 1$ elements $\le 0$ (the $e_i(S)$ enemies plus $v_i(i) = 0$), so $u_i(S) \le 0$. (Explicitly: if $|S|$ is odd, the median index $\frac{f_i+e_i}{2} \le e_i$; if $|S|$ is even, $f_i \le e_i - 1$, so both middle indices $\frac{f_i+e_i\pm 1}{2} \le e_i$.)
- In particular: if $f_i(S) = 1$ and $e_i(S) = 1$ ($|S| = 3$), then $u_i(S) = 0$; if $f_i(S) \le 1$ and $e_i(S) \ge 2$, then $u_i(S) \le -\frac{1}{2} < 0$; if $f_i(S) = 0$ and $e_i(S) \ge 1$, then $u_i(S) \le -\frac{1}{2} < 0$.

---

#### Direction 1: $\varphi$ satisfiable $\implies$ $G$ admits a Nash-stable partition
Let $\mathcal{A} : X \to \{\mathrm{true}, \mathrm{false}\}$ satisfy $\varphi$. For each clause $c \in C$, choose one literal occurrence $\mathrm{true}(c)$ in $c$ satisfied by $\mathcal{A}$, and call a literal occurrence *matched* if it equals $\mathrm{true}(c(\ell))$, else *unmatched*. Define partition $\pi$ as follows:
- Every bait $o_b$ is in a singleton $\{o_b\}$ (utility $0$).
- Every clause $c$ forms $\{c, \mathrm{true}(c)\}$ ($u_c = 1$, $u_{\mathrm{true}(c)} = 4$).
- For each variable $x$ with $\mathcal{A}(x) = \mathrm{true}$: form $\{x_m, \overline{x}_1\}$, $\{x_n, \overline{x}_2\}$, $\{x_n', x_n''\}$, and $\{x_g, x_g'\}$ unless both $x_1, x_2$ are unmatched; for $(x_1, x_2, x_p, x_p', x_p'', x_g, x_g')$:
  - Both $x_1, x_2$ matched: $\{x_p, x_p'\}$, $\{x_p''\}$, $\{x_g, x_g'\}$.
  - $x_1$ matched, $x_2$ unmatched: $\{x_p, x_2\}$, $\{x_p', x_p''\}$, $\{x_g, x_g'\}$.
  - $x_1$ unmatched, $x_2$ matched: $\{x_p, x_1\}$, $\{x_p', x_p''\}$, $\{x_g, x_g'\}$.
  - Both $x_1, x_2$ unmatched: $\{x_p, x_1\}$, $\{x_p', x_p''\}$, $\{x_g, x_2\}$, $\{x_g'\}$.
- For each variable $x$ with $\mathcal{A}(x) = \mathrm{false}$: symmetric, forming $\{x_m, x_1\}$, $\{x_p, x_2\}$, $\{x_p', x_p''\}$, and the analogous cases for $(\overline{x}_1, \overline{x}_2, x_n, x_n', x_n'', x_g, x_g')$.

**Check no agent has a strictly profitable unilateral deviation:**
All coalitions in $\pi$ have size $1$ or $2$. Every owner $o \in R$ is paired with a friend earning $u_o(\pi(o)) \ge 1$, every helper $x_p', x_n'$ is paired with a friend earning $\ge \frac{1}{2}$ (specifically $\frac{1}{2}$ in $\{x_p', x_p''\}$ / $\{x_n', x_n''\}$, and $1$ in $\{x_p, x_p'\}$ / $\{x_n, x_n'\}$), and every remaining paired helper ($x_p'', x_n'', x_g'$) earns $\ge \frac{1}{2}$.
- **Deviation to $\emptyset$:** every agent has $u_i(\pi(i)) \ge 0$, so leaving to a singleton never strictly improves.
- **Deviation to a singleton $\{s\} \in \pi$:** the only singletons are baits $o_b$, and possibly $x_p'', x_n'', x_g'$.
  - For any bait $o_b$: only owner $o$ has $v_o(o_b) > 0$, giving $u_o(\{o, o_b\}) = \frac{1}{2} < 1 \le u_o(\pi(o))$.
  - For $x_p''$ (singleton only when $\{x_p, x_p'\} \in \pi$): only $x_p'$ likes $x_p''$, and $u_{x_p'}(\{x_p', x_p''\}) = \frac{1}{2} < 1 = u_{x_p'}(\{x_p, x_p'\})$. Symmetrically for $x_n''$.
  - For $x_g'$ (singleton only when $\{x_g, x_2\}$ or $\{x_g, \overline{x}_2\} \in \pi$): only $x_g$ likes $x_g'$, and $u_{x_g}(\{x_g, x_g'\}) = 1 < 2 \le u_{x_g}(\pi(x_g))$.
- **Deviation of any agent $i$ to a pair $S = \{a, b\} \in \pi$:** By the Basic Median Fact, $u_i(S \cup \{i\}) > 0$ requires $f_i(S \cup \{i\}) = 2$, i.e., **both** $a$ and $b$ are friends of $i$. Checking every agent $i$ whose friend set contains at least two elements that can share a pair in $\pi$:
  - Baits have no friends; $x_p'', x_n'', x_g'$ have only $1$ friend each.
  - $x_p', x_n'$ have friends $\{x_p, x_p''\}$ and $\{x_n, x_n''\}$, which are never paired together in $\pi$.
  - $x_m$'s friends $\{x_1, \overline{x}_1\}$ are never paired together; $x_p$'s friends $\{x_1, x_2, x_p'\}$ are never paired together; $x_n$'s friends $\{\overline{x}_1, \overline{x}_2, x_n'\}$ are never paired together; $x_g$'s friends $\{x_2, \overline{x}_2, x_g'\}$ are never paired together; $c$'s friends (its literals) are never paired together.
  - $x_1$'s only friends that can be paired together in $\pi$ are $\{x_p, x_p'\}$, which occurs only when both $x_1, x_2$ are matched; then $u_{x_1}(\{x_1, x_p, x_p'\}) = \mathrm{med}(0, 4, 6) = 4 = u_{x_1}(\{x_1, c(x_1)\})$, not a strict improvement!
  - Identically for $x_2$ joining $\{x_p, x_p'\}$ ($4 = 4$), and symmetrically for $\overline{x}_1, \overline{x}_2$ joining $\{x_n, x_n'\}$.

Hence $\pi$ is Nash-stable.

---

#### Direction 2: $G$ admits a Nash-stable partition $\pi$ $\implies$ $\varphi$ is satisfiable
Suppose $\pi$ is Nash-stable in $G$. Then $u_i(\pi(i)) \ge 0$ for every $i \in N$.

1. **Baits are singletons, and every owner has utility $\ge \frac{1}{2}$:**
   Each bait $o_b$ has $f_{o_b}(N) = 0$. If $|\pi(o_b)| \ge 2$, then $e_{o_b}(\pi(o_b)) \ge 1$ so $u_{o_b}(\pi(o_b)) \le -\frac{1}{2} < 0$, contradiction. Thus $\{o_b\} \in \pi$ for every bait $o_b$. Consequently, every owner $o$ can join $\{o_b\}$ for utility $\frac{1}{2}$, so $u_o(\pi(o)) \ge \frac{1}{2} > 0$.

2. **No helper lies in a coalition of size $\ge 3$:**
   - Suppose $x_g' \in S \in \pi$ with $|S| \ge 3$. Since $f_{x_g'}(N) = 1$ (only $x_g$), $u_{x_g'}(S) \ge 0$ forces $|S| = 3$ and $x_g \in S$; write $S = \{x_g', x_g, w\}$. If $w \notin \{x_2, \overline{x}_2\}$, then $w$ is an enemy of $x_g$, so $f_{x_g}(S) = 1, e_{x_g}(S) = 1$, giving $u_{x_g}(S) = 0 < \frac{1}{2}$, contradiction. If $w \in \{x_2, \overline{x}_2\}$, then $w$ is an owner whose only friend in $S$ is $x_g$ (as $v_w(x_g') = -1$), giving $u_w(S) = 0 < \frac{1}{2}$, contradiction. Thus $|\pi(x_g')| \le 2$.
   - Suppose $x_p'' \in S \in \pi$ with $|S| \ge 3$. Since $f_{x_p''}(N) = 1$ (only $x_p'$), $u_{x_p''}(S) \ge 0$ forces $|S| = 3$ and $x_p' \in S$; write $S = \{x_p'', x_p', w\}$. Every $w \notin \{x_p'', x_p'\}$ hates $x_p''$. If $w \in \{x_p, x_1, x_2\}$, then $w$ is an owner with $f_w(S) = 1, e_w(S) = 1$, giving $u_w(S) = 0 < \frac{1}{2}$, contradiction. Otherwise $f_w(S) = 0, e_w(S) = 2$, giving $u_w(S) = -1 < 0$, contradiction. Thus $\pi(x_p'') \in \{\{x_p''\}, \{x_p', x_p''\}\}$.
   - Suppose $x_p' \in S \in \pi$ with $|S| \ge 3$. By the previous bullet, $x_p'' \notin S$, so $\{x_p''\} \in \pi$. Now $x_p'$ has at most one friend ($x_p$) in $S$, so $u_{x_p'}(S) \ge 0$ forces $|S| = 3$ and $u_{x_p'}(S) = 0$. Then $x_p'$ strictly benefits by joining $\{x_p''\}$ for utility $\frac{1}{2} > 0$, contradiction. Thus $|\pi(x_p')| \le 2$.
   - By symmetry, $|\pi(x_n'')| \le 2$ and $|\pi(x_n')| \le 2$.

3. **Every core coalition has size $\le 2$:**
   Let $R := \{x_1, x_2, \overline{x}_1, \overline{x}_2, x_m, x_p, x_n, x_g : x \in X\} \cup C$ be the set of all owners. By (1)–(2), any coalition $S \in \pi$ with $|S| \ge 3$ satisfies $S \subseteq R$. Restricted to $R$, the positive-weight relation is symmetric, bipartite, of maximum degree $3$, and coincides with the friendship graph of Peters & Elkind (`arXiv:1507.03474v1`, Appendix B.1, minus $x_{\mathrm{stalker}}$), which has **girth at least $8$** (bipartite rules out odd cycles; distinct variables per clause rule out $4$- and $6$-cycles). For every $i \in S$, since $i$ is an owner, $u_i(S) \ge \frac{1}{2} > 0$, so by the Basic Median Fact, $f_i(S) \ge e_i(S) + 1$. Thus $|S| = f_i(S) + e_i(S) + 1 \le 2 f_i(S) \le 6$, and $2 f_i(S) \ge |S| \ge 3$ implies $f_i(S) \ge 2$ for every $i \in S$. Hence the subgraph of $R$ induced by $S$ has at most $6$ vertices and minimum degree at least $2$, so it contains a cycle of length at most $6$, contradicting girth $\ge 8$. Therefore $|S| \le 2$ for every $S \in \pi$.

4. **Extracting a satisfying assignment $\mathcal{A}$:**
   Every owner $o \in R$ has $u_o(\pi(o)) \ge \frac{1}{2} > 0$, so $|\pi(o)| = 2$ and $\pi(o)$ pairs $o$ with a friend (not its bait, since baits are singletons).
   - For each $x \in X$, the only non-bait friends of $x_m$ are $x_1$ and $\overline{x}_1$, so either $\{x_m, x_1\} \in \pi$ or $\{x_m, \overline{x}_1\} \in \pi$. Define $\mathcal{A}(x) := \mathrm{true}$ if $\{x_m, \overline{x}_1\} \in \pi$, and $\mathcal{A}(x) := \mathrm{false}$ if $\{x_m, x_1\} \in \pi$.
   - For each clause $c \in C$, the only non-bait friends of $c$ are its three literal occurrences, so $\{c, \ell\} \in \pi$ for some literal occurrence $\ell$ in $c$.
   - We claim $\ell$ is satisfied by $\mathcal{A}$. Suppose for contradiction that $\ell$ is falsified by $\mathcal{A}$. Without loss of generality, $\mathcal{A}(x) = \mathrm{false}$ (so $\{x_m, x_1\} \in \pi$) and $\ell \in \{x_1, x_2\}$. Since $x_1$ is already paired with $x_m$, we must have $\ell = x_2$, so $\{c, x_2\} \in \pi$. Now look at $x_p$: its only non-bait friends are $x_1$ (paired with $x_m$), $x_2$ (paired with $c$), and $x_p'$. Because $x_p$ must be paired with a non-bait friend, we must have $\{x_p, x_p'\} \in \pi$. Then $x_1$ (currently earning $u_{x_1}(\{x_m, x_1\}) = \frac{0 + 2}{2} = 1$) can deviate to $\{x_p, x_p'\}$, earning
     $$u_{x_1}(\{x_1, x_p, x_p'\}) = \mathrm{med}(0, 4, 6) = 4 > 1,$$
     contradicting Nash stability of $\pi$! (The case $\mathcal{A}(x) = \mathrm{true}$ and $\ell = \overline{x}_2$ is symmetric via $\{x_n, x_n'\}$.)

   Therefore every clause $c \in C$ is satisfied by $\mathcal{A}$, so $\varphi$ is satisfiable. $\square$
