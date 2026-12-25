# Unconditional Disproof of the Bounded-Update Conjecture and Winslett Single-Clause Open Problem in Gogic, Papadimitriou, and Sideri (JAIR 1998)

## 1. Preliminaries and Exact Definitions

Let $V$ be a finite set of propositional variables. A *truth assignment* (or *model*) over $V$ is a map $m : V \to \{0, 1\}$, equivalently an element of $\{0, 1\}^V$. For a propositional formula $\Psi$ over $V$, let $\mu(\Psi) \subseteq \{0, 1\}^V$ denote its set of models.

- A **Horn clause** over $V$ is a disjunction of literals containing at most one positive literal. We write a definite Horn clause $\neg b_1 \lor \dots \lor \neg b_r \lor h$ as $(B \to h)$ with body $B = \{b_1, \dots, b_r\} \subseteq V$ and head $h \in V$, and a negative Horn clause $\neg b_1 \lor \dots \lor \neg b_r$ as $(B \to \bot)$ with body $B$ and empty head $\bot$. A **Horn formula** (Horn CNF) over $V$ is a finite conjunction of Horn clauses over $V$.
- For $m_1, m_2 \in \{0, 1\}^V$, their **coordinatewise AND** $m_1 \land m_2 \in \{0, 1\}^V$ is defined by $(m_1 \land m_2)(v) = \min(m_1(v), m_2(v))$. By the classic characterization of Horn theories (McKinsey 1943; Horn 1951; cited in Gogic–Papadimitriou–Sideri §4.2, p. 31), a subset $M \subseteq \{0, 1\}^V$ is the model set of a Horn CNF over $V$ if and only if $M$ is closed under coordinatewise AND.
- The **Horn envelope** $\overline{\Psi}$ of $\Psi$ (§2, p. 26) is the strongest Horn formula over $V$ implied by $\Psi$; semantically,
  $$\mu(\overline{\Psi}) = \operatorname{cl}_{\land}(\mu(\Psi)),$$
  the smallest superset of $\mu(\Psi)$ closed under non-empty finite coordinatewise ANDs.
- For $m, m' \in \{0, 1\}^V$, let $\Delta(m, m') := \{v \in V : m(v) \neq m'(v)\}$ be their symmetric difference and $d_H(m, m') := |\Delta(m, m')|$ their Hamming distance. Following §2 (p. 27) of Gogic, Papadimitriou, and Sideri (1998), the five model-based update/revision formalisms for $\Gamma + \phi$ (assuming $\mu(\Gamma), \mu(\phi) \neq \emptyset$; if either is empty, $\mu(\Gamma + \phi) = \emptyset$) are:
  1. **Winslett ($+_W$):** Always (whether or not $\Gamma \land \phi$ is satisfiable),
     $$\mu(\Gamma +_W \phi) = \bigcup_{m \in \mu(\Gamma)} \min_{\subseteq}(\mu(\phi), m), \qquad \min_{\subseteq}(S, m) := \{m' \in S : \neg \exists m'' \in S,\; \Delta(m, m'') \subsetneq \Delta(m, m')\}.$$
  2. **Borgida ($+_B$):** $\mu(\Gamma +_B \phi) = \mu(\Gamma \land \phi)$ if $\Gamma \land \phi$ is satisfiable, and $\mu(\Gamma +_W \phi)$ otherwise.
  3. **Forbus ($+_F$):** $\mu(\Gamma +_F \phi) = \mu(\Gamma \land \phi)$ if $\Gamma \land \phi$ is satisfiable, and $\bigcup_{m \in \mu(\Gamma)} \arg\min_{m' \in \mu(\phi)} d_H(m, m')$ otherwise. (Note: Theorem 3 below uses $\Gamma'_m \land \phi_{BFW}$ unsatisfiable, so it applies identically both under the paper's §2 consistency-shortcut definition and under unconditional per-model Hamming minimization.)
  4. **Dalal ($+_D$):** Let $d^* := \min\{d_H(m, m') : m \in \mu(\Gamma),\; m' \in \mu(\phi)\}$. Then
     $$\mu(\Gamma +_D \phi) = \{m' \in \mu(\phi) : \exists m \in \mu(\Gamma),\; d_H(m, m') = d^*\}.$$
  5. **Satoh ($+_S$):** Let $\mathcal{D}^* := \min_{\subseteq}\{\Delta(m, m') : m \in \mu(\Gamma),\; m' \in \mu(\phi)\}$. Then
     $$\mu(\Gamma +_S \phi) = \{m' \in \mu(\phi) : \exists m \in \mu(\Gamma),\; \Delta(m, m') \in \mathcal{D}^*\}.$$

---

## 2. The Core Exponential Envelope Lemma

For any integer $m \ge 1$, define the variable set
$$Y_m := \{w\} \cup \{u_1, \dots, u_m, v_1, \dots, v_m, t_1, \dots, t_m\} \qquad (|Y_m| = 3m + 1),$$
and the definite Horn CNF $H_1^{(m)}$ over $Y_m$ consisting of $2m + 1$ clauses:
$$H_1^{(m)} := \bigwedge_{i=1}^m \big((u_i \to t_i) \land (v_i \to t_i)\big) \;\land\; (t_1 \land \dots \land t_m \to w).$$
Let $\mu_Y(H_1^{(m)}), \mu_Y(w) \subseteq \{0, 1\}^{Y_m}$ be the model sets of $H_1^{(m)}$ and of the unit clause $(w)$ over $Y_m$, and define their meet-closure:
$$M_0 := \operatorname{cl}_{\land}\!\big(\mu_Y(H_1^{(m)}) \cup \mu_Y(w)\big) \subseteq \{0, 1\}^{Y_m}.$$
For each choice tuple $c = (c_1, \dots, c_m) \in \prod_{i=1}^m \{u_i, v_i\}$ (of which there are $2^m$), define:
- the definite Horn clause $D_c := (c_1 \land \dots \land c_m \to w)$ over $Y_m$, and
- the assignment $\alpha_c \in \{0, 1\}^{Y_m}$ setting $\alpha_c(c_i) = 1$ for all $1 \le i \le m$, and $\alpha_c(y) = 0$ for all $y \in Y_m \setminus \{c_1, \dots, c_m\}$.

