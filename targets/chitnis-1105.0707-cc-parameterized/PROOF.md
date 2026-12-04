# Parameterized Complexity of `Conflicting Coalitions` (`CC`) by $|Ag| + |R|$ (`arXiv:1105.0707v1`)

## Main Theorems

We completely resolve the parameterized complexity of `Conflicting Coalitions` (`CC`) with respect to the combined parameter $\kappa = |Ag| + |R|$ (the sole open problem in Chitnis–Hajiaghayi–Liaghat, *AAAI 2011*, `arXiv:1105.0707v1` §4 Fig. 2, §9, & §11) under both binary and unary encodings of numerical inputs $(\mathbf{en}, \mathbf{req}, \mathbf{b})$:

1. **Theorem 1 (Binary Encoding — $\mathbf{co\text{-}para\text{-}NP}$-completeness):**
   When endowments, requirements, and resource bounds are encoded in binary, `CC` is $\mathbf{co\text{-}NP}$-complete even when restricted to $|Ag| = 2$ agents and $|R| = 1$ resource (parameter $|Ag| + |R| = 3$). Hence `CC` parameterized by $|Ag| + |R|$ is **$\mathbf{co\text{-}para\text{-}NP}$-hard** (not in $\mathbf{XP}$ unless $\mathbf{P} = \mathbf{NP}$).

2. **Theorem 2 (Unary Encoding — $\mathbf{co\text{-}W[1]}$-hardness):**
   Even when all numerical inputs $(\mathbf{en}, \mathbf{req}, \mathbf{b})$ are encoded in unary (polynomially bounded in input size), `CC` parameterized by $|Ag| + |R|$ is **$\mathbf{co\text{-}W[1]}$-hard**, already for $|Ag| = 2$ agents and $|R| = 5\binom{k}{2} + k + 1$ resources (hence not in $\mathbf{FPT}$ unless $\mathbf{FPT} = \mathbf{W[1]}$).

3. **Theorem 3 (Unary Encoding — $\mathbf{co\text{-}XP} = \mathbf{XP}$ Membership):**
   Under unary encoding of $(\mathbf{en}, \mathbf{req}, \mathbf{b})$, `CC` is in $\mathbf{co\text{-}XP}$ ($= \mathbf{XP}$) parameterized by $|Ag| + |R|$: letting $W := \max_{r \in R} \max(\mathbf{b}(r), \mathbf{en}(C_1, r), \mathbf{en}(C_2, r))$ (with $W := 0$ when $R = \emptyset$), `CC` is decidable in $O(|G| \cdot (|Ag| + |R| + 1) \cdot 4^{|Ag|} \cdot (W+1)^{3|R|} \log(W+2))$ time.

*(Technical remark on `1105.0707v1` §9: Section 9 leaves `CC(|Ag|+|R|)` open because an integer quadratic term $x_g X_g$ appears in $\mathbf{req}(G_1 \cup G_2, r) > \mathbf{b}(r)$. We also observe that $\overline{\mathrm{CC}}$ tests $\neg\mathrm{respects}(G_1,\mathbf{b}) \lor \neg\mathrm{respects}(G_2,\mathbf{b}) \lor \mathrm{respects}(G_1 \cup G_2, \mathbf{b})$; our hardness constructions exploit the first clause via a unique singleton witness $G_2 = \{g_{\mathrm{dum}}\}$ that automatically breaks $\mathrm{respects}(G_1 \cup G_2, \mathbf{b})$ while forcing exact equality $\mathbf{req}(G_1, r) = \mathbf{en}(C_1, r)$ across all resources.)*

---

## 1. Formal Problem Definition (`arXiv:1105.0707v1`, §1.2, §2.1, & §8.1)

