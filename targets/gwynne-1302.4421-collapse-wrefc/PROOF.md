# Proof of Conjecture `con:collapseWrefc`: Polynomial-Time Collapse of Relative $\mathcal{WC}_k$ to $\mathcal{WC}_1$

- **Target:** Matthew Gwynne and Oliver Kullmann, *"Towards a theory of good SAT representations"*, `arXiv:1302.4421v4` (cached source `v3`, 2013-05-10), §6.1 Conjecture `con:collapseWrefc` (L1886–1888; `def:relhd` L1880–1882).
- **Result:** **TRUE** (completely self-contained, unconditional, zero external theorems).

> **Theorem.** For every fixed integer $k \ge 1$, there is a deterministic polynomial-time function $t_k : \mathcal{CLS} \times \mathcal{VA}_{\mathrm{fin}} \to \mathcal{CLS}$ (constructible in size $O(n^{2k} + n^k \ell(F)^2)$ where $n = |\mathrm{var}(F)|$, in time polynomial in $\ell(F) + |V|$) such that for every clause-set $F \in \mathcal{CLS}$ and every finite variable set $V \subseteq \mathcal{VA}$:
> 1. $t_k(F, V)$ is a **unique-extension** (bijective model-preserving) CNF-representation of $F$ over $W := \mathrm{var}(F)$ (using fresh auxiliary variables $Y$ disjoint from $W \cup V$); and
> 2. for every partial assignment $\varphi \in \mathrm{PASS}$ with $\mathrm{var}(\varphi) \cap Y = \emptyset$, if asymmetric $k$-resolution derives $\bot$ from $\varphi * F$, then unit propagation yields $r_1(\varphi * t_k(F, V)) = \{\bot\}$.
>
> In particular, whenever $\mathrm{whd}^V(F) \le k$, we have $\mathrm{whd}^V(t_k(F, V)) \le 1$ (and hence also $\mathrm{hd}^V(t_k(F, V)) \le 1$).

