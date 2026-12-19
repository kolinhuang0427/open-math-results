# Undecidability of Regularity, Context-Freeness, Co-finiteness, JFA-Recognizability, and Universality of General Jumping Finite Automata

**Target:** Vojtěch Vorel, *"On Basic Properties of Jumping Finite Automata"*, `arXiv:1511.08396v2` [cs.FL] (Dec 2, 2015), §6 p. 14; published in *IJFCS* **29**(1):1–15, 2018, `doi:10.1142/S0129054118500016` (citing A. Meduna and P. Zemek, *Regulated Grammars and Automata*, Springer, 2014, Ch. 17: Jumping Finite Automata).

All constructions below produce **strictly $\epsilon$-free** general jumping finite automata (every transition $(p, v, q) \in R$ has $v \in \Sigma^+$), so every undecidability theorem holds both for general GJFAs and for $\epsilon$-free GJFAs.

---

## Definitions

Following `1511.08396` Definition 1, a **general jumping finite automaton (GJFA)** is a tuple $M = (Q, \Sigma, R, s, F)$, where $Q$ is a finite state set, $\Sigma$ is a finite alphabet, $R \subseteq Q \times \Sigma^* \times Q$ is a finite transition relation, $s \in Q$ is the start state, and $F \subseteq Q$ is the set of accepting states. One step rewrites $t_1 q v t_2 \curvearrowright_M t_1' r t_2'$ whenever $t_1 t_2 = t_1' t_2'$ and $(q, v, r) \in R$ (i.e., the automaton deletes any contiguous factor $v$ anywhere in the remaining word and moves from $q$ to $r$). A word $w \in \Sigma^*$ is accepted ($w \in L(M)$) iff $u_1 s u_2 \curvearrowright_M^* f$ for some $u_1 u_2 = w$ and $f \in F$.

Equivalently (`1511.08396` Lemma 1), $w \in L(M)$ iff either ($s \in F$ and $w = \epsilon$), or there exists an accepting path $(q_0, v_1, q_1)(q_1, v_2, q_2) \cdots (q_{d-1}, v_d, q_d)$ ($q_0 = s, q_d \in F, d \ge 1$) such that $w$ can be reduced to $\epsilon$ by sequentially deleting factors $v_1, v_2, \dots, v_d$. Notice that for any sub-alphabet $\Delta \subseteq \Sigma$, we denote by $\pi_\Delta : \Sigma^* \to \Delta^*$ the erasing projection keeping symbols in $\Delta$ and deleting symbols in $\Sigma \setminus \Delta$.

A GJFA $M$ is **strictly $\epsilon$-free** if $R \subseteq Q \times \Sigma^+ \times Q$.

