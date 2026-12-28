# Proof: $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ for Unions of Anchored Path, Conjunctive-Path, and Twig Queries

**Target:** `staworko-1106.3725-union-apath-prop12`  
**Primary source:** Sławomir Staworko and Piotr Wieczorek, *Learning XML Twig Queries* / *Learning Twig and Path Queries*, `arXiv:1106.3725v3` (ICDT 2012, pp. 140–154, `doi:10.1145/2274576.2274592`), `main.tex` L445–467, L599–770, L865–1160, L1480–1490, L2442–2446.

This document resolves $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ for finite unions across **all five** learnable query classes of `arXiv:1106.3725v3` §3 — namely $\APath_0$, $\APath_1$, $\CPath_0$, $\PTwig_0$, and $\PTwig_1$ (as well as all Boolean anchored twig queries $\ATwig_0 \supseteq \PTwig_0$) — and establishes a sharp dichotomy between unbounded unions and bounded-$k$ unions, plus boundary counterexamples dropping anchoredness or infiniteness of $\Sigma$.

*(Note on `LIPIcs.ICDT.2015.144`: Staworko & Wieczorek, *Characterizing XML Twig Queries with Examples*, ICDT 2015, pp. 144–160, §3.1 Theorem 3.3 pp. 149–150, prove that unbounded unions of twig queries are not finitely characterizable by positive and negative examples by taking an unsaturated query $Q$, picking a deep negative example $t \in (\Tree \setminus \mathcal{L}(Q)) \setminus S^-$, and forming the **superset** $Q' := Q \cup \{t\} \supsetneq Q$. Because $Q \subseteq Q'$ holds for $Q' = Q \cup \{t\}$, Theorem 3.3 does not imply failure of $(\mathrm{Prop2})$, which asks to block queries $Q'$ with $Q \not\subseteq Q'$ using positive examples alone; our Theorem 1(1b) instead builds a **subset** $Q' \subseteq q$ with $S \subseteq \mathcal{L}_i(Q')$ and $q \not\subseteq Q'$.)*

---

## 1. Definitions (`arXiv:1106.3725v3`, `main.tex` L445–467, L599–770, L865–1160)

Let $\Sigma$ be an infinite totally ordered alphabet and $\wc \notin \Sigma$ the wildcard symbol. For $x, y \in \Sigma \cup \{\wc\}$, say $x$ *matches* $y$ if $y \neq \wc \implies x = y$. For any tree or query $t$, its *size* is $|N_t|$; for any node $x \in N_t$, let $\mathrm{depth}(x)$ denote the number of edges on the unique downward path from $\root_t$ to $x$, and let $\mathrm{height}(t) := \max_{x \in N_t} \mathrm{depth}(x)$ (so a single-node tree has height $0$, and a tree $t$ with a proper descendant has $\mathrm{height}(t) \ge 1$). Write $\mathrm{labels}(q) := \{\lab_q(x) : x \in N_q\} \cap \Sigma$.

### 1.1. Trees, twig queries, and embeddings
- For $i = 0$, $\Tree_0$ is the set of finite unranked $\Sigma$-labeled rooted trees $t = (N_t, \root_t, \lab_t, \child_t)$. For $i = 1$, $\Tree_1$ is the set of finite decorated trees $(t, \sel_t)$ with a distinguished non-root selecting node $\sel_t \in N_t \setminus \{\root_t\}$ (`main.tex` L622).
- $\Twig_0$ is the set of Boolean twig queries $q = (N_q, \root_q, \lab_q, \child_q, \desc_q)$ with finite nonempty rooted tree structure ($N_q \neq \emptyset$, $\child_q \cap \desc_q = \emptyset$, child edges $/$ and proper-descendant edges $\dblslash$) and $\lab_q : N_q \to \Sigma \cup \{\wc\}$. $\Twig_1$ is the set of unary twig queries $(q, \sel_q)$ with $q \in \Twig_0$ and $\sel_q \in N_q \setminus \{\root_q\}$.
- $\Path_i \subseteq \Twig_i$ ($i \in \{0, 1\}$) is the subclass of queries in which every node has at most one child; for $i = 1$, $\sel_q$ is always the unique leaf (so $|N_q| \ge 2$).
- For $i \in \{0, 1\}$ and $p, q \in \Twig_i$, an *embedding* $\lambda : p \hookrightarrow q$ (written $q \preccurlyeq p$) is a function $\lambda : N_p \to N_q$ (not required to be injective) such that:
  1. $\lambda(\root_p) = \root_q$;
  2. for every $(x, y) \in \child_p$, $(\lambda(x), \lambda(y)) \in \child_q$;
  3. ($3'$) for every $(x, y) \in \desc_p$, $(\lambda(x), \lambda(y)) \in (\child_q \cup \desc_q)^+$;
  4. for every $x \in N_p$, $\lab_q(\lambda(x))$ matches $\lab_p(x)$;
  5. if $i = 1$, then $\lambda(\sel_p) = \sel_q$.

  Viewing $t \in \Tree_i$ as a twig query with $\desc_t = \emptyset$ and $\lab_t(N_t) \subseteq \Sigma$, condition ($3'$) specializes to condition 3: $(\lambda(x), \lambda(y)) \in (\child_t)^+$. The language of $q \in \Twig_i$ is $\mathcal{L}_i(q) := \{t \in \Tree_i : q \hookrightarrow t\}$.

### 1.2. The five learnable anchored query classes of `1106.3725v3` §3
1. **Anchored path queries $\APath_1$ and $\APath_0$ (`main.tex` L956–969, L1009–1016):**
   - $q \in \Path_1$ lies in $\APath_1$ iff no $\dblslash$-edge is incident to a $\wc$-node unless that node is $\root_q$ or the leaf $\sel_q$.
   - $q \in \Path_0$ lies in $\APath_0$ iff no $\dblslash$-edge is incident to a $\wc$-node unless that node is $\root_q$ or the leaf, **and** if the leaf is labeled $\wc$ (and differs from $\root_q$), then its incoming edge is $\dblslash$ (`main.tex` L963 vacuously permits the 1-node Boolean query $q = \wc$, which has no edges).

   Equivalently, every $q \in \APath_i$ decomposes uniquely into maximal $/$-connected *blocks* $q = B_0 \dblslash B_1 \dblslash \cdots \dblslash B_d$ ($d \ge 0$), where each block has the form $\sigma_0 / \cdots / \sigma_r$ ($r \ge 0$):
   - for $1 \le j \le d - 1$, $\sigma_0, \sigma_r \in \Sigma$ and $\sigma_1, \dots, \sigma_{r-1} \in \Sigma \cup \{\wc\}$;
   - when $d \ge 1$, $B_0$ either has $\sigma_0 \in \Sigma \cup \{\wc\}, \sigma_r \in \Sigma$ ($r \ge 0$) or is a single $\wc$-node, while $B_d$ either has $\sigma_0, \sigma_r \in \Sigma$ (or $\sigma_r \in \Sigma \cup \{\wc\}$ when $i = 1$) or is a single $\wc$-node;
   - when $d = 0$, the single block $B_0 = B_d$ has $r \ge 0$ with $\sigma_0 \in \Sigma \cup \{\wc\}$ and $\sigma_r \in \Sigma$ when $i = 0$ (or is the 1-node query $\wc$ with $r = 0$), and has $r \ge 1$ with **both** $\sigma_0$ and $\sigma_r$ allowed to be $\wc$ when $i = 1$ (e.g., $\wc / \wc \in \APath_1$).
   In every case, no strictly interior node of $q$ is a $\wc$-node incident to $\dblslash$, and no non-root leaf of $q \in \APath_0$ is a $\wc$-node with an incoming $/$-edge.

2. **Boolean anchored twig queries $\ATwig_0$, $\PTwig_0$, and $\CPath_0$ (`main.tex` L1079–1125, L1482–1488):**
   - For $q \in \Twig_0$, let $\Paths(q) \subseteq \Path_0$ be the set of root-to-leaf path queries of $q$. Define $\ATwig_0 := \{q \in \Twig_0 : \Paths(q) \subseteq \APath_0\}$.
   - $\PTwig_0 \subseteq \ATwig_0$ is the class of *Boolean path-subsumption-free twig queries*: those $q \in \ATwig_0$ for which $\Paths(q)$ is *reduced* (no two distinct $p_1, p_2 \in \Paths(q)$ satisfy $p_1 \subseteq p_2$).
   - $\CPath_0$ is the class of nonempty *reduced, head-consistent* finite conjunctions (sets) $P \subseteq \APath_0$ (all $p \in P$ share the same root label in $\Sigma \cup \{\wc\}$; $P$ is nonempty as required to represent it as a rooted twig query $q_P \in \Twig_0$ by gluing the roots of all $p \in P$ together, `main.tex` L1085–1087, L1486–1488; the universal query $\Tree_0$ is expressed by $\{\wc\}$). We observe that identifying $P$ with $q_P$ gives $\CPath_0 \subseteq \PTwig_0$: if $|P| = 1$ then $\Paths(q_P) = P$; if $|P| \ge 2$ then no $p \in P$ is a 1-node query (else by head-consistency it would embed into and hence contain every other $p' \in P$, contradicting reducedness), so $\root_{q_P}$ is not a leaf and again $\Paths(q_P) = P$. Moreover, for $P_1, P_2 \in \CPath_0$, a twig embedding $\lambda : q_{P_1} \hookrightarrow q_{P_2}$ exists iff $\forall p_1 \in P_1\; \exists p_2 \in P_2\; (p_1 \hookrightarrow p_2)$ (every root-glued embedding maps root to root, and distinct branches of $q_{P_1}$ share only the root), and $|N_{q_P}| = 1 + \sum_{p \in P} (|N_p| - 1) \le \sum_{p \in P} |N_p|$.
   - Thus we have the chain of inclusions $\APath_0 \subseteq \CPath_0 \subseteq \PTwig_0 \subseteq \ATwig_0$.

3. **Unary path-subsumption-free twig queries $\PTwig_1$ (`main.tex` L1128–1136):**
   - For $q \in \Twig_1$, let $\pi_{\mathrm{sel}}(q) \in \Path_1$ be the unary path query from $\root_q$ to $\sel_q$ (the *selecting path*). For every non-selecting leaf $\ell$ of $q$, let $w_\ell$ be the unique node on $\pi_{\mathrm{sel}}(q)$ closest to $\ell$ (the lowest common ancestor of $\ell$ and $\sel_q$; note $w_\ell \neq \ell$ since no node of $\pi_{\mathrm{sel}}(q)$ is a non-selecting leaf), and let $\pi_\ell \in \Path_0$ be the Boolean path query on the downward path from $w_\ell$ to $\ell$ (note $|N_{\pi_\ell}| \ge 2$, and $w_\ell = \sel_q$ is permitted).
   - $q \in \PTwig_1$ iff $\pi_{\mathrm{sel}}(q) \in \APath_1$ and $\pi_\ell \in \APath_0$ for every non-selecting leaf $\ell$ of $q$. Clearly $\APath_1 \subseteq \PTwig_1$ (and our results also hold for any subclass $\mathcal{Q}$ with $\APath_1 \subseteq \mathcal{Q} \subseteq \PTwig_1$, e.g., if reducedness is additionally required on filter paths).

### 1.3. Unions, $(\mathrm{Prop1})$, and $(\mathrm{Prop2})$
For any query class $\mathcal{Q} \subseteq \Twig_i$ ($i \in \{0, 1\}$), let $\bigcup \mathcal{Q}$ denote the class of all finite nonempty unions $Q = \bigcup_{r=1}^m q_r$ ($m \ge 1$, $q_r \in \mathcal{Q}$), and for fixed $k \ge 1$, let $\bigcup^{\le k} \mathcal{Q}$ denote the subclass with $1 \le m \le k$. Define $\mathcal{L}_i(Q) := \bigcup_{r=1}^m \mathcal{L}_i(q_r)$ and $|Q| := \sum_{r=1}^m |N_{q_r}|$.

Define union containment and union subsumption (for $Q = \bigcup_{r=1}^m q_r$ and $Q' = \bigcup_{s=1}^{k'} q'_s$) by
$$Q \subseteq Q' \iff \mathcal{L}_i(Q) \subseteq \mathcal{L}_i(Q'), \qquad Q \preccurlyeq Q' \iff \forall r \in [m]\; \exists s \in [k']\; (q'_s \hookrightarrow q_r).$$
*(Remark: `main.tex` L866–871 defines $(\mathrm{Prop1})$ abstractly as $Q_1 \subseteq Q_2 \iff Q_1 \preccurlyeq Q_2$ without explicitly writing out $\preccurlyeq$ for unions; the definition above is the standard Sagiv–Yannakakis extension to unions of conjunctive/tree-pattern queries.)*

Recall $(\mathrm{Prop1})$ and $(\mathrm{Prop2})$ (`main.tex` L866–871) for a union class $\mathcal{U}$:
- $(\mathrm{Prop1})$: for all $Q_1, Q_2 \in \mathcal{U}$, $Q_1 \subseteq Q_2 \iff Q_1 \preccurlyeq Q_2$.
- $(\mathrm{Prop2})$: every $Q \in \mathcal{U}$ has a polynomial-size *match set* $\CS_Q \subseteq \mathcal{L}_i(Q)$ (i.e., $\sum_{t \in \CS_Q} |N_t| = \mathrm{poly}(|Q|)$) such that for every $Q' \in \mathcal{U}$, $Q \subseteq Q' \iff \CS_Q \subseteq \mathcal{L}_i(Q')$.

---

## 2. Core Lemma (Gap-Separated Tree Encoding for Anchored Twigs)

For any $i \in \{0, 1\}$, any $q \in \Twig_i$, let $N := |N_q| + 1 \ge 2$ (so $|N_q| = N - 1$ and $q$ has exactly $N - 2$ edges in total; if $N = 2$, $q$ is a single root node with $0$ edges and $i = 0$). For any integer $M \ge 1$ and any pair of distinct fresh labels $a, b \in \Sigma \setminus \mathrm{labels}(q)$, define the tree $T(q, a, b, M) \in \Tree_i$ obtained from $q$ by:
- replacing every $\wc$-node label by $a$, and
- replacing every $\dblslash$-edge $(x, y) \in \desc_q$ by a fresh child-edge chain $x / w_1 / \cdots / w_M / y$ of $M$ intermediate nodes labeled $b$ (i.e., $M + 1$ child edges; children of $y$ remain attached to $y$).

If $i = 1$, the selecting node of $T(q, a, b, M)$ is the copy of $\sel_q$ (which differs from $\root_q$). Call the nodes of $T(q, a, b, M)$ corresponding to elements of $N_q$ the *origin* nodes, with bijection $\mathrm{origin}(\cdot) \in N_q$; all other nodes are intermediate $b$-nodes. Clearly $T(q, a, b, M) \in \mathcal{L}_i(q)$ and
$$|N_{T(q, a, b, M)}| \;=\; |N_q| + |\desc_q| \cdot M \;\le\; (N - 1) + (N - 2) M.$$

**Lemma 1 (No-Jump Lemma for Anchored Twigs).** *Let $i \in \{0, 1\}$, and set $\mathcal{A}_0 := \ATwig_0$, $\mathcal{A}_1 := \PTwig_1$. Let $q \in \Twig_i$ (with $N := |N_q| + 1$) and $q' \in \mathcal{A}_i$. Suppose **either**:*
- **(A)** *$t = T(q, a, b, M) \in \mathcal{L}_i(q')$ where $a, b \in \Sigma \setminus (\mathrm{labels}(q) \cup \mathrm{labels}(q'))$ are distinct and $M \ge |N_{q'}|$; **or***
- **(B)** *$t_u = T(q, a_u, b_u, M_u) \in \mathcal{L}_i(q')$ and $t_v = T(q, a_v, b_v, M_v) \in \mathcal{L}_i(q')$, where $a_u, b_u, a_v, b_v \in \Sigma \setminus \mathrm{labels}(q)$ are pairwise distinct and $M_u \ge N$ and $M_v \ge 2 N M_u$.*

*Then there exists an embedding $\lambda : q' \hookrightarrow q$ (i.e., $q \preccurlyeq q'$).*

*(Note: $q$ itself need only lie in $\Twig_i$; anchoredness is used only for $q'$.)*

*Proof.* Fix an embedding $\lambda_u : q' \hookrightarrow t_u$ (in case (A), write $t_u := t$, $a_u := a$, $b_u := b$, $M_u := M$), and in case (B) also fix an embedding $\lambda_v : q' \hookrightarrow t_v$.

**Step 1 (Fresh labels cannot appear in $q'$).** In case (A), $a_u, b_u \notin \mathrm{labels}(q')$ by assumption. In case (B), every $\sigma \in \mathrm{labels}(q')$ occurs as a node label in both $t_u$ and $t_v$ (by condition 4), so
$$\sigma \;\in\; \mathrm{labels}(t_u) \cap \mathrm{labels}(t_v) \;\subseteq\; \bigl(\mathrm{labels}(q) \cup \{a_u, b_u\}\bigr) \cap \bigl(\mathrm{labels}(q) \cup \{a_v, b_v\}\bigr) \;=\; \mathrm{labels}(q),$$
whence $\sigma \notin \{a_u, b_u, a_v, b_v\}$. Consequently, whenever $x \in N_{q'}$ has $\lab_{q'}(x) \in \Sigma$, $\lambda_u(x)$ (and $\lambda_v(x)$ in case (B)) is not labeled $a_u, b_u$ (nor $a_v, b_v$), hence must be an origin node whose counterpart in $q$ carries the same label $\lab_{q'}(x)$.

**Step 2 (Origin-mapping along an anchored path fragment).** Call a node $x \in N_{q'}$ *origin-pinned* if $\lambda_u(x)$ is an origin node of $t_u$, and in case (B) $\lambda_v(x)$ is also an origin node of $t_v$. We claim:

> *Let $j \in \{0, 1\}$, and let $\pi$ be a downward path fragment in $q'$ from $s_0$ to $s_1$ that, viewed as a path query with root $s_0$ and leaf $s_1$, belongs to $\APath_j$. Assume $s_0$ is origin-pinned, and if $j = 1$ assume $s_1$ is also origin-pinned. Then every node $x$ of $\pi$ is origin-pinned, **except possibly** when $j = 0$, $x = s_1 \neq s_0$, and $\lab_{q'}(s_1) = \wc$.*

*Proof of claim.* Decompose $\pi = B_0 \dblslash B_1 \dblslash \cdots \dblslash B_d$ ($d \ge 0$) into its maximal $/$-connected blocks, and take any block $B_\ell$ with top node $n_1$, bottom node $n_2$, and child-edge length $L := |N_{B_\ell}| - 1 \ge 0$ other than the exceptional singleton $\{s_1\}$ (where $j = 0$, $s_1 \neq s_0$, $\lab_{q'}(s_1) = \wc$). We first verify that $n_1$ and $n_2$ are origin-pinned:
- For $n_1$: if $n_1 = s_0$, it is origin-pinned by assumption. If $n_1 = s_1 \neq s_0$, then $B_\ell = \{s_1\}$; if $j = 1$ it is origin-pinned by assumption, while if $j = 0$ then $\lab_{q'}(s_1) \in \Sigma$ (since $B_\ell$ is not exceptional), so it is origin-pinned by Step 1. Otherwise $n_1$ is strictly interior to $\pi$ and has an incoming $\dblslash$-edge in $\pi$ ($\ell \ge 1$); since $\pi \in \APath_j$, $\lab_{q'}(n_1) \in \Sigma$, so it is origin-pinned by Step 1.
- For $n_2$: if $n_2 = s_0$, it is origin-pinned by assumption. If $n_2 = s_1 \neq s_0$: when $j = 1$ it is origin-pinned by assumption; when $j = 0$, if $\lab_{q'}(s_1) = \wc$ then $\pi \in \APath_0$ forces the incoming edge of $s_1$ in $\pi$ to be $\dblslash$, whence $L = 0$ and $B_\ell = \{s_1\}$, contradicting that $B_\ell$ is not exceptional — thus $\lab_{q'}(s_1) \in \Sigma$ and $n_2$ is origin-pinned by Step 1. Otherwise $n_2$ is strictly interior to $\pi$ and has an outgoing $\dblslash$-edge in $\pi$ ($\ell < d$); since $\pi \in \APath_j$, $\lab_{q'}(n_2) \in \Sigma$, so it is origin-pinned by Step 1.

If $L = 0$, then $n_1 = n_2$ is already origin-pinned. Suppose now $L \ge 1$. Because $\lambda_u$ preserves child edges and $t_u$ is a tree, $\lambda_u(B_\ell)$ is the unique downward path in $t_u$ from $\lambda_u(n_1)$ to $\lambda_u(n_2)$, which is the expansion of the unique downward path in $q$ from $\mathrm{origin}(\lambda_u(n_1))$ to $\mathrm{origin}(\lambda_u(n_2))$. Letting $g_u, e_u \ge 0$ be the numbers of $\dblslash$- and $/$-edges on that path in $q$, we have
$$L \;=\; g_u (M_u + 1) + e_u \qquad \text{and} \qquad 1 \;\le\; g_u + e_u \;\le\; |N_q| - 1 \;=\; N - 2$$
(in particular $N \ge 3$). We show $g_u = 0$:
- **Case (A):** If $g_u \ge 1$, then $L \ge M_u + 1 > |N_{q'}| \ge |N_{B_\ell}| = L + 1$, a contradiction.
- **Case (B):** Symmetrically, letting $g_v, e_v \ge 0$ be the numbers of $\dblslash$- and $/$-edges on the unique downward path in $q$ from $\mathrm{origin}(\lambda_v(n_1))$ to $\mathrm{origin}(\lambda_v(n_2))$ (note these endpoints in $q$ need not coincide with $\mathrm{origin}(\lambda_u(n_1)), \mathrm{origin}(\lambda_u(n_2))$), we have $L = g_v(M_v + 1) + e_v$ with $g_v + e_v \le N - 2$. If $g_u \ge 1$, then since $M_u \ge N > N - 2 \ge 1$:
  $$N + 1 \;\le\; M_u + 1 \;\le\; L \;\le\; (N - 2)(M_u + 1) \;=\; (N - 2) M_u + (N - 2) \;<\; (N - 1) M_u \;<\; 2 N M_u \;\le\; M_v.$$
  Then $g_v \ge 1$ gives $L \ge M_v + 1 > M_v > L$ (contradiction), while $g_v = 0$ gives $L = e_v \le N - 2 < N + 1 \le L$ (contradiction). Hence $g_u = 0$. Furthermore, $g_u = 0$ implies $L = e_u \le N - 2 < M_v + 1$, so $g_v = 0$ as well.

Since $g_u = 0$ (and $g_v = 0$ in case (B)), the path from $\lambda_u(n_1)$ to $\lambda_u(n_2)$ in $t_u$ (and from $\lambda_v(n_1)$ to $\lambda_v(n_2)$ in $t_v$) traverses zero expanded $\dblslash$-edges, so every node of $B_\ell$ is origin-pinned. This proves the claim.

**Step 3 (All non-exceptional nodes of $q'$ are origin-pinned).**
- **If $i = 0$ ($q' \in \ATwig_0$):** $\root_{q'}$ is origin-pinned by condition 1. For every node $x \in N_{q'}$, pick a root-to-leaf path $\pi \in \Paths(q') \subseteq \APath_0$ passing through $x$, and apply Step 2 with $j = 0$, $s_0 = \root_{q'}$. Thus $x$ is origin-pinned unless $x$ is a non-root leaf of $q'$ labeled $\wc$ (in which case its incoming edge in $q'$ is $\dblslash$ because $\pi \in \APath_0$).
- **If $i = 1$ ($q' \in \PTwig_1$):** First, $\root_{q'}$ and $\sel_{q'}$ are origin-pinned by conditions 1 and 5. Applying Step 2 with $j = 1$ to the selecting path $\pi_{\mathrm{sel}}(q') \in \APath_1$ shows that **every** node on $\pi_{\mathrm{sel}}(q')$ is origin-pinned. Second, for every node $x \in N_{q'}$ not on $\pi_{\mathrm{sel}}(q')$, pick a leaf $\ell$ in the subtree of $q'$ rooted at $x$; then $\ell$ is a non-selecting leaf of $q'$, and $x$ lies on $\pi_\ell \setminus \{w_\ell\}$, where $w_\ell \in \pi_{\mathrm{sel}}(q')$ is the node on $\pi_{\mathrm{sel}}(q')$ closest to $\ell$ (with $w_\ell \neq \ell$). Since $w_\ell$ is origin-pinned (by the first sentence) and $\pi_\ell \in \APath_0$ (by definition of $\PTwig_1$), Step 2 with $j = 0$ shows that $x$ is origin-pinned unless $x = \ell$ and $\lab_{q'}(\ell) = \wc$ (in which case its incoming edge in $q'$ is $\dblslash$ because $\pi_\ell \in \APath_0$).

In particular, every node $x \in N_{q'}$ for which $\lambda_u(x)$ is **not** an origin node (i.e., is an intermediate $b_u$-node) is a non-root (and, when $i = 1$, non-selecting) leaf of $q'$ with $\lab_{q'}(x) = \wc$ and incoming edge in $\desc_{q'}$.

**Step 4 (Constructing the global embedding $\lambda : q' \hookrightarrow q$).** Define $\lambda : N_{q'} \to N_q$ using the single embedding $\lambda_u$ by setting:
- $\lambda(x) := \mathrm{origin}(\lambda_u(x))$ whenever $\lambda_u(x)$ is an origin node of $t_u$;
- $\lambda(x) := z$ whenever $\lambda_u(x)$ is an intermediate $b_u$-node lying inside the expansion of the (unique) $\dblslash$-edge $(y_0, z) \in \desc_q$.

Check all five embedding conditions:
1. $\lambda(\root_{q'}) = \mathrm{origin}(\root_{t_u}) = \root_q$.
2. For any $(x, y) \in \child_{q'}$, neither $x$ (non-leaf) nor $y$ (incoming edge is $\child$) can be an exceptional $\wc$-leaf from Step 3, so both $\lambda_u(x)$ and $\lambda_u(y)$ are origin nodes with $(\lambda_u(x), \lambda_u(y)) \in \child_{t_u}$. Because every $\dblslash$-edge of $q$ is expanded into $M_u + 1 \ge 2$ child edges in $t_u$, $(\lambda(x), \lambda(y)) \in \child_q$.
3. ($3'$) For any $(x, y) \in \desc_{q'}$, $x$ is not a leaf of $q'$, so $\lambda_u(x)$ is an origin node, and $(\lambda_u(x), \lambda_u(y)) \in (\child_{t_u})^+$. If $\lambda_u(y)$ is an origin node, then $(\lambda(x), \lambda(y)) \in (\child_q \cup \desc_q)^+$ immediately. If $\lambda_u(y)$ is a $b_u$-node inside the expansion of $(y_0, z) \in \desc_q$, then since $\lambda_u(x)$ is an origin node strictly above $\lambda_u(y)$ in $t_u$, $\lambda(x)$ is an ancestor of $y_0$ in $q$ (possibly equal to $y_0$), hence a proper ancestor of $z = \lambda(y)$ in $q$, so $(\lambda(x), \lambda(y)) \in (\child_q \cup \desc_q)^+$.
4. For any $x \in N_{q'}$ with $\lab_{q'}(x) \in \Sigma$, Step 1 ensures $\lambda_u(x)$ is an origin node and $\lab_q(\lambda(x)) = \lab_{q'}(x)$.
5. If $i = 1$, $\lambda(\sel_{q'}) = \mathrm{origin}(\sel_{t_u}) = \sel_q$.

Hence $\lambda : q' \hookrightarrow q$. $\blacksquare$

---

## 3. Theorem 1 (Classification for All Five Classes of `1106.3725v3` §3)

**Theorem 1.** *Assume $\Sigma$ is infinite. Let $i \in \{0, 1\}$, and let $\mathcal{Q}$ be any query class satisfying $\APath_0 \subseteq \mathcal{Q} \subseteq \ATwig_0$ (if $i = 0$) or $\APath_1 \subseteq \mathcal{Q} \subseteq \PTwig_1$ (if $i = 1$) — in particular, any of the five classes $\APath_0, \APath_1, \CPath_0, \PTwig_0, \PTwig_1$, or $\ATwig_0$.*
1. **Unbounded unions $\bigcup \mathcal{Q}$:**
   - **(a) $(\mathrm{Prop1})$ holds:** *for all $Q, Q' \in \bigcup \mathcal{Q}$, $Q \subseteq Q' \iff Q \preccurlyeq Q'$.*
   - **(b) $(\mathrm{Prop2})$ fails:** *for any fixed $r, a \in \Sigma$, the 2-node query $q = r \dblslash a \in \APath_i \subseteq \mathcal{Q}$ admits no finite match set against $\bigcup \mathcal{Q}$. More precisely, for every finite $S \subseteq \mathcal{L}_i(q)$, there exists $Q' \in \bigcup^{\le \max(1, |S|)} \APath_i \subseteq \bigcup^{\le \max(1, |S|)} \mathcal{Q}$ such that $S \subseteq \mathcal{L}_i(Q')$ and $q \not\subseteq Q'$.*
2. **Bounded unions $\bigcup^{\le k} \mathcal{Q}$ (any fixed $k \ge 1$):**
   - **(a) $(\mathrm{Prop1})$ holds.**
   - **(b) $(\mathrm{Prop2})$ holds:** *every $Q = \bigcup_{r=1}^m q_r \in \bigcup^{\le k} \mathcal{Q}$ ($1 \le m \le k$) admits a match set $\CS_Q \subseteq \mathcal{L}_i(Q)$ of cardinality **at most** $m(k + 1) \le k(k + 1)$, in which every tree contributed by $q_r$ (with $N_r := |N_{q_r}| + 1$) has at most $(N_r - 1) + (N_r - 2)(2 N_r)^{k+1} = \mathrm{poly}_k(|N_{q_r}|)$ nodes (hence total size $\sum_{t \in \CS_Q} |N_t| = \mathrm{poly}_k(|Q|)$). Moreover, cardinality $k + 1$ is strictly tight for $q = r \dblslash a \in \mathcal{Q}$: no $k$-tree match set suffices against $\bigcup^{\le k} \mathcal{Q}$.*

*(Remark: The same construction in (2b) applies to any $Q \in \bigcup \mathcal{Q}$ of arbitrary arity $m$ when tested against all $Q' \in \bigcup^{\le k} \mathcal{Q}$, producing at most $m(k + 1)$ trees of total size $\mathrm{poly}_k(|Q|)$. For attribution: (1a) extends the single-query containment characterization of `1106.3725v3` §3 (cf. Miklau–Suciu 2004 for single anchored paths) to finite unions; the bounded-$k$ refinement in (2) is not stated explicitly in `1106.3725v3`.)*

*Proof.*
**(1a)** Write $Q = \bigcup_{r=1}^m q_r$ and $Q' = \bigcup_{s=1}^{k'} q'_s$ with $q_r, q'_s \in \mathcal{Q}$.
($\Leftarrow$) If $\forall r\; \exists s\; (q'_s \hookrightarrow q_r)$, then for every $t \in \mathcal{L}_i(q_r)$, composing $q'_s \hookrightarrow q_r \hookrightarrow t$ yields $t \in \mathcal{L}_i(q'_s) \subseteq \mathcal{L}_i(Q')$, so $Q \subseteq Q'$.
($\Rightarrow$) Assume $Q \subseteq Q'$, and fix $r \in [m]$. Because $\Sigma$ is infinite, choose distinct fresh labels $a, b \in \Sigma \setminus (\mathrm{labels}(q_r) \cup \bigcup_{s=1}^{k'} \mathrm{labels}(q'_s))$, and set $M := \max_{s=1}^{k'} |N_{q'_s}| \ge 1$. Then $t := T(q_r, a, b, M) \in \mathcal{L}_i(q_r) \subseteq \mathcal{L}_i(Q')$, so $t \in \mathcal{L}_i(q'_s)$ for some $s \in [k']$. Since $q'_s \in \mathcal{Q} \subseteq \mathcal{A}_i$ and $M \ge |N_{q'_s}|$, Lemma 1(A) gives $q'_s \hookrightarrow q_r$. Since $r$ was arbitrary, $Q \preccurlyeq Q'$.

**(1b) and tightness in (2b):** Fix any $r, a \in \Sigma$ (possibly $r = a$) and let $q := r \dblslash a \in \APath_i \subseteq \mathcal{Q}$. Let $S \subseteq \mathcal{L}_i(q)$ be any finite set of trees.
- If $S = \emptyset$, pick $c \in \Sigma \setminus \{r, a\}$ and set $Q' := r / c \in \APath_i = \bigcup^{\le 1} \APath_i \subseteq \bigcup^{\le 1} \mathcal{Q}$. Trivially $S \subseteq \mathcal{L}_i(Q')$, while the 2-node path tree $r / a$ (selecting the leaf when $i = 1$) belongs to $\mathcal{L}_i(q) \setminus \mathcal{L}_i(Q')$ since $c \neq a$, so $q \not\subseteq Q'$.
- If $S \neq \emptyset$ (write $s := |S| \ge 1$), then for each $t \in S$, fix an embedding $\lambda_t : q \hookrightarrow t$, and let $q_t$ be the concrete child-edge path query formed by the labels along the unique downward path in $t$ from $\root_t = \lambda_t(\root_q)$ to $\lambda_t(\mathrm{leaf}_q)$ (selecting the leaf $\lambda_t(\mathrm{leaf}_q) = \sel_t$ when $i = 1$). Because $\dblslash$ is proper descendant $(\child_t)^+$, the edge-length $d_t := \mathrm{height}(q_t)$ satisfies $1 \le d_t \le \mathrm{height}(t)$, so $|N_{q_t}| = d_t + 1 \ge 2$. Since $q_t$ contains neither $\wc$ nor $\dblslash$, we have $q_t \in \APath_i \subseteq \mathcal{Q}$ and $t \in \mathcal{L}_i(q_t)$. Set
  $$Q' \;:=\; \bigcup_{t \in S} q_t \;\in\; \bigcup^{\le s} \APath_i \;\subseteq\; \bigcup^{\le s} \mathcal{Q},$$
  so $S \subseteq \mathcal{L}_i(Q')$ (note $Q' \subseteq q$ as well). Set $D := 1 + \max_{t \in S} d_t$; since $d_t \ge 1$ for every $t \in S$, we have $D \ge 2$. Pick a fresh label $c \in \Sigma \setminus (\{r, a\} \cup \bigcup_{t \in S} \mathrm{labels}(t))$, and let $t^* \in \Tree_i$ be the path tree $r / c^{D - 1} / a$ consisting of root $r$, a chain of $D - 1 \ge 1$ nodes labeled $c$, and leaf $a$ (selecting the leaf $a$ when $i = 1$). Since $D \ge 2$, the leaf $a$ is a proper descendant of $\root_{t^*}$, so $t^* \in \mathcal{L}_i(q)$. On the other hand, for every $t \in S$, the concrete child-edge path $q_t$ has root $r$, leaf $a$, and edge-length $d_t \in \{1, \dots, D - 1\}$: if $d_t = 1$, then $q_t = r / a$ has second node labeled $a \neq c$; if $d_t \ge 2$, then the second node of $q_t$ has some label $\sigma \in \mathrm{labels}(t)$, so $\sigma \neq c$. Since the unique child of $\root_{t^*}$ in $t^*$ has label $c$, no $q_t$ embeds into $t^*$. Thus $t^* \in \mathcal{L}_i(q) \setminus \mathcal{L}_i(Q')$, so $q \not\subseteq Q'$.

This refutes $(\mathrm{Prop2})$ for $\bigcup \mathcal{Q}$ (as no finite $S$ works), and taking $|S| \le k$ shows that no $k$-tree match set suffices against $\bigcup^{\le k} \mathcal{Q}$.

**(2a)** Immediate from (1a).

**(2b)** Fix $k \ge 1$ and $Q = \bigcup_{r=1}^m q_r \in \bigcup^{\le k} \mathcal{Q}$ ($1 \le m \le k$). For each $r \in [m]$, let $N_r := |N_{q_r}| + 1 \ge 2$, choose $2(k + 1)$ pairwise distinct fresh labels $a_{r,1}, b_{r,1}, \dots, a_{r,k+1}, b_{r,k+1} \in \Sigma \setminus \mathrm{labels}(q_r)$, and set $M_{r,j} := (2 N_r)^j$ for $j = 1, \dots, k + 1$. Define
$$\CS_{q_r} \;:=\; \bigl\{T(q_r, a_{r,j}, b_{r,j}, M_{r,j}) : 1 \le j \le k + 1\bigr\}, \qquad \CS_Q \;:=\; \bigcup_{r=1}^m \CS_{q_r}.$$
Then $\CS_Q \subseteq \mathcal{L}_i(Q)$, $|\CS_Q| \le m(k + 1) \le k(k + 1)$ (strict inequality can occur when disjuncts repeat or when some $q_r$ has zero $\dblslash$-edges and zero $\wc$-nodes, causing its $k + 1$ trees to coincide), and each tree in $\CS_{q_r}$ has at most $(N_r - 1) + (N_r - 2)(2 N_r)^{k+1}$ nodes, so total size is $\mathrm{poly}_k(|Q|)$.

Let $Q' = \bigcup_{s=1}^{k'} q'_s \in \bigcup^{\le k} \mathcal{Q}$ ($1 \le k' \le k$). If $Q \subseteq Q'$, then $\CS_Q \subseteq \mathcal{L}_i(Q) \subseteq \mathcal{L}_i(Q')$. Conversely, assume $\CS_Q \subseteq \mathcal{L}_i(Q')$. For each $r \in [m]$, every index $j \in \{1, \dots, k + 1\}$ satisfies $T(q_r, a_{r,j}, b_{r,j}, M_{r,j}) \in \bigcup_{s=1}^{k'} \mathcal{L}_i(q'_s)$. Since $k + 1 > k'$, by the Pigeonhole Principle applied to the index set $\{1, \dots, k + 1\}$ there exist $s \in [k']$ and $1 \le u < v \le k + 1$ such that both $T(q_r, a_{r,u}, b_{r,u}, M_{r,u})$ and $T(q_r, a_{r,v}, b_{r,v}, M_{r,v})$ belong to $\mathcal{L}_i(q'_s)$ (even when the two trees coincide in the degenerate case). Because $M_{r,u} = (2 N_r)^u \ge 2 N_r > N_r$ and $M_{r,v} = (2 N_r)^v \ge 2 N_r (2 N_r)^u = 2 N_r M_{r,u}$, Lemma 1(B) yields $q'_s \hookrightarrow q_r$. Since $r$ was arbitrary, $Q \preccurlyeq Q'$, and by (2a), $Q \subseteq Q'$. $\blacksquare$

---

## 4. Proposition 2 (Sharp Boundary Counterexamples)

**Proposition 2.** *Both hypotheses — anchoredness and infinite alphabet $\Sigma$ — are necessary for $(\mathrm{Prop1})$ even for Boolean or unary path unions (and hence also for twig unions):*
1. **Unanchored path/twig unions ($\bigcup^{\le 2} \Path_i \subseteq \bigcup^{\le 2} \Twig_i$, $i \in \{0, 1\}$, infinite $\Sigma$):** *Fix $r, a \in \Sigma$ and set $q := r \dblslash a$, $q'_1 := r / a$, $q'_2 := r / \wc \dblslash a$ (all in $\Path_i$). Then $\mathcal{L}_i(q) \subseteq \mathcal{L}_i(q'_1) \cup \mathcal{L}_i(q'_2)$ (any match of the leaf $a$ below $r$ sits at depth $1$, matching $q'_1$, or at depth $\ge 2$, matching $q'_2$), yet $q'_1 \not\hookrightarrow q$ (a child edge cannot map to $\dblslash$) and $q'_2 \not\hookrightarrow q$ (path embeddings are injective, while $|N_{q'_2}| = 3 > 2 = |N_q|$).*
2. **Finite alphabet ($\bigcup \APath_i \subseteq \bigcup \mathcal{Q}$, $i \in \{0, 1\}$, any finite $\Sigma$ with $r, a \in \Sigma$):** *Set $q := r \dblslash a$, $q'_0 := r / a$, and $q'_\sigma := r / \sigma \dblslash a$ for each $\sigma \in \Sigma$ (all in $\APath_i$, as no $\wc$ occurs). Then $\mathcal{L}_i(q) \subseteq \mathcal{L}_i(q'_0) \cup \bigcup_{\sigma \in \Sigma} \mathcal{L}_i(q'_\sigma)$ (the child of the root on the path to the matched leaf $a$ either is $a$ itself, matching $q'_0$, or has some label $\sigma \in \Sigma$, matching $q'_\sigma$), yet neither $q'_0$ nor any $q'_\sigma$ embeds into $q$ (a child edge cannot map to $\dblslash$, and $|N_{q'_\sigma}| = 3 > 2 = |N_q|$).* $\blacksquare$