A Coalition Resource Game (CRG) is $\Gamma = \langle Ag, G, R, G_1, \dots, G_n, \mathbf{en}, \mathbf{req} \rangle$ with finite agent set $Ag = \{a_1, \dots, a_n\}$, finite goal set $G$, finite resource set $R$, satisfaction sets $G_i \subseteq G$ ($i \in [n]$), endowment function $\mathbf{en} : Ag \times R \to \mathbb{N}$, and requirement function $\mathbf{req} : G \times R \to \mathbb{N}$ (where $\mathbb{N} = \{0, 1, 2, \dots\}$). For $C \subseteq Ag$, $G' \subseteq G$, and $r \in R$:
$$
\mathbf{en}(C, r) = \sum_{a \in C} \mathbf{en}(a, r), \qquad \mathbf{req}(G', r) = \sum_{g \in G'} \mathbf{req}(g, r).
$$
A goal set $G' \subseteq G$ is in $\mathrm{succ}(C)$ iff $G' \neq \emptyset$, $G' \cap G_i \neq \emptyset$ for all $i \in C$, and $\mathbf{req}(G', r) \le \mathbf{en}(C, r)$ for all $r \in R$. Given a bound $\mathbf{b} : R \to \mathbb{N}$, $G_0$ *respects* $\mathbf{b}$ iff $\forall r \in R,\, \mathbf{req}(G_0, r) \le \mathbf{b}(r)$, and
$$
\mathrm{cgs}(G_1, G_2, \mathbf{b}) \iff \mathrm{respects}(G_1, \mathbf{b}) \land \mathrm{respects}(G_2, \mathbf{b}) \land \neg\mathrm{respects}(G_1 \cup G_2, \mathbf{b}).
$$
**`Conflicting Coalitions` (`CC`):** Given $(\Gamma, C_1, C_2, \mathbf{b})$, decide whether $\mathrm{cgs}(G_1, G_2, \mathbf{b})$ holds for all $G_1 \in \mathrm{succ}(C_1)$ and all $G_2 \in \mathrm{succ}(C_2)$.

Equivalently, $(\Gamma, C_1, C_2, \mathbf{b})$ is a **NO-instance** of `CC` (a YES-instance of $\overline{\mathrm{CC}}$) iff $\mathrm{succ}(C_1) \neq \emptyset$, $\mathrm{succ}(C_2) \neq \emptyset$, and there exist $G_1 \in \mathrm{succ}(C_1)$ and $G_2 \in \mathrm{succ}(C_2)$ satisfying at least one of:
1. $\neg\mathrm{respects}(G_1, \mathbf{b})$ ($\exists r \in R : \mathbf{req}(G_1, r) > \mathbf{b}(r)$),
2. $\neg\mathrm{respects}(G_2, \mathbf{b})$ ($\exists r \in R : \mathbf{req}(G_2, r) > \mathbf{b}(r)$), or
3. $\mathrm{respects}(G_1 \cup G_2, \mathbf{b})$ ($\forall r \in R : \mathbf{req}(G_1 \cup G_2, r) \le \mathbf{b}(r)$).
(If $\mathrm{succ}(C_1) = \emptyset$ or $\mathrm{succ}(C_2) = \emptyset$, `CC` answers YES vacuously.)

*(In particular, `CC` is trivially in $\mathbf{co\text{-}NP}$ because guessing $(G_1, G_2)$ and checking membership in $\mathrm{succ}(C_1) \times \mathrm{succ}(C_2)$ plus (1)–(3) takes polynomial time.)*

---

## 2. Proof of Theorem 1 (Binary Encoding: $\mathbf{co\text{-}NP}$-complete for $|Ag| = 2, |R| = 1$)

We reduce from `Subset Sum` (Karp 1972): given positive integers $w_1, \dots, w_m \ge 1$ and target $T \ge 1$ (in binary), decide whether there exists $I \subseteq \{1, \dots, m\}$ with $\sum_{i \in I} w_i = T$.

Construct an instance $(\Gamma, C_1, C_2, \mathbf{b})$ of `CC` as follows:
- $Ag = \{a_1, a_2\}$ ($|Ag| = 2$), $C_1 = \{a_1\}$, $C_2 = \{a_2\}$, $R = \{r_1\}$ ($|R| = 1$).
- $G = \{g_1, \dots, g_m, g_{\mathrm{dum}}\}$, with $G_{a_1} = \{g_1, \dots, g_m\}$ and $G_{a_2} = \{g_{\mathrm{dum}}\}$.
- Requirements: $\mathbf{req}(g_i, r_1) := 2 w_i$ for $1 \le i \le m$, and $\mathbf{req}(g_{\mathrm{dum}}, r_1) := 2T - 1$.
- Endowments and bound: $\mathbf{en}(a_1, r_1) := 2T$, $\mathbf{en}(a_2, r_1) := 2T - 1$, $\mathbf{b}(r_1) := 2T - 1$.