**Lemma 0 ($\epsilon$-free union and start-state copying).** Let $M_1 = (Q_1, \Sigma, R_1, s_1, F_1)$ and $M_2 = (Q_2, \Sigma, R_2, s_2, F_2)$ be strictly $\epsilon$-free GJFAs with disjoint state sets $Q_1 \cap Q_2 = \emptyset$. Taking a fresh start state $s'$, setting $Q := Q_1 \cup Q_2 \cup \{s'\}$,
$$R := R_1 \cup R_2 \cup \{(s', v, r) : (s_1, v, r) \in R_1 \text{ or } (s_2, v, r) \in R_2\},$$
and $F := F_1 \cup F_2 \cup (\{s'\} \text{ if } s_1 \in F_1 \text{ or } s_2 \in F_2 \text{ else } \emptyset)$ yields a strictly $\epsilon$-free GJFA $M = (Q, \Sigma, R, s', F)$ with $L(M) = L(M_1) \cup L(M_2)$.

*Proof.* Immediate from `1511.08396` Lemma 1: $s'$ has no incoming transitions, every nonempty accepting path starts with a copy of an initial transition of $M_1$ or $M_2$ and stays inside $Q_1$ or $Q_2$ respectively, and $\epsilon \in L(M) \iff s' \in F \iff s_1 \in F_1 \lor s_2 \in F_2 \iff \epsilon \in L(M_1) \cup L(M_2)$. $\square$

---

## Theorem 1 (Self-Contained Undecidability of GJFA Universality, Equivalence, and Inclusion)

Given a strictly $\epsilon$-free GJFA $M = (Q, \Gamma, R, s, F)$, it is undecidable whether $L(M) = \Gamma^*$. Consequently, equivalence ($L(M_1) = L(M_2)$) and inclusion ($L(M_1) \subseteq L(M_2)$) are also undecidable for strictly $\epsilon$-free GJFAs.

*(Prior-art note: `arXiv:1511.08642v1` Theorem 5 proposed a CFG-based proof of GJFA universality; Remark 1 below exhibits a concrete 6-step soundness counterexample to that construction. Our direct PCP proof below is completely self-contained and avoids any reliance on `1511.08642v1`.)*

### Proof

Recall the undecidable **Post Correspondence Problem (PCP)** over $\{0, 1\}$: given $k \ge 1$ pairs $(u_1, v_1), \dots, (u_k, v_k)$ with $u_i, v_i \in \{0, 1\}^+$, decide whether there exist $\ell \ge 1$ and $i_1, \dots, i_\ell \in \{1, \dots, k\}$ such that $u_{i_1} \cdots u_{i_\ell} = v_{i_1} \cdots v_{i_\ell}$.

Given an instance $I = \{(u_1, v_1), \dots, (u_k, v_k)\}$, define disjoint alphabets $I' := \{1', \dots, k'\}$, $B := \{0, 1\}$, and $\Gamma := I' \cup B \cup \{\#\}$. For a tuple $u = (u_1, \dots, u_k)$ of nonempty binary strings, define
$$L_{\mathrm{PCP}}(u) := \bigl\{i_1' i_2' \cdots i_\ell' \# u_{i_\ell}^R \cdots u_{i_2}^R u_{i_1}^R \;\big|\; \ell \ge 1,\; i_1, \dots, i_\ell \in \{1, \dots, k\}\bigr\} \subseteq \Gamma^*,$$
where $x^R$ denotes the reversal of $x$. Notice that $(i_1, \dots, i_\ell)$ solves $I$ iff $u_{i_1} \cdots u_{i_\ell} = v_{i_1} \cdots v_{i_\ell}$ iff $u_{i_\ell}^R \cdots u_{i_1}^R = v_{i_\ell}^R \cdots v_{i_1}^R$ iff $L_{\mathrm{PCP}}(u) \cap L_{\mathrm{PCP}}(v) \ne \emptyset$.

**Construction of $M_u$ accepting $\Gamma^* \setminus L_{\mathrm{PCP}}(u)$.** We build $M_u$ as the union (via Lemma 0) of five tiny strictly $\epsilon$-free GJFAs:

1. **$M_{\mathrm{no\#}}$** (accepts all words with $0$ occurrences of $\#$): 1 state $s_0$ (accepting), self-loops $(s_0, x, s_0)$ for all $x \in I' \cup B$.
2. **$M_{\mathrm{two\#}}$** (accepts all words with $\ge 2$ occurrences of $\#$): states $\{t_0, t_1, t_2\}$, start $t_0$, accepting $\{t_2\}$; transitions $(t_0, \#, t_1)$, $(t_1, \#, t_2)$, and self-loops $(t_2, x, t_2)$ for all $x \in \Gamma$.
3. **$M_{\mathrm{no}I'}$** (accepts all words with $0$ occurrences of $I'$): 1 state $r_0$ (accepting), self-loops $(r_0, x, r_0)$ for all $x \in B \cup \{\#\}$.
4. **$M_{\mathrm{bad2}}$** (accepts all words containing a forbidden 2-letter factor from $P_{\mathrm{bad}} := (B \times (I' \cup \{\#\})) \cup (\{\#\} \times I')$): states $\{p_0, p_1\}$, start $p_0$, accepting $\{p_1\}$; transitions $(p_0, ab, p_1)$ for all $ab \in P_{\mathrm{bad}}$, and self-loops $(p_1, x, p_1)$ for all $x \in \Gamma$.
5. **$M_{\mathrm{mis}}(u)$** (designed for words in $I'^+ \# B^*$, accepting all words in $I'^+ \# B^* \setminus L_{\mathrm{PCP}}(u)$ and no word in $L_{\mathrm{PCP}}(u)$): states $\{q_0, q_1, q_2, q_3, q_4, q_5\}$, start $q_0$, accepting $\{q_2, q_3, q_4, q_5\}$, with transitions:
   - $(q_0, \#, q_1)$ (delete the unique $\#$);
   - $(q_1, i' u_i^R, q_1)$ for every $i \in \{1, \dots, k\}$ (peel one matched pair across the seam);
   - $(q_1, b, q_2)$ for every $b \in B$, and $(q_2, b, q_2)$ for every $b \in B$ (accept leftover bits, **no** $I'$ allowed);
   - $(q_1, i', q_3)$ for every $i \in \{1, \dots, k\}$, and $(q_3, i', q_3)$ for every $i \in \{1, \dots, k\}$ (accept leftover indices, **no** $B$ allowed);
   - For every $i \in \{1, \dots, k\}$, let $P_{\mathrm{mis}}(i)$ be the finite set of all minimal mismatching strings $p \in B^+$ such that $1 \le |p| \le |u_i|$, the proper prefix of $p$ of length $|p| - 1$ matches the prefix of $u_i^R$ of length $|p| - 1$, and the last letter of $p$ differs from the $|p|$-th letter of $u_i^R$. Add $(q_1, i' p, q_4)$ for all $i$ and all $p \in P_{\mathrm{mis}}(i)$, and self-loops $(q_4, x, q_4)$ for all $x \in I' \cup B$;
   - For every $i \in \{1, \dots, k\}$, let $P_{\mathrm{pref}}(i)$ be the finite set of all **proper** prefixes of $u_i^R$ (including $\epsilon$). Add $(q_1, i' p, q_5)$ for all $i$ and all $p \in P_{\mathrm{pref}}(i)$, and self-loops $(q_5, i', q_5)$ for all $i \in \{1, \dots, k\}$ (**no** $B$ allowed).

*(Check strict $\epsilon$-freeness: every label in all 5 automata has length $\ge 1$, since $i' \in I'$ has length $1$ so $|i' p| \ge 1$ even when $p = \epsilon$!)*

**Exactness claim: $L(M_u) = \Gamma^* \setminus L_{\mathrm{PCP}}(u)$.**

*Part A (Syntax partition).* Every word $w \in \Gamma^*$ lies in $L(M_{\mathrm{no\#}}) \cup L(M_{\mathrm{two\#}}) \cup L(M_{\mathrm{no}I'}) \cup L(M_{\mathrm{bad2}})$ if and only if $w \notin I'^+ \# B^*$.
- ($\Leftarrow$): If $|w|_\# = 0$, $w \in L(M_{\mathrm{no\#}})$. If $|w|_\# \ge 2$, $w \in L(M_{\mathrm{two\#}})$. If $|w|_\# = 1$, write $w = x \# y$ with $x, y \in (I' \cup B)^*$. If $x$ contains a letter of $B$, then the last letter of $B$ in $x$ is followed by a letter of $I' \cup \{\#\}$, giving a factor in $P_{\mathrm{bad}}$ so $w \in L(M_{\mathrm{bad2}})$. If $y$ contains a letter of $I'$, then the first letter of $I'$ in $y$ is preceded by a letter of $B \cup \{\#\}$, giving a factor in $P_{\mathrm{bad}}$ so $w \in L(M_{\mathrm{bad2}})$. Otherwise $x \in I'^*$ and $y \in B^*$; if $x = \epsilon$ then $|w|_{I'} = 0$ so $w \in L(M_{\mathrm{no}I'})$. Thus the only remaining words satisfy $w \in I'^+ \# B^*$.
- ($\Rightarrow$): Every word $w \in I'^+ \# B^*$ has $|w|_\# = 1$, $|w|_{I'} \ge 1$, and all its 2-letter factors belong to $(I' \times I') \cup (I' \times \{\#\}) \cup (\{\#\} \times B) \cup (B \times B)$, which is disjoint from $P_{\mathrm{bad}}$. Hence $w$ is rejected by all four syntax automata.

*Part B (Completeness on $I'^+ \# B^* \setminus L_{\mathrm{PCP}}(u)$).* Let $w = i_1' \cdots i_\ell' \# y \in I'^+ \# B^* \setminus L_{\mathrm{PCP}}(u)$ ($\ell \ge 1, y \in B^*$). First take $(q_0, \#, q_1)$ to obtain $i_1' \cdots i_\ell' y$ in state $q_1$. Repeatedly peel the suffix match: while the remaining word is $i_1' \cdots i_r' z$ with $r \ge 1$ and $u_{i_r}^R$ is a prefix of $z$, apply $(q_1, i_r' u_{i_r}^R, q_1)$. This terminates at some $i_1' \cdots i_r' z$ ($0 \le r \le \ell, z \in B^*$) where either $r = 0$ or $u_{i_r}^R$ is not a prefix of $z$. Note that we cannot have $(r, z) = (0, \epsilon)$, for otherwise reversing the peeled steps yields $y = u_{i_\ell}^R \cdots u_{i_1}^R$ and $w \in L_{\mathrm{PCP}}(u)$, contradiction. Hence one of four exhaustive cases holds:
1. $r = 0$ and $z \in B^+$: delete all letters of $z$ via $(q_1, b, q_2)$ and $(q_2, b, q_2)$, accepting at $q_2$.
2. $r \ge 1$ and $z = \epsilon$: delete $i_1', \dots, i_r'$ via $(q_1, i', q_3)$ and $(q_3, i', q_3)$, accepting at $q_3$.
3. $r \ge 1$ and $z \in B^+$ disagrees with $u_{i_r}^R$ at some first position $m \le \min(|z|, |u_{i_r}|)$: letting $p \in P_{\mathrm{mis}}(i_r)$ be the prefix of $z$ of length $m$, apply $(q_1, i_r' p, q_4)$ and delete all remaining letters in $I' \cup B$ via $q_4$'s self-loops, accepting at $q_4$.
4. $r \ge 1$ and $z \in B^+$ is a proper prefix of $u_{i_r}^R$: then $z \in P_{\mathrm{pref}}(i_r)$, so apply $(q_1, i_r' z, q_5)$ and delete $i_1', \dots, i_{r-1}'$ via $(q_5, i', q_5)$, accepting at $q_5$.

Thus $w \in L(M_{\mathrm{mis}}(u)) \subseteq L(M_u)$.

*Part C (Soundness on $L_{\mathrm{PCP}}(u)$).* Let $w = i_1' \cdots i_\ell' \# u_{i_\ell}^R \cdots u_{i_1}^R \in L_{\mathrm{PCP}}(u)$. By Part A, $w$ is rejected by the four syntax automata; suppose for contradiction that $w \in L(M_{\mathrm{mis}}(u))$. After the forced first step $(q_0, \#, q_1)$, the remaining word is
$$w_0 := i_1' \cdots i_\ell' u_{i_\ell}^R \cdots u_{i_1}^R \in I'^+ B^+.$$
Observe the seam invariant: for every word of the form $w_t = i_1' \cdots i_r' u_{i_r}^R \cdots u_{i_1}^R$ with $r \ge 1$, the **unique** 2-letter factor with first symbol in $I'$ and second symbol in $B$ sits at the boundary between $i_r'$ and $u_{i_r}^R \cdots u_{i_1}^R$ (since all symbols left of the boundary are in $I'$ and all symbols right of it are in $B$). Every rule label $i' v$ with $i' \in I'$ and $v \in B^+$ contains such a boundary factor, so it can **only** match at that unique boundary with $i = i_r$ and $v$ a prefix of $u_{i_r}^R \cdots u_{i_1}^R$. In particular:
- Each self-loop $(q_1, i' u_i^R, q_1)$ (since $u_i \in B^+$) is forced to have $i = i_r$ and deletes exactly $i_r' u_{i_r}^R$, transitioning $w_t$ to $w_{t+1} = i_1' \cdots i_{r-1}' u_{i_{r-1}}^R \cdots u_{i_1}^R$ (and once $r = 0$, the word is $\epsilon$, so no rule of $q_1$ applies and $q_1 \notin F$).
- Thus, right before $q_1$ exits to $\{q_2, q_3, q_4, q_5\}$, the word must be $w_t = i_1' \cdots i_r' u_{i_r}^R \cdots u_{i_1}^R$ for some **$r \ge 1$** (note that **both** the $I'$-prefix and the $B$-suffix are nonempty!).
  - Exit to $q_2$ via $(q_1, b, q_2)$: leaves $i_1' \cdots i_r'$ (nonempty) intact; $q_2$ cannot delete $I'$, so it cannot reach $\epsilon$.
  - Exit to $q_3$ via $(q_1, i', q_3)$: leaves $u_{i_r}^R \cdots u_{i_1}^R$ (nonempty) intact; $q_3$ cannot delete $B$, so it cannot reach $\epsilon$.
  - Exit to $q_4$ via $(q_1, i' p, q_4)$ with $p \in P_{\mathrm{mis}}(i)$: impossible, because $i' p$ must match at the unique boundary, forcing $i = i_r$ and $p$ to be a prefix of $u_{i_r}^R \cdots u_{i_1}^R$ of length $\le |u_{i_r}|$, hence a prefix of $u_{i_r}^R$, contradicting $p \in P_{\mathrm{mis}}(i_r)$.
  - Exit to $q_5$ via $(q_1, i' p, q_5)$ with $p \in P_{\mathrm{pref}}(i)$: if $p = \epsilon$, then $u_{i_r}^R \cdots u_{i_1}^R$ (nonempty) remains intact; if $p \in B^+$, then $i' p$ must match at the unique boundary, forcing $i = i_r$ and leaving $u_{i_r}^R$ minus the **proper** prefix $p$ (still nonempty in $B^+$!) intact. Since $q_5$ cannot delete $B$, it cannot reach $\epsilon$.

In all four cases $w$ cannot be accepted — contradiction! Hence $L(M_u) = \Gamma^* \setminus L_{\mathrm{PCP}}(u)$.

By symmetry, $M_v$ accepts $\Gamma^* \setminus L_{\mathrm{PCP}}(v)$. Taking $M_I := M_u \cup M_v$ via Lemma 0 gives a strictly $\epsilon$-free GJFA over $\Gamma$ with
$$L(M_I) = \Gamma^* \setminus \bigl(L_{\mathrm{PCP}}(u) \cap L_{\mathrm{PCP}}(v)\bigr),$$
so $L(M_I) = \Gamma^*$ iff $I$ has no PCP solution. Since PCP over $\{0, 1\}$ is undecidable, universality of strictly $\epsilon$-free GJFAs is undecidable. Fixing a trivial 1-state universal GJFA $M_{\mathrm{all}}$ accepting $\Gamma^*$ (start = accept, self-loops on all $x \in \Gamma$), we have $L(M_I) = \Gamma^* \iff L(M_I) = L(M_{\mathrm{all}}) \iff L(M_{\mathrm{all}}) \subseteq L(M_I)$, so equivalence and inclusion are undecidable as well. $\square$

---

## Theorem 2 (Undecidability of Regularity, Context-Freeness, and Co-finiteness of GJFA)

Given a strictly $\epsilon$-free GJFA $M$ over an alphabet $\Sigma$, each of the following decision problems is undecidable:
1. Is $L(M)$ **regular**? (Resolving `arXiv:1511.08396` §6 / Meduna–Zemek 2014 Ch. 17.)
2. Is $L(M)$ **context-free**?
3. Is $L(M)$ **co-finite** (i.e., is $\Sigma^* \setminus L(M)$ finite)?

### Proof

Reduce from GJFA universality (Theorem 1). Given any strictly $\epsilon$-free GJFA $M = (Q, \Gamma, R, s, F)$ with $\epsilon \in L(M)$ (which holds for every $M_I$ from Theorem 1, since $\epsilon \in L(M_{\mathrm{no\#}})$), introduce three fresh distinct symbols $a, b, c \notin \Gamma$ and set $\Gamma' := \Gamma \cup \{a, b, c\}$. Construct two strictly $\epsilon$-free GJFAs $N_1, N_2$ over $\Gamma'$ (with disjoint state sets):

- **$N_1$ accepting $L_1 := \{w \in \Gamma'^* \mid \pi_\Gamma(w) \in L(M)\}$:** Take state set $Q \cup \{q_{\mathrm{pad}}\}$ ($q_{\mathrm{pad}} \notin Q$), start state $q_{\mathrm{pad}}$, accepting set $F \cup \{q_{\mathrm{pad}}\}$ (valid since $\epsilon \in L(M)$), and transitions:
  $$R_1 := R \cup \{(q_{\mathrm{pad}}, d, q_{\mathrm{pad}}) : d \in \{a, b, c\}\} \cup \{(q_{\mathrm{pad}}, v, r) : (s, v, r) \in R\}.$$
  *Exactness:* Every accepting path of $N_1$ deletes some subset of $\{a, b, c\}$ in $q_{\mathrm{pad}}$ and then either stops at $q_{\mathrm{pad}}$ (leaving $\epsilon$, so $\pi_\Gamma(w) = \epsilon \in L(M)$) or takes a copy $(q_{\mathrm{pad}}, v_1, r_1)$ of an initial rule of $M$ and completes an accepting run of $M$ in $Q$. Because no rule in $R$ mentions $a, b, c$, all occurrences of $a, b, c$ must have been deleted in $q_{\mathrm{pad}}$, and the rules of $R$ reduce $\pi_\Gamma(w)$ to $\epsilon$ iff $\pi_\Gamma(w) \in L(M)$. Thus $L(N_1) = L_1$.

- **$N_2$ accepting $L_2 := \{w \in \Gamma'^* \mid |w|_a = |w|_b = |w|_c\}$:** Take state set $\{q_a, q_b, q_c\}$, start state $q_a$, accepting set $\{q_a\}$, and transitions:
  $$(q_a, x, q_a) \text{ for all } x \in \Gamma, \qquad (q_a, a, q_b), \quad (q_b, b, q_c), \quad (q_c, c, q_a).$$
  *Exactness:* Every run ending in $q_a$ traverses some $n \ge 0$ full cycles $q_a \xrightarrow{a} q_b \xrightarrow{b} q_c \xrightarrow{c} q_a$ (deleting exactly $n$ occurrences each of $a, b, c$ at arbitrary positions) plus some number of self-loops deleting symbols of $\Gamma$. It reduces $w$ to $\epsilon$ iff $|w|_a = |w|_b = |w|_c$. Thus $L(N_2) = L_2$.

Combine $N_1$ and $N_2$ via Lemma 0 into a strictly $\epsilon$-free GJFA $M'$ over $\Gamma'$ with $L(M') = L_1 \cup L_2$.

- **If $L(M) = \Gamma^*$:** For every $w \in \Gamma'^*$, $\pi_\Gamma(w) \in \Gamma^* = L(M)$, so $w \in L_1 \subseteq L(M')$. Hence $L(M') = \Gamma'^*$, which is regular, context-free, and co-finite.
- **If $L(M) \ne \Gamma^*$:** Pick any word $u \in \Gamma^* \setminus L(M)$. Consider the regular language $R_u := u a^* b^* c^* \subseteq \Gamma'^*$. For any $i, j, k \ge 0$, writing $w = u a^i b^j c^k$:
  - $\pi_\Gamma(w) = u \notin L(M)$, so $w \notin L_1$;
  - $|w|_a = i$, $|w|_b = j$, $|w|_c = k$ (since $u \in \Gamma^*$ is disjoint from $\{a, b, c\}$), so $w \in L_2 \iff i = j = k$.

  Therefore
  $$L(M') \cap (u a^* b^* c^*) \;=\; \{u a^n b^n c^n \mid n \ge 0\}.$$
  This language is not context-free (standard pumping lemma on $u a^p b^p c^p$, where pumping cannot preserve $|w|_a = |w|_b = |w|_c$ while staying in $u a^* b^* c^*$ for any substring of length $\le p$). Because $\mathrm{CFL}$ (and $\mathrm{REG} \subset \mathrm{CFL}$) is closed under intersection with regular languages, $L(M')$ is neither context-free nor regular. Moreover, $\Gamma'^* \setminus L(M')$ contains the infinite set $\{u a^n b^n c^{n+1} \mid n \ge 0\}$, so $L(M')$ is not co-finite.

Thus $L(M) = \Gamma^*$ iff $L(M')$ is regular iff $L(M')$ is context-free iff $L(M')$ is co-finite. By Theorem 1, all three properties are undecidable. $\square$

---

## Theorem 3 (Undecidability of JFA-Recognizability of GJFA)

Given a strictly $\epsilon$-free GJFA $M$ over an alphabet $\Sigma$, it is undecidable whether $L(M) \in \mathbf{JFA}$ (i.e., whether $L(M)$ is accepted by a classical 1-letter jumping finite automaton).

### Proof

Recall from Meduna–Zemek (2012) (also `1511.08396` / Schmid 2015) that every language $L \in \mathbf{JFA}$ is **closed under permutation** ($\mathrm{perm}$-closed): if $w \in L$, then every anagram of $w$ lies in $L$. (Indeed, a JFA deletes one letter at a time from anywhere in the word, so the same sequence of transitions deletes any permutation of $w$.)

Given any strictly $\epsilon$-free GJFA $M$ over $\Gamma$ with $\epsilon \in L(M)$ (from Theorem 1), introduce two fresh distinct symbols $a, b \notin \Gamma$, put $\Gamma'' := \Gamma \cup \{a, b\}$, let $N_1$ accept $L_1 := \{w \in \Gamma''^* \mid \pi_\Gamma(w) \in L(M)\}$ exactly as in Theorem 2 (replacing $\{a, b, c\}$ by $\{a, b\}$), and let $N_D$ be the 1-state strictly $\epsilon$-free GJFA (start = accept = $q_D$) with transitions $(q_D, x, q_D)$ for all $x \in \Gamma$ and $(q_D, ab, q_D)$.

By induction on steps, $L(N_D) = \{w \in \Gamma''^* \mid \pi_{\{a, b\}}(w) \in D_1\}$, where $D_1 := \epsilon \leftarrow^* ab$ is the balanced Dyck language over $\{a, b\}$ (every deletion of $x \in \Gamma$ preserves $\pi_{\{a, b\}}$ and every deletion of $ab$ removes a contiguous $ab$ from $\pi_{\{a, b\}}$, conversely first deleting all $x \in \Gamma$ exposes $\pi_{\{a, b\}}(w) \in D_1$ which reduces to $\epsilon$ by deleting $ab$ factors). In particular, $ab \in D_1$ while $ba \notin D_1$ (no step can delete $ab$ from $ba$).

Form $M'' := N_1 \cup N_D$ via Lemma 0.
- If $L(M) = \Gamma^*$, then $L(M'') = \Gamma''^*$, which is trivially accepted by a 1-state JFA (self-loops on every letter of $\Gamma''$).
- If $L(M) \ne \Gamma^*$, pick any $u \in \Gamma^* \setminus L(M)$. Then $uab \in L(N_D) \subseteq L(M'')$ (since $\pi_{\{a,b\}}(uab) = ab \in D_1$), whereas $uba \notin L(N_1)$ (since $\pi_\Gamma(uba) = u \notin L(M)$) and $uba \notin L(N_D)$ (since $\pi_{\{a,b\}}(uba) = ba \notin D_1$). Thus $uba \notin L(M'')$ despite being a permutation of $uab$, so $L(M'')$ is not $\mathrm{perm}$-closed and hence $L(M'') \notin \mathbf{JFA}$.

*(Note: $M''$ simultaneously proves undecidability of regularity too, since $L(M'') \cap (ua^*b^*) = \{ua^nb^n \mid n \ge 0\} \notin \mathrm{REG}$!)* $\square$

---

## Remarks

1. **Counterexample to `arXiv:1511.08642v1` Theorem 5 (Vorel 2015):** In `1511.08642v1` §3, given a GNF CFG $G$, the automaton $M_G$ uses $P_{\mathrm{BU}} = \{b_i u_i\}$ and $P_{\mathrm{NB}} = \{A_i b_i\}$ in state $q_1$ (accepting by reducing to $A_S$), claiming that *"once an occurrence of some $b_i$ fails to be preceded by $A_i$, this situation lasts to the very end."* This fails for the 2-nonterminal grammar $G = \{A_1 \to x A_2,\; A_2 \to y A_1,\; A_1 \to z\}$ with start symbol $A_1$: we have $L(G) = (xy)^* z$, so $yxz \notin L(G)$, yet with $t = A_1 b_1 A_2 b_2$, the word $w = (ty)(tx)(tz)$ avoids $\Gamma^2 \setminus P_C$ and reduces to $A_1$ in state $q_1$ via 6 deletions:
   $$A_1b_1A_2b_2yA_1b_1A_2b_2xA_1b_1A_2b_2z \xrightarrow{b_2yA_1} A_1b_1A_2b_1A_2b_2xA_1b_1A_2b_2z \xrightarrow{A_1b_1} A_1b_1A_2b_1A_2b_2xA_2b_2z$$
   $$\xrightarrow{A_2b_2} A_1b_1A_2b_1xA_2b_2z \xrightarrow{b_1xA_2} A_1b_1A_2b_2z \xrightarrow{A_2b_2} A_1b_1z \xrightarrow{b_1z} A_1.$$
   (Here deleting $b_2 y A_1$ temporarily exposes $A_2 b_1$, which is subsequently repaired when $b_1 x A_2$ is deleted!) Moreover, `1511.08642v1` §3 also rejects $w = A_2 b_2 x_1$ even when $L(G) = \Sigma_T^*$ (when $A_S = A_1$), and indexes $P_{\mathrm{BU}}$ by $i = 1, \dots, m$ instead of $1, \dots, n$. Our Theorem 1 bypasses all of these issues entirely via a direct PCP reduction.

2. **Fixed alphabet size:** Using any fixed-size undecidable variant of PCP over $\{0, 1\}$ (e.g., $k = 5$ pairs, Neary 2015, or $k = 7$ pairs, Matiyasevich–Sénizergues 2005), Theorem 1 holds over a fixed 8-letter alphabet (resp. 10-letter), Theorem 2 over a fixed 11-letter alphabet (resp. 13-letter), and Theorem 3 over a fixed 10-letter alphabet (resp. 12-letter). Our main proofs above require only classical unbounded-$k$ PCP over $\{0, 1\}$.
