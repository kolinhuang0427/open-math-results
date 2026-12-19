# $\mathsf{PP}$-Completeness of Normalized Banzhaf `BeneficialMerge` (`arXiv:1303.1691` §4, line 1491)

## 1. Definition and Main Theorem

For a weighted voting game (WVG) $\mathcal{G} = (w_1, \dots, w_n;\, q)$ with nonnegative binary-encoded integer weights $w_h \ge 0$ and quota $0 < q \le w(N)$, define player $h$'s **raw Banzhaf count** and **normalized Banzhaf index** by
$$\mathrm{rawBI}(\mathcal{G}, h) := \#\bigl\{C \subseteq N \setminus \{h\} : w(C) < q \le w(C) + w_h\bigr\}, \qquad \beta(\mathcal{G}, h) := \frac{\mathrm{rawBI}(\mathcal{G}, h)}{\sum_{j=1}^n \mathrm{rawBI}(\mathcal{G}, j)}.$$
(Since $0 < q \le w(N)$, every game has at least one pivotal player, so the denominator is strictly positive.)

- **$\mathrm{NBI}\text{-}\mathrm{BeneficialMerge}$:** Given a WVG $\mathcal{G} = (w_1, \dots, w_n;\, q)$ and a nonempty coalition $S \subseteq N$, is $\beta(\mathcal{G}_{\& S}, 1) > \sum_{h \in S} \beta(\mathcal{G}, h)$?

**Theorem 1.** *$\mathrm{NBI}\text{-}\mathrm{BeneficialMerge}$ is **$\mathsf{PP}$-complete under polynomial-time many-one reductions**, even for strictly positive weights and $|S| = 3$ with weights $(1, 1, 2)$.*

*(This resolves the beneficial-merging half of Rey–Rothe `arXiv:1303.1691v1` §4, lines 1491–1494 / *JAIR* 50:573–601, 2014, DOI `10.1613/jair.4293`.)*

---

## 2. Membership in $\mathsf{PP}$