### Lemma 1 (Unique Forced Clause per Choice Vector)

For every $m \ge 1$ and every $c = (c_1, \dots, c_m) \in \prod_{i=1}^m \{u_i, v_i\}$:

1. Every model $y \in M_0$ satisfies $D_c$, and hence $\alpha_c \notin M_0$.
2. If $E$ is **any** Horn clause over $Y_m$ that is satisfied by every $y \in M_0$ and falsified by $\alpha_c$, then $E$ is identically equal to $D_c = (c_1 \land \dots \land c_m \to w)$.

**Proof.**
*(1)* Let $y \in \mu_Y(H_1^{(m)})$. If $y(c_i) = 1$ for every $i \in \{1, \dots, m\}$, then each clause $(c_i \to t_i)$ of $H_1^{(m)}$ forces $y(t_i) = 1$, and then $(t_1 \land \dots \land t_m \to w)$ forces $y(w) = 1$; thus $y$ satisfies $D_c$. Every $y \in \mu_Y(w)$ satisfies $y(w) = 1$ and hence trivially satisfies $D_c$. Because $D_c$ is a Horn clause, the set $\mu_Y(D_c)$ is closed under coordinatewise AND, so $M_0 = \operatorname{cl}_{\land}(\mu_Y(H_1^{(m)}) \cup \mu_Y(w)) \subseteq \mu_Y(D_c)$. Since $\alpha_c(c_i) = 1$ for all $i$ and $\alpha_c(w) = 0$, $\alpha_c$ falsifies $D_c$, whence $\alpha_c \notin M_0$.

*(2)* Let $E = (B \to h)$ ($B \subseteq Y_m$, $h \in Y_m \cup \{\bot\}$) be a Horn clause over $Y_m$ satisfied by every $y \in M_0$ and falsified by $\alpha_c$. Since $\alpha_c$ falsifies $E$, we must have $\alpha_c(p) = 1$ for all $p \in B$ and (if $h \neq \bot$) $\alpha_c(h) = 0$. Therefore:
$$B \subseteq \{c_1, \dots, c_m\} \qquad \text{and} \qquad h \in \big(Y_m \setminus \{c_1, \dots, c_m\}\big) \cup \{\bot\}.$$

- **The head must be $h = w$:**
  - If $h = \bot$, then the all-$1$ assignment $1^{Y_m} \in \mu_Y(w) \subseteq M_0$ satisfies every variable in $B$ and falsifies $(B \to \bot)$, a contradiction.
  - If $h = y_0 \in Y_m \setminus (\{c_1, \dots, c_m\} \cup \{w\})$, define $\beta^{(y_0)} \in \{0, 1\}^{Y_m}$ by $\beta^{(y_0)}(y_0) = 0$ and $\beta^{(y_0)}(y) = 1$ for all $y \in Y_m \setminus \{y_0\}$. Because $y_0 \neq w$, we have $\beta^{(y_0)}(w) = 1$, so $\beta^{(y_0)} \in \mu_Y(w) \subseteq M_0$. Because $y_0 \notin \{c_1, \dots, c_m\} \supseteq B$, $\beta^{(y_0)}$ sets every variable in $B$ to $1$ while setting $y_0 = 0$, falsifying $E$, a contradiction.
  - Consequently $h = w$.

- **The body must be $B = \{c_1, \dots, c_m\}$:**
  - Suppose for contradiction that $c_j \notin B$ for some $j \in \{1, \dots, m\}$. Define $\gamma^{(j)} \in \{0, 1\}^{Y_m}$ by setting
    $$\gamma^{(j)}(u_j) = \gamma^{(j)}(v_j) = \gamma^{(j)}(t_j) = \gamma^{(j)}(w) = 0,$$
    and $\gamma^{(j)}(y) = 1$ for all other $y \in Y_m$. We check $\gamma^{(j)} \in \mu_Y(H_1^{(m)})$: for $i \neq j$, $\gamma^{(j)}(t_i) = 1$ satisfies $(u_i \to t_i)$ and $(v_i \to t_i)$; for $i = j$, $\gamma^{(j)}(u_j) = \gamma^{(j)}(v_j) = 0$ satisfies $(u_j \to t_j)$ and $(v_j \to t_j)$; and $\gamma^{(j)}(t_j) = 0$ satisfies $(t_1 \land \dots \land t_m \to w)$. Thus $\gamma^{(j)} \in \mu_Y(H_1^{(m)}) \subseteq M_0$. However, for every $p \in B \subseteq \{c_1, \dots, c_m\} \setminus \{c_j\}$, we have $\gamma^{(j)}(p) = 1$, while $\gamma^{(j)}(w) = 0$; hence $\gamma^{(j)}$ falsifies $E = (B \to w)$, a contradiction.

Thus $B = \{c_1, \dots, c_m\}$ and $h = w$, i.e., $E = D_c$. $\square$

---

## 3. The Counterexample Family and Unconditional Disproofs Across All Five Formalisms