Clearly this construction runs in polynomial time, has $|Ag| + |R| = 3$, and all integers fit in $O(\log(\max(T, \max_i w_i)))$ bits (with $m = 0$ giving $G_{a_1} = \emptyset \implies \mathrm{succ}(C_1) = \emptyset \implies \mathrm{CC} = \text{YES}$).

**Correctness (`Subset Sum` is YES $\iff$ `CC` is NO):**
1. *Structure of $\mathrm{succ}(C_2)$:* Every $G_2 \in \mathrm{succ}(C_2)$ must contain $g_{\mathrm{dum}}$ (since $G_{a_2} = \{g_{\mathrm{dum}}\}$). Because $\mathbf{req}(g_{\mathrm{dum}}, r_1) = 2T - 1 = \mathbf{en}(a_2, r_1)$ and $\mathbf{req}(g_i, r_1) = 2w_i \ge 2$ for all $i \in [m]$, no $g_i$ can accompany $g_{\mathrm{dum}}$ in $G_2$. Thus $\mathrm{succ}(C_2) = \{\{g_{\mathrm{dum}}\}\}$, and $\{g_{\mathrm{dum}}\}$ always respects $\mathbf{b}$.
2. *Structure of $\mathrm{succ}(C_1)$:* Every $G_1 \in \mathrm{succ}(C_1)$ must contain at least one $g_i \in G_{a_1}$. Since $\mathbf{req}(g_i, r_1) + \mathbf{req}(g_{\mathrm{dum}}, r_1) = 2w_i + (2T - 1) \ge 2T + 1 > 2T = \mathbf{en}(a_1, r_1)$, we have $g_{\mathrm{dum}} \notin G_1$. Thus $G_1 \in \mathrm{succ}(C_1)$ iff $\emptyset \neq G_1 \subseteq \{g_1, \dots, g_m\}$ and $\sum_{g_i \in G_1} 2w_i \le 2T$.
3. *Equivalence:* For every $G_1 \in \mathrm{succ}(C_1)$ and $G_2 = \{g_{\mathrm{dum}}\} \in \mathrm{succ}(C_2)$, since $g_{\mathrm{dum}} \notin G_1$ and $G_1 \neq \emptyset$:
   $$
   \mathbf{req}(G_1 \cup \{g_{\mathrm{dum}}\}, r_1) = \mathbf{req}(G_1, r_1) + (2T - 1) \ge 2 + (2T - 1) > 2T - 1 = \mathbf{b}(r_1),
   $$
   so $\neg\mathrm{respects}(G_1 \cup \{g_{\mathrm{dum}}\}, \mathbf{b})$ and $\mathrm{respects}(\{g_{\mathrm{dum}}\}, \mathbf{b})$ always hold. Therefore `CC` answers NO iff there exists $G_1 \in \mathrm{succ}(C_1)$ with $\neg\mathrm{respects}(G_1, \mathbf{b})$, i.e., $2T - 1 < \mathbf{req}(G_1, r_1) \le 2T$, which (since all $2w_i$ are even) holds iff $\sum_{g_i \in G_1} w_i = T$. $\blacksquare$

---

## 3. Proof of Theorem 2 (Unary Encoding: $\mathbf{co\text{-}W[1]}$-hard by $|Ag| + |R|$)

We give a polynomial-time parameterized reduction from `Multicolored k-Clique` ($\mathbf{W[1]}$-complete parameterized by $k$, Fellows–Hermelin–Rosamond–Vialette 2009) to $\overline{\mathrm{CC}}$ with $|Ag| = 2$, $|R| = O(k^2)$, and all numerical values bounded by $O(k^2 N)$ (hence polynomial in unary).

Let the `Multicolored k-Clique` instance have $k \ge 2$ color classes $V_1, \dots, V_k$, each of size $N \ge 1$ with vertices indexed by $\mathrm{id}(v) \in \{1, \dots, N\}$, and edge sets $E_{i, j} \subseteq V_i \times V_j$ for $1 \le i < j \le k$. Construct $(\Gamma, C_1, C_2, \mathbf{b})$:

- **Agents & coalitions:** $Ag = \{a_1, a_2\}$ ($|Ag| = 2$), $C_1 = \{a_1\}$, $C_2 = \{a_2\}$.
- **Resources ($|R| = k + 5\binom{k}{2} + 1$):**
  - Vertex-selection counters $r^{\mathrm{ver}}_i$ for $1 \le i \le k$;
  - Edge-selection counters $r^{\mathrm{edge}}_{i, j}$ for $1 \le i < j \le k$;
  - Endpoint-matching pairs $r_{i, j}, \bar{r}_{i, j}, r_{j, i}, \bar{r}_{j, i}$ for $1 \le i < j \le k$;
  - One global sum-enforcer resource $r^*$.
- **Goals:**
  - For each $i \in [k]$ and $v \in V_i$, a goal $g_v$ with $\mathbf{req}(g_v, r^{\mathrm{ver}}_i) = 1$, and for every $j \neq i$, $\mathbf{req}(g_v, r_{i, j}) = \mathrm{id}(v)$ and $\mathbf{req}(g_v, \bar{r}_{i, j}) = N - \mathrm{id}(v)$ (all other $r \in R \setminus \{r^*\}$ set to $0$).
  - For each $1 \le i < j \le k$ and $e = \{u, w\} \in E_{i, j}$ ($u \in V_i, w \in V_j$), a goal $g_e$ with $\mathbf{req}(g_e, r^{\mathrm{edge}}_{i, j}) = 1$, $\mathbf{req}(g_e, r_{i, j}) = N - \mathrm{id}(u)$, $\mathbf{req}(g_e, \bar{r}_{i, j}) = \mathrm{id}(u)$, $\mathbf{req}(g_e, r_{j, i}) = N - \mathrm{id}(w)$, $\mathbf{req}(g_e, \bar{r}_{j, i}) = \mathrm{id}(w)$ (other $r \neq r^*$ set to $0$).
  - For all non-dummy goals $g \in G_{\mathrm{main}} := \{g_v\} \cup \{g_e\}$, set $\mathbf{req}(g, r^*) := \sum_{r \in R \setminus \{r^*\}} \mathbf{req}(g, r)$. Note that for $k \ge 2$ and $N \ge 1$, every $g_v$ has $\mathbf{req}(g_v, r^*) = 1 + (k-1)N \ge 2$, and every $g_e$ has $\mathbf{req}(g_e, r^*) = 1 + 2N \ge 3$.
  - One dummy goal $g_{\mathrm{dum}}$ with $\mathbf{req}(g_{\mathrm{dum}}, r) = 0$ for $r \neq r^*$ and $\mathbf{req}(g_{\mathrm{dum}}, r^*) = T^* - 1$, where $T^*$ is defined below.
- **Preferences, endowments, and bounds:**
  - $G_{a_1} = G_{\mathrm{main}}$, $G_{a_2} = \{g_{\mathrm{dum}}\}$.
  - Define target capacity $E(r^{\mathrm{ver}}_i) = 1$, $E(r^{\mathrm{edge}}_{i, j}) = 1$, $E(r_{i, j}) = E(\bar{r}_{i, j}) = E(r_{j, i}) = E(\bar{r}_{j, i}) = N$, and
    $$
    T^* := E(r^*) := \sum_{r \in R \setminus \{r^*\}} E(r) = k + \binom{k}{2}(1 + 4N).
    $$
  - Set $\mathbf{en}(a_1, r) := E(r)$ for all $r \in R$; $\mathbf{en}(a_2, r) := 0$ for $r \neq r^*$ and $\mathbf{en}(a_2, r^*) := T^* - 1$.
  - Set $\mathbf{b}(r) := E(r)$ for $r \neq r^*$ and $\mathbf{b}(r^*) := T^* - 1$.

Notice $|Ag| + |R| = k + 5\binom{k}{2} + 3 = O(k^2)$ depends only on $k$, and all integers are in $\{0, \dots, T^*\}$ with $T^* = O(k^2 N)$, so the reduction is polynomial time even under unary encoding.