Let $I_{\mathrm{new}} := \mathrm{rawBI}(\mathcal{G}_{\& S}, 1)$, $E_{\mathrm{new}} := \sum_{j \notin S} \mathrm{rawBI}(\mathcal{G}_{\& S}, j)$, $I_{\mathrm{old}} := \sum_{h \in S} \mathrm{rawBI}(\mathcal{G}, h)$, and $E_{\mathrm{old}} := \sum_{j \notin S} \mathrm{rawBI}(\mathcal{G}, j)$. Since $I_{\mathrm{new}} + E_{\mathrm{new}} > 0$ and $I_{\mathrm{old}} + E_{\mathrm{old}} > 0$, cross-multiplying yields:
$$\beta(\mathcal{G}_{\& S}, 1) > \sum_{h \in S} \beta(\mathcal{G}, h) \;\Longleftrightarrow\; I_{\mathrm{new}}\,E_{\mathrm{old}} > I_{\mathrm{old}}\,E_{\mathrm{new}}. \tag{1}$$
Each of $I_{\mathrm{new}}, E_{\mathrm{new}}, I_{\mathrm{old}}, E_{\mathrm{old}}$ is in $\mathsf{\#P}$ (as $\mathsf{\#P}$ is closed under polynomial sums). Because $\mathsf{\#P}$ is closed under multiplication, both $I_{\mathrm{new}} E_{\mathrm{old}}$ and $I_{\mathrm{old}} E_{\mathrm{new}}$ belong to $\mathsf{\#P}$, and deciding strict inequality between two $\mathsf{\#P}$ functions lies in $\mathsf{PP}$ (Faliszewski–Hemaspaandra 2009, Lemma 2.10; Rey–Rothe `1303.1691` §3). Hence $\mathrm{NBI}\text{-}\mathrm{BeneficialMerge} \in \mathsf{PP}$.

---

## 3. $\mathsf{PP}$-Hardness (Reduction from `MajSAT`)

Let $\phi(y_1, \dots, y_\ell)$ ($\ell \ge 1$) be an instance of `MajSAT` ($\mathsf{PP}$-complete): decide whether $\#\{y \in \{0, 1\}^\ell : \phi(y) = 1\} > 2^{\ell - 1}$.

### Step 1: Parity-breaking Tseitin 3-CNF $\Psi$
Introduce two fresh Boolean variables $b, g \in \{0, 1\}$ and define a polynomial-size circuit $C_\Psi(b, g, y)$ accepting iff:
- $b = 1$ and $\phi(y) = 1$ (with $g \in \{0, 1\}$ free), **or**
- $b = 0$ and either $g = 0$ (with $y$ free) or $(g = 1 \land y = 0^\ell)$.

Applying the standard parsimonious Tseitin transformation to $C_\Psi$ (and dropping tautological clauses / duplicate literals) produces a polynomial-size 3-CNF $\Psi(b, g, y, \mathrm{aux})$ with $V$ variables $v_1, \dots, v_V$ (with $v_1 = b$) and $K$ clauses $C_1, \dots, C_K$ (each of width $1$–$3$ with distinct variables) satisfying:
$$N_1 := \#\mathrm{SAT}\bigl(\Psi|_{b=1}\bigr) = 2\,\#\mathrm{SAT}(\phi), \qquad N_0 := \#\mathrm{SAT}\bigl(\Psi|_{b=0}\bigr) = 2^\ell + 1.$$
Because $N_1$ is **even** and $N_0$ is **odd**, $N_1 \ne N_0$ **always**, and
$$N_1 > N_0 \;\Longleftrightarrow\; 2\,\#\mathrm{SAT}(\phi) > 2^\ell + 1 \;\Longleftrightarrow\; \#\mathrm{SAT}(\phi) > 2^{\ell - 1}. \tag{2}$$

### Step 2: WVG Construction
Set $n_0 := 2V + 2K$, $M_A := 4 \cdot 7^{V + K}$, and $r := 2 n_0 + 10$. Construct the following strictly-positive-weight WVG $\mathcal{G}$ with $n_0 + r + 5$ players and quota $q$:
1. **Core players $A$ ($n_0 = 2V + 2K$ players, all even weights $< M_A$):**
   - For each variable $v_a$ ($1 \le a \le V$): two players of weights $t_a$ (for $v_a = 1$) and $f_a$ (for $v_a = 0$), each equal to
     $$4 \cdot \Bigl(7^{a - 1} + \sum_{\substack{1 \le c \le K \\ C_c \text{ satisfied by this literal}}} 7^{V + c - 1}\Bigr),$$
     plus **$+2$ added to $f_1$** (encoding $b = 0$).
   - For each clause $C_c$ ($1 \le c \le K$): two slack players of weights $4 \cdot 1 \cdot 7^{V + c - 1}$ and $4 \cdot 2 \cdot 7^{V + c - 1}$.
   Let $q_0 := \sum_{a=0}^{V-1} 1 \cdot 7^a + \sum_{c=0}^{K-1} 4 \cdot 7^{V + c}$. Note every base-$7$ column sums across all players in $A$ to at most $6 < 7$ (zero carries!), so $\sum_{a \in A} w_a \le 4(7^{V+K} - 1) + 2 = M_A - 2 < M_A$.
2. **Amplifier players $Z$ ($r$ players, all even weights):** $z_h := 2^h M_A$ for $h = 0, \dots, r - 1$.
3. **Gate player $p_{\mathrm{big}}$ (even weight):** $w(p_{\mathrm{big}}) := 2^r M_A$.
4. **Quota and veto player $d$ (both even):**
   $$q := p_{\mathrm{big}} + 4 q_0 + 4, \qquad w(d) := q.$$
5. **Merged coalition $S$ ($3$ players):** weights $(1, 1, 2)$, merging into a single player of weight $4$.

Clearly $0 < q = w(d) < w(N)$, every weight is a strictly positive integer of $O(V + K + r) = \mathrm{poly}(|\phi|)$ bits, and $\mathcal{G}, S$ are computable in polynomial time.

### Step 3: Exact Proof of Correctness
Let $N_{\mathrm{env}} := N \setminus S = A \cup Z \cup \{p_{\mathrm{big}}, d\}$ (so $|N_{\mathrm{env}}| = n_0 + r + 2$). Notice every weight in $N_{\mathrm{env}}$ and the quota $q$ are **even**.

1. **Exact characterization of $q - w(C) \in \{2, 4\}$ for $C \subseteq N_{\mathrm{env}}$:**
   - If $d \in C$, then $w(C) \ge q$, so $q - w(C) \le 0$.
   - If $d \notin C$ and $p_{\mathrm{big}} \notin C$, then $w(C) \le (2^r - 1) M_A + (M_A - 2) = 2^r M_A - 2 = p_{\mathrm{big}} - 2$, so $q - w(C) \ge 4 q_0 + 6 > 4$.
   - If $d \notin C$, $p_{\mathrm{big}} \in C$, and $C \cap Z \ne \emptyset$, then $w(C) \ge p_{\mathrm{big}} + M_A > p_{\mathrm{big}} + 4 q_0 + 4 = q$ (since $q_0 \le 7^{V+K} - 1 \implies 4 q_0 + 4 \le 4 \cdot 7^{V+K} = M_A$, and note $q_0$ has digit $1 < 6$ in column $0$ so $4 q_0 + 4 < M_A$), so $q - w(C) < 0$.
   - If $d \notin C$, $p_{\mathrm{big}} \in C$, and $C \cap Z = \emptyset$, write $C_A := C \cap A$. Then $q - w(C) = 4 q_0 + 4 - w(C_A)$. Because $w(C_A) \equiv 2\mathbf{1}[f_1 \in C_A] \pmod 4$, we have:
     - $q - w(C) = 4 \iff w(C_A) = 4 q_0$ (exact base-$7$ zero-carry encoding of $\Psi|_{b=1}$, count **$N_1$**);
     - $q - w(C) = 2 \iff w(C_A) = 4 q_0 + 2$ (exact base-$7$ zero-carry encoding of $\Psi|_{b=0}$, count **$N_0$**).

   (Indeed, in base $7$ every variable column sums to $2 < 7$ and every clause column sums to at most $3 + 1 + 2 = 6 < 7$; choosing $1$ of $\{t_a, f_a\}$ per variable gives an assignment $\alpha$, and $\{1, 2\}$ hits each of $\{1, 2, 3\}$ uniquely and misses $4$, so $\alpha$ satisfies every clause with a unique slack choice.)

2. **Exact value of $4 I_{\mathrm{new}} - I_{\mathrm{old}}$:**
   Since $q$ and every $w(C)$ ($C \subseteq N_{\mathrm{env}}$) are even, writing $q - w(C) = 2k$:
   - In $\mathcal{G}_{\& S}$ (merged weight $4$), the merged player is pivotal iff $1 \le 2k \le 4 \iff k \in \{1, 2\}$, so $I_{\mathrm{new}} = N_0 + N_1$ and $4 I_{\mathrm{new}} = 4 N_0 + 4 N_1$.
   - In $\mathcal{G}$ ($S = \{1, 1, 2\}$), direct tally over all $8$ subsets $T \subseteq S$ shows:
     - At $r' = 2$ ($k = 1$): player $s_1 = 1$ pivotal for $T = \{s_2\}$ ($1$), $s_2 = 1$ for $T = \{s_1\}$ ($1$), $s_3 = 2$ for $T \in \{\emptyset, \{s_1\}, \{s_2\}\}$ ($3$): total **$5$**.
     - At $r' = 4$ ($k = 2$): $s_1$ pivotal for $T = \{s_2, s_3\}$ ($1$), $s_2$ for $T = \{s_1, s_3\}$ ($1$), $s_3$ for $T = \{s_1, s_2\}$ ($1$): total **$3$**.
     (Check: for $S = (1, 1, 2)$, the $8$ subset sums are $0, 1, 1, 2, 2, 3, 3, 4$; the edge counts at $r' = 2$ are $5$ and at $r' = 4$ are $3$.)
     Hence $I_{\mathrm{old}} = 5 N_0 + 3 N_1 \le 5 \cdot 2^{n_0}$, and
     $$4 I_{\mathrm{new}} - I_{\mathrm{old}} \;=\; (4 N_0 + 4 N_1) - (5 N_0 + 3 N_1) \;=\; \mathbf{N_1 - N_0}. \tag{3}$$

3. **Bounding $|4 E_{\mathrm{new}} - E_{\mathrm{old}}|$ vs. $E_{\mathrm{old}}$:**
   Rewrite (1) identically as
   $$\beta(\mathcal{G}_{\& S}, 1) > \sum_{h \in S} \beta(\mathcal{G}, h) \;\Longleftrightarrow\; (4 I_{\mathrm{new}} - I_{\mathrm{old}})\,E_{\mathrm{old}} > I_{\mathrm{old}}\,(4 E_{\mathrm{new}} - E_{\mathrm{old}}). \tag{4}$$
   Fix any $j \in N_{\mathrm{env}}$ and any $C' \subseteq N_{\mathrm{env}} \setminus \{j\}$. Since $q, w(C'), w_j$ are all even and $0 \le u(T) \le 4$:
   - $\mathbf{1}[w(C') + u(T) < q] = \mathbf{1}[w(C') < q]$ for **all** $T \subseteq S$ whenever $w(C') \notin \{q - 4, q - 2\}$ (and likewise for the merged subset $\{0, 4\}$);
   - $\mathbf{1}[w(C') + u(T) + w_j \ge q] = \mathbf{1}[w(C') + w_j \ge q]$ for **all** $T \subseteq S$ whenever $w(C') + w_j \notin \{q - 4, q - 2\}$ (and likewise for $\{0, 4\}$).
   Therefore player $j$ contributes a nonzero difference to $4\,\mathrm{rawBI}_{\mathrm{new}}(j) - \mathrm{rawBI}_{\mathrm{old}}(j)$ **only** on coalitions $C' \subseteq N_{\mathrm{env}} \setminus \{j\}$ with $w(C') \in \{q - 4, q - 2\}$ or $w(C' \cup \{j\}) \in \{q - 4, q - 2\}$. Since $w_j \ge 4$ for every $j \in N_{\mathrm{env}}$, these two families of $C'$ are disjoint and inject into $\{C \subseteq N_{\mathrm{env}} : w(C) \in \{q - 4, q - 2\}\}$ (via $C' \mapsto C'$ with $j \notin C$ and $C' \mapsto C' \cup \{j\}$ with $j \in C$, respectively), which has total cardinality $N_0 + N_1$. Moreover, each such $C'$ contributes in $[-3, 3] \subseteq [-4, 4]$ (explicitly: if $w(C') = q - 4$ and $w(C' \cup \{j\}) \ge q$ then $4 - 7 = -3$; if $w(C') = q - 2$ and $w(C' \cup \{j\}) \ge q$ then $4 - 3 = +1$; if $w(C' \cup \{j\}) = q - 4$ then $4 - 1 = +3$; if $w(C' \cup \{j\}) = q - 2$ then $4 - 5 = -1$; and if $w(C') = q - 4, w(C' \cup \{j\}) = q$ it is also $4 - 7 = -3$; note $w(C') = q - 6, w(C' \cup \{j\}) = q - 2$ gives $4 - 5 = -1$). Hence
   $$\bigl|4\,\mathrm{rawBI}_{\mathrm{new}}(j) - \mathrm{rawBI}_{\mathrm{old}}(j)\bigr| \;\le\; 4(N_0 + N_1) \;\le\; 4 \cdot 2^{n_0},$$
   and summing over all $|N_{\mathrm{env}}| = n_0 + r + 2$ players yields
   $$\bigl|4 E_{\mathrm{new}} - E_{\mathrm{old}}\bigr| \;\le\; 4(n_0 + r + 2)\,2^{n_0}. \tag{5}$$
   On the other hand, whenever $d \notin C'$, $p_{\mathrm{big}} \notin C'$, and $T \subseteq S$ is arbitrary ($2^{n_0 + r} \cdot 8$ choices), we have $w(C') + u(T) \le (p_{\mathrm{big}} - 2) + 4 = p_{\mathrm{big}} + 2 < q = w(d)$ (since $q_0 \ge 1$), so player $d$ is pivotal for every such coalition! Therefore
   $$E_{\mathrm{old}} \;\ge\; \mathrm{rawBI}_{\mathrm{old}}(d) \;\ge\; 8 \cdot 2^{n_0 + r}. \tag{6}$$
   With $r = 2 n_0 + 10$ (so $n_0 + r + 2 = 3 n_0 + 12$ and $2^{n_0 + 10} > 5(3 n_0 + 12)$ for all $n_0 \ge 0$, since at $n_0 = 0$: $1024 > 60$, and incrementing $n_0$ doubles the LHS while adding $15$ to the RHS), combining (5)–(6) with $I_{\mathrm{old}} \le 5 \cdot 2^{n_0}$ gives:
   $$I_{\mathrm{old}}\,\bigl|4 E_{\mathrm{new}} - E_{\mathrm{old}}\bigr| \;\le\; 20(3 n_0 + 12)\,2^{2 n_0} \;<\; 8 \cdot 2^{3 n_0 + 10} \;\le\; E_{\mathrm{old}}. \tag{7}$$

   Since $N_1 - N_0 \in \mathbb{Z} \setminus \{0\}$ (parity separation!), we have $|4 I_{\mathrm{new}} - I_{\mathrm{old}}| = |N_1 - N_0| \ge 1$, so by (3), (4), and (7):
   - If $N_1 > N_0$, then $(4 I_{\mathrm{new}} - I_{\mathrm{old}}) E_{\mathrm{old}} \ge E_{\mathrm{old}} > I_{\mathrm{old}} |4 E_{\mathrm{new}} - E_{\mathrm{old}}| \ge I_{\mathrm{old}}(4 E_{\mathrm{new}} - E_{\mathrm{old}})$.
   - If $N_1 < N_0$, then $(4 I_{\mathrm{new}} - I_{\mathrm{old}}) E_{\mathrm{old}} \le -E_{\mathrm{old}} < -I_{\mathrm{old}} |4 E_{\mathrm{new}} - E_{\mathrm{old}}| \le I_{\mathrm{old}}(4 E_{\mathrm{new}} - E_{\mathrm{old}})$.

   By (2), $\beta(\mathcal{G}_{\& S}, 1) > \sum_{h \in S} \beta(\mathcal{G}, h) \iff \#\mathrm{SAT}(\phi) > 2^{\ell - 1}$. $\blacksquare$

---

## 4. What Is Not Established

- $\mathrm{NBI}\text{-}\mathrm{BeneficialMerge}$ restricted to **equal-weight** coalitions $S = (1, 1, 1)$ (here $S = (1, 1, 2)$).
- $\mathsf{NP}^{\mathsf{PP}}$-completeness of $\mathrm{NBI}\text{-}\mathrm{BeneficialSplit}$ (note: reversing the merge $(4) \to (1, 1, 2)$ and swapping $b = 0, 1$ immediately proves $\mathsf{PP}$-hardness when split weights are given, and the exact same amplifier trick adapts to `NBI-BeneficialSplit` as a separate target).
- Lean formalization and independent peer review.