For every $m \ge 1$, introduce two control variables $x_1, z$ disjoint from $Y_m$, let $V_m := \{x_1, z\} \cup Y_m$ ($|V_m| = 3m + 3$), and define the Horn CNF $\Gamma_m$ over $V_m$ consisting of $2m + 3$ Horn clauses (total literals $7m + 6$):
$$\Gamma_m := (\neg x_1 \lor \neg z) \;\land\; (x_1 \to w) \;\land\; \bigwedge_{i=1}^m \big((z \land u_i \to t_i) \land (z \land v_i \to t_i)\big) \;\land\; (z \land t_1 \land \dots \land t_m \to w).$$
Writing assignments on $V_m$ as $(a_1, a_2, y) \in \{0, 1\}^2 \times \{0, 1\}^{Y_m}$ where $a_1 = m(x_1)$ and $a_2 = m(z)$, the model set $\mu(\Gamma_m)$ partitions cleanly into four $(x_1, z)$-slices:
- $(1, 1)$-slice: $\emptyset$ (excluded by $\neg x_1 \lor \neg z$);
- $(1, 0)$-slice: $\mu_Y(w)$ (only $x_1 \to w$ is active);
- $(0, 1)$-slice: $\mu_Y(H_1^{(m)})$ (only the $z$-guarded clauses of $H_1^{(m)}$ are active);
- $(0, 0)$-slice: $\{0, 1\}^{Y_m}$ (every clause of $\Gamma_m$ contains $\neg x_1$ or $\neg z$).

Notice that $1^{Y_m} \in \mu_Y(H_1^{(m)}) \cap \mu_Y(w)$, so the $(1, 0)$, $(0, 1)$, and $(0, 0)$ slices are all non-empty.

### Theorem 1 (Winslett, Single 2-Literal Definite Horn Clause $\phi_W$)

Let $\phi_W := (\neg x_1 \lor z)$ (a single 2-literal definite Horn clause on 2 variables). For every $m \ge 1$, **every** Horn CNF $F$ over $V_m$ logically equivalent to $\overline{\Gamma_m +_W \phi_W}$ contains all $2^m$ distinct Horn clauses
$$C_c := (z \land c_1 \land \dots \land c_m \to w) \qquad \Big(c \in \prod_{i=1}^m \{u_i, v_i\}\Big),$$
and therefore has at least $2^m$ clauses.