**Correctness (`Multicolored k-Clique` is YES $\iff$ `CC` is NO):**
1. Just as in Theorem 1, every $G_2 \in \mathrm{succ}(C_2)$ contains $g_{\mathrm{dum}}$, and since $\mathbf{req}(g, r^*) \ge 2$ for all $g \in G_{\mathrm{main}}$ while $\mathbf{en}(a_2, r^*) = T^* - 1 = \mathbf{req}(g_{\mathrm{dum}}, r^*)$, we have $\mathrm{succ}(C_2) = \{\{g_{\mathrm{dum}}\}\}$, which respects $\mathbf{b}$.
2. Every $G_1 \in \mathrm{succ}(C_1)$ contains some $g \in G_{\mathrm{main}}$ with $\mathbf{req}(g, r^*) \ge 2$, so $(T^* - 1) + 2 > T^* = \mathbf{en}(a_1, r^*)$ implies $g_{\mathrm{dum}} \notin G_1$.
3. Thus for any $G_1 \in \mathrm{succ}(C_1)$ and $G_2 = \{g_{\mathrm{dum}}\}$, $\mathbf{req}(G_1 \cup \{g_{\mathrm{dum}}\}, r^*) \ge 2 + (T^* - 1) > \mathbf{b}(r^*)$, so $\neg\mathrm{respects}(G_1 \cup G_2, \mathbf{b})$ always holds. Hence `CC` answers NO iff there exists $G_1 \in \mathrm{succ}(C_1)$ violating $\mathbf{b}$.
4. Since $\mathbf{req}(G_1, r) \le \mathbf{en}(a_1, r) = E(r) = \mathbf{b}(r)$ for every $r \neq r^*$, $G_1$ violates $\mathbf{b}$ iff $\mathbf{req}(G_1, r^*) > T^* - 1$, i.e., iff $\mathbf{req}(G_1, r^*) = T^*$. Because $\mathbf{req}(G_1, r^*) = \sum_{r \neq r^*} \mathbf{req}(G_1, r)$ and each summand satisfies $\mathbf{req}(G_1, r) \le E(r)$, equality $\mathbf{req}(G_1, r^*) = T^*$ holds **if and only if** $\mathbf{req}(G_1, r) = E(r)$ for **every** $r \in R \setminus \{r^*\}$.
5. Exact equality across all $r \in R \setminus \{r^*\}$ forces:
   - $|G_1 \cap \{g_v : v \in V_i\}| = 1$ (say $g_{v_i}$) for each $i \in [k]$ (via $r^{\mathrm{ver}}_i = 1$),
   - $|G_1 \cap \{g_e : e \in E_{i, j}\}| = 1$ (say $g_{e_{i, j}}$ with $e_{i, j} = \{u_{i,j}, w_{i,j}\}$) for each $1 \le i < j \le k$ (via $r^{\mathrm{edge}}_{i, j} = 1$), and
   - $\mathrm{id}(v_i) + (N - \mathrm{id}(u_{i,j})) = N$ and $(N - \mathrm{id}(v_i)) + \mathrm{id}(u_{i,j}) = N$, giving $\mathrm{id}(v_i) = \mathrm{id}(u_{i,j})$, i.e., $v_i = u_{i,j}$, and symmetrically $v_j = w_{i,j}$.
   Hence $\{v_1, \dots, v_k\}$ is a multicolored $k$-clique in $G$. Conversely, any multicolored $k$-clique yields $G_1 = \{g_{v_i}\} \cup \{g_{e_{i, j}}\} \in \mathrm{succ}(C_1)$ achieving $\mathbf{req}(G_1, r) = E(r)$ for all $r \in R$, making `CC` answer NO. $\blacksquare$

---

## 4. Proof of Theorem 3 (Unary Encoding: Membership in $\mathbf{co\text{-}XP} = \mathbf{XP}$)

