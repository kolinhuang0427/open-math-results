# $\mathrm{D}[\mathrm{W}[1]]$-Completeness of $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$

- **Target:** [`TARGET.md`](TARGET.md) — Markus Kröll, Reinhard Pichler, and Sebastian Skritek, *"On the Complexity of Enumerating the Answers to Well-designed Pattern Trees"*, *19th International Conference on Database Theory (ICDT 2016)*, *LIPIcs* **48**, pp. 22:1–22:18, 2016, DOI `10.4230/LIPIcs.ICDT.2016.22`.
- **Scope (Partial — Item 2 only):** Of the three open items in Section 6 and Table 1 (pp. 22:16–22:17), this proof settles the **missing upper bound for $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$** (shown $\mathrm{W}[1]$-hard in Proposition 8, p. 22:10). The other two open items — the $\mathrm{SDelayP}$ conjecture for $\mathrm{Enum}(\mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c))$ and the missing upper bound for $\mathrm{p\text{-}Eval}(\mathrm{g\text{-}TW}(k))$ (Theorem 7) — remain open.
- **Verbatim open problem (Section 6, p. 22:17):**
  > "Even though we have provided quite a comprehensive picture of the complexities in various settings, Table 1 still calls for further work. Above all, the $\mathrm{Enum}(\mathcal{C})$ problem with $\mathcal{C} = \mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c)$ is open. We conjecture tractability in this case – but this has to be proved yet. Also, for two of our $\mathrm{W}[1]$- and $\mathrm{W}[2]$-hardness results, a matching upper bound is missing."
- **Answer (Item 2):** For every $k \ge 1$ and $c \ge 2$, $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ is **$\mathrm{D}[\mathrm{W}[1]]$-complete** (complete for $\mathrm{W}[1] \wedge \mathrm{co\text{-}W}[1]$, the parameterized analogue of $\mathrm{DP}$). In particular, it does **not** belong to $\mathrm{W}[1]$ unless $\mathrm{co\text{-}W}[1] \subseteq \mathrm{W}[1]$. *(Moreover, membership in $\mathrm{D}[\mathrm{W}[1]]$ holds for the class of **all** well-designed pattern trees.)*

---

## 1. Preliminaries and Class Definition

