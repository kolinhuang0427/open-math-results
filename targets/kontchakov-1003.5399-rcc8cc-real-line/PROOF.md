# Proof: $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ Are $\mathrm{NP}$-Complete

**Target:** Kontchakov, Pratt-Hartmann, Wolter, and Zakharyaschev, *"Spatial logics with connectedness predicates"*, *Logical Methods in Computer Science* **6**(3:7):1–43, 2010 (`doi:10.2168/LMCS-6(3:7)2010`, `https://lmcs.episciences.org/1229/pdf`, `CC-BY-ND 2.0`, byte-identical to `arXiv:1003.5399v3`), §6 p. 37, Corollary 6.7 p. 40, and Table 1 p. 41.

**Prior-art note:** Kontchakov, Pratt-Hartmann, and Zakharyaschev (*Artificial Intelligence* 217:43–75, 2014; `doi:10.1016/j.artint.2014.07.012`, paywalled/unopened from our environment) treat $\mathcal{RCC}\text{-}8$ with the single connectedness predicate $c$ in Euclidean spaces, with search snippets reporting $\mathrm{NP}$-completeness of $\mathcal{RCC}\text{-}8^c$ over $\mathrm{RC}^+(\mathbb{R})$. Our main result (**Theorem 1**) settles the strictly richer component-counting logic $\mathcal{RCC}\text{-}8cc$ over $\mathrm{RC}(\mathbb{R})$ with $k \ge 1$ encoded in **binary** — showing $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$, hence $\mathrm{NP}$-complete — with $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ falling out immediately as **Corollary 2** (under all empty-set conventions). The third open problem in Corollary 6.7 (VoR p. 40), $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, is **not** claimed here.

---

## Main Results

**Theorem 1.** *The satisfiability problem $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$, where the component-counting predicates $c^{\le k}$ ($k \ge 1$) have $k$ encoded in binary, is $\mathrm{NP}$-complete. The same holds when $k$ is encoded in unary, and when variables are restricted to non-empty regular closed sets $\mathrm{RC}^+(\mathbb{R})$.*

**Corollary 2.** *The satisfiability problem $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ is $\mathrm{NP}$-complete (under either convention $c(\emptyset) = \mathrm{true}$ or $c(\emptyset) = \mathrm{false}$, and over $\mathrm{RC}^+(\mathbb{R})$).*

*Proof of $\mathrm{NP}$-hardness.* Already established in Corollary 6.7 (VoR §6, p. 40), since $\mathrm{Sat}(\mathcal{RCC}\text{-}8, \mathrm{RC}(\mathbb{R}))$ is $\mathrm{NP}$-hard and $\mathcal{RCC}\text{-}8 \subseteq \mathcal{RCC}\text{-}8c \subseteq \mathcal{RCC}\text{-}8cc$. (Unary $k$ is a restriction of binary $k$; non-emptiness is expressible by $\neg \mathsf{DC}(r, r)$, §2, VoR p. 8.)

It remains to prove $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$.

---

## 1. Preliminaries and Atomic Reduction

Let $\varphi$ be an $\mathcal{RCC}\text{-}8cc$-formula of bit-length $n = |\varphi|$ over variables $r_1, \dots, r_{m_0}$, formed as a Boolean combination of atoms $\mathsf{DC}(r_a, r_b)$, $\mathsf{EC}(r_a, r_b)$, $\mathsf{PO}(r_a, r_b)$, $\mathsf{EQ}(r_a, r_b)$, $\mathsf{TPP}(r_a, r_b)$, $\mathsf{NTPP}(r_a, r_b)$, and $c^{\le k}(r_a)$ ($k \ge 1$ in binary; $c(r_a) := c^{\le 1}(r_a)$). Denote $\mathcal{R}_7 := \{\mathsf{DC}, \mathsf{EC}, \mathsf{PO}, \mathsf{TPP}, \mathsf{TPP}^{-1}, \mathsf{NTPP}, \mathsf{NTPP}^{-1}\}$.

For any $X \in \mathrm{RC}(\mathbb{R})$ (so $X = \overline{\mathrm{int}(X)}$), note:
1. If $X \neq \emptyset$, then $\mathrm{int}(X) \neq \emptyset$, and $X$ has at least one connected component.
2. For any $X, Y \in \mathrm{RC}(\mathbb{R})$: if $Y \setminus X \neq \emptyset$, then $\mathrm{int}(Y) \setminus X \neq \emptyset$ (because $\mathbb{R} \setminus X$ is an open neighborhood of any point in $Y \setminus X$, and $Y = \overline{\mathrm{int}(Y)}$).
3. From §2, eq. (2.2) (VoR p. 8), atoms mentioning $\emptyset$ evaluate deterministically: $\mathsf{DC}(\emptyset, Y) = \mathrm{true}$, $\mathsf{EC}(\emptyset, Y) = \mathsf{PO}(\emptyset, Y) = \mathsf{TPP}(\emptyset, Y) = \mathsf{TPP}(X, \emptyset) = \mathsf{NTPP}(X, \emptyset) = \mathrm{false}$, $\mathsf{EQ}(\emptyset, Y) \iff Y = \emptyset$, and $\mathsf{NTPP}(\emptyset, Y) \iff Y \neq \emptyset$. For $c^{\le k}(\emptyset)$ ($k \ge 1$): whether $\emptyset$ is assigned $0$ components (standard topology) or $1$ component (parenthetical wording in §3, VoR p. 12), both $0 \le k$ and $1 \le k$ hold, so $c^{\le k}(\emptyset) = \mathrm{true}$. (For $\mathcal{RCC}\text{-}8c$ under an alternative convention $c(\emptyset) = \mathrm{false}$, we simply replace the check on $c(\emptyset)$ by $\mathrm{false}$.)
4. On non-empty $X, Y \in \mathrm{RC}(\mathbb{R})$, the 8 relations $\mathcal{R}_7 \cup \{\mathsf{EQ}\}$ are mutually exclusive and jointly exhaustive, with $\mathsf{EQ}(X, X) = \mathrm{true}$ and $R(X, X) = \mathrm{false}$ for all $R \in \mathcal{R}_7$.

**Step 0 (Atomic normal form).** An $\mathrm{NP}$ verifier nondeterministically guesses:
- A truth assignment $\sigma$ to all atomic formulas occurring in $\varphi$ such that $\sigma(\varphi) = \mathrm{true}$ (checked in polynomial time).
- A subset $E_0 \subseteq \{1, \dots, m_0\}$ of variables interpreted as $\emptyset$. Verify every atom in $\varphi$ mentioning a variable in $E_0$ matches item 3 above (for $\mathrm{RC}^+(\mathbb{R})$, require $E_0 = \emptyset$).
- Let $V_0 = \{1, \dots, m_0\} \setminus E_0$. If $V_0 = \emptyset$, accept immediately (setting $r_a^{\mathfrak{M}} = \emptyset$ for all $a$ satisfies $\varphi$).
- Otherwise, guess an equivalence relation $\sim$ on $V_0$ and let $V = V_0 / {\sim}$ with $m = |V| \ge 1$.
- For every ordered pair of distinct elements $(i, j)$ in $V$, guess a relation $R_{i,j} \in \mathcal{R}_7$ with $R_{j,i} = R_{i,j}^{-1}$ (where symmetric relations satisfy $R^{-1} = R$). Verify all $\sigma$-values of $\mathcal{RCC}\text{-}8$ atoms on $V_0$: for $a \sim b$, $\mathsf{EQ}(r_a, r_b)$ is true and all other predicates are false; for $a \not\sim b$, $\mathsf{EQ}(r_a, r_b)$ is false and predicate $P(r_a, r_b)$ is true iff $R_{[a],[b]} = P$.
- Define $i \subsetneq j \iff R_{i,j} \in \{\mathsf{TPP}, \mathsf{NTPP}\}$, and let $\subseteq$ be the reflexive closure of $\subsetneq$. Verify:
  1. $\subsetneq$ is a strict partial order (irreflexive, asymmetric, transitive) on $V$;
  2. for all $i, j \in V$ with $R_{i,j} \in \{\mathsf{DC}, \mathsf{EC}\}$, there is no $w \in V$ with $w \subseteq i$ and $w \subseteq j$.