Let $W := \max_{r \in R} \max(\mathbf{b}(r), \mathbf{en}(C_1, r), \mathbf{en}(C_2, r))$ (taking $W := 0$ if $R = \emptyset$), which is bounded polynomially in the input length $|x|$ when numerical inputs are given in unary. Using dynamic programming over goals $g_1, \dots, g_{|G|}$:
1. **Cases (1)–(2):** For each $s \in \{1, 2\}$, starting from $\{(\bot, \emptyset, \mathbf{0}, \bot)\}$, maintain the set of reachable tuples $(\mathrm{ne}_s, S_s, \ell_s, \mathrm{over}_s)$ where $\mathrm{ne}_s \in \{\bot, \top\}$ records non-emptiness, $S_s \subseteq C_s$ records satisfied agents ($2^{|C_s|} \le 2^{|Ag|}$ subsets), $\ell_s \in \prod_{r \in R} \{0, \dots, \mathbf{en}(C_s, r)\}$ records resource consumption ($\le (W+1)^{|R|}$ vectors), and $\mathrm{over}_s \in \{\bot, \top\}$ records whether $\mathbf{req}(G_s, r) > \mathbf{b}(r)$ for some $r \in R$. Processing each goal $g \in G$ updates $\le 2 \cdot 2^{|Ag|} (W+1)^{|R|}$ states in $O((|Ag| + |R| + 1)\log(W+2))$ time per state (or $O(|Ag| + |R| + 1)$ word operations), deciding whether $\mathrm{succ}(C_s) \neq \emptyset$ and whether $\exists G_s \in \mathrm{succ}(C_s)$ with $\neg\mathrm{respects}(G_s, \mathbf{b})$ in $O(|G| \cdot (|Ag| + |R| + 1) \cdot 2^{|Ag|} (W+1)^{|R|} \log(W+2))$ time. If either $\mathrm{succ}(C_1) = \emptyset$ or $\mathrm{succ}(C_2) = \emptyset$, immediately return **YES**; if both are non-empty and either has a reachable tuple with $\mathrm{ne}_s = \top$, $S_s = C_s$, and $\mathrm{over}_s = \top$, immediately return **NO**.
2. **Case (3):** Starting from the unique initial state $(\bot, \bot, \emptyset, \emptyset, \mathbf{0}, \mathbf{0}, \mathbf{0})$, maintain the set of reachable tuples $(\mathrm{ne}_1, \mathrm{ne}_2, S_1, S_2, \ell_1, \ell_2, \ell_\cup)$ where $\mathrm{ne}_1, \mathrm{ne}_2 \in \{\bot, \top\}$, $S_1 \subseteq C_1$, $S_2 \subseteq C_2$, $\ell_1(r) \le \min(\mathbf{en}(C_1, r), \mathbf{b}(r))$, $\ell_2(r) \le \min(\mathbf{en}(C_2, r), \mathbf{b}(r))$, and $\ell_\cup(r) \le \mathbf{b}(r)$ for all $r \in R$. (Capping $\ell_s(r) \le \mathbf{b}(r)$ is lossless in Case (3) because $\mathbf{req} \ge 0$ implies $\mathbf{req}(G_s, r) \le \mathbf{req}(G_1 \cup G_2, r) \le \mathbf{b}(r)$.) For each goal $g \in G$, transition from each reachable state by skipping $g$ or placing $g$ into $G_1 \setminus G_2$, $G_2 \setminus G_1$, or $G_1 \cap G_2$ (updating $\mathrm{ne}_1, \mathrm{ne}_2$, $S_1, S_2$, and $\ell_1, \ell_2, \ell_\cup$ additively whenever the resulting load vectors remain within bounds). After all $|G|$ goals are processed, return **NO** iff some reachable state satisfies $\mathrm{ne}_1 = \mathrm{ne}_2 = \top$, $S_1 = C_1$, and $S_2 = C_2$; otherwise return **YES**. The total state space has size at most $4 \cdot 4^{|Ag|} \cdot (W+1)^{3|R|}$, and each of the $|G|$ steps inspects at most $4$ transitions per state at $O((|Ag| + |R| + 1)\log(W+2))$ bit-cost per transition (via standard indexing/hashing or direct $(W+1)^{3|R|}$ array table lookup), yielding total runtime $O(|G| \cdot (|Ag| + |R| + 1) \cdot 4^{|Ag|} \cdot (W+1)^{3|R|} \log(W+2)) = |x|^{O(|Ag|+|R|)}$, placing unary `CC` in $\mathbf{co\text{-}XP} = \mathbf{XP}$. $\blacksquare$
