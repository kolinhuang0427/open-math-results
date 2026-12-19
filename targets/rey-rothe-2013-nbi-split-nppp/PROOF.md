# $\mathsf{NP}^{\mathsf{PP}}$-Completeness of Normalized Banzhaf `3-BeneficialSplit` and `BeneficialSplit` (`arXiv:1303.1691` §4, line 1491)

## 1. Definitions and Main Theorem

For a weighted voting game (WVG) $\mathcal{G} = (w_1, \dots, w_n;\, q)$ with nonnegative binary-encoded integer weights $w_h \ge 0$ and quota $0 < q \le w(N)$, define player $h$'s raw Banzhaf count and **normalized Banzhaf index** by
$$\mathrm{rawBI}(\mathcal{G}, h) := \#\bigl\{C \subseteq N \setminus \{h\} : w(C) < q \le w(C) + w_h\bigr\}, \qquad \beta(\mathcal{G}, h) := \frac{\mathrm{rawBI}(\mathcal{G}, h)}{\sum_{j=1}^n \mathrm{rawBI}(\mathcal{G}, j)}.$$
(Since $0 < q \le w(N)$, the denominator is strictly positive in every valid WVG.)

- **$\mathrm{NBI}\text{-}3\text{-}\mathrm{BeneficialSplit}$:** Given $(\mathcal{G}, i)$, is there $u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3$ with $u_1 + u_2 + u_3 = w_i$ such that $\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) > \beta(\mathcal{G}, i)$?
- **$\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$:** Given $(\mathcal{G}, i, m)$ with unary $m \ge 2$, is there $u \in \mathbb{Z}_{\ge 0}^m$ with $\sum_{h=1}^m u_h = w_i$ such that $\sum_{h=1}^m \beta(\mathcal{G}_{i \div m}(u), i_h) > \beta(\mathcal{G}, i)$?

**Theorem 1.** *Both $\mathrm{NBI}\text{-}3\text{-}\mathrm{BeneficialSplit}$ and $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$ are **$\mathsf{NP}^{\mathsf{PP}}$-complete under polynomial-time many-one reductions**, with strictly positive weights, valid whether split weights are required to be $\ge 0$ or $\ge 1$.*

*(Together with Report `#444` [`rey-rothe-2013-banzhaf-split-nppp`] and Report `#449` [`rey-rothe-2013-nbi-merge-pp`], this resolves the remaining splitting question of Rey–Rothe `arXiv:1303.1691v1` §4, lines 1491–1494 / *JAIR* 50:573–601, 2014, DOI `10.1613/jair.4293`.)*

---

## 2. Membership in $\mathsf{NP}^{\mathsf{PP}}$

