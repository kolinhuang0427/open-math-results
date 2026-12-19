# Negative Resolution of `Question que:extrSED` (`arXiv:1408.0629v5`)

**Theorem 1.** There exists a clause-set $F \in \mathcal{UHIT}'_{\delta=6} \cap \mathcal{SMU}' \cap \mathcal{MU}'_{\delta=6} \cap \mathcal{VMU}$ (hitting, saturated, nonsingular, variable-minimal, and minimally unsatisfiable, with $n(F) = 5$, $c(F) = 11$, $\delta(F) = 6$) such that:
1. $\mu\mathrm{vd}(F) = 8 = \mathrm{mnM}(6) = \mathrm{mnM}_h(6)$ (citing `Theorem thm:supminvdegk6` of `arXiv:1408.0629v5`, L4447–4449), and
2. $F \notin \mathcal{SED}$ (specifically, $\mathrm{surp}(F) = 5 < 6 = \delta(F)$, witnessed by $U := \{3, 4, 5\}$).

Consequently, `Question que:extrSED` of Kullmann and Zhao (`arXiv:1408.0629v5`, Section 12, L4072–4074) — *"Does $F \in \mathcal{SED}$ hold for all $F \in \mathcal{MU}_{\delta=k}$ with $\mu\mathrm{vd}(F) = \mathrm{mnM}(k)$?"* — has a **negative** answer (already at $k = 6$, the smallest deficiency with $\mathrm{mnM}(k) < \mathrm{nM}(k)$, and even when restricted to nonsingular hitting $\mathcal{UHIT}'$ formulas).

Moreover, the construction extends to an infinite family $\{F_s\}_{s \ge 0}$ in $\mathcal{UHIT}_{\delta=6} \cap \mathcal{SMU} \cap \mathcal{MU}_{\delta=6} \cap \mathcal{VMU}$ with $\mu\mathrm{vd}(F_s) = 8 = \mathrm{mnM}(6)$ and $\mathrm{surp}(F_s) = 5 < 6 = \delta(F_s)$.

---

## Proof of Theorem 1

Let $A_3(\{3, 4, 5\}) := \{\{\varepsilon_3 \cdot 3, \varepsilon_4 \cdot 4, \varepsilon_5 \cdot 5\} : \varepsilon_3, \varepsilon_4, \varepsilon_5 \in \{+1, -1\}\}$ be the $8$ full clauses over $\{3, 4, 5\}$. On the $5$-variable set $V := \{1, 2, 3, 4, 5\}$, define
$$F := M(\{1, 2\}) \;\sqcup\; \{D \cup \{-1, -2\} : D \in A_3(\{3, 4, 5\})\},$$
where $M(\{1, 2\}) := \{\{1, 2\},\; \{-1, 2\},\; \{1, -2\}\}$ (the exact notation of `arXiv:1408.0629v5`, L4028).

Explicitly, $F$ consists of the $11$ clauses:
- $\{1, 2\},\; \{-1, 2\},\; \{1, -2\}$,
- $\{3, 4, 5, -1, -2\},\; \{-3, 4, 5, -1, -2\},\; \{3, -4, 5, -1, -2\},\; \{-3, -4, 5, -1, -2\}$,
- $\{3, 4, -5, -1, -2\},\; \{-3, 4, -5, -1, -2\},\; \{3, -4, -5, -1, -2\},\; \{-3, -4, -5, -1, -2\}$.

We verify every property directly:

1. **Sizes and deficiency:** The $3$ clauses of $M(\{1,2\})$ have length $2$ and are pairwise distinct; the $8$ clauses of $\{D \cup \{-1,-2\} : D \in A_3(\{3,4,5\})\}$ have length $5$ and are pairwise distinct. Thus $n(F) = 5$, $c(F) = 3 + 8 = 11$, and $\delta(F) = 11 - 5 = 6$.

2. **Hitting ($\mathcal{UHIT}$), minimal unsatisfiability ($\mathcal{MU}$), and saturation ($\mathcal{SMU}$):**
   - *Pairwise clashing (hitting):* Within $M(\{1,2\})$, $\{1,2\}$ clashes with $\{-1,2\}$ on $1$ and with $\{1,-2\}$ on $2$, while $\{-1,2\}$ and $\{1,-2\}$ clash on $1$ and $2$. Every clause of $M(\{1,2\})$ contains at least one of $+1, +2$, so it clashes with every $D \cup \{-1,-2\}$ (which contains both $-1$ and $-2$). Any two distinct clauses $D_1 \cup \{-1,-2\}$ and $D_2 \cup \{-1,-2\}$ differ in at least one sign on $\{3, 4, 5\}$, hence clash there.
   - *Unsatisfiability:* Every total assignment $\tau : V \to \{0, 1\}$ falsifies a clause of $F$: if $(\tau(1), \tau(2)) \in \{(0,0), (1,0), (0,1)\}$, it falsifies $\{1,2\}, \{-1,2\}$, or $\{1,-2\}$ respectively; if $(\tau(1), \tau(2)) = (1, 1)$, it falsifies the unique $D \in A_3(\{3,4,5\})$ matching $(\tau(3), \tau(4), \tau(5))$, and hence falsifies $D \cup \{-1, -2\}$.
   - *Exact partition / minimal unsatisfiability:* Since $F$ is hitting and unsatisfiable, each total assignment falsifies a **unique** clause of $F$; moreover, each clause $C \in F$ is falsified by at least $2^{5 - |C|} \ge 1$ assignment(s), which therefore satisfy $F \setminus \{C\}$. Thus $F \in \mathcal{UHIT}_{\delta=6} \subset \mathcal{MU}_{\delta=6}$.
   - *Saturation:* Every hitting unsatisfiable clause-set is saturated: if $C \in F$ and a literal $\ell$ satisfies $\mathrm{var}(\ell) \notin \mathrm{var}(C)$ (which can only occur for $C \in M(\{1,2\})$ and $\mathrm{var}(\ell) \in \{3,4,5\}$), pick any assignment $\tau$ falsifying $C$ and set $\tau(\ell) = 1$; since $F$ is hitting, $\tau$ satisfies every clause of $F \setminus \{C\}$, and it satisfies $C \cup \{\ell\}$ via $\ell$. Thus $F \in \mathcal{SMU}$.

3. **Nonsingularity and exact $\mu\mathrm{vd}(F) = 8 = \mathrm{mnM}(6)$:**
   - For $v \in \{1, 2\}$: $\mathrm{ld}_F(+v) = 2$ (from $M(\{1,2\})$), $\mathrm{ld}_F(-v) = 1 + 8 = 9$, so $\mathrm{vd}_F(v) = 11$.
   - For $v \in \{3, 4, 5\}$: $\mathrm{ld}_F(+v) = 4$ and $\mathrm{ld}_F(-v) = 4$ (from $A_3(\{3,4,5\})$), so $\mathrm{vd}_F(v) = 8$.

   Thus every literal occurs at least twice (so $F \in \mathcal{UHIT}' \cap \mathcal{SMU}' \cap \mathcal{MU}'$), and
   $$\mu\mathrm{vd}(F) = \min(11, 11, 8, 8, 8) = 8 = \mathrm{mnM}(6) = \mathrm{mnM}_h(6)$$
   by `Theorem thm:supminvdegk6` (`arXiv:1408.0629v5`, L4447–4449).

4. **Variable-minimality ($\mathcal{VMU}$):** Every clause of $F$ contains $v$ or $-v$ for each $v \in \{1, 2\}$, so removing all clauses containing $v \in \{1, 2\}$ leaves $\emptyset$ (trivially satisfiable). Removing all clauses containing $v \in \{3, 4, 5\}$ leaves $M(\{1,2\})$, which is satisfied by $(1, 1)$. Thus $F \in \mathcal{VMU}$.

5. **$F \notin \mathcal{SED}$:** Recall from `Definition def:surp` (`arXiv:1408.0629v5`, L2578–2583) that
   $$\mathrm{surp}(F) = \min_{\emptyset \ne V' \subseteq V} \bigl(|\{C \in F : \mathrm{var}(C) \cap V' \ne \emptyset\}| - |V'|\bigr),$$
   and $F \in \mathcal{SED}$ iff $\mathrm{surp}(F) = \delta(F)$. Take $U := \{3, 4, 5\} \subsetneq V$. The clauses of $F$ intersecting $U$ are precisely the $8$ clauses $\{D \cup \{-1, -2\} : D \in A_3(\{3, 4, 5\})\}$ (none of $M(\{1,2\})$ meets $U$). Hence
   $$\delta(F[U]) = 8 - 3 = 5 < 6 = \delta(F).$$
   Thus $\mathrm{surp}(F) \le 5 < \delta(F)$, so $F \notin \mathcal{SED}$. (In fact, every other non-empty $V' \subseteq V$ has $\delta(F[V']) \ge 6$: if $V'$ meets $\{1,2\}$ then all $11$ clauses meet $V'$, giving $11 - |V'| \ge 6$; if $V' \subsetneq \{3,4,5\}$ has size $1$ or $2$, all $8$ padded $A_3$ clauses meet $V'$, giving $8 - |V'| \ge 6$. Hence $\mathrm{surp}(F) = 5$.) $\square$