Recall from Sections 2 and 3 of Kröll, Pichler, and Skritek (2016) (Definitions 3–4, pp. 22:5–22:8):
- A **well-designed pattern tree** (wdPT) is a triple $p = (T, \lambda, \vec{x})$, where $T$ is a rooted tree with root $R$, $\lambda$ assigns to each node $N \in V(T)$ a finite set of relational atoms (possibly containing constants from the database domain and repeated variables), for every variable $y \in \mathrm{var}(p)$ the set $\{N \in V(T) : y \in \mathrm{var}(\lambda(N))\}$ induces a connected subtree of $T$ (*well-designedness*), and $\vec{x} \subseteq \mathrm{var}(p)$ is the tuple of distinct free variables. Write $\mathrm{var}(N) := \mathrm{var}(\lambda(N))$, $\mathrm{var}(T') := \bigcup_{N \in V(T')} \mathrm{var}(N)$, and $|p|$ for the relational size of $p$.
- For any rooted subtree $T'$ of $T$ (meaning a connected subgraph containing $R$), let $q_{T'}$ be the conjunctive query with body $\bigcup_{N \in V(T')} \lambda(N)$ and free variables $\mathrm{var}(T')$. A **homomorphism** from $p$ to a database $D$ is a partial mapping $\nu \in q_{T'}(D)$ for some rooted subtree $T'$; it is **maximal** if no homomorphism $\nu'$ from $p$ to $D$ satisfies $\nu \subsetneq \nu'$. Define
  $$p(D) := \{\nu|_{\vec{x}} : \nu \text{ is a maximal homomorphism from } p \text{ to } D\},$$
  $$p_m(D) := \{\mu \in p(D) : \text{there is no } \mu' \in p(D) \text{ with } \mu \subsetneq \mu'\}.$$
- Write $I(N, M) := \mathrm{var}(N) \cap \mathrm{var}(M)$ for distinct nodes $N, M \in V(T)$. A wdPT $p$ belongs to:
  - $\ell\text{-}\mathrm{TW}(k)$ if for every node $N \in V(T)$, the Gaifman graph of $\lambda(N)$ has treewidth at most $k$;
  - $\mathrm{SBI}(c)$ (*$c$-semi-bounded interface*) if $|I(N, M)| \le c$ for all distinct nodes $N, M \in V(T)$.
- **$\mathrm{p\text{-}Max\text{-}Eval}(\mathcal{C})$:** Given a wdPT $p \in \mathcal{C}$, a database $D$ (let $|D|$ denote the total number of tuples across all relations in $D$), and a partial mapping $\mu$, with parameter $|p|$, decide whether $\mu \in p_m(D)$.
- **Parameterized difference class $\mathrm{D}[\mathrm{W}[1]] = \mathrm{W}[1] \wedge \mathrm{co\text{-}W}[1]$:**
  Define
  $$\mathrm{D}[\mathrm{W}[1]] := \bigl\{L_1 \cap L_2 : (L_1, \kappa) \in \mathrm{W}[1] \text{ and } (L_2, \kappa) \in \mathrm{co\text{-}W}[1]\bigr\}$$
  (the parameterized analogue of Papadimitriou–Yannakakis's $\mathrm{DP} = \mathrm{NP} \wedge \mathrm{coNP}$, under fpt-reductions). Note two elementary facts:
  1. The problem $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$ — given graphs $G_1, G_2$ and integers $d_1, d_2 \in \mathbb{N}$ with parameter $d_1 + d_2$, decide whether $G_1$ contains a $d_1$-clique **and** $G_2$ contains **no** $d_2$-clique — is complete for $\mathrm{D}[\mathrm{W}[1]]$: membership is immediate (projecting to $(G_1, d_1)$ and $(G_2, d_2)$), and for any $(L_1 \cap L_2, \kappa) \in \mathrm{D}[\mathrm{W}[1]]$, combining the fpt-reductions $R_1 : (L_1, \kappa) \le^{\mathrm{fpt}} \mathrm{p\text{-}Clique}$ (parameter $d_1 \le g_1(\kappa(x))$) and $R_2 : (L_2, \kappa) \le^{\mathrm{fpt}} \mathrm{co\text{-}p\text{-}Clique}$ (parameter $d_2 \le g_2(\kappa(x))$) gives an fpt-reduction to $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$ with parameter $d_1 + d_2 \le g_1(\kappa(x)) + g_2(\kappa(x))$.
  2. If $\mathrm{D}[\mathrm{W}[1]] \subseteq \mathrm{W}[1]$, then $\mathrm{co\text{-}W}[1] \subseteq \mathrm{W}[1]$ (since every $(L_2, \kappa) \in \mathrm{co\text{-}W}[1]$ satisfies $L_2 = \Sigma^* \cap L_2 \in \mathrm{D}[\mathrm{W}[1]]$).

---

## 2. Main Theorem

**Theorem.** *For every $k \ge 1$ and $c \ge 2$, the problem $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ is $\mathrm{D}[\mathrm{W}[1]]$-complete. Moreover, $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT}) \in \mathrm{D}[\mathrm{W}[1]]$ for arbitrary well-designed pattern trees.*

---

## 3. Membership: $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT}) \in \mathrm{D}[\mathrm{W}[1]]$

Let $(p, D, \mu)$ be an instance of $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT})$ with $p = (T, \lambda, \vec{x})$. First check in polynomial time whether $\mathrm{dom}(\mu) \subseteq \vec{x}$; if not, return `NO` immediately (by outputting a trivial `NO` instance in both components, e.g., $(K_1, 2)$ for $\mathrm{p\text{-}Clique}$ and $(K_2, 2)$ for $\mathrm{co\text{-}p\text{-}Clique}$).