Given $(\mathcal{G}, i, m)$ (with $m = 3$ for $\mathrm{NBI}\text{-}3\text{-}\mathrm{BeneficialSplit}$), nondeterministically guess $u = (u_1, \dots, u_m) \in \mathbb{Z}_{\ge 0}^m$ summing to $w_i$ (each $u_h \le w_i$ has $\mathrm{poly}(|\mathcal{G}|)$ bits). Put
$$I_{\mathrm{new}}(u) := \sum_{h=1}^m \mathrm{rawBI}(\mathcal{G}_{i \div m}(u), i_h), \quad E_{\mathrm{new}}(u) := \sum_{j \ne i} \mathrm{rawBI}(\mathcal{G}_{i \div m}(u), j),$$
$$I_{\mathrm{old}} := \mathrm{rawBI}(\mathcal{G}, i), \quad E_{\mathrm{old}} := \sum_{j \ne i} \mathrm{rawBI}(\mathcal{G}, j).$$
Cross-multiplying gives $\sum_{h=1}^m \beta(\mathcal{G}_{i \div m}(u), i_h) > \beta(\mathcal{G}, i) \iff I_{\mathrm{new}}(u)\,E_{\mathrm{old}} > I_{\mathrm{old}}\,E_{\mathrm{new}}(u)$. Each of the four quantities lies in $\mathsf{\#P}$ (for unary $m$), so both products lie in $\mathsf{\#P}$, and comparing two $\mathsf{\#P}$ functions lies in $\mathsf{PP}$. Hence both problems belong to $\mathsf{NP}^{\mathsf{PP}}$.

---

## 3. $\mathsf{NP}^{\mathsf{PP}}$-Hardness (Self-Contained Reduction from `E-MAJ-3SAT`)

We reuse the exact core construction and Lemmas 1–2 of Report `#444` (`targets/rey-rothe-2013-banzhaf-split-nppp/PROOF.md`, restated in full where needed for self-containment), augmented with an amplifier and a mandatory-player block that simultaneously dominates environment drift when $u_1 \ge 1$ and strictly penalizes every nontrivial $2$-split $(0, u_2, W_0 - u_2)$.

### Step 1: Core WVG Set $A$ (identical to Report `#444` §4–§5)
Let $\phi(x_1, \dots, x_k, y_1, \dots, y_\ell)$ ($k, \ell \ge 1$) be an instance of `E-MAJ-3SAT` ($\exists x \in \{0, 1\}^k : c(x) := \#\{y : \phi(x, y) = 1\} > 2^{\ell - 1}$). Set:
$$D := 2^k, \quad S := 2D + 2, \quad W_0 := 12S, \quad \theta := 2^{\ell - 1}, \quad p := k + \ell + 10, \quad H := 2^p, \quad r_j := k + 6, \quad B_0 := 2^{r_j}.$$
Note $W_0 = 24 \cdot 2^k + 24 < 64 \cdot 2^k = B_0$ and $4S - 1 < W_0 / 2 = 6S$. Let $\rho_0 : \{0, \dots, W_0 - 1\} \to \mathbb{Z}_{\ge 0}$ be the exact profile supported on $[0, 4S - 1]$ with Pieces $A, B_1, B_2, C, \pm, \mathrm{NEG}$ from Report `#444` §4 (in particular $\rho_0(0) = (3D + 4)H + \theta > 0$).

From the parsimonious Tseitin 3-CNF $\Psi(b, j, y, z', \mathrm{aux})$ ($V \ge 1$ variables, $K \ge 1$ clauses of width $1$–$3$ with distinct variables) and $c := V + 2K$, construct the $n_0 := 2c = 2V + 4K$ core players $A$ with base-$7$ digits scaled by $B_0$ across $V + 3K$ columns (variables, clauses, and two slack-pair selector columns per clause), plus $+2^d$ on $f_{j_d}$ ($0 \le d < r_j$), and let
$$q_0 := \sum_{a=0}^{V-1} 7^a + \sum_{c'=0}^{K-1} 4 \cdot 7^{V+c'} + \sum_{d=0}^{2K-1} 7^{V+K+d}, \qquad q_{\mathrm{core}} := (q_0 + 1) B_0.$$
Every player $a \in A$ satisfies $w_a \ge B_0 > W_0$. Set $M_A := B_0 \cdot 7^{V + 3K}$. Since every base-$7$ column sums across $A$ to at most $6 < 7$ (zero carries!) and the low bits sum to $B_0 - 1$, we have $\sum_{a \in A} w_a \le B_0(7^{V+3K} - 1) + (B_0 - 1) = M_A - 1 < M_A$, and $q_{\mathrm{core}} < M_A$ (since $q_0$ has digit $1 < 6$ in column $0$).

### Step 2: Amplifier, Mandatory Players, and Quota
Set:
$$r_{\mathrm{amp}} := 2 n_0 + 12, \qquad K_p := r_{\mathrm{amp}} + 2.$$
Add the following strictly positive players to form $N_{\mathrm{env}} := A \cup Z \cup \{p_{\mathrm{big}}\} \cup P \cup \{d\}$:
1. **Amplifier $Z$ ($r_{\mathrm{amp}}$ players):** $z_h := 2^h M_A$ for $h = 0, \dots, r_{\mathrm{amp}} - 1$.
2. **Gate player $p_{\mathrm{big}}$ ($1$ player):** $w(p_{\mathrm{big}}) := 2^{r_{\mathrm{amp}}} M_A$.
3. **Mandatory players $P$ ($K_p$ players):** $M_p := 2\,w(p_{\mathrm{big}})$ each.
4. **Quota and veto player $d$ ($1$ player):**
   $$q := K_p M_p + w(p_{\mathrm{big}}) + q_{\mathrm{core}}, \qquad w(d) := q.$$
5. **Manipulator $i$ ($1$ player):** $w_i := W_0$. (For $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$, output $m := 3$.)

Thus $n_{\mathrm{env}} := |N_{\mathrm{env}}| = n_0 + r_{\mathrm{amp}} + K_p + 2 = 2c + 2 r_{\mathrm{amp}} + 4 = 5 n_0 + 28$, every weight satisfies $w_j \ge B_0 > W_0$ (for $j \in N_{\mathrm{env}}$), $0 < q = w(d) < w(N)$, and all integers have $O(V + K + r_{\mathrm{amp}}) = \mathrm{poly}(|\phi|)$ bits.

### Step 3: Exact Characterization of $\rho(r)$ on $[1, W_0]$
For any $C \subseteq N_{\mathrm{env}}$:
- If $d \in C$: $w(C) \ge q$, so $q - w(C) \le 0$.
- If $d \notin C$ and $P \not\subseteq C$: $w(C) \le (K_p - 1) M_p + w(p_{\mathrm{big}}) + (w(p_{\mathrm{big}}) - M_A) + (M_A - 1) = K_p M_p - 1 < q - W_0$ (since $q_{\mathrm{core}} > B_0 > W_0$).
- If $d \notin C$, $P \subseteq C$, and $p_{\mathrm{big}} \notin C$:
  $$w(C) \le K_p M_p + (2^{r_{\mathrm{amp}}} - 1) M_A + (M_A - 1) = K_p M_p + w(p_{\mathrm{big}}) - 1 < q - W_0. \tag{1}$$
- If $d \notin C$, $P \subseteq C$, $p_{\mathrm{big}} \in C$, and $C \cap Z \ne \emptyset$: $w(C) \ge K_p M_p + w(p_{\mathrm{big}}) + M_A > q$ (since $q_{\mathrm{core}} < M_A$).
- If $d \notin C$, $P \subseteq C$, $p_{\mathrm{big}} \in C$, and $C \cap Z = \emptyset$: $q - w(C) = q_{\mathrm{core}} - w(C \cap A)$. By the exact zero-carry proof in Report `#444` §5.3, $1 \le q_{\mathrm{core}} - w(C \cap A) \le W_0$ holds iff $C \cap A$ encodes a unique satisfying assignment of $\Psi$ with $j \in \{0, \dots, W_0 - 1\}$ and unique slack choices, with exact cardinality $|C \cap A| = c$ and $q - w(C) = j + 1$.

Therefore, defining $\mathcal{V} := \{C \subseteq N_{\mathrm{env}} : 1 \le q - w(C) \le W_0\}$ and $\rho(r) := \#\{C \in \mathcal{V} : q - w(C) = r\}$:
1. $\rho(j + 1) = \rho_0(j)$ for all $j \in \{0, \dots, W_0 - 1\}$ (supported on $r \in [1, 4S]$);
2. Every $C \in \mathcal{V}$ has exact cardinality $|C| = K_p + 1 + c$;
3. $|\mathcal{V}| = \sum_{r=1}^{W_0} \rho(r) \le 2^{n_0}$ (since each $C \in \mathcal{V}$ is uniquely determined by $C \cap A$).

### Step 4: Exact Equivalence for Every $3$-Split $u = (u_1, u_2, u_3)$
By symmetry assume $0 \le u_1 \le u_2 \le u_3$ with $u_1 + u_2 + u_3 = W_0$. Notice that
$$\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) > \beta(\mathcal{G}, i) \;\Longleftrightarrow\; \bigl(I_{\mathrm{new}}(u) - 4 I_{\mathrm{old}}\bigr)\,E_{\mathrm{old}} > I_{\mathrm{old}}\,\bigl(E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}}\bigr). \tag{2}$$
Here $I_{\mathrm{new}}(u) - 4 I_{\mathrm{old}} = \Delta_{\mathrm{BI}}(u) = \sum_{r=1}^{W_0} \rho(r)(\mathrm{edges}(u, r) - 4)$.