- Let $K := \max(\{1\} \cup \{k : c^{\le k} \text{ occurs in } \varphi\})$ (so $\log_2 K \le n$). For each $i \in V$, aggregate all constraints $c^{\le k}(r_a)$ ($\# \le k$) and $\neg c^{\le k}(r_a)$ ($\# \ge k + 1$) over $a \in i$ into an interval $[\ell_i, u_i]$ with $\ell_i \in \{1, \dots, K + 1\}$ and $u_i \in \{1, \dots, K\} \cup \{\infty\}$ (starting from $[1, \infty]$). Reject if $\ell_i > u_i$ for any $i \in V$.

For $X \subseteq V$ and $i \in V$, write $\mathrm{up}(X) := \{j \in V : \exists u \in X,\, u \subseteq j\}$ and $\mathrm{down}(i) := \{j \in V : j \subseteq i\}$. Call $S \subseteq V$ a **valid full state** if:
- (FS1) $S$ is upward-closed under $\subseteq$ (i.e. $u \in S,\, u \subseteq v \implies v \in S$);
- (FS2) no $u, v \in S$ satisfy $R_{u,v} \in \{\mathsf{DC}, \mathsf{EC}\}$.

Call an ordered pair $(S, S')$ of valid full states a **valid step** if:
- (VS1) no $u \in S$ and $v \in S'$ satisfy $R_{u,v} = \mathsf{DC}$ (nor symmetrically $u \in S', v \in S$);
- (VS2) for all $u, v \in V$ with $R_{u,v} = \mathsf{NTPP}$, if $u \in S \cup S'$ then $v \in S \cap S'$.

Note that $\emptyset$ is a valid full state, (FS1)–(FS2) are closed under arbitrary intersections and under subsets preserving (FS1), (VS1)–(VS2) are closed under arbitrary intersections of valid steps (i.e., if $(S_1, S'_1)$ and $(S_2, S'_2)$ are valid steps then so is $(S_1 \cap S_2, S'_1 \cap S'_2)$), and (VS1)–(VS2) are symmetric in $(S, S')$.

---

## 2. The Polynomial-Size $\mathrm{NP}$ Certificate

Given an accepted Step-0 configuration $(V, R, (\ell_i, u_i)_{i \in V})$ with $m = |V| \ge 1$, the verifier guesses a certificate $\mathcal{C}$ consisting of:

1. **Finite/infinite partition:** A partition $V = F \sqcup I_\infty$ such that $u_i = \infty$ for all $i \in I_\infty$ (and $\ell_i \le u_i$ for all $i \in F$, already checked in Step 0).
2. **Witness count and boundary germs:**
   - An integer $N$ with $1 \le N \le 2m^2$.
   - Two pairs $(A_0, A_0^{\text{osc}})$ and $(B_N, B_N^{\text{osc}})$ of subsets of $V$ (representing the germs at $-\infty^+$ and $+\infty^-$).
   - For each $t \in \{1, \dots, N\}$, two pairs $(L_t^{\text{all}}, L_t^{\text{osc}})$ and $(R_t^{\text{all}}, R_t^{\text{osc}})$ of subsets of $V$ (representing the left and right germs at witness point $p_t$).
   - Define for each $t \in \{1, \dots, N\}$:
     $$P_t := L_t^{\text{all}} \cup L_t^{\text{osc}} \cup R_t^{\text{all}} \cup R_t^{\text{osc}}, \qquad I_t := L_t^{\text{all}} \cap R_t^{\text{all}}.$$
3. **Boundary-germ axioms:** Every pair $(X^{\text{all}}, X^{\text{osc}}) \in \{(A_0, A_0^{\text{osc}}), (B_N, B_N^{\text{osc}})\} \cup \{(L_t^{\text{all}}, L_t^{\text{osc}}), (R_t^{\text{all}}, R_t^{\text{osc}}) : 1 \le t \le N\}$ must satisfy:
   - (BG1) $X^{\text{all}} \cap X^{\text{osc}} = \emptyset$ and $X^{\text{osc}} \subseteq I_\infty$;
   - (BG2) both $X^{\text{all}}$ and $X^{\text{all}} \cup X^{\text{osc}}$ are upward-closed under $\subseteq$;
   - (BG3) no $u \in X^{\text{all}}$ and $v \in X^{\text{all}} \cup X^{\text{osc}}$ satisfy $R_{u,v} \in \{\mathsf{DC}, \mathsf{EC}\}$.
   *(Note: (BG2)–(BG3) imply in particular that $X^{\text{all}}$ is a valid full state.)*
4. **Point axioms:** For every $t \in \{1, \dots, N\}$:
   - (PT1) no $u, v \in P_t$ satisfy $R_{u,v} = \mathsf{DC}$;
   - (PT2) for all $u, v \in V$ with $R_{u,v} = \mathsf{NTPP}$, if $u \in P_t$ then $v \in I_t$.
5. **Witness coverage:**
   - (WC1) For every $i \in V$: $\exists t \in \{1, \dots, N\}$ with $i \in I_t$.
   - (WC2) For every $a, b \in V$ with $R_{a,b} = \mathsf{PO}$: $\exists t_1, t_2, t_3 \in \{1, \dots, N\}$ with ($a, b \in I_{t_1}$), ($a \in I_{t_2},\, b \notin P_{t_2}$), and ($b \in I_{t_3},\, a \notin P_{t_3}$).
   - (WC3) For every $a, b \in V$ with $R_{a,b} = \mathsf{EC}$: $\exists t \in \{1, \dots, N\}$ with $a, b \in P_t$.
   - (WC4) For every $a, b \in V$ with $R_{a,b} = \mathsf{TPP}$: $\exists t_1, t_2 \in \{1, \dots, N\}$ with ($a \in P_{t_1},\, b \notin I_{t_1}$) and ($b \in I_{t_2},\, a \notin P_{t_2}$).
   - (WC5) For every $a, b \in V$ with $R_{a,b} = \mathsf{NTPP}$: $\exists t \in \{1, \dots, N\}$ with $b \in I_t$ and $a \notin P_t$.
   - (WC6) For every $i \in I_\infty$:
     $$i \in A_0^{\text{osc}} \cup B_N^{\text{osc}} \cup \bigcup_{t=1}^N \bigl(L_t^{\text{osc}} \cup R_t^{\text{osc}}\bigr).$$
6. **Skeleton walks:** For each $t \in \{0, \dots, N\}$, a sequence $\widetilde{W}_t = (U_{t,0}, U_{t,1}, \dots, U_{t,s_t})$ of subsets of $V$ ($s_t \ge 0$) such that:
   - (SW1) $\sum_{t=0}^N (s_t + 1) \le (2m + 1)(N + 1 + m)$;
   - (SW2) $U_{0,0} = A_0$, $U_{t,0} = R_t^{\text{all}}$ ($1 \le t \le N$), $U_{t,s_t} = L_{t+1}^{\text{all}}$ ($0 \le t \le N - 1$), and $U_{N,s_N} = B_N$;
   - (SW3) every $U_{t,p}$ is a valid full state, and every consecutive pair $(U_{t,p}, U_{t,p+1})$ ($0 \le p < s_t$) is a valid step.
7. **Binary bump counts:** For each $i \in F$, an integer $x_i \in \{0, \dots, K + 1\}$ encoded in binary, such that:
   - (BC1) if $x_i > 0$, then there exist $t \in \{0, \dots, N\}$ and $p \in \{0, \dots, s_t - 1\}$ with $i \in U_{t,p} \setminus U_{t,p+1}$ (a *seed exit* for $i$).
8. **Exact component-count check:** For every $i \in F$, define
   $$\tilde{c}_i := \mathbf{1}[i \in A_0] + \sum_{t=1}^N \mathbf{1}[i \in R_t^{\text{all}} \setminus L_t^{\text{all}}] + \sum_{t=0}^N \bigl|\{p \in \{0, \dots, s_t - 1\} : i \in U_{t,p+1} \setminus U_{t,p}\}\bigr|,$$
   and verify $\ell_i \le \tilde{c}_i + x_i \le u_i$.

**Polynomial size and verification time.** Since $m \le n$, $\log_2 K \le n$, and $N \le 2m^2$, the total number of states in $\widetilde{W}_0, \dots, \widetilde{W}_N$ is at most $(2m + 1)(2m^2 + m + 1) = O(m^3)$, each represented in $m$ bits ($O(m^4)$ bits total). Each $x_i$ uses $O(\log K) = O(n)$ bits ($O(mn)$ bits total). Every condition (BG1)–(BG3), (PT1)–(PT2), (WC1)–(WC6), (SW1)–(SW3), (BC1), and the exact integer check $\ell_i \le \tilde{c}_i + x_i \le u_i$ (note $\tilde{c}_i \le N + 1 + \sum_t s_t = O(m^3)$) is deterministically verifiable in time polynomial in $n$.

---

## 3. Structural Lemmas

**Lemma 1 (Peeling and unpeeling).** *Let $X \subsetneq Y \subseteq V$ be valid full states.*
1. *(Peeling)* *Let $Y \setminus X = \{a_1, \dots, a_d\}$ be listed in a topological order of $\subsetneq$ (so $a_p \subsetneq a_q \implies p < q$), and set $Z_r := Y \setminus \{a_1, \dots, a_r\}$ for $0 \le r \le d$. Then $(Z_0, Z_1, \dots, Z_d)$ is a sequence of valid full states from $Y$ to $X$ in which every consecutive pair $(Z_{r-1}, Z_r)$ is a valid step, and $Z_r \subsetneq Z_{r-1}$ (so no variable enters, i.e., $Z_r \setminus Z_{r-1} = \emptyset$).*
2. *(Unpeeling)* *The reverse sequence $(Z_d, Z_{d-1}, \dots, Z_0)$ is a valid walk from $X$ to $Y$ in which no variable exits, each $a \in Y \setminus X$ enters exactly once, and no variable outside $Y \setminus X$ enters.*

*Proof.* (1) Each $Z_r \subseteq Y$ inherits (FS2) from $Y$. For (FS1), let $u \in Z_r$ and $u \subsetneq v$. Since $u \in Y$ and $Y$ is upward-closed, $v \in Y$. If $v = a_q$ with $q \le r$, then $u \notin X$ (else $X$ upward-closed gives $a_q \in X$), so $u = a_p$ with $p > r \ge q$, contradicting $a_p \subsetneq a_q \implies p < q$. Thus $v \in Z_r$. For step $(Z_{r-1}, Z_r)$: (VS1) follows from (FS2) of $Z_{r-1}$ since $Z_r \subseteq Z_{r-1}$. For (VS2), let $R_{u,v} = \mathsf{NTPP}$ (so $u \subsetneq v$) and $u \in Z_{r-1} \cup Z_r = Z_{r-1}$. Since $Z_{r-1}$ is upward-closed, $v \in Z_{r-1}$. We cannot have $v = a_r$: if $u \in X$, then $a_r \in X$ (contradiction); if $u = a_p$ with $p \ge r$, then $a_p \subsetneq a_r$ gives $p < r$ (contradiction). Hence $v \in Z_r = Z_{r-1} \cap Z_r$. Finally, $Z_r = Z_{r-1} \setminus \{a_r\} \subsetneq Z_{r-1}$.

(2) Immediate by symmetry of (VS1)–(VS2), since $Z_{r-1} \setminus Z_r = \{a_r\}$ are pairwise distinct and partition $Y \setminus X$. $\square$

*(Convention: when $X = Y$, both peeling and unpeeling emit the single-state walk $(X)$ with $0$ steps and $0$ entries.)*

**Lemma 2 (Multi-bump insertion at a shared seed exit).** *Let $(S', S'')$ be a valid step between valid full states, let $D \subseteq F \cap (S' \setminus S'')$, and let $x_i \ge 1$ be integers for each $i \in D$. Then there exists a finite sequence of valid full states $(T_0, T_1, \dots, T_L)$ with $T_0 = S'$ and $T_L = S''$ such that every consecutive pair $(T_p, T_{p+1})$ is a valid step, and for every $k \in V$,*
$$\bigl|\{p < L : k \in T_{p+1} \setminus T_p\}\bigr| = \mathbf{1}[k \in S'' \setminus S'] + \begin{cases} x_k & \text{if } k \in D, \\ 0 & \text{if } k \notin D. \end{cases}$$

*Proof.* Order $D = \{i_1, \dots, i_d\}$ so that $i_a \subsetneq i_b \implies a < b$. Initialize $R_0 := S'$. For $a = 1, \dots, d$:
- Set $H_a := R_{a-1} \setminus \mathrm{down}(i_a)$.
  - $H_a$ is a valid full state: (FS2) is inherited from $R_{a-1} \subseteq S'$; for (FS1), if $u \in H_a$ and $u \subsetneq v$, then $v \in R_{a-1}$ and $v \notin \mathrm{down}(i_a)$ (else $u \subsetneq v \subseteq i_a$ gives $u \in \mathrm{down}(i_a)$).
  - By induction $R_{a-1} = S' \setminus \bigcup_{b=1}^{a-1} \mathrm{down}(i_b)$. We have $i_a \in R_{a-1}$ because $i_a \in S'$ and $i_a \subseteq i_b$ for $b < a$ is forbidden by the ordering (and $i_a \neq i_b$).
  - $H_a \cup \{i_a\}$ is a valid full state: $H_a \cup \{i_a\} \subseteq R_{a-1} \subseteq S'$ gives (FS2); for (FS1), if $i_a \subsetneq v$, then $v \in R_{a-1}$ (since $i_a \in R_{a-1}$) and $v \notin \mathrm{down}(i_a)$ (irreflexivity), so $v \in H_a$.
  - Therefore $H_a \subsetneq H_a \cup \{i_a\}$ are valid full states differing in the single element $i_a$, so $(H_a, H_a \cup \{i_a\})$ and $(H_a \cup \{i_a\}, H_a)$ are valid steps by Lemma 1.
- Append: peel $R_{a-1} \to H_a$ ($0$ entries for all $k \in V$), then repeat the 2-step bump $H_a \to H_a \cup \{i_a\} \to H_a$ exactly $x_{i_a}$ times ($x_{i_a}$ entries for $i_a$, and $0$ entries for all $k \neq i_a$). Set $R_a := H_a$.

After step $d$, we have $R_d = S' \setminus \bigcup_{a=1}^d \mathrm{down}(i_a)$. We claim $S' \cap S'' \subseteq R_d$: if $u \in S' \cap S''$ satisfied $u \subseteq i_a$ for some $a$, then upward-closure of $S''$ would force $i_a \in S''$, contradicting $i_a \in S' \setminus S''$. Note also that $S' \cap S''$ is a valid full state (intersection of valid full states). Append: peel $R_d \to S' \cap S''$ ($0$ entries for all $k \in V$), then unpeel $S' \cap S'' \to S''$ (exactly $1$ entry for each $k \in S'' \setminus (S' \cap S'') = S'' \setminus S'$, and $0$ entries for all other $k \in V$). Concatenating all segments (omitting duplicate endpoints at joins) yields the desired walk. $\square$

**Lemma 3 (Oscillation step).** *Let $(X^{\text{all}}, X^{\text{osc}})$ satisfy (BG1)–(BG3), and let $q \in X^{\text{osc}}$. Set $\alpha_q := X^{\text{all}} \cup \mathrm{up}(\{q\})$. Then:*
1. *$X^{\text{all}} \subsetneq \alpha_q \subseteq X^{\text{all}} \cup X^{\text{osc}}$;*
2. *$\alpha_q$ is a valid full state;*
3. *$\alpha_q \cap F = X^{\text{all}} \cap F$.*

*Proof.* (1) $q \in X^{\text{osc}}$ implies $q \notin X^{\text{all}}$ by (BG1), so $X^{\text{all}} \subsetneq \alpha_q$. Since $X^{\text{all}} \cup X^{\text{osc}}$ is upward-closed by (BG2) and contains $q$, $\mathrm{up}(\{q\}) \subseteq X^{\text{all}} \cup X^{\text{osc}}$, giving $\alpha_q \subseteq X^{\text{all}} \cup X^{\text{osc}}$.

(2) $\alpha_q$ is a union of two upward-closed sets, hence satisfies (FS1). For (FS2), take $u, v \in \alpha_q$: if at least one lies in $X^{\text{all}}$, then the other lies in $X^{\text{all}} \cup X^{\text{osc}}$ by (1), so $R_{u,v} \notin \{\mathsf{DC}, \mathsf{EC}\}$ by (BG3); if both lie in $\mathrm{up}(\{q\})$, then $q$ is a common $\subseteq$-lower bound in $V$, so $R_{u,v} \notin \{\mathsf{DC}, \mathsf{EC}\}$ by Step 0(2).

(3) If $f \in \alpha_q \cap F$, then by (1) $f \in X^{\text{all}} \cup X^{\text{osc}}$; since $X^{\text{osc}} \subseteq I_\infty$ by (BG1) and $F \cap I_\infty = \emptyset$, we have $f \in X^{\text{all}}$. $\square$

---

## 4. Soundness (Certificate $\implies$ Model over $\mathrm{RC}(\mathbb{R})$)

Assume $\mathcal{C}$ is an accepted certificate. For each $i \in F$ with $x_i > 0$, choose one seed exit $(t, p)$ in $\widetilde{W}_t$ with $i \in U_{t,p} \setminus U_{t,p+1}$ (guaranteed by (BC1)) and assign $i$ to $(t, p)$. For each $t \in \{0, \dots, N\}$, replace each step $(U_{t,p}, U_{t,p+1})$ that has a non-empty assigned set $D_{t,p} \subseteq F \cap (U_{t,p} \setminus U_{t,p+1})$ by the walk given by Lemma 2, leaving all other steps untouched. Call the resulting finite walk $W_t^{\text{real}} = (V_{t,0}, \dots, V_{t,r_t})$. Notice:
- $V_{t,0} = U_{t,0}$ and $V_{t,r_t} = U_{t,s_t}$;
- every $V_{t,p}$ is a valid full state and every $(V_{t,p}, V_{t,p+1})$ is a valid step;
- for every $i \in F$, the total number of entries of $i$ across $W_0^{\text{real}}, \dots, W_N^{\text{real}}$ increases by exactly $x_i$.

Now construct a family $\mathcal{T}$ of closed subintervals (and two closed half-lines) with pairwise disjoint interiors covering $\mathbb{R} \setminus \{1, \dots, N\}$, each labeled by a valid full state $U_J \subseteq V$, as follows:

1. **Oscillation zones at $\{1, \dots, N\}$:** For each $t \in \{1, \dots, N\}$:
   - On $(t, t + 1/4]$: if $R_t^{\text{osc}} = \emptyset$, place a single interval $[t, t + 1/4]$ labeled $R_t^{\text{all}}$. If $R_t^{\text{osc}} \neq \emptyset$, partition $(t, t + 1/4] = \bigcup_{k=0}^\infty C_k$ where $C_k = [t + 2^{-(k+3)}, t + 2^{-(k+2)}]$. Subdivide each $C_k$ into $|R_t^{\text{osc}}|$ consecutive equal sub-blocks, one for each $q \in R_t^{\text{osc}}$; subdivide the sub-block for $q$ into equal non-degenerate closed subintervals labeled by the concatenation of unpeeling $R_t^{\text{all}} \to \alpha_q$ and peeling $\alpha_q \to R_t^{\text{all}}$ (Lemma 1 & Lemma 3). Both endpoints of each $C_k$ carry label $R_t^{\text{all}}$.
   - On $[t - 1/4, t)$: symmetrically, if $L_t^{\text{osc}} = \emptyset$, place $[t - 1/4, t]$ labeled $L_t^{\text{all}}$; if $L_t^{\text{osc}} \neq \emptyset$, partition $[t - 1/4, t) = \bigcup_{k=0}^\infty [t - 2^{-(k+2)}, t - 2^{-(k+3)}]$ and run the loop $L_t^{\text{all}} \to \beta_q \to L_t^{\text{all}}$ ($\beta_q := L_t^{\text{all}} \cup \mathrm{up}(\{q\})$) for every $q \in L_t^{\text{osc}}$ in every cycle $k$. Both endpoints carry label $L_t^{\text{all}}$.
2. **Interior skeleton walks:** For each $t \in \{1, \dots, N - 1\}$, partition $[t + 1/4, t + 3/4]$ into $r_t + 1$ equal non-degenerate closed subintervals labeled $V_{t,0}, \dots, V_{t,r_t}$ in order (since $V_{t,0} = R_t^{\text{all}}$ and $V_{t,r_t} = L_{t+1}^{\text{all}}$, both junctions match).
3. **Left tail $(-\infty, 3/4]$:**
   - If $r_0 = 0$, the walk $W_0^{\text{real}}$ is $(A_0)$ (so $A_0 = L_1^{\text{all}}$); put the left tail zone on $(-\infty, 3/4]$ starting at $3/4$ going left, with label $A_0$ (constant if $A_0^{\text{osc}} = \emptyset$, or cycling $A_0 \to A_0 \cup \mathrm{up}(\{q\}) \to A_0$ on $[3/4 - (k+1), 3/4 - k]$ for $k = 0, 1, 2, \dots$ if $A_0^{\text{osc}} \neq \emptyset$).
   - If $r_0 \ge 1$, put the left tail zone on $(-\infty, 1/4]$ (ending at $1/4$ with label $A_0 = V_{0,0}$), and partition $[1/4, 3/4]$ into $r_0$ equal non-degenerate closed subintervals labeled $V_{0,1}, \dots, V_{0,r_0}$ in order (meeting $A_0$ at $1/4$ via valid step $(V_{0,0}, V_{0,1})$, and meeting $[3/4, 1)$ at $3/4$ with matching label $V_{0,r_0} = L_1^{\text{all}}$).
4. **Right tail $[N + 1/4, +\infty)$:** Symmetrically: if $r_N = 0$ ($R_N^{\text{all}} = B_N$), place the right tail zone on $[N + 1/4, +\infty)$ with label $B_N$ (constant if $B_N^{\text{osc}} = \emptyset$, or cycling $B_N \to B_N \cup \mathrm{up}(\{q\}) \to B_N$ on $[N + 1/4 + k, N + 1/4 + k + 1]$ for $k \ge 0$ if $B_N^{\text{osc}} \neq \emptyset$); if $r_N \ge 1$, partition $[N + 1/4, N + 3/4]$ into $r_N$ equal subintervals labeled $V_{N,0}, \dots, V_{N,r_N - 1}$ and place the right tail zone on $[N + 3/4, +\infty)$ with label $B_N = V_{N,r_N}$.

For every $i \in V$, define
$$X_i := \overline{\bigcup \{J \in \mathcal{T} : i \in U_J\}}.$$
(And for every $a \in E_0$, set $r_a^{\mathfrak{M}} := \emptyset$; for every $a \in V_0$, set $r_a^{\mathfrak{M}} := X_{[a]}$.)

**Verification of the model $\mathfrak{M}$:**

1. **Regular closedness:** Every $J \in \mathcal{T}$ is a non-degenerate closed interval (or closed half-line), so $J = \overline{\mathrm{int}(J)} \subseteq \overline{\mathrm{int}(X_i)}$. Taking unions and closures gives $X_i \subseteq \overline{\mathrm{int}(X_i)} \subseteq X_i$. Hence $X_i \in \mathrm{RC}(\mathbb{R})$.

2. **Exact point and interior characterization:** Note that $\mathcal{T}$ is locally finite at every $x \in \mathbb{R} \setminus \{1, \dots, N\}$ (any small neighborhood of $x$ meets at most two elements of $\mathcal{T}$). Therefore:
   - For $x \in \mathrm{int}(J)$ ($J \in \mathcal{T}$): $x \in X_i \iff x \in \mathrm{int}(X_i) \iff i \in U_J$.
   - For a breakpoint $y \in \mathbb{R} \setminus \{1, \dots, N\}$ separating adjacent $J_-, J_+ \in \mathcal{T}$: $y \in X_i \iff i \in U_{J_-} \cup U_{J_+}$, and $y \in \mathrm{int}(X_i) \iff i \in U_{J_-} \cap U_{J_+}$. (Note that $(U_{J_-}, U_{J_+})$ is always either identical or a valid step!)
   - For $t \in \{1, \dots, N\}$: $t \in X_i$ iff $i$ appears in intervals of $\mathcal{T}$ arbitrarily close to $t$, which by construction (using Lemma 3(1), $X^{\text{all}} \cup \bigcup_{q \in X^{\text{osc}}} \mathrm{up}(\{q\}) = X^{\text{all}} \cup X^{\text{osc}}$) holds iff $i \in P_t$. And $t \in \mathrm{int}(X_i)$ iff $i$ is present on all intervals in $(t - \varepsilon, t + \varepsilon)$ for some $\varepsilon > 0$: if $i \in I_t = L_t^{\text{all}} \cap R_t^{\text{all}}$, then $i$ belongs to every label on $[t - 1/4, t)$ and $(t, t + 1/4]$ (and $t \in X_i$), so $(t - 1/4, t + 1/4) \subseteq X_i$ and $t \in \mathrm{int}(X_i)$; conversely, if $i \notin R_t^{\text{all}}$, then either $i \notin R_t^{\text{all}} \cup R_t^{\text{osc}}$ (so $i$ is absent on all of $(t, t + 1/4)$) or $i \in R_t^{\text{osc}}$ (so $i$ is absent on the buffer intervals labeled $R_t^{\text{all}}$ accumulating at $t$ from the right), and symmetrically for $L_t^{\text{all}}$ — hence $t \notin \mathrm{int}(X_i)$. Thus:
     $$t \in X_i \iff i \in P_t, \qquad t \in \mathrm{int}(X_i) \iff i \in I_t.$$

3. **Non-emptiness and all $\mathcal{RCC}\text{-}8$ relations on $V$:**
   - **Non-emptiness:** For each $i \in V$, (WC1) yields $t$ with $i \in I_t$, so $t \in X_i \neq \emptyset$.
   - **`DC(a, b)`:** Suppose $x \in X_a \cap X_b$. If $x = t \in \{1, \dots, N\}$, then $a, b \in P_t$, contradicting (PT1). If $x \in \mathrm{int}(J)$, then $a, b \in U_J$, contradicting (FS2). If $x = y$ is a breakpoint between $J_-, J_+$, then $a, b \in U_{J_-} \cup U_{J_+}$, contradicting (FS2) or (VS1). Hence $X_a \cap X_b = \emptyset$.
   - **`EC(a, b)`:** By (WC3), $\exists t$ with $a, b \in P_t$, so $t \in X_a \cap X_b \neq \emptyset$. If $\mathrm{int}(X_a) \cap \mathrm{int}(X_b) \neq \emptyset$, then since $\bigcup_{J \in \mathcal{T}} \mathrm{int}(J)$ is dense in $\mathbb{R}$, this open set contains some $x \in \mathrm{int}(J)$, giving $a, b \in U_J$, contradicting (FS2). Hence $\mathrm{int}(X_a) \cap \mathrm{int}(X_b) = \emptyset$.
   - **`PO(a, b)`:** By (WC2), $t_1 \in \mathrm{int}(X_a) \cap \mathrm{int}(X_b)$, $t_2 \in \mathrm{int}(X_a) \setminus X_b$, and $t_3 \in \mathrm{int}(X_b) \setminus X_a$.
   - **`TPP(a, b)`:** Since every $U_J$ satisfies (FS1), $a \in U_J \implies b \in U_J$, so $X_a \subseteq X_b$ after taking unions and closures. By (WC4), $t_1 \in X_a \setminus \mathrm{int}(X_b)$ and $t_2 \in \mathrm{int}(X_b) \setminus X_a \subseteq X_b \setminus X_a$.
   - **`NTPP(a, b)`:** By (WC5), $t \in \mathrm{int}(X_b) \setminus X_a$, so $X_b \not\subseteq X_a$. To show $X_a \subseteq \mathrm{int}(X_b)$, take any $x \in X_a$:
     - If $x = t \in \{1, \dots, N\}$, then $a \in P_t \implies b \in I_t$ by (PT2) $\implies t \in \mathrm{int}(X_b)$.
     - If $x \in \mathrm{int}(J)$, then $a \in U_J \implies b \in U_J$ by (FS1) $\implies x \in \mathrm{int}(X_b)$.
     - If $x = y$ is a breakpoint between $J_-, J_+$, then $a \in U_{J_-} \cup U_{J_+}$, which gives $b \in U_{J_-} \cap U_{J_+}$ (by (VS2) if $(U_{J_-}, U_{J_+})$ is a valid step, or by (FS1) if $U_{J_-} = U_{J_+}$), hence $y \in \mathrm{int}(X_b)$.
   - Distinctness ($X_a \neq X_b$ for $a \neq b$): immediate from $R_{a,b} \in \mathcal{R}_7$ and mutual exclusivity of $\mathcal{R}_7 \cup \{\mathsf{EQ}\}$ on non-empty sets.

4. **Component-count constraints $c^{\le k}$ and $\neg c^{\le k}$:**
   - **For $i \in I_\infty$:** By (WC6), $i$ belongs to $X^{\text{osc}}$ for at least one germ among $A_0^{\text{osc}}, B_N^{\text{osc}}, L_t^{\text{osc}}, R_t^{\text{osc}}$. In that oscillation zone, for every cycle $k = 0, 1, 2, \dots$, $i$ belongs to the label $\alpha_i = X^{\text{all}} \cup \mathrm{up}(\{i\})$ on at least one non-degenerate closed subinterval and is absent from the buffer label $X^{\text{all}}$ (since $i \notin X^{\text{all}}$ by (BG1)) separating consecutive cycles. Thus $X_i$ contains infinitely many points separated by points of $\mathbb{R} \setminus X_i$, so $X_i$ has infinitely many connected components. Since $u_i = \infty$, every constraint on $i$ in Step 0 is of the form $\# \ge k + 1$ and is satisfied.
   - **For $i \in F$:** By Lemma 3(3) and (BG1), $i$ is constant throughout every oscillation zone: equal to $\mathbf{1}[i \in A_0]$ on the left tail zone, $\mathbf{1}[i \in L_t^{\text{all}}]$ on $[t - 1/4, t)$, $\mathbf{1}[i \in R_t^{\text{all}}]$ on $(t, t + 1/4]$, and $\mathbf{1}[i \in B_N]$ on the right tail zone; moreover $t \in X_i \iff i \in L_t^{\text{all}} \cup R_t^{\text{all}}$. Therefore $X_i$ is a finite union of maximal contiguous closed runs of intervals in the finite sequence
     $$V_{0,0}, \dots, V_{0,r_0}, \; V_{1,0}, \dots, V_{1,r_1}, \; \dots, \; V_{N,0}, \dots, V_{N,r_N},$$
     where adjacent intervals labeled with $i$ share their closed endpoint (and merge into one component), and any gap between runs contains a non-degenerate open interval disjoint from $X_i$ (separating them into distinct components). (Notice $V_{t-1,r_{t-1}} = L_t^{\text{all}}$ and $V_{t,0} = R_t^{\text{all}}$ meet at $t$, which belongs to $X_i$ iff $i \in L_t^{\text{all}} \cup R_t^{\text{all}}$, so a new run begins at $t$ iff $i \in R_t^{\text{all}} \setminus L_t^{\text{all}}$.) Hence the exact number of connected components of $X_i$ is
     $$\mathbf{1}[i \in A_0] + \sum_{t=1}^N \mathbf{1}[i \in R_t^{\text{all}} \setminus L_t^{\text{all}}] + \sum_{t=0}^N \bigl|\{p < r_t : i \in V_{t,p+1} \setminus V_{t,p}\}\bigr| = \tilde{c}_i + x_i \in [\ell_i, u_i].$$

Thus $\mathfrak{M} \models \varphi$. $\square$

---

## 5. Completeness (Model over $\mathrm{RC}(\mathbb{R}) \implies$ Certificate)

Assume $\mathfrak{M} \models \varphi$ over $\mathrm{RC}(\mathbb{R})$. Extract $\sigma$, $E_0$, $\sim$, $V$, $R_{i,j}$, and $[\ell_i, u_i]$ directly from $\mathfrak{M}$; Step 0 accepts (since $r_a^{\mathfrak{M}} = r_b^{\mathfrak{M}}$ defines an equivalence relation, the 8 $\mathcal{RCC}\text{-}8$ relations are mutually exclusive and exhaustive on non-empty sets, $\subsetneq$ is a strict partial order, and $w \subseteq i, w \subseteq j$ implies $\emptyset \neq \mathrm{int}(r_w^{\mathfrak{M}}) \subseteq \mathrm{int}(r_i^{\mathfrak{M}}) \cap \mathrm{int}(r_j^{\mathfrak{M}})$). Let $X_i := r_a^{\mathfrak{M}}$ for $i = [a] \in V$.

1. **Partition:** Define $I_\infty := \{i \in V : X_i \text{ has infinitely many connected components}\}$ and $F := V \setminus I_\infty$. Then $u_i = \infty$ for all $i \in I_\infty$, and $c_i^{\text{orig}} := \#(X_i) \in [\ell_i, u_i]$ for all $i \in F$.

2. **Witness points:** Form a finite set $P = \{p_1 < \dots < p_N\} \subset \mathbb{R}$ by collecting:
   - for each $i \in V$: one point in $\mathrm{int}(X_i) \neq \emptyset$ ($\le m$ points);
   - for each unordered pair $\{a, b\} \subseteq V$:
     - if $R_{a,b} = \mathsf{PO}$: 1 point in $\mathrm{int}(X_a) \cap \mathrm{int}(X_b)$, 1 in $\mathrm{int}(X_a) \setminus X_b$, 1 in $\mathrm{int}(X_b) \setminus X_a$ (3 points);
     - if $R_{a,b} = \mathsf{EC}$: 1 point in $X_a \cap X_b$ (1 point);
     - if $R_{a,b} = \mathsf{TPP}$: 1 point in $X_a \setminus \mathrm{int}(X_b)$, 1 in $\mathrm{int}(X_b) \setminus X_a$ (non-empty by Section 1(2)) (2 points);
     - if $R_{a,b} = \mathsf{NTPP}$: 1 point in $\mathrm{int}(X_b) \setminus X_a$ (1 point);
     (at most $3 \binom{m}{2}$ points total);
   - for each $i \in I_\infty$: if $X_i$ has infinitely many connected components contained in some bounded interval $[-M, M]$, pick one point $x_k \in C_k$ from each of infinitely many distinct components $C_k \subseteq [-M, M]$; by Bolzano–Weierstrass, a subsequence $x_{k_j}$ converges strictly monotonically to some $p \in [-M, M]$ (and between any two consecutive $x_{k_j}, x_{k_{j+1}}$ lies a point $z \notin X_i$, since they belong to distinct components of $X_i$), so every one-sided neighborhood $(p, p+\varepsilon)$ (or $(p-\varepsilon, p)$) meets both $X_i$ and $\mathbb{R} \setminus X_i$; add $p$ to $P$ ($\le m$ points).

   Since $m \ge 1$, we have $1 \le N \le 2m + \frac{3}{2}m(m - 1) = \frac{3}{2}m^2 + \frac{1}{2}m \le 2m^2$.

3. **Germs at $p_t$ and $\pm\infty$:** For each $t \in \{1, \dots, N\}$, classify every $i \in V$ on the right of $p_t$ by:
   - $i \in R_t^{\text{all}}$ iff $\exists \varepsilon > 0$ with $(p_t, p_t + \varepsilon) \subseteq X_i$;
   - $i \in R_t^{\text{none}}$ iff $\exists \varepsilon > 0$ with $(p_t, p_t + \varepsilon) \cap X_i = \emptyset$;
   - $i \in R_t^{\text{osc}}$ otherwise (i.e., $\forall \varepsilon > 0$, $(p_t, p_t + \varepsilon)$ meets both $X_i$ — hence $\mathrm{int}(X_i)$ — and $\mathbb{R} \setminus X_i$).
   Define $L_t^{\text{all}}, L_t^{\text{osc}}$ symmetrically using $(p_t - \varepsilon, p_t)$. Define $(A_0, A_0^{\text{osc}})$ at $-\infty$ using $(-\infty, -M)$ (all-in, all-out, or oscillating for every $M > 0$) and $(B_N, B_N^{\text{osc}})$ at $+\infty$ using $(M, +\infty)$.

   - **Check (BG1)–(BG3):** If $i \in X^{\text{osc}}$, alternating points of $\mathrm{int}(X_i)$ and the open set $\mathbb{R} \setminus X_i$ form a strictly monotone sequence converging to $p_t$ (or escaping to $\pm\infty$), whose $X_i$-points lie in pairwise distinct connected components of $X_i$; hence $i \in I_\infty$. Upward-closure (BG2) is immediate from $u \subseteq v \implies X_u \subseteq X_v$. For (BG3), if $u \in X^{\text{all}}$ and $v \in X^{\text{all}} \cup X^{\text{osc}}$, pick a one-sided open neighborhood $O$ contained in $X_u$ (hence in $\mathrm{int}(X_u)$); since $O$ meets $X_v = \overline{\mathrm{int}(X_v)}$, $O$ meets $\mathrm{int}(X_v)$, so $\mathrm{int}(X_u) \cap \mathrm{int}(X_v) \neq \emptyset$, ruling out $\mathsf{DC}$ and $\mathsf{EC}$.
   - **Check $P_t, I_t$ and (PT1)–(PT2):** For every $i \in V$, $p_t \in X_i \iff i \in P_t$ (if $i \in P_t$, every $(p_t - \varepsilon, p_t + \varepsilon)$ meets the closed set $X_i$; if $i \notin P_t$, some $(p_t - \varepsilon, p_t + \varepsilon)$ meets $X_i$ in at most $\{p_t\}$, impossible for $X_i = \overline{\mathrm{int}(X_i)}$). And $p_t \in \mathrm{int}(X_i) \iff i \in I_t$ directly from the definition. Thus (PT1) holds (all $u \in P_t$ contain $p_t$) and (PT2) holds ($u \in P_t \implies p_t \in X_u \subseteq \mathrm{int}(X_v) \implies v \in I_t$).
   - **Check (WC1)–(WC6):** (WC1)–(WC5) hold directly from the witness points placed in $P$. For (WC6), if $i \in I_\infty$ has infinitely many components inside some bounded $[-M, M]$, the added Bolzano–Weierstrass limit point $p_t$ has $i \in L_t^{\text{osc}} \cup R_t^{\text{osc}}$. Otherwise, $X_i$ has only finitely many components in every bounded interval $[-M, M]$, so infinitely many components lie in $(M, +\infty)$ for every $M > 0$ (giving $i \in B_N^{\text{osc}}$) or infinitely many lie in $(-\infty, -M)$ for every $M > 0$ (giving $i \in A_0^{\text{osc}}$).

4. **Full walks $W_t$:** Let $E_F \subset \mathbb{R}$ be the finite set of all finite endpoints of all connected components of all $X_i$ ($i \in F$). (Since each $X_i$ is regular closed with finitely many components, each component is a non-degenerate closed interval or half-line, so $E_F$ is finite.) Set $p_0 := -\infty$ and $p_{N+1} := +\infty$. For each $t \in \{0, \dots, N\}$, let $J_t := (p_t, p_{t+1})$ and list $E_F \cap J_t = \{y_1 < y_2 < \dots < y_{d-1}\}$ ($d \ge 1$). These divide $J_t$ into $d$ non-empty open subintervals $K_1, \dots, K_d$ on each of which every $i \in F$ is constant; define:
   - $F_a := \{i \in F : K_a \subseteq X_i\}$ and $S_a := \mathrm{up}(F_a) = F_a \cup (\mathrm{up}(F_a) \cap I_\infty)$ (since $u \in F_a, u \subseteq v \in F \implies v \in F_a$);
   - for each $a \in \{1, \dots, d - 1\}$, $Q_a^{\text{all}} := \{q \in I_\infty : y_a \in \mathrm{int}(X_q)\}$, $S_a^- := S_a \cup Q_a^{\text{all}}$, and $S_a^+ := S_{a+1} \cup Q_a^{\text{all}}$.

   Every $S_a, S_a^-, S_a^+$ is a valid full state: for $S_a$, all elements contain $K_a$ in their interior (so (FS2) holds) and (FS1) holds by construction; for $S_a^-$ (resp. $S_a^+$), pick $\varepsilon > 0$ so $(y_a - \varepsilon, y_a) \subseteq K_a$ (resp. $(y_a, y_a + \varepsilon) \subseteq K_{a+1}$) and $(y_a - \varepsilon, y_a + \varepsilon) \subseteq \mathrm{int}(X_q)$ for all $q \in Q_a^{\text{all}}$ — then all elements of $S_a^-$ contain $(y_a - \varepsilon, y_a)$ in their interior (giving (FS2)), and if $u \in S_a^-$ with $u \subseteq v$, either $v \in F$ (giving $v \in F_a \subseteq S_a^-$), or $v \in I_\infty$ with $u \in S_a$ (giving $v \in S_a$), or $v \in I_\infty$ with $u \in Q_a^{\text{all}}$ (giving $(y_a - \varepsilon, y_a + \varepsilon) \subseteq X_u \subseteq X_v$, hence $v \in Q_a^{\text{all}}$). Moreover, $(S_a^-, S_a^+)$ is a valid step: every $u \in S_a^- \cup S_a^+$ satisfies $y_a \in X_u$ (giving (VS1)); if $R_{u,v} = \mathsf{NTPP}$ and $u \in S_a^- \cup S_a^+$, then $y_a \in X_u \subseteq \mathrm{int}(X_v)$, giving $v \in Q_a^{\text{all}}$ if $v \in I_\infty$ and $v \in F_a \cap F_{a+1}$ if $v \in F$, so $v \in S_a^- \cap S_a^+$ (giving (VS2)).

   Let $U_t^{\text{start}} := A_0$ (if $t = 0$) or $R_t^{\text{all}}$ (if $t \ge 1$), and $U_t^{\text{end}} := L_{t+1}^{\text{all}}$ (if $t < N$) or $B_N$ (if $t = N$). Since $F_1 = U_t^{\text{start}} \cap F$ and $U_t^{\text{start}}$ is upward-closed, $S_1 = \mathrm{up}(F_1) \subseteq U_t^{\text{start}}$; symmetrically $S_d \subseteq U_t^{\text{end}}$. Define $W_t$ by concatenating (via Lemma 1):
   $$U_t^{\text{start}} \xrightarrow{\text{peel}} S_1 \xrightarrow{\text{unpeel}} S_1^- \to S_1^+ \xrightarrow{\text{peel}} S_2 \xrightarrow{\text{unpeel}} S_2^- \to \cdots \to S_{d-1}^+ \xrightarrow{\text{peel}} S_d \xrightarrow{\text{unpeel}} U_t^{\text{end}}.$$
   All peeling/unpeeling bridges change only elements of $I_\infty$ (since $S_a \cap F = S_a^- \cap F = F_a$, $S_a^+ \cap F = S_{a+1} \cap F = F_{a+1}$, $S_1 \cap F = U_t^{\text{start}} \cap F$, and $S_d \cap F = U_t^{\text{end}} \cap F$). Hence for every $i \in F$, the entries of $i$ in $W_t$ correspond bijectively to indices $a$ with $i \in F_{a+1} \setminus F_a$. Consequently,
   $$c_i^{\text{orig}} = \mathbf{1}[i \in A_0] + \sum_{t=1}^N \mathbf{1}[i \in R_t^{\text{all}} \setminus L_t^{\text{all}}] + \sum_{t=0}^N \bigl|\{p : i \in W_{t,p+1} \setminus W_{t,p}\}\bigr|.$$

5. **Thinning to $\widetilde{W}_t$ and choosing $x_i$:** Let $E_{\text{keep}}$ be a set of step indices $(t, p)$ obtained by choosing, for each $i \in F$ that has at least one exit step $i \in W_{t,p} \setminus W_{t,p+1}$ across $\bigcup_{t=0}^N W_t$, one such step $(t, p)$. Then $|E_{\text{keep}}| \le |F| \le m$.

   For each $t \in \{0, \dots, N\}$, write $W_t = (Z_0, \dots, Z_{L_t})$ and list the indices in $E_{\text{keep}}$ belonging to $W_t$ as $p_1 < \dots < p_{q_t}$ (so $\sum_t q_t \le m$). Form the anchor sequence of indices $(0, p_1), (p_1+1, p_2), \dots, (p_{q_t}+1, L_t)$ (or $(0, L_t)$ if $q_t = 0$). Keep every chosen step $(Z_{p_r}, Z_{p_r+1})$, and replace each gap $(Z_a, \dots, Z_b)$ as follows:
   - if $Z_a = Z_b$, replace by the single state $(Z_a)$ ($0$ steps, $0$ entries);
   - otherwise, let $M_{a,b} := \bigcap_{u=a}^b Z_u$ (a valid full state) and replace by $Z_a \xrightarrow{\text{peel}} M_{a,b} \xrightarrow{\text{unpeel}} Z_b$ (at most $|Z_a \setminus M_{a,b}| + |Z_b \setminus M_{a,b}| \le 2m$ steps).

   Call the resulting walk $\widetilde{W}_t = (U_{t,0}, \dots, U_{t,s_t})$.
   - **Check (SW1):** In each $\widetilde{W}_t$, $s_t \le 2m(q_t + 1) + q_t$, so
     $$\sum_{t=0}^N (s_t + 1) \le (N + 1) + 2m(N + 1) + (2m + 1)\sum_{t=0}^N q_t \le (2m + 1)(N + 1 + m).$$
   - **Check (SW2)–(SW3):** Immediate by construction and Lemma 1.
   - **Check entry monotonicity:** On every replaced gap $(Z_a, \dots, Z_b)$ and every $i \in F$: if $i \notin Z_b$, the replacement adds $0$ entries for $i$; if $i \in M_{a,b}$, then $i \in Z_u$ for all $u \in [a, b]$ and the replacement adds $0$ entries; if $i \in Z_b \setminus M_{a,b}$, the replacement adds exactly $1$ entry for $i$, and since $i \notin Z_u$ for some $u \in [a, b - 1]$ while $i \in Z_b$, the original subwalk $(Z_a, \dots, Z_b)$ contains at least $1$ entry for $i$. Hence $\tilde{c}_i \le c_i^{\text{orig}} \le u_i$ for every $i \in F$.
   - **Check $x_i$ and (BC1):** For each $i \in F$, set $x_i := \max(0, \ell_i - \tilde{c}_i)$. Since $0 \le \tilde{c}_i$ and $\ell_i \le K + 1$, we have $x_i \in \{0, \dots, K + 1\}$, and $\tilde{c}_i + x_i = \max(\tilde{c}_i, \ell_i) \in [\ell_i, u_i]$ (as $\ell_i \le u_i$ and $\tilde{c}_i \le u_i$). Finally, if $x_i > 0$, then $\tilde{c}_i < \ell_i \le c_i^{\text{orig}}$, so for some $t \in \{0, \dots, N\}$, $i$ has strictly fewer entries in $\widetilde{W}_t$ than in $W_t$. We cannot have $i$ making $0$ exits in $W_t$: if $i$ has no exit in $W_t$, then $i$ makes at most $1$ entry in $W_t$, and if it makes exactly $1$ entry then $i \in U_t^{\text{end}} \setminus U_t^{\text{start}}$, forcing $\widetilde{W}_t$ (which shares endpoints $U_t^{\text{start}}, U_t^{\text{end}}$) to also make at least $1$ entry! Hence $i$ has at least one exit step in $\bigcup_t W_t$, so by definition of $E_{\text{keep}}$, $\widetilde{W}$ contains a kept seed exit $(t, p)$ with $i \in U_{t,p} \setminus U_{t,p+1}$. Thus (BC1) holds.

Therefore $\mathcal{C}$ is accepted by the verifier. This completes the proof of Theorem 1 and Corollary 2. $\square$

---

## 6. Computational Verification

The standalone zero-float stdlib script [verify.py](verify.py) implements:
1. **Suite 1 (Exact $\mathrm{NP}$ verifier + soundness reconstruction + model checking):** Across diverse formulas — including `EC_3` forced oscillation at $0^-$ with `c(r_4)=c(r_5)=1`, binary $K = 10^9$ (30-bit count) and $K = 2^{60}$, nested shared seed exits ($i_1 \subsetneq i_2$ with Lemma 2 multi-bump insertion), unbounded oscillation to $+\infty$ and $-\infty$ (`A_0^{osc}`, `B_N^{osc}`), `NTPP(a, b)` between two oscillating sets $a, b \in B_N^{\text{osc}}$, `PO`/`TPP`/`NTPP`/`EC`/`DC` combinations, `E_0` and `EQ`-collapsing, $m = 1$ edge cases, and both `c(∅)=true` and `c(∅)=false` conventions — verifies the certificate passes every Step 0–8 check, constructs the exact finite-interval tiling (plus rational-level oscillation cycles $k = 0, 1, 2$ for the real-line model, checking regular-closedness, exact RCC-8 relations, and exact integer component counts!).
2. **Suite 2 (Completeness extractor on exact real-line models):** Given explicit exact rational-endpoint models $\mathfrak{M}$ over $\mathrm{RC}(\mathbb{R})$ (with optional annotated finite/infinite oscillation germs at points and $\pm\infty$), runs the exact Section 5 extractor (`W_t -> thinning -> M_{a,b} -> x_i`), asserts $\tilde{c}_i \le c_i^{\text{orig}}$, asserts every kept seed exit exists, asserts the resulting certificate passes the full $\mathrm{NP}$ verifier, and re-realizes it back to a valid model! Includes a deliberate test where a component starts inside $J_0$, crosses $p_1$, and exits at $p_2$ (verifying the $U_t^{\text{end}} \setminus U_t^{\text{start}}$ invariance argument!).
3. **Suite 3 (Adversarial negative tests):** Confirms the $\mathrm{NP}$ verifier rejects certificates violating (BG1)–(BG3), (PT1)–(PT2), (WC1)–(WC6), (SW1)–(SW3), (BC1), count bounds, and Step-0 partial-order/common-lower-bound axioms — plus a representative `EC_3` mutation rejecting $c^{\le 100}(r_1)$ when $r_1$ is placed in `L_5^{\text{all}}` (the general impossibility of finite bounds on $r_1$ follows from Theorem 1's completeness and the oscillation lemma).
4. **Suite 4 (AST purity):** Confirms zero floating-point/complex/`Decimal`/`Fraction`/division/`Pow`/`eval`/`exec`/`compile`/`__import__` usage (`AST_BAD: []`) and stdlib-only imports.

## References
- R. Kontchakov, I. Pratt-Hartmann, F. Wolter, M. Zakharyaschev, *"Spatial logics with connectedness predicates"*, *Logical Methods in Computer Science* **6**(3:7):1–43, 2010 (`doi:10.2168/LMCS-6(3:7)2010`, `https://lmcs.episciences.org/1229/pdf`, `CC-BY-ND 2.0`, byte-identical to `arXiv:1003.5399v3`).
- R. Kontchakov, I. Pratt-Hartmann, M. Zakharyaschev, *"Spatial reasoning with RCC8 and connectedness constraints in Euclidean spaces"*, *Artificial Intelligence* **217**:43–75, 2014 (`doi:10.1016/j.artint.2014.07.012`). *(Prior art for the single-predicate fragment $\mathcal{RCC}\text{-}8^c$; paywalled/unopened from our environment.)*