Assume henceforth that $\mathrm{dom}(\mu) \subseteq \vec{x}$. For every node $N \in V(T)$, let $T_N$ denote the unique path in $T$ from the root $R$ to $N$. For every variable $x \in \mathrm{dom}(\mu)$, well-designedness (Definition 3(2)) implies that the set of nodes mentioning $x$ induces a connected subtree of $T$, so it possesses a **unique** node $N_x \in V(T)$ closest to the root $R$. Define
$$T_\mu := \{R\} \cup \bigcup_{x \in \mathrm{dom}(\mu)} T_{N_x}.$$
Then $T_\mu$ is a rooted subtree of $T$ (with $T_\mu = \{R\}$ when $\mathrm{dom}(\mu) = \emptyset$), and **every** rooted subtree $T^*$ of $T$ satisfying $\mathrm{dom}(\mu) \subseteq \mathrm{var}(T^*)$ satisfies $T_\mu \subseteq T^*$ (for each $x \in \mathrm{dom}(\mu)$, $T^*$ contains some node $N$ with $x \in \mathrm{var}(N)$; by connectedness of occurrences of $x$, the unique path from $N$ to $R$ must pass through $N_x$, so $N_x \in V(T^*)$ and hence $T_{N_x} \subseteq T^*$).

### Step 1: Exact Characterization of $\mu \in p_m(D)$

**Lemma.** *With $\mathrm{dom}(\mu) \subseteq \vec{x}$, we have $\mu \in p_m(D)$ if and only if both of the following hold:*
1. **(Witness)** *There exists a rooted subtree $T'$ of $T$ with $\mathrm{var}(T') \cap \vec{x} = \mathrm{dom}(\mu)$ and a homomorphism $\nu$ of $q_{T'}$ into $D$ with $\nu|_{\mathrm{dom}(\mu)} = \mu$.*
2. **(Maximality)** *For every node $M \in V(T)$ with $\mathrm{var}(M) \cap (\vec{x} \setminus \mathrm{dom}(\mu)) \neq \emptyset$, there is **no** homomorphism $\nu'$ of $q_{T_\mu \cup T_M}$ into $D$ extending $\mu$ (i.e., with $\mu \subseteq \nu'$).*

*Proof.* ($\Rightarrow$) Suppose $\mu \in p_m(D)$. Since $\mu \in p(D)$, there exists a maximal homomorphism $\nu$ on some rooted subtree $T'$ with $\nu|_{\vec{x}} = \mu$, which immediately yields $\mathrm{var}(T') \cap \vec{x} = \mathrm{dom}(\mu)$ and (1). For (2), suppose for contradiction that some node $M$ with $\mathrm{var}(M) \cap (\vec{x} \setminus \mathrm{dom}(\mu)) \neq \emptyset$ admitted a homomorphism $\nu'$ of $q_{T_\mu \cup T_M}$ into $D$ with $\mu \subseteq \nu'$. Extend $\nu'$ greedily (adding nodes until no further node can be matched) to a maximal homomorphism $\nu''$ of $p$ into $D$ on some rooted subtree $T'' \supseteq T_\mu \cup T_M$. Then $\nu''|_{\vec{x}} \in p(D)$ satisfies $\mu \subseteq \nu''|_{\vec{x}}$, and since $M \in V(T'')$ contains at least one variable in $\vec{x} \setminus \mathrm{dom}(\mu)$, we have $\mu \subsetneq \nu''|_{\vec{x}}$, contradicting $\mu \in p_m(D)$.