For every $j \in N_{\mathrm{env}}$ and $C' \subseteq N_{\mathrm{env}} \setminus \{j\}$, note that because **$w_j \ge B_0 > W_0$**:
- If $w(C') < q - W_0$ (resp. $\ge q$), then $w(C') + u(T) < q$ (resp. $\ge q$) identically for all $T \subseteq \{1, 2, 3\}$ and all $T' \in \{\emptyset, \{i\}\}$.
- If $w(C' \cup \{j\}) < q - W_0$ (resp. $\ge q$), then $w(C' \cup \{j\}) + u(T) < q$ (resp. $\ge q$) identically for all $T, T'$.
- Moreover, $C' \in \mathcal{V}$ and $C' \cup \{j\} \in \mathcal{V}$ are **mutually exclusive** (since $w_j > W_0$)!

Hence the only pairs $(j, C')$ contributing a nonzero term to $\mathrm{rawBI}_{\mathrm{new}}(u, j) - 4\,\mathrm{rawBI}_{\mathrm{old}}(j)$ are:
- **Type L ($C' \in \mathcal{V}$, $j \notin C'$):** since $w(C') + w_j = q - r + w_j > q$, $j$ is pivotal iff $u(T) < r$; contribution is $\#\{T \subseteq \{1,2,3\} : u(T) < r\} - 4$.
- **Type U ($C' \cup \{j\} \in \mathcal{V}$, $j \in C' \cup \{j\}$):** since $w(C') = q - r - w_j < q - W_0$, $j$ is pivotal iff $u(T) \ge r$; contribution is $\#\{T \subseteq \{1,2,3\} : u(T) \ge r\} - 4$.

This immediately yields exact control in all three cases:

1. **Case $u = (0, 0, W_0)$:** $\mathrm{edges}(u, r) = 4$ and $\#\{T : u(T) < r\} = \#\{T : u(T) \ge r\} = 4$ for every $r \in [1, W_0]$, so both sides of (2) equal $0$ (NOT strictly greater).

2. **Case $u = (0, u_2, W_0 - u_2)$ with $1 \le u_2 \le W_0 / 2 = 6S$:**
   By Report `#444` Lemma 2, $I_{\mathrm{new}}(u) - 4 I_{\mathrm{old}} = 0$. For every $C \in \mathcal{V}$, writing $r = q - w(C) \in [1, 4S]$, we have $W_0 - u_2 \ge 6S > r$ and $W_0 > r$, so:
   $$\#\{T : u(T) < r\} - 4 = 2\bigl(1 + \mathbf{1}[u_2 < r]\bigr) - 4 = -2\,\mathbf{1}[r \le u_2],$$
   $$\#\{T : u(T) \ge r\} - 4 = 2\bigl(2 + \mathbf{1}[u_2 \ge r]\bigr) - 4 = +2\,\mathbf{1}[r \le u_2].$$
   Since every $C \in \mathcal{V}$ has exactly $|C| = K_p + 1 + c$ players of Type U and $n_{\mathrm{env}} - |C| = c + r_{\mathrm{amp}} + 1$ players of Type L, summing over all $j \in N_{\mathrm{env}}$ and $C \in \mathcal{V}$ gives the **exact** identity:
   $$E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} = 2\bigl((K_p + 1 + c) - (c + r_{\mathrm{amp}} + 1)\bigr) \sum_{r=1}^{u_2} \rho(r) = 2(K_p - r_{\mathrm{amp}}) \sum_{r=1}^{u_2} \rho(r) = 4 \sum_{r=1}^{u_2} \rho(r) \ge 4\,\rho(1) > 0.$$
   Since $I_{\mathrm{old}} \ge \rho(1) > 0$, the RHS of (2) is strictly positive while the LHS is $0$, so (2) is **FALSE** for every nontrivial $2$-split $(0, u_2, W_0 - u_2)$!

3. **Case $u_1 \ge 1$:**
   For every $r \in [1, W_0]$, both $\#\{T : u(T) < r\}$ and $\#\{T : u(T) \ge r\}$ lie in $\{1, \dots, 7\}$ (since $u(\emptyset) = 0 < r \le W_0 = u(\{1, 2, 3\})$), so every Type L or Type U contribution lies in $[-3, 3] \subseteq [-4, 4]$. Since each $C \in \mathcal{V}$ contributes once per $j \in N_{\mathrm{env}}$ (either Type L or Type U),
   $$\bigl|E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}}\bigr| \;\le\; 4\,n_{\mathrm{env}}\,|\mathcal{V}| \;\le\; 4(5 n_0 + 28)\,2^{n_0}. \tag{3}$$
   Meanwhile $I_{\mathrm{old}} \le |\mathcal{V}| \le 2^{n_0}$. On the other hand, by (1), whenever $d \notin C'$, $P \subseteq C'$, $p_{\mathrm{big}} \notin C'$ ($2^{n_0 + r_{\mathrm{amp}}}$ choices of $C'$) and $T' \in \{\emptyset, \{i\}\}$ ($2$ choices), we have $w(C') + w(T') \le K_p M_p + w(p_{\mathrm{big}}) - 1 + W_0 < q = w(d)$, so player $d$ is pivotal for every such pair:
   $$E_{\mathrm{old}} \;\ge\; \mathrm{rawBI}_{\mathrm{old}}(d) \;\ge\; 2 \cdot 2^{n_0 + r_{\mathrm{amp}}}. \tag{4}$$
   With $r_{\mathrm{amp}} = 2 n_0 + 12$, we have $4(5 n_0 + 28) < 2^{n_0 + 13}$ for all $n_0 \ge 0$ (base $n_0 = 0$: $112 < 8192$; step doubles RHS while adding $20$ to LHS). Combining (3)–(4) gives:
   $$I_{\mathrm{old}}\,\bigl|E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}}\bigr| \;\le\; 4(5 n_0 + 28)\,2^{2 n_0} \;<\; 2 \cdot 2^{3 n_0 + 12} \;\le\; E_{\mathrm{old}}. \tag{5}$$
   Since $I_{\mathrm{new}}(u) - 4 I_{\mathrm{old}} = \Delta_{\mathrm{BI}}(u) \in \mathbb{Z}$, (2) and (5) immediately give $\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) > \beta(\mathcal{G}, i)$ when $\Delta_{\mathrm{BI}}(u) \ge 1$ and $\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) < \beta(\mathcal{G}, i)$ when $\Delta_{\mathrm{BI}}(u) \le -1$.
   It remains to check the exact-tie case $\Delta_{\mathrm{BI}}(u) = 0$ (which occurs on NO instances of `E-MAJ-3SAT` with $c(\mathrm{bits}(t - 1)) = \theta$). By Report `#444` Lemma 2, $\Delta_{\mathrm{BI}}(u) = 0$ with $u_1 \ge 1$ forces $u = (2S - t,\, 2S + t,\, 8S)$ for some $t \in \{1, \dots, D\}$. For every $r \in [1, 4S]$, all five subsets $T \in \{\{1, 2\}, \{3\}, \{1, 3\}, \{2, 3\}, \{1, 2, 3\}\}$ satisfy $u(T) \ge 4S \ge r$, so $\#\{T : u(T) \ge r\} - 4 \ge 1$ and $\#\{T : u(T) < r\} - 4 = -(\#\{T : u(T) \ge r\} - 4) \le -1$. Since every $C \in \mathcal{V}$ has $|C| = K_p + 1 + c$ Type-U players and $n_{\mathrm{env}} - |C| = c + r_{\mathrm{amp}} + 1$ Type-L players (difference $K_p - r_{\mathrm{amp}} = 2$),
   $$E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}} = 2 \sum_{r=1}^{4S} \rho(r)\,\bigl(\#\{T : u(T) \ge r\} - 4\bigr) \;\ge\; 2\,|\mathcal{V}| \;\ge\; 2\,\rho(1) \;>\; 0,$$
   so (2) reads $0 > I_{\mathrm{old}}(E_{\mathrm{new}}(u) - 4 E_{\mathrm{old}}) > 0$, which is **FALSE**. Thus for every $u$ with $u_1 \ge 1$,
   $$\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) > \beta(\mathcal{G}, i) \;\Longleftrightarrow\; \Delta_{\mathrm{BI}}(u) > 0.$$

Combining Cases 1–3 with Report `#444` Lemma 2, there exists $u \in \mathbb{Z}_{\ge 0}^3$ summing to $W_0$ with $\sum_{h=1}^3 \beta(\mathcal{G}_{i \div 3}(u), i_h) > \beta(\mathcal{G}, i)$ **if and only if** $\exists x \in \{0, 1\}^k : c(x) > \theta$ (and every witnessing $u$ satisfies $u_1, u_2, u_3 \ge 1$, namely $(2S - t, 2S + t, 8S)$ for some $t \in \{1, \dots, D\}$ with $c(\mathrm{bits}(t - 1)) > \theta$). $\blacksquare$

---

## 4. What Is Not Established

- Fixed $m \ge 4$ (`NBI-m-BeneficialSplit`, binary weights), `NBI-2-BeneficialSplit` (binary weights), binary-encoded $m$, *JAIR* 2014's *"other power indices"* (e.g., Deegan–Packel, Coleman, Johnston), and non-WVG simple games.
- Lean formalization and independent peer review.
