# Proof: NP-Completeness of Translation Membership for 1-Parameter OI Macro Tree Transducers

**Target:** `arXiv:0910.2315v1` (Kazuhiro Inaba and Sebastian Maneth, *"The Complexity of Translation Membership for Macro Tree Transducers"*, *PLAN-X 2009*), `main.tex` `L1486–1494`.

We prove that translation membership for **1-parameter**, **input-linear** macro tree transducers in outside-in (call-by-name, OI) mode is **NP-complete** — giving an explicit fixed 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ transducer $M$ that accepts a polynomial-time encoding of **Vertex Cover** (and hence, via the standard reduction, **3-SAT**). This answers *"Can we encode 3-SAT into a 1-parameter mtt?"* **positively** and *"Or, do 1-parameter mtts actually have PTIME translation membership?"* **negatively** (unless $\mathrm{P} = \mathrm{NP}$).

---

## 1. Preliminaries

Following `main.tex` `L320–404` and `L483–508`, an mtt is $M = (Q, \Sigma, \Delta, q_0, R)$ with $q_0 \in Q^{(0)}$ and rules $\langle q, \sigma(x_1, \dots, x_k) \rangle(y_1, \dots, y_m) \to r$ where $q \in Q^{(m)}$, $\sigma \in \Sigma^{(k)}$, and $r \in T_{\Delta \cup (Q \times X_k) \cup Y_m}$. We call $M$ **1-parameter** if every state $q \in Q$ has parameter rank at most $1$ (i.e., $Q = Q^{(0)} \cup Q^{(1)}$), and **input-linear** (prefix `L`) if in every rule right-hand side $r$, each input variable $x_i$ appears at most once.