*(Here, a CNF-representation of $F$ is a clause-set $F'$ with $\mathrm{var}(F') \supseteq \mathrm{var}(F)$ whose models projected onto $\mathrm{var}(F)$ equal $\mathrm{mod}_{\mathrm{var}(F)}(F)$; our $t_k(F, V)$ even makes the extension from $\mathrm{var}(F)$ to $\mathrm{var}(F')$ unique, so it satisfies both the standard existential-projection definition and the stricter unique-extension / model-count-preserving definition.)*

---

## 1. Conventions & Trivial Cases

- Clauses are finite sets of non-complementary literals (no tautologies); $\bot := \emptyset$ is the empty clause, and $\top := \emptyset$ (as a clause-set) is the empty clause-set.
- For a clause $C$, $\varphi_C$ sets every literal of $C$ to $0$. For a literal $\ell$, $\bar\ell$ denotes its complement.
- **Asymmetric $k$-resolution** (Kleine Büning 1993; `1302.4421v3` L737): a resolution step deriving $\mathrm{res}_x(E_1, E_2) = (E_1 \setminus \{x\}) \cup (E_2 \setminus \{\bar x\})$ (assumed non-tautological, with $x \in E_1, \bar x \in E_2$) is a *$k$-resolution step* iff $\min(|E_1|, |E_2|) \le k$. A *$k$-resolution refutation* of $G$ is a finite DAG of $k$-resolution steps whose sources are clauses in $G$ and whose unique sink (or designated sink) is $\bot$. (Subsumption steps are unnecessary, and removing tautological resolvents is standard; note resolution never introduces new variables, so every clause in a refutation of $G$ uses only variables of $\mathrm{var}(G)$.)
- **Unit propagation $r_1(G)$:** iteratively select any unit clause $\{\ell\} \in G$ and replace $G$ by $\langle \ell \mapsto 1 \rangle * G$ until either $\bot \in G$ (returning $\{\bot\}$) or no unit clause remains. Equivalently, let $L(G) \subseteq \mathrm{lit}(\mathrm{var}(G))$ be the smallest set closed under the rule: for every clause $B \in G$ and $\ell_0 \in B$, if $B \setminus \{\ell_0\} \subseteq L(G)$ then $\bar\ell_0 \in L(G)$. Then $r_1(G) = \{\bot\}$ iff $\bot \in G$ or there exists $x \in \mathrm{var}(G)$ with $\{x, \bar x\} \subseteq L(G)$ (and if $r_1(G) \neq \{\bot\}$, then $L(G)$ is precisely the set of literals falsified by the forced unit assignments of $r_1(G)$).
  *(Check: every step forcing $\ell = 1$ puts $\bar\ell$ into $L(G)$ when the remaining literals of a clause $B$ containing $\ell$ are already falsified; conversely, an immediate induction on the closure order shows that either a contradiction is reached or every literal in $L(G)$ is falsified by $r_1(G)$, and if $r_1(G) \neq \{\bot\}$ then no clause is falsified to $\bot$, while if $\{x, \bar x\} \subseteq L(G)$ then unit propagation derives both $x = 0$ and $x = 1$, hence $\bot$.)*
- **Trivial cases of $t_k(F, V)$:**
  - If $\bot \in F$: set $t_k(F, V) := F$. This preserves $\mathrm{var}(F) \subseteq \mathrm{var}(t_k(F, V))$ per `def:cnfrep` (L1862), has identical models ($\emptyset$), and satisfies $\bot \in \varphi * F$ so $r_1(\varphi * F) = \{\bot\}$ for all $\varphi$.
  - If $F = \emptyset$: set $t_k(F, V) := \emptyset$. Clearly represents $F$, and $\varphi * \emptyset = \emptyset \in \mathcal{SAT}$ for all $\varphi$, so $\mathrm{whd}^V(\emptyset) = 0 \le 1$.

---

## 2. Construction of $t_k(F, V)$ (for $\emptyset \neq F$ and $\bot \notin F$)

Let $W := \mathrm{var}(F)$ and $n := |W| \ge 0$. (Note: if $W = \emptyset$ and $\bot \notin F$, then $F = \emptyset$, already handled; hence $n \ge 1$.) Let
$$\mathcal{C}_k(W) \;:=\; \{C \in \mathcal{CL}(W) : |C| \le k\}$$
be the set of all non-tautological clauses over $W$ of length at most $k$ (including $\bot = \emptyset$). Thus
$$|\mathcal{C}_k(W)| \;=\; \sum_{j=0}^{k} \binom{n}{j} 2^j \;=\; O(n^k).$$

Introduce pairwise distinct fresh Boolean variables (disjoint from $W \cup V$):
- $d_C$ for every $C \in \mathcal{C}_k(W)$ (intended value under $\tau : W \to \{0, 1\}$: $\mathbf{1}[\tau \models C]$);
- $u_{C, \ell}$ for every $C \in \mathcal{C}_k(W)$ and every literal $\ell \in \mathrm{lit}(W)$ (intended value: $\mathbf{1}[\tau \models C \text{ or } \tau(\ell) = 0]$).

Define $t_k(F, V)$ to be the union of the following seven clause families **(R0)**–**(R6)** (note that the construction depends on $V$ only in choosing fresh variables disjoint from $W \cup V$):

- **(R0) Original formula and trigger:** all clauses $D \in F$, together with the unit clause $\{\neg d_\bot\}$.
- **(R1) Seed literals:** for every $C \in \mathcal{C}_k(W)$ and every $\ell \in C$, the unit clause $\{u_{C, \ell}\}$.
- **(R2) Unit propagation from derived clauses:** for every $C \in \mathcal{C}_k(W)$, every nonempty $B \in \mathcal{C}_k(W)$, and every $\ell_0 \in B$, the clause
  $$\{\neg d_B\} \;\cup\; \{\neg u_{C, \ell} : \ell \in B \setminus \{\ell_0\}\} \;\cup\; \{u_{C, \bar\ell_0}\}.$$
- **(R3) Unit propagation from axioms:** for every $C \in \mathcal{C}_k(W)$, every $D \in F$ (nonempty since $\bot \notin F$), and every $\ell_0 \in D$, the clause
  $$\{\neg u_{C, \ell} : \ell \in D \setminus \{\ell_0\}\} \;\cup\; \{u_{C, \bar\ell_0}\}.$$
- **(R4) Contradiction detection:** for every $C \in \mathcal{C}_k(W)$ and every variable $x \in W$, the `3`-clause
  $$\{\neg u_{C, x},\; \neg u_{C, \bar x},\; d_C\}.$$
- **(R5) Importing assignments on $W$:** for every $C \in \mathcal{C}_k(W)$ and every literal $\ell \in \mathrm{lit}(W)$, the `2`-clause
  $$\{\ell,\; u_{C, \ell}\}.$$
- **(R6) Defining clauses (ensuring unique extension):** for every $C \in \mathcal{C}_k(W)$:
  - for nonempty $C$: the clause $\{\neg d_C\} \cup C$, and the `2`-clause $\{\bar\ell, d_C\}$ for every $\ell \in C$;
  - for every $\ell \in \mathrm{lit}(W)$: the `2`-clause $\{\neg d_C, u_{C, \ell}\}$ and the `3`-clause $\{\neg u_{C, \ell}, d_C, \bar\ell\}$.

*(Every clause in (R0)–(R6) is non-tautological: in (R2) and (R3), $B$ and $D$ are non-tautological so $\bar\ell_0 \notin B \setminus \{\ell_0\}$ and $\bar\ell_0 \notin D \setminus \{\ell_0\}$, and all auxiliary variable indices are distinct; in (R6), $d_C, u_{C, \ell} \notin W$ and $C$ is non-tautological.)*

---

## 3. Polynomial Size and Runtime

For fixed $k \ge 1$, writing $M := |\mathcal{C}_k(W)| = O(n^k)$:
- Variables: $n + M(1 + 2n) = O(n^{k+1})$.
- Literal occurrences:
  - (R0): $\ell(F) + 1$;
  - (R1): $\le k M = O(n^k)$;
  - (R2): $\le M \cdot M \cdot k(k + 1) = O(n^{2k})$;
  - (R3): $M \cdot \sum_{D \in F} |D|^2 \le M \cdot \ell(F)^2 = O(n^k \ell(F)^2)$;
  - (R4): $3n M = O(n^{k+1})$;
  - (R5): $4n M = O(n^{k+1})$;
  - (R6): $\le M(4k + 10n) = O(n^{k+1})$.

Hence $\ell(t_k(F, V)) = O(n^{2k} + n^k \ell(F)^2)$, and constructing $t_k(F, V)$ (choosing fresh auxiliary variable names disjoint from $W \cup V$) clearly takes deterministic polynomial time in $\ell(F) + |V|$ for every fixed $k \ge 1$ (since $n \le \ell(F)$).

---

## 4. Unique-Extension Representation Property

Let $Y := \mathrm{var}(t_k(F, V)) \setminus W$ be the set of auxiliary variables.

- **Soundness ($\tilde\tau \models t_k(F, V) \implies \tilde\tau|_W \models F$):** Immediate because $F \subseteq t_k(F, V)$ by **(R0)**.
- **Uniqueness of extension:** Suppose $\tilde\tau : W \cup Y \to \{0, 1\}$ satisfies $t_k(F, V)$, and let $\tau := \tilde\tau|_W$.
  - For $C = \bot$: $\{\neg d_\bot\}$ in **(R0)** forces $\tilde\tau(d_\bot) = 0 = \mathbf{1}[\tau \models \bot]$.
  - For nonempty $C \in \mathcal{C}_k(W)$: $\{\neg d_C\} \cup C$ and $\{\bar\ell, d_C\}$ ($\ell \in C$) in **(R6)** force $\tilde\tau(d_C) = 1 \iff \tau \models C$.
  - For every $C \in \mathcal{C}_k(W)$ and $\ell \in \mathrm{lit}(W)$: $\{\neg d_C, u_{C, \ell}\}$ in **(R6)** and $\{\ell, u_{C, \ell}\}$ in **(R5)** force $\tilde\tau(u_{C, \ell}) = 1$ whenever $\tilde\tau(d_C) = 1$ or $\tau(\ell) = 0$; conversely, $\{\neg u_{C, \ell}, d_C, \bar\ell\}$ in **(R6)** forces $\tilde\tau(u_{C, \ell}) = 0$ whenever $\tilde\tau(d_C) = 0$ and $\tau(\ell) = 1$. Thus $\tilde\tau(u_{C, \ell}) = \mathbf{1}[\tau \models C \text{ or } \tau(\ell) = 0]$.
- **Completeness ($\tau \models F \implies \tilde\tau \models t_k(F, V)$):** Given any $\tau : W \to \{0, 1\}$ with $\tau \models F$, define $\tilde\tau$ extending $\tau$ by $\tilde\tau(d_C) := \mathbf{1}[\tau \models C]$ and $\tilde\tau(u_{C, \ell}) := \mathbf{1}[\tau \models C \text{ or } \tau(\ell) = 0]$. We verify **(R0)**–**(R6)**:
  - **(R0):** $\tau \models F$, and $\tilde\tau(d_\bot) = \mathbf{1}[\tau \models \bot] = 0$.
  - **(R1):** for $\ell \in C$, if $\tau \models C$ then $\tilde\tau(u_{C, \ell}) = 1$; if $\tau \not\models C$ then $\tau(\ell) = 0$, so again $\tilde\tau(u_{C, \ell}) = 1$.
  - **(R2):** if $\tau \models C$, then $\tilde\tau(u_{C, \bar\ell_0}) = 1$. If $\tau \not\models C$ and $\tilde\tau(d_B) = 1$ (i.e., $\tau \models B$) and $\tilde\tau(u_{C, \ell}) = 1$ (i.e., $\tau(\ell) = 0$) for all $\ell \in B \setminus \{\ell_0\}$, then $\tau \models B$ forces $\tau(\ell_0) = 1$, hence $\tau(\bar\ell_0) = 0$, so $\tilde\tau(u_{C, \bar\ell_0}) = 1$.
  - **(R3):** if $\tau \models C$, then $\tilde\tau(u_{C, \bar\ell_0}) = 1$. If $\tau \not\models C$ and $\tilde\tau(u_{C, \ell}) = 1$ (i.e., $\tau(\ell) = 0$) for all $\ell \in D \setminus \{\ell_0\}$, then since $\tau \models D$ we have $\tau(\ell_0) = 1$, hence $\tau(\bar\ell_0) = 0$, so $\tilde\tau(u_{C, \bar\ell_0}) = 1$.
  - **(R4):** if $\tau \models C$, then $\tilde\tau(d_C) = 1$. If $\tau \not\models C$, then $\tilde\tau(u_{C, x}) = \mathbf{1}[\tau(x) = 0]$ and $\tilde\tau(u_{C, \bar x}) = \mathbf{1}[\tau(x) = 1]$ cannot both be $1$.
  - **(R5):** if $\tau(\ell) = 1$, satisfied; if $\tau(\ell) = 0$, then $\tilde\tau(u_{C, \ell}) = 1$, satisfied.
  - **(R6):** holds directly by definition of $\tilde\tau(d_C)$ and $\tilde\tau(u_{C, \ell})$.

Thus $\tilde\tau \mapsto \tilde\tau|_W$ is a bijection from $\mathrm{mod}_{W \cup Y}(t_k(F, V))$ onto $\mathrm{mod}_W(F)$. $\blacksquare$

---

## 5. Completeness of Unit Propagation ($r_1(\varphi * t_k(F, V)) = \{\bot\}$)

Let $\varphi \in \mathrm{PASS}$ with $\mathrm{var}(\varphi) \cap Y = \emptyset$ be any partial assignment such that asymmetric $k$-resolution derives $\bot$ from $\varphi * F$. (Notice that if $\mathrm{whd}^V(F) \le k$ and $\varphi \in \mathrm{PASS}(V)$ satisfies $\varphi * t_k(F, V) \in \mathcal{USAT}$, then since $t_k(F, V)$ represents $F$ over $W$ and $\mathrm{var}(\varphi) \cap Y = \emptyset$, we have $\varphi * F \in \mathcal{USAT}$, so asymmetric $k$-resolution indeed derives $\bot$ from $\varphi * F$.)

Let $P$ be a $k$-resolution refutation DAG of $\varphi * F$ ending at a sink node labelled $\bot$. Because resolution never introduces variables, every clause in $P$ is a non-tautological clause over $W' := \mathrm{var}(\varphi * F) \subseteq W \setminus \mathrm{var}(\varphi)$. Let
$$v_1, v_2, \dots, v_m$$
be a topological listing of **all** nodes of $P$ whose clause labels $C_i := \mathrm{cl}(v_i)$ have length at most $k$ (including any axioms $\varphi * D$ of length $\le k$ that appear in $P$), ordered so that every proper ancestor of $v_i$ of length $\le k$ precedes $v_i$ and ending at the sink $v_m$ with $C_m = \bot$. Then $C_i \in \mathcal{C}_k(W') \subseteq \mathcal{C}_k(W)$ for every $i \in [m]$.

**Lemma (Top-down `r_1` extraction).** *Fix $i \in [m]$ and set $S := \{C_1, \dots, C_{i-1}\}$ and $\psi := (\varphi|_W) \cup \varphi_{C_i}$ (well-defined since $\mathrm{var}(C_i) \cap \mathrm{var}(\varphi) = \emptyset$). Let $L \subseteq \mathrm{lit}(W)$ be the closure of $C_i \cup \{\ell \in \mathrm{lit}(W) : \varphi(\ell) = 0\}$ under the unit-propagation rule:*
$$\text{for every } B \in S \text{ and } \ell_0 \in B,\quad B \setminus \{\ell_0\} \subseteq L \;\Longrightarrow\; \bar\ell_0 \in L.$$
*Then either $\bot \in S$, or there exists a literal $x \in W$ with $\{x, \bar x\} \subseteq L$, or there exists an axiom $D \in F$ with $D \subseteq L$.*

*Proof.* Assume $\bot \notin S$. We trace a downward path in the reversed DAG $P$ starting from the node $v := v_i$ (writing $E := \mathrm{cl}(v)$), maintaining the invariant $E \subseteq L$:
- **Base:** $v = v_i$, so $E = C_i \subseteq L$ by definition of $L$.
- **If $v$ is an axiom node of $\varphi * F$:** then $E = \varphi * D$ for some $D \in F$. Every literal of $D \setminus E$ is falsified by $\varphi$ (hence lies in $L$), and $E \subseteq L$ by the invariant, so $D \subseteq L$. Done!
- **If $v$ is an internal node deriving $E = \mathrm{res}_x(E_1, E_2)$ from parent nodes $w_1, w_2$ of $P$:**
  - If $v \neq v_i$ and $|E| \le k$, then $v$ is a proper ancestor of $v_i$ of length $\le k$, so $v$ precedes $v_i$ in the topological order, whence $E \in S$ (and $E$ is nonempty since $\bot \notin S$). Pick any $\ell_0 \in E$; then $E \setminus \{\ell_0\} \subseteq E \subseteq L$, so the closure rule gives $\bar\ell_0 \in L$, yielding $\{\ell_0, \bar\ell_0\} \subseteq L$. Done!
  - Otherwise (either $v = v_i$, or $|E| > k$), since $E = \mathrm{res}_x(E_1, E_2)$ is a $k$-resolution step, at least one parent node — say $w_2$, with $\bar x \in E_2 = \mathrm{cl}(w_2)$ and $x \in E_1 = \mathrm{cl}(w_1)$ — satisfies $|E_2| \le k$. Because $w_2$ is a proper ancestor of $v$ (and $v$ is either $v_i$ or an ancestor of $v_i$), $w_2$ is a proper ancestor of $v_i$ of length $\le k$, so $w_2$ precedes $v_i$ in the topological order, giving $E_2 \in S$. By definition of resolvent, $E_2 \setminus \{\bar x\} \subseteq E \subseteq L$, so the closure rule gives $\overline{\bar x} = x \in L$. Since $E_1 \setminus \{x\} \subseteq E \subseteq L$, it follows that $E_1 \subseteq L$. Continue the trace at $w_1$.

Because $P$ is a finite acyclic DAG, this trace terminates in finitely many steps at either a contradiction $\{x, \bar x\} \subseteq L$ or an axiom $D \in F$ with $D \subseteq L$. $\blacksquare$

*(Note: we did not even need the `D` case to bounce back into `S` — `S` alone falsifies all of `D`!)*

**Induction on $i = 1, \dots, m$.** We prove that $r_1(\varphi * t_k(F, V))$ derives $\{\bot\}$ (either at some step $i < m$, or at step $i = m$). Specifically, assume $r_1(\varphi * t_k(F, V)) \neq \{\bot\}$ and that for all $j < i$, unit propagation on $\varphi * t_k(F, V)$ has already forced $d_{C_j} = 1$. (In particular, $\bot \notin S := \{C_1, \dots, C_{i-1}\}$, since $d_\bot = 1$ would immediately clash with $\{\neg d_\bot\}$ in **(R0)**.)

Let $U := \{\ell \in \mathrm{lit}(W) : r_1(\varphi * t_k(F, V)) \text{ forces } u_{C_i, \ell} = 1\}$.
1. By **(R1)**, every $\ell \in C_i$ has unit clause $\{u_{C_i, \ell}\} \in t_k(F, V)$, so $C_i \subseteq U$.
2. By **(R5)**, for every $\ell \in \mathrm{lit}(W)$ with $\varphi(\ell) = 0$, the clause $\{\ell, u_{C_i, \ell}\}$ reduces to the unit $\{u_{C_i, \ell}\}$ in $\varphi * t_k(F, V)$, so $\ell \in U$.
3. By **(R2)** and the induction hypothesis ($d_B = 1$ for every $B \in S$, with every $B \in S$ nonempty since $\bot \notin S$): for every $B \in S$ and $\ell_0 \in B$, if $B \setminus \{\ell_0\} \subseteq U$, then the clause $\{\neg d_B\} \cup \{\neg u_{C_i, \ell} : \ell \in B \setminus \{\ell_0\}\} \cup \{u_{C_i, \bar\ell_0}\}$ reduces to the unit $\{u_{C_i, \bar\ell_0}\}$, so $\bar\ell_0 \in U$.

Thus $U$ satisfies all closure conditions defining $L$ in the Lemma, whence **$L \subseteq U$**. Apply the Lemma:
- If $\{x, \bar x\} \subseteq L \subseteq U$, then **(R4)**'s clause $\{\neg u_{C_i, x}, \neg u_{C_i, \bar x}, d_{C_i}\}$ reduces to the unit $\{d_{C_i}\}$, forcing $d_{C_i} = 1$.
- If $D \subseteq L \subseteq U$ for some $D \in F$ (nonempty since $\bot \notin F$), pick any $\ell_0 \in D$. Then $D \setminus \{\ell_0\} \subseteq U$, so **(R3)**'s clause $\{\neg u_{C_i, \ell} : \ell \in D \setminus \{\ell_0\}\} \cup \{u_{C_i, \bar\ell_0}\}$ reduces to $\{u_{C_i, \bar\ell_0}\}$, forcing $\bar\ell_0 \in U$. Since $\ell_0 \in D \subseteq U$ as well, **(R4)** on $\mathrm{var}(\ell_0)$ reduces to $\{d_{C_i}\}$, forcing $d_{C_i} = 1$.

In both cases, $r_1(\varphi * t_k(F, V))$ forces $d_{C_i} = 1$ (unless it already derived $\{\bot\}$). At $i = m$, we have $C_m = \bot$, so $d_\bot = 1$ clashes with $\{\neg d_\bot\}$ in **(R0)**, yielding $r_1(\varphi * t_k(F, V)) = \{\bot\}$. $\blacksquare$

*(Note: for any $V \subseteq \mathcal{VA}$ — even if $V \not\subseteq W$ — if $\mathrm{whd}^V(F) \le k$, then for every $\varphi \in \mathrm{PASS}(V)$ with $\varphi * t_k(F, V) \in \mathcal{USAT}$, we have $\varphi * F \in \mathcal{USAT}$ by Section 4, hence asymmetric $k$-resolution refutes $\varphi * F$, hence $r_1(\varphi * t_k(F, V)) = \{\bot\}$ by Section 5, proving $\mathrm{whd}^V(t_k(F, V)) \le 1$.)*

---

## 6. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) verifies:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. Exact construction of $t_k(F, V)$ (R0)–(R6), checking non-tautology, exact clause/variable counts matching the Section 3 bounds, and exact **bijective** unique-extension model correspondence $|\mathrm{mod}_{W \cup Y}(t_k(F, V))| = |\mathrm{mod}_W(F)|$ (on small instances with brute force over $W$, plus exact extension-and-uniqueness verification on all models of larger instances).
3. Exact unit-propagation refutation $r_1(\varphi * t_k(F, V)) = \{\bot\}$ on:
   - trivial cases $F = \emptyset$ and $\bot \in F$;
   - $A_2$ ($k = 2$: $339$ cls, $r_1(t_2) = \{\bot\}$; bonus $k = 1$: $143$ cls, $r_1(t_1) = \{\bot\}$ via (R6) lifting $d_{\{x\}} = d_{\{\bar x\}} = 1$ to the unit clash $x / \bar x$);
   - $A_3$ ($k = 3$: $2{,}810$ cls, $r_1(t_3) = \{\bot\}$, unique extension; note $k$-res fails on $A_3$ at $k = 2$);
   - **asymmetric long-clause test ($|D| = 4 > k = 2$):** `F = { {a, b, c, d}, {~a, e}, {~a, ~e}, {~b, e}, {~b, ~e}, {~c, e}, {~c, ~e}, {~d, e}, {~d, ~e} }` ($7{,}625$ cls, $r_1(F) \neq \{\bot\}$, $k$-res$(F, 2) = \{\bot\}$, $r_1(t_2) = \{\bot\}$, unique extension — genuinely exercising Rule **(R3)** on a clause of length $> k$);
   - **satisfiable partial-assignment test ($V = W$):** a satisfiable `4`-var formula `G` ($4$ models, $3{,}609$ cls, testing **all $3^4 = 81$** partial assignments $\varphi \in \mathrm{PASS}(W)$: all $34$ UNSAT refuted by $r_1(\varphi * t_2)$, all $47$ SAT unrefuted, exact unique extension);
   - **non-subset $V \not\subseteq W$ test:** $H$ gated by $w$ with $V = \{w, z_{\mathrm{ext}}\}$ ($z_{\mathrm{ext}} \notin W$, $3{,}443$ cls, all $6$ partial assignments refuted by $r_1$, unique extension).