**Proof.**
First, compute $\mu(\Gamma_m +_W \phi_W)$. The formula $\phi_W = (\neg x_1 \lor z)$ is satisfied by every $(a_1, a_2, y)$ except those with $(a_1, a_2) = (1, 0)$.
- For every $m \in \mu(\Gamma_m)$ with $(a_1, a_2) \in \{(0, 0), (0, 1)\}$, we already have $m \in \mu(\phi_W)$, so $\min_{\subseteq}(\mu(\phi_W), m) = \{m\}$.
- For every $m = (1, 0, y) \in \mu(\Gamma_m)$ (so $y \in \mu_Y(w)$), every model $m' = (a'_1, a'_2, y') \in \mu(\phi_W)$ satisfies $(a'_1, a'_2) \neq (1, 0)$, so $\Delta(m, m')$ contains at least one of $x_1$ or $z$. Both $(0, 0, y)$ ($\Delta = \{x_1\}$) and $(1, 1, y)$ ($\Delta = \{z\}$) lie in $\mu(\phi_W)$; any other $m' \in \mu(\phi_W)$ either flips both $x_1, z$ or flips some variable in $Y_m$, so $\Delta(m, m')$ strictly contains $\{x_1\}$ or $\{z\}$. Hence $\min_{\subseteq}(\mu(\phi_W), (1, 0, y)) = \{(0, 0, y), (1, 1, y)\}$.

Taking the union over all $m \in \mu(\Gamma_m)$ yields
$$\mu(\Gamma_m +_W \phi_W) = \big(\{(0, 0)\} \times \{0, 1\}^{Y_m}\big) \;\cup\; \big(\{(0, 1)\} \times \mu_Y(H_1^{(m)})\big) \;\cup\; \big(\{(1, 1)\} \times \mu_Y(w)\big).$$

Next, we determine the $(0, 1)$-slice of $\mu(\overline{\Gamma_m +_W \phi_W}) = \operatorname{cl}_{\land}(\mu(\Gamma_m +_W \phi_W))$:
- *($\subseteq$):* For a non-empty finite coordinatewise AND of models in $\mu(\Gamma_m +_W \phi_W)$ to have $z = 1$, every factor must have $z = 1$, hence must belong to $(\{(0, 1)\} \times \mu_Y(H_1^{(m)})) \cup (\{(1, 1)\} \times \mu_Y(w))$. Its $Y_m$-projection therefore lies in $\operatorname{cl}_{\land}(\mu_Y(H_1^{(m)}) \cup \mu_Y(w)) = M_0$.
- *($\supseteq$):* Every $y \in \mu_Y(H_1^{(m)})$ satisfies $(0, 1, y) \in \mu(\Gamma_m +_W \phi_W)$. Every $y \in \mu_Y(w)$ satisfies $(1, 1, y) \in \mu(\Gamma_m +_W \phi_W)$; since $1^{Y_m} \in \mu_Y(H_1^{(m)})$, we have $(0, 1, 1^{Y_m}) \in \mu(\Gamma_m +_W \phi_W)$ and thus $(0, 1, y) = (0, 1, 1^{Y_m}) \land (1, 1, y) \in \mu(\overline{\Gamma_m +_W \phi_W})$. Because the $(0, 1)$-slice of any AND-closed set is AND-closed, it contains all of $M_0$.

Hence $\{y \in \{0, 1\}^{Y_m} : (0, 1, y) \in \mu(\overline{\Gamma_m +_W \phi_W})\} = M_0$.

Now let $F$ be any Horn CNF over $V_m$ equivalent to $\overline{\Gamma_m +_W \phi_W}$, and fix $c \in \prod_{i=1}^m \{u_i, v_i\}$. Consider $\tilde{\alpha}_c := (0, 1, \alpha_c) \in \{0, 1\}^{V_m}$. By Lemma 1(1), $\alpha_c \notin M_0$, so $\tilde{\alpha}_c \notin \mu(F)$, and thus $F$ contains some Horn clause $C$ falsified by $\tilde{\alpha}_c$.
- Since $\tilde{\alpha}_c(x_1) = 0$, we have $x_1 \notin \operatorname{Body}(C)$. Moreover, $\operatorname{Head}(C) \neq x_1$: otherwise the model $(0, 1, 1^{Y_m}) \in \mu(\Gamma_m +_W \phi_W) \subseteq \mu(F)$ would satisfy $\operatorname{Body}(C) \subseteq \{z, c_1, \dots, c_m\}$ while setting $x_1 = 0$, falsifying $C$. Hence $C$ does not contain $x_1$ at all.
- Since $\tilde{\alpha}_c(z) = 1$, we have $\operatorname{Head}(C) \neq z$. Let $E := C[z \leftarrow 1]$ be the Horn clause over $Y_m$ obtained by removing $\neg z$ (if present) from $C$. Every $y \in M_0$ satisfies $(0, 1, y) \in \mu(F)$, hence satisfies $E$; and $\alpha_c$ falsifies $E$. By Lemma 1(2), $E = D_c = (c_1 \land \dots \land c_m \to w)$.
- Finally, $z$ must belong to $\operatorname{Body}(C)$: otherwise $C = D_c$ would be falsified by $(0, 0, \alpha_c) \in \mu(\Gamma_m +_W \phi_W) \subseteq \mu(F)$.

Therefore $C = (z \land c_1 \land \dots \land c_m \to w) = C_c$. This holds for all $2^m$ choices of $c$, so $|F| \ge 2^m$. $\square$

*(Remark: $\Gamma_m \land \phi_W$ is satisfiable — e.g., $(0, 0, 0^{Y_m})$ and $(0, 1, 1^{Y_m})$ are models — so Theorem 1 directly refutes both the §4.1 Winslett single-clause open problem and the §4/§4.3 bounded-variable conjecture.)*

---

### Theorem 2 (Dalal and Satoh, 2-Variable Inconsistent Definite Horn Formula $\phi_{DS}$)

Let $\phi_{DS} := x_1 \land z$ (two unit clauses on 2 variables). Then $\Gamma_m \land \phi_{DS}$ is unsatisfiable, and for every $m \ge 1$, **every** Horn CNF $F$ over $V_m$ logically equivalent to $\overline{\Gamma_m +_D \phi_{DS}} = \overline{\Gamma_m +_S \phi_{DS}}$ has at least $2^m$ distinct clauses.

**Proof.**
Because $\Gamma_m$ contains $(\neg x_1 \lor \neg z)$, $\Gamma_m \land \phi_{DS}$ is unsatisfiable. Every model of $\phi_{DS}$ has the form $m' = (1, 1, y')$. For any $m = (a_1, a_2, y) \in \mu(\Gamma_m)$:
$$\Delta(m, m') = \Delta((a_1, a_2), (1, 1)) \cup \Delta(y, y').$$
- For $(1, 0, y) \in \mu(\Gamma_m)$ ($y \in \mu_Y(w)$) and $y' = y$: $\Delta = \{z\}$ ($d_H = 1$).
- For $(0, 1, y) \in \mu(\Gamma_m)$ ($y \in \mu_Y(H_1^{(m)})$) and $y' = y$: $\Delta = \{x_1\}$ ($d_H = 1$).
- For $(0, 0, y) \in \mu(\Gamma_m)$: $\Delta \supseteq \{x_1, z\}$ ($d_H \ge 2$), strictly dominated under both $d_H$ and $\subseteq$ by $\{x_1\}$ and $\{z\}$ (both achieved since $1^{Y_m} \in \mu_Y(H_1^{(m)}) \cap \mu_Y(w)$).
- Any choice with $y' \neq y$ strictly increases both $\Delta$ (under $\subseteq$) and $d_H$.

Hence $d^* = 1$ (Dalal) and $\mathcal{D}^* = \{\{x_1\}, \{z\}\}$ (Satoh), giving identically:
$$\mu(\Gamma_m +_D \phi_{DS}) = \mu(\Gamma_m +_S \phi_{DS}) = \{(1, 1)\} \times \big(\mu_Y(H_1^{(m)}) \cup \mu_Y(w)\big),$$
and therefore $\mu(\overline{\Gamma_m +_D \phi_{DS}}) = \mu(\overline{\Gamma_m +_S \phi_{DS}}) = \{(1, 1)\} \times M_0$.

Let $F$ be any Horn CNF over $V_m$ equivalent to $\overline{\Gamma_m +_{D/S} \phi_{DS}}$. For each $c \in \prod_{i=1}^m \{u_i, v_i\}$, the assignment $\tilde{\alpha}_c := (1, 1, \alpha_c)$ lies outside $\mu(F)$ by Lemma 1(1), so some clause $C_c \in F$ is falsified by $\tilde{\alpha}_c$. Because $\tilde{\alpha}_c(x_1) = \tilde{\alpha}_c(z) = 1$, neither $x_1$ nor $z$ can be $\operatorname{Head}(C_c)$. Thus $E_c := C_c[x_1 \leftarrow 1, z \leftarrow 1]$ is a Horn clause over $Y_m$ satisfied by every $y \in M_0$ and falsified by $\alpha_c$. By Lemma 1(2), $E_c = D_c$, so $\operatorname{Head}(C_c) = w$ and $\operatorname{Body}(C_c) \cap Y_m = \{c_1, \dots, c_m\}$. Since the sets $\{c_1, \dots, c_m\}$ are pairwise distinct across all $2^m$ choices of $c$, the clauses $C_c \in F$ are pairwise distinct, whence $|F| \ge 2^m$. $\square$

---

### Theorem 3 (Borgida, Forbus, and Winslett Simultaneously, 3-Variable Inconsistent Definite Horn Formula $\phi_{BFW}$)

Introduce one fresh variable $x_3$, let $V'_m := V_m \cup \{x_3\}$ ($|V'_m| = 3m + 4$), define the Horn CNF $\Gamma'_m := \Gamma_m \land (\neg x_3)$ ($2m + 4$ clauses), and define the 3-variable definite Horn formula
$$\phi_{BFW} := x_3 \;\land\; (\neg x_1 \lor z) \;\land\; (\neg z \lor x_1).$$
Then $\Gamma'_m \land \phi_{BFW}$ is unsatisfiable, and for every $m \ge 1$, **every** Horn CNF $F$ over $V'_m$ logically equivalent to $\overline{\Gamma'_m +_B \phi_{BFW}} = \overline{\Gamma'_m +_F \phi_{BFW}} = \overline{\Gamma'_m +_W \phi_{BFW}}$ has at least $2^m$ distinct clauses.

**Proof.**
Write assignments on $V'_m$ as $(a_1, a_2, a_3, y) \in \{0, 1\}^3 \times \{0, 1\}^{Y_m}$ where $a_3 = m(x_3)$. Since $\Gamma'_m \models \neg x_3$ and $\phi_{BFW} \models x_3$, $\Gamma'_m \land \phi_{BFW}$ is unsatisfiable. The models of $\phi_{BFW}$ are $\{(0, 0, 1), (1, 1, 1)\} \times \{0, 1\}^{Y_m}$, while the models of $\Gamma'_m$ have $(a_1, a_2, a_3) \in \{(0, 0, 0), (1, 0, 0), (0, 1, 0)\}$:
- For $m = (0, 0, 0, y) \in \mu(\Gamma'_m)$: the model $(0, 0, 1, y) \in \mu(\phi_{BFW})$ has $\Delta = \{x_3\}$ ($d_H = 1$). Any other model of $\phi_{BFW}$ either flips some variable in $Y_m$ (so $\Delta \supsetneq \{x_3\}$ and $d_H \ge 2$) or has $(a'_1, a'_2, a'_3) = (1, 1, 1)$ (so $\Delta \supseteq \{x_1, z, x_3\} \supsetneq \{x_3\}$ and $d_H \ge 3$). Thus $(0, 0, 0, y)$ projects **uniquely** to $(0, 0, 1, y)$ under both $\subseteq$-minimality and Hamming-distance minimality.
- For $m = (1, 0, 0, y) \in \mu(\Gamma'_m)$ ($y \in \mu_Y(w)$): $(0, 0, 1, y)$ has $\Delta = \{x_1, x_3\}$ ($d_H = 2$) and $(1, 1, 1, y)$ has $\Delta = \{z, x_3\}$ ($d_H = 2$). These two difference sets are $\subseteq$-incomparable and both achieve the minimum Hamming distance $2$; flipping any variable in $Y_m$ strictly enlarges $\Delta$ under both $\subseteq$ and $|\cdot|$. Hence $(1, 0, 0, y)$ projects to $\{(0, 0, 1, y), (1, 1, 1, y)\}$ under both $\subseteq$ and $d_H$.
- For $m = (0, 1, 0, y) \in \mu(\Gamma'_m)$ ($y \in \mu_Y(H_1^{(m)})$): symmetrically, $(0, 1, 0, y)$ projects to $\{(0, 0, 1, y), (1, 1, 1, y)\}$ under both $\subseteq$ and $d_H$.

Therefore, under Borgida, Forbus (both with and without the consistency shortcut), and Winslett identically:
$$\mu(\Gamma'_m +_{B/F/W} \phi_{BFW}) = \big(\{(0, 0, 1)\} \times \{0, 1\}^{Y_m}\big) \;\cup\; \big(\{(1, 1, 1)\} \times (\mu_Y(H_1^{(m)}) \cup \mu_Y(w))\big).$$
Since coordinatewise AND with any vector having $(a_1, a_2, a_3) = (0, 0, 1)$ forces $a_1 = a_2 = 0$, a finite coordinatewise AND of elements in $\mu(\Gamma'_m +_{B/F/W} \phi_{BFW})$ has $(a_1, a_2, a_3) = (1, 1, 1)$ if and only if every factor has $(a_1, a_2, a_3) = (1, 1, 1)$. Consequently, the $(1, 1, 1)$-slice of $\mu(\overline{\Gamma'_m +_{B/F/W} \phi_{BFW}})$ equals $M_0$.

Now let $F$ be any Horn CNF over $V'_m$ equivalent to $\overline{\Gamma'_m +_{B/F/W} \phi_{BFW}}$, and for each $c \in \prod_{i=1}^m \{u_i, v_i\}$ let $\tilde{\alpha}_c := (1, 1, 1, \alpha_c) \notin \mu(F)$. Some clause $C_c \in F$ is falsified by $\tilde{\alpha}_c$. Because $\tilde{\alpha}_c(x_1) = \tilde{\alpha}_c(z) = \tilde{\alpha}_c(x_3) = 1$, none of $x_1, z, x_3$ can be $\operatorname{Head}(C_c)$. Thus $E_c := C_c[x_1 \leftarrow 1, z \leftarrow 1, x_3 \leftarrow 1]$ is a Horn clause over $Y_m$ satisfied by every $y \in M_0$ and falsified by $\alpha_c$. By Lemma 1(2), $\operatorname{Head}(C_c) = w$ and $\operatorname{Body}(C_c) \cap Y_m = \{c_1, \dots, c_m\}$ (furthermore, $\operatorname{Body}(C_c) \cap \{x_1, z\} \neq \emptyset$, since $(0, 0, 1, \alpha_c) \in \mu(F)$). Thus the $2^m$ clauses $C_c \in F$ are pairwise distinct, so $|F| \ge 2^m$. $\square$

---

### Theorem 4 (Borgida, Forbus, Dalal, and Satoh Simultaneously, Single 2-Literal Clause $\phi_{\lor}$)

Let $\phi_{\lor} := (x_1 \lor z)$ (a single 2-literal clause on 2 variables). Then $\Gamma_m \land \phi_{\lor}$ is satisfiable, and under all four formalisms Borgida, Forbus, Dalal, and Satoh, for every $m \ge 1$, **every** Horn CNF $F$ over $V_m$ logically equivalent to $\overline{\Gamma_m + \phi_{\lor}} = \overline{\Gamma_m \land (x_1 \lor z)}$ contains all $2^m$ clauses $D_c = (c_1 \land \dots \land c_m \to w)$ ($c \in \prod_{i=1}^m \{u_i, v_i\}$), and hence has at least $2^m$ clauses.

**Proof.**
Since $(1, 0, 1^{Y_m}) \in \mu(\Gamma_m \land \phi_{\lor})$, $\Gamma_m \land \phi_{\lor}$ is satisfiable, so in all four formalisms Borgida, Forbus, Dalal, and Satoh (§2, p. 27),
$$\mu(\Gamma_m + \phi_{\lor}) = \mu(\Gamma_m \land \phi_{\lor}) = \big(\{(1, 0)\} \times \mu_Y(w)\big) \;\cup\; \big(\{(0, 1)\} \times \mu_Y(H_1^{(m)})\big).$$
We claim that the $(0, 0)$-slice of $\mu(\overline{\Gamma_m \land \phi_{\lor}})$ equals $M_0$:
- *($\subseteq$):* Every model in $\mu(\Gamma_m \land \phi_{\lor})$ has its $Y_m$-part in $\mu_Y(H_1^{(m)}) \cup \mu_Y(w)$, so any finite coordinatewise AND has its $Y_m$-part in $M_0$.
- *($\supseteq$):* Since $1^{Y_m} \in \mu_Y(H_1^{(m)}) \cap \mu_Y(w)$, for every $y \in \mu_Y(H_1^{(m)})$ we have $(0, 0, y) = (0, 1, y) \land (1, 0, 1^{Y_m}) \in \mu(\overline{\Gamma_m \land \phi_{\lor}})$, and for every $y \in \mu_Y(w)$ we have $(0, 0, y) = (1, 0, y) \land (0, 1, 1^{Y_m}) \in \mu(\overline{\Gamma_m \land \phi_{\lor}})$. By AND-closure of the $(0, 0)$-slice, it contains all of $M_0$.

Let $F$ be any Horn CNF over $V_m$ equivalent to $\overline{\Gamma_m \land \phi_{\lor}}$, and fix $c \in \prod_{i=1}^m \{u_i, v_i\}$. Then $\tilde{\alpha}_c := (0, 0, \alpha_c) \notin \mu(F)$, so some clause $C \in F$ is falsified by $\tilde{\alpha}_c$. Because $\tilde{\alpha}_c(x_1) = \tilde{\alpha}_c(z) = 0$, neither $x_1$ nor $z$ lies in $\operatorname{Body}(C)$. Moreover, $\operatorname{Head}(C) \neq x_1$ (else $(0, 1, 1^{Y_m}) \in \mu(\Gamma_m \land \phi_{\lor})$ falsifies $C$) and $\operatorname{Head}(C) \neq z$ (else $(1, 0, 1^{Y_m}) \in \mu(\Gamma_m \land \phi_{\lor})$ falsifies $C$). Thus $C$ is a Horn clause over $Y_m$ satisfied by every $y \in M_0$ and falsified by $\alpha_c$. By Lemma 1(2), $C = D_c$, so $|F| \ge 2^m$. $\square$

---

## 4. Exact Variable-Count Sharpness ($k = 1$, and $k = 2$ Inconsistent Horn Updates)

Theorems 1–4 show that $k = 2$ variables suffices for exponential blowup across all five formalisms (for Winslett even with a single definite Horn clause; for Dalal/Satoh even with an inconsistent definite Horn formula; for Borgida/Forbus with a single 2-clause, and $k = 3$ with an inconsistent definite Horn formula). We now prove that **every one of these variable thresholds is exact**.

### Theorem 5 (Exact Sharpness)

**(a) One-variable updates ($k = 1$) are polynomial-time across all five formalisms.**
Let $\Gamma$ be any Horn CNF over $V$ with $c = |\Gamma|$ clauses, and let $\phi$ be any satisfiable formula involving at most one variable $x \in V$. Then in **all five** formalisms (Winslett, Borgida, Forbus, Dalal, Satoh), the exact updated formula $\Gamma + \phi$ is **already Horn** (so $\overline{\Gamma + \phi} = \underline{\Gamma + \phi} = \Gamma + \phi$) and can be computed as a Horn CNF in polynomial time:
- size at most $c + 1$ clauses in $O(c |V|)$ time for Borgida, Forbus, Dalal, and Satoh;
- size at most $1 + c + \lfloor c^2 / 4 \rfloor$ clauses in $O(c^2 |V|)$ time for Winslett.

**(b) Two-variable inconsistent Horn updates ($k = 2$) are polynomial-time for Borgida, Forbus, and Winslett.**
Let $\Gamma$ be any satisfiable Horn CNF over $V$ and let $\phi$ be any satisfiable Horn formula over two variables $X_0 = \{x_1, x_2\} \subseteq V$ such that $\Gamma \land \phi$ is unsatisfiable. Then under Borgida, Forbus, and Winslett, $\Gamma +_B \phi = \Gamma +_F \phi = \Gamma +_W \phi$, and both $\overline{\Gamma + \phi}$ and $\underline{\Gamma + \phi}$ are computable as Horn CNFs in polynomial time ($O(|\Gamma|^4 |V|)$).

**Proof of (a).**
First test whether $\Gamma$ is satisfiable in linear time (Horn-SAT). If $\Gamma$ is unsatisfiable, then $\mu(\Gamma + \phi) = \emptyset$ and $\bot$ is output in all five formalisms. Assume $\Gamma$ is satisfiable. Since $\phi$ is satisfiable over $\{x\}$, up to equivalence $\phi \in \{\top, x, \neg x\}$. If $\phi \equiv \top$, then $\Gamma + \phi = \Gamma$ in all five formalisms. Suppose $\phi \equiv \ell \in \{x, \neg x\}$, and let $b \in \{0, 1\}$ be the unique truth value of $x$ satisfying $\ell$.

- *Borgida, Forbus, Dalal, Satoh:* Test whether $\Gamma \land \ell$ is satisfiable in linear time. If so, $\Gamma + \phi = \Gamma \land \ell$ (Horn, $c + 1$ clauses). Otherwise $\Gamma \models \neg \ell$, so every $m \in \mu(\Gamma)$ has $m(x) = 1 - b$; its unique closest model in $\mu(\ell)$ (under both $\subseteq$ and $d_H$, both locally and globally) flips only $x$ to $b$. Hence $\mu(\Gamma + \phi) = \mu(\ell \land \Gamma[x \leftarrow 1 - b])$, a Horn CNF with at most $c + 1$ clauses.
- *Winslett:* For every $m \in \mu(\Gamma)$, the unique $\subseteq$-minimal model of $\ell$ relative to $m$ sets $x = b$ and keeps all $Y := V \setminus \{x\}$ unchanged. Hence $\mu(\Gamma +_W \ell) = \mu(\ell \land \exists x\,\Gamma)$. Remove any tautological clauses of $\Gamma$ (those containing both $+x$ and $\neg x$, or both $+v$ and $\neg v$), and partition the remaining clauses into:
  - $P$: clauses with head $x$, of the form $(B_i \to x)$ ($B_i \subseteq Y$);
  - $N$: clauses with $x$ in the body, of the form $(x \land C_j \to d_j)$ ($C_j \subseteq Y$, $d_j \in Y \cup \{\bot\}$);
  - $R$: clauses not mentioning $x$.
  Form the Davis–Putnam elimination formula over $Y$:
  $$\Gamma_{-x} := R \;\cup\; \big\{ (B_i \cup C_j \to d_j) : (B_i \to x) \in P,\; (x \land C_j \to d_j) \in N,\; d_j \notin B_i \cup C_j \big\}.$$
  Every clause in $\Gamma_{-x}$ has at most one positive literal ($d_j$), so $\Gamma_{-x}$ is Horn. Clearly $\Gamma \models \Gamma_{-x}$ (every new clause is a resolvent on $x$), so $\mu_Y(\exists x\,\Gamma) \subseteq \mu_Y(\Gamma_{-x})$. Conversely, let $y \in \mu_Y(\Gamma_{-x})$. If $(0, y) \notin \mu(\Gamma)$, some clause $(B_i \to x) \in P$ is falsified by $(0, y)$, so $y$ satisfies all variables in $B_i$. If also $(1, y) \notin \mu(\Gamma)$, some clause $(x \land C_j \to d_j) \in N$ is falsified by $(1, y)$, so $y$ satisfies all variables in $C_j$ and falsifies $d_j$; in particular $d_j \notin B_i \cup C_j$, so $(B_i \cup C_j \to d_j) \in \Gamma_{-x}$ is falsified by $y$, contradiction. Thus either $(0, y) \in \mu(\Gamma)$ or $(1, y) \in \mu(\Gamma)$, proving $\mu_Y(\Gamma_{-x}) = \mu_Y(\exists x\,\Gamma)$. Finally, $|P| + |N| \le c - |R| \le c$, so $|P||N| \le \lfloor c^2 / 4 \rfloor$ and $|\ell \land \Gamma_{-x}| \le 1 + |R| + |P||N| \le 1 + c + \lfloor c^2 / 4 \rfloor$, computable in $O(c^2 |V|)$ time.

**Proof of (b).**
Since $\Gamma \land \phi$ is unsatisfiable, Borgida and Winslett agree identically on $(\Gamma, \phi)$. Let $M_\phi := \mu_{X_0}(\phi) \subseteq \{0, 1\}^2$. Because $\phi$ is a satisfiable Horn formula over $X_0$, $M_\phi$ is a non-empty AND-closed subset of $\{0, 1\}^2$. There are exactly $13$ such subsets, classified by $|M_\phi|$:
- $|M_\phi| = 4$ (1 subset): $\phi \equiv \top$, impossible because $\Gamma$ is satisfiable and $\Gamma \land \phi$ is unsatisfiable.
- $|M_\phi| = 3$ (3 subsets: $\{00,01,10\}$, $\{00,01,11\}$, $\{00,10,11\}$; note $\{01,10,11\}$ is not AND-closed): $\phi$ is equivalent to a single 2-literal Horn clause ($\neg x_1 \lor \neg x_2$, $\neg x_1 \lor x_2$, or $x_1 \lor \neg x_2$). Since $\Gamma \land \phi$ is unsatisfiable, Gogic–Papadimitriou–Sideri Section 3 Theorem 2 (p. 29) directly computes both $\overline{\Gamma + \phi}$ and $\underline{\Gamma + \phi}$ in linear time (with $+_B = +_F = +_W$).
- $|M_\phi| = 2$ (5 subsets): Four subsets ($\{00,01\}$, $\{00,10\}$, $\{01,11\}$, $\{10,11\}$) correspond to $1$-variable literals $\neg x_1, \neg x_2, x_2, x_1$, handled in linear time by Part (a). The remaining subset is $M_\phi = \{00, 11\}$, i.e., $\phi \equiv (x_1 \leftrightarrow x_2)$. Because $\Gamma \land \phi$ is unsatisfiable, both $\Gamma[0,0]$ and $\Gamma[1,1]$ are unsatisfiable. Since $\Gamma$ is Horn, $\Gamma[1,0]$ and $\Gamma[0,1]$ cannot both be satisfiable (otherwise $(1,0,y_1) \land (0,1,y_2) = (0,0, y_1 \land y_2) \in \mu(\Gamma)$). Since $\Gamma$ is satisfiable, exactly one of $\Gamma[1,0], \Gamma[0,1]$ is satisfiable — say $\Gamma' := \Gamma[1,0]$ (the case $\Gamma[0,1]$ is symmetric). Then every model $(1, 0, y) \in \mu(\Gamma)$ has closest models $\{(0, 0, y), (1, 1, y)\}$ in $\mu(\phi)$ under both $\subseteq$ and $d_H$, so $\mu(\Gamma +_{B/F/W} \phi) = \mu\big((x_1 \to x_2) \land (x_2 \to x_1) \land \Gamma'\big)$, which is already a linear-size Horn CNF.
- $|M_\phi| = 1$ (4 subsets: singletons $\{a^*\}$): Every model $(a, y) \in \mu(\Gamma)$ has the unique closest model $(a^*, y) \in \mu(\phi)$ under both $\subseteq$ and $d_H$, so $\mu(\Gamma +_{B/F/W} \phi) = \{a^*\} \times \mu_Y(\exists x_1 \exists x_2\,\Gamma)$. Applying the Davis–Putnam Horn elimination of Part (a) sequentially to $x_1$ and then $x_2$ produces a Horn CNF for $\exists x_1 \exists x_2\,\Gamma$ of size $O(|\Gamma|^4)$ in time $O(|\Gamma|^4 |V|)$; conjoining the two unit literals fixing $X_0 = a^*$ yields the exact updated Horn CNF $\Gamma +_{B/F/W} \phi$ (already Horn, hence equal to both its envelope and its core). $\square$

---

## 5. Summary of Exact Computational Verification (`verify.py`)

The standalone pure-integer script [verify.py](verify.py) (strict import allowlist `['__future__', 'ast', 'itertools', 'pathlib']`, zero floating-point/division/modulo/power operations) executes five verification suites with command `.venv/bin/python -B -W error -u targets/gogic-jair380-horn-update-exp/verify.py`:

- **Suite 0 (AST Self-Audit):** `SUITE0_AST_SELF_AUDIT_OK imports=['__future__', 'ast', 'itertools', 'pathlib'] violations=0`.
- **Suite 1 (Exact Brute-Force Semantic Verification of Theorems 1–4 for $m \in \{1, 2, 3\}$):** Evaluates $\mu(\Gamma_m)$, $\mu(\Gamma'_m)$, and all five model-based update operators (Winslett, Borgida, Forbus with and without consistency shortcut, Dalal, Satoh) directly over all $2^{3m+3}$ (up to $2^{12} = 4{,}096$) and $2^{3m+4}$ (up to $2^{13} = 8{,}192$) truth assignments, computes exact bitwise-AND closures $\operatorname{cl}_{\land}$, verifies exact target-slice equality with $M_0$, and for every one of the $2^1 + 2^2 + 2^3 = 14$ choice vectors $c$ in each theorem exhaustively enumerates all valid Horn clauses falsified by $\tilde{\alpha}_c$, confirming exact uniqueness of $C_c$ (Theorem 1), $D_c$ (Theorem 4), and exact head $w$ + $Y_m$-body $\{c_1, \dots, c_m\}$ (Theorems 2 and 3): `SUITE1_EXACT_SEMANTIC_OK thm1=14 thm2=14 thm3=14 thm4=14`.
- **Suite 2 (High-$m$ Witness & Separation Checks for $m = 1, \dots, 8$):** Verifies all $168$ structural witness models ($1^{Y_m}$, $\beta^{(y)}$, $\gamma^{(j)}$) against $\Gamma_m$ and confirms exponential separation ($2^m > 2m + 4$ for all $m \ge 4$; at $m = 8$, $|\Gamma_8| = 19$ clauses vs. lower bound $2^8 = 256$ clauses): `SUITE2_HIGH_M_WITNESSES_OK max_m=8 gamma8_clauses=19 gamma8_lower_bound=256 witnesses=168`.
- **Suite 3 (Exact Sharpness Theorem 5):** Over $194$ deterministic 4-variable Horn CNFs (including tautologies and UNSAT formulas), checks all $2{,}910$ $(k = 1, \phi, \text{formalism})$ combinations against brute-force semantics and exact clause bound $1 + c + \lfloor c^2/4 \rfloor$, verifies the exact count of $13$ non-empty Horn subsets of $\{0, 1\}^2$, and checks all $307$ inconsistent $k = 2$ Horn pairs against brute-force Borgida/Forbus/Winslett: `SUITE3_SHARPNESS_OK cnfs=194 k1_checks=2910 horn_2var=13 k2_unsat_checks=307`.
- **Suite 4 (Negative Controls / Mutations):** Confirms that removing $(\neg x_1 \lor \neg z)$ from $\Gamma_2$ in Theorem 2 collapses Dalal/Satoh to a consistent Horn conjunction (`CAUGHT_COLLAPSES_TO_HORN_CONJUNCTION`), and changing the $x_3$-polarity in $\phi_{BFW}$ in Theorem 3 causes $(0, 0, 0, y)$ to leak into $(1, 1, 0, y)$ under Borgida/Winslett $\subseteq$-minimality, swamping the slice to all $2^7 = 128$ assignments (`CAUGHT_SWAMPED_SLICE_128`).