Recall the OI-substitution $\leftarrow_{\mathrm{OI}}$ (`L381–404`) for $L, L_1 \subseteq T_{\Delta \cup Y_1}$:
$$\begin{aligned}
L \xleftarrow[\mathrm{OI}]{} (L_1) &= \bigcup_{t \in L} \bigl(t \xleftarrow[\mathrm{OI}]{} (L_1)\bigr), \\
y_1 \xleftarrow[\mathrm{OI}]{} (L_1) &= L_1, \\
\delta(t_1, \dots, t_r) \xleftarrow[\mathrm{OI}]{} (L_1) &= \bigl\{\delta(t'_1, \dots, t'_r) : t'_i \in t_i \xleftarrow[\mathrm{OI}]{} (L_1) \text{ for all } 1 \le i \le r\bigr\} \quad (\delta \in \Delta^{(r)}).
\end{aligned}$$
In particular, for any $t \in T_\Delta$ (containing no occurrence of $y_1$), $t \leftarrow_{\mathrm{OI}} (L_1) = \{t\}$.

**Lemma 1 (Associativity of OI-substitution).** *For all $L_0, L_1, L_2 \subseteq T_{\Delta \cup Y_1}$,*
$$\bigl(L_0 \xleftarrow[\mathrm{OI}]{} (L_1)\bigr) \xleftarrow[\mathrm{OI}]{} (L_2) = L_0 \xleftarrow[\mathrm{OI}]{} \bigl(L_1 \xleftarrow[\mathrm{OI}]{} (L_2)\bigr).$$

*Proof.* It suffices to prove $(t \leftarrow_{\mathrm{OI}} (L_1)) \leftarrow_{\mathrm{OI}} (L_2) = t \leftarrow_{\mathrm{OI}} (L_1 \leftarrow_{\mathrm{OI}} (L_2))$ for every single tree $t \in T_{\Delta \cup Y_1}$, by structural induction on $t$:
- If $t = y_1$: both sides equal $L_1 \leftarrow_{\mathrm{OI}} (L_2)$.
- If $t = \delta(t_1, \dots, t_r)$ with $\delta \in \Delta^{(r)}$ (including $r = 0$):
  $$\begin{aligned}
  \bigl(\delta(t_1, \dots, t_r) \xleftarrow[\mathrm{OI}]{} (L_1)\bigr) \xleftarrow[\mathrm{OI}]{} (L_2)
  &= \bigcup_{t'_i \in t_i \leftarrow_{\mathrm{OI}} (L_1)} \bigl\{\delta(t''_1, \dots, t''_r) : t''_i \in t'_i \xleftarrow[\mathrm{OI}]{} (L_2)\bigr\} \\
  &= \bigl\{\delta(t''_1, \dots, t''_r) : t''_i \in (t_i \xleftarrow[\mathrm{OI}]{} (L_1)) \xleftarrow[\mathrm{OI}]{} (L_2)\bigr\} \\
  &= \bigl\{\delta(t''_1, \dots, t''_r) : t''_i \in t_i \xleftarrow[\mathrm{OI}]{} (L_1 \xleftarrow[\mathrm{OI}]{} (L_2))\bigr\} \\
  &= \delta(t_1, \dots, t_r) \xleftarrow[\mathrm{OI}]{} (L_1 \xleftarrow[\mathrm{OI}]{} (L_2)),
  \end{aligned}$$
  using the induction hypothesis in the third equality. Taking the union over $t \in L_0$ yields the claim. $\square$

---

## 2. Construction of the Fixed 1-Parameter $\mathrm{LMTT}_{\mathrm{OI}}$ Transducer $M$

Define $M = (Q, \Sigma, \Delta, q_0, R)$ by:
- **States ($|Q| = 5$, all of rank $\le 1$):** $Q = \{q_0^{(0)}, \mathrm{id}^{(0)}, \mathrm{any}^{(0)}, q^{(1)}, q_{\mathrm{add}}^{(1)}\}$.
- **Input alphabet:** $\Sigma = \{\mathrm{root}^{(1)}, \mathrm{sel}^{(2)}, \mathrm{c}^{(2)}, s^{(1)}, e^{(0)}, \mathrm{end}^{(0)}\}$.
- **Output alphabet:** $\Delta = \{\mathrm{tick}^{(1)}, \mathrm{and}^{(2)}, \mathrm{edge}^{(2)}, s^{(1)}, e^{(0)}, z^{(0)}, \mathrm{end}^{(0)}\}$.
- **Rules ($16$ rules):**
$$\begin{aligned}
(1)\quad & \langle q_0, \mathrm{root}(x_1) \rangle &\to&\ \langle q, x_1 \rangle(z) \\
(2)\quad & \langle q, \mathrm{sel}(x_1, x_2) \rangle(y_1) &\to&\ \mathrm{tick}\bigl(\langle q, x_1 \rangle(\langle q_{\mathrm{add}}, x_2 \rangle(y_1))\bigr) \\
(3)\quad & \langle q, \mathrm{sel}(x_1, x_2) \rangle(y_1) &\to&\ \mathrm{tick}\bigl(\langle q, x_1 \rangle(y_1)\bigr) \\
(4)\quad & \langle q, \mathrm{sel}(x_1, x_2) \rangle(y_1) &\to&\ \langle q, x_1 \rangle(y_1) \\
(5)\quad & \langle q, \mathrm{c}(x_1, x_2) \rangle(y_1) &\to&\ \mathrm{and}\bigl(\mathrm{edge}(y_1, \langle \mathrm{any}, x_2 \rangle),\, \langle q, x_1 \rangle(y_1)\bigr) \\
(6)\quad & \langle q, \mathrm{c}(x_1, x_2) \rangle(y_1) &\to&\ \mathrm{and}\bigl(\mathrm{edge}(\langle \mathrm{any}, x_2 \rangle, y_1),\, \langle q, x_1 \rangle(y_1)\bigr) \\
(7)\quad & \langle q, \mathrm{end} \rangle(y_1) &\to&\ \mathrm{end} \\
(8)\quad & \langle q_{\mathrm{add}}, s(x_1) \rangle(y_1) &\to&\ s(\langle \mathrm{id}, x_1 \rangle) \\
(9)\quad & \langle q_{\mathrm{add}}, s(x_1) \rangle(y_1) &\to&\ y_1 \\
(10)\quad & \langle q_{\mathrm{add}}, e \rangle(y_1) &\to&\ e \\
(11)\quad & \langle q_{\mathrm{add}}, e \rangle(y_1) &\to&\ y_1 \\
(12)\quad & \langle \mathrm{id}, s(x_1) \rangle &\to&\ s(\langle \mathrm{id}, x_1 \rangle) \\
(13)\quad & \langle \mathrm{id}, e \rangle &\to&\ e \\
(14)\quad & \langle \mathrm{any}, s(x_1) \rangle &\to&\ s(\langle \mathrm{any}, x_1 \rangle) \\
(15)\quad & \langle \mathrm{any}, s(x_1) \rangle &\to&\ \langle \mathrm{any}, x_1 \rangle \\
(16)\quad & \langle \mathrm{any}, e \rangle &\to&\ e
\end{aligned}$$

**Syntactic checks:**
- Every rule right-hand side belongs to $T_{\Delta \cup (Q \times X_k) \cup Y_m}$ where $k$ is the rank of the input symbol and $m \in \{0, 1\}$ is the rank of the state.
- Every state has parameter rank $m \le 1$, so $M$ is **1-parameter**.
- In every rule right-hand side, each input variable $x_i$ occurs at most once, so $M$ is **input-linear** ($\mathrm{LMTT}_{\mathrm{OI}}$).
- *(Totality remark: Adding a dummy rule $\langle p, \sigma(x_1, \dots, x_k) \rangle(y_1, \dots, y_m) \to z$ for every pair $(p, \sigma) \in Q \times \Sigma$ not listed above makes $M$ **total** without altering $\llbracket \langle q_0, s \rangle \rrbracket_{\mathrm{OI}}^M$ for any well-formed input tree $s$ constructed below, since no undefined pair is ever reached from such $s$.)*

---

## 3. Exact Semantics of $M$ and Polynomial-Time Reduction

For each integer $i \ge 0$, write $\underline{i} := s^i(e) \in T_\Sigma \cap T_\Delta$ (with $\underline{0} = e$), and for $n \ge 1$ write $V_n := \{\underline{0}, \underline{1}, \dots, \underline{n-1}\}$. Note that $z \notin V_n$ and the trees $\underline{i}$ ($i \ge 0$) are pairwise distinct.

**Lemma 2 (Helper states).** *For all integers $i \ge 0$ and $n \ge 1$:*
1. $\llbracket \langle \mathrm{id}, \underline{i} \rangle \rrbracket_{\mathrm{OI}}^M = \{\underline{i}\}$.
2. $\llbracket \langle \mathrm{any}, \underline{n-1} \rangle \rrbracket_{\mathrm{OI}}^M = V_n$.
3. $\llbracket \langle q_{\mathrm{add}}, \underline{i} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M = \{\underline{i}, y_1\}$.

*Proof.*
1. Induction on $i$: for $i = 0$, rule (13) gives $\{e\}$; for $i \ge 1$, rule (12) gives $\{s(t) : t \in \llbracket \langle \mathrm{id}, \underline{i-1} \rangle \rrbracket_{\mathrm{OI}}^M\} = \{\underline{i}\}$.
2. Induction on $n$: for $n = 1$, rule (16) gives $\{e\} = V_1$; for $n \ge 2$, rules (14)–(15) give $\{s(t) : t \in V_{n-1}\} \cup V_{n-1} = \{\underline{1}, \dots, \underline{n-1}\} \cup \{\underline{0}, \dots, \underline{n-2}\} = V_n$.
3. For $i = 0$, rules (10)–(11) give $\{e\} \cup \{y_1\} = \{\underline{0}, y_1\}$. For $i \ge 1$, rules (8)–(9) and part (1) give $\{s(t) : t \in \llbracket \langle \mathrm{id}, \underline{i-1} \rangle \rrbracket_{\mathrm{OI}}^M\} \cup \{y_1\} = \{\underline{i}, y_1\}$. $\square$

For integers $n \ge 1$ and $m \ge 0$, define the clause/edge chain $C_{n,m} \in T_\Sigma$ inductively by $C_{n,0} := \mathrm{end}$ and $C_{n,j} := \mathrm{c}(C_{n,j-1}, \underline{n-1})$ for $1 \le j \le m$. For $0 \le r \le n$, define the vertex-selection chain $\mathrm{Sel}_{n,m}(r) \in T_\Sigma$ by backward induction on $r$: $\mathrm{Sel}_{n,m}(n) := C_{n,m}$ and $\mathrm{Sel}_{n,m}(r) := \mathrm{sel}(\mathrm{Sel}_{n,m}(r+1), \underline{r})$ for $0 \le r < n$.

For any $L \subseteq T_\Delta$, define $E_{n,m}(L) \subseteq T_\Delta$ to be the set of all trees
$$\mathrm{and}\bigl(\mathrm{edge}(p_1, q_1),\, \mathrm{and}(\mathrm{edge}(p_2, q_2), \dots, \mathrm{and}(\mathrm{edge}(p_m, q_m), \mathrm{end})\cdots)\bigr)$$
such that for every $j \in \{1, \dots, m\}$, either $(p_j \in L \text{ and } q_j \in V_n)$ or $(p_j \in V_n \text{ and } q_j \in L)$. (For $m = 0$, $E_{n,0}(L) = \{\mathrm{end}\}$.)

**Lemma 3 (Evaluation on $C_{n,m}$ and $\mathrm{Sel}_{n,m}(r)$).** *For all integers $n \ge 1$, $m \ge 0$, and every $L \subseteq T_\Delta$:*
1. $\llbracket \langle q, C_{n,m} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M \xleftarrow[\mathrm{OI}]{} (L) = E_{n,m}(L)$.
2. *For every $0 \le r \le n$,*
   $$\llbracket \langle q, \mathrm{Sel}_{n,m}(r) \rangle(y_1) \rrbracket_{\mathrm{OI}}^M \xleftarrow[\mathrm{OI}]{} (L) = \bigcup_{\substack{S \subseteq \{r, \dots, n-1\} \\ |S| \le d \le n - r}} \bigl\{\mathrm{tick}^d(w) : w \in E_{n,m}(\{\underline{i} : i \in S\} \cup L)\bigr\}.$$

*Proof.*
1. By induction on $m$. For $m = 0$, rule (7) gives $\llbracket \langle q, \mathrm{end} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M = \{\mathrm{end}\}$, and $\{\mathrm{end}\} \leftarrow_{\mathrm{OI}} (L) = \{\mathrm{end}\} = E_{n,0}(L)$. For $m \ge 1$, rules (5)–(6) and Lemma 2(2) give
   $$\begin{aligned}
   \llbracket \langle q, C_{n,m} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M
   &= \bigl\{\mathrm{and}(\mathrm{edge}(y_1, v), u),\; \mathrm{and}(\mathrm{edge}(v, y_1), u) : v \in V_n,\; u \in \llbracket \langle q, C_{n,m-1} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M\bigr\} \xleftarrow[\mathrm{OI}]{} (\{y_1\}) \\
   &= \bigl\{\mathrm{and}(\mathrm{edge}(y_1, v), u),\; \mathrm{and}(\mathrm{edge}(v, y_1), u) : v \in V_n,\; u \in \llbracket \langle q, C_{n,m-1} \rangle(y_1) \rrbracket_{\mathrm{OI}}^M\bigr\}.
   \end{aligned}$$
   Applying $\leftarrow_{\mathrm{OI}} (L)$ (noting that each $v \in V_n \subseteq T_\Delta$ contains no $y_1$, and that the occurrence of $y_1$ in $\mathrm{edge}(\cdot, \cdot)$ and occurrences of $y_1$ in $u$ are substituted independently under $\leftarrow_{\mathrm{OI}}$), the induction hypothesis gives
   $$\bigl\{\mathrm{and}(\mathrm{edge}(p, v), w),\; \mathrm{and}(\mathrm{edge}(v, p), w) : p \in L,\; v \in V_n,\; w \in E_{n,m-1}(L)\bigr\} = E_{n,m}(L).$$

2. By downward induction on $r$. For $r = n$, $\mathrm{Sel}_{n,m}(n) = C_{n,m}$, the only choice is $S = \emptyset$ and $d = 0$, and the claim reduces to part (1). Now let $0 \le r < n$, and write $A := \llbracket \langle q, \mathrm{Sel}_{n,m}(r+1) \rangle(y_1) \rrbracket_{\mathrm{OI}}^M$. By rules (2)–(4) and Lemma 2(3),
   $$\llbracket \langle q, \mathrm{Sel}_{n,m}(r) \rangle(y_1) \rrbracket_{\mathrm{OI}}^M = R_2 \cup R_3 \cup R_4,$$
   where
   $$\begin{aligned}
   R_2 &= \bigl\{\mathrm{tick}(t) : t \in A \xleftarrow[\mathrm{OI}]{} (\{\underline{r}, y_1\})\bigr\}, \\
   R_3 &= \bigl\{\mathrm{tick}(t) : t \in A \xleftarrow[\mathrm{OI}]{} (\{y_1\})\bigr\} = \bigl\{\mathrm{tick}(t) : t \in A\bigr\}, \\
   R_4 &= A \xleftarrow[\mathrm{OI}]{} (\{y_1\}) = A.
   \end{aligned}$$
   Now apply $\leftarrow_{\mathrm{OI}} (L)$ to each term (using Lemma 1 for $R_2$ and the fact that $\{\underline{r}, y_1\} \leftarrow_{\mathrm{OI}} (L) = \{\underline{r}\} \cup L$):
   - $R_2 \leftarrow_{\mathrm{OI}} (L) = \{\mathrm{tick}(u) : u \in A \leftarrow_{\mathrm{OI}} (\{\underline{r}\} \cup L)\}$. By the induction hypothesis (applied to $\{\underline{r}\} \cup L$), setting $S := S' \cup \{r\}$ and $d := d' + 1$, this equals the union over all $S \subseteq \{r, \dots, n-1\}$ with $r \in S$ and $|S| \le d \le n - r$ of $\{\mathrm{tick}^d(w) : w \in E_{n,m}(\{\underline{i} : i \in S\} \cup L)\}$.
   - $R_3 \leftarrow_{\mathrm{OI}} (L)$ yields (via IH on $L$, setting $d := d' + 1$) the union over all $S \subseteq \{r+1, \dots, n-1\}$ and $|S| + 1 \le d \le n - r$.
   - $R_4 \leftarrow_{\mathrm{OI}} (L)$ yields (via IH on $L$, setting $d := d'$) the union over all $S \subseteq \{r+1, \dots, n-1\}$ and $|S| \le d \le n - r - 1$.

   For any $S \subseteq \{r+1, \dots, n-1\}$, we have $|S| \le n - r - 1$, so $\{d : |S| + 1 \le d \le n - r\} \cup \{d : |S| \le d \le n - r - 1\} = \{d : |S| \le d \le n - r\}$. Combining with $R_2 \leftarrow_{\mathrm{OI}} (L)$ yields the exact formula for $r$. $\square$

---

## 4. Main Theorems

**Theorem 1 (NP-hardness of 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$).** *The translation membership problem for the fixed 1-parameter input-linear OI-mtt $M$ is NP-hard (under polynomial-time many-one reductions).*

*Proof.* We reduce from **Vertex Cover**: given a finite undirected graph $G = (V, E)$ with $V = \{0, \dots, n-1\}$ and $E = \{\{a_1, b_1\}, \dots, \{a_m, b_m\}\}$ (self-loops allowed) and an integer $k \ge 0$, decide whether there exists $S \subseteq V$ with $|S| \le k$ such that $a_j \in S$ or $b_j \in S$ for all $1 \le j \le m$.

Given $(G, k)$:
- If $n = 0$ or $k \ge n$, then $G$ trivially has a vertex cover of size $\le k$ (take $S = V$); output $(s_{\mathrm{yes}}, t_{\mathrm{yes}}) := (\mathrm{root}(\mathrm{end}), \mathrm{end})$. By rules (1) and (7), $\llbracket \langle q_0, \mathrm{root}(\mathrm{end}) \rangle \rrbracket_{\mathrm{OI}}^M = \{\mathrm{end}\}$, so $(s_{\mathrm{yes}}, t_{\mathrm{yes}}) \in \tau_{\mathrm{OI}, M}$.
- Otherwise ($n \ge 1$ and $0 \le k < n$), construct:
  $$\begin{aligned}
  s_{G,k} &:= \mathrm{root}\bigl(\mathrm{Sel}_{n,m}(0)\bigr) \in T_\Sigma, \\
  t_{G,k} &:= \mathrm{tick}^k\bigl(\mathrm{and}(\mathrm{edge}(\underline{a_1}, \underline{b_1}),\, \mathrm{and}(\mathrm{edge}(\underline{a_2}, \underline{b_2}), \dots, \mathrm{and}(\mathrm{edge}(\underline{a_m}, \underline{b_m}), \mathrm{end})\cdots))\bigr) \in T_\Delta
  \end{aligned}$$
  (with $t_{G,k} := \mathrm{tick}^k(\mathrm{end})$ if $m = 0$).

*Polynomial size:* Counting nodes directly,
$$|s_{G,k}| = 2 + n + \sum_{i=0}^{n-1}(i+1) + m(n+1) = 2 + n + \tfrac{n(n+1)}{2} + m(n+1) = O(n^2 + mn),$$
$$|t_{G,k}| = k + 1 + \sum_{j=1}^{m}(a_j + b_j + 4) \le n + 1 + m(2n + 2) = O(mn).$$
Clearly $(s_{G,k}, t_{G,k})$ is computable in polynomial time in the size of $(G, k)$.

*Correctness:* By rule (1) and Lemma 3(2) with $r = 0$ and $L = \{z\}$,
$$\llbracket \langle q_0, s_{G,k} \rangle \rrbracket_{\mathrm{OI}}^M = \bigcup_{\substack{S \subseteq \{0, \dots, n-1\} \\ |S| \le d \le n}} \bigl\{\mathrm{tick}^d(w) : w \in E_{n,m}(\{\underline{i} : i \in S\} \cup \{z\})\bigr\}.$$
Every tree $w \in E_{n,m}(\{\underline{i} : i \in S\} \cup \{z\})$ has root symbol $\mathrm{and}$ (if $m \ge 1$) or $\mathrm{end}$ (if $m = 0$), never $\mathrm{tick}$. Hence $t_{G,k} \in \llbracket \langle q_0, s_{G,k} \rangle \rrbracket_{\mathrm{OI}}^M$ holds if and only if there exist $S \subseteq \{0, \dots, n-1\}$ and $d$ with $|S| \le d \le n$ such that $d = k$ (which, since $k < n$, is equivalent simply to $|S| \le k$) and for every $1 \le j \le m$, either $\underline{a_j} \in \{\underline{i} : i \in S\} \cup \{z\}$ or $\underline{b_j} \in \{\underline{i} : i \in S\} \cup \{z\}$ (since $\underline{a_j}, \underline{b_j} \in V_n$ already holds). Because $z \neq \underline{i}$ for all $i \ge 0$ and the trees $\underline{i}$ are pairwise distinct, this holds iff $a_j \in S$ or $b_j \in S$ for all $1 \le j \le m$. Thus $(s_{G,k}, t_{G,k}) \in \tau_{\mathrm{OI}, M}$ iff $G$ has a vertex cover of size $\le k$. $\square$

**Corollary 1 (NP-completeness and answer to `L1490–1491`).** *Translation membership for 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ (and hence for 1-parameter $\mathrm{MTT}_{\mathrm{OI}}$) is **NP-complete**. In particular, 3-SAT reduces in polynomial time to translation membership for the fixed 1-parameter $\mathrm{LMTT}_{\mathrm{OI}}$ $M$, and 1-parameter OI-mtts do not have polynomial-time translation membership unless $\mathrm{P} = \mathrm{NP}$.*

*Proof.* NP-hardness follows from Theorem 1 (and composing the standard Karp reduction from 3-SAT to Vertex Cover — given $\varphi$ with $N$ variables $p_0, \dots, p_{N-1}$ and $M'$ clauses $C_j = (\ell_{j,1} \vee \ell_{j,2} \vee \ell_{j,3})$, form $G_\varphi$ on $2N + 3M'$ vertices with $N$ variable edges $\{p_i, \bar p_i\}$, $M'$ clause triangles $\{c_{j,1}, c_{j,2}, c_{j,3}\}$, and $3M'$ edges $\{c_{j,r}, \ell_{j,r}\}$, with threshold $k = N + 2M'$ — yields a direct polynomial-time encoding of 3-SAT into $\tau_{\mathrm{OI}, M}$). Membership in $\mathrm{NP}$ holds for all $\mathrm{MTT}_{\mathrm{OI}}^n$ ($n \ge 1$) by Theorem `\ref{MTTOIn}` of `arXiv:0910.2315v1` (`L670–672`, via Theorem 8 of `\cite{IM08}`). $\square$

---

## 5. References

- K. Inaba and S. Maneth, *"The Complexity of Translation Membership for Macro Tree Transducers"*, *PLAN-X 2009*, `arXiv:0910.2315v1`.
- K. Inaba and S. Maneth, *"The complexity of tree transducer output languages"*, *FSTTCS 2008* (`\cite{IM08}` in `0910.2315v1`).
- M. R. Garey and D. S. Johnson, *Computers and Intractability: A Guide to the Theory of NP-Completeness*, Freeman, 1979 (`\cite{GareyJohnson}` in `0910.2315v1`; NP-completeness of Vertex Cover and 3-SAT).