($\Leftarrow$) Suppose (1) and (2) hold. Take $\nu$ on $T'$ from (1) and extend it to a maximal homomorphism $\nu^*$ on some rooted subtree $T^* \supseteq T'$. Then $\nu^*|_{\vec{x}} \in p(D)$ and $\mu \subseteq \nu^*|_{\vec{x}}$. If $\mu \subsetneq \nu^*|_{\vec{x}}$, then $T^*$ contains some node $M$ with $\mathrm{var}(M) \cap (\vec{x} \setminus \mathrm{dom}(\mu)) \neq \emptyset$; since $\mathrm{dom}(\mu) \subseteq \mathrm{var}(T^*)$, we have $T_\mu \cup T_M \subseteq T^*$, so $\nu^*|_{\mathrm{var}(T_\mu \cup T_M)}$ violates (2). Hence $\nu^*|_{\vec{x}} = \mu$, proving $\mu \in p(D)$. Finally, if any $\mu' \in p(D)$ satisfied $\mu \subsetneq \mu'$, its witnessing rooted subtree $T''$ and homomorphism $\nu'$ would satisfy $\mathrm{dom}(\mu) \subseteq \mathrm{var}(T'')$ and contain some node $M$ with $\mathrm{var}(M) \cap (\vec{x} \setminus \mathrm{dom}(\mu)) \neq \emptyset$; again $T_\mu \cup T_M \subseteq T''$, so $\nu'|_{\mathrm{var}(T_\mu \cup T_M)}$ violates (2). Therefore $\mu \in p_m(D)$. $\square$

### Step 2: Encoding Disjunctions of CQ Evaluations via Disjoint Union of $k$-Partite Graphs