---

## Infinite Family at $k = 6$

For every integer $s \ge 0$, introduce $s$ fresh variables $w_1, \dots, w_s$ (labelled $6, \dots, 5 + s$) and set
$$F_s := M(\{1, 2\}) \;\sqcup\; \bigl\{\{w_j, -1, -2, -w_1, \dots, -w_{j-1}\} : j = 1, \dots, s\bigr\} \;\sqcup\; \bigl\{D \cup \{-1, -2, -w_1, \dots, -w_s\} : D \in A_3(\{3, 4, 5\})\bigr\}.$$
(For $s = 0$, $F_0 = F$.)
- $n(F_s) = 5 + s$, $c(F_s) = 3 + s + 8 = 11 + s$, so $\delta(F_s) = 6$.
- Every pair of clauses clashes: the new chain clauses clash pairwise on their smallest differing index $w_j$; each clashes with $M(\{1,2\})$ on $\{1,2\}$; each clashes with every padded $A_3$ clause on $w_j$ (positive in the chain clause, negative in the padded $A_3$ clause).
- Weight sum: $\frac{3}{4} + \sum_{j=1}^{s} 2^{-(j+2)} + 8 \cdot 2^{-(5+s)} = \frac{3}{4} + \left(\frac{1}{4} - 2^{-(2+s)}\right) + 2^{-(2+s)} = 1$, so every assignment falsifies a unique clause! Thus $F_s \in \mathcal{UHIT}_{\delta=6} \cap \mathcal{SMU} \cap \mathcal{MU}_{\delta=6} \cap \mathcal{VMU}$ (and $F_0$ is additionally nonsingular).
- Variable degrees: $\mathrm{vd}(1) = \mathrm{vd}(2) = 11 + s$, $\mathrm{vd}(3) = \mathrm{vd}(4) = \mathrm{vd}(5) = 8$, and $\mathrm{vd}(w_j) = (s - j + 1) + 8 \ge 9$. Hence $\mu\mathrm{vd}(F_s) = 8 = \mathrm{mnM}(6)$.
- Taking $U := \{3, 4, 5\}$ gives $\delta(F_s[U]) = 8 - 3 = 5 < 6 = \delta(F_s)$, so $F_s \notin \mathcal{SED}$ (with exact $\mathrm{surp}(F_s) = 5$).

*(Remark: Notice that `Example exp:consharpness` of `arXiv:1408.0629v5` (L4070) observed that if $\mathrm{mnM}(k) = \mathrm{nM}(k) - 1$ and $F \notin \mathcal{SED}$, then $\mathrm{surp}(F) = k - 1$ and $k - 1 \notin J$, where $J = \{1, 4, 11, 26, 57, \dots\}$ (`def:jump`, L3320–3323). Our witness $F = F_0$ realizes this exact possibility at the very first deficiency $k = 6$ where $\mathrm{mnM}(k) = \mathrm{nM}(k) - 1$, with $\mathrm{surp}(F_0) = k - 1 = 5 \notin J$.)*