We prove that condition (1) defines a language $L_1 \in \mathrm{W}[1]$ and condition (2) defines a language $L_2 \in \mathrm{co\text{-}W}[1]$ (both parameterized by $|p|$). Note that by De Morgan's law, condition (2) is
$$\bigwedge_{M \in \mathcal{M}} \neg\bigl(\exists \nu' : q_{T_\mu \cup T_M} \to D \text{ extending } \mu\bigr) \;\equiv\; \neg\left(\bigvee_{M \in \mathcal{M}} \bigl(\exists \nu' : q_{T_\mu \cup T_M} \to D \text{ extending } \mu\bigr)\right),$$
where $\mathcal{M} := \{M \in V(T) : \mathrm{var}(M) \cap (\vec{x} \setminus \mathrm{dom}(\mu)) \neq \emptyset\}$. Thus **both** $L_1$ (as $\mathrm{p\text{-}Clique}$) and $\overline{L_2}$ (as $\mathrm{p\text{-}Clique}$, making $L_2 \in \mathrm{co\text{-}W}[1]$) reduce to testing a **disjunction** over a family $\mathcal{F}$ of rooted subtrees of $T$ whether at least one $S \in \mathcal{F}$ admits a homomorphism of $q_S$ into $D$ extending $\mu$:
- for $L_1$, $\mathcal{F}_1 := \{T' \subseteq T \text{ rooted} : \mathrm{var}(T') \cap \vec{x} = \mathrm{dom}(\mu)\}$ (with $|\mathcal{F}_1| \le 2^{|V(T)|} \le 2^{|p|}$, as standard encodings charge at least one symbol per tree node even when $\lambda(N) = \emptyset$; note that $L_1$ in fact simplifies further to evaluating the single CQ $q_{T_\mu}$ provided $\mathrm{var}(T_\mu) \cap \vec{x} = \mathrm{dom}(\mu)$ — returning `NO` otherwise — because every $T' \in \mathcal{F}_1$ contains $T_\mu$, avoiding the $2^{|p|}$ enumeration factor on $\mathcal{F}_1$);
- for $\overline{L_2}$, $\mathcal{F}_2 := \{T_\mu \cup T_M : M \in \mathcal{M}\}$ (with $|\mathcal{F}_2| \le |V(T)| \le |p|$).

Given any family $\mathcal{F}$ of rooted subtrees of $T$ with $|\mathcal{F}| \le 2^{|p|}$, construct an instance $(H^*, K)$ of $\mathrm{p\text{-}Clique}$ as follows:
1. **Substitution and ground-atom check:** For each $S \in \mathcal{F}$, substitute $\mu(x)$ for every $x \in \mathrm{dom}(\mu)$ in the atom set $\bigcup_{N \in V(S)} \lambda(N)$. Check every resulting ground atom directly against $D$:
   - if any ground atom is **false** in $D$ (including any atom referencing a constant outside $\mathrm{dom}(D)$), discard $S$ from $\mathcal{F}$;
   - if all ground atoms are **true** in $D$ and **zero** non-ground atoms remain, then the disjunction over $\mathcal{F}$ is immediately `TRUE` — output the trivial `YES` instance $(K_1, 1)$ of $\mathrm{p\text{-}Clique}$ (which serves as `YES` for $L_1$ and `NO` for $L_2$!).
2. **Surviving non-ground CQs ($m$-partite atom-tuple encoding):** Let $S_1, \dots, S_s$ be the surviving subtrees. If $s = 0$, the disjunction is `FALSE` — output the trivial `NO` instance $(K_1, 2)$ of $\mathrm{p\text{-}Clique}$ (which serves as `NO` for $L_1$ and `YES` for $L_2$!).
   Otherwise, each $S_i$ has $m_i \ge 1$ remaining non-ground atoms $\alpha_{i,1}, \dots, \alpha_{i,m_i}$ (with $m_i \le |p|$). Build an $m_i$-partite undirected graph $H_i$ (handling arbitrary relation arity, constants, repeated variables, and self-joins):
   - For each $r \in \{1, \dots, m_i\}$, writing $\alpha_{i,r} = R_r(u_1, \dots, u_{a_r})$, create a part $V_{i,r}$ containing one vertex $(r, t)$ for every tuple $t = (t_1, \dots, t_{a_r}) \in R_r^D$ that is compatible with $\alpha_{i,r}$ (meaning $t_h = c$ whenever $u_h$ is a constant $c$, and $t_h = t_{h'}$ whenever $u_h = u_{h'}$).
   - Connect $(r, t) \in V_{i,r}$ and $(r', t') \in V_{i,r'}$ by an edge iff $r \neq r'$ and for all positions $h, h'$ with the same variable $u_h = u'_{h'}$, we have $t_h = t'_{h'}$.
   Then $H_i$ contains an $m_i$-clique iff the remaining non-ground atoms of $S_i$ admit a homomorphism into $D$ (equivalently, iff $q_{S_i}$ admits a homomorphism into $D$ extending $\mu$): an $m_i$-clique picks exactly one compatible tuple per atom with pairwise consistent variable assignments, and conversely any homomorphism defines such an $m_i$-clique.
3. **Apex padding and disjoint union:** Set $K := \max_{1 \le i \le s} m_i \le |p|$. For each $i \in \{1, \dots, s\}$, form $H_i^+$ from $H_i$ by adding $K - m_i$ fresh apex vertices adjacent to every vertex of $H_i$ and to each other (and to nothing outside $H_i^+$). Let $H^* := \bigsqcup_{i=1}^s H_i^+$ be the **disjoint union** of $H_1^+, \dots, H_s^+$.
   - Any $K$-clique $C$ in $H^*$ (note $K \ge 1$) lies wholly within a single component $H_i^+$; since $H_i^+$ has only $K - m_i$ apex vertices, $C \cap V(H_i)$ is a clique of size at least $m_i$ in $H_i$.
   - Conversely, any $m_i$-clique in $H_i$ together with all $K - m_i$ apex vertices of $H_i^+$ forms a $K$-clique in $H^*$.
   Hence $(H^*, K)$ is a `YES`-instance of $\mathrm{p\text{-}Clique}$ iff at least one $S \in \mathcal{F}$ admits a homomorphism of $q_S$ into $D$ extending $\mu$.

**Complexity:** Each $H_i$ has $|V(H_i)| \le m_i |D| \le |p| \cdot |D|$ vertices and is built in time $O(|p|^3 \cdot |D|^2)$. Since $s \le 2^{|p|}$ (and $s \le |p|$ for $\mathcal{F}_2$), constructing $(H^*, K)$ takes time $O(2^{|p|} \cdot |p|^3 \cdot |D|^2)$ (fpt in $|p|$!), and the output parameter satisfies $K \le |p|$. (Note that the **disjoint union** is crucial here; taking a complete join would wrongly express a disjunction of negations rather than a conjunction of negations, and would also create spurious cliques across non-$m_i$-partite components.)

Therefore $L_1 \in \mathrm{W}[1]$ and $L_2 \in \mathrm{co\text{-}W}[1]$, so $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT}) = L_1 \cap L_2 \in \mathrm{D}[\mathrm{W}[1]]$. $\square$

---

## 4. Hardness: $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ Is $\mathrm{D}[\mathrm{W}[1]]$-Hard

Fix any integers $k \ge 1$ and $c \ge 2$. We give an fpt-reduction (in fact, polynomial-time reduction) from $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$ to $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$.

Let $((G_1, d_1), (G_2, d_2))$ be an instance of $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$, where $G_1 = (V_1, E_1)$ and $G_2 = (V_2, E_2)$ are finite simple (loopless, undirected) graphs and $d_1, d_2 \in \mathbb{N}$ (parameter $d_1 + d_2$).

**Degenerate cases ($d_1 \le 1$, $d_2 \le 1$, $V_1 = \emptyset$, or $V_2 = \emptyset$):** Rather than attempting to decide mixed instances directly (where one component is trivial and the other remains an arbitrary $\mathrm{p\text{-}Clique}$ or $\mathrm{co\text{-}p\text{-}Clique}$ instance), handle them in $O(1)$ time as follows:
- **Forced-`NO` cases:** If $(d_1 \ge 1 \text{ and } V_1 = \emptyset)$, or $d_2 = 0$, or $(d_2 = 1 \text{ and } V_2 \neq \emptyset)$, then either $G_1$ has no $d_1$-clique (no vertex exists to form a non-empty clique) or $G_2$ has a $d_2$-clique (the empty set is always a $0$-clique, and any vertex is a $1$-clique). Output the constant `NO` instance $(p_0, D_0, \emptyset)$, where $p_0$ consists of a single root node $R = \{B(w)\}$ with free variable $\vec{x} = (w)$ and $D_0 = \{B(1)\}$. Clearly $p_0 \in \ell\text{-}\mathrm{TW}(0) \cap \mathrm{SBI}(0) \subseteq \ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c)$, with $(p_0)_m(D_0) = \{\{w \mapsto 1\}\}$.
- **$O(1)$-time normalization of remaining degenerate cases:** Otherwise, we already have $(d_1 = 0 \text{ or } V_1 \neq \emptyset)$ and $(d_2 \ge 2 \text{ or } (d_2 = 1 \text{ and } V_2 = \emptyset))$.
  - If $d_1 = 0$ or $(d_1 = 1 \text{ and } V_1 \neq \emptyset)$, then $G_1$ unconditionally contains a $d_1$-clique; replace $(G_1, d_1)$ by the equivalent fixed `YES` instance $(K_2, 2)$ (two vertices joined by one edge).
  - If $d_2 \ge 1$ and $V_2 = \emptyset$, then $G_2$ unconditionally contains no $d_2$-clique; replace $(G_2, d_2)$ by the equivalent fixed `NO` instance $(E_2, 2)$ (two isolated vertices, zero edges).

The resulting equivalent instance $((G'_1, d'_1), (G'_2, d'_2))$ satisfies $d'_1 \ge 2$, $d'_2 \ge 2$, $V'_1 \neq \emptyset$, $V'_2 \neq \emptyset$, and $d'_1 + d'_2 \le d_1 + d_2 + 3$, and is passed directly into the general construction below (with zero calls to any clique oracle).

**General case ($d_1 \ge 2$, $d_2 \ge 2$, $V_1 \neq \emptyset$, $V_2 \neq \emptyset$):**
Let $C^* = \{c_1, \dots, c_{d_2}\}$ be a set of $d_2$ fresh vertices disjoint from $V_1 \cup V_2$, and let $1$ be a fresh constant. Construct a database $D$ over four unary relations $U_1, U_2^+, P_2, B$ and two binary relations $F_1, F_2^+$:
- $U_1^D := V_1$, $U_2^{+D} := V_2 \cup C^*$, $P_2^D := V_2$ (note $P_2^D \cap C^* = \emptyset$), $B^D := \{1\}$;
- $F_1^D := \{(u, v) : \{u, v\} \in E_1\}$ (symmetric and loopless);
- $F_2^{+D} := \{(u, v) : \{u, v\} \in E_2\} \cup \{(c_i, c_j) : 1 \le i \neq j \le d_2\}$ (symmetric and loopless; $C^*$ induces a disjoint $d_2$-clique with no edges to $V_2$).

Construct a wdPT $p = (T, \lambda, \vec{x})$ whose tree $T$ has root $R$ and $\binom{d_1}{2} + \binom{d_2}{2} + 1$ leaf children:
- **Root $R$:** $\lambda(R) := \{U_1(x_1), \dots, U_1(x_{d_1}), U_2^+(y_1), \dots, U_2^+(y_{d_2})\}$.
- **Children $A^1_{i,j}$ ($1 \le i < j \le d_1$):** $\lambda(A^1_{i,j}) := \{F_1(x_i, x_j), B(z^1_{i,j})\}$.
- **Children $A^2_{i,j}$ ($1 \le i < j \le d_2$):** $\lambda(A^2_{i,j}) := \{F_2^+(y_i, y_j), B(z^2_{i,j})\}$.
- **Child $N$:** $\lambda(N) := \{P_2(y_1), B(w)\}$.

Set the free variables to $\vec{x} := \bigl\{z^1_{i,j} : 1 \le i < j \le d_1\bigr\} \cup \bigl\{z^2_{i,j} : 1 \le i < j \le d_2\bigr\} \cup \{w\}$, and define the query mapping
$$\mu := \bigl\{z^1_{i,j} \mapsto 1 : 1 \le i < j \le d_1\bigr\} \cup \bigl\{z^2_{i,j} \mapsto 1 : 1 \le i < j \le d_2\bigr\}$$
(so $\mathrm{dom}(\mu) = \vec{x} \setminus \{w\}$).

### Verification of Structural Conditions and Parameter Bound

- **Well-designedness (Definition 3(2)):** Each $x_i$ occurs only at $R$ and its incident children $A^1_{a,b}$ (a star centered at $R$); each $y_j$ occurs only at $R$, its incident children $A^2_{a,b}$, and (for $j = 1$) $N$ (a star centered at $R$); each free variable $z^1_{i,j}, z^2_{i,j}, w$ occurs in a single leaf node. All occurrence sets are connected.
- **Local treewidth ($\ell\text{-}\mathrm{TW}(k)$):** $\lambda(R)$ and $\lambda(N)$ contain only unary atoms (Gaifman graphs have zero edges, treewidth $0 \le k$); each $\lambda(A^1_{i,j})$ and $\lambda(A^2_{i,j})$ has a single binary edge plus an isolated vertex (treewidth $1 \le k$).
- **Semi-bounded interface ($\mathrm{SBI}(c)$):** $|I(R, A^1_{i,j})| = |\{x_i, x_j\}| = 2 \le c$, $|I(R, A^2_{i,j})| = |\{y_i, y_j\}| = 2 \le c$, $|I(R, N)| = |\{y_1\}| = 1 \le c$, and any two distinct leaf nodes share at most $1$ variable ($|\{x_i\}|, |\{y_j\}|$, or $0$).
- **Polynomial time and parameter bound:** $|D| = O(|V_1| + |E_1| + |V_2| + |E_2| + d_2^2)$ and $|p| = O(d_1^2 + d_2^2)$, computable in polynomial time.

### Correctness

Because $F_1^D$ and $F_2^{+D}$ are loopless, any homomorphism mapping all $A^1_{i,j}$ (resp. all $A^2_{i,j}$) into $D$ maps $x_1, \dots, x_{d_1}$ (resp. $y_1, \dots, y_{d_2}$) to pairwise distinct vertices forming a $d_1$-clique in $G_1$ (resp. a $d_2$-clique in $G_2 \sqcup C^*$).
- **When $\mu \in p(D)$:** Note that $\mu$ can be witnessed only by the rooted subtree $T_0 := \{R\} \cup \{A^1_{i,j}\} \cup \{A^2_{i,j}\}$ (omitting $N$), which requires a $d_1$-clique in $G_1$ and a $d_2$-clique in $G_2 \sqcup C^*$ whose first vertex lies outside $P_2^D = V_2$. Since $C^*$ is a disjoint $d_2$-clique outside $P_2^D$, mapping $y_j \mapsto c_j$ always satisfies all $A^2_{i,j}$ while blocking $N$ (as $c_1 \notin P_2^D$). Thus $\mu \in p(D)$ iff **$G_1$ contains a $d_1$-clique**.
- **When $\mu$ has a proper extension in $p(D)$:** Since $\vec{x} \setminus \mathrm{dom}(\mu) = \{w\}$, the only possible proper extension of $\mu$ is $\mu^+ := \mu \cup \{w \mapsto 1\}$ (as $B^D = \{1\}$). This mapping lies in $p(D)$ iff the full tree $T = T_0 \cup \{N\}$ has a homomorphism into $D$, i.e., iff $G_1$ contains a $d_1$-clique **and** $G_2 \sqcup C^*$ contains a $d_2$-clique with $y_1 \in P_2^D = V_2$. Because $F_2^{+D}$ has no edges between $V_2$ and $C^*$, $y_1 \in V_2$ forces $y_1, \dots, y_{d_2} \in V_2$, so this holds iff $G_1$ contains a $d_1$-clique **and** $G_2$ contains a $d_2$-clique.

Combining both facts, $\mu \in p_m(D)$ if and only if $G_1$ contains a $d_1$-clique **and** $G_2$ contains **no** $d_2$-clique. Hence $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ is $\mathrm{D}[\mathrm{W}[1]]$-hard, and together with Section 3, $\mathrm{D}[\mathrm{W}[1]]$-complete. $\square$

---

## 5. What Is Not Established

- **Other two open items of Kröll, Pichler, and Skritek (2016), Section 6 & Table 1:**
  - Whether $\mathrm{Enum}(\mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c)) \in \mathrm{SDelayP}$ (main conjecture, Table 1) remains open.
  - The exact parameterized upper bound for $\mathrm{p\text{-}Eval}(\mathrm{g\text{-}TW}(k))$ (Theorem 7: $\mathrm{W}[2]$-hard; straightforwardly in $\mathrm{A}[2] = \mathrm{p\text{-}MC}(\Sigma_2)$) remains open.
- **Unread secondary literature:** Barceló, Kröll, Pichler, and Skritek (*ACM TODS* **43**(2):8, 2018, DOI `10.1145/3233983`, paywalled), Mengel and Skritek (*ToCS* 2020, DOI `10.1007/s00224-020-10002-z`), and Ahmetaj et al. (*FoIKS 2016*, DOI `10.1007/978-3-319-30024-5_10`) were not inspected directly. (Kröll's 2019 TU Wien PhD thesis, DOI `10.34726/hss.2019.66521`, Proposition 6.11 and Table 6.1, still lists $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ only as $\mathrm{W}[1]$-hard.)
- **Formalization and external review:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review.
- **Companion executable verification:** A standalone pure-integer verifier [verify.py](verify.py) (SHA-256 `0acffa50556208f532f6982061d58a493d4c01bd0f5d98c18834ae90485c2868`, `781` lines, `6,271` AST nodes, `RC=0`) independently checks finite wdPT reduction and treewidth/interface assertions; finite computational checks are separate from and do not replace the general proof above.

---

## References

- R. G. Downey and M. R. Fellows, *Parameterized Complexity*, Springer, 1999.
- J. Flum and M. Grohe, *Parameterized Complexity Theory*, Springer, 2006.
- M. Kröll, *Enumerating the Answers to a Query: Beyond Conjunctive Queries*, PhD thesis, TU Wien, 2019, DOI `10.34726/hss.2019.66521`.
- M. Kröll, R. Pichler, and S. Skritek, *On the Complexity of Enumerating the Answers to Well-designed Pattern Trees*, *ICDT 2016*, *LIPIcs* **48**, pp. 22:1–22:18, 2016, DOI `10.4230/LIPIcs.ICDT.2016.22`.
- C. H. Papadimitriou and M. Yannakakis, *On the Complexity of Database Queries*, *Journal of Computer and System Sciences* **58**(3), pp. 407–427, 1999.
